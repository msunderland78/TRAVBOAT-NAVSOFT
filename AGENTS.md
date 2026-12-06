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
ADR 0001 is accepted for the isolated OpenCPN/V3D bench; full application/client
and boat acceptance still require workbook evidence. Use the handoff's next-session
checklist to resume the existing installation instead of repeating deployment.

## Scope and established context

**Owner stopping point — 2026-12-05:** OpenCPN work is paused with the working
bench left available. Do not start more tests, rebuild/redeploy, or begin qtVlm
until the owner requests the next task. qtVlm remains on hold. This is a usable
bench checkpoint, not completed software/boat acceptance. The handoff and roadmap
record outstanding issues; an idle interval is not a burn-in test.

Current implementation evidence is in the [application bench record](deployment/opencpn/README.md)
and [handoff](docs/handoff.md). OpenCPN 5.14.2 runs in an Ubuntu 24.04 ARM64
container with actual V3D 7.1.10.2 rendering, TigerVNC 1.16.2 and Mesa 25.2.8.
The host remains Ubuntu 26.04.1. The owner confirms both Mac TigerVNC and Firefox
are much better with V3D, with TigerVNC perhaps slightly faster. Preserve this
working configuration. The later 5/5 rating covers the Mac route workflow;
it is not a new timed graphics benchmark or acceptance of every client.

Parent `navigation.service` selects the GPU bench. The software baseline and
empty proof are stopped and retained for rollback; never start them against
the active access sockets. The runtime revision and image IDs are in the handoff
and bench record; newer documentation commits do not imply a redeployment.
Keep Xfce compositing off and OpenCPN `OpenGL=1`, `SmoothPanZoom=1`,
`OpenGLExpert=1`, `UseAcceleratedPanning=0`. The cached-pan option caused persistent
chart artifacts, and compositing caused intermittent graphics-probe failures.
Only the inspected render node and numeric group are mapped; do not broaden access.
The selected release is now `online-20261205`, using
`deployment/compose/navigation-online.yaml` and the existing fast-web settings.
The owner explicitly requests normal internet access behind the upstream firewall.
The desktop has a normal outbound Docker bridge; do not restore internal-only
desktop networking as routine maintenance. The actual NOAA Lake Michigan catalog
update now succeeds (195 entries). See [the download record](docs/testing/2026-12-05-chart-download.md).
Inbound access protections and disabled marine feeds remain unchanged.
The desktop image is preserved from `direct-vnc-20261205`; the fast-web change
replaced only the web image/helper, and the online profile preserves both. Browser access
uses the primary framebuffer through a private verified-TLS adapter; the parent
helper must use `NAV_BROWSER_AUTH=plain` for full username/password handoff.
The owner confirms pan/zoom is “Smooth again” after slow Firefox/Chrome use was
traced to secondary capture. Read [ADR 0002](docs/decisions/0002-browser-primary-framebuffer.md)
and [the test record](docs/testing/2026-12-05-browser-performance.md).
Earlier profiles/images remain rollback context; restore helper mode and web
image together. No new host port or desktop restart was needed.

