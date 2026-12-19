# Data model and recovery

**Conceptual model.** Names describe required information. They do not prescribe tables, enum values, an additional database or a second sync engine.

![Logical data relationships among scoped nodes, local copies, revision evidence and operation history](figures/entities.svg)

## Identity and evidence

| Concept | Proposed fields | Invariant |
|---|---|---|
| Sync scope | Account reference, drive reference, sync-root reference, negotiated capability, root health | The same drive may be reachable through different accounts or syncs. Never identify a root by its displayed name. |
| Logical node | Scoped node reference, parent reference, display name, kind, logical byte length, generation | Resolve a path within its scope. A rename may preserve identity. Replacing a file at the same path creates a new generation. |
| Remote evidence | Object ID, revision or equivalent validator, byte length, content evidence, confirmation time | Release requires fresh, trustworthy evidence for this generation. Timestamps alone are inadequate. |
| Local payload | Private backing reference, local identity, generation, content evidence, open-use state | A payload can be absent while the logical node exists. A dirty local payload cannot be discarded. |
| Operation | Unique request ID, intent, expected identities, phase, result and recovery evidence | A retry with the same intent returns the prior outcome or a pending recovery state. A conflicting reuse is rejected. |
| Batch | Selection generation, ordered member IDs, per-member results | Completion exposes partial success and never implies recursive deletion. |

Use an internal provisional identity for a new local file before a remote ID is assigned. Confirm account and scope before binding it to upload evidence. Never infer that two files are the same solely because their bytes match.

## State transitions

![Proposed availability states, transitions and interruption handling](figures/states.svg)

| State | Entry condition | Allowed exit |
|---|---|---|
| Local dirty | Created or edited, upload pending, or insufficient proof | Normal sync confirms the exact generation, or report a conflict |
| Local verified | Local content matches a confirmed revision | New edit makes it dirty. A fresh safety check can start release. |
| Releasing | Durable intent and a recoverable logical entry exist | Commit online state only after safe detachment. Reconcile if interrupted. |
| Online only | Identified remote node with no local payload | Explicit restore or a confirmed remote metadata update |
| Restoring | Staging tied to a specific remote revision | Publish verified content, or retain online state if aborted before publication |
| Blocked | Conflicting local or remote evidence, failed operation or unknown outcome | Reconcile or request a decision. Retain every unverified copy. |

**Independent dimensions.** Selection (included or excluded), provider health (ready, stale or unavailable) and availability are separate. A missing provider pauses interpretation of the root. An excluded folder does not become an online node. A real zero-byte file can be local or online. A directory derives its summary from its children and can be mixed.

## Recovery checkpoints

| Last durable fact | Observation after restart | Required behavior before rescan |
|---|---|---|
| No release intent | Local copy unexpectedly missing | Never infer a successful release. Distinguish an ordinary user deletion from provider failure using existing sync semantics. |
| Release prepared | Original local identity remains | Revalidate all evidence. Preserve the copy and cancel when proof has expired. |
| Release prepared | Payload absent, logical record present | Suppress delete propagation. Verify remote identity and content before committing online state. If uncertain, pause and expose recovery. |
| Restore staged | Incomplete bytes or revision changed | Keep staged data isolated. Preserve any destination. Retry only against confirmed evidence. |
| Restore published | Final completion marker missing | Match destination identity, revision and digest. Finalize once if proven. Preserve ambiguity for review. |
| Any phase | View empty, stale or unavailable | Suspend the affected observer and reconciler. Never synthesize deletes or a whole-root download. |

**Ordering problem to resolve.** A database transaction alone cannot guarantee atomicity across a file operation and a remote service. The design must show which durable record survives each cut, when the observer can run, how a stale client is fenced out and when unused backing bytes may actually be reclaimed. See [ADR-004](decisions/ADR-004.md) and [ADR-005](decisions/ADR-005.md).
