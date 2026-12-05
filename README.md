# TRAVBOAT-NAVSOFT — OpenCPN and qtVlm

Direct native TigerVNC now also works without SSH: verified TLS, full-password
login, and source access limited to `192.168.0.0/16`. The owner confirms OpenCPN
opens and fills the maximized window. The Mac default is configured; see the
[direct access guide](docs/direct-vnc.md) and [record](docs/testing/2026-12-05-direct-vnc.md).

Deployment and integration of **OpenCPN** and **qtVlm** on **BOATPI5**, as the
navigation application within the larger **TRAVBOAT-OVERALL** boat system.
Both applications remain in scope.

**Status: OpenCPN 5.14.2 now renders Traverse City charts with BOATPI5’s V3D GPU.**
The [application bench record](deployment/opencpn/README.md) captures verified
About-dialog version, ENC rendering, isolated inputs and chart/view persistence
after container recreation. Ubuntu 24.04 is selected for this application
container after the 26.04 app startup stalled; the host remains 26.04.1.
The owner confirms reliable Mac TigerVNC/Firefox access and ten-minute unsaved
session continuity. The app works in both clients, but the owner rates it 7–8/10
with sluggish pan/zoom on the software baseline. V3D now passes focused chart/
recreation tests with lower CPU use and quicker panning. The owner confirms
both clients are much better with V3D, with TigerVNC perhaps slightly faster
than Firefox. Route editing/export/import and restart persistence have now been
tested; the owner rates the current Mac workflow 5/5. GPX planned-speed loss now
has a tested explicit-speed workaround. Focused offline startup passes, native
VNC can resize to the monitor, and private HTTPS permits mobile browser access
without device SSH tunnels. Full acceptance remains open.
The owner confirms iPad use works well. The private entry now uses port **7843**,
one full-password HTTPS login and automatic VNC connection, with local scaling
by default. The owner confirms no second prompt. Plain bookmarks need no resize
query. See the [single-login record](docs/testing/2026-12-05-single-login.md).
**qtVlm is on hold at the owner's request.**

## Resume next session

The OpenCPN GPU bench is running with the tested settings. On 2026-12-05 the Mac
tunnel/viewers were reopened and the five-waypoint `BENCH-OPENCPN-01` route was
edited, exported/reimported and verified across application/container restarts.
The owner reports 5/5 and working properly. See the
[route workflow record](docs/testing/2026-12-05-route-workflow.md).
Start with the
[handoff and next-session checklist](docs/handoff.md#next-session-checklist),
then continue **OpenCPN monitor sizing, informal mobile connection checks and
remaining recovery/chart work**. The [follow-up record](docs/testing/2026-12-05-opencpn-followup.md)
describes the GPX workaround, isolated startup and display/HTTPS tests. The owner
requested simple iPad/iPhone connection trials rather than the full mobile matrix.
Do not rebuild or restart the working desktop
just to resume testing. All navigation inputs remain disabled.

The usual TigerVNC and Firefox URLs/password are saved in ignored mode-0600
`local/navigation-test-access.env`, including the new direct private browser URL.
Direct native TLS and private HTTPS work without the Mac tunnel. For the legacy
localhost fallback only, if the Mac SSH tunnel ended during sleep or
shutdown, use `python3 scripts/nav-tunnel.py` as described in
[Mac access](docs/mac-vnc.md). Direct and legacy paths reach the same desktop.
Close the viewer to disconnect; do not log out of Xfce. No overnight soak or unattended
test campaign has been started.

Use the new [implementation, test, and validation workbook](docs/implementation-workbook.md)
to do the work in order and record results with its
[test-record template](docs/testing/test-record-template.md). First prove both
applications are usable, stable, recoverable and available offline on the bench.
Synthetic/replay input testing follows software acceptance; **actual navigation
data and boat integration are the final stage**.

| Item | Established context |
| --- | --- |
| Gitea repository | [sundema/TRAVBOAT-NAVSOFT](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT) |
| Workspace path | `PROJECTS/OpenCPN-qtVlm` beneath the overall repository |
| Registry identity | `navigation`; proposed portal route `/navigation/` |
| Primary host | BOATPI5: Raspberry Pi 5, 16 GB RAM, Ubuntu Server 26.04 |
| Host tooling | Docker and Docker Compose configured; workstation SSH public-key access available |
| Evidence | Directly inspected 2026-12-04: Pi 5, Ubuntu 26.04.1, Engine 29.10.1, Compose 5.8.1, NVMe |
| Synchronization | Independent Git history; push to Gitea only. The owner manages GitHub synchronization. |

Start each session with [the handoff](docs/handoff.md), [AGENTS.md](AGENTS.md),
and `git status`. Use the official spelling **qtVlm**, with a lowercase `l`
(ell) after the capital `V`.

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
| [Git and secrets](../../docs/operations/git-and-secrets.md), [AI attribution](../../docs/operations/ai-attribution.md) | Credentials, workstation Git recovery, CODEX identity |

## Layout

```text
AGENTS.md                    Navigation-specific working instructions
README.md                    Project scope and parent context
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
  testing/                   Test-record template and future sanitized results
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
the tested disposable proof. SSH forwards private Unix sockets; no Pi TCP ports
or navigation devices are exposed. `deployment/compose/navigation-v3d.yaml`
selects OpenCPN with its own persistent HOME, read-only charts and one scoped
GPU render node. The software `navigation.yaml` baseline and empty proof are
stopped and retained for rollback.

## Working locally

Git, Python 3.9+, Bash, and Make are sufficient for this scaffold:

```sh
make bootstrap    # Create missing ignored local directories only
make check        # Check repository boundary, documentation links, and exclusions
```

Continue Step 05 of the
[workbook](docs/implementation-workbook.md): OpenCPN chart/route work on Mac
TigerVNC and Firefox. Broader Step 03/04 client acceptance remains open.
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
