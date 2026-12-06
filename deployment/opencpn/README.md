# OpenCPN deployment and bench record

**Owner stopping point, 2026-12-05:** OpenCPN work is paused; the working services
remain available. qtVlm stays on hold. No image rebuild/redeployment or restart
occurred at closeout. Both selected containers are healthy; the
[final handoff](../../docs/handoff.md#opencpn-stopping-point--2026-12-05) identifies
their exact image digests, active services, current charts and remaining work.

Application-data follow-up: shared ENC download defaults remain intact across
12 catalogs (3,481 unique stored bases, 3,413 indexed). The legacy RNC extraction
verified 3,146 files and indexed 2,106 raster charts. Saved ENC only / Raster only
groups and keys 1/2/0 are tested; ENC only is selected. See
[file/chart operations](../../docs/opencpn-file-management.md),
[RNC evidence](../../docs/testing/2026-12-05-rnc-extraction.md) and
[the downloader recheck](../../docs/testing/2026-12-05-enc-defaults.md#final-downloader-recheck).
Unindexed ENC bases, RNC datum warnings and full chart-rebuild exit remain open.

Current network profile: `online-20261205` / `navigation-online.yaml`, using the
existing fast-web settings and identical images. The desktop now has normal
outbound internet as requested; actual Chart Downloader catalog update passes.
No app/container restart or new inbound port was needed. See
[download evidence](../../docs/testing/2026-12-05-chart-download.md). Older selected
profile references below are historical where superseded by this network change.

File operations update: [Finder exchange and isolated object restoration](../../docs/testing/2026-12-05-files-transfer.md)
now pass on the existing desktop image. Parent Samba exports only `/exchange`;
no image, live desktop, chart, display setting or marine input changed. Temporary/
persistent layers were tested in a disposable clone, with visibility/list state
resetting on restart. Full archive/upgrade rollback remains open.

Current browser layer: [primary-framebuffer adapter](../../docs/decisions/0002-browser-primary-framebuffer.md),
release `fast-web-20261205`, profile `navigation-fast-web.yaml`. Only web was replaced;
the desktop/native image below is preserved. The selected web image is
`sha256:6d2d46a8bb78ffe47cf8fa2f1009f99e5ebaec98633cada2aa0d4a7b23a21dc2`.
The owner confirms browser pan/zoom is “Smooth again.” Read the
[measurements, authentication checks and rollback](../../docs/testing/2026-12-05-browser-performance.md).
Earlier browser capture/image descriptions below are historical.

Latest access layer: [direct native TLS](../../docs/direct-vnc.md), with
[2026-12-05 evidence](../../docs/testing/2026-12-05-direct-vnc.md). Selected image
`sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96`
adds only a pinned PAM module and launcher/health changes to the display image.
The primary VNC server accepts X509Plain; the new browser adapter shares its
framebuffer stream. Both access paths preserve actual V3D rendering. The earlier runtime
checkpoints below remain historical.

**Current runtime: V3D GPU bench with the direct TLS access layer above.**
Subsequent [renewal/recovery/file evidence](../../docs/testing/2026-12-05-recovery-and-files.md)
records certificates through December 31, 2028 and automatic startup after a clean
host reboot, without an image change. Mark/static-track persistence and object
backup pass; duplicate track import/deletion has an unresolved persistence issue.
The sections below record graphics settings and limits; deployment and CPU
comparisons are retained
as historical evidence and the software rollback baseline.


## Initial package preparation — 2026-12-04 local / December 5 UTC

The [official download page](https://opencpn.org/OpenCPN/info/downloadopencpn.html)
lists stable OpenCPN 5.14.2 and directs Ubuntu users to the OpenCPN PPA.
[package-selection.json](package-selection.json) records the selected ARM64
`opencpn` and architecture-independent `opencpn-data` artifacts at
`1:5.14.2+dfsg-1~bpo26.04~1~ppa1` for Ubuntu 26.04 (resolute). This is an
artifact selection, not a complete dependency lock or tested application image.

Downloads used HTTPS verification. The archive signing fingerprint was read from
the [Launchpad API](https://api.launchpad.net/1.0/~opencpn/+archive/ubuntu/opencpn).
Existing Pi GnuPG tools checked the signed InRelease in a temporary user-owned
directory; neither sudo nor installation was needed. The first verification
stopped because a second signature's public key was missing. Both signatures
verified after obtaining that additional key, with the original Launchpad API
fingerprint still required. The signed index digest, both package sizes and
SHA-256 values matched. Package headers identify ARM64/all respectively; `file`
identified `/usr/bin/opencpn` as an AArch64 ELF binary. Temporary Pi files were
removed. No OpenCPN executable or package maintainer script was run.

Raw metadata, packages and both verification attempts remain in ignored
`local/validation/2026-12-05-opencpn/`. Dependencies include wxWidgets 3.2, GTK3,
Mesa/OpenGL and WebKit through the wx webview library. Their resolution, versions,
image size and runtime behavior must still be checked during the build.
Use a repository-scoped keyring and APT `Signed-By`; do not disable signatures.

Upstream [LICENSING](https://github.com/OpenCPN/OpenCPN/blob/master/LICENSING)
identifies GPL-2.0-or-later project code with several third-party licenses.
Preserve the packaged copyright file and its referenced license texts. The
inspected package copyright SHA-256 is
`515396bdf1b4a4cfd76396737bb1e04ca5b608b522a5a645381082239e23216f`.
Third-party package/plugin/chart obligations remain distinct. Binaries are not
committed or distributed in this repository.

## Chart fixture prepared for the owner's cruising area

The owner selected Traverse City, Michigan / Great Lakes. Downloaded directly
from the [NOAA ENC catalog](https://charts.noaa.gov/ENCs/ENCs.shtml) over HTTPS,
the 09 Coast Guard District archive contains 955 base cells, including Traverse
City and Grand Traverse Bay. Its 54,171,609-byte snapshot has SHA-256
`911894c398a266254b150714816d30db3d9d7b26ff93901bdc2a73cc5b538a0c`.
ZIP CRC checks passed. The four focused cells were subsequently indexed and
Traverse City detail rendered; this does not validate the entire district
archive or cruising-area coverage.

For the first indexing/pan/zoom test, four individual exchange sets were also
downloaded and verified for ZIP integrity. Keep each set's updates and ancillary
files together; do not copy only its `.000` file.

| Cell | Catalog description | Edition.update | Compilation scale |
| --- | --- | --- | --- |
| US5MI57M | Grand Traverse Bay, Traverse City | 8.1 | 1:12,000 |
| US4MI2KQ | Grand Traverse Bay, West Arm | 1.2 | 1:90,000 |
| US4MI2KR | Grand Traverse Bay, East Arm | 1.0 | 1:90,000 |
| US4MI2LR | Grand Traverse Bay | 1.2 | 1:90,000 |

Archives, extracted sets, retrieval dates, per-file archive digests, catalog
and agreement are retained in ignored `charts/noaa-great-lakes/2026-12-05/`
and the validation directory above. The focused sets are under `traverse-city/`;
use only those initially, then separately measure indexing the larger set.
The recorded hashes identify this bench snapshot, not future chart updates.
NOAA permits downloading and use under its
[ENC agreement](https://charts.noaa.gov/ENCs/ENC_Agreement.shtml), which also
describes update responsibility and redistribution restrictions. This is an
offline bench fixture; Canadian-water coverage is not established by this set.
Attribution: Office of Coast Survey (2001), NOAA Electronic Navigational Charts,
National Oceanic and Atmospheric Administration, accessed 2026-12-05,
[dataset DOI](https://doi.org/10.25923/jyyk-j845).

## Deployed OpenCPN bench — December 5 UTC / December 4 local

The [Mac-only transport checkpoint](../../docs/testing/2026-12-04-desktop-probe.md)
supports this single-operator application bench. The owner confirmed both
TigerVNC and Firefox retained windows and unsaved text after ten minutes away.
Full G1 remains open; iPad and observer capabilities are untested, with optional
RDP deferred while using the accepted Mac VNC/browser pair.

### Userspace comparison and selected artifacts

The first Ubuntu 26.04 image built successfully but OpenCPN did not display a
main window. A fresh profile and a core-X-input diagnostic launch also stalled.
A debugger backtrace placed the original main thread in `XIGetClientPointer`,
through wxWidgets' mouse-position query during canvas setup. Root cause remains
unresolved. Preserve this failure rather than counting process existence as a
successful startup. The revised health check also requires a managed OpenCPN
window; it correctly rejects the stalled instance. It does not prove ongoing
GUI responsiveness.

The design's Ubuntu 24.04 ARM64 container alternative displays OpenCPN correctly.
[Dockerfile.noble](Dockerfile.noble) is now selected by
[the application Compose file](../compose/navigation.yaml). BOATPI5 remains on
Ubuntu 26.04.1; only the application container uses 24.04. The earlier
[Dockerfile](Dockerfile) and package selection remain as the failed comparison.

| Component | Exact deployed selection |
| --- | --- |
| Child source | `3d954bd41bf695784d5166f9433c6bdc5109673d` |
| Parent service source | `40789132e10e3efebfdb8c0701d3e09da9163730` |
| Ubuntu 24.04 ARM64 base | `sha256:168a88cc61bdd95c8f871e3903d4e0a525e340c2b28a70dadd6d1503ecc7c391` |
| OpenCPN / data | `1:5.14.2+dfsg-1~bpo24.04~ppa1`, ARM64 / all |
| Desktop local image ID | `sha256:a7ec49622ddb201560125e380287ef1a2419c840f530357817007008ede79646` |
| Web helper local image ID | `sha256:72ff2bcf7b03de2f8600cd1aabd09e59e4ab336fa0db858e73a5ac33c9a89154` |
| Display | Xfce 4.18, TigerVNC 1.13.1, fixed 1600×900; OpenCPN OpenGL disabled |

[package-selection-noble.json](package-selection-noble.json) records package
hashes and sizes. Signed APT metadata, repository-scoped public keys and exact
artifact hashes were checked during the build. The full installed dependency
manifest is `/usr/local/share/navigation/packages.tsv`; transitive dependencies
are recorded, not completely locked. The root build context permits only listed
build assets. Images remain local to the Pi; no binaries or chart files are
committed or published.

### Runtime and storage

The parent `navigation.service` is enabled/active and selects the separate
`nav-applications` Compose project. `navigation-probe.service` is stopped and
disabled; its HOME, images and unit remain available for rollback. Never start
both against the same sockets. Exact inspected host paths, image tags and unit
selectors remain in ignored `local/validation/2026-12-05-opencpn/deployment.json`
and private host settings. Existing Mac URLs/password and SSH tunnel still work.

The successful 24.04 instance has its own durable HOME, separate from both the
empty desktop and stalled 26.04 profile. Only the initial settings file was
copied from the failed profile; no routes existed. UID/GID 1000 owns runtime
storage. The four complete exchange sets mount read-only at
`/charts/traverse-city`; `/exchange` is the writable export location. Chart
indexes and app preferences live in `$HOME/.opencpn`, including `chartlist.dat`,
`SENC/` and `opencpn.conf`. Source charts are never modified by indexing.

Containers have read-only roots, all capabilities dropped, no-new-privileges,
bounded logs, no mapped devices and no published host TCP ports. The internal
Docker bridge has no default route; an outbound TCP attempt returned network
unreachable. Native VNC listens internally on 5901 and through a private Unix
socket; the TLS helper exposes a separate private Unix socket, both forwarded
by SSH. OpenCPN also starts its built-in peer REST listener on container port
8443; it is not published or forwarded. No peer pairing/upload was performed.
The connection list is empty, and no navigation feed, output, replay or hardware
command was enabled. The ownship location shown without a fix is an upstream
default, not an observed vessel position.

Xfce autostarts OpenCPN with `--no_opengl`. Profile initialization only seeds new
settings and refuses a nonempty data-connection list. The app health check covers
X/session, process and managed window existence. Closing OpenCPN leaves Xfce
available but makes app health fail until reopened. Shutdown requests normal
OpenCPN quit before ending Xfce/X. TLS helper health does not perform an
unauthenticated RFB handshake, preserving VNC lockout behavior.

### Focused results

| Check | Observed result |
| --- | --- |
| Actual UI version | About dialog shows 5.14.2; captured privately |
| Inputs | Options → Connections is empty; saved DataConnections empty |
| Chart indexing | Four SENC files generated and chartlist retained; first indexing time not measured |
| Chart rendering | Traverse City harbor, coastline, labels, symbols and soundings visible; center-view and repeated zoom controls exercised |
| Preferences | Maximized window, Traverse City view, 1:35,000 scale, chart path and OpenGL-off state survived recreation |
| Stop/recreate | Parent service stopped in 3 seconds; desktop exit 0, no OOM or forced TERM message; removed/recreated desktop returned healthy in 12 seconds |
| Cached charts | All four SENC files and chartlist SHA-256 values unchanged across recreation |
| Authentication | Wrong native VNC password rejected; correct password returned 1600×900 framebuffer |
| Browser transport | Verified pinned TLS page and authenticated WebSocket RFB passed after recreation; owner confirms both clients work, rates 7–8/10 with sluggish pan/zoom |
| Health | Both containers healthy, zero restarts, no OOM after recreation |
| Resource spot check | Desktop 302.3 MiB / 6.58% CPU, helper 43.93 MiB / 0.01%, Pi 57.3°C; not a sustained-load result |
| Available GLX | Mesa 25.2.8 llvmpipe, accelerated=no; application OpenGL remains disabled |

Private screenshots include About, empty Connections, chart directories,
Traverse City ENC display and the recreated desktop. Raw build logs, failed
startup experiments, resolved package metadata and focused checks are under
ignored `local/validation/2026-12-05-opencpn/`. A complete stopped desktop-proof
backup was copied to the Mac before replacing that proof; SHA-256
`255be85bf0f35f17f84784cc0b87e77fce48ec537cda06725c57982ace881c95`
matched the Pi copy. This is not a tested restore of the new OpenCPN profile.

### Operator performance concern and graphics comparison

The owner reports the app works in both TigerVNC and Firefox, rates it **7–8 out
of 10**, and finds scrolling/zooming insufficiently fast or smooth in both.
Preserve that original rating; do not silently convert it to the workbook's
1–5 scale or call comfort accepted. Chart interaction is **DEGRADED**. The owner
suspects Pi/desktop rendering and anticipates radar/AIS moving targets later.

A bounded diagnostic ran inside the desktop container, injecting XTest input
and sampling a 1000×600 chart region via XGetImage. Each run used 10 alternating
toolbar zooms and 10 alternating 90-pixel drags over the same cached Traverse
City harbor chart, at 1600×900. A drag uses 10 motion steps with 20 ms sleeps;
image sampling adds overhead, so actual gesture duration varies. Samples occur
between drag steps and approximately every 25 ms afterward, stopping after
300 ms without a pixel change. Timings below end at the **last observed chart
change**, not at the end of that quiet interval. These are diagnostic desktop
timings, not client latency, frame-rate, statistical performance acceptance or
proof of how charts look under real navigation load. Both the application and
Xvnc still participate; network transmission/client display is excluded from
the measured path, while connected clients can add server encoding load.

| Configuration | Zoom median / worst | Pan median / worst | OpenCPN CPU-seconds, 10 zooms / 10 pans |
| --- | --- | --- | --- |
| Original: OpenGL off, smoothing off, compositor on | 0.192 / 0.230 s | 0.597 / 0.692 s | 1.45 / 3.13 |
| Smoothing on only | 0.226 / 0.242 s | 0.577 / 0.699 s | 1.49 / 3.26 |
| Smoothing + software OpenGL, compositor on | 0.314 / 0.766 s | 0.671 / 0.935 s | 4.64 / 7.55 |
| Same software OpenGL, compositor off | 0.322 / 0.370 s | 0.661 / 0.767 s | 3.69 / 8.15 |

All four reported runs observed 10/10 zoom and pan changes. The baseline pan's
median first visible change was 0.127 s; its median last change occurred about
0.200 s after button release. Thus the 0.597 s total is not an initial-input
freeze. The software OpenGL variants showed more intermediate changes but used
more CPU and did not establish a comfort improvement. Smoothing alone made
little difference in this toolbar/drag workload; wheel-specific behavior was
not separately measured. A preliminary run was excluded because an assistant
UI action overlapped it and one zoom produced no detected change; its raw log
is retained rather than counted as a clean test.

OpenCPN's actual OpenGL log identified **llvmpipe (LLVM 20.1.2, 128 bits)**,
Mesa 25.2.8, with framebuffer and vertex-buffer objects. This is CPU rendering,
not use of the Pi GPU. Temperature spot checks were 59.5–61.15°C and CPU
frequency samples 2.0–2.4 GHz; these do not establish sustained throttling or
full host capacity. The host exposes a V3D render node, but the selected
TigerVNC 1.13.1 server advertises neither DRI3 nor a render-node option.
[TigerVNC 1.14 introduced GPU-backed OpenGL through GBM](https://github.com/TigerVNC/tigervnc/releases/tag/v1.14.0);
[the current Xvnc manual](https://tigervnc.org/doc/Xvnc.html) documents its render
node option. These sources establish a candidate path, not compatibility of a
new server, driver and OpenCPN stack on this Pi.

The original settings were restored: OpenGL off, smoothing off, compositor on,
and the committed launch wrapper. App startup and chart display passed again;
connections remain empty. No host/image package, device mapping, network or
boot configuration changed. The stopped pre-trial settings backup remains
private; route files were not replaced. Raw measurements, screenshots and
scripts remain in ignored validation/tools storage. Benchmark script SHA-256:
`6d23ca712c1a694c532d24e4bb5beb74b7b6728acb2fb354148a7209129a5762`.

Next compare a GPU-capable display stack in an isolated bench with a separately
pinned/reviewed ARM64 server, only the inspected render node and numeric group
permission, and the same chart workload. Verify the application renderer is
V3D rather than llvmpipe; compare visual correctness, client comfort, CPU and
persistence before selecting it. Do not infer that enabling the OpenGL checkbox
or mapping a device alone proves acceleration, or that this CPU baseline proves
the Pi is underpowered.

Future radar reinforces that priority: the
[radar_pi installation requirements](https://github.com/opencpn-radar-pi/radar_pi/wiki/Software-installation)
require OpenGL mode. This is not proof of accelerated execution or acceptance of
that plugin for the owner's radar. Actual radar choice/transport remains with
RAYMARINE-RADAR and the parent. No radar plugin, emulator, replay or AIS feed was
installed/enabled. Moving AIS targets alone do not establish a GPU requirement;
performance with the selected target count/update rate remains a later isolated
input test after the software gate. Actual boat integration remains last.

### Remaining Step 05 work

Later [OpenCPN follow-up](../../docs/testing/2026-12-05-opencpn-followup.md): the
speed defect has a tested explicit-GPX workaround; focused isolated startup
passes. Source `d3c6cf1db30c4e8bcb6214e709130eb7668f90eb` adds only a resizable
display launcher to the retained V3D image. Parent private HTTPS supports mobile
connection trials without device tunnels. qtVlm is now on hold at owner request.
The following paragraph describes the earlier route checkpoint's remaining work.

The V3D retest below confirms substantially improved Mac interaction. The later
[route workflow record](../../docs/testing/2026-12-05-route-workflow.md) covers
five-point editing, export/import geometry, app/container restart persistence,
day/dusk/night and both-client properties comparison. The owner rates that Mac
workflow 5/5. GPX export omitted planned speed, causing the copy to import at
6 knots rather than 5; the copy was corrected, but the limitation remains open.
Complete remaining selected chart/offline tasks; raster behavior and nighttime
readability were not tested. Full offline/WAN-loss startup, host reboot,
restore, rollback and soak are later steps. qtVlm remains separate and
uninstalled pending its packaging terms and Step 05 progress. G2/G3 remain open.

### V3D implementation and comparison — 2026-12-04 local / 2026-12-05 UTC

The owner requested actual V3D GPU rendering. The selected bench now uses
[navigation-v3d.yaml](../compose/navigation-v3d.yaml), retaining the same Mac
SSH tunnel, VNC password, Firefox URL and 1600×900 session. The software baseline
above remains stopped with its own intact HOME/image/settings for rollback.
This is a graphics implementation checkpoint with a positive owner Mac-client
retest; formal workflow ratings and full software acceptance gates remain open.

| Component | Recorded selection |
| --- | --- |
| Child runtime source | `a2b1dde5540fb5d3a3cb7bf93edfafb6588c8da5` |
| Desktop image ID | `sha256:c10cf351f81f6afba91cebc77fdfef73d7dcf005406c5916740ef4d9ff18e311` |
| TLS helper image ID | `sha256:72ff2bcf7b03de2f8600cd1aabd09e59e4ab336fa0db858e73a5ac33c9a89154` (unchanged) |
| OpenCPN | `1:5.14.2+dfsg-1~bpo24.04~ppa1`, ARM64 |
| TigerVNC | upstream Ubuntu 24.04 ARM64 `1.16.2-1ubuntu1` |
| Mesa / libgbm | `25.2.8-0ubuntu0.24.04.5` |
| Actual OpenCPN renderer | `V3D 7.1.10.2`; OpenGL 3.1 / GLSL 1.40; vertex/framebuffer objects |
| Device | inspected `/dev/dri/renderD128`, mode 0660, numeric group 990, V3D platform driver |
| Container permission | that render node only, `rw`, supplementary group 990; UID/GID 1000 |
| App settings | `OpenGL=1`, `SmoothPanZoom=1`, `OpenGLExpert=1`, `UseAcceleratedPanning=0` |
| Window manager | Xfce compositing disabled before OpenCPN's graphics probe |

[Dockerfile.v3d](Dockerfile.v3d) extends the retained local baseline; require its
ID `sha256:a7ec49622ddb201560125e380287ef1a2419c840f530357817007008ede79646`
before building. It replaces TigerVNC 1.13.1 with the
[upstream ARM64 Ubuntu 24.04 package](https://sourceforge.net/projects/tigervnc/files/stable/1.16.2/ubuntu-24.04LTS/arm64/).
[The selection manifest](tigervnc-selection.json) pins 1,805,576 bytes and SHA-256
`d20c746bb7e0b2cca7c24229e9a6de2050674a550ea767ee6669f75f47e0a068`.
This is an official HTTPS download with a locally recorded digest, not a
publisher signature. Signed Ubuntu APT metadata validation remains enabled;
resolved dependencies are in `/usr/local/share/navigation/packages.tsv` and
private evidence. ARM64 ELF, maintainer scripts and GPL/component notices were
inspected. No host package installation or image redistribution occurred.
[TigerVNC's GPU support](https://github.com/TigerVNC/tigervnc/releases/tag/v1.14.0)
and [render-node option](https://tigervnc.org/doc/Xvnc.html) motivated the trial;
actual application logs, rather than those capabilities alone, prove its use here.

The comparison first used separate HOME, exchange and socket directories, with
read-only shared chart sources. It maps no card node, whole DRI directory,
serial device or USB. Read-only roots, dropped capabilities, no-new-privileges,
internal bridge, no published host ports and bounded restarts/logs remain.
No host group membership, device permissions, routing or VPN settings changed.

#### Failures retained and corrections tested

- The first Compose extension resolved its inherited file from the explicit
  project root, then inherited an unsuitable build context. Both failed before
  deployment. The committed extension now explicitly supplies those paths;
  Compose validation and the ARM64 build passed.
- GLX reported V3D while OpenCPN fell back to software with `Missing GL version`.
  With Xfce compositing on, repeated app-probe tests were intermittent. With it
  off, five consecutive probes passed, followed by successful app starts and
  container recreations. The launcher applies that setting before the probe.
  The underlying wxGTK/window-manager timing cause is not established.
- OpenCPN's accelerated-pan cache caused persistent faded/ghosted soundings after
  repeated drags. Disabling `UseAcceleratedPanning` with `OpenGLExpert=1` removed
  that defect in the repeated workload while retaining V3D. The expert flag is
  necessary: [OpenCPN otherwise re-enables the optimization](https://github.com/OpenCPN/OpenCPN/blob/Release_5.14.2/gui/src/gl_chart_canvas.cpp).
  Do not re-enable it without a new correctness test. Fresh GPU profiles get
  these defaults; existing profiles are preserved and must be reviewed/changed
  while stopped. No upstream root-cause fix is claimed.
- A no-viewer run produced delayed desktop updates and is retained separately.
  Measurements with a continuously connected read-only RFB viewer better match
  an interactive session. Earlier cache-enabled runs are diagnostic only,
  including an initially encouraging 48 ms median final zoom redraw that did
  not hold across repeats and had the chart defect.

#### Focused results and remaining limits

The same benchmark script, cached Traverse City harbor view at 1:12,000,
1600×900 display, ten alternating toolbar zooms and ten 90-pixel drags were used.
The corrected run kept a read-only raw-RFB viewer connected; the earlier baseline
had the operator clients, so encoding load was not identical. Timings end at the
last observed chart change, include image-sampling overhead and exclude network/
client display latency. Do not treat this small sample as FPS or broad acceptance.

| Configuration | Zoom median / worst | Pan median / worst | OpenCPN CPU-seconds, 10 zooms / 10 pans |
| --- | --- | --- | --- |
| Original software canvas | 0.192 / 0.230 s | 0.597 / 0.692 s | 1.45 / 3.13 |
| V3D, corrected settings | 0.312 / 0.341 s | 0.378 / 0.418 s | 0.35 / 2.01 |

Both corrected action sets observed 10/10 changes. Median first visible change
was 0.048 s for zoom and 0.082 s for pan. Pan's last change occurred about 0.036 s
after release, median, versus 0.200 s in the baseline. Panning and CPU use improved;
final zoom redraw was **not faster** in this run. Soundings, symbols, labels and
coastline remained legible after the repeated corrected drags. Temperature was
58.95°C after that run; this is not a cooling/soak test. Wheel-specific behavior,
formal workflow comfort ratings and future moving-target/radar load remain
unmeasured. The subsequent qualitative owner result is recorded below.

The selected image recreated successfully: clean stop 3 seconds, both services
healthy 17 seconds after starting recreation. The maximized chart view, OpenGL
settings and all four SENC/index hashes persisted. Actual V3D renderer logging
survived recreation, with zero restarts/no OOM. The strengthened health check
requires both GLX V3D and the renderer in the latest app startup log; a deliberate
software-canvas launch was correctly rejected, then restored. Fresh-profile
GPU defaults and byte-for-byte preservation of an existing profile also passed.
Health still does not prove chart correctness or GUI responsiveness.

A post-selection idle spot check showed desktop 287 MiB / 1.16% CPU, helper
44.64 MiB / 0.01% CPU and Pi 56.2°C; this does not measure sustained load.

Native authentication, wrong-password rejection, pinned TLS HTML and authenticated
WebSocket access passed on the existing Mac tunnel endpoints. The parent `navigation.service` selects this GPU project
on the existing access sockets; the old project is stopped, the empty proof stays
disabled, and no host reboot has been performed. All inputs remain empty and no
radar/AIS plugin/feed was enabled.

**Owner GPU retest:** the owner reports it is “so much better,” perhaps slightly
faster in TigerVNC than in Firefox, with both “way better.” This confirms a
substantial practical improvement in the current Mac chart interaction. Retain
the selected V3D settings and continue Step 05. The earlier 7–8/10 DEGRADED result
belongs to the software baseline; no replacement numeric score or full workflow
acceptance was supplied. The subjective result complements the instrumented
measurements above rather than changing their recorded values.

Before comparison, a stopped software-profile/config/source/secret backup was
copied independently to the Mac: 1,323,459 bytes, SHA-256
`d7da8bc4a19ec74d42c5b833760f232aadea697c6c659604210e52f77f1d1cae`.
Its mode-0600 archive is in ignored `backups/opencpn/2026-12-05/`; the IPC socket
was intentionally omitted by tar. This verifies transfer, not a restore drill.
Private `local/validation/2026-12-05-v3d/` holds raw records, failed variants,
screenshots, resolved packages and deployment metadata.

For rollback, stop `navigation.service` and the GPU project, restore the saved
software service selectors to `/etc/travboat/navigation.env`, then start
`navigation.service`. Do not run both projects against the existing sockets.
Keep the separate GPU HOME for diagnosis; do not overwrite the software HOME.
The reviewed private selectors/settings and image tags are recorded in the
local deployment metadata. Full rollback, host reboot, offline/restore/soak
and qtVlm still require their workbook tests. Later route results are linked above.
