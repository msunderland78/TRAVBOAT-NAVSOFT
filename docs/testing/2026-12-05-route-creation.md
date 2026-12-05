# OpenCPN route creation checkpoint — 2026-12-05

Scope: workbook Step 05, partial item 6, on the existing isolated GPU bench.
The owner requested reopening SSH/VNC/browser access and authorized Codex to
create the five-waypoint test route for review. All navigation inputs and outputs
remain disabled. This record does not close Step 05 or a software acceptance gate.

Subsequent work completed editing and restart tests; see the
[route workflow record](2026-12-05-route-workflow.md). The NOT RUN entries below
describe this earlier creation checkpoint.

## Existing runtime and access

Key-based SSH with strict host-key checking succeeded. The two documented Mac
loopback ports had no listeners; `python3 scripts/nav-tunnel.py` reopened the
existing socket forwards without a duplicate listener. The tunnel and both
viewers were left open. Credentials remained in ignored files and were not
printed or committed.

`navigation.service` was active/enabled, `navigation-probe.service` inactive,
and both `nav-gpu-bench` containers healthy. The UI showed OpenCPN 5.14.2.
The runtime remains the selected source
`a2b1dde5540fb5d3a3cb7bf93edfafb6588c8da5`; no build, deployment, restart,
device mapping, network, certificate-trust or package change was made.
This session did not repeat the full host/package inventory or renderer benchmark.

## Observations and results

| Check | Result and limit |
| --- | --- |
| Native and browser reconnect | PASS: TigerVNC and Firefox displayed the same existing desktop. |
| Automated pointer interaction | DEGRADED: automated clicks did not reliably operate remote controls, including the Object Query dialog. Keyboard zoom worked. The owner manually dismissed the dialog, confirming their mouse worked. Cause remains undiagnosed. |
| Route creation/import | PASS: a synthetic GPX fixture named `BENCH-OPENCPN-01` was imported into the running application with `opencpn --remote --open=/exchange/BENCH-OPENCPN-01.gpx`. |
| Waypoints | PASS: exactly five routepoints, named `BENCH-01` through `BENCH-05`, in that order. No pre-existing routes or standalone marks were present before import. |
| Visual comparison | PASS: all five labels and matching route shape/order visible in both clients at the shared 1600×900 desktop resolution. Chart depths displayed in feet and the scale bar in nautical miles. Full properties/units comparison remains open. |
| Saved application data | PASS: read-only inspection of `~/.opencpn/navobj.db` confirmed one route/five points, matching the fixture names, coordinates and ordering; SQLite quick integrity check returned `ok`. |
| Restart persistence | NOT RUN: database storage does not prove application/container restart persistence. |
| Manual edit, rename, reopen, export and reimport | NOT RUN: the staged GPX is a generated import fixture, not an application export. |
| Isolation/settings | PASS: saved DataConnections remains empty; `OpenGL=1`, `SmoothPanZoom=1`, `OpenGLExpert=1`, `UseAcceleratedPanning=0`. No route activation or output command was issued. |

The GPX is explicitly described as a synthetic software bench route, not for
navigation. Its coordinates and screenshots remain private. CLI support was
checked against the installed `opencpn --help` and the
[official programming manual](https://opencpn-manuals.github.io/main/opencpn-dev/troubleshooting.html).
The initial help invocation returned status 255, so the read-only precheck was
run separately; the actual GPX import returned zero and was verified visually
and in the database.

## Evidence and recovery

Ignored Mac evidence: `local/validation/2026-12-05-routes/`, including
`BENCH-OPENCPN-01.gpx`, prechecks, import output, database verification and
TigerVNC/Firefox screenshots. The source GPX SHA-256 is
`555d4275585d202122b6a53726fcd360c5bb87e2a0c8b7acdc925cc1d7b1defa`.
The existing writable `/exchange` mount holds the imported fixture.
Before import, SQLite's backup API copied the live database to the private
application HOME under `.opencpn/bench-route-backup-2026-12-05/`.
No database files were edited directly. No restore test was performed.

Continue using the existing route: move one point, insert/delete one, rename/save,
reopen, export through OpenCPN to `/exchange`, import a distinguishable copy and
compare properties in both clients. Then deliberately restart the application
and container and verify persistence. Preserve the working GPU settings and
disabled feeds. Day/night, broader client gates, qtVlm, offline/recovery and soak
remain open as listed in the [roadmap](../roadmap.md).
