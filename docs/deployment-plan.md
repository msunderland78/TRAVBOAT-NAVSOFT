# BOATPI5 navigation desktop deployment and acceptance plan

Prepared: 2026-12-04. Status: **design baseline; isolated desktop proof now implemented**.

The planning observations below retain their original context. Current execution
evidence is in the [bench record](testing/2026-12-04-desktop-probe.md); application,
client and navigation acceptance are not implied by the desktop proof.

This is the high-level design and requirements guide for OpenCPN and qtVlm. It incorporates
the owner's requirements and reviews the Gemini-generated
`Deploy OpenCPN on Ubuntu Webtop.txt`. That original file is unchanged. No SSH
inspection, image build, container start, package installation, network change,
or hardware test was performed while preparing this plan.

The separate [implementation, test, and validation workbook](implementation-workbook.md)
now supplies the detailed execution procedure. Per the owner's subsequent
direction, validate software usability, persistence, offline operation and recovery
on the bench first, with navigation inputs disabled. Isolated synthetic/replay
testing follows that acceptance gate; **actual navigation data and boat integration
are last**. The phase order below has been aligned with that requirement.

## 1. Recommended design

Use **two independently managed ARM64 desktop containers**, one for OpenCPN and
one for qtVlm. Each owns one persistent graphical session and one application
profile. Share eligible chart source files, rather than sharing application
profiles or writable chart databases.

The recommended first proof is a small Xfce desktop with **TigerVNC and noVNC**:

- A native VNC client is the initial desktop interface.
- noVNC supplies an HTTPS browser interface to the **same running desktop**.
- Evaluate **xrdp as a gateway to that existing VNC display** for native RDP
  clients. Promote RDP to the preferred interface if the Mac/iPad tests pass.
  Do not install a default xorgxrdp login stack and assume it shares the display.
- Keep Webtop/Selkies as the measured alternative if browser performance or
  maintenance effort makes it preferable. It is not the initial recommendation
  for the requested combination of native access and shared-session fallback.

This choice prioritizes session continuity: a chart, route, or dialog opened
from the Mac remains there when the iPad or browser connects. VNC plus browser
is the minimum release requirement; RDP is a desirable additional path with its
own acceptance gate. A browser fallback does not protect against failure of the
underlying application, desktop container, or Pi.

The host remains Ubuntu Server. A container may use a different supported
Linux userspace; it still uses the host kernel. The proposed initial candidates
are Ubuntu 26.04 for OpenCPN and Debian 12 Bookworm for the qtVlm Pi 5 build.
Matching a download's userspace is a starting hypothesis, not certification that
its libraries, graphics, or licensing work inside a container.

## 2. Requirements and project boundaries

| Requirement | Planned treatment |
| --- | --- |
| BOATPI5 | Owner reports Pi 5, 16 GB RAM, Ubuntu Server 26.04, Docker/Compose and workstation SSH keys; verify during future inventory. |
| Local and remote access | Mac and iPad first, iPhone browser/native qtVlm as additional clients; remote access through the owner's existing dedicated Tailscale and Cisco DMVPN hardware. |
| Same desktop from different devices | One persistent session per application; disconnecting a viewer must not log out or stop navigation. |
| Both applications | Separate containers, ports, profiles, release versions, and rollback. Neither application is being eliminated. |
| Network input | Shared Signal K where supported; explicit NMEA 0183 TCP conversion where needed. |
| USB input | Optional mapping of an identified device to one reader; shared acquisition is preferred when both applications need the data. |
| Persistence | Local application state, charts, routes/tracks, GRIBs, polars, licenses, and desktop preferences survive recreation and reboot. |
| Future network storage | Support a host-mounted SMB/NFS source or a host-exported local library without making essential charts depend on a network share. |
| Offline operation | Preload images, application assets, permitted charts, browser assets, and credentials before the offline acceptance test. |

This repository owns desktop images, application settings, Compose definitions,
navigation storage conventions, and application tests. The parent owns host
storage/mounts, Docker/network/firewall coordination, certificates, NGINX/portal,
and the shared Signal K deployment. Instruments and AIS projects own acquisition
and source selection; radar transport remains with RAYMARINE-RADAR. See
[integration boundaries](integration.md) and the
[parent architecture](../../../docs/architecture.md).

No VPN server or VPN sidecar is proposed on BOATPI5. Route discovery, permissions,
and return paths through the existing gateways must be verified, not guessed.
Initial feeds are input-only. Autopilot output, radar control, gateway mode
changes, and other physical commands are outside this implementation plan.

## 3. Alternatives and rationale

### Desktop transport

