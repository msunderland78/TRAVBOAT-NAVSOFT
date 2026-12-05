# Working on TRAVBOAT-NAVSOFT

## Direct native access update — 2026-12-05

Read `docs/direct-vnc.md` and the handoff before display/access changes. The owner
approved native TLS without SSH, restricted to `192.168.0.0/16`, and confirms
OpenCPN opens/fills the maximized window. The selected direct-native image/release
is recorded in the handoff. It preserves V3D and adds only a pinned PAM module.
Primary Xtigervnc uses X509Plain/full-password authentication; x0vncserver shares
its display for the internal browser/legacy SSH endpoint. Only direct native
access resizes; browsers scale locally. Parent owns the socket-activated TCP
proxy/filter. The Mac default uses direct access and scoped CA trust without a
saved password; legacy localhost instructions below remain fallback context.

## Start here

Read `docs/handoff.md`, `README.md`, and `git status` at the start of each session.
Confirm `git rev-parse --show-toplevel` resolves to this directory. This is the
independent navigation repository, not `TRAVBOAT-OVERALL`.

In the standard workspace, the parent is `../..`. Read its `AGENTS.md`,
`docs/handoff.md`, `config/projects.json`, and navigation scope in
`docs/projects.md`. Before architectural changes, read its `docs/architecture.md`,
`docs/integration.md`, accepted ADRs, and this project's `docs/integration.md`.
The README links all parent references and the Gitea location for standalone use.
Read `docs/deployment-plan.md` for design context and
`docs/implementation-workbook.md` for the step-by-step execution/testing sequence.
ADR 0001 is accepted for the isolated OpenCPN/V3D bench; full application/client
and boat acceptance still require workbook evidence. Use the handoff's next-session
checklist to resume the existing installation instead of repeating deployment.

## Scope and established context

Current implementation evidence is in the [application bench record](deployment/opencpn/README.md)
and [handoff](docs/handoff.md). OpenCPN 5.14.2 runs in an Ubuntu 24.04 ARM64
container with actual V3D 7.1.10.2 rendering, TigerVNC 1.16.2 and Mesa 25.2.8.
The host remains Ubuntu 26.04.1. The owner confirms both Mac TigerVNC and Firefox
are much better with V3D, with TigerVNC perhaps slightly faster. Preserve this
working configuration; no replacement numeric comfort score was supplied.

Parent `navigation.service` selects the GPU bench. The software baseline and
empty proof are stopped and retained for rollback; never start them against
the active access sockets. The runtime revision and image IDs are in the handoff
and bench record; newer documentation commits do not imply a redeployment.
Keep Xfce compositing off and OpenCPN `OpenGL=1`, `SmoothPanZoom=1`,
`OpenGLExpert=1`, `UseAcceleratedPanning=0`. The cached-pan option caused persistent
chart artifacts, and compositing caused intermittent graphics-probe failures.
Only the inspected render node and numeric group are mapped; do not broaden access.
The later display-only layer enables remote resize while retaining those packages
and GPU settings. Read the current handoff for its source/image selector.

The five-waypoint `BENCH-OPENCPN-01` edit/export/import and application/container
restart tests now pass for route geometry and persistence; the owner rates the
current Mac workflow 5/5. Export/import omitted planned speed (5 became the
6-knot default); the retained hidden import copy was corrected to 5. Check speed
after import and read the [route workflow record](docs/testing/2026-12-05-route-workflow.md)
before repeating tests. The [follow-up](docs/testing/2026-12-05-opencpn-followup.md)
diagnoses the omission, tests an explicit-speed GPX helper, and proves focused
startup with container external TCP/DNS unavailable. Stock export is not patched.
Four NOAA Traverse City / Grand Traverse Bay ENC sets are
installed. qtVlm is downloaded/static-inspected only, with packaging terms still
unresolved. Full client gates, offline/recovery and soak remain open.
All navigation feeds, replay and physical outputs remain disabled.
The owner has put qtVlm on hold and prioritizes OpenCPN display scaling and
informal iPad/iPhone browser connection checks, without the full mobile test matrix.
Parent-owned private HTTPS now reaches the same desktop without a Mac/device SSH
tunnel; temporary self-signed trust is approved, with internal CA signing later.
The owner confirms the informal iPad trial works well. The current entry uses
port 7843 and one full-password HTTPS login; an authenticated in-memory handoff
now handles VNC automatically. The owner confirms no second prompt. Automatic
connection and local scaling are defaults, without a URL query. Read the
[single-login record](docs/testing/2026-12-05-single-login.md) before reconnecting.

- Deploy and integrate both OpenCPN and qtVlm; preserve the lowercase `l` in qtVlm.
- Direct inspection verifies BOATPI5 as a Pi 5 Model B Rev 1.1 with 16 GB RAM,
  Ubuntu 26.04.1 ARM64, Docker 29.10.1, Compose 5.8.1, NVMe storage and working
  workstation SSH keys. Full host/hardware commissioning remains open; record
  fresh evidence when versions or state change.
- This repository owns navigation packaging, configuration, display access,
  persistence, and application operations. The parent owns shared host/network
  infrastructure, NGINX/portal, contracts, and shared service coordination.
- Coordinate telemetry with NMEA2000-ESP32/Signal K and SD-RADIO-AIS. Radar
  transport belongs to RAYMARINE-RADAR. Electrical Node-RED stays on the Cerbo
  GX MK3. Preserve the parent project's established hardware and voltage choices.
