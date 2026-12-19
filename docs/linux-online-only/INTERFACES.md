# Interface contracts

**Design vocabulary only.** Operation names below describe behavior to review. They are not existing kDrive RPCs, message numbers, protocol fields or public API promises. First compare them with the selected upstream contracts.

## Surface to backend

| Intent | Input | Result | Failure behavior |
|---|---|---|---|
| GetCapabilities | Session, client revision, scope | Supported actions, limits, provider health, compatible contract revision | Hide unsupported actions. Preserve normal sync. |
| QueryStatus | Scope, bounded selection, optional snapshot cursor | Per-node identity, availability, generation, logical bytes, allowed actions, freshness | Return unknown for missing or stale members. Never trigger a payload read. |
| PreviewSelection | User intent, selection and observed generation | Eligible items, blocked reasons, required space estimate, expiring preview reference | Treat estimates as advisory. Recompute before acting. |
| RequestRelease | New request ID, scope, user intent, expected node identities and generations | Accepted operation ID or explicit rejection per member | Deny stale, ambiguous, dirty, in-use, excluded or unverified targets. |
| RequestRestore | Request ID, scope, selection and expected revision | Operation ID and staged progress | Refuse insufficient space or a changed destination. Preserve unsaved data. |
| ObserveOperation | Operation ID and last sequence seen | Ordered progress, terminal results, reason codes, actual reclaimed bytes | On a gap or reconnect obtain a fresh snapshot. A timeout does not imply failure. |
| ChangeMode | Scope, target mode and confirmed preflight | Accepted transition or a blocking reason | Never make a forced fallback to ordinary sync when the provider is broken. |

The desktop client and Nemo must converge on the same commands and safety rules. Nemo can resolve a displayed path to an opaque node handle, but a path alone cannot authorize an operation. Translate labels in the surface. Keep transport-specific handles, access tokens and absolute backing paths out of status objects.

## Illustrative exchange

A folder selection contains one verified item and one open writer. The example uses synthetic, opaque identifiers. The UI can show a partial result without seeing any credentials.

```json
{
  "operation": "example-42",
  "intent": "release",
  "sequence": 3,
  "state": "partial",
  "members": [
    {"node": "item-a", "outcome": "online", "reclaimedBytes": 4194304},
    {"node": "item-b", "outcome": "skipped", "reason": "in_use"}
  ]
}
```

## Boundaries and races

- **Session.** Bind the peer, account, drive, root and action. Never expose a broad authenticated GUI command channel to an untrusted extension. Require a reviewed user-intent mechanism for operations that can reclaim local data. Transport, local peer checks and scope lifetime remain open.
- **Freshness.** A status result grants no authority. Resolve stable identity, parent, revision, generation and outstanding writers again at execution. If validity expires, return an actionable reason. Avoid a separate remote request per row.
- **Ordering.** A request ID identifies one immutable intent within its scope. Duplicate deliveries must not repeat a change. Reject reuse with different content. Define durable retention and a reconciliation query before enabling retries.
- **Failure.** Unknown completion requires querying or reconciling the old operation. Never retry a destructive step using a new ID merely because the UI timed out. Late updates from an old session or generation are discarded.
- **Progress.** Distinguish accepted, running, partial, completed, blocked and recovery required. Report counts for succeeded, skipped and failed members. An estimate of logical bytes cannot stand in for observed local savings.

## Filesystem contract

| Call family | Local file | Online-only file |
|---|---|---|
| List and inspect | Normal attributes | Cached logical attributes and availability, no payload download |
| Read and preview | Normal access subject to permissions | Prompt failure for content access, no empty success or implicit transfer |
| Write, truncate or replace | Ordinary sync with a new dirty generation | Deny before mutation in the MVP |
| Rename, unlink or move a parent | Existing semantics where safe | Block ambiguous subtree mutations until safe propagation has been proven |
| Provider unavailable | Pause affected root, preserve known copies | Return unavailability, never a successful empty snapshot |

A precise error mapping, backpressure, rate limits, reconnect protocol and filesystem behavior for open handles still need evidence. The [desktop sketch](DESKTOP.md) gives the observable messages.
