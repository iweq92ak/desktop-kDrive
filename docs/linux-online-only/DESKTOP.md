# Nemo and desktop behavior

**First surface.** Nemo presents availability and actions. The desktop app provides root configuration, storage information, progress and recovery. The filesystem layer supplies real visible entries even when the Nemo extension is absent.

![Illustrative Nemo listing with four states and a proposed restore menu](figures/nemo.svg)

## Example lifecycle

<!-- steps -->

| State | Visible in Nemo | Local content | Available action |
|---|---|---|---|
| Before upload | Archive.mp4 · 7 GB | Complete | Release blocked |
| Upload verified | Archive.mp4 · 7 GB | Complete | Free up space |
| Online only | Archive.mp4 · 7 GB | Metadata only | Download now |
| Restored | Archive.mp4 · 7 GB | Verified copy | Open and edit |

The steps illustrate the intended UI. Selecting a state in the handbook never changes a file.

## Actions by selection

| Status | Primary action | Why another action may be disabled |
|---|---|---|
| Local and verified | Free up space | Re-check the revision and writers before removing bytes. |
| Online only | Download now | No local content to release. Ordinary open never fetches it automatically. |
| Upload pending or changed | Show sync status | The remote object has not been verified against current bytes. |
| In progress | View progress | Avoid issuing a conflicting operation. |
| Mixed | Review selection | Show counts and reasons before starting eligible members only. |
| Error, stale or disconnected | View details | No risky action until the backend can validate current evidence. |
| Excluded or outside a configured root | No online-only menu | Preserve existing exclusion behavior. |

**Example.** A folder has eight verified files, one upload in progress and one open writer. Show “8 eligible, 2 skipped” before acting. After execution report actual results again. If one more file changed, the final count can be seven. Show the real amount reclaimed independently from the logical total.

## Copy for review

| English | German | When shown |
|---|---|---|
| Free up space | Speicherplatz freigeben | Eligible selection |
| Download now | Jetzt herunterladen | Confirmed online content |
| Sync status | Synchronisationsstatus | Current progress or failure |
| Online only | Nur online | Logical entry without local content |
| Still uploading. Keep the local copy. | Upload läuft noch. Die lokale Kopie bleibt erhalten. | Missing confirmation |
| Storage unavailable. Sync paused for this folder. | Speicher nicht erreichbar. Die Synchronisation dieses Ordners pausiert. | Provider failure |

Use labels in addition to icons and color. Support keyboard navigation and a clear disabled reason. Reuse upstream translations and conventions. Offer a web link only for a verified mapping. Exclude persistent pinning from this menu.

## Mode changes

- **Enable.** Explain local storage, provider requirements and the consequences of disconnecting. Start with a new, empty test location. Converting a live root requires a reviewed migration.
- **While active.** Show logical size, resident bytes and estimated temporary space separately. A queued command must not appear complete until the backend confirms it.
- **Disable.** Recalculate space for every missing item and temporary data. If recovery cannot fit, keep the current mode and show the shortfall. No silent exclusions. A safe export path needs its own review.
