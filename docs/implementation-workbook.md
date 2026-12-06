# BOATPI5 implementation, test, and validation workbook

Owner stopping point, 2026-12-05: OpenCPN work is paused with the usable bench
left available; qtVlm remains on hold. Resume only the next owner-selected task.
The [final handoff](handoff.md#opencpn-stopping-point--2026-12-05) records the
12-catalog shared ENC library, verified legacy RNC extraction, chart-group
switching, access and remaining issues. This pause does not pass incomplete gates
or authorize an unattended soak. Runtime/services were not changed at closeout.

Current network update: the owner explicitly requests normal outbound internet
behind the upstream firewall. `navigation-online.yaml` fixes the former isolated
desktop's DNS/default-route failure; actual Chart Downloader catalog update passes.
See [download evidence](testing/2026-12-05-chart-download.md). Earlier offline-start
results remain historical tests; do not keep the desktop permanently offline or
claim a new WAN-loss/reboot test from this correction.

Current browser update: the owner reported pan/zoom regression in Firefox and
Chrome after the native TLS split. The primary-framebuffer adapter restores
smoothness by owner confirmation; [the focused test record](testing/2026-12-05-browser-performance.md)
contains measurements and authentication checks. This does not complete soak or
recovery of the revised web helper; the earlier clean reboot used the prior image.

Prepared: 2026-12-04. **Implementation in progress; OpenCPN V3D bench running.**

Current evidence is indexed by the [handoff](handoff.md) and
[README checkpoint](../README.md#what-was-completed-on-2026-12-05). OpenCPN's Mac
route workflow is rated 5/5, current monitor resizing is accepted, and the owner
confirms informal iPad browser use. Broader software/client acceptance remains open.

Earlier 2026-12-05 owner scope update: postpone qtVlm and continue OpenCPN independently;
the later stopping point above now pauses that work too.
The [follow-up](testing/2026-12-05-opencpn-followup.md) records the GPX speed
workaround, isolated chart startup, adaptive display and private HTTPS. The
[single-login record](testing/2026-12-05-single-login.md) and
[direct-native record](testing/2026-12-05-direct-vnc.md) supersede the earlier
SSH-only/two-prompt access flow. Native TLS 5901 and HTTPS 7843 both work without
SSH; the current access instructions are in the [README](../README.md#open-opencpn).
The requested iPad/iPhone scope is connection/informal use, not the full mobile
usability matrix. iPad is accepted for that scope; iPhone remains unconfirmed.
The owner now handles chart coverage/boat preferences and defers further access
checks. The [recovery/file record](testing/2026-12-05-recovery-and-files.md) adds a
clean host reboot, certificate renewal through December 31, 2028, mark/track/file
operations and verified object backup. Duplicate track import/deletion is
DEGRADED; a restored single track survives normal app restart. Keep the broader
software/recovery gates open and all feeds disabled.

This is the working procedure for turning the [high-level design](deployment-plan.md)
into a usable OpenCPN and qtVlm installation. Use the design for the reasons behind
the choices and this workbook for the order of work, tests, evidence, and decisions.
The owner's latest sequencing requirement takes precedence: **prove the software
and its usability on the bench before connecting navigation data or moving toward
boat installation. Actual navigation data is the final stage.**

Steps 00–02 now have a Mac-only disposable-proof baseline and Step 03 has
server/protocol evidence. Runnable desktop assets and private installation
settings exist. Human client acceptance and the broader route/recovery matrix
remain open. The owner's Mac-first, single-operator scope now has an accepted
VNC/browser transport for Step 05, now extended by accepted informal iPad use.
Full mobile/observer capabilities are still open and optional RDP is deferred;
the earlier record's unavailable-iPad condition is historical. This scoped
progression is not full G1 or release acceptance.
Commands for later steps remain future procedures until separately evidenced.

## 1. How to use this workbook

Work through the numbered steps in order. Finish the exit check before depending
on that step. A failed experiment is useful evidence: record it, preserve the last
working configuration, change one variable, and repeat the affected test. Do not
call an installation successful merely because the container is running.

Execution locations are **W** = workstation/repository, **P** = BOATPI5 over SSH,
**C** = named container through Compose, and **UI** = actual Mac/iPad/browser.
Human interaction tests need the real client and an operator; shell checks cannot
substitute for touch, readability, perceived delay, or client audio behavior.

Use these outcomes consistently:

| Outcome | Meaning and next action |
| --- | --- |
| NOT RUN | No evidence yet; never count as a pass. |
| PASS | Expected behavior and agreed usability targets were demonstrated. |
| DEGRADED | Works, but an annoyance, performance cost, or limitation remains. Record severity and workaround; do not silently promote it. |
| FAIL | Required behavior is wrong, unreliable, or unusable. Diagnose and retest before passing the gate. |
| BLOCKED | A dependency, license, client, route, or facility is unavailable; record what unlocks the test. |
| DEFERRED | An optional feature is explicitly outside this release; say what is missing. It has not passed. |

For each session, copy [the test record](testing/test-record-template.md) into
ignored `local/validation/` or `logs/validation/`. Record raw evidence there;
commit a sanitized result summary under `docs/testing/` when tests actually occur.
Keep charts, manuals, licenses/keys, private addresses, screen captures, and logs
out of Git. A run record must name the Git commit, image digests, application and
client versions, test data, steps, actual results, and remaining issues.

### Gates and execution tracker

This tracker distinguishes scoped bench progress from complete gate acceptance.
See the dated record for failures, fixes and remaining client tests.

| Step | Work | Required before continuing | Current state |
| --- | --- | --- | --- |
| 00 | Agree test scope and prepare records | Client/task matrix and no-feed boundary recorded | PASS for single-operator Mac bench; NOAA Traverse City charts prepared; GRIB/polar pending |
| 01 | Read-only BOATPI5 inventory | G0: actual platform, capacity, ports, storage and recovery access known | PASS for bench subset; physical recovery access confirmed; further VPN checks owner-deferred |
| 02 | Prepare isolated bench storage and access | Paths, ownership, network restrictions and private settings checked | PASS for scoped bench: private Unix sockets, direct native TLS and authenticated private HTTPS; wider integration open |
| 03 | Build one persistent desktop proof | Desktop starts at boot, native/browser reach the same session | PASS for scoped OpenCPN bench: native/browser continuity and automatic startup after clean host reboot verified |
| 04 | Compare desktop protocols and interaction | G1: usable desktop transport selected; RDP result recorded | Mac transport and informal iPad browser use accepted; full G1/mobile/observer gates open, optional RDP deferred |
| 05 | Install and test OpenCPN without feeds | Charts, route work, settings and restart work | PAUSED at owner stopping point: V3D, route geometry/persistence, shared ENC defaults, RNC extraction/display and ENC/raster switching pass within recorded scope; Mac workflow 5/5. GPX speed helper exists; duplicate-track workflow, chart initialization/rebuild issues and broader acceptance remain open |
| 06 | Install and test qtVlm without feeds | G2: both applications independently usable | DEFERRED by owner; downloaded/static-inspected only; licensing/runtime work open |
| 07 | Test both together and tune graphics | Measured performance with both applications open | Combined run deferred with qtVlm; OpenCPN-only V3D/display evidence recorded |
| 08 | Validate real clients, VPN paths and access controls | Local and remote client matrix completed | IN PROGRESS: direct TLS/full-password/CIDR/resize and browser handoff checks pass; Mac and informal iPad accepted; further access checks owner-deferred; iPhone/wider matrix unconfirmed |
| 09 | Validate persistence and offline startup | Recreate and coordinated reboot retain state; no WAN dependency | IN PROGRESS: app/container persistence and startup with external container TCP/DNS unavailable pass; clean host reboot passes; full-site WAN loss open |
| 10 | Practice failure recovery, restore and rollback | Recovery is demonstrated, not just documented | IN PROGRESS: clean restart and disposable same-version object restore/deletion recovery pass; full archive, hard power/storage faults and image/state upgrade rollback open |
| 11 | Evaluate optional mobile/file/share workflows | Selected features pass; others explicitly deferred | IN PROGRESS: Finder encrypted SMB and keyed-SSH transfers pass; layer lifecycle tested with visibility reset on restart. Broader clients/load open |
| 12 | Run soak and software acceptance | G3: software accepted for later integration; no navigation feeds yet | NOT RUN |
| 13 | Test isolated synthetic/replayed inputs | G4: input behavior understood before any actual feed | NOT RUN |
| 14 | Integrate actual navigation data, last | G5: separately evidenced live-input/boat acceptance | NOT RUN |

Steps 00–12 use only static chart files, saved GRIB samples, polars, and invented
test routes/POIs. Disable automatic connections, GPS/gpsd, live AIS downloads,
Signal K/NMEA feeds, USB receivers, mobile location, and position uploads. Do not
install a shared data service as a prerequisite for these steps. Synthetic/replay
data is deliberately postponed to Step 13 so it cannot distract from software
acceptance. None of these stages authorizes autopilot or other physical outputs.

### Initial usability targets

Record the selected targets in Step 00; these are proposed starting criteria,
not measured performance or upstream guarantees. A change to a target needs a
reason in the result record, not a quiet edit after a failure.

| Area | Initial target and measurement |
| --- | --- |
| Ordinary interaction | Menus/click feedback normally within 0.5 seconds on LAN and 1 second over each VPN. Record 10 repetitions, median and worst; manual/video timing is approximate. |
| Chart movement | Complete 10 pans and 10 zooms in each app without lost gestures, corrupt frames, repeated freezes over 2 seconds, or unreadable symbols. Record chart type/extent and render settings. |
| Route task | Create, edit, save, export and reopen a five-waypoint test route without input workarounds that make the client impractical. Record elapsed time and operator rating. |
| Reconnection | Existing desktop becomes usable within 10 seconds on LAN / 30 seconds over VPN after the path is restored. Application and unsaved dialog remain alive. |
| Offline startup | Both apps and browser entry usable within 120 seconds after Docker and required local storage are available; separately record total host boot time. |
| Memory/headroom | Initially target at least 4 GiB host MemAvailable and at most 6 GiB combined steady navigation usage, including access helpers. Record peaks separately and coordinate other-project capacity. |
| Stability | No unexplained application exit, OOM, profile corruption, sustained resource growth, or repeated throttling during the 24-hour software soak. |
| Human usability | Operator rates each required client/app workflow 1–5: 1 unusable, 2 difficult, 3 tolerable, 4 comfortable, 5 easy. Target at least 4 for normal work; document any accepted exception. |

Long chart indexing or GRIB routing calculations are measured separately from
ordinary interaction. A long calculation with progress and a responsive cancel
control is different from a frozen desktop. Test route planning is not a claim
that charts, routing results, or the system are suitable for a real passage.

## 2. Step-by-step procedure

### Step 00 — Establish the test run

**Location:** W and operator. **Changes:** records only.

1. Read the child and parent handoffs, check both Git worktrees, and identify the
   exact navigation commit being tested. Preserve unrelated work.
2. Start a test record. List the actual Mac and iPad models, OS versions, candidate
   native clients and browsers. Add iPhone, Windows, TV/Firestick only if selected
   for this round; an untested device is not supported by implication.
3. Record the required usage: one controlling operator, optional observers,
   switching devices without losing state, local operation and each existing VPN.
   Native VNC plus browser is the first baseline. Evaluate RDP explicitly in Step
   04; if it becomes a required feature, its failures block acceptance.
4. Select a small, legally usable raster/vector chart set, one saved GRIB, one
   polar where needed, and invented route names prefixed `BENCH-`. Record source,
   license, checksums and expected coverage privately. No live position is needed.
5. Record the targets above, anticipated normal display size (start at 1600×900),
   and which optional Step 11 capabilities are in this release.
6. Establish a recovery path before later host reboot/network tests: known-good
   SSH, an onsite operator or console when necessary, and other services affected.

**Exit/evidence:** filled run header and client/fixture matrix. Unavailable charts
or clients block their tests; do not buy licenses, change hardware, or mark them
passed to bypass that dependency.

### Step 01 — Inspect BOATPI5 without changing it

**Location:** W → P. **Prerequisite:** Step 00. **Changes:** none on the host.

1. Read only `BOATPI5_IP` and `BOATPI5_USERNAME` from the parent's ignored
   `GLOBAL.env` as data; use the existing SSH key. Never shell-source the file.
   Set `NAV_SSH_TARGET` locally to the verified user/address, not a guessed alias.

   ```sh
   # W; NAV_SSH_TARGET must already contain the verified connection target.
   : "${NAV_SSH_TARGET:?Set the verified BOATPI5 SSH target}"
   ssh -o BatchMode=yes -o StrictHostKeyChecking=yes "$NAV_SSH_TARGET"
   ```

   If the key/host identity is unknown or changed, verify it through the existing
   management process; do not disable checking or try stored passwords blindly.
2. Run these read-only checks on P and save results privately:

   ```sh
   date -u
   cat /etc/os-release
   uname -rm
   dpkg --print-architecture
   id
   free -h
   lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
   df -hT
   docker context show
   docker context inspect --format '{{.Endpoints.docker.Host}}'
   docker version
   docker compose version
   docker info --format '{{.Name}} {{.Architecture}} {{.OSType}} {{.DockerRootDir}}'
   docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
   docker compose ls
   ss -lntup
   ip -brief address
   ip route
   ```

3. Confirm the Docker endpoint actually belongs to BOATPI5; a remote Docker
   context would send later operations elsewhere. Inspect existing service
   definitions through their owning project, rather than dumping container
   environments containing secrets. If Docker access is denied, resolve the
   existing administration method with the parent; do not automatically add users
   to the privileged Docker group.
4. Inspect `/dev/dri`, `/dev/serial/by-id` if present, numeric group IDs, thermal
   zone labels/temperatures and existing throttling/error reports. Missing serial
   hardware is expected at this stage. Do not install tools or attach devices
   just to make inventory look complete. Ubuntu may not provide `vcgencmd`.
5. Observe idle host CPU, memory and disk activity for at least 60 seconds. Record
   storage medium, free space, mount type, cooling/power concerns and existing
   workloads. Identify the actual firewall backend, IPv6 exposure and HTTPS
   entry; use the parent's read-only inspection procedures.
6. Record free candidate ports, the Pi's real private bind address, UID/GID for
   application files, and candidate storage/backup locations. Verify that the
   existing Tailscale and Cisco DMVPN gateways route to that address. Do not
   assume that BOATPI5 has either VPN interface or a Tailscale address.

**G0 exit:** owner-reported Pi 5/16 GB/Ubuntu Server 26.04 is confirmed or corrected
with evidence; ARM64 and Docker/Compose are usable; storage/headroom and recovery
access are sufficient. Resolve incompatible OS/architecture, port collisions,
storage faults or insufficient resources before building. Record host/shared
changes in the parent repository, application changes here.

### Step 02 — Prepare the bench boundary and persistent directories

**Location:** W/P and parent network configuration. **Prerequisite:** G0.

1. Select and record `NAV_REPO_DIR` (Pi checkout), `NAV_DATA_ROOT` (local persistent
   storage), a distinct backup destination, the verified app UID/GID, private bind
   address and unused ports. Actual paths belong in ignored installation settings;
   commit only safe examples. Do not assume workstation paths exist on the Pi.
2. Bring a clean checkout of the reviewed child commit to P through the approved
   Git/access method. Do not copy `GLOBAL.env`, the workstation's SSH private key,
   or its credential helper. If Pi-to-Gitea access is unavailable, transfer a
   reviewed source archive and record its commit/hash; do not change global trust
   or place the owner's token inside a container to solve checkout access.
3. Create separate `opencpn/home`, `qtvlm/home`, `charts/common`, per-app chart/cache
   directories, `weather`, `exchange`, and bounded `logs` beneath the selected
   root. Create a separate disposable `probe/home`. Assign the selected numeric
   UID/GID, and make credential files owner-readable only. No `chmod 777`.
4. Share only deliberately selected chart/GRIB files read-only; keep per-app
   indexes, configuration, license state and mutable files separate. Inventory
   writes outside HOME during Steps 05–06 and add durable mounts where needed.
   Never run two app versions against one writable profile.
5. Define a navigation-only private settings file and secret files. Commit an
   eventual `config/navigation.env.example` containing placeholders, not copied
   real values. Check ignores before creating private files in either checkout.
6. Coordinate minimal trusted HTTPS/browser access with the parent. Protect both
   the page and its WebSocket. Native access needs verified TLS or an encrypted
   tunnel; a remote gateway VPN does not itself encrypt the last LAN segment.
   Restrict published Docker ports to intended sources, including IPv6. Do not
   assume host UFW rules alone govern Docker-published ports.
7. Keep marine devices unmapped and feed endpoints unset. Use a bench network
   without access to actual marine producers; where they share a LAN, coordinate
   explicit restrictions on known producer endpoints. Permit necessary build/
   download traffic during preparation, then test without WAN later. Disabling
   application inputs and separating test traffic are both part of the record.

**Exit/evidence:** storage/permission/port table, ownership boundary, secret-file
locations without values, access design and a rollback inventory. Nothing here
requires a complete portal or a new VPN. Remove only identified new bench files/
rules when rolling back; leave other BOATPI5 services alone.

### Step 03 — Build the smallest persistent desktop proof

**Location:** W authoring, P building, UI testing. **Prerequisite:** Step 02.

1. Create future `deployment/desktop/` assets and a dedicated
   `deployment/compose/desktop-probe.yaml`. Start with native ARM64 Xfce,
   TigerVNC/Xvnc, the required D-Bus/session support and a supervised startup.
   Verify package availability/signatures for the selected base; record the base
   digest, package versions and licenses. Use a non-root desktop user.
2. Start one persistent display automatically when its container starts. Closing
   the viewer must not log out the desktop. Use bounded restart behavior, graceful
   signal handling and a health check for the desktop/session. No package installs
   or internet downloads in the startup command.
3. Use service names `desktop-probe` and `probe-web` in this proof. The second is
   a small noVNC/websockify access helper targeting that same display, with local
   browser assets. Pin its dependencies. Separating the helper lets us restart
   browser access without killing the desktop. Do not add RDP yet.
4. Persist the probe's HOME. Publish only the selected endpoints. Do not use host
   networking, privileged mode, a Docker socket mount, or broad USB/DRI mappings
   to get past a startup problem. Start with software rendering.
5. On P, set `NAV_REPO_DIR`, `NAV_COMPOSE_PROJECT`, `NAV_COMPOSE_FILE` (the probe
   file) and `NAV_SETTINGS_FILE` to the reviewed installation values. Use a unique
   project name. Define this helper in the working shell, not a global profile:

   ```sh
   navdc() {
       : "${NAV_REPO_DIR:?Set the Pi checkout path}"
       : "${NAV_COMPOSE_PROJECT:?Set the navigation Compose project name}"
       : "${NAV_COMPOSE_FILE:?Set the reviewed Compose file}"
       : "${NAV_SETTINGS_FILE:?Set the navigation-only settings file}"
       docker compose --project-name "$NAV_COMPOSE_PROJECT" \
           --project-directory "$NAV_REPO_DIR" \
           --env-file "$NAV_SETTINGS_FILE" -f "$NAV_COMPOSE_FILE" "$@"
   }
   navdc config --quiet
   navdc config --services
   navdc build desktop-probe probe-web
   navdc up -d --no-build --pull never --wait --wait-timeout 120 desktop-probe probe-web
   navdc ps
   ```

   These commands become usable only after the named files/services exist. Check
   flags against installed Compose during inventory. `config --quiet` validates
   without printing resolved settings; `--wait` depends on meaningful health
   checks and is not a GUI usability test. Keep full rendered configuration private.
   See Docker's [config](https://docs.docker.com/reference/cli/docker/compose/config/)
   and [up](https://docs.docker.com/reference/cli/docker/compose/up/) references.
6. From UI, open a text editor, type `BENCH-SESSION`, leave a dialog open, and note
   the display identity. Disconnect native access, connect through the browser,
   and return to native access. Confirm the same editor, text, dialog and desktop
   processes persist. Close all viewers for 10 minutes and repeat.
7. Restart only `probe-web`; the native desktop/editor must remain. Restart the
   desktop container deliberately; expect new processes, but retained saved
   settings. Unsaved text surviving a viewer disconnect is required; surviving
   a process restart is not assumed.

**Exit/evidence:** successful automatic startup, native/browser session continuity,
saved-state persistence and helper isolation. If black screens occur, inspect
session/D-Bus logs and VNC display startup before changing graphics or adding
privilege. On failure, retain logs and stop only these probe services.

### Step 04 — Evaluate VNC, browser and optional RDP

**Location:** UI/P. **Prerequisite:** Step 03. **Gate:** G1.

1. On the actual Mac and iPad, test typing, right-click/long-press, drag, scroll,
   touch zoom, text selection, special keys, virtual keyboard, orientation change,
   device lock and app switching. Test browser and native paths separately.
2. Repeat Step 03's session switch with two viewers. Establish one controlling
   operator and server-enforced view-only access for observers. Attempt input from
   the observer to prove it cannot control. Check resizing does not bounce between
   client sizes. Record fit-to-screen versus actual desktop resolution.
3. Record text readability, input delay, clipboard behavior and reconnect timing.
   Note whether file transfer is supported; do not make clipboard or browser
   upload the sole route/backup mechanism.
4. Add an optional xrdp gateway proof targeting the existing fixed VNC display.
   Avoid the default Xorg login path that can create another session. Pin versions,
   validate TLS/credentials, and repeat the editor/PID test across RDP, VNC and
   browser. A second desktop is a failed same-session test even if RDP looks good.
5. Record audio separately. VNC/noVNC do not establish an audio channel, and an
   xrdp-to-VNC gateway does not automatically add application audio. If sound is
   required, test an explicit audio solution or another candidate; silent remote
   alarms cannot be recorded as a passed audio test.
6. If the custom desktop is unusable after a bounded diagnostic attempt, benchmark
   an ARM64 Webtop/Selkies candidate in a separate profile, project and ports using
   the same tasks. Record its actual native-access capability, GPU requirements,
   resource cost and browser performance. Do not assume it offers RDP/VNC because
   its web UI works. Do not install the deprecated rdesktop image as a shortcut.

**G1 exit:** choose a comfortable native path and a working browser fallback for
Mac/iPad, or explicitly record the missing capability as blocked. Record RDP as
accepted, rejected with evidence, or deferred; do not abandon the user's preference
without explaining the result. Update the proposed ADR with measured reasons.
Retain only the selected proof for the next steps; stop comparison stacks.

### Step 05 — Install and exercise OpenCPN, with no input connections

**Location:** W/P/UI. **Prerequisite:** G1.

1. Verify current official ARM64 package availability for the chosen userspace.
   The [design's candidates](deployment-plan.md#4-software-evidence-and-version-selection)
   are research observations, not permanent version pins. Record source, exact
   package/version, dependencies, image digest and license. Preserve APT signature
   verification.
2. Create the future OpenCPN build and `deployment/compose/navigation.yaml` with
   `opencpn-desktop` and `opencpn-web`. Reuse the proved desktop/access pattern,
   application autostart and separate durable HOME. Include chart paths and
   supervised graceful shutdown; keep all feeds and outputs disabled.
3. Select a new navigation project name and change `NAV_COMPOSE_FILE` to this
   application file. Stop the proof before reusing any ports. Validate/build/start:

   ```sh
   navdc config --quiet
   navdc build opencpn-desktop opencpn-web
   navdc up -d --no-build --pull never --wait --wait-timeout 120 opencpn-desktop opencpn-web
   navdc exec -T opencpn-desktop dpkg --print-architecture
   navdc exec -T opencpn-desktop dpkg-query -W -f '${Package} ${Version} ${Architecture}\n' opencpn
   ```

4. Confirm the running OpenCPN version in its About dialog, not just its image
   label. Check connection settings: no serial, gpsd, Signal K, NMEA, live AIS,
   output or upload connection. An absent ownship fix is expected here.
5. Load the permitted charts. Test coastline/labels/symbols, scale changes,
   raster/vector selection where available, day/night mode, pan/zoom and chart
   indexing time. Test graphics settings one at a time and record the renderer.
6. Create `BENCH-OPENCPN-01` with five waypoints; move one, insert/delete one,
   rename/save, close/reopen, export to the exchange folder and import a copy.
   Verify names, coordinates, ordering and units. Avoid activating route output.
7. Change units/display preferences and window placement. Restart the application
   normally, then the container. Confirm saved route, chart paths/indexes and
   preferences. Inspect changed files and document durable paths outside HOME.
8. Repeat the ordinary tasks on Mac native and browser. Record missing chart
   entitlements/plugins as limitations; add only plugins needed for selected
   software workflows after the basic app passes.

**Exit/evidence:** reproducible installation and usable offline chart/route work,
version/path inventory and screenshots held privately. If graphics fail, compare
software/OpenGL settings with the same chart; if state disappears, fix mounts and
ownership before adding qtVlm. Never count a blank basemap as chart acceptance.

### Step 06 — Install and exercise qtVlm independently

**Location:** W/P/UI. **Prerequisite:** Step 05; keep OpenCPN available as a baseline.

1. Reconcile the vendor's currently inconsistent version pages and inspect the
   selected Pi 5 ARM64 archive, its applicable terms and dependency requirements.
   The design observed a Bookworm/Pi 5 build; Ubuntu host/container compatibility
   still needs proof. Record the trusted download source/hash and inspect binary
   architecture before executing it. Do not infer redistribution permission from
   free pricing.
2. If terms allow the chosen packaging, build it reproducibly. Otherwise use an
   owner-obtained artifact in ignored storage with a permitted local installation/
   mount method; document that dependency. If terms remain unclear, mark packaging
   blocked and resolve it before distributing images containing the binary.
3. Add `qtvlm-desktop` and `qtvlm-web` to the application Compose file, using a
   separate HOME, profile, ports and chart/index/license state. Start the app from
   its required installation directory. Preload required GSHHS/assets while online;
   no first-launch download may remain hidden until the offline test.

   ```sh
   navdc config --quiet
   navdc build qtvlm-desktop qtvlm-web
   navdc up -d --no-build --pull never --wait --wait-timeout 120 qtvlm-desktop qtvlm-web
   navdc exec -T qtvlm-desktop dpkg --print-architecture
   ```

4. Verify the About version and binary architecture. Disable navigation inputs,
   GPS/autoconnect, internet AIS, sharing/upload and control outputs. Keep NMEA
   gateways and USB absent. Check startup logs for missing libraries/Qt plugins.
5. Repeat OpenCPN's chart/display/route workflow using `BENCH-QTVLM-01`; compare
   workflow usability, not identical menu labels. Export/import a supported route
   format and record any losses between applications instead of assuming parity.
6. Open the saved GRIB and polar. Step through weather times, inspect units and
   legends, and run a small routing calculation using an explicitly selected test
   start point. Record duration, progress/cancel responsiveness and memory peak.
   If a function insists on a position source, defer that function to Step 13;
   do not connect live GPS to satisfy it.
7. Restart the app/container and repeat with network downloads unavailable to the
   application. Confirm chart/weather assets, settings and permitted license state
   remain. Inventory actual `.qtVlm` and any other write locations rather than
   assuming a single folder holds everything.

**G2 exit:** both applications separately perform the selected software tasks.
Package/graphics failures remain local to the affected app. Test a documented
alternative userspace against a copied profile before considering a host-native
fallback; record the evidence and update the ADR before changing direction.

### Step 07 — Run both applications and measure the experience

**Location:** P/C/UI. **Prerequisite:** G2. **Inputs:** still none.

1. Run both desktops and their access helpers with the same charts/settings used
   individually. Stop unused comparison/probe stacks. Capture five minutes idle,
   then a 15-minute repeatable workload: pan/zoom each app, edit routes, run the
   saved qtVlm routing exercise, switch viewers, and open a second observer.
2. Sample host CPU, MemAvailable, swap activity, disk latency/free space, container
   CPU/memory/restarts, temperature and any available throttling indicators. Save
   timestamped samples every 10 seconds during this short workload; use the same
   sampling interval for comparisons. Keep instrumentation modest and bounded.
   The following are spot checks, not the complete monitoring implementation:

   ```sh
   # P; navdc still targets the application project/file from Steps 05–06.
   NAV_OC_ID=$(navdc ps -q opencpn-desktop)
   NAV_QT_ID=$(navdc ps -q qtvlm-desktop)
   : "${NAV_OC_ID:?OpenCPN desktop is not running}"
   : "${NAV_QT_ID:?qtVlm desktop is not running}"
   docker stats --no-stream "$NAV_OC_ID" "$NAV_QT_ID"
   docker inspect --format '{{.State.Status}} OOM={{.State.OOMKilled}} restarts={{.RestartCount}}' "$NAV_OC_ID" "$NAV_QT_ID"
   free -h
   vmstat 1 10
   ```

   Include web/RDP helpers in total navigation usage. Container CPU on Linux can
   exceed 100% when it uses multiple cores; record core count and distinguish that
   from normalized host CPU. Container memory and host MemAvailable measure
   different things. Docker documents the available [stats fields](https://docs.docker.com/reference/cli/docker/container/stats/).
3. Repeat the fixed pan/zoom and route tasks; record delays, task time, readability
   and 1–5 ratings for each app/client. Compare individual versus simultaneous
   operation and identify whether routing/indexing starves the other desktop.
4. If performance is poor, change one variable per run: display resolution,
   client scaling/encoding, chart extent, application graphics mode, or renderer.
   Capture the actual GL renderer using a tool included in the diagnostic image;
   a mounted `/dev/dri` directory alone proves no acceleration.
5. Test acceleration only if needed and available: record the precise render node
   and numeric permissions, expose that node with least privilege, and compare
   against the software baseline using the same workload. The existing Xvnc and
   distro versions may not support the desired acceleration path. A newer base
   or Webtop/Selkies comparison is an experiment, not an automatic improvement.
6. Set resource/log limits after measuring representative peaks. Record why each
   limit leaves headroom; do not solve high memory use with a limit that causes
   OOM during normal routing. A `/dev/shm` size is a ceiling, not reserved RAM.

**Exit/evidence:** comparison table with configuration, median/worst interaction,
task time, memory peak/steady usage, host headroom and issues. Stop tuning when
the selected setup meets targets; rerun affected tests after a meaningful change.
If it remains degraded, choose a measured alternative or keep the gate open.

### Step 08 — Test real clients, each VPN and access restrictions

**Location:** UI plus parent network checks. **Prerequisite:** Step 07.

Run this matrix for **both** applications. Record client versions, negotiated
resolution, selected native protocol and connection path in each result.

| Client | LAN | Off-LAN via Tailscale gateway | Off-LAN via Cisco DMVPN |
| --- | --- | --- | --- |
| Mac native client | Required | Required | Required |
| Mac browser | Required | Required | Required |
| iPad native client | Required | Required | Required |
| iPad Safari | Required | Required | Required |
| iPhone remote desktop/browser | Selected scope or deferred | Selected scope or deferred | Selected scope or deferred |
| Additional PC/TV/Firestick | Selected scope or deferred | Selected scope or deferred | Selected scope or deferred |

1. On LAN, repeat chart/route tasks, native → browser → native continuity, observer
   restrictions and device sleep/reconnect using the real applications. Note app
   PID and unsaved dialog before switching; do not use a saved route alone as
   proof of the same running session.
2. Move the client off the boat/bench LAN. Test one VPN route at a time using the
   existing external hardware. Verify the path/source at the gateway or host so
   success through Tailscale is not misreported as DMVPN success. An iPad need
   not terminate DMVPN itself if its test network routes through that gateway.
3. Check private DNS, certificate trust, return routes, source NAT and sustained
   usability. Interrupt only the client path, restore it and time reconnection;
   distinguish reconnect time from the intentional outage duration.
4. Try wrong credentials, an unauthenticated browser/WebSocket, and a denied
   source from an agreed test location. Verify the backend cannot bypass the
   authenticated entry. Check IPv4 and IPv6 publication. Keep TLS verification
   enabled; resolve trust with the parent's certificate configuration.
5. Check app switching, iPad screen lock and backgrounding. Record disconnect
   policy and whether returning resumes the same state. Test visual warnings and
   an available local audio/test-notification function without navigation input;
   record each actual delivery path. If there is no suitable test function,
   navigation-triggered alarm behavior stays untested until Step 13.

**Exit/evidence:** completed matrix and access-control results. If one VPN facility
is unavailable, local tests may continue, but full remote acceptance stays blocked
or explicitly reduced in scope. Do not install a VPN container on BOATPI5 to hide
a routing problem. Browser fallback shares the same host/desktop failure domain.

### Step 09 — Prove persistence and operation without WAN

**Location:** P/UI. **Prerequisite:** Step 08 results and a verified recovery path.

Scoped OpenCPN evidence: the December 5 clean host reboot passed after the owner
confirmed physical recovery access. Saved objects/charts survived and the app
started before a viewer connected; verified HTTPS returned in 46.5 seconds. This
is not power-loss or full-site WAN-loss evidence. See the
[record](testing/2026-12-05-recovery-and-files.md) before repeating a restart.

1. Save named routes, preferences, chart paths/indexes, window layout and permitted
   license state in each application. Record what must survive and take a first
   stopped/consistent backup. Unsaved work is not part of the restart guarantee.
2. Recreate each application container separately from its already built image:

   ```sh
   # P; first confirm durable mounts and the backup for this step.
   navdc up -d --no-build --no-deps --force-recreate --pull never --wait --wait-timeout 120 opencpn-desktop
   navdc up -d --no-build --no-deps --force-recreate --pull never --wait --wait-timeout 120 qtvlm-desktop
   ```

   Confirm new container/process identity, retained saved state and working
   reconnect from each web helper. Helpers must recover when the desktop backend
   is recreated; fixed stale backend IPs are a failure. Check actual bind mounts
   and ownership if profiles reset. Container writable layers are not persistence.
3. Arrange a WAN outage that preserves LAN, SSH/recovery access and unrelated
   workloads. Prefer a dedicated bench network or scoped network controls; do
   not unplug a shared router or replace the Pi's routes from the only remote
   session. Record exactly what was blocked and verify external access fails.
4. With WAN unavailable, close/reopen native clients and test browser entry from
   a fresh/private browser context. Then stop/start the navigation stack with
   locally cached images; confirm no hidden pull, apt install, CDN, online login,
   DNS, GSHHS or license dependency. Review requests/logs privately.
5. In a coordinated host maintenance window, reboot BOATPI5 cleanly with recovery
   access ready. Measure total boot time and desktop readiness from Docker/storage
   availability. Prove required host mounts, stack startup and application startup
   happen without an interactive SSH login or viewer connection. Check all other
   existing workloads recover too. Do not test power removal here.
6. Repeat the chart and saved-route tasks locally while offline. Restore the
   scoped WAN change and confirm management access and normal routing afterward.

**Exit/evidence:** recreate/reboot/offline timing and retained-state checklist.
If a maintenance window is unavailable, mark host reboot NOT RUN rather than
substituting a container restart. Essential charts/assets remain local; optional
internet services can fail clearly without preventing these software tasks.

### Step 10 — Practice failures, backup restore and upgrade rollback

**Location:** P/UI; destructive simulations use disposable copies only.
**Prerequisite:** Step 09 and a known-good saved baseline.

A stopped full-stack archive and a final object `.bkp` were copied off the Pi and
verified on December 5. A later [isolated restore](testing/2026-12-05-files-transfer.md)
recovered the full object database using the pinned image and separate HOME,
including reversal of a test-mark deletion from the Mac backup. Full archive,
image/state upgrade rollback and storage-failure drills remain open.

1. Write a short recovery runbook naming the service, symptoms, useful logs,
   expected recovery time and escalation. Add the verified paths and image pins
   to the private installation record. App/UI health, desktop transport health
   and later data freshness are separate signals.
2. In the bench installation, stop an application process and observe the
   supervisor/recovery behavior. Then stop one desktop container and restart it.
   Record exactly what restarted, what saved state survived and what the operator
   saw. Restart each web/RDP helper separately: desktop PID/state and the other
   application must survive. Docker health status alone does not restart a hung
   process; test the mechanism actually implemented.
3. Shut applications down cleanly for a consistent backup. Include separate
   profiles, writable chart/index/license state where copying is permitted,
   exchange files, private settings/secrets as appropriate, version manifest and
   restore instructions. Protect secret-bearing backups and retain a copy outside
   the primary data device. Record checksum, size and elapsed backup time.
4. Restore to a distinct storage root and unique Compose project with separate
   ports and copied settings. Confirm no writable path points back to the original
   profiles. Keep all feeds/outputs disabled in the restore too. Start it offline,
   reopen the test routes/charts and verify preferences. Record restore time and
   missing assets; a successful archive command is not a restore test.
5. Using this disposable clone, rehearse one candidate upgrade. Preserve the old
   image and pre-upgrade compatible profile snapshot. Check startup and the same
   chart/route task, then roll back **both image and state**. Never aim an older
   binary at a profile migrated by a newer one without proven compatibility.
   If no real candidate upgrade is available, rehearse image/state restoration
   now and mark version-migration compatibility pending the first update.
6. Simulate read-only/full storage only in a bounded disposable filesystem/volume
   or test quota with a verified size ceiling. Never fill the live Pi filesystem.
   Observe save errors, bounded logs, UI clarity and recovery after space returns.
   Do not run privileged fault injection inside application containers.
7. Test corrupt/missing configuration only on a copied profile; verify the
   documented recovery avoids silent deletion of the original. Re-check original
   applications and unrelated services after each experiment.
8. Stop the restore/test project and remove only positively identified disposable
   data after retaining results. Keep the accepted backup, pinned images and
   compatible snapshots. Do not use global prune, `down -v`, or a Docker daemon
   restart as routine cleanup.

**Exit/evidence:** demonstrated recovery/restore/rollback results, recovery times
and corrected procedures. Unexplained data loss, silent save failure or a restore
that depends on the original profile blocks software acceptance.

### Step 11 — Optional mobile, file exchange and network storage

**Location:** UI/P/parent. **Prerequisite:** local storage and recovery are proven.

The owner selected a Finder share. Parent encrypted SMB3 exports only the existing
local exchange directory; it adds no remote-storage dependency to OpenCPN. Actual
Mac bidirectional hashes, permissions, login/source restrictions, service stop/start
and reconnect pass. Temporary/persistent layer lifecycle is recorded with restart
visibility limitations. See [the dated evidence](testing/2026-12-05-files-transfer.md).

Perform selected capabilities before Step 12. Otherwise record them DEFERRED;
they are not prerequisites for the initial local-storage release. Future additions
reopen their affected software tests before being combined with live integration.

1. **Native qtVlm on iPhone/iPad:** treat it as a separate installation, not screen
   sharing. Confirm current app/license/chart entitlements and any purchase needed
   before acquiring it. Disable device location and external boat inputs. Test
   static charts, saved GRIBs, route editing, offline reopening and usability.
   This does not prove mobile GPS, live feed handling or background alarms.
2. **Explicit file exchange:** export a `BENCH-` route/POI/GRIB between desktop
   apps and, if selected, native mobile. Test vendor Data Exchanger only after
   confirming its current protocol/ports; enable only required transfers, with
   no live boat-data sharing. Test LAN and routed VPN behavior separately.
   Discovery broadcasts may not cross VPNs. Keep explicit file export/import as
   the fallback and record coordinate/order/metadata loss and conflict handling.
3. **SMB/NFS, if selected now:** first decide whether the Pi exports its local
   library or mounts a remote share. The parent owns host mounts/export policy,
   credentials and permissions. For an exported local directory, bind the local
   path into containers; do not loop back through a network mount unnecessarily.
4. For a remote library, prove the real share is mounted before starting consumers;
   an existing empty directory is not proof. Stage essential charts locally and
   keep active profiles local. Test missing share at startup, loss during a read,
   reconnect, permission denial and controlled chart updates. Verify no writes
   fall into the underlying unmounted directory. Recreate containers after mount
   changes when required by actual bind-mount behavior.
5. Repeat offline/recreate/backup and relevant performance tests with the chosen
   storage arrangement. Do not make remote storage a hidden availability
   dependency for otherwise accepted local chart/route workflows.

**Exit/evidence:** each feature accepted with tested limitations or explicitly
deferred. Leave mobile live inputs for Step 14. No chart license expansion, file
redistribution or external share access is assumed from a successful desktop test.

### Step 12 — Run the software soak and close the software gate

**Location:** P/UI. **Prerequisite:** required Steps 00–11 tests completed.
**Navigation inputs:** still disabled, including replay.

1. Freeze a candidate Git commit, image digests and private configuration snapshot.
   Take a consistent backup. Record all selected capabilities and unresolved issues.
2. Run both apps for at least 24 hours with representative static charts loaded.
   Sample resources/restarts/free space/thermal indicators every 60 seconds to
   bounded private logs. Check at start, 1 hour, 4 hours, 12 hours and 24 hours.
   At each attended check repeat route/pan/zoom and a saved-GRIB calculation;
   include native/browser switching, viewer absence and reconnect.
3. Include both apps active, a second observer, one client asleep, and an interval
   of local operation with WAN unavailable under Step 09's controlled method.
   Do not claim continuous human interaction for an unattended 24-hour run.
4. Compare start/end memory after equivalent idle periods and normal cache warmup.
   Investigate persistent growth, OOM, freezes, restarts, disk growth and thermal
   events. Record workload and background host activity before attributing a
   problem to an app. A functional change resets the affected acceptance tests
   and the candidate soak; a documentation correction alone does not.
5. Complete a release record containing selected architecture, tested client/path
   matrix, versions, storage/ports/permissions, usable task results, backup/restore
   evidence, measured limits, known issues and deferred capabilities. Update the
   ADR, roadmap, operations and handoff to reflect results, not intentions.

**G3 software acceptance requires:**

- Both applications perform the selected chart/route/weather tasks comfortably
  and persist their saved state; no unresolved blocker or major usability failure.
- Mac/iPad native and browser paths, same-session behavior, scoped access controls
  and the selected VPN scope are demonstrated. Any unavailable required path keeps
  that scope blocked; a partial bench milestone can be recorded separately.
- Offline startup, recreation, coordinated reboot, backup restore, recovery and
  rollback rehearsal pass; performance/headroom and the 24-hour soak meet the
  recorded targets. Version-migration specifics remain attached to the actual update.
- Selected optional capabilities pass. Minor DEGRADED items have an explicit
  accepted impact/workaround; unresolved severe lag, corruption, crashing or
  unreliable control cannot be waived by saying the containers start.

Record this milestone as **“Software validated on the bench; navigation-data and
boat integration not yet validated.”** This is the endpoint of the first work
campaign. Preserve the no-feed configuration as a reusable baseline. Actual boat
deployment and data work begin only when requested as the next work unit.

### Step 13 — After software acceptance, prove input behavior in isolation

**Location:** isolated P/test environment. **Prerequisite:** G3 and a requested
integration work unit. No connection to actual navigation sources yet.

1. Coordinate the interface contract with the parent and acquisition projects:
   actual future Signal K/NMEA protocols, source identity, units, timestamps,
   update rates, authentication, priorities and freshness requirements. Do not
   treat a WebSocket transport as proof of Signal K JSON support in qtVlm.
2. Use a disposable producer/replay fixture isolated from all boat networks and
   devices. Record known ownship position/course/speed/heading and AIS identities,
   original timestamps, expected values and sample cadence. Record any replay
   timestamp transformation explicitly. Use invented or permissioned test data.
3. Connect one application at a time through the intended protocol, then both.
   Compare values, units, true/magnetic references and target identity. If OpenCPN
   uses Signal K and qtVlm NMEA 0183, validate the conversion, including separate
   AIS conversion where needed. Keep one authoritative input per data class.
4. Test connection refusal, reconnect, malformed/missing fields, invalid fixes,
   zero values versus missing values, duplicate AIS and out-of-order timestamps.
   Halt a 1 Hz ownship fixture while keeping its TCP connection open: initially
   target a stale indication within 5 seconds. Define different realistic AIS
   thresholds. A connected socket is not proof of fresh data.
5. Restart only the producer; then interrupt only the viewer. Record data recovery
   separately from desktop reconnect. Verify acquisition and application input
   processing do not depend on a viewer being attached.
6. Generate the selected simulated warnings/alarms and verify display/audio/client
   behavior, including lock/background/disconnect. Distinguish visible warnings
   from dependable unattended alarm delivery. Capture actual transport behavior.
7. Inspect settings and scoped test traffic for unintended output, echo loops,
   external position upload or gateway control messages. Never connect a physical
   output device to discover whether the application transmits.

**G4 exit:** known fixture matches both apps, stale/invalid behavior and reconnect
are acceptable, no duplicated data or unintended outputs, and alarm limitations
are documented. Keep fixture configuration separate from the accepted no-feed
baseline. Failures return to this isolated stage, not a live trial.

### Step 14 — Actual navigation data and boat integration, last

**Location:** actual deployment environment. **Prerequisite:** G3 + G4, explicit
request for this final work unit, and parent commissioning readiness.

1. Reconfirm the release, actual sources, endpoint/access contracts, physical
   installation, power/storage/cooling and network paths. Boat moves or host/network
   changes require affected software tests again. No physical command/output is
   included; that needs a separately scoped hardware task and interlocks.
2. Start with one known, receive-only network source and one app. Compare displayed
   values and timestamps with an independent source instrument/reference. Add
   the second app, then AIS or other feeds one at a time. Verify configured source
   priority, no original-plus-converted duplicates, and no data loops.
3. If USB is selected, identify the exact adapter, stable device ID, baud/protocol,
   numeric group and single owner. Prefer a separate acquisition service feeding
   both apps. For direct passthrough, use an optional mapping for that device only;
   do not map the entire bus or grant privileged mode. Audit protocol behavior
   before opening a gateway that can send commands even with route output disabled.
4. Test USB absent at startup, unplug/replug and changed device node; document
   whether container recreation is required. Network-only operation must start
   without optional USB. Repeat stale-state and recovery tests against the actual
   source under coordinated conditions that do not affect other boat consumers.
5. If native mobile is selected, test its real feed and device GPS priority now,
   including conflicts, offline charts, sleep/background and actual alarm limits.
6. Repeat essential client/offline/resource/soak tests with real traffic and chart
   load. A software-only 24-hour run did not measure AIS/NMEA processing load.
   Record interference with other services and navigation display quality.
7. Complete the integration acceptance record, remaining limitations, recovery
   procedure and parent handoff. Only demonstrated behavior may be described as
   boat-integrated; no passage-readiness claim follows from a bench software pass.

**G5 exit:** evidence for actual input quality, source/failure handling, no unwanted
outputs, real deployment usability and retained recovery/offline operation.
If integration fails, disconnect the newly introduced feed and return to the
accepted no-feed or isolated fixture configuration while diagnosing the issue.

## 3. Diagnosis and decision rules

For every FAIL or DEGRADED result, record severity, exact reproduction steps,
expected/observed behavior, evidence, suspected cause, one next experiment and
its result. Keep the original failed observation when a later attempt passes.

| Symptom | First isolation test | Decision before proceeding |
| --- | --- | --- |
| Image/package will not run | Verify ARM64, userspace dependencies, artifact/hash and startup log | Fix packaging or test a supported base; do not adopt CPU emulation silently. |
| Black/blank chart | Test a known chart, renderer and desktop separately | Distinguish chart/license, application graphics and transport failure. |
| Native works; browser fails | Check HTTPS/WebSocket auth, backend target and local assets | Repair access helper; preserve the working desktop/profile. |
| RDP opens a different desktop | Compare display and app PID across protocols | Correct fixed VNC gateway target or reject this RDP configuration. |
| iPad is hard to use | Compare resolution/scaling, native client and browser with identical task | Record usability failure; a successful login is insufficient. |
| UI slow only over VPN | Compare LAN workload, latency/loss, encoding and MTU/path evidence | Coordinate network diagnosis before rebuilding applications. |
| Both apps slow together | Compare CPU, RAM/swap, disk, renderer and throttling against individual runs | Tune one variable; retain host headroom and other workloads. |
| Saved settings disappear | Inspect actual mounts, UID/GID and write paths | Fix persistence, restore snapshot and repeat recreation test. |
| Offline start fails | Find attempted downloads, DNS/auth/licensing or missing local assets | Remove startup dependency or record a blocking product limitation. |
| Backup exists but restore fails | Restore to empty isolated paths with pinned image/state | Fix the procedure; do not accept backup creation alone. |
| App runs but real data is wrong | Return to Step 13 with one fixture/source | Fix protocol/source/freshness handling before another live trial. |

Make architecture changes only after recording the failing experiment and the
alternative comparison. Keep both OpenCPN and qtVlm in scope. A one-container
design, alternate desktop image or host-native fallback needs evidence and an
updated ADR, not a quiet substitution halfway through testing.

## 4. Relationship to the high-level acceptance IDs

The design's A01–A25 remain useful requirements. Their tests are now scheduled
across separate milestones; do not mark a whole ID passed when only one portion
was tested.

| Design IDs | Workbook placement |
| --- | --- |
| A01–A07 | Steps 03–08: architecture, clients, session behavior and optional RDP |
| A08–A09 | Step 08: each VPN and access restrictions |
| A10–A12 | Steps 05–06 and 09: charts, persistence and offline startup |
| A13–A14 | Step 13 fixtures, followed by actual-source verification in Step 14 |
| A15 | Viewer recovery in Steps 04/08; data reconnect separately in Steps 13–14 |
| A16 | Disabled-input/output baseline in Steps 02/05/06; traffic/loop proof in Steps 13–14 |
| A17 | Step 14 only, if real USB input is selected |
| A18 | Desktop/app isolation in Steps 03/10; acquisition isolation in Steps 13–14 |
| A19–A20 | Static native-mobile/file workflows in Step 11; actual mobile feeds in Step 14 |
| A21 | Step 10: backup, restore and compatible rollback |
| A22 | Step 12 software soak; repeat with fixture/live load in Steps 13–14 as applicable |
| A23 | Transport/local test indications in Step 08; navigation-triggered alarms in Steps 13–14 |
| A24–A25 | Step 10 disposable storage failure; Step 11 optional SMB/NFS |

At every completed implementation unit: run `make check`, relevant build/Compose
and behavior checks, and `make -C ../.. check` for parent changes. Review/stage
only intended files, commit through `scripts/commit-ai.sh`, inspect CODEX author,
committer and AI trailer, and sync each owning Gitea repository independently.
Verify the remote commit. GitHub synchronization stays with the owner.

The next task is the [MacBook VNC test](mac-vnc.md), followed by trusted browser
switching and Step 04 client/protocol evaluation. See the current
[bench record](testing/2026-12-04-desktop-probe.md) before repeating host work.
