# TRAVBOAT-NAVSOFT — OpenCPN and qtVlm

Deployment and integration of **OpenCPN** and **qtVlm** on **BOATPI5**, within
**TRAVBOAT-OVERALL**. **Current checkpoint: 2026-12-05.** OpenCPN 5.14.2 runs with
V3D GPU rendering, Traverse City charts and persistent routes. **qtVlm is on hold**
at the owner's request. All navigation feeds, replay and physical outputs remain
disabled; software and boat acceptance are still open.

**Stopping point saved:** the owner has paused OpenCPN work. Leave the working
installation available; further tests and qtVlm wait for a new request. The
[closeout checkpoint](docs/handoff.md#opencpn-stopping-point--2026-12-05) records
the final state, evidence and remaining work. No unattended burn-in is running.

**Chart Downloader now has normal internet access.** The owner-requested online
profile fixes the former bench network's DNS/default-route block. NOAA catalog
updates succeed; select the charts you want
under Options → Charts → Chart Downloader. Downloads use persistent HOME storage.
See [the tested correction](docs/testing/2026-12-05-chart-download.md).

Dense ENC soundings are restored after removing an incorrectly registered chart
cache folder. Quilting is enabled and detailed harbor-chart selection on zoom
passes. Configured ENC downloader catalogs share
`/home/ubuntu/Charts/ENC/Shared`, with one active copy of each chart ID and its
complete updates/companion files. New predefined NOAA ENC catalogs now default
directly to that folder, including Region 3 and Maine, without adding a catalog
suffix. See the [default-folder fix](docs/testing/2026-12-05-enc-defaults.md),
[shared-library record](docs/testing/2026-12-05-enc-library.md) and
[chart display record](docs/testing/2026-12-05-enc-soundings.md).
The final downloader recheck confirms **12 catalogs** still use Shared, with
**3,481 unique stored ENC charts**, no duplicate IDs or nested region folders,
and **3,413 indexed ENC charts**. The 68 stored bases absent from the index remain
for investigation. New Region 8 also proposes Shared directly. A filename after
Shared in the Local path column identifies the catalog XML, not another folder.

## Open OpenCPN

Both preferred paths work **without an SSH tunnel** and show the **same desktop**.
Use a network with a route to BOATPI5. The address forms below are placeholders;
copy the exact current values from ignored `local/navigation-test-access.env`.
The readable `local/OPENCPN-ACCESS.md` quick reference has the live connection
addresses and username, without the password. These local files are not in Gitea.

| Client | Connection | Login and display behavior |
| --- | --- | --- |
| **TigerVNC on the Mac** | Open the installed viewer; its saved default is configured. `DIRECT_NATIVE_VNC_SERVER` has the explicit-port form `<BOATPI5_IP>::5901`. | BOATPI5 username and full password; verified X509Plain TLS. Maximize to resize the remote desktop. Native sources are restricted to `192.168.0.0/16`. |
| **Browser on Mac, iPad or iPhone** | Open `DIRECT_BROWSER_URL`, of the form `https://<BOATPI5_IP>:7843/`. | One HTTPS username/full-password login, then automatic VNC connection. Local scaling is the default; no query string or second VNC prompt is needed. |

For file transfers, use **Finder → Go → Connect to Server** (Command-K) with
`smb://<BOATPI5_IP>/OpenCPN-Exchange`, then Registered User and the same BOATPI5
login. The exact address is in `local/OPENCPN-ACCESS.md`. This encrypted SMB3 share
requires no tunnel and permits `192.168.0.0/16` sources. It appears as `/exchange`
inside OpenCPN. Copy GPX files there, then import through Route & Mark Manager;
save exports/backups there to copy onto the Mac. See the
[file and object guide](docs/opencpn-file-management.md) for the tested workflow.

The owner's legacy NOAA RNC archive is now extracted into **OpenCPN-Exchange →
Charts → NOAA-RNC → Charts → NOAA_RNC**. All 3,146 files passed CRC and disk-hash
checks; OpenCPN indexed 2,106 raster charts and a raster display check passed.
The 28 remaining KAPs are non-georeferenced cover/index/notes/profile pages.
The original ZIP remains in **Archives**. See the
[RNC workflow](docs/opencpn-file-management.md#legacy-noaa-raster-chart-library)
and [extraction record](docs/testing/2026-12-05-rnc-extraction.md).

**Raster on/off:** right-click the chart → **Chart Groups** → **ENC only**
(rasters off), **Raster only**, or **All Active Charts**. These groups are now
configured; with chart focus, keys **1**, **2**, and **0** select them respectively.
**ENC only** is currently selected. Switching groups leaves downloaded files in
place. See the [chart-group controls](docs/opencpn-file-management.md#switch-between-enc-and-raster).

The login username is saved as `DIRECT_NATIVE_VNC_USERNAME` /
`DIRECT_BROWSER_USERNAME`; the owner selected the same full password as
`BOATPI5_PASSWORD` in the parent's ignored `GLOBAL.env`. Never put passwords in
URLs or committed documentation. The native profile does not save the password.

For TigerVNC, the **double colon** specifies port 5901. If its saved default is
missing, use **Load** to open `local/BOATPI5-OpenCPN.tigervnc`; the profile uses
`X509Plain`, `RemoteResize=1`, shared access and scoped trust from
`local/boatpi5-bench-ca.pem`. Another computer needs its own profile and the public
bench CA, with paths adapted to that computer. See [native setup](docs/direct-vnc.md).

The browser uses port **7843**, not 443. The accepted temporary self-signed/private
bench certificate works on the owner's iPad; a public trust profile is indexed by
`DIRECT_BROWSER_TRUST_PROFILE` if needed. The renewed root and both direct
certificates expire **December 31, 2028 at 18:11:27 UTC**. The Mac scoped CA is
updated; devices with the earlier profile need its replacement to obtain the
longer lifetime. Internal-CA migration remains available later. Keep certificate
verification enabled. See [browser and Mac access](docs/mac-vnc.md).

The current Mac monitor was verified at **2048×1182**, filling the viewer without
gray margins. Keep one native viewer controlling desktop size; secondary/mobile
browsers scale the shared desktop locally. Different screen proportions can leave
margins, and UI/font size is separate from desktop resolution. Other monitors and
iPhone use still need confirmation; the informal iPad trial is accepted.

### Reopen or restore the window

- **Closed OpenCPN:** double-click the **OpenCPN** icon on the remote desktop.
  The persistent shortcut launches it with the existing bench settings.
- **Minimized OpenCPN:** click **OpenCPN 5.14.2** in the top panel, next to
  **Applications**. The desktop shortcut does nothing while the app is running.
- **No OpenCPN task button:** select **workspace 1** using the leftmost workspace
  box near the top-right, then click the task button. Today's apparent missing
  window was minimized on workspace 1 while workspace 3 was selected.
- **Finished using it:** close the viewer or browser tab. Do not log out of Xfce;
  all clients share its running application, windows and selected workspace.

Restarting the desktop container after the owner manually closed OpenCPN
relaunched it and returned health in **11.7 seconds**. This verifies startup after
container restart; it does not mean a manually closed app immediately relaunches.
A later controlled host reboot also passed: OpenCPN started automatically and
verified HTTPS returned in **46.5 seconds**. Saved routes/charts persisted. This
clean restart did not test power removal or backup restoration. See the
[recovery record](docs/testing/2026-12-05-recovery-and-files.md).

### Legacy SSH fallback

Use only if the direct paths are unavailable or deliberately testing the fallback.
From this repository, run `python3 scripts/nav-tunnel.py` and leave it running;
do not start a duplicate tunnel. Then use TigerVNC `127.0.0.1::15901` or Firefox
`https://localhost:16443/vnc.html`, with their saved access/trust details. **Only
these localhost addresses need the Mac tunnel.** The legacy VNC bridge checks
only the first eight password characters and cannot resize the desktop; its
transport is protected by SSH. The direct browser's automatic login handoff does
not apply to the localhost browser. That browser now uses the primary stream
and requires the full username/password manually; this fallback was not retried
after the browser update. See [fallback instructions](docs/mac-vnc.md#connect-through-the-existing-ssh-key).

## What was completed on 2026-12-05

| Work | Result and evidence |
| --- | --- |
| OpenCPN/V3D bench | OpenCPN 5.14.2, Ubuntu 24.04 ARM64 userspace, TigerVNC 1.16.2, Mesa 25.2.8 and actual V3D 7.1.10.2. Host remains Ubuntu 26.04.1. Both Mac clients improved; TigerVNC perhaps slightly faster. [Bench record](deployment/opencpn/README.md). |
| Five-waypoint route | `BENCH-OPENCPN-01` edit/save/export/import geometry and app/container persistence passed. Owner rated the Mac workflow **5/5**. Original visible; import copy hidden; both inactive at 5 knots. [Route record](docs/testing/2026-12-05-route-workflow.md). |
| GPX speed workaround | Stock export omits a 5-knot planned speed; import used the 6-knot default. The retained copy was corrected. A helper writes explicit speed into a separate GPX; check every affected import. [Exchange guide](docs/opencpn-display-and-exchange.md). |
| Focused offline startup | Charts/routes survived startup with external container TCP/DNS unavailable. Full-site WAN-loss remains untested. [Follow-up](docs/testing/2026-12-05-opencpn-followup.md). |
| Resizing and mobile browser | Native resize filled the current Mac window; local browser scaling and certificate use accepted on iPad. Full mobile matrix deferred at the owner's request. [Follow-up](docs/testing/2026-12-05-opencpn-followup.md). |
| Browser cleanup | HTTPS moved to 7843, full-password login enabled, scale/autoconnect defaults and in-memory VNC handoff added. Owner confirmed no second prompt. [Single-login record](docs/testing/2026-12-05-single-login.md). |
| Direct secure TigerVNC | Verified certificate/full-password login, requested `192.168.0.0/16` restriction, resizing and browser regression checks. Owner confirmed it opens and fills the window. [Native record](docs/testing/2026-12-05-direct-vnc.md). |
| Desktop operation/recovery | Restart after manual app close passed; persistent shortcut installed; minimized window recovered by switching workspace and using the taskbar. [Handoff](docs/handoff.md). |
| Certificate renewal and clean reboot | Bench certificates renewed through December 31, 2028; automatic startup and saved-state checks pass. [Recovery record](docs/testing/2026-12-05-recovery-and-files.md). |
| Browser pan/zoom repair | Removed secondary screen capture from the browser path; primary-stream delivery is close to native. Owner confirms **“Smooth again.”** Single login/scaling retained. [Performance record](docs/testing/2026-12-05-browser-performance.md). |
| Files and objects | Finder encrypted share and bidirectional transfers pass. Complete object backup restored in a separate offline session, including recovery after test-mark deletion. Layer lifecycle tested with visibility reset on restart. Duplicate-track import/deletion remains unresolved. [Test record](docs/testing/2026-12-05-files-transfer.md), [operator guide](docs/opencpn-file-management.md). |
| Chart libraries and selection | Shared ENC downloads/defaults verified; legacy RNC archive extracted and checked, with 2,106 raster charts indexed. ENC/raster groups and 1/2/0 shortcuts tested. [File/chart guide](docs/opencpn-file-management.md). |
| Repository attribution | Owner-approved shared co-authorship repair and future commit-helper policy recorded; Git identities preserved. [Operations](docs/operations.md#git-and-attribution). |

## Resume next session

Resume project work only when the owner chooses the next task. qtVlm remains on
hold; remaining OpenCPN investigations are recorded, not automatically scheduled.

Read [AGENTS.md](AGENTS.md), the [handoff checklist](docs/handoff.md#next-session-checklist)
and `git status`. **Resume the existing desktop; do not rebuild or restart just
to reconnect.** The selected release is `online-20261205`, using
`deployment/compose/navigation-online.yaml` with unchanged fast-web images/settings;
exact runtime image IDs and
rollback/evidence locations are in the handoff. A newer documentation commit does
not imply a runtime deployment.

Finder transfer and disposable object-database restore are now tested. Full
archive restoration and image/state upgrade rollback remain open. Avoid
reimporting an already-loaded track until the observed duplicate
issue is resolved. Chart coverage and boat preferences are owner-handled; further
access/VPN checks are deferred to the owner. Clean host reboot now passes. Hard
power recovery, full-site WAN-loss and soak remain untested; no unattended soak
has started. The revised browser helper still needs recovery/soak coverage; the
clean reboot preceded that change. qtVlm stays deferred; it remains in the eventual project scope.

Use the [workbook](docs/implementation-workbook.md) and [roadmap](docs/roadmap.md)
for remaining gates. Synthetic/replay input follows software acceptance; **actual
navigation data and boat integration are the final stage**.

| Item | Established context |
| --- | --- |
| Gitea repository | [sundema/TRAVBOAT-NAVSOFT](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT) |
| Workspace path | `PROJECTS/OpenCPN-qtVlm` beneath the overall repository |
| Registry identity | `navigation`; proposed portal route `/navigation/` |
| Primary host | BOATPI5: Raspberry Pi 5 Model B Rev 1.1, 16 GB RAM, Ubuntu 26.04.1 ARM64, NVMe |
| Host tooling | Docker 29.10.1, Compose 5.8.1, workstation SSH public-key access |
| Synchronization | Independent Git history; push to Gitea only. The owner manages GitHub synchronization. |

Use the official spelling **qtVlm**, with a lowercase `l` (ell) after the capital `V`.

## Place in the boat system

The overall project aims to provide local and WAN access to live boat information
on PCs, tablets, phones, and TV/Firestick browsers, with core onboard operation
remaining usable offline. Navigation contributes chart displays, boat/target
data consumption, route workflows, and a tested way to reach the desktop
applications from supported clients.

This repository owns application installation/packaging, navigation-specific
Compose definitions where appropriate, settings templates, display access,
persistence, and application acceptance procedures. The overall project owns
shared host/network infrastructure, NGINX and the portal, shared service
coordination, integration contracts, and system operations.

Navigation will coordinate boat data with `NMEA2000-ESP32`, shared Signal K,
`SD-RADIO-AIS`, and `RAYMARINE-RADAR`. `DOCUMENT-REPO` owns the broader manuals
and knowledge collection. Electrical Node-RED remains on the Cerbo GX MK3 under
`VICTRON-NODE-RED`. See [integration boundaries](docs/integration.md) for details.
A desktop display exposed through a browser still needs its own access and
session design; the portal route is a proposal, not a running web application.

The owner already has dedicated hardware for Tailscale and Cisco DMVPN outside
BOATPI5. Navigation will use that routed access; no Pi VPN service is proposed.
The plan covers persistent local charts/state, network and optional USB input,
native qtVlm mobile use, and later host-managed SMB/NFS storage. The Gemini
reference is research input, not the selected architecture. See the
[bench decision](docs/decisions/0001-navigation-desktop-containers.md).

## Overall project references

The actual local parent directory is `TRAVCTY-BOAT`, two levels above this
folder. Its repository is
[TRAVBOAT-OVERALL](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-OVERALL).
These relative links assume the standard workspace layout; for a standalone
clone, use the same paths in that Gitea repository.

| Parent reference | Purpose |
| --- | --- |
| [README](../../README.md), [instructions](../../AGENTS.md), [handoff](../../docs/handoff.md) | System purpose, agreements, current state |
| [Registry](../../config/projects.json), [application scopes](../../docs/projects.md) | Exact six project paths, repositories, responsibilities, upstream sources |
| [Architecture](../../docs/architecture.md), [integration](../../docs/integration.md), [contracts](../../contracts/README.md) | Shared infrastructure, ownership, data quality and interface conventions |
| [Roadmap](../../docs/roadmap.md), [Pi commissioning](../../docs/operations/pi-commissioning.md) | Whole-system open work and host acceptance |
| [ADR 0001](../../docs/decisions/0001-repository-boundaries.md), [ADR 0002](../../docs/decisions/0002-cerbo-node-red-runtime.md), [ADR 0003](../../docs/decisions/0003-shared-signal-k-integration.md), [ADR 0004](../../docs/decisions/0004-navigation-bench-access.md) | Independent repositories, Cerbo Node-RED, shared Signal K, navigation access/GPU boundary |
| [ADR 0005](../../docs/decisions/0005-navigation-private-https-bench.md), [ADR 0006](../../docs/decisions/0006-navigation-native-tls.md) | Private HTTPS single-login entry and direct native TLS/filtering |
| [Git and secrets](../../docs/operations/git-and-secrets.md), [AI attribution](../../docs/operations/ai-attribution.md) | Credentials, workstation Git recovery, CODEX identity |

## Layout

```text
AGENTS.md                    Navigation-specific working instructions
README.md                    Current status, access instructions and project scope
Deploy OpenCPN on Ubuntu Webtop.txt
                             Owner-supplied reference; unchanged, unverified
config/                      Safe application configuration templates
deployment/
  compose/                   Desktop proof and OpenCPN Compose definitions
  opencpn/                   Tested OpenCPN build assets and bench record
  qtVlm/                     Future qtVlm packaging/install assets
docs/
  deployment-plan.md         Researched design, phases, and acceptance matrix
  implementation-workbook.md Ordered actions, commands, tests, gates and diagnosis
  testing/                   Dated sanitized results and test-record template
  handoff.md                 Current state and next work
  integration.md             Navigation inputs, outputs, and ownership
  roadmap.md                 Deployment phases and unresolved choices
  operations.md              BOATPI5, credentials, Git, and storage practices
  decisions/                 Bench decisions and remaining acceptance limits
scripts/                     Local scaffold checks and Git helpers
local/ secrets/ certs/        Ignored installation configuration and secrets
data/ charts/ captures/       Ignored runtime state and licensed/private inputs
logs/ backups/ tmp/           Ignored operational files
```

`deployment/desktop/` and `deployment/compose/desktop-probe.yaml` now contain
the stopped disposable proof. The current
`deployment/compose/navigation-fast-web.yaml` selects OpenCPN with persistent
HOME, read-only charts and one scoped GPU render node. The parent provides private
TLS 5901 and HTTPS 7843 listeners; Docker publishes no ports. Earlier
display/V3D image layers and the `navigation-v3d.yaml` profile are retained.
The software `navigation.yaml` baseline and empty proof are stopped and retained
for rollback.

## Working locally

Git, Python 3.9+, Bash, and Make are sufficient for this scaffold:

```sh
make bootstrap    # Create missing ignored local directories only
make check        # Check repository boundary, documentation links, and exclusions
```

Continue the OpenCPN work listed above and record evidence in the
[workbook](docs/implementation-workbook.md). The route exercise is complete for
the scoped Mac bench; broader software, client and recovery acceptance remains open.
Keep the [high-level plan](docs/deployment-plan.md) as design context.
[The supplied guide](<Deploy OpenCPN on Ubuntu Webtop.txt>) remains a Gemini
reference. Its Webtop/RDP/VNC examples are research inputs, not approved
configuration. Verify current Ubuntu/ARM64 support, licensing, persistence,
graphics, authentication, and session behavior before adapting them. The
[roadmap](docs/roadmap.md) includes this review and both navigation applications.

Read only the needed keys from the parent's local `GLOBAL.env` as data. It
contains `BOATPI5_IP` and `BOATPI5_USERNAME`; use the existing SSH key access
for host work. Do not copy credentials here or source that file as shell code.
See [operations](docs/operations.md) before accessing the host or synchronizing.

For reviewed Codex work, explicitly stage the intended files, then:

```sh
bash scripts/commit-ai.sh -m "Describe the completed change"
git log -1 --format=fuller
make sync
```

The helper attributes author and committer to `CODEX <noreply@openai.com>` and
adds `AI-Generated-By: OpenAI Codex` and
`Co-authored-by: Matthew Sunderland <210285349+msunderland78@users.noreply.github.com>`,
without changing human Git configuration. This credits both AI involvement and
the owner's collaboration, following the policy for all TRAVBOAT projects.
The authorized existing-history repair and clone/deployment cautions are in
[operations](docs/operations.md#git-and-attribution).
`make sync` uses standard Git and only this repository. Normal shared-daemon
access was restored on this Mac with `codex app-server daemon restart` and
verified for both repositories. Start with `codex --yolo` or
`codex --yolo resume` for the owner's requested permissions; `--no-daemon` is
no longer required. See operations for protected credential handling and the
verified recovery procedure.
Chart/software licenses remain separate; no license for this scaffold has been
selected, and third-party binaries or chart data are not vendored here.
