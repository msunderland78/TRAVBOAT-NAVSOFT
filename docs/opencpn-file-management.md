# OpenCPN files and navigation objects

The Route & Mark Manager is the stacked-pages button on OpenCPN's left toolbar.
Its Routes, Tracks and Marks tabs manage objects already loaded in the application.
A GPX file in `/exchange` is a separate saved file: transferring it does not import
it, and deleting an application object does not remove its exported file.
The [recovery and file test](testing/2026-12-05-recovery-and-files.md) records the
operations actually exercised on OpenCPN 5.14.2. All inputs and outputs remain off.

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
- **Layers:** present in the manager, but layer import/visibility behavior has
  not been exercised here. It remains a separate workflow to test if needed.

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

An object backup does not include charts, application preferences, service
configuration, credentials or certificates. A stopped full-stack archive was also
created before the reboot, copied off the Pi and hash-verified. Neither creating
that archive nor inspecting a `.bkp` proves a restore procedure. A disposable
restore/rollback drill remains open; never overwrite the live database while
OpenCPN is running.
