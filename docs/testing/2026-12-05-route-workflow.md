# OpenCPN route editing and persistence — 2026-12-05

Scope: workbook Step 05, following the [route creation checkpoint](2026-12-05-route-creation.md).
The owner requested continued work and explicitly authorized the existing direct
VNC control script after automated Mac viewer clicks proved unreliable. The
script sent authenticated pointer/keyboard events through the existing SSH
tunnel to the same 1600×900 desktop. These are application UI tests, with native
TigerVNC and Firefox visual comparisons; they do not replace hands-on client
workflow ratings or physical Mac mouse-wheel testing.

After the tests, the owner was asked to try pan/zoom, mouse-wheel zoom and route
properties in TigerVNC and Firefox, then rate each on the workbook's 1–5 scale.
The response was **“5 ... I think it is working properly.”** Record this as a
5/5 assessment of the current Mac route workflow with no problem reported;
separate numeric ratings for each client were not supplied. This is new workflow
feedback, distinct from the earlier software-baseline and GPU comparisons.

## Route workflow

| Check | Observed result |
| --- | --- |
| Move a waypoint | PASS: dragged `BENCH-03`; read-only database comparison confirmed its coordinates changed and the other four did not. |
| Insert/delete | PASS: inserted temporary `NM001` on a route leg, verified six ordered points, then deleted that test point. Five remained, with no standalone marks. |
| Rename/save/reopen | PASS: saved `BENCH-OPENCPN-01-EDITED`, reopened Properties to verify, then restored `BENCH-OPENCPN-01`. |
| Application export | PASS: Route Manager exported `/exchange/BENCH-OPENCPN-01-export.gpx`. Names/order matched the database; maximum coordinate rounding difference was below 1e-8 degrees. |
| Import copy | PASS for geometry: imported a copy of that actual export with a distinct route name and fresh route/point GUIDs. Both routes retained five matching names, coordinates and ordering. |
| Planned-speed round trip | DEGRADED: original 5.0 knots became 6.0 knots in the imported copy. The export omitted `opencpn:planned_speed`; 6.0 knots matched the application default. |
| Speed correction | PASS: changed the copy to 5.0 knots through Properties. Both then displayed 1.6 NMi and 19m13s estimated duration. This correction does not make the original export lossless. |
| Client comparison | PASS for visual comparison: TigerVNC and Firefox showed matching route Properties, names/order, displayed coordinates and nautical-mile/knot units. Exact coordinate comparison used the database and GPX; UI coordinates are rounded. |

The original route is visible. `BENCH-OPENCPN-01-IMPORT` is retained but hidden
to avoid a duplicate overlay. Both remain inactive. No database was edited
directly, and the original pre-edit database was backed up with SQLite's backup
API before changes. The temporary waypoint was the only point deleted.

The speed omission is an observed export/import limitation, not a diagnosed
upstream root cause. Until resolved or explicitly accepted, check planned speed
and estimated duration after import. This test corrected the copy in the app;
it did not alter the exported file to conceal the loss.

## Display and restart checks

Changed depth units from feet to metres, unmaximized/resized the window to
1407×750 at (45,72), and saved the route view. Other displayed units remained
nautical miles, knots, degrees/decimal minutes, UTC and true bearings. Connections
was visibly empty. Day, dusk and night modes rendered; the cycle returned through
dusk to day. This is a functional mode check, not nighttime readability acceptance.

1. Normal application quit completed in 1 second. Relaunch used the installed
   launcher in the existing desktop session; application health returned in
   approximately 3 seconds. Both routes, selected settings and all five chart/index
   hashes matched the stopped-state snapshot.
2. Validated the existing Compose configuration, then restarted only
   `opencpn-desktop` and `opencpn-web`, with no build or recreation. Both returned
   healthy in approximately 13 seconds. Route data, planned speeds, chart paths,
   the five hashes, metre preference, outer window geometry and view center/scale
   persisted. SQLite quick check returned `ok`.
3. Two internal canvas-size fields differed across the container restart:
   1395×692 became 1405×726. The outer window geometry persisted and the ready UI
   rendered correctly. This was not a byte-for-byte settings match.
4. Restored feet, daylight and a maximized window; centered the original route.
   A final normal quit/relaunch flushed and verified these restored preferences
   and both routes. Saved frame-position fields changed from (-5,22) to (0,51)
   while the maximized flag and 1600×873 frame size persisted. The final chart
   screenshot shows the maximized view and all five labels.

Authenticated RFB wheel-up/down events visibly changed chart scale from 1:7500
to 1:5800 and back. This verifies server wheel handling, not either client's
physical wheel/trackpad behavior. Both viewers reconnected after the container
restart and displayed matching route properties. No whole-workflow timing or
client-specific interaction benchmark was performed.

## Preserved runtime and evidence

The selected runtime source remains
`a2b1dde5540fb5d3a3cb7bf93edfafb6588c8da5`; no package, image, device permission,
network, SSH/TLS trust or deployment selection changed. The parent navigation
service remains active/enabled and the proof remains inactive. Preserve
`OpenGL=1`, `SmoothPanZoom=1`, `OpenGLExpert=1`, `UseAcceleratedPanning=0` and
Xfce compositing off. DataConnections remains empty; no route activation,
navigation feed, replay or physical output was enabled.

Private evidence is in ignored `local/validation/2026-12-05-route-workflow/`:
intermediate/final SQLite snapshots, exported/imported GPX, settings/hash
comparisons, restart timings, health evidence and screenshots. The actual export
SHA-256 is `7e2ca8fdce4447a5cf726fb32c14fded8b8a5cffaa3e2fc1406015315047bf0a`.
The application HOME contains
`.opencpn/bench-route-backup-2026-12-05/navobj-before-edits.db`; durable navigation
objects remain in `.opencpn/navobj.db`, settings in `.opencpn/opencpn.conf`, and
chart indexes/cache in the same persistent HOME. The existing writable exchange
mount holds the GPX files outside HOME. Charts remain mounted read-only.
Coordinates, credentials, captures and backups are not committed.

Documentation validation: `make check` and `git diff --check` passed. The scaffold
check validates repository boundaries, exclusions, links and shell syntax; the
application results above come from the separate bench observations.

The current Mac route workflow has positive owner acceptance. Step 05 still
needs disposition of the speed round-trip limitation and any remaining selected
chart/offline tasks. Raster behavior was not tested; the installed fixtures
are ENCs. qtVlm packaging terms and installation follow that checkpoint. Full
offline startup/WAN-loss, broader clients/VPNs, host reboot, restore, rollback
and combined soak remain later workbook work. No software or boat gate is closed
by this record.
