# Working on TRAVBOAT-NAVSOFT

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
ADR 0001 is accepted for the isolated desktop prototype; application/client and
boat acceptance still require workbook evidence.

## Scope and established context

Current implementation evidence is in [the first bench record](docs/testing/2026-12-04-desktop-probe.md).
Pi platform/tool versions are now directly verified. The isolated desktop proof
runs; Mac/iPad usability and G1 remain open, and navigation apps/feeds are absent.

- Deploy and integrate both OpenCPN and qtVlm; preserve the lowercase `l` in qtVlm.
- The owner reports BOATPI5 is a Raspberry Pi 5 with 16 GB RAM running Ubuntu
  Server 26.04, with Docker/Compose configured and workstation SSH public-key
  access. Preserve those facts as owner-reported until directly verified;
  record actual versions and inspection evidence during host work.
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
  SSH keys for BOATPI5. Keep host-key and TLS certificate verification enabled.
- Store real settings, credentials, certificates, charts, manuals, captures, and
  runtime state in the documented ignored storage. Commit placeholders only in
  `*.env.example` or other explicitly safe templates. Parent ignores do not
  protect this repository's commits.
- Review and stage intended work explicitly; preserve unrelated human work.
  For Codex-generated changes use `bash scripts/commit-ai.sh -m "Message"`
  (or `-F message-file`). Both author and committer must be
  `CODEX <noreply@openai.com>`, with `AI-Generated-By: OpenAI Codex`.
- Keep normal human Git identity intact. Never use `GITEA_EMAIL` for AI
  authorship, change Git identity globally/locally, or relabel imported work.
  For mixed work preserve the human author and disclose Codex with
  `Co-authored-by: CODEX <noreply@openai.com>`. Verify actual author, committer,
  and message after commits and before pushing.
- After an authorized unit, check, review, commit, and push to this Gitea remote.
  `make sync` acts only here, requires a clean worktree, and never force-pushes.
  Preserve remote history on divergence. Read the parent's
  `docs/operations/git-and-secrets.md` before diagnosing the known workstation
  connection issue. Do not disable TLS verification or store tokens in Git URLs.
  Verify the remote commit before reporting sync; if unavailable, retain the
  local commit and report synchronization pending.
