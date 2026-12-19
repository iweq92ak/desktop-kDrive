# Roadmap

**Current position · documentation only.** Each stage is a separate work package. A review of these pages does not start an investigation, grant access or authorize an implementation. The order reflects dependencies, not calendar estimates.

| Stage | Goal and boundary | Required exit evidence |
|---|---|---|
| E0 | Trace a pinned upstream revision, dependency guidance, sync observer, database, VFS, communication, Linux UI and platform alternatives. Read only. | Code paths and symbols, verified gaps, ability to block false deletion, alternatives, risks and a reviewable recommendation. No build. |
| E1 | Reproduce an unmodified Linux build and appropriate offline tests in isolation. | Revision, submodules, exact tools, artifact identity, test output, profile separation and rollback. Stop on baseline failure. |
| E2 | Display synthetic metadata in one isolated namespace. No live sync or cloud writes. | W525 and N525, allocated vs logical space, denied reads, local coexistence, outage behavior and a credible safe write path. |
| E3 | Model state, observer gating, recovery and scoped communication behind a default-off capability. | Mocked crash and stale-session evidence. Authorized remote metadata checks may be read-only. No production migration. |
| E4 | Exercise verified release and explicit folder restore with synthetic files. Mocks first. | Identity, digest, allocation and change ledger before and after restart. Separate authorization for cloud writes. |
| E5 | Integrate Qt/QML and a Nemo adapter with the same commands and safety rules. | Complete keyboard and mouse workflow, localized status, unresponsive backend, no module and safe mode change. |
| E6 | Measure performance, compatibility, races, system restart and recovery. Review conditional transfer gaps. | Reproducible matrix and uncertainty report. No unintended cloud change. Large fixtures require separate approval. |
| E7 | Package for a limited pilot, rehearse rollback and prepare focused patches. | Upgrade, uninstall, restore, independent backup, known limits and review. Use copies for the pilot. |
| E8 | Consider automatic hydration, pins, streaming, eviction, direct import or more managers. | Independent decision and updated safety model for each proposal. Outside the initial scope. |

## Boundaries for handoff

For each authorized stage capture the base, branch, planned and actual changes, evidence, untested paths, failure recovery and remaining decisions. Stop at its review boundary. A change to the user-visible tree, a second sync engine, an external post or a production rollout is a separate decision.

**Early maintainer review.** Reviewing the [issue draft](UPSTREAM.md) is possible before implementation. Upstream direction on the provider, supported base and packaging may avoid unnecessary work. The draft carries no commitment and has not been submitted.