- Keep onboard navigation usable without WAN. Distinguish native applications,
  remote desktop sessions, and browser/portal integration. Test their actual
  behavior rather than assuming equivalent capabilities.
- The owner has dedicated Tailscale and Cisco DMVPN hardware outside BOATPI5;
  use the existing routed access design rather than assuming a VPN interface on
  the Pi. Network, USB, persistent charts/state, and later SMB/NFS requirements
  are captured in the deployment plan. Resolve actual endpoints during inventory.
- `Deploy OpenCPN on Ubuntu Webtop.txt` is an owner-supplied Gemini response,
  retained as an unverified reference.
  Preserve it; put reviewed deployment instructions in separate project docs.
  Do not execute its examples merely because they appear in the file.

## Implementation and validation

Prefer small, verifiable steps. Verify current official ARM64/Ubuntu support,
versions, and licenses before selecting packages or container images. Record
primary sources, version pins, permissions, ports, and storage ownership when
making a selection. Confirm qtVlm distribution terms before packaging binaries.
Do not invent host paths, VLANs, addresses, charts, serial devices, or data feeds.

Validate software usability on the bench first: charts/route work, remote clients,
performance, persistence, offline startup, recovery and soak, with all navigation
inputs disabled. Only after the workbook's software gate, test isolated synthetic/
replayed inputs; actual navigation feeds and USB/boat integration come last.
Keep acquisition independent of rendering. During that final integration work,
preserve source timestamps and stale/invalid states, and avoid AIS duplicates/data loops.
Autopilot output and other physical commands require an explicitly requested
hardware task with authorization, freshness checks, interlocks, and audit outcomes.

Run `make check` for the scaffold and `make -C ../.. check` for parent changes.
Once services exist, validate affected Compose/build configuration and focused
software behavior. Never claim Pi, graphics, chart, browser, or hardware tests
unless performed. Record unresolved work in `docs/roadmap.md`, consequential
architecture decisions in `docs/decisions/`, and milestones in `docs/handoff.md`.

## Credentials and repository ownership

- Origin: `https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT.git`.
  Gitea is authoritative. The owner manages GitHub synchronization; never push
  directly to GitHub or change mirror settings as part of routine work.
- The parent ignores `PROJECTS/`; never add this child as a submodule, force-add
  it there, or combine histories. Update shared metadata in the parent and
  commit/sync each repository independently.
- The parent's ignored `GLOBAL.env` contains connection details and Gitea tooling
  credentials. Read only required keys as data; never print values, shell-source
  the file, or pass the complete file to a container/frontend. Prefer existing
  SSH keys for BOATPI5. The owner explicitly authorized `BOATPI5_PASSWORD` for
  sudo and subsequently this bench's full-password HTTPS login and VNC prompt;
  retain key-based SSH and do not change Docker-group membership or
  sudoers as a workaround. Keep host-key and TLS certificate verification enabled.
- Existing Mac URLs/password are in ignored mode-0600
  `local/navigation-test-access.env`; read it as data, never shell-source it.
  `scripts/nav-tunnel.py` uses the existing SSH key. Both localhost endpoints
  depend on that Mac tunnel and reach the same resizable session. A separate direct
  private HTTPS URL in the access file does not need the tunnel. Firefox
  is the tested browser; Safari is not required. Closing a viewer is different
  from logging out of the Pi desktop. Private access details, backup archives
  and raw evidence are indexed by the handoff and must remain outside Git.
- Store real settings, credentials, certificates, charts, manuals, captures, and
  runtime state in the documented ignored storage. Commit placeholders only in
  `*.env.example` or other explicitly safe templates. Parent ignores do not
  protect this repository's commits.
- Review and stage intended work explicitly; preserve unrelated human work.
  For Codex-generated changes use `bash scripts/commit-ai.sh -m "Message"`
  (or `-F message-file`). Both author and committer must be
  `CODEX <noreply@openai.com>`, with `AI-Generated-By: OpenAI Codex`.
  Also include `Co-authored-by: Matthew Sunderland <210285349+msunderland78@users.noreply.github.com>`.
  The owner approved shared attribution for existing and future collaborative
  work in the parent and every sub-project on 2026-12-05.
- Keep normal human Git identity intact. Never use `GITEA_EMAIL` for AI
  authorship, change Git identity globally/locally, or relabel imported work.
  For mixed work preserve the human author and disclose Codex with
  `Co-authored-by: CODEX <noreply@openai.com>`. Verify actual author, committer,
  and message after commits and before pushing.
  Preserve the owner's GitHub-linked co-author trailer on mixed owner/AI work
  whose original author email is unlinked. Never add it to unrelated upstream work.
- After an authorized unit, check, review, commit, and push to this Gitea remote.
  `make sync` acts only here, requires a clean worktree, and never force-pushes.
  Preserve remote history on divergence. Read the parent's
  `docs/operations/git-and-secrets.md` before diagnosing the known workstation
  connection issue. Do not disable TLS verification or store tokens in Git URLs.
  Verify the remote commit before reporting sync; if unavailable, retain the
  local commit and report synchronization pending.
  The specifically authorized 2026-12-05 co-authorship repair changed historical
  commit IDs while preserving files, original identities and dates. Consult
  `docs/coauthorship-map-2026-12-05.json` before realigning older clones; never
  merge the former history back into main or redeploy solely because IDs changed.