| Option | Fit and tradeoff | Recommendation |
| --- | --- | --- |
| Xfce + TigerVNC + noVNC, optional xrdp VNC gateway | All clients can target a single persistent display. Requires us to maintain the image, service supervision, authentication, and updates. | First proof and proposed baseline. |
| LinuxServer Webtop/Selkies | Maintained ARM64 desktop base and integrated browser delivery. Native VNC/RDP to the identical session is additional integration work, not a documented default. | Benchmark if the first proof misses performance or maintenance goals. |
| xrdp/xorgxrdp + Apache Guacamole | Strong RDP-oriented design and browser gateway, but native/browser reconnection and concurrent control need proof; adds gateway components. | Alternative if RDP quality becomes the overriding requirement. |
| One shared desktop containing both apps | Fewer desktop processes and one login; updates, library conflicts, crashes, and profiles become coupled. | Use only if measurements demonstrate a material resource advantage. |
| Native desktop installed on BOATPI5 | Potentially simpler access to some hardware/graphics; increases host coupling. | Fallback for a demonstrated container limitation, coordinated with the parent. |

Current [Webtop documentation](https://docs.linuxserver.io/images/docker-webtop/)
lists ARM64 and Ubuntu/Xfce variants and identifies Selkies as its browser
transport. The [rdesktop deprecation notice](https://docs.linuxserver.io/deprecated_images/docker-rdesktop/)
says that image is no longer updated or supported. Do not adopt it from older
Webtop tutorials. [Guacamole's Docker design](https://guacamole.apache.org/doc/gug/guacamole-docker.html)
normally separates its web application, guacd, and database; evaluate the exact
ARM64 manifests if this alternative is selected.

### One versus two application containers

Two containers permit different userspace and dependency versions, preserve
separate settings, and allow one application to be upgraded or restarted while
the other remains available. The cost is another desktop and display encoder.
Measure that cost on the Pi; 16 GB RAM alone does not establish capacity for all
boat projects. Share build recipes where useful, but do not force a common base
image until both applications work on it.

Two containers on one Pi are **not hardware redundancy**. A native mobile app
with its own licensed offline charts can add a separate display/computing path,
but still depends on the boat feed if it has no independent position source.

## 4. Software evidence and version selection

The following are research candidates, **not deployed or final locked versions**.
Revalidate them when implementation starts and record the selected image digest,
package version, artifact hash, source, and license evidence in a release manifest.

| Component | Evidence observed on 2026-12-04 | Implementation gate |
| --- | --- | --- |
| OpenCPN | Official download page advertises **5.14.2**. The PPA ARM64 index for Ubuntu 26.04 contains `1:5.14.2+dfsg-1~bpo26.04~1~ppa1`; Ubuntu 24.04 contains `1:5.14.2+dfsg-1~bpo24.04~ppa1`. | Prefer the 26.04 ARM64 package after verifying signed APT metadata and dependency/plugin compatibility. |
| Ubuntu archive alternative | Ubuntu 26.04's published archive page lists `1:5.12.4+dfsg-1` for ARM64, older than the advertised upstream release. | Do not silently substitute the archive package for the selected PPA version. |
| qtVlm | The Raspberry download category lists **6.0.1**, including `qtVlm-6.0.1-rpi5_64.tar.gz`, labeled Bookworm/Pi 5. Another applications category still lists 5.12.28. | Use the Pi 5 ARM64 artifact as the candidate; reconcile the vendor's inconsistent pages and inspect the downloaded artifact before freezing it. |
| Desktop | Xfce with TigerVNC; Ubuntu 26.04's package listing includes TigerVNC 1.15.0 for ARM64; Bookworm also has ARM64 TigerVNC packages. | Pin the maintained distribution package actually tested. Do not assume a newer upstream manual describes every option in Bookworm's package. |
| Browser | noVNC plus websockify; local copies of all browser assets. | Pin releases and dependencies after authentication, Safari, and offline tests. |
| RDP | xrdp supports ARM and a VNC proxy mode. | Verify the selected packaged version's backend, TLS, authentication, resizing, and disconnect behavior. |

Sources: [OpenCPN downloads](https://opencpn.org/OpenCPN/info/downloadopencpn.html),
[26.04 PPA ARM64 index](https://ppa.launchpadcontent.net/opencpn/opencpn/ubuntu/dists/resolute/main/binary-arm64/Packages.gz),
[24.04 PPA ARM64 index](https://ppa.launchpadcontent.net/opencpn/opencpn/ubuntu/dists/noble/main/binary-arm64/Packages.gz),
[Ubuntu archive](https://packages.ubuntu.com/en/resolute/arm64/opencpn),
[qtVlm Raspberry downloads](https://www.meltemus.com/index.php/en/download/category/9-raspberrypi),
[Pi 5 artifact summary](https://www.meltemus.com/index.php/en/download/summary/9-raspberrypi/1048-qtvlm-6-0-0-4),
[older qtVlm category](https://www.meltemus.com/index.php/en/applications/category/20-raspberry-pi),
[Ubuntu TigerVNC packages](https://packages.ubuntu.com/search?keywords=tigervnc-standalone-server),
[Debian TigerVNC package](https://packages.debian.org/bookworm/tigervnc-standalone-server),
and [xrdp upstream](https://github.com/neutrinolabs/xrdp).

The PPA indexes were read as public metadata; packages were not installed or
executed. A metadata listing is availability evidence, not a successful build.
Retain APT signature checks during implementation. Record a checksum for any
vendor archive; a locally calculated hash identifies the file but is not a
publisher signature.

### Licensing and application packaging

OpenCPN ships multiple open-source license notices; retain the applicable ones
with any derived image and review plugin licenses independently. See
[OpenCPN LICENSING](https://github.com/OpenCPN/OpenCPN/blob/master/LICENSING).

Meltemus describes desktop/Raspberry qtVlm as free and mobile full features as
an in-app purchase. That is not a redistribution grant. The Pi download summary
has an uninformative license field; it does not establish public-domain status.
Review the archive's terms and any vendor clarification before embedding its
binaries in an image or publishing one. Prefer an owner-obtained archive kept in
ignored storage and a private local deployment. A generic desktop image with
the vendor application mounted separately is a packaging fallback, still subject
to its terms. Do not commit the archive, application, licenses, charts, or keys.
[Meltemus products and chart terms](https://www.meltemus.com/index.php/en/meltemus-licences).

The [English manual](https://download.meltemus.com/qtvlm/qtVlm_documentation_en.pdf)
downloaded for this research identifies itself as version 6.0.0, 331 PDF pages;
SHA-256 `a6856c5c4e60dcba46773893b0b2b31ae0262bc983e237abf677cd193669bf92`.
Its Linux instructions require launching from the application's directory and
describe `.qtVlm` user data and initial GSHHS downloads (PDF pages 12–13).
Inventory actual writes before deciding which application directories can be
read-only. Retain executable assets separately from mutable state.

## 5. Desktop architecture and session behavior

```mermaid
flowchart LR
  remote[Remote Mac / iPad / other clients] --> vpn[Existing external Tailscale or DMVPN gateway]
  vpn --> lan[Boat LAN access boundary]
  local[Local clients] --> lan
  lan --> native[Native VNC via protected transport]
  lan --> rdp[Optional xrdp gateway]
  lan --> web[HTTPS noVNC via authenticated web entry]
  native --> ov[OpenCPN persistent VNC display]
  native --> qv[qtVlm persistent VNC display]
  rdp --> ov
  rdp --> qv
  web --> ov
  web --> qv
  sk[Shared Signal K / NMEA service] --> oc[OpenCPN application]
  sk --> qt[qtVlm application]
  ov --- oc
  qv --- qt
  oc --- os[OpenCPN private persistent state]
  qt --- qs[qtVlm private persistent state]
  charts[Local permitted chart library] --> oc
  charts --> qt
  sk --> mobile[Independent native qtVlm mobile app]
```

Arrows into the applications show data flow; the applications normally initiate
outbound connections to the data server. The display boxes represent two
containers, with optional access helpers. The shared web entry is parent-owned.

[TigerVNC Xvnc](https://tigervnc.org/doc/Xvnc.html) provides a virtual X display,
sharing and resizing controls, and settings for session expiry. Configure a
long-lived display at container startup. Do not make its lifetime depend on the
first viewer login or the last viewer disconnect.

[noVNC](https://novnc.com/noVNC/) is a browser VNC client with mobile browser
support. [websockify](https://github.com/novnc/websockify) bridges its WebSocket
connection to VNC. Both access paths must point to the same display, not launch
a second application. Package the assets locally; no external CDN is required
by this design.

For RDP, configure a fixed xrdp VNC target rather than a generic target chooser
or an automatic new Xorg session. The upstream
[xrdp configuration template](https://github.com/neutrinolabs/xrdp/blob/devel/xrdp/xrdp.ini.in)
documents this proxy mode. Its presence does not establish equivalent clipboard,
audio, codecs, authentication, or resizing behavior to an xorgxrdp session.
Keep RDP optional until those required behaviors pass.

Session policy:

1. Start one desktop and one application process per application profile.
2. Reconnecting must preserve process identity, open route, viewport, and dialogs.
3. One operator controls a session at a time. Additional observers use a
   server-enforced view-only credential/path where supported. A client-side
   “view only” checkbox is not an authorization boundary.
4. Start the proof at a moderate resolution, for example 1600×900, then test iPad
   portrait/landscape and a larger Mac display. These are test settings, not
   fixed hardware requirements. Avoid competing automatic resize requests.
5. Separate disconnect from logout. Document that explicit desktop logout can
   stop its application; offer a simple reconnect workflow instead.
6. A browser/gateway restart must not restart the desktop. An application crash
   must be visible; supervision should use bounded retries, not a rapid loop.

## 6. Network, access, and port contract

Use Docker bridge networking initially. Ordinary outbound TCP data connections
do not require host networking. Do not enable host networking merely to make
broadcast discovery work; identify the actual requirement first.

Bind published services to a **real BOATPI5 private address** selected during
inventory. A Tailscale address on the external gateway is not an address owned
by BOATPI5. Check both the Tailscale and DMVPN return paths and actual source
addresses observed at the Pi. Tailscale subnet routers can use SNAT, which affects
source allowlists. [Tailscale subnet-router documentation](https://tailscale.com/docs/features/subnet-routers).

| Flow | Proposed exposure | Notes |
| --- | --- | --- |
| Browser to web entry | HTTPS TCP 443 if available under the parent's design | Authenticated static assets and WebSocket upgrade; validate certificate trust on Mac/iPad. |
| Web entry to noVNC/websockify | Private Docker endpoint; no direct LAN publication | Fixed destination per application; no arbitrary backend selection. |
| Native VNC | Protected endpoint per application; internal display convention commonly TCP 5901 | Prefer tested encrypted VNC or SSH tunneling through the existing host SSH service. Allocate host ports only after inventory. |
| Optional native RDP | Separate host port per app; container convention TCP 3389 | TLS certificate validation and authenticated fixed VNC target. |
| OpenCPN to Signal K | Outbound to the discovered HTTP/WebSocket endpoint | Use a restricted client credential where required; no assumed host port. |
| qtVlm to NMEA server | Outbound TCP; Signal K commonly offers 10110 | Record the actual endpoint and enabled conversion plugins. |
| Optional qtVlm Data Exchanger | TCP and UDP 5555, enabled only for the exchange test | Discovery across bridge/VPN boundaries is unproven. |
| Future SMB/NFS | Host to storage source, or clients to a host export | Parent-owned; do not expose file-sharing ports from the desktop containers. |

Host port names in future settings should be explicit, such as
`NAV_OPENCPN_RDP_PORT`, `NAV_QTVLM_RDP_PORT`, and `NAV_BIND_ADDRESS`. No actual
address, VLAN, occupied port, or host storage path is selected here.

Keep plain backend VNC limited to a local/private transport behind HTTPS, RDP
TLS, or an SSH tunnel. Verify the authentication methods supported by every
chosen client/backend combination. Legacy VNC passwords are limited and are not
an adequate sole access boundary; [TigerVNC's password documentation](https://tigervnc.org/doc/vncpasswd.html)
describes their handling. Do not weaken a published listener to make a client
connect. Native Mac/iPad client selection is part of the proof, including offline
login and any purchase/account requirement.

VPN encryption terminates on the dedicated gateway; it does not automatically
encrypt the gateway-to-Pi LAN segment. Retain HTTPS and RDP TLS. Restrict access
to intended LAN/VPN sources, test denied sources, and verify IPv6 exposure too.
Docker port publishing can bypass ordinary UFW input rules; the parent must
implement filtering appropriate to its actual Docker firewall backend and test
it from another device. [Docker firewall behavior](https://docs.docker.com/engine/network/packet-filtering-firewalls/),
[port publishing](https://docs.docker.com/engine/network/port-publishing/).

Use the parent web entry for TLS, authentication, and eventual portal links.
If it does not yet exist, delivering a minimal authenticated web entry is a
parent-owned dependency of browser acceptance. Start with separate URLs/links;
test WebSocket paths and URL prefixes before choosing `/navigation/` embedding.
Avoid public forwarding, cloud login dependencies, or a new VPN deployment.

## 7. Boat-data integration

This section defines the eventual integration design. Implement it only after
the workbook's software acceptance gate, beginning with isolated fixtures and
leaving actual navigation feeds for the final stage.

### Preferred network path

The shared acquisition service remains independent of desktop availability.
Both applications should reconnect to it after restart without restarting or
reconfiguring the data producer.

OpenCPN documents native Signal K over WebSockets and NMEA 0183 TCP/UDP inputs.
Use native Signal K for the first OpenCPN integration, then verify the exact
instrument/AIS fields and plugins needed. Do not add a second equivalent NMEA
connection without a reason and a source-priority test.
[OpenCPN connection documentation](https://www.opencpn.org/wiki/dokuwiki/doku.php?id=opencpn:manual_basic:set_options:connections).

For qtVlm, use **NMEA 0183 over TCP** as the planned common interface. The manual
documents serial, TCP, UDP, and specific NMEA 2000 gateway formats; native Signal K
JSON support was not established by this research (PDF pages 188–192). A TCP or
WebSocket option alone does not imply Signal K compatibility. Recheck the actual
selected build before adding a native Signal K option.

Signal K can provide the NMEA TCP stream, but ordinary instrument conversion and
AIS conversion need separate attention. The official
[NMEA data-server guide](https://demo.signalk.org/documentation/Guides/NMEA0183_Data_Server.html)
describes `signalk-to-nmea0183` and `signalk-n2kais-to-nmea0183`. Enabling a TCP
port alone does not guarantee that NMEA 2000-derived instruments or AIS appear.
Coordinate configuration with the acquisition owner; avoid duplicating an
original NMEA stream with a converted copy.

Create an input contract before wiring live data:

- Source and priority for position, COG/SOG, heading, wind, depth, UTC, and AIS.
- Available Signal K paths or NMEA sentences, units, true/magnetic references,
  update rate, and expected validity states.
- Endpoint, authentication, reconnect/backoff behavior, and output-disabled state.
- A replay fixture with known positions, headings, vessel identifiers, timestamps,
  missing/invalid samples, duplicates, and a deliberate source outage.

NMEA conversion can discard source identity and timing/quality metadata. Record
what survives and how stale values are suppressed or identified. Test a stopped
physical source while the TCP connection remains open: repeated last-known
values must not appear as new valid measurements. Acquisition health may require
a separate status indicator; a connected socket alone is not data freshness.

### USB passthrough option

Inspect the actual device type, protocol, serial number, host driver, persistent
path, numeric group ownership, and current reader. A USB GPS serial adapter,
NMEA 2000 gateway, licensing dongle, and SDR receiver are different integrations.
Do not assume a baud rate or a generic tty interface for all of them.

For a serial device, map the confirmed `/dev/serial/by-id/...` identity to a
documented container path and grant the required **numeric host GID** to the
application process. A group merely named `dialout` inside the container may
have a different GID. Test the application's actual open mode; an input-only
application setting does not necessarily mean the driver opens the device with
read-only system calls. [Compose container configuration](https://docs.docker.com/reference/compose-file/services/).

One service owns each physical stream. If both apps need the same USB data,
prefer passing the device to the shared acquisition service and distributing the
network feed. Direct passthrough remains an optional one-application mode; do not
let two processes compete for bytes from the same serial port.

For unplug/replug, verify the new device node and major/minor numbers. A
by-id symlink improves naming but does not guarantee that an already-created
container remaps a replacement device. Recreate the affected service when needed,
then verify recovery and stale-data handling. Do not promise that `restart` alone
will always work. Keep broad `/dev` mounts, whole USB-bus access, and
`privileged: true` out of the baseline. Disable this optional device mapping when
the device is absent so it cannot prevent the network-only desktop from starting.

## 8. Persistent storage and future SMB/NFS

Select a durable local filesystem after host inventory. The following are
**logical areas under a future `NAV_DATA_ROOT`**, not existing host paths:

| Area | Access and ownership | Recovery requirement |
| --- | --- | --- |
| `opencpn/home` | OpenCPN user only; entire home/XDG state initially | Settings, routes/tracks, plugin state, chart indexes and desktop settings survive recreation. |
| `qtvlm/home` | qtVlm user only; inventory additional writes outside home | Settings, databases, routes, polars, licenses and desktop settings survive recreation. |
| `charts/common` | Read-only in both apps where formats and licenses permit | A designated updater maintains a versioned local library. |
| `charts/opencpn`, `charts/qtvlm` | Application-specific chart assets/cache or licensed content | Separate writable indexes, downloaded packages, permits and activation state as required. |
| `weather`, `exchange` | Explicit per-app subdirectories plus deliberate transfer areas | GRIBs, polars, exports and imports have an owner and retention rule. |
| `secrets`, `certs` | Restricted host files mounted only where required | Restore access without committing secrets or embedding them in image layers. |
| `logs`, `captures` | Bounded, ignored/private storage | Enough diagnostic history without filling navigation storage. |
| `backups` | Local staging plus an independent backup destination | Restore requires more than another directory on the same failing disk. |

Use stable non-root user IDs and explicit ownership; do not solve permission
errors with world-writable directories. Initialize defaults only when state is
absent. Preserve existing state on every subsequent start. Inspect container
writes after configuration and chart import to find data missed by the mounts.

Do not share an application's configuration directory or active database between
two instances. Chart files being readable by both apps does not grant chart
license rights to both apps or to mobile devices. Validate activation behavior
across container recreation, host identity changes, and backup restoration before
relying on a licensed chart package.

Network storage is a later extension:

1. **Remote share mounted on BOATPI5:** the parent mounts SMB/NFS on the host;
   desktop containers receive only the needed bind-mounted directories. Keep
   share credentials and mount privileges outside those containers.
2. **BOATPI5 exports its local library:** containers use the underlying local
   directory directly; they should not mount the Pi's own SMB/NFS export back
   into themselves.
3. Prefer network shares for staging, updates, exports, and backups. Keep the
   active voyage's essential charts and application profiles on local storage.
4. If a required share is used directly, verify the mount/source identity before
   starting the service. Do not let an absent share silently become an empty
   local directory. Define whether that service refuses startup or switches to
   an explicitly identified, previously validated local copy.
5. Mount before container creation and control remount/recreation order. Default
   bind propagation is private; mounting or replacing a share later is not an
   automatic container update. Prefer deliberate recreation over broad shared
   mount propagation. [Docker bind-mount behavior](https://docs.docker.com/engine/storage/bind-mounts/).
6. Test share loss during chart access, reconnection, permissions, file locking,
   interrupted updates, and network-free boot. Change chart-library versions in
   a controlled maintenance step; retain a previous working version.

## 9. qtVlm on iPad/iPhone and network exchange

There are three different user experiences:

| Mode | What runs on the device | What remains on the Pi |
| --- | --- | --- |
| VNC/RDP/noVNC | Remote display client | The application, chart rendering, settings, and active session. |
| Native qtVlm | A separate navigation application with its own files and licenses | Optional shared NMEA source and a desktop used for planning/exchange. |
| qtVlm Companion | A specialized companion interface | qtVlm provides its associated data/functions; this is not general desktop sharing. |

The [qtVlm App Store listing](https://apps.apple.com/us/app/qtvlm/id999110023)
confirms iPhone/iPad availability, free/basic and purchased/full functionality,
and external NMEA input over TCP/UDP/GPSD. Use the shared boat feed for onboard
position; explicitly test device GPS versus boat GPS selection. Away from the
boat, avoid confusing the remote phone's position with the vessel's position.

The manual describes export/import and Data Exchanger, including TCP/UDP 5555
(PDF pages 25 and 46–48). Treat transfers as explicit operations, not continuous
profile synchronization. Test route/POI names, coordinate accuracy, conflict
handling, and changes made independently on both devices. Keep a GPX or vendor
export/import fallback when discovery fails across routed networks.

The vendor's [Companion description](https://www.meltemus.com/index.php/en/)
identifies Android/Android Wear; do not promise an iOS Companion. Its
[separate manual](https://download.meltemus.com/qtvlm/companion_documentation_en.pdf)
describes TCP connectivity and receiving alarms. Companion is optional research,
not a dependency for the requested iPad/iPhone workflow. Test mobile backgrounding,
sleep, and alarm delivery separately; remote screen access does not establish
an unattended alarm guarantee.

## 10. Build, graphics, and operations

Build application packages into versioned images during a controlled build,
not with `apt update` at every boot. For qtVlm, use the permitted packaging method
identified in the license gate. Retain enough local images/artifacts to start and
roll back without WAN. Freeze digests and dependency manifests at acceptance;
updates are reviewed releases, not automatic floating-tag pulls.

Use a container-appropriate init/supervisor for the desktop, application, and
access processes, with signal forwarding and graceful stop. Do not assume a
full systemd host exists inside an ordinary container. Confirm restart policy,
startup ordering, profile locking, log rotation, and an application save/stop
timeout. Separate process health, display health, input freshness, and storage
health. Docker's “unhealthy” status alone does not perform recovery.

Start with software rendering to establish correctness. Record the actual GL
renderer and CPU load; then evaluate hardware acceleration only if required.
Inspect the Pi's DRM nodes, kernel/Mesa compatibility, group permissions, and
what the selected virtual X server supports. Passing `/dev/dri` is not proof
that chart rendering or remote-display encoding uses the GPU. Newer upstream
Xvnc documentation includes DRM support, but the selected distribution build
must be checked. Avoid treating Intel/AMD examples as Pi validation.

Measure separately:

- Chart rendering correctness and pan/zoom responsiveness, with OpenGL on/off
  where supported, raster/vector charts, day/night modes, and AIS overlays.
- Encoding/transport load at Mac and iPad resolutions, including two observers.
- qtVlm routing/GRIB workload alongside OpenCPN and the other existing Pi services.
- CPU, memory, swap pressure, temperature/throttling, disk writes, and bandwidth.

Provisional test budgets: keep at least 4 GiB host memory available under the
agreed combined workload, aim for at most 6 GiB combined steady navigation memory,
and avoid sustained CPU saturation or thermal throttling. These are reviewable
engineering targets, not measured capacity or hard container limits. Set final
limits after observing peaks; an OOM kill of a navigation app is a failed test.
A shared-memory size is a ceiling, not a guarantee of free host RAM.

Keep default container security confinement initially. Grant only verified
device access and required service capabilities. Do not copy `seccomp:unconfined`,
`privileged`, broad host mounts, or the Docker socket from an example without a
specific, recorded need. Application users should not administer the host.

For updates, save/stop the affected application, back up its state and license
material, build and test the new image against a **copy** of the profile, then
promote it. Rollback restores both the previous image and compatible profile
snapshot when a new version migrates data. Never launch old and new versions
against the same writable profile. Practice restore before accepting production use.

## 11. Implementation sequence and deliverables

These phases describe future authorized work. Do not execute them merely because
this plan exists. Each phase records actual results and stops promotion when its
exit criteria fail; it does not silently relax the design to make a test pass.
Use the [workbook](implementation-workbook.md) for numbered actions, command
examples, evidence records, diagnostic branches and the exact milestone gates.

| Phase / workbook steps | Work | Deliverable and exit gate |
| --- | --- | --- |
| 0 — scope / 00 | Prepare test records, actual clients and static fixtures; keep all navigation inputs off. | Required workflows, targets and optional scope recorded. |
| 1 — inventory and preparation / 01–02 | Read-only host inspection, then select real storage/ports/permissions and prepare the isolated bench. | G0: verified platform/capacity, recovery access and installation parameters. |
| 2 — desktop proof / 03–04 | Prove persistent VNC/noVNC access on Mac/iPad and evaluate same-display RDP; compare alternatives if needed. | G1: usable native/browser paths with authenticated access and retained sessions. |
| 3 — OpenCPN / 05 | Verify packages, install at build time and exercise static charts, route editing/export and saved state. No input feed. | Correct chart display and practical software workflows. |
| 4 — qtVlm / 06 | Resolve artifact/license/dependency questions; exercise charts, static GRIB/polars, routes and persistence. No input feed. | G2: both applications independently usable. |
| 5 — combined usability and clients / 07–08 | Measure both apps together; test native/browser clients, each VPN and access restrictions. | Measured interaction quality/headroom and completed client matrix. |
| 6 — operations and selected extensions / 09–11 | Offline/reboot/recreate, failure recovery, restore/rollback, static mobile/file exchange and optional SMB/NFS. Defer extensions explicitly if not selected. | Demonstrated recovery and offline operation; selected extensions pass. |
| 7 — software acceptance / 12 | Run a 24-hour software soak with static fixtures and all navigation inputs disabled. | G3: software validated on the bench; data and boat integration still untested. |
| 8 — isolated inputs / 13 | After G3, coordinate contracts and test synthetic/replay feeds, conversion, stale/invalid data, reconnect, alarms and outputs. | G4: input behavior proven in isolation before actual sources. |
| 9 — actual navigation data, last / 14 | Add actual feeds one at a time, optional identified USB/native-mobile inputs and actual boat-environment validation. Repeat relevant load/recovery tests. | G5: evidenced integration results and documented limitations; no physical command authorization implied. |

Future tracked artifacts should include `deployment/desktop/` build/supervision
assets, per-app Dockerfiles or permitted launchers, a Compose base plus optional
USB/RDP overrides, `config/navigation.env.example`, a version/source manifest,
deployment/recovery instructions, and dated acceptance results. Real settings,
artifacts, screenshots containing private positions, and backups stay ignored.
Do not add a runnable Compose file until the inventory and packaging choices
make its paths, images, ports, and permissions concrete.

Validate source with `make check`, focused image/build checks, and Compose
validation without publishing rendered secrets. Parent changes also require
`make -C ../.. check`. Commit and sync each owning repository independently as
CODEX, keeping GitHub synchronization with the owner.

## 12. Acceptance matrix

Record date, host/app/image versions, client version, connection path, input
fixture, expected result, observed result, and evidence for each test. Untested
items remain explicitly pending. Suggested timings below are provisional targets.

| ID | Test | Pass condition |
| --- | --- | --- |
| A01 | Native ARM64 build/runtime | Image and application architecture are ARM64; dependencies resolve without production CPU emulation. |
| A02 | Mac native desktop | Login, chart pan/zoom, keyboard/right-click, clipboard needs and reconnect work on the selected VNC or RDP client. |
| A03 | iPad native desktop | Touch, keyboard, orientation, zoom, app switching and reconnect work; text and controls are usable. |
| A04 | Browser fallback | Mac and iPad Safari load the locally served interface with trusted HTTPS and reconnect to the existing application. Record iPhone usability separately. |
| A05 | Session continuity | Switch native → browser → native; application PID, unsaved test dialog, viewport and active route persist. No duplicate instance/profile warning. |
| A06 | Multiple viewers | A second viewer sees the same state; control policy and server-enforced observation behavior work; resizing does not oscillate. |
| A07 | RDP extension | If selected, the xrdp gateway reaches the existing display, validates TLS and credentials, and passes A02–A06. Otherwise document RDP as deferred and retain accepted native VNC. |
| A08 | Both VPN paths | Test Tailscale and DMVPN independently from an off-LAN location; return routing, DNS, reconnect and usable throughput pass. No Pi VPN installation required. |
| A09 | Access restrictions | Intended clients connect; an unauthorized source cannot reach the desktop/backend; wrong credentials fail; WebSocket auth and IPv6 exposure are checked. |
| A10 | Persistence | Recreate each container and reboot later in the coordinated test; settings, routes, chart indexes, licenses and desktop preferences remain. Original guide and committed templates remain unchanged. |
| A11 | Offline cold start | With WAN unavailable, locally retained images, charts, assets and credentials provide both desktops and browser access; target readiness within 120 seconds of Docker/storage availability. |
| A12 | Charts/graphics | Representative permitted raster/vector charts render correctly, including symbols, labels, scale, day/night and overlays. No blank/black frames or repeatable corruption. |
| A13 | Shared replay | Both apps show known fixture position, speed, heading/units and AIS vessel identities within fixture tolerances; no duplicate targets from competing inputs. |
| A14 | Invalid/stale source | Halt a 1 Hz ownship fixture while keeping its network connection open; proposed stale indication within 5 seconds, no false valid zero or refreshed old fix. Define separate realistic AIS thresholds. |
| A15 | Reconnect | Restart the data server and interrupt the viewer path independently; target recovery within 10 seconds locally and 30 seconds over the tested VPN after restoration. No manual profile reset. |
| A16 | No outputs/loops | Inspect application settings and captured traffic in the test environment; no autopilot/waypoint control output, echo loop, unintended gateway command, or internet position upload. |
| A17 | USB identity/recovery | If included: non-root reader uses the identified device; absent/unplugged/replugged device produces a clear stale state; documented recreate/recovery works without broad privilege. |
| A18 | App/access isolation | Restart one app and separately its browser/gateway process; the other app and shared acquisition continue. A lost viewer does not stop input processing. |
| A19 | Native qtVlm mobile | iPhone/iPad consume the chosen boat feed with correct GPS source, licensed offline charts and full-feature requirements understood; this is recorded separately from screen sharing. |
| A20 | File/data exchange | Explicit route/POI/GRIB transfer preserves agreed data and handles conflicts; export/import fallback works when network discovery does not. |
| A21 | Backup restore/rollback | Restore into a separate profile/container; recover routes/settings/eligible licensed assets and reach offline readiness. Roll back a test upgrade using its compatible state snapshot. |
| A22 | Combined resource/soak | First run both apps for 24 hours with static charts/GRIBs, routing bursts and viewers, without feeds. Repeat relevant tests with fixture/live input in the later integration stages. No crash/OOM, unbounded growth, unacceptable lag or sustained throttling; record headroom for other projects. |
| A23 | Alarm presentation | Exercise visual/audio indications, disconnect, device sleep and backgrounding; document what reaches each client. Do not equate a running remote desktop with reliable unattended alarm delivery. |
| A24 | Storage pressure/failure | Simulate limits using disposable test storage; clear errors, bounded logs and no silent loss of production routes. Never fill the live host disk to run this test. |
| A25 | Later SMB/NFS | Missing share at startup and loss during access are detected; essential local charts remain usable; no writes land in an unintended empty mount directory. |

Acceptance now has separate milestones. **Software acceptance (G3)** covers
A01–A12 for the selected scope, the viewer part of A15, app/access isolation in
A18, A21–A22, local indication/transport tests from A23, and A24. A07 remains
optional unless RDP is selected as required. The disabled-input/output baseline
is checked early, but the full A16 traffic/loop proof belongs to integration.
Static portions of A19–A20 and A25 apply when those optional features are included.

**Integration acceptance (G4/G5)** adds A13–A14, the data portion of A15, full A16,
acquisition isolation in A18, navigation-triggered A23, and repeated A22 with input
load; A17 and mobile live-feed A19 apply if selected. See the workbook's ID mapping
for details. Software acceptance is not boat/data acceptance. Browser and at least
one native protocol must pass on Mac and iPad. Record scope reductions explicitly;
unavailable VPN/client/hardware tests remain untested, never automatically passed.

## 13. Corrections to the Gemini starting point

| Reference suggestion | Treatment in this plan |
| --- | --- |
| Use Webtop as the automatic answer | Keep it as an alternative; current Selkies/browser architecture differs from older Guacamole/xrdp examples. |
| Install xrdp and switch seamlessly to the browser | Require proof that both access the same display. Default xorgxrdp can create a separate session. |
| Install/update navigation packages in container startup scripts | Build pinned application images or use a permitted pre-staged artifact; startup must work without WAN. |
| Assume Ubuntu host version selects the container userspace | Select userspace per application ABI and package availability; test against the shared host kernel/graphics. |
| Bind to a `100.x` VPN address | Use an actual Pi-owned private address; the existing VPN terminates elsewhere. |
| Use HTTP because the VPN is encrypted | Keep browser HTTPS and authenticated WebSockets; the gateway-to-Pi segment is separate. |
| Map `/dev/dri` and expect acceleration | Measure the actual renderer and encoding path on this Pi. |
| Add an internal `dialout` group and assume USB access | Match numeric host device GID, protocol, open mode, and single ownership. |
| A stable USB name plus restart always fixes hotplug | Verify remapping; recreate when device nodes change. |
| Use privileged mode or the entire USB bus for convenience | Expose only the identified required device in an optional configuration. |
| Embed a desktop password in Compose/startup commands | Use restricted secret inputs and verified endpoint authentication; exclude secrets from images and Git. |
| Assume a mobile app mirrors the Pi or shares all chart licenses | Treat native mobile, remote desktop, and Companion as separate products/workflows. |

## 14. Open items before implementation

The design can be reviewed now without these details. Resolve them during the
relevant phase rather than inventing values:

- Actual BOATPI5 kernel/OS/architecture, storage reliability/free space, services,
  GPU devices, and available resource budget.
- LAN bind address, VPN routing/source-NAT behavior, DNS/certificates, firewall
  backend, and free service ports; parent web-entry availability.
- First native Mac/iPad client and whether RDP is promoted after the proof.
- qtVlm artifact/dependency validation, applicable terms, and chart/license
  restoration behavior; final image and package pins for both apps.
- Chart areas/formats, required plugins, GRIB/polar sources, and offline coverage.
- Signal K endpoint and acquisition readiness, exact input contract, any USB
  hardware identity, and the intended AIS source priority.
- Which network-share scenario is wanted later, backup destination, retention,
  acceptable data-loss interval, and final recovery/performance targets.

The next implementation unit should be **workbook Steps 00–01: test records and
read-only inventory**, once the owner requests implementation. The
[proposed ADR](decisions/0001-navigation-desktop-containers.md) records the
recommendation without representing it as an accepted or deployed architecture.
