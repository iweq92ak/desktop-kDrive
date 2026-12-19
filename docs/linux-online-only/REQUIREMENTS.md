# Requirements and acceptance

**SRS · draft for review.** The product goal is one coherent filesystem view shared by the desktop client and Nemo. “Must” defines release scope. “Conditional” depends on a verified gap. “Deferred” requires a separate proposal. The feature starts disabled for each sync root.

## Functional requirements

| ID | Priority | Observable outcome | Evidence |
|---|---|---|---|
| F01 | Must | Keep online nodes at the same visible path with correct hierarchy, logical byte size and availability. Excluded nodes stay excluded. | T01, T02, T12, T16 |
| F02 | Must | Release an eligible folder per file after checking identity, content and outstanding operations. Preserve the remote object and report real space recovered. | T03, T04, T05, T06, T08, T11, T14, T17 |
| F03 | Must | Explicitly restore a folder to verified, ordinary local files. Keep them available until explicitly released. A single-file action is a separate capability question. | T07, T08, T09, T13, T16, T17 |
| F04 | Must | Show distinct text and emblems for local, online, busy and blocked states. Enable only safe actions in Nemo, including mixed selections. | T02, T05, T10, T15 |
| F05 | Must | Offer per-root opt-in, storage information, progress, failure reasons and the same actions in the Linux desktop client. | T07, T10, T13, T15, T19 |
| F06 | Must | Keep existing sync and exclusions unchanged when disabled. Pause an affected active root if its provider becomes unavailable. | T06, T12, T13, T18, T19 |
| F07 | Conditional | Inventory item progress, bytes, direction and rate separately. Add only a missing signal or view with a demonstrated need. | T23 |
| F08 | Conditional | Confirm whether the selected Linux version has an effective upload limit. Specify aggregate units, scope and tolerance before changing it. | T24 |
| F09 | Deferred | Automatic hydration on open needs an explicit policy for previewers and other readers. | E8 |
| F10 | Deferred | Persistent file pinning needs independent policy and conflict rules. | E8 |
| F11 | Deferred | Streaming, eviction, more file managers, direct import and broader parity require separate scopes. | E8 |

## Quality targets and safety gates

The first three limits are **proposed engineering budgets**. No value has been measured. A missed budget requires review on the reference platform. A failed safety gate blocks the pilot. Changing a threshold requires a documented reason and a new baseline.

| ID | Measure | Target | Evaluation | Test |
|---|---|---|---|---|
| Q01 | Warm folder open | < 500 ms | End-to-end p95 for 525 direct children, including final status | T20 |
| Q02 | Extra idle memory | < 100 MB | Median paired increase of summed PSS across client, provider and Nemo | T21 |
| Q03 | Extra idle CPU | < 1% of one core | Median paired increase over five minutes, one logical CPU equals 100% | T22 |
| Q04 | Implicit content transfer | 0 B | Payload from browsing, preview, indexing and a denied open. Count metadata separately. | T02 |
| Q05 | Unintended remote changes | 0 events | No delete, overwrite, move or empty replacement caused by release, restart or failure | T03, T04, T06, T12, T17 |
| Q06 | Runtime privilege | No elevation | Ordinary desktop session, no root process or privileged prompt for the new feature | T18 |
| Q07 | Restore integrity | Exact match | Size and SHA-256 equal the expected verified fixture at the intended revision | T07, T08 |
| Q08 | UI isolation | No blocking calls | No synchronous remote or long-running storage work on either UI thread, including provider outage | T10, T15 |

The [measurement protocol](PERFORMANCE.md) defines units and sampling. The [test catalogue](TESTING.md) gives individual checks. An exact boundary value fails a strict “less than” target.

## Rules that constrain the design

1. A local space-saving action never means deleting a remote file. An unavailable source of truth cannot authorize release.
2. Every action is checked again by the backend. A previously enabled button, path match, timestamp or upload completion icon is insufficient evidence.
3. Online-only means visible metadata backed by an identified remote object. The first release denies implicit content reads and destructive mutations of these entries across all clients of the filesystem.
4. A separate virtual drive as the final experience would require a scope decision. Two synchronization engines must never own the same tree.
5. The client must check space for staging, final data and recovery before a restore or mode change. Refuse an unsafe transition without changing exclusions or evicting other files.
