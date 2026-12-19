# Performance and resource budgets

**Planned measurements.** The [requirements](REQUIREMENTS.md) own the numerical targets. This protocol explains how to distinguish the cost of the new mode from the ordinary desktop. No measurement has been collected.

## Fixtures

| Fixture | Shape | Purpose |
|---|---|---|
| W525 | One cached folder with exactly 525 immediate entries, including 1, 5 and 7 GB logical objects | Repeated browsing, preview and idle cost |
| N525 | 525 visible descendants over multiple levels, with local, online and pending nodes, plus separate excluded controls | Correctness, sorting, deep paths and mixed actions |
| R-small | Known pseudorandom non-empty content plus one genuinely empty file. Record byte lengths and independent SHA-256 before upload. | Reclaim, restore and recovery |
| R-large | Larger non-sparse payload with known digest, generated only for a separately approved test | Later disk and transfer measurements |

Use synthetic labels and deterministic fixture seeds. W525 and N525 require metadata only for simulated online files. An apparent 7 GB object must never require generating 7 GB of real data in the display prototype.

## Paired runs for Q02 and Q03

- Use the **same build** with the mode disabled (A) and enabled (B). Keep Nemo, desktop session, power profile, folder ordering, preview settings, machine, connection state and sample interval fixed. Avoid a comparison between different major releases.
- For A use an ordinary, fully settled synthetic tree with matching labels and item count. Use small local stand-ins if necessary and disclose any mismatch. For B use cached online metadata. Do not trade idle CPU for delayed background work. Log periodic refreshes.
- Start each arm from a clean test session. Warm the folder once, wait for the queue to settle, then allow 60 s of quiet time. Collect 300 s at 5 s intervals with the same window visible. Run six pairs, alternating AB and BA. Record thermal throttling or competing workloads.
- Track the desktop client, server, Nemo and any dedicated provider or helper exactly once. Record PID and start time to detect restarts. Do not add thread figures to process totals. If a counter is unreadable, a process changes unexpectedly or a queued transfer begins, invalidate the arm and explain why.

### Memory

At each sample sum the `Pss` fields of the selected processes from `/proc/PID/smaps_rollup`. For a value reported in kB there, multiply by 1024 to obtain bytes. Use the median of the 60 samples per arm, then B minus A for each pair. The reported metric is the median of those six signed differences, divided by 1,000,000 for MB. Report both absolute levels, all differences and the highest observed total. PSS apportions shared pages. It does not measure all kernel caches or GPU memory.

### CPU

For each process take the change in user plus system ticks over the timed interval. Divide their sum by clock ticks per second from `sysconf(_SC_CLK_TCK)` and elapsed monotonic seconds, then multiply by 100. Subtract A from B per pair and take the median signed difference in percentage points on the one-core scale. Do not divide by machine thread count. A change from 0.4% to 1.1% costs 0.7 percentage points. This example illustrates the arithmetic only.

## Folder responsiveness for Q01

Start a monotonic timer when Nemo accepts navigation into W525. Stop after the frame that shows the complete listing with final status metadata available for every row, including those outside the viewport. Verify the count independently. Capture the first visible frame separately. Use an instrumented model and frame callback or document an equivalent method. A directory listing command alone cannot demonstrate UI latency.

Run one discarded warm-up and 40 measured opens, navigating away between attempts. With ascending durations, the nearest-rank p95 is observation 38. Include the maximum, cache policy and all failures. Any timeout or incomplete result blocks a passing verdict. Report cold-cache, offline and high-latency runs separately. Do not mix them into this sample.

## Transfer, disk and safety

| Check | Observation point | Interpretation |
|---|---|---|
| Q04 | Per-operation content requests and received payload bytes at the mock or transfer layer | Include range reads and thumbnail content. Report metadata requests separately. No content request is expected, even if a response happens to be empty. |
| Q05 | Mock operation ledger plus remote ID, revision, digest and deletion history before and after rescan | Snapshot equality alone could miss a delete followed by recreation. |
| Q06 | Effective identities, mount options and any prompts during a normal session | Record packaging prerequisites separately from daily use. |
| Q07 | Pre-upload and restored digests from an independent test reader | Only compare against the intended revision. A different legitimate revision is a conflict. |
| Q08 | Event-loop trace during a delayed or lost response | Capture longest stall and cancellation time. Inspect blocking call sites. |
| Disk | Logical size in the view, allocated bytes of backing store, journal and cache, plus free space on the backing filesystem | Record before, peak and after close. Account for hard links, open handles, compression and snapshots. No promised savings from apparent size alone. |

Record raw observations and redacted evidence in the [run record](RESULTS.md). Eight bits make one byte. MB and GB are decimal. MiB and GiB are binary. Distinguish application payload rate from network traffic. See the [Linux counter references](REFERENCES.md).
