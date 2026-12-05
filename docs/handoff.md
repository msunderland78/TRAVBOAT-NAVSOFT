# Navigation session handoff

Updated: 2026-12-04.

## Current implementation checkpoint

The owner authorized implementation and chose MacBook testing first. The Pi was
accessed with existing SSH keys and strict host-key checks. After a permission
failure, the owner authorized its GLOBAL.env password for sudo only; no Docker
group, sudoers, SSH trust, host routing or VPN change was made.

Pi 5 Model B Rev 1.1, Ubuntu 26.04.1/ARM64, kernel 7.0.0-1024-raspi, Engine
29.10.1, Compose 5.8.1 and NVMe storage are now directly verified. See the
[bench record](testing/2026-12-04-desktop-probe.md) and parent inventory for evidence.

OpenCPN 5.14.2 is now running from child source
`3d954bd41bf695784d5166f9433c6bdc5109673d`; parent service source is
`40789132e10e3efebfdb8c0701d3e09da9163730`. See the complete
[application bench record](../deployment/opencpn/README.md) for image IDs,
package pins, failed experiments and focused results. The Ubuntu 26.04 app
container built but stalled before displaying its main window. The selected
Ubuntu 24.04 ARM64 app container displays its About dialog and Traverse City ENC
charts. Host Ubuntu remains 26.04.1. The health check now requires a managed app
window as well as X/session/process existence; it does not prove responsiveness.

Parent `navigation.service` is active/enabled for `nav-applications`.
`navigation-probe.service` is stopped/disabled with its HOME, unit and images
retained for rollback. Do not run both against the same access sockets. The
successful app has a separate durable HOME from both the empty proof and failed
26.04 profile. Exact paths/unit selectors are private in
`local/validation/2026-12-05-opencpn/deployment.json` and host settings. Containers
use UID/GID 1000, read-only roots, an internal bridge, no devices and no published
host TCP ports. SSH still forwards the same owner-only Unix sockets. OpenCPN's
built-in REST listener is internal only, not published/forwarded or paired.

The owner confirms reliable MacBook TigerVNC and Firefox use and that both
returned to the same windows and unsaved text after ten minutes away. Installed
metadata: TigerVNC 1.16.2, Firefox 161.0.1, Mac16,12 / 16 GiB / macOS 27.2.1.
The Mac-only single-operator transport is accepted for Step 05. Full G1 stays
open: iPad and observer capabilities blocked pending tests/implementation,
optional RDP deferred. The owner reports an iPad Air M4 on 27.2.1 for later
work. Detailed comfort/clipboard/timing and VPN paths remain open. Safari was
not tested. Existing URLs/password remain in ignored mode-0600
`local/navigation-test-access.env`; SSH remains key-based.

Four complete NOAA Traverse City / Grand Traverse Bay ENC exchange sets are
mounted read-only and indexed. The UI shows harbor details, coastline, labels,
symbols and soundings. About confirms 5.14.2; Connections is empty. A center-view
and repeated zoom exercise reached Traverse City at 1:35,000. Stopping the
service took 3 seconds with desktop exit 0; removing/recreating that desktop
returned healthy in 12 seconds. Maximized window, chart view/path, OpenGL-off
setting and all four SENC/index hashes persisted. Both containers had zero
restarts/no OOM, and native authentication plus verified TLS/WebSocket smoke
passed after recreation. OpenGL is disabled in the app; available GLX renderer
is Mesa 25.2.8 llvmpipe, not hardware acceleration. A resource spot check was
302.3 MiB / 6.58% CPU for desktop and 43.93 MiB / 0.01% for helper, Pi 57.3°C;
this is not a timed performance or soak result.

The proof was backed up while stopped immediately before app deployment; its
complete archive on the Mac matches the Pi SHA-256 recorded in the app record.
This does not prove restore of the new application profile. Failed 26.04
startup diagnostics and its stopped profile backup are retained privately.
No host packages were installed for debugging; temporary GDB dependencies were
extracted under the user's cache and are removed after diagnosis.