The five-waypoint `BENCH-OPENCPN-01` edit/export/import and application/container
restart tests now pass for route geometry and persistence; the owner rates the
current Mac workflow 5/5. Export/import omitted planned speed (5 became the
6-knot default); the retained hidden import copy was corrected to 5. Check speed
after import and read the [route workflow record](docs/testing/2026-12-05-route-workflow.md)
before repeating tests. The [follow-up](docs/testing/2026-12-05-opencpn-followup.md)
diagnoses the omission, tests an explicit-speed GPX helper, and proves focused
startup with container external TCP/DNS unavailable. Stock export is not patched.
The original four NOAA Traverse City / Grand Traverse Bay ENC fixtures are
retained; the expanded library is summarized below. qtVlm is downloaded/static-inspected only, with packaging terms still
unresolved. Full client gates, offline/recovery and soak remain open.
All navigation feeds, replay and physical outputs remain disabled.
The owner has put qtVlm on hold. Current Mac monitor sizing and the informal iPad
browser trial are accepted; iPhone and other monitors remain unconfirmed. Do not
require the deferred full mobile matrix for informal use. Chart coverage and boat
preferences are owner-handled; further access/VPN checks are deferred to the owner.
A clean host reboot now passes (HTTPS back in 46.5 seconds), with saved objects,
charts and automatic app startup verified. It did not test power removal or restore.
Finder sharing and a disposable same-version object restore now pass; see the
[file/restore record](docs/testing/2026-12-05-files-transfer.md). Parent Samba
exports only the exchange folder, encrypted SMB3/TCP 445, existing BOATPI5 login,
and owner-approved `192.168.0.0/16`. That explicit credential authorization extends
to this SMB passdb; do not change Linux/SSH credentials. Native/browser performance
is again smooth by owner report, with no further tuning. Temporary/persistent layer
operations passed with visibility/list selections resetting on restart. Keep layer
GPX separately from object `.bkp`; full archive restore and upgrade rollback remain
open. See the earlier
[recovery/file record](docs/testing/2026-12-05-recovery-and-files.md). Reimporting an
already-loaded test track produced duplicate UI entries; deleting one removed the
stored track. It was recovered from GPX and restart-verified. Do not repeat this
workflow with owner data or assume duplicate deletion is safe. Original routes
remain unchanged; a hidden test mark and three-point static track are retained.
Use [the file guide](docs/opencpn-file-management.md) and `scripts/nav-exchange.py`.
Never add `~/.opencpn` or its `SENC` cache as a chart-source directory. Removing
that mistaken registration restored dense soundings in the quilt. Keep quilting
enabled for automatic detailed-chart selection; see the
[ENC repair record](docs/testing/2026-12-05-enc-soundings.md). An app exit during
the full index rebuild was recovered with Normal start; its cause is unresolved.
All 12 configured ENC catalogs use `/home/ubuntu/Charts/ENC/Shared`. The final
recheck found 3,481 stored base-chart files with 3,481 unique IDs, no duplicate
copies and no nested `US_REGION` folders; 3,413 ENC paths are indexed. The 68
stored bases absent from the index remain for later investigation; do not claim
every stored ENC renders. Earlier seven-catalog/1,532-cell counts describe the
Region 4 consolidation, whose duplicate complete sets matched byte-for-byte.
Old download folders and chart files mistakenly placed
in `.opencpn` are archived outside scan roots. The four original bench charts are
retained read-only but no longer separately registered. A persistent per-user
`~/.opencpn/chartdldr_pi-chart_sources.xml` override now makes 65 predefined NOAA
ENC catalogs and standard USACE ENC default directly to Shared. Actual Region 3,
Maine and the final Region 8 Add Catalog checks confirm no suffix. Other providers/formats/USACE
overlays retain their original defaults. Regenerate/review the override from the
new packaged source list on OpenCPN upgrades; it is a snapshot, not a binary patch.
Use `scripts/shared-enc-catalogs.py` and the
[default-folder record](docs/testing/2026-12-05-enc-defaults.md).
Preserve unique cells, harbor/regional geographic overlap and complete update chains.
See the [consolidation record](docs/testing/2026-12-05-enc-library.md) for checks,
rollback and the initial unindexed files. At the earlier Region 4 checkpoint,
36 stored bases were absent from the index before and after consolidation, while
all 1,496 previously indexed IDs remained. Do not confuse these historical counts
with the final inventory above. The downloader recheck found no settings regression
after chart-group creation. Some Local path rows show a catalog XML filename
after Shared; that filename is not a second download directory.
The owner-requested legacy NOAA RNC library now has Finder folders
`Charts/NOAA-RNC/Archives` and `Charts/NOAA-RNC/Charts` within that exchange share.
Only the latter is registered as `/exchange/Charts/NOAA-RNC/Charts` in OpenCPN.
The owner supplied `NOAA_RNC.zip`; it is now extracted to `Charts/NOAA_RNC` within
that library. All 3,146 files passed ZIP CRC and disk-hash verification. OpenCPN
indexed 2,106 raster charts; 28 other KAPs are non-georeferenced cover/index/notes/
profile pages. Representative raster display and Mac SMB reads pass. Original ZIP
and extraction manifest remain in Archives. Four indexed charts have datum
warnings, recorded in the [extraction record](docs/testing/2026-12-05-rnc-extraction.md);
do not claim full collection accuracy, freshness or Elk/Torch Lake coverage.
The owner downloaded further ENCs after the consolidation checkpoints above;
this RNC scan retained all 3,413 ENC paths indexed immediately before it.
The owner's occasional-raster preference now uses saved **ENC only** (Shared)
and **Raster only** (RNC Charts) groups. Right-click Chart Groups or chart-focused
keys **1/2/0** select ENC/raster/all; actual switching/rendering passes. Leave
ENC only selected unless the owner chooses otherwise. This changes availability,
not storage; no scan/restart is needed to switch. See the file guide.
Full-site WAN-loss, full archive restore and soak remain open. Follow `docs/roadmap.md`;
do not repeat completed route tests or import duplicates merely to resume.

