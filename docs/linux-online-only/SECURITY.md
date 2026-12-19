# Safety and privacy

**Feature-specific design review.** Preserve remote content and unverified local edits. Protect account boundaries and sensitive file names. Repository-wide vulnerability reporting continues to follow the parent project’s own policy.

## Threats and safeguards

| Boundary | Failure or misuse | Required safeguard | Proof |
|---|---|---|---|
| Selection to execution | A path points to a different file after preview | Bind to a scoped identity and local generation. Recheck at the mutation boundary. | T08, T11 |
| File handles | An editor, hard link or writable mapping changes bytes | Reject release without reliable writer exclusion or equivalent safe detection. Preserve uncertain content. | T11 |
| Remote service | Expired session, changed revision or weak content proof | Require fresh revision and verifiable content. Fail closed if only time and length are known. | T03, T08, T17 |
| Provider to sync | An empty mount appears to be a user deletion | Gate observers on provider health and recovery completion, including startup and rescan. | T06, T12 |
| Extension to server | Wrong session, forged scope or replayed operation | Negotiate least authority. Validate the peer, action, root, generation and request identity. | T10, T14 |
| Staging to destination | Disk exhaustion, interrupted write or name collision | Isolate temporary content, verify digest, reject unsafe paths and publish without clobbering. | T07, T09, T16 |
| Shared diagnostics | Paths, tokens or personal identifiers appear in a report | Redact at source and review a synthetic capture before sharing. | T18 |

## Data handling

Reuse existing account storage. Give the extension only scoped metadata and allowed operations. Treat filenames, file hashes, account IDs, links and thumbnails as potentially identifying. Never embed raw credentials in fixtures, source, logs, screenshots or an issue. Keep journal data scoped to a user and avoid retaining extra names. Decide retention and cleanup only after defining the recovery window.

Limit provider visibility to the intended session. Normal use must not require elevated privileges. No kernel changes, system security relaxations, external analytics or secondary credential stores are assumed.

## Recovery and rollout

1. Any unverified loss, empty replacement or unintended remote change blocks release. Quiesce the affected scope and preserve remaining copies, evidence and pending intent.
2. Determine whether the provider, journal and remote evidence agree. Do not repair by blindly scanning an empty path or retrying an unclear mutation.
3. Prove restoration against an independent synthetic original. Keep that original outside the sync tree. Remote availability alone is not a backup.
4. Before returning to an unmodified client, reconcile outstanding work, confirm available capacity, recover required local content and verify paths and identity. Block downgrade if the original client could mistake an online-only tree for deleted data. Test package removal separately.

Use a separate test profile and synthetic data. A real account, cloud writes, large payloads, package changes and production data are separate decisions. The [state model](DATA_MODEL.md) and [test cases](TESTING.md) define the evidence to request.
