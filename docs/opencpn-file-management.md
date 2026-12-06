# OpenCPN files and navigation objects

The Route & Mark Manager is the stacked-pages button on OpenCPN's left toolbar.
Its Routes, Tracks and Marks tabs manage objects already loaded in the application.
A GPX file in `/exchange` is a separate saved file: transferring it does not import
it, and deleting an application object does not remove its exported file.
The [initial object tests](testing/2026-12-05-recovery-and-files.md) and
[Finder/restore/layer tests](testing/2026-12-05-files-transfer.md) record the
operations exercised on OpenCPN 5.14.2. All inputs and outputs remain off.

## Everyday object operations

- **Routes:** select a route, then Properties to review its waypoints and planned
  speed. Use Export selected to save a GPX. Leave the bench routes inactive;
  Activate/Go To are outside this file-management exercise.
- **Marks:** use New to enter a name, position and description. Export selected
  saves a standalone waypoint. Reimport of the identical test-mark GPX retained
  one mark in this bench; do not assume all external GPX files deduplicate.
- **Tracks:** select a track and use Properties to inspect its points/time or
  export it. The test uses invented static GPX, not a recorded voyage. Do not
  start recording or introduce a feed to exercise file management.
- **Visibility:** the eye/crossed-eye control changes chart display. Hidden
  objects remain in the manager and database. The test mark and track are hidden.
- **Layers:** use the Layers tab to import GPX as a temporary or persistent layer.
  Temporary layers disappear on application restart. Persistent layers reload
  from `.opencpn/layers`; their objects are read-only in normal properties.
  Select a layer before changing **Show on chart** or **List contents**. The latter
  controls whether its objects appear in the other manager tabs. In the test,
  a hidden persistent layer reloaded visible: recheck these controls after restart.
  Deleting a persistent layer removes its internal layer copy and contents; the
  original GPX in `/exchange` survived. Keep that source file for recovery.

**Known track-import limitation:** importing the exported test track while that
track already existed produced two same-name entries. Deleting one left another
visible in the manager but removed the stored track; it disappeared after app
restart. Keep an exported GPX and avoid importing a track already loaded. Do not
delete an apparent duplicate until you have a verified backup. The test track was
restored from its export and survived a fresh normal close/reopen. The cause is
not yet established, and OpenCPN has not been patched.

