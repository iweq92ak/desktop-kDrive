# Architecture proposal

**Working views based on arc42 and C4.** These diagrams describe a possible design. Process boundaries, the mount mechanism and the IPC transport remain open. No source-level integration has been validated for this proposal.

## 01 · Motivation and quality goals

The user wants an archive to remain discoverable without a second full local copy. Maintainers need a small, testable extension of the existing desktop client. Prioritize recoverability and cloud integrity, then continuity of normal sync, then latency and memory.

## 02 · Constraints

Preserve the desktop client’s authentication and sync ownership. Support the initial Linux Mint and Nemo environment without requiring Nemo in the core. Keep the feature off by default. Allow an independent packaging lifecycle for the host module. Avoid kernel patches and permanent privilege increases.

## 03 · Context and scope

![C4 context showing the archive owner, applications, kDrive desktop and the remote service](figures/context.svg)

The filesystem is an access path for many programs. A check inside a Nemo menu alone cannot constrain a media indexer, a terminal or a second file manager. See [desktop behavior](DESKTOP.md).

## 04 · Solution strategy

Prefer a native extension to the upstream client. The sync backend owns the mapping between visible entries, remote identities and local bytes. A Linux provider projects one logical tree. A private content store must never be treated as an independent sync root. The key distinction is between an intentionally absent local payload and an intentionally removed logical entry.

FUSE 3 is a candidate for normal path access. A GIO/GVfs view is another candidate if path semantics and application coverage suffice. A second permanent browsing location changes the product scope. Sparse files or attributes alone cannot implement safe file access.

## 05 · Building blocks

![C4 container view showing the desktop surfaces and proposed storage provider](figures/containers.svg)

The provider is shown as a separately testable responsibility. It could be hosted in the server or isolated in a helper. E0 must identify failure isolation, viable IPC and upstream constraints before choosing. The Nemo module runs inside the host file manager.

![C4 components in the proposed backend for status, release, transfer and recovery](figures/components.svg)

| Responsibility | Owns | Must avoid |
|---|---|---|
| Desktop UI and Nemo adapter | Selection, user intent, status presentation | Credentials in the extension, synchronous network work, direct content removal |
| Backend command handler | Scope checks, operation identity, permission checks, progress and terminal result | Trusting a path, stale status or GUI authorization alone |
| Sync integration | Remote revision checks, conflict detection, normal upload and download paths | Treating a provider outage as a removed subtree |
| Linux provider | Directory entries, attributes and access semantics for every application | Empty-file emulation, implicit reads and shadowing a live sync directory |
| State and recovery | Durable evidence, transition intent, reconciliation and per-root health | Blind replay, parallel ownership of the same tree or an unreviewed schema migration |

## 06 · Runtime view

![Proposed sequence for upload, local release and explicit restore](figures/sequence.svg)

1. **Upload.** A new local file is dirty. A completed upload becomes eligible only once its identity, current remote revision and contents can be matched to the local generation.
2. **Release.** Check the selection per file. Deny new writers or detect races reliably. Persist a recoverable logical entry and transition intent before detaching local bytes. Recovery must understand the transition before a watcher or rescan acts on it.
3. **Restore.** Stage the selected revision outside the public target, verify content, recheck the destination and publish without replacing newer local work. No persistent pin policy is implied.
4. **Failure.** An unknown outcome freezes affected operations. Reconcile intent, local evidence and the current remote identity. A failed view pauses that root before change detection. See the [failure table](DATA_MODEL.md).

## 07 · Deployment view

![Proposed installation boundaries for Nemo, the desktop client, user storage and cloud](figures/deployment.svg)

The package must work without the host extension. If a previously active storage provider is missing, the associated root must remain paused. Normal roots must be unaffected. Test an update, a missing module and a return to the original client with insufficient disk space. See [compatibility](COMPATIBILITY.md).

## 08 · Cross-cutting concerns

Use stable scoped identifiers, bounded asynchronous calls, per-root feature negotiation, explicit timeouts and a durable recovery protocol. Localize presentation text. Keep raw paths and credentials out of shared diagnostics. The [interface proposal](INTERFACES.md) describes behavior independent of wire format.

## 09 · Decision register

| Record | Current position | Evidence needed |
|---|---|---|
| [ADR-001](decisions/ADR-001.md) | Native upstream contribution is the project direction | Maintainer feedback and code ownership |
| [ADR-002](decisions/ADR-002.md) | Filesystem view undecided | One-tree semantics and outage behavior |
| [ADR-003](decisions/ADR-003.md) | Native Nemo adapter preferred | ABI, update behavior and UI responsiveness |
| [ADR-004](decisions/ADR-004.md) | Scoped state and journal proposed | Atomicity boundary and migration cost |
| [ADR-005](decisions/ADR-005.md) | Preserve remote identity on release | Crash, rescan, competing writes and remote races |

## 10 · Quality scenarios

A warm directory should show the final metadata within Q01. Idle mode should meet Q02 and Q03. A thumbnailer that reads every entry must satisfy Q04. A crash between detachment and completion must satisfy Q05 before sync resumes. The [budgets](REQUIREMENTS.md) and [protocol](PERFORMANCE.md) define the evidence.

## 11 · Risks and unresolved questions

| Risk | Failure consequence | Earliest useful evidence |
|---|---|---|
| Observer sees a missing object | Remote loss | E0 trace of delete generation and E3 injected failure |
| API supplies insufficient proof of revision or content | Unsafe release | E0 capability review. Block release on ambiguity. |
| A writer changes bytes after validation | Lost edits | E2 access model and E4 adversarial tests |
| Provider and sync engine call one another while holding locks | Frozen UI or sync | E0 dependency review, delayed callback and re-entry tests |
| Full restore exceeds free disk | Trapped user or partial rollback | E4 capacity model and E7 recovery rehearsal |
| Distribution or ABI drift | Unloadable adapter | E5 package matrix and E7 upgrade test |

## 12 · Glossary

| Term | Meaning in this proposal |
|---|---|
| Root | One configured synchronization scope within an account and drive |
| Provider | Linux component supplying the visible namespace and file operations |
| Release | Remove verified local payload while retaining the logical entry and remote object |
| Restore | Explicitly fetch a specific revision for normal local use |
| Pin | Persistent availability policy, deferred beyond the MVP |
| Exclusion | A pre-existing selection rule that keeps an entry out of the visible sync scope |
| VFS | Client abstraction for virtual files. Linux kernel VFS is a different layer. |
| PSS | Proportional set size, a process memory measure that apportions shared pages |
