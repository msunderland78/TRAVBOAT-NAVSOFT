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
overwrites. Live databases, charts, application profiles and credentials are not
shared. A share outage affects transfers; OpenCPN still uses local storage.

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
