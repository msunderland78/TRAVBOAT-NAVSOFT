# TRAVBOAT-NAVSOFT — OpenCPN and qtVlm

Deployment and integration of **OpenCPN** and **qtVlm** on **BOATPI5**, as the
navigation application within the larger **TRAVBOAT-OVERALL** boat system.
Both applications remain in scope.

**Status: isolated desktop running on BOATPI5; owner reports successful Mac VNC and Firefox use.**
The [bench record](docs/testing/2026-12-04-desktop-probe.md) records direct host
inventory, ARM64 builds, authenticated display smoke, isolation and persistence.
Continue the operator checklist with [Mac VNC setup](docs/mac-vnc.md). Detailed
client acceptance remains open. OpenCPN's ARM64 packages and Traverse City chart
fixtures are [prepared](deployment/opencpn/README.md); OpenCPN and qtVlm are not
installed yet. The Mac-only transport checkpoint now supports the first
single-operator OpenCPN bench; the full client matrix remains open.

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
[proposed decision](docs/decisions/0001-navigation-desktop-containers.md).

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
| [ADR 0001](../../docs/decisions/0001-repository-boundaries.md), [ADR 0002](../../docs/decisions/0002-cerbo-node-red-runtime.md), [ADR 0003](../../docs/decisions/0003-shared-signal-k-integration.md) | Independent repositories, Cerbo Node-RED, shared Signal K |
| [Git and secrets](../../docs/operations/git-and-secrets.md), [AI attribution](../../docs/operations/ai-attribution.md) | Credentials, workstation Git recovery, CODEX identity |

## Layout

```text
AGENTS.md                    Navigation-specific working instructions
README.md                    Project scope and parent context
Deploy OpenCPN on Ubuntu Webtop.txt
                             Owner-supplied reference; unchanged, unverified
config/                      Safe application configuration templates
deployment/
  compose/                   Future navigation Compose definitions
  opencpn/                   Future OpenCPN packaging/install assets
  qtVlm/                     Future qtVlm packaging/install assets
docs/
  deployment-plan.md         Researched design, phases, and acceptance matrix
  implementation-workbook.md Ordered actions, commands, tests, gates and diagnosis
  testing/                   Test-record template and future sanitized results
  handoff.md                 Current state and next work
  integration.md             Navigation inputs, outputs, and ownership
  roadmap.md                 Deployment phases and unresolved choices
  operations.md              BOATPI5, credentials, Git, and storage practices
  decisions/                 Future accepted application architecture decisions
scripts/                     Local scaffold checks and Git helpers
local/ secrets/ certs/        Ignored installation configuration and secrets
data/ charts/ captures/       Ignored runtime state and licensed/private inputs
logs/ backups/ tmp/           Ignored operational files
```

`deployment/desktop/` and `deployment/compose/desktop-probe.yaml` now contain
the tested disposable proof. SSH forwards private Unix sockets; no Pi TCP ports
or navigation devices are exposed. Application deployment files remain future work.

## Working locally

Git, Python 3.9+, Bash, and Make are sufficient for this scaffold:

```sh
make bootstrap    # Create missing ignored local directories only
make check        # Check repository boundary, documentation links, and exclusions
```

Continue from Step 03/04 of the
[workbook](docs/implementation-workbook.md): the MacBook operator test and browser/client acceptance.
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
adds `AI-Generated-By: OpenAI Codex`, without changing human Git configuration.
`make sync` uses standard Git and only this repository. Normal shared-daemon
access was restored on this Mac with `codex app-server daemon restart` and
verified for both repositories. Start with `codex --yolo` or
`codex --yolo resume` for the owner's requested permissions; `--no-daemon` is
no longer required. See operations for protected credential handling and the
verified recovery procedure.
Chart/software licenses remain separate; no license for this scaffold has been
selected, and third-party binaries or chart data are not vendored here.
