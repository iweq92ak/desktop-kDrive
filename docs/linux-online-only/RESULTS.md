# Evidence record

**Blank template · no run yet.** Copy per authorized run into a private evidence directory outside the proposed Git payload. Share only redacted summaries after review. One record describes one build, fixture version and environment. Use “inconclusive” when evidence is missing.

## Run identity

| Field | Entry to supply |
|---|---|
| Run ID and UTC interval | Unique ID, start and stop |
| Scope | Stage, test IDs, requirements, expected outcome and approved operations |
| Revision | Repository URL, full SHA, submodules, build type, flags, package digest, clean or dirty state |
| Desktop | OS, kernel, session, file manager version, filesystem type, effective component limit, provider version |
| Workload | Fixture ID, seed, file count, logical size, resident size, cache state, preview policy, available space |
| Isolation | Test-only profile, synthetic IDs, no production account, network and mock settings |
| Evidence | Redacted observations, artifact hashes, reviewer and deviations from protocol |

## Resource worksheet

| Pair | Order | A PSS MB | B PSS MB | Δ MB | A CPU % | B CPU % | Δ points | Validity |
|---|---|---|---|---|---|---|---|---|
| 1 | AB | — | — | — | — | — | — | Pending |
| 2 | BA | — | — | — | — | — | — | Pending |
| 3 | AB | — | — | — | — | — | — | Pending |
| 4 | BA | — | — | — | — | — | — | Pending |
| 5 | AB | — | — | — | — | — | — | Pending |
| 6 | BA | — | — | — | — | — | — | Pending |

Keep the 40 warm durations in original order with run IDs. Include p95, maximum, first frame, failures, metadata bytes, content bytes and any remote mutations. Supply peak disk use and before/after hashes for release and restore. A dash means no observation.

## Verdict

| Test ID | Expected | Observed | Verdict | Evidence or blocker | Retest |
|---|---|---|---|---|---|
| Choose from [catalogue](TESTING.md) | Copy exact condition | Pending | Not run | Pending | Pending |

Allowed verdicts are not run, pass, fail, blocked and inconclusive. Keep failed runs alongside retests. A missing safety observation blocks a pilot. Record corrections through a new entry rather than rewriting the result.