**Performance checkpoint:** the owner now confirms OpenCPN works in both Mac
clients but rates it 7–8/10, with similarly sluggish scrolling/zooming in each.
Record chart interaction as DEGRADED, not comfortable/accepted. Direct desktop
sampling measured baseline zoom median/worst 0.192/0.230 s; a short drag finished
at 0.597/0.692 s from input start (about 0.200 s after release, median). These are
instrumented local desktop observations, not client latency/frame-rate scores.
Smoothing alone made little difference; llvmpipe OpenGL used more CPU and did
not improve final redraw times, including a compositor-off comparison. See the
[full method and table](../deployment/opencpn/README.md). The original graphics
settings and committed launch wrapper are restored; charts display and inputs
remain empty. No image, host package, device, network or boot change was made.

**Next: GPU-backed chart comparison before accepting comfort.** The Pi exposes
V3D, but this TigerVNC 1.13.1 instance has no DRI3/render-node option. Evaluate a
pinned ARM64 server with GPU support in an isolated comparison; verify V3D in
the actual app renderer, retest chart correctness, Mac interaction and
persistence, and retain the working baseline for rollback. The owner anticipates
radar/AIS later. Radar transport/selection stays in RAYMARINE-RADAR; no input or
plugin test is enabled early. Do not infer practical navigation readiness or
Pi hardware insufficiency from this CPU-rendered bench.

The five-waypoint `BENCH-OPENCPN-01` edit/export/import and route persistence,
day/night and remaining timing/comfort tests remain open. Do not count Step 05
or G2/G3 complete yet.

qtVlm 6.0.1 remains downloaded/static-inspected on the Mac only; AArch64 and hash
are recorded, with no execution or Pi installation. Its packaging/redistribution
terms remain unresolved; see [qtVlm preparation](../deployment/qtVlm/README.md).
GRIB/polar, host reboot, full offline/WAN-loss startup, restore, rollback and
24-hour soak remain open. All navigation inputs, replay and outputs stay
disabled; actual boat integration is last.

## Historical planning checkpoints

The following sections describe earlier documentation-only work and initialization;
the implementation checkpoint above supersedes their NOT RUN statements.

## Implementation workbook checkpoint

The owner endorsed the high-level goals and requested a separate step-by-step
implementation, test and validation plan. The new
[workbook](implementation-workbook.md) provides Steps 00–14, future commands with
execution locations, expected results, troubleshooting, usability/performance
targets, recovery/rollback, a 24-hour soak and explicit milestone gates. Its
[test-record template](testing/test-record-template.md) captures failed/degraded
experiments as well as passes. All execution steps remain NOT RUN.

The updated owner priority is software usability first, with actual navigation
data last. Steps 00–12 keep all navigation inputs disabled; Step 13 adds isolated
synthetic/replay only after software acceptance; Step 14 is actual feed/USB/boat
integration. The design's phase order and acceptance interpretation, roadmap and
parent context now follow that sequence. Desktop architecture remains proposed;
no BOATPI5 connection, implementation assets or runtime tests were performed.

Documentation validation passed in both repositories. The child check covered
63 local documentation links and shell helpers; all seven future shell examples
in the workbook also passed `bash -n` without execution. The supplied Gemini
file's SHA-256 still matches the original. These are documentation checks, not
host/application/client acceptance results.

## Design planning checkpoint

The owner clarified that the Webtop reference is a Google Gemini response and
requested research and a detailed future implementation plan only. The completed
[deployment plan](deployment-plan.md) proposes separate persistent ARM64 desktops,
VNC/noVNC sharing one session per app, and an optional xrdp VNC gateway. It compares
Webtop/Selkies and other alternatives, records current package evidence, and
defines phased implementation, acceptance tests, backup/rollback, network/USB
data handling, native qtVlm mobile use, and later SMB/NFS storage.

The owner already provides Tailscale and Cisco DMVPN on dedicated hardware outside
BOATPI5. No VPN service on the Pi is proposed. This context is recorded in the
parent separately. [ADR 0001](decisions/0001-navigation-desktop-containers.md) is
proposed. Its recommendations have not been deployed or tested on the Pi.

OpenCPN 5.14.2 ARM64 packages were found in the Ubuntu 24.04/26.04 PPA indexes.
qtVlm lists a 6.0.1 Bookworm/Pi 5 64-bit archive on one download page while another
still lists 5.12.28; the downloaded manual identifies version 6.0.0. The plan
records this discrepancy and packaging/license, graphics, and client validation
gates. No navigation binaries were executed and BOATPI5 was not contacted. The
original Gemini file remains unchanged; downloaded reference material is not committed.

