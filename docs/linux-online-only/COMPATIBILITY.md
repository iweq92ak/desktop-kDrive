# Compatibility plan

**These are targets for future verification.** The baseline reflects a reported desktop environment. No row constitutes a claim of support, an installation requirement or a passing test.

| Environment | Priority | Verification | Status |
|---|---|---|---|
| Linux Mint 22.3 x86-64, Cinnamon 6.6.9, Nemo 6.6.3 | First acceptance | Normal and online-only trees, gestures, emblems, recovery, overhead | Planned |
| Ubuntu 24.04 LTS x86-64, without Nemo | Portability constraint | Desktop app and sync start without host module. Verify dependencies independently. | Planned later |
| Linux Mint with Nemo module missing or incompatible | Regression | No crash, normal client usable, unsafe operations unavailable | Planned |
| Same host with storage provider unavailable | Safety | Only active affected root pauses. Preserve evidence during boot and reconnect. | Planned |
| Wayland and X11 or XWayland where applicable | Session coverage | Menu interaction, focus, reconnection, dialogs and progress | Unverified |
| Other desktop file managers | Future | Nautilus, Dolphin or Thunar may need separate adapters. Reuse scoped backend contracts. | Deferred |
| Windows and macOS | Existing behavior | Check shared enums, protocol and sync changes against existing clients and CI | Regression only |

## Filesystem capability matrix

| Target | Questions to answer | Required fallback |
|---|---|---|
| Local Linux filesystem | Can the implementation preserve identity, open-file semantics, durable rename and conflict detection? | Disable the feature for an unsupported root. |
| Encrypted home with a 143-byte component limit | Do decoded names, temporary suffixes and multibyte names fit? | Keep the cloud name visible. Reject unsafe materialization without shortening or collisions. |
| File representation through FUSE 3 | Can the provider expose logical length, deny content access and survive an interrupted mount without a false empty tree? | Leave the candidate unselected until proven. |
| Removable storage | What if the source disappears mid-copy or a mount point is reused? | Never modify the external original. Direct import is out of scope. |
| Network, nested and already managed roots | Can non-overlap and lifecycle be guaranteed? | No opt-in until independently assessed. |

Query effective constraints at the target, including byte limits, path length and space for temporary names. The 143-byte case is a test vector, never a global limit. Distinguish the FUSE runtime that may run an AppImage from facilities needed by a new filesystem provider. One does not prove availability of the other.

## Packaging boundary

The host loads a compatible Nemo module. Keep its file-manager ABI and dependency checks separate from the desktop bundle. Do not assume a running AppImage can install or permanently expose an extension. Detect capabilities per scope, handle protocol skew, and verify uninstall with a missing or older module. Version negotiation and installation mechanism remain open.
