# Git and review strategy

**Review unit.** This directory is a proposed documentation subtree. Its only assumed destination is `docs/linux-online-only/` under a future checkout. Keep the parent project’s existing files, history and rules intact. Nothing here initializes a repository or configures a remote.

## Before selecting a base

1. Re-read the parent README, nearest applicable AGENTS files, license, CI requirements, contribution templates and relevant issues for the chosen revision. Record the full SHA and any active branch-specific policies.
2. Ask maintainers about the intended target through an approved issue before a pull request. The [planning snapshot](REFERENCES.md) describes `develop` as the normal target and `linux-v4/main` for branches named `linux-v4/*`. Verify those names before use.
3. Keep the official repository as the reference upstream and a contributor-controlled fork as a possible publication destination. Check ownership and direction before any push. A Git branch intended for contribution should retain upstream ancestry.
4. Only copy a reviewed subtree. Keep raw measurements, private paths, mock credentials, local operating instructions, build outputs and user archives out of the index. Inspect the staged diff and file list. Never replace the upstream README or submit the entire local planning folder.

## Suggested review sequence

| Change | Minimum companion evidence |
|---|---|
| Design discussion | One example, safety invariants and maintainer questions in [issue draft](UPSTREAM.md) |
| State and sync safeguards | Negative tests, migration impact and feature-off behavior |
| Linux provider | Namespace and restart evidence, lifecycle and dependency review |
| Backend actions | Scoped commands, idempotency, interruption traces and verified restore |
| Desktop surfaces | Accessible localized behavior and compatibility without a module |
| Packaging | Version skew, rollback, CI and license notices |

Each proposed change must build and preserve safety on its own or stay disabled. Separate unrelated refactors. Use small English Conventional Commits such as `docs(linux): Describe online-only recovery` when commits are authorized. Do not rewrite shared history. Check the current templates, languages and draft requirements before any submission.

## Documentation checks

Run the [offline generator](README.md) and its check mode from this directory. Review every source, including SVGs and external destinations. The generator verifies local links and identifiers. It cannot certify external URLs, absence of all private content or behavior of the client. A documentation check is never a substitute for the applicable application tests.

## Decision lifecycle

Preserve an ADR’s original reasoning. Mark proposed, accepted, rejected or superseded with date, owner, evidence and links. If a direction is replaced, add a new record and link both ways. An accepted project direction is not an upstream approval. Expand the document manifest and navigation when adding files.
