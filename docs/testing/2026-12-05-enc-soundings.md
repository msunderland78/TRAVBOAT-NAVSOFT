# ENC sounding display and chart-source repair

## Result

The owner reported fewer/absent soundings while viewing Traverse City harbor.
Removing the application cache from chart-source registration restored the
detailed ENC display with chart quilting enabled. Automatic inclusion of the
1:12,000 Traverse City harbor ENC was observed when zooming in. This is a chart
display check, not navigation-data or passage acceptance.

The initial view was approximately 1:1,400 and labelled OverZoom. Show depths
was enabled, display category was All, vector zoom weighting was zero, and
SCAMIN/additional-detail settings matched earlier saved evidence. The initial
checkbox appearance was ambiguous; rounded chart-bar buttons and the displayed
quilt showed that quilting was active. Temporarily selecting single-chart mode
restored the original harbor chart's soundings and pier detail.

The configured source `/home/ubuntu/.opencpn` incorrectly included generated
`SENC/*.S57` files. A chart-bar tooltip directly identified a cached
`US4MI2KQ.S57` as an available chart; it was participating alongside the proper
harbor ENC. This cache directory is for application-generated files, not a chart
library. Only its source registration was removed; the directory, caches,
settings, objects and downloaded chart files were retained.

## Change and recovery

Removed that directory in Options → Charts → Chart Files, then used Rebuild
Chart Database. Scanning completed and wrote an index without cache-source paths,
but OpenCPN exited unexpectedly before saving its revised source list. No OOM
was reported. The exact cause of that exit is unresolved; it must not be counted
as a clean rebuild/restart pass. A public
[5.14 chart-rebuild crash report](https://github.com/OpenCPN/OpenCPN/issues/5296)
describes similar symptoms, but does not establish this instance's cause.

With the application process verified absent, saved another protected settings
snapshot, removed only the cache directory registration from `opencpn.conf`,
renumbered the seven retained source entries, and set `ChartQuilting=1` and
`canvasQuilt=1`. Normal start from the desktop shortcut recovered the application;
the safe-restart prompt was answered with Normal start to preserve the working
graphics/plugins. The container itself was neither restarted nor replaced.

The window was maximized again and Center view returned to Traverse City.
The dense soundings and detailed harbor breakwater/pier geometry were visible
with quilting. Zooming from approximately 1:72,000 to 1:9,000 changed the active
chart mix and selected the 1:12,000 `US5MI57M` harbor chart automatically.
Current view was left at approximately 1:9,000. Actual feeds remain disabled.

## Checks and limitations

- Original chart files and all navigation-object rows matched their before hashes;
  database quick check passed. Container ID/start time were unchanged.
- The rebuilt chart index contains no `/home/ubuntu/.opencpn/SENC/` paths.
- Proper downloaded/original source folders and the new empty RNC destination
  remain registered. No chart file was deleted or merged.
- Container health returned to healthy after Normal start. No host reboot,
  new graphics configuration or package/image change occurred.
- No full chart-index rebuild repetition was attempted after recovery. The
  unexpected exit remains an operational follow-up for bulk chart ingestion.
- Repository `make check` and whitespace checks passed; five exchange tests
  passed and five existing browser tests were skipped on this Mac without their
  optional dependency. No new browser protocol acceptance test was run.

Private screenshots, source inspection and before/after data are under
`local/validation/2026-12-05-enc-soundings/`. Protected settings snapshots are on
the host in `config/enc-soundings-before-20261205/`. Do not re-register the cache
directory as a rollback. The source charts remain available for a clean index.

## Overlapping catalog inventory

This is the initial inventory. The owner subsequently authorized and completed
[shared-library consolidation](2026-12-05-enc-library.md); the proposed status
below describes the earlier checkpoint.

The owner asked whether Michigan and Great Lakes downloads share one copy.
Actual `US_MI` contains 499 base charts and `US_REGION13` contains 295. They share
150 chart IDs, and all 150 pairs of `.000` files are byte-identical (27,238,724
duplicate base-file bytes, excluding companions). Neither folder is redundant:
both also contain unique cells. Counts describe current disk contents, not a
freshly downloaded catalog's advertised size.

The [upstream downloader source](https://github.com/OpenCPN/OpenCPN/blob/master/plugins/chartdldr_pi/src/chartdldr_pi.cpp)
checks local chart IDs/update metadata within each catalog's chosen destination.
A shared NOAA ENC destination with New/Updated selection is the proposed way
to avoid separate copies from overlapping catalogs. This source inspection used
upstream master, not a rebuilt installed plugin. Consolidation and a live shared-
destination catalog test have not been performed. Preserve complete ENC update
chains/companion files and choose revisions by edition/update, not filenames
alone, before any migration. Geographic overlap between different chart IDs is
intentional; keep the harbor and regional charts.

The [quilting manual](https://www.opencpn.org/wiki/dokuwiki/doku.php?id=opencpn:manual_advanced:charts:quilting)
documents automatic larger-scale selection on zoom and separate raster/vector
quilts. The [chart installation reference](https://opencpn.org/wiki/dokuwiki/doku.php?id=opencpn:manual_advanced:charts:chart_install)
describes the generated SENC cache. The pending legacy RNC archive remains a
separate import task; neither its coverage nor its rendering has been verified.
