# Discussion draft for Infomaniak

**Unsent working draft.** Review the scope and search for related discussions before deciding whether to submit. The material below can be shortened for an issue.

## Linux online-only folders with explicit release and restore

A Linux user with limited local storage wants to keep an uploaded archive visible next to local files. Selective exclusion removes folders from the local view. The proposed opt-in mode would retain names, hierarchy, logical sizes and availability in a single tree. The first file-manager integration would target Nemo.

Users would release only verified local copies and manually restore a folder when needed. Previewers and indexers would never pull content implicitly. A provider outage would pause the affected root before change detection. Ordinary sync must remain unaffected when this mode is disabled.

The preferred direction is to extend the existing desktop client and reuse its sync, authentication and transfer paths. A Linux filesystem provider and a thin host-side extension are candidates. We have no working backend or benchmark results yet. Automatic hydration, pinning and streaming would be out of scope initially.

## Questions for maintainers

1. Does this overlap with a planned Linux provider, and which integration branch would suit a feasibility review?
2. Which revision and content evidence can authoritatively protect local release? Where should a provider outage fence off local deletion detection?
3. Would a Linux provider based on FUSE 3 be acceptable to explore, subject to packaging and recovery tests? Are there preferred alternatives?
4. Is there a supported file-manager integration channel or an expected packaging model for a separately loaded Nemo adapter?
5. Would a small proposal or isolated metadata prototype be the most useful first review unit?