Route GPX has a separate known issue: stock export omits the built-in 5-knot
speed, allowing import to adopt the receiver's default. Check speed after import;
the [explicit-speed helper](opencpn-display-and-exchange.md#planned-speed-in-gpx)
preserves confirmed speed in a separate export.

## Transfer files between this Mac and the Pi

### Finder share — preferred everyday path

In Finder press **Command-K** (Go → Connect to Server) and enter
`smb://<BOATPI5_IP>/OpenCPN-Exchange`. Use **Registered User** and the same BOATPI5
username/full password as direct VNC. The exact address and username are in
ignored `local/OPENCPN-ACCESS.md`. No SSH tunnel is needed. You can add the address
to Connect to Server favorites; this setup did not save the password in Keychain.

The share uses encrypted SMB3 on TCP 445 and permits only `192.168.0.0/16` sources.
The actual Mac negotiated SMB 3.1.1 with encryption/signing and displayed the
files in Finder. The parent owns the
[service and access policy](../../../docs/operations/navigation-smb.md).

| Task | Finder | OpenCPN |
| --- | --- | --- |
| Bring in a route/mark/track | Copy a GPX into OpenCPN-Exchange | Manager → Import GPX → `/exchange/<filename>.gpx`; inspect the result and route speed |
| Take an object to the Mac | Copy the saved GPX out of the share | Select object → Export selected → `/exchange/<unique-name>.gpx` |
| Save all navigation objects | Copy the `.bkp` out to an independent Mac backup folder | Manager → Backup → `/exchange/<dated-name>.bkp` |
| Organize files | Create folders, rename or copy files normally | Subfolders appear under `/exchange` in the Pi file chooser |

File transfer does not import objects. Finder's normal overwrite/delete operations
are available, with no configured server recycle bin; keep dated independent
backups. Unlike the CLI helper below, SMB does not validate GPX or prevent
overwrites. Live databases, application profiles and credentials are not shared.
The original ENC libraries stay outside the share; the owner-requested legacy
RNC library below is deliberately editable through Finder. A share outage affects
transfers; OpenCPN still uses the underlying local storage.

### Legacy NOAA raster chart library

The owner's approximately 5.7 GiB `NOAA_RNC.zip` is extracted and indexed as of
2026-12-05. In **OpenCPN-Exchange**, open **Charts → NOAA-RNC**:

| Folder in Finder | Purpose | Path in OpenCPN |
| --- | --- | --- |
| `Charts/NOAA-RNC/Archives` | Copy the completed downloaded archive here; retain it as the source | `/exchange/Charts/NOAA-RNC/Archives` |
| `Charts/NOAA-RNC/Charts` | Extracted raster chart files and their subfolders | `/exchange/Charts/NOAA-RNC/Charts` |

The supplied collection is in the **Charts → NOAA_RNC** subfolder. All 3,146
members passed archive CRC and independent disk-hash checks; three representative
files also matched when read through the Mac Finder share. The original ZIP and
`NOAA_RNC-extraction-20261205.json` manifest remain in Archives.

The extracted-chart folder is registered in **Options → Charts → Chart Files**.
Its **Scan Charts and Update Database → Apply** operation has completed.
Chart loading uses this chart-files page, not Route & Mark Manager's GPX import.
Only the `Charts` child is registered, so archives are outside the scan root.
The library contributes 2,106 indexed raster charts; 28 additional KAPs are
cover/index/notes/profile pages without map coordinates. Those files are retained.
Choose an available **blue chart-bar entry** to display raster charts; choose a
**green entry** to return to ENC. The representative Florida raster display passed.

The two folders live under the existing persistent exchange mount on BOATPI5's
NVMe; no new container mount or SMB export is needed. The host base is
`/srv/travboat-navigation/data/exchange/opencpn-v3d/Charts/NOAA-RNC`.
Both directories are owned by the existing desktop UID/GID 1000 and mode 0700.
Finder writes to this library can change or delete files OpenCPN reads, so keep
the source archive and use distinct subfolders for separate archive editions.

Extraction used the Pi's existing Python ZIP support as desktop UID/GID 1000,
with a staging directory outside chart scan roots and no overwrites. Approximately
447 GB remained free afterward. No new extraction utility was installed. For a
future archive, inspect its complete-copy state, format, expanded size and member
paths first; use a new staged destination, verify it, then scan the library.

These remain legacy charts with differing edition/correction dates. Four indexed
charts log unsupported/unknown datum warnings, identified in the
[extraction record](testing/2026-12-05-rnc-extraction.md). No collection-wide
accuracy/freshness or Elk/Torch Lake coverage is established. The Mac expansion
failure's cause is unknown; the copy on the Pi passes full integrity checks.
Private evidence is `local/validation/2026-12-05-rnc-extraction/`; the pre-scan
profile/index backup is host `config/rnc-extraction-before-20261205/`.

### Switch between ENC and raster

Two groups were created through **Options → Charts → Chart Groups** and saved
on 2026-12-05. Right-click in the chart, choose **Chart Groups**, then select:

| Selection | Keyboard shortcut with chart focus | Available charts |
| --- | --- | --- |
| **ENC only** | **1** | Shared ENC library; all raster charts excluded |
| **Raster only** | **2** | Extracted legacy NOAA RNC library |
| **All Active Charts** | **0** | Both registered libraries available for selection |

The menu and all three shortcuts were tested in the running desktop at Traverse
City. ENC only showed green chart-bar entries, Raster only showed blue entries,
and All Active Charts restored both. Both chart types rendered. **ENC only** was
left selected. These controls apply to the shared desktop seen in VNC and the
browser; use chart focus rather than a text field for shortcuts.

Groups filter available charts without deleting files or rebuilding the chart
database. ENC only includes `/home/ubuntu/Charts/ENC/Shared`; Raster only includes
`/exchange/Charts/NOAA-RNC/Charts`. Further charts scanned under these folders
belong to the corresponding group. If a future library uses another root, add
that folder to the desired group. All Active Charts makes both types available;
it does not merge vector and raster charts into one quilt.

The group definitions are saved in the persistent OpenCPN profile. No restart
test was needed or performed for this change. The chart index hash, logical
navigation objects, original bench charts and container identity/start time were
unchanged. Private screenshots/configuration evidence is
`local/validation/2026-12-05-chart-groups/`; protected prechange profile/index
backup is host `config/chart-groups-before-20261205/`.

Reference: [OpenCPN Chart Groups manual](https://www.opencpn.org/wiki/dokuwiki/doku.php?id=opencpn%3Amanual_basic%3Aset_options%3Acharts%3Achart_groups).

### ENC chart selection and overlapping catalogs

Keep **Chart Panel → Enable Chart Quilting** enabled. As you zoom in, OpenCPN
selects appropriate larger-scale charts, including installed harbor coverage.
The Traverse City 1:12,000 harbor ENC was observed joining the quilt on zoom.
Hover over the chart-bar buttons to inspect source, title and compilation scale.
Raster and vector charts form separate quilts; the installed RNC archive does not
automatically mix its pixels with the ENC display. See the
[quilting manual](https://www.opencpn.org/wiki/dokuwiki/doku.php?id=opencpn:manual_advanced:charts:quilting).

Add only actual chart libraries under Chart Files. Never register `~/.opencpn`
or its `SENC` directory: these contain application state/generated cache data.
That mistaken registration was removed after cached charts interfered with
soundings; see the [repair record](testing/2026-12-05-enc-soundings.md).

All 12 configured ENC catalogs download into **`/home/ubuntu/Charts/ENC/Shared`**:
Lake Michigan, Michigan, Virginia, Maryland, USACE inland, Great Lakes and Regions
2, 3, 4, 6, 7 and 22. The final recheck found 3,481 stored base files with unique
chart IDs and no nested `US_REGION` folders. The prior 1,532 complete cell sets
and their updates/companions were preserved during consolidation; those repeated
sets were byte-identical. Later owner downloads account for the larger library.
The raster library stays in its separate Finder folder described above.

The downloader settings matched the pre-chart-group backup exactly. Some
**Local path** rows include the catalog XML filename, for example
`.../Shared/13Region_ENCProdCat.xml`; others show just Shared. The plugin fills
these labels differently when loading or updating a catalog. The XML filename
is not a download subfolder. **Edit → Proposed chart installation directory**
shows the actual destination. The inspected Lake Michigan entry remains Shared.

In **Chart Downloader**, select a catalog, **Update** its catalog, then download
the **New/Updated** selections. Already-current overlapping charts are recognized
in the shared folder: all six retained catalogs showed zero new/updated entries
after consolidation. A deliberate manual selection can still redownload a chart
to the same destination. This does not prevent downloading distinct harbor and
regional chart IDs whose footprints overlap; those supply different detail.

When adding another predefined **NOAA ENC** catalog, select the desired state,
region or Coast Guard district normally. Its **Proposed chart installation
directory** now defaults directly to the shared path above, without a `US_REGIONxx`
or state suffix. Region 3, Maine and Region 8 were verified in the actual Add Catalog dialog.
Click OK, update the catalog and download its New/Updated charts. No directory
override is needed for those sources. Custom sources, other providers/formats and
USACE overlays retain their own defaults; check their proposed destination.

This behavior comes from a persistent per-user source-list override, covering
65 NOAA ENC choices plus the standard USACE ENC catalog. Simply changing the
plugin's base folder did not prevent suffixes. On an OpenCPN upgrade, regenerate
the override from the new packaged definitions as described in the
[maintenance record](testing/2026-12-05-enc-defaults.md#maintaining-the-override).
Register only Shared under Chart Files, alongside the RNC Charts folder. Do not
register the broad HOME, Charts parent, or application cache.

Old folders are retained outside chart scan roots in the protected host rollback
directory `config/enc-library-before-20261205/`. Original read-only bench charts
remain untouched but are no longer separately indexed. The
[migration record](testing/2026-12-05-enc-library.md) describes verification and
rollback. Region 4 has a separate rollback under `config/enc-defaults-before-20261205/`.
All prior indexed charts were retained in the recorded migrations. The final
closeout has 3,413 indexed ENC paths versus 3,481 stored bases: 68 retained bases
need separate investigation. The earlier Region 4 checkpoint had 36 unindexed
bases before and after that migration; this is a historical subset.

### Keyed-SSH helper — retained fallback

The keyed-SSH helper uses the inspected exchange folder without opening a new
network service. Its private configuration is `local/navigation-exchange.json`,
based on [the example](../config/navigation-exchange.json.example). The existing
configuration records the host path and desktop UID/GID; do not substitute guessed
paths. The parent `GLOBAL.env` supplies only the required BOATPI5 connection keys,
read as data. Sudo handles the protected host folder; SSH remains key-based.

Run from this repository, replacing example filenames with your own:

```sh
python3 scripts/nav-exchange.py list
python3 scripts/nav-exchange.py put local/MyRoute.gpx
python3 scripts/nav-exchange.py get MyRoute-export.gpx local/MyRoute-export.gpx
python3 scripts/nav-exchange.py get MyObjects.bkp backups/MyObjects.bkp
```

For import, upload a GPX first, then choose **Import GPX...** in the manager and
open `/exchange/MyRoute.gpx`. Check the resulting name, geometry, visibility and
route speed. For export, save through OpenCPN to `/exchange/MyRoute-export.gpx`,
then download it with `get`. A browser file picker operates on the Pi desktop,
not the iPad/iPhone filesystem. This helper currently runs on the Mac.

Uploads accept UTF-8 GPX only, with no DTD/entity declarations. Downloads support
GPX and OpenCPN `.bkp` object backups. Each transfer is limited to 16 MiB; simple
filenames use letters, digits, dots, dashes and underscores. The helper refuses
overwrites, path traversal and remote symlinks, verifies SHA-256, and creates
private files. Choose a new filename for each revision. It does not import,
delete objects, upload backups or edit a running navigation database.

## Save an object backup

Choose **Backup...** in the manager, save a unique `.bkp` under `/exchange`, wait
for **Backup successful**, then download it. The inspected backup is a SQLite
navigation-object database. The final bench backup includes the hidden route,
mark and track as well as the visible route. **Export All Visible...** is not a
substitute for a complete object backup when objects are hidden.

The retained final file is `BENCH-OBJECTS-2026-12-05-final.bkp`, copied to ignored
`backups/opencpn/2026-12-05/`. Its integrity and all object rows match the live
database. Keep it alongside the individual GPX exports. The earlier file without
`-final` captures the track-import failure and is not the complete final backup.

An object backup does not include charts, application preferences, persistent
layer GPX files, service configuration, credentials or certificates. Keep layer
sources separately. A stopped full-stack archive was also created before the
reboot, copied off the Pi and hash-verified; it predates the new SMB service.

## Restore navigation objects

A disposable same-version restore now passes, including recovery of a deliberately
deleted test mark from the independently saved Mac backup. Every database row
matched, with two routes, one standalone mark and one three-point track. The live
desktop was untouched. This proves object recovery, not full host restoration or
upgrade/migration rollback.

The tested procedure, for a reviewed target profile:

1. Copy the wanted `.bkp` off the Mac and verify its checksum and SQLite integrity.
2. Close OpenCPN normally and verify its process has exited. Preserve the current
   stopped `.opencpn` directory for undo; omit the transient `opencpn-ipc` socket.
3. With the application stopped, replace `~/.opencpn/navobj.db` with the `.bkp`,
   owned by the desktop user and mode 0600. Preserve/remove any old `-wal`/`-shm`
   sidecars with the old database; never pair them with the restored file.
4. Start the same pinned application version. Check Routes, Marks and Tracks,
   including hidden objects, route speeds, database integrity and disabled feeds.
   Persistent layers need their own GPX files and visibility checks.
5. If recovery fails, close the app before returning the preserved compatible
   profile. Do not copy database files over a running OpenCPN instance.

Use this runbook on a disposable copy first. The full archive restore, image/state
upgrade rollback and duplicate-track-import investigation remain open. The
[official backup instructions](https://opencpn.org/wiki/dokuwiki/doku.php?id=opencpn:manual_basic:route_manager:navigation_data_backup)
and [layer reference](https://www.opencpn.org/wiki/dokuwiki/doku.php?id=opencpn:manual_basic:route_manager:layers_tab)
provide product context; the dated test record states the behavior actually seen.