## Access and desktop operation — 2026-12-05

- Preferred native access is direct TigerVNC on private TCP **5901**, with
  **X509Plain**, certificate verification and the full BOATPI5 username/password.
  The parent owns the socket proxy/filter, limited to `192.168.0.0/16` as requested.
  The Mac default and loadable profile are configured with scoped CA trust and
  no saved password. Read [direct access](docs/direct-vnc.md) before changes.
- Preferred browser access is private **HTTPS 7843**, with one full-password
  login, automatic VNC credential handoff and default local scaling. `/` works;
  no `resize=scale` query or second VNC prompt is needed. Port 443 was closed.
  The owner confirmed iPad scaling/certificate use and later single-login behavior.
  The parent HTTPS RFC1918 source policy is distinct from native VNC's 192.168/16.
  See the [single-login record](docs/testing/2026-12-05-single-login.md).
- Neither direct path needs SSH on the Mac, iPad or iPhone. Clients share one
  Xfce/OpenCPN session, including mouse, windows, dialogs and workspace selection.
  Primary Xtigervnc now serves direct native and browser clients. Both can request
  remote resize; keep one resizing controller and browsers on default local scale.
  Secondary x0vncserver serves legacy native SSH access with resize disabled. The current Mac reached **2048×1182** without gray
  margins. UI/font scaling and other physical monitors remain separate checks.
- Keep temporary self-signed/private bench trust for now, as authorized. Both
  direct paths and their self-signed root now expire December 31, 2028 at
  18:11:27 UTC; the internal backend expires 29 seconds later. The Mac scoped CA
  is updated; earlier device profiles need replacement for the extended lifetime.
  Internal-CA signing is planned. Never disable TLS verification or expose raw
  VNC to restore access. SSH remains key-based and is only the legacy fallback.
- Close the viewer/browser to disconnect; do not log out of Xfce. The persistent
  **OpenCPN** desktop icon reopens a closed app through the bench startup script.
  If the app is running, the icon deliberately does nothing; it does not restore
  a minimized window. Use the top-panel task button instead. If it is missing,
  select **workspace 1** with the leftmost workspace box near the top-right.
  On today's check OpenCPN was minimized there while workspace 3 was visible;
  switching back and clicking its task button restored the chart without restart.
- A requested desktop-container restart after manually closing OpenCPN relaunched
  the app and returned health in **11.7 seconds**. This is not evidence of automatic
  relaunch after a manual close or a restore/soak test. The later clean host
  reboot passed separately; the legacy Mac tunnel ended during that reboot.
  Reopen using the icon; do not restart services just to restore a minimized app.
- Mac UI automation sometimes moved the VNC pointer without delivering clicks.
  The owner explicitly authorized the existing direct VNC control script for this
  bench. Use observed state, verify the result visually, and distinguish an input
  automation failure from an application failure. See [Mac operation](docs/mac-vnc.md).

## Project boundaries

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
  sudo and subsequently this bench's full-password HTTPS and native VNC logins,
  including the in-memory browser VNC handoff;
  retain key-based SSH and do not change Docker-group membership or
  sudoers as a workaround. Keep host-key and TLS certificate verification enabled.
- Direct URLs, usernames, profile/CA paths and the shared password are in ignored
  mode-0600 `local/navigation-test-access.env`; read it as data, never shell-source
  it. `DIRECT_NATIVE_VNC_SERVER` and `DIRECT_BROWSER_URL` are the preferred entries;
  `NAV_TEST_*` addresses are the older localhost fallback. A readable private
  quick reference is `local/OPENCPN-ACCESS.md`. Only the localhost paths depend on
  `scripts/nav-tunnel.py` and the existing SSH key. Legacy VncAuth checks eight
  characters; native TLS and both browser authentication layers check the full password.
  The localhost browser now reaches the new web helper and requires a manual full
  username/password login; it bypasses the parent automatic handoff. Rotate the HTTPS hash,
  native PAM hash and legacy VNC secret together when changing it. Firefox is the
  tested Mac browser; physical iPad use is owner-confirmed. Private access details,
  backup archives and raw evidence remain outside Git.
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
