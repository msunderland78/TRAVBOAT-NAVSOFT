# Navigation operations

## Implementation workflow

The owner paused OpenCPN work at the 2026-12-05
[stopping point](handoff.md#opencpn-stopping-point--2026-12-05). Leave services
available; resume only the next requested task. qtVlm remains on hold. The
operator can continue using native VNC, HTTPS and Finder with the saved setup.

Use the [implementation workbook](implementation-workbook.md) for ordered bench
setup, application/client tests, failure diagnosis, recovery and acceptance. Copy
its [test record](testing/test-record-template.md) for each run. The
[design plan](deployment-plan.md) supplies architecture rationale and sources.
The selected OpenCPN V3D bench now has direct native/browser access and clean
host reboot evidence. Use [current access](../README.md#open-opencpn) and
[file/object operations](opencpn-file-management.md). Chart coverage/preferences
are owner-handled; further access checks are deferred. Keep navigation inputs
disabled until software acceptance; actual feeds and USB/boat integration are last.

## BOATPI5 and shared configuration

The first implementation run directly verified Pi 5, Ubuntu 26.04.1 ARM64,
Docker Engine 29.10.1, Compose 5.8.1, NVMe storage and key-based SSH. Docker
requires sudo; the owner authorized the BOATPI5 password from GLOBAL.env for
sudo and subsequently this bench's native/HTTPS login. Supply sudo credentials
through protected stdin, never arguments or Compose.
No Docker group/sudoers change was made. See the dated bench record for scope.

The parent's local `GLOBAL.env` is two levels above this repository root. The
keys `BOATPI5_IP` and `BOATPI5_USERNAME` are available for connection discovery;
prefer the existing SSH key and preserve host-key verification. Read only the
values needed by the current task as data. The owner selected the BOATPI5 password
for sudo and navigation login; SSH continues to use the existing key-based workflow.
Do not print credentials, shell-source the file, copy it here, or pass it wholesale
to Compose. Do not assume `BOATPI5` is a configured DNS name or SSH alias merely
because it is the device's name.

Before additional deployment, review the recorded OS/kernel/architecture,
Docker/Compose versions, existing services, storage/permissions, resource use,
and needed devices. Shared OS/network changes belong in the overall repository;
navigation-specific installation assets belong here.

## Local storage

`make bootstrap` creates these ignored directories without overwriting files:

| Directory | Intended contents |
| --- | --- |
| `local/` | Installation overrides, private inventory, source manuals |
| `secrets/`, `certs/` | Credentials and certificates; restrict access for actual secrets |
| `data/`, `charts/` | Runtime profiles/state, licensed charts, route/track exports |
| `captures/` | Private NMEA/AIS or network recordings |
| `logs/`, `backups/`, `tmp/` | Logs, restore sets, temporary artifacts |

These are workstation conventions, not selected BOATPI5 volume paths. Establish
host storage ownership, retention, backup targets, and restore procedures during
deployment. Keep real charts/manuals and private position history out of Git.

## Git and attribution

This repository uses `main` and its own Gitea `origin`:
`https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT.git`.
The parent ignores the whole `PROJECTS/` tree; its sync command does not sync this
repository. GitHub synchronization is the owner's responsibility.

After `make check`, review the diff and explicitly stage intended changes. Use
`bash scripts/commit-ai.sh -m "Message"` for Codex-generated work and inspect
`git log -1 --format=fuller`. The helper uses CODEX for both identities and adds
the AI trailer plus
`Co-authored-by: Matthew Sunderland <210285349+msunderland78@users.noreply.github.com>`,
while leaving normal human Git settings unchanged. Imported
owner/upstream work retains its provenance rather than being relabeled AI work.

On 2026-12-05 the owner approved co-authorship for existing and future work in
this repository, the overall project and all other sub-projects. All 26 existing
navigation commits gained the owner's GitHub-linked co-author trailer: 25 retain
CODEX authorship, and the owner-supplied reference retains its original human
author and existing CODEX co-author. The original author's unlinked email is
preserved; the additional owner trailer supplies the GitHub association.
Every original tree, author/committer identity and timestamp was preserved.
The [commit-ID map](coauthorship-map-2026-12-05.json) records all replacements.
The verified pre-repair bundle is ignored at
`backups/coauthorship-2026-12-05/TRAVBOAT-NAVSOFT.bundle`.

This specifically approved metadata repair does not authorize routine history
rewrites. Preserve local work before realigning an old clone or make a fresh
clone; never merge the previous history back into main. Recorded deployed
revisions and release directories remain historical facts. Use the map to find
their equivalent new commits; do not redeploy or change service selectors merely
because commit IDs changed. No BOATPI5 access or runtime changes are part of
this attribution repair. GitHub contribution counts can take up to 24 hours to
refresh; attribution records do not create a separate AI-usage statistic.

`make sync` requires a clean worktree, fetches, fast-forwards if possible, and
pushes only this branch/repository. It never commits or force-pushes. Keep
credentials out of remote URLs and Git configuration. The parent Gitea token
authenticates as the existing account; that is separate from CODEX author and
committer fields. No dedicated bot credential was supplied.

## Workstation Git access and recovery

**Normal shared-daemon access restored on 2026-12-04:** start from this repository
in VS Code's terminal with `codex --yolo`, or `codex --yolo resume` to continue a
conversation with the owner's requested permissions. `--no-daemon` is no longer
required. Authenticated `ls-remote`, fetch, and push dry-runs succeeded for both
navigation and the overall repository through the restarted daemon, with TLS
verification enabled. The temporary askpass helper read only `GITEA_TOKEN` as
data and used username `sundema`, without exposing the token or persisting it in
Git settings. Push authentication remains separate from CODEX commit attribution.

Git does not automatically read `GLOBAL.env`. Supply credentials through a
trusted helper or a temporary askpass helper for unattended `make sync`.

The previous shared Codex daemon failed before TLS with `No route to host` while
the owner's Terminal and macOS curl reached Gitea. That background service
survived CLI/VS Code restarts. After confirming no loaded daemon sessions,
`codex app-server daemon restart` from the working VS Code terminal replaced
the serving process and restored its TCP/Git access. CLI and daemon versions
were both 0.174.0. The exact OS permission/filter cause is not established;
no global Codex configuration or OS security setting was changed. The parent's
[shared startup/authentication guidance](../../../docs/operations/git-and-secrets.md#known-workstation-connection-issue)
applies to all sub-projects on this workstation. Use that guide before diagnosing
a recurrence; coordinate any daemon restart with active sessions. Do not infer
a CA or token failure from a pre-TLS connection error.

The historical smart-HTTP fallback must preserve history, guard the old remote
SHA, require successful unpack/ref status, and confirm the resulting commit via
Gitea. Use this repository's endpoints, not the parent's. `make sync` does not
implement that temporary fallback. If sync fails, keep the local commit and
record synchronization pending. Never disable TLS verification.

## Supplied deployment reference

`Deploy OpenCPN on Ubuntu Webtop.txt` is retained byte-for-byte as supplied.
Its initial SHA-256 is
`d88d9ab7fe372eb450fc69da4a7b99668ae57d7d0e9a493ee2c5ae93fe742c0d`.
It is a conversation-style research note, not executable or accepted deployment
documentation. Use it in the next phase and keep validated procedures separate.

## Current application service and retained proof

The parent-owned `navigation.service` starts the selected OpenCPN V3D bench
from retained images with no build/pull at startup. Private root-owned mode-0600
selectors name the source release, Compose project and settings. Use
`sudo systemctl status navigation.service`, or its `start`/`stop` operations, through the authorized
administration channel. The former software app and `navigation-probe.service`
are stopped; the empty proof service is also disabled. Never start those against
the same sockets while the GPU service is active. A clean host reboot now passes,
with automatic app startup and verified HTTPS in 46.5 seconds; see
[recovery evidence](testing/2026-12-05-recovery-and-files.md).

The runtime uses an internal Docker bridge, owner-only Unix sockets, one scoped
GPU render node and no Docker host TCP publication. The parent provides direct
native TLS 5901 and HTTPS 7843. Only the legacy localhost fallback needs
`python3 scripts/nav-tunnel.py`; the prior tunnel ended at reboot. The current
logins/password and trust-profile URL are in ignored mode-0600
`local/navigation-test-access.env`. TLS trust remains pinned; do not bypass it.
All navigation inputs and physical outputs stay disabled.

The [application record](../deployment/opencpn/README.md) documents GPU settings,
image IDs, actual renderer checks, retained failure experiments and rollback.
Keep `OpenGLExpert=1` and `UseAcceleratedPanning=0`: the cached-pan path caused
persistent chart artifacts in this bench. The launcher disables Xfce compositing
to avoid intermittent GL-probe failure. Do not mistake a healthy process/GLX
renderer for chart correctness; health and visual tests serve different purposes.

Stopped proof and pre-GPU application backups were independently copied to this
Mac's ignored `backups/` and their hashes verified. They include credentials;
retain mode 0600. Restore and a complete rollback drill remain untested. Real
settings and source selectors remain private; GLOBAL.env is never shell-sourced
or copied to the Pi/container. The latest preboot archive contains renewed
certificates through December 31, 2028; the subsequent final object backup covers
the added hidden mark/track. The handoff indexes both. Use the
[file guide](opencpn-file-management.md) to export/transfer objects; avoid importing
an already-loaded track until the duplicate-import/deletion issue is resolved.