## Historical initialization state

`TRAVBOAT-NAVSOFT` is initialized as an independent repository on `main` at
`PROJECTS/OpenCPN-qtVlm`, with Gitea origin
`https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT.git`.
The remote was empty at initialization. GitHub synchronization remains with the
owner. The overall repository continues to ignore this entire child directory.

The scaffold provides README/agent instructions, application deployment and
configuration folders, integration/operations/roadmap notes, secret/data
exclusions, and local check/commit/sync helpers. The parent registry and context
are updated separately in `TRAVBOAT-OVERALL`.

The owner-supplied `Deploy OpenCPN on Ubuntu Webtop.txt` is unchanged. Its source
provenance is separate from the Codex-authored scaffold. It is an unverified
reference evaluated by the deployment plan, not an accepted installation procedure.

BOATPI5's Raspberry Pi 5, 16 GB RAM, Ubuntu Server 26.04, configured Docker and
Compose, and existing workstation SSH public-key access are owner-reported.
The parent's `GLOBAL.env` has the relevant BOATPI5 and Gitea keys. No values were
copied into this repository. No SSH session, host changes, application deployment,
chart installation, marine input, or browser/graphics test was performed.

## Validation and synchronization

`make check` passed: independent repository root, 17 required files, secret/data
exclusions, local documentation links, and shell syntax. The parent `make check`
also passed for all six registry entries. The supplied guide's SHA-256 still
matches its original value recorded in [operations](operations.md).

The initialization scaffold was pushed to Gitea and its `main` commit verified at
`8bed8efd13349c524c185de4285fcc8bb8651325`. The parent registry/context update was
separately pushed and verified at `0c49336cbc77627a74b7ff2e2859a83dbaa790ca`.
This handoff update follows those verified checkpoints; recheck current refs at
the next session. Generated commits have CODEX author/committer identity and the
AI trailer. The unchanged supplied reference was imported separately, retaining
the owner's author identity with CODEX as committer and a co-author disclosure.

Initial synchronization used the parent's documented smart-HTTP fallback through macOS
curl with TLS verification enabled, expected-old-SHA checks, successful server
unpack/ref status, and Gitea API verification.

A later 2026-12-04 retest succeeded after starting `codex --no-daemon resume`
inside VS Code. Normal authenticated Git ref checks, fetches, and push dry-runs
passed for both repositories with TLS verification enabled. A temporary askpass
helper read only the existing Gitea token without exposing or persisting it.
The command process now runs directly under VS Code instead of the old shared
daemon. CLI/VS Code restarts alone had left that daemon running.

The shared daemon was subsequently repaired on the same date. A direct
`command/exec` probe through its Unix WebSocket reproduced the TCP/Git failure;
`thread/loaded/list` reported no loaded sessions. Running the supported
`codex app-server daemon restart` from the working VS Code terminal replaced
the serving process. The same probe then connected successfully, and authenticated
Git ref checks, fetches, and push dry-runs passed for both repositories through
that daemon, with TLS verification enabled. CLI and daemon versions were both
0.174.0. This tested daemon execution directly without starting a model turn.

Normal daemon mode now works; use `codex --yolo` or `codex --yolo resume` for
the owner's requested permissions. `--no-daemon` remains a diagnostic fallback,
not the required startup. The exact OS permission/filter reason for the old
process's failure is not established; no trust, credential, global Git identity,
firewall, or Codex configuration change was needed. `make sync` requires protected
authentication separately from `GLOBAL.env`. See [operations](operations.md) and
the parent's shared Git guidance. No BOATPI5 access or changes were part of this repair.

## Next useful work

Compare actual GPU-backed chart rendering to the recorded CPU baseline, then
complete the OpenCPN chart/route operator exercise and remaining Step 05 tasks
using the running application and existing Mac logins. Preserve the scoped
Mac-only checkpoint and broader open client requirements. Review both Git
states and the recorded deployed revision before changing services. Actual
navigation feeds remain the final campaign, after software acceptance.
