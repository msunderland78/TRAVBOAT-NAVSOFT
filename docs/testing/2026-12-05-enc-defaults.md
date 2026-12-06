# Shared defaults for new ENC catalogs

## Result

The owner found that Add Catalog appended `US_REGION03` even after selecting
Shared. Region 4 had downloaded into `Shared/US_REGION04`, creating 348 complete
duplicate chart sets alongside 103 new cells. The earlier manual directory
selection advice was insufficient for this workflow.

Installed a persistent per-user catalog definition override. All 65 predefined
NOAA ENC entries and the standard USACE inland ENC entry now propose exactly
`/home/ubuntu/Charts/ENC/Shared`. Actual Region 3 and Maine selections in Add Catalog
confirm the path without a suffix or a directory-picker action. Neither prospective
catalog was added or bulk-downloaded by the agent. The other 31 catalog definitions,
including USACE overlays, other providers and formats, retain their original paths.

Region 4's configured destination is corrected and its files consolidated. The
active library has 1,532 unique complete cell sets and zero duplicate IDs. All
1,496 chart IDs indexed immediately before this correction remain indexed, now
without nested Region 4 paths. Thirty-six stored base files were already absent
from that prechange index; their files are retained for investigation.

## Implementation

The installed package supplies
`/usr/share/opencpn/plugins/chartdldr_pi/data/chart_sources.xml`, with 97 catalog
definitions. The [upstream definitions](https://github.com/OpenCPN/OpenCPN/blob/master/plugins/chartdldr_pi/data/chart_sources.xml)
include individual region/state directory suffixes. The
[plugin loader](https://github.com/OpenCPN/OpenCPN/blob/master/plugins/chartdldr_pi/src/chartdldr_pi.cpp)
prefers a private `chartdldr_pi-chart_sources.xml` when present. Source inspection
used upstream master; the final behavior was verified in the installed 5.14.2
application, without changing its binary or packages.

The new [generator](../../scripts/shared-enc-catalogs.py) reads the actual packaged
definitions, changes only selected directory values, and creates a new override
candidate. It matches NOAA HTTPS `/ENCs/` URLs and the exact standard USACE catalog
URL. It preserves catalog names, URLs, hierarchy and all other fields. The installed
USACE definition has no type field; the exact URL identifies that supported entry.
The generator rejects invalid paths, DTD/entity declarations, unsupported selected
entry structure and overwriting an existing output. Real settings/XML remain private.

The override is installed at `/home/ubuntu/.opencpn/chartdldr_pi-chart_sources.xml`,
UID/GID 1000, mode 0600, inside existing persistent HOME. The host path is under
`/srv/travboat-navigation/data/opencpn-v3d/home/.opencpn`. No image, package, mount,
service, network or graphics change occurred. This is an application profile
customization; it does not require a new container build or parent ADR.

Closed OpenCPN normally before the Region 4 migration. Preserved the profile,
index, object database, shared status metadata and original source definitions.
All 348 duplicate cell directories matched byte-for-byte, including update chains
and companions; copied and verified the 103 new complete sets, merged per-cell
status metadata and retained the Region 4 catalog XML. The original Region 4
directory was moved outside scan roots into the protected rollback directory.
No conflicting chart editions needed selection. Updated only Region 4's saved
source path; all seven installed catalogs now point directly to Shared.

Normal startup and **Scan Charts and Update Database → Apply** completed. This
does not resolve or retest the earlier full-Rebuild Chart Database crash.

## Evidence and limits

- Hash manifests verify every original shared cell and every Region 4 cell,
  with one active copy per ID and UID/GID 1000 ownership throughout the library.
- The scan retains all 1,496 prior indexed IDs; no `US_REGION04/` chart paths remain.
- The real Add Catalog dialogs show Shared directly for both Region 3 and Maine.
  The packaged XML comparison verifies exactly 66 directory changes and preserves
  all 31 other definitions and every source URL. Invalid-path and existing-output
  negative checks pass against the generator.
- Navigation-object rows, database integrity and original read-only chart hashes
  match before/after. Disabled marine inputs and graphics settings are retained.
  The owner's newly enabled menu bar (`ShowMenuBar=1`) is retained.
- Desktop container ID/start time are unchanged and health passes. Only OpenCPN
  was closed/reopened. No host/container recovery or browser protocol test occurred.
- New-definition tests did not download Region 3/Maine charts. No claim is made
  that every stored chart renders. The old archive/import and qtVlm gates remain open.
- Repository `make check` and whitespace checks pass. Five exchange tests passed;
  five existing browser tests skipped for their unavailable optional Mac dependency.

Private evidence is `local/validation/2026-12-05-region4/`, including actual dialog
captures, full manifests, index comparisons and before/after object snapshots.
The packaged source SHA-256 is
`2ad93b821cf86dbd74a95d718747c36783344e99513670e7faac74b4c0b6c69c`;
the installed override SHA-256 is
`be41e507fe8d00192647f441901f75647cea30fb46c0692abab624baa3309102`.

## Final downloader recheck

After RNC import and chart-group creation, the owner asked whether the download
default had changed. Read-only inspection found all 12 configured catalog
destinations still exactly `/home/ubuntu/Charts/ENC/Shared`. The entire saved
ChartDnldr section matched `config/chart-groups-before-20261205/opencpn.conf`.
The override still has SHA-256 `be41e507fe8d00192647f441901f75647cea30fb46c0692abab624baa3309102`;
all 66 targeted ENC definitions specify Shared. Other definitions remain outside
the earlier override's scope.

Actual UI checks confirmed Shared in **Edit** for Lake Michigan and in **Add
Catalog** for prospective Region 8. Both dialogs were canceled without editing
or adding a catalog; Region 22 was reselected as found. No download or scan ran.
The Local path column can show either a directory or the catalog XML filename
within it. The inspected plugin's `AppendCatalog` uses the full catalog path
when loading an existing XML. Thus `/Shared/13Region_ENCProdCat.xml` is not a new
chart subdirectory. The Edit dialog is the direct destination check.

The expanded library has 3,481 `.000` files with 3,481 unique IDs, no duplicate
IDs and no nested `US_REGION` directories. Final closeout confirms 3,413 indexed
ENC paths; 68 stored bases remain unindexed for later investigation. Earlier
1,532/1,496/36 counts above describe the Region 4 checkpoint, before later owner
downloads. This recheck does not verify every subsequent update chain or chart's
rendering/accuracy. RNC and chart groups remain independent of download settings.

Private evidence: `local/validation/2026-12-05-downloader-recheck/`, with current
and pre-group settings, override checks, inventory and actual UI captures;
`local/validation/2026-12-05-closeout/state.txt` records the final index counts.

## Maintaining the override

The private override is a complete snapshot of the packaged source list. It
survives application/container restarts but shadows later packaged definitions.
When upgrading OpenCPN or its source definitions, copy the new packaged XML into
ignored storage and regenerate a fresh candidate, for example from this repository:

```sh
python3 scripts/shared-enc-catalogs.py \
  local/chart_sources.xml \
  local/chartdldr_pi-chart_sources.xml.candidate \
  --directory /home/ubuntu/Charts/ENC/Shared
```

Review all changed definitions and any upstream additions. Preserve the installed
override, then install the reviewed candidate into the same private profile path,
UID/GID 1000 and mode 0600. Reopen Add Catalog and verify a state and a region.
This generator does not migrate files or rewrite already-configured catalog paths;
handle those separately if their saved destinations differ. Custom catalogs and
unrelated providers/formats still require their own destination choice.

## Rollback

Protected host `config/enc-defaults-before-20261205/` holds the prechange settings,
chart index, object database, shared status, packaged source, generator, candidate,
migration manifest and complete original `US_REGION04` folder. An earlier failed
preflight created only backup/candidate inputs and is retained separately under
`config/enc-defaults-preflight-20261205/`; it made no active chart/profile changes.

To restore stock new-catalog defaults, rename the private override out of its
recognized filename and reopen Add Catalog. This intentionally restores suffixes;
existing catalog paths and charts remain unchanged. To reverse the Region 4 merge,
stop OpenCPN, preserve subsequent owner changes, restore the original folder and
compatible settings/index/status, and verify before removing any shared files.
Restoring the old object database is unnecessary and could discard later work.
This same-disk backup is not independent disaster-recovery evidence.
