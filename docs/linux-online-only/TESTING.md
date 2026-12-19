# Acceptance catalogue

**All cases are planned.** Run an individual case only in its authorized stage. No evidence is implied by listing it here. Use the [fixtures and protocol](PERFORMANCE.md) and a new [evidence record](RESULTS.md). Include the named requirement IDs in each result. The first stage listed is the earliest useful test, with full integration repeated later.

## Invariants for every destructive scenario

Use an independent synthetic original. Snapshot the remote identifier, revision, digest and mutation log plus local identity, logical size and backing allocation. After the operation, repeat observations after a rescan and a restart. Confirm the absence of an unintended remote mutation, including transient deletion or empty replacement. A mock proves its modeled behavior only. A real cloud exercise requires separate approval.

## Display, provenance and release

| ID | Stage | Coverage | Procedure and pass condition |
|---|---|---|---|
| T01 | E2 | F01 | List N525 recursively, including 1, 5 and 7 GB logical objects. Verify exact hierarchy, stable identities, size and bounded metadata allocation without allocating the nominal payloads. |
| T02 | E2 | F01, F04, Q04 | Browse W525, request previews, run an indexer and attempt an ordinary open. Expect visible status, a prompt read failure, zero content requests and zero content bytes. Count metadata separately. |
| T03 | E3 | F02, Q05 | Try release during an unfinished upload, after local modification, with stale authentication and with missing content proof. Every case retains the original. |
| T04 | E4 | F02, Q05 | Release a verified non-empty R-small member. Close handles, compare real disk allocation, path and cloud evidence. Releasing it again is harmless. |
| T05 | E4 | F02, F04 | Select a verified file, a changed one and an open writer in a nested folder. Verify preview counts and per-file outcomes. Only eligible content is released. |
| T06 | E3 | F02, F06, Q05 | Simulate delayed mount, vanished provider and an empty response on startup. Affected root pauses before reconciliation. No mass deletion or forced download. Other roots continue. |

## Restore, recovery and integration

| ID | Stage | Coverage | Procedure and pass condition |
|---|---|---|---|
| T07 | E4 | F03, F05, Q07 | Restore a folder and compare original hashes and sizes. Reopen offline after restart. Content remains usable until explicit release. Repeat through both surfaces in E5. |
| T08 | E4 | F02, F03, Q07 | Replace remote revision between preview and execution, then mid-restore. Repeat with a new local generation. Stop with a conflict and keep local work. |
| T09 | E4 | F03 | Fill a constrained test volume, deny destination access and interrupt network separately. Never expose a partial target or overwrite existing bytes. Check safe retry. |
| T10 | E5 | F04, F05, Q08 | Delay status replies, disconnect, then reconnect with out-of-order signals. Both UIs stay responsive, disable unsafe actions and converge on a fresh snapshot. |
| T11 | E4 | F02 | Swap a path for a symlink, hard link or new object. Keep a writable handle or mapping open. Deny uncertain release. No escape from the selected root. |
| T12 | E3 | F01, F06, Q05 | Simulate confirmed remote creation, rename and removal, a missing listing page and a stale snapshot. Update only on sufficient evidence. Keep exclusions hidden and protect dirty local work. |
| T13 | E5 | F03, F05, F06 | Attempt mode reversal without space for staging and full restoration. Refuse before mutation. Repeat with room and verify complete recovery before reverting. |
| T14 | E3 | F02 | Duplicate an operation after a lost reply. Replay with a changed target, wrong account or another session. Return one matching outcome and reject other uses. |
| T15 | E5 | F04, F05, Q08 | Use keyboard and pointer in Nemo and desktop client. Check all statuses, mixed selections, accessible labels, German and English, missing module and unsupported protocol. |
| T16 | E2 | F01, F03 | Compare empty content with absent content. Try UTF-8 names of 142, 143 and 144 bytes under the matching limit, normalization collisions and temporary suffix overflow. No truncation. Repeat restore in E4. |
| T17 | E4 | F02, F03, Q05 | Inject failures before and after each durable intent, payload detach, stage write, publication and completion. Restart twice, rescan, and check the operation ledger for idempotent recovery. |
| T18 | E5 | F06, Q06 | Compare ordinary sync with the feature off and module absent, then normal user operations with it on. No new runtime elevation or exposed secrets. Repeat with a mismatched module. |
| T19 | E5 | F05, F06 | Copy, edit and sync a local file beside an online entry. Attempt online unlink, truncate, replacement, rename and parent move outside Nemo. Reject unsafe mutations and keep local sync functional. Rehearse downgrade in E7. |

## Resource and optional tests

| ID | Stage | Coverage | Procedure and pass condition |
|---|---|---|---|
| T20 | E6 | Q01 | Use W525, 40 warm opens and nearest-rank p95. Require the complete view and meet the specified latency budget. |
| T21 | E6 | Q02 | Collect six paired idle PSS runs. Include Nemo and helpers. Report signed differences, median and peaks against the budget. |
| T22 | E6 | Q03 | Use the same pairs and interval. Compare CPU time in percentage points of one core. Capture periodic activity and outliers. |
| T23 | E6 | F07 | If needed, compare displayed direction, progress, bytes and throughput to a controlled transfer. Record units, refresh delay and behavior on cancellation. |
| T24 | E6 | F08 | If needed, compare parallel uploads with a documented cap and without it. Judge the aggregate over an agreed window and tolerance. Do not invent a pass criterion after the run. |

## Pilot gate

Require all applicable must-have and safety cases, explicit review of missed performance targets, no unexplained data loss, and a tested return to the original client. Repeat critical cases with authorized isolated accounts before relying on cloud semantics. A skipped case requires an explanation and cannot count as passed.
