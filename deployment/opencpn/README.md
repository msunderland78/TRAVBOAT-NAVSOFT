# OpenCPN deployment and bench record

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
| Browser transport | Verified pinned TLS page and authenticated WebSocket RFB passed after recreation; owner Firefox app interaction pending |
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

### Remaining Step 05 work

The installed app is ready for operator chart interaction. Detailed timing,
label/readability comfort, day/night mode, alternative graphics/raster behavior,
and the five-waypoint `BENCH-OPENCPN-01` route edit/save/export/import exercise
remain open. Verify route persistence after both application and container
restart, then compare Mac native and Firefox workflows. The current result
proves charts and selected preferences persist, not route workflow acceptance.
Full offline/WAN-loss startup, host reboot, restore, rollback and soak are later
workbook steps. qtVlm remains separate and uninstalled pending its packaging
terms and Step 05 progress; no G2/G3 acceptance is claimed.
