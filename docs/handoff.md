# Navigation session handoff

Updated: 2026-12-04.

## Current implementation checkpoint

The owner authorized implementation and chose MacBook testing first. The Pi was
accessed with existing SSH keys and strict host-key checks. After a permission
failure, the owner authorized its GLOBAL.env password for sudo only; no Docker
group, sudoers, SSH trust, host routing or VPN change was made.

Pi 5 Model B Rev 1.1, Ubuntu 26.04.1/ARM64, kernel 7.0.0-1024-raspi, Engine
29.10.1, Compose 5.8.1 and NVMe storage are now directly verified. See the
[bench record](testing/2026-12-04-desktop-probe.md) and parent inventory for evidence.

The Xfce/TigerVNC and TLS noVNC services run from source commit
`00f21adf8c09dc7871102253633dd2ebb3dd1ce6`, with local image IDs recorded in the
bench report. The parent `navigation-probe.service` is enabled and service
stop/start was tested; host reboot was not. Containers use UID/GID 1000,
read-only roots, an internal bridge, no devices and no published host TCP ports.
SSH forwards mode-0600 Unix sockets. Source/config/data/access paths and ports
are recorded privately in `local/validation/2026-12-04-inventory/deployment.json`,
`local/probe-access.json`, and the Pi unit/settings files. Do not invent replacements.

Focused tests passed: password rejection and authenticated native framebuffer,
RFB keyboard input and reconnect retaining unsaved text, verified TLS static
assets plus authenticated WebSocket VNC, helper restart preserving the desktop,
graceful stop, and saved-file persistence after desktop recreation. Software
llvmpipe rendering is confirmed. Resource spot checks were modest; this is not
an application load/soak result. First stopped backup is on the Mac with matching
SHA-256; it predates the last health-check fix and is not a release restore proof.

Retained failures: unsupported Xvnc flag; Docker internal-network port publication
silently absent; unauthenticated VNC health probes triggering the blacklist.
Each was corrected and retested. The final health check verifies TLS page and DNS,
while X/process health is separate; authentication and lockout remain enabled.

**Next: finish [Mac VNC setup](mac-vnc.md).** The owner reports native VNC is
reliable and Firefox works well. Installed app metadata confirms TigerVNC
1.16.2 and Firefox 161.0.1; Safari was not tested. Detailed comfort/clipboard/
timing, observer policy, RDP, iPad and VPN testing remain open. The owner now
confirms both clients work after ten minutes, retaining the same windows and
unsaved text. Both services subsequently inspected healthy with zero restarts.
The Mac-only single-operator transport is accepted for Step 05, with full G1
still open: iPad and observer capabilities blocked pending tests/implementation,
optional RDP deferred while using the working VNC/browser pair for app tests.
The owner reports an iPad Air M4 running 27.2.1 for later tests. Mac model/OS
were directly read: Mac16,12, 16 GiB, macOS 27.2.1. Test URLs and the shared
session password are saved in ignored `local/navigation-test-access.env`,
mode 0600, as requested. SSH remains key-based.

While the desktop was left untouched, OpenCPN 5.14.2 resolute ARM64 package
signatures, index/package hashes and binary architecture were verified without
installation. [The preparation record](../deployment/opencpn/README.md) and
package-selection JSON capture the exact artifacts; dependency resolution and
runtime compatibility remain untested. The owner selected Traverse City,
Michigan / Great Lakes. NOAA's district archive and four focused Traverse City /
Grand Traverse Bay exchange sets are downloaded and ZIP-checked in ignored
`charts/noaa-great-lakes/2026-12-05/` on the Mac, with dated manifests/hashes.
OpenCPN build/Compose/autostart assets are now authored; runtime deployment is
next. Neither OpenCPN nor qtVlm is installed yet. All navigation inputs stay
disabled. GRIB/polar selection,
chart rendering, host reboot, restore, offline and 24-hour soak remain open.

The current qtVlm 6.0.1 Pi 5 archive was also downloaded on the Mac for static
inspection: AArch64 confirmed, hash and launcher recorded, no execution. Its
packaging/redistribution terms remain unresolved; see
[qtVlm preparation](../deployment/qtVlm/README.md).

## Historical planning checkpoints

The following sections describe earlier documentation-only work and initialization;
the implementation checkpoint above supersedes their NOT RUN statements.

## Implementation workbook checkpoint

The owner endorsed the high-level goals and requested a separate step-by-step
implementation, test and validation plan. The new
[workbook](implementation-workbook.md) provides Steps 00–14, future commands with
execution locations, expected results, troubleshooting, usability/performance
targets, recovery/rollback, a 24-hour soak and explicit milestone gates. Its
[test-record template](testing/test-record-template.md) captures failed/degraded
experiments as well as passes. All execution steps remain NOT RUN.

The updated owner priority is software usability first, with actual navigation
data last. Steps 00–12 keep all navigation inputs disabled; Step 13 adds isolated
synthetic/replay only after software acceptance; Step 14 is actual feed/USB/boat
integration. The design's phase order and acceptance interpretation, roadmap and
parent context now follow that sequence. Desktop architecture remains proposed;
no BOATPI5 connection, implementation assets or runtime tests were performed.

Documentation validation passed in both repositories. The child check covered
63 local documentation links and shell helpers; all seven future shell examples
in the workbook also passed `bash -n` without execution. The supplied Gemini
file's SHA-256 still matches the original. These are documentation checks, not
host/application/client acceptance results.

## Design planning checkpoint

The owner clarified that the Webtop reference is a Google Gemini response and
requested research and a detailed future implementation plan only. The completed
[deployment plan](deployment-plan.md) proposes separate persistent ARM64 desktops,
VNC/noVNC sharing one session per app, and an optional xrdp VNC gateway. It compares
Webtop/Selkies and other alternatives, records current package evidence, and
defines phased implementation, acceptance tests, backup/rollback, network/USB
data handling, native qtVlm mobile use, and later SMB/NFS storage.

The owner already provides Tailscale and Cisco DMVPN on dedicated hardware outside
BOATPI5. No VPN service on the Pi is proposed. This context is recorded in the
parent separately. [ADR 0001](decisions/0001-navigation-desktop-containers.md) is
proposed. Its recommendations have not been deployed or tested on the Pi.

OpenCPN 5.14.2 ARM64 packages were found in the Ubuntu 24.04/26.04 PPA indexes.
qtVlm lists a 6.0.1 Bookworm/Pi 5 64-bit archive on one download page while another
still lists 5.12.28; the downloaded manual identifies version 6.0.0. The plan
records this discrepancy and packaging/license, graphics, and client validation
gates. No navigation binaries were executed and BOATPI5 was not contacted. The
original Gemini file remains unchanged; downloaded reference material is not committed.

## Historical initialization state

`TRAVBOAT-NAVSOFT` is initialized as an independent repository on `main` at
`PROJECTS/OpenCPN-qtVlm`, with Gitea origin
`https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT.git`.
The remote was empty at initialization. GitHub synchronization remains with the
owner. The overall repository continues to ignore this entire child directory.

The scaffold provides README/agent instructions, application deployment and
configuration folders, integration/operations/roadmap notes, secret/data
exclusions, and local check/commit/sync helpers. The parent registry and context
are updated separately in `TRAVBOAT-OVERALL`.

The owner-supplied `Deploy OpenCPN on Ubuntu Webtop.txt` is unchanged. Its source
provenance is separate from the Codex-authored scaffold. It is an unverified
reference evaluated by the deployment plan, not an accepted installation procedure.

BOATPI5's Raspberry Pi 5, 16 GB RAM, Ubuntu Server 26.04, configured Docker and
Compose, and existing workstation SSH public-key access are owner-reported.
The parent's `GLOBAL.env` has the relevant BOATPI5 and Gitea keys. No values were
copied into this repository. No SSH session, host changes, application deployment,
chart installation, marine input, or browser/graphics test was performed.

## Validation and synchronization

`make check` passed: independent repository root, 17 required files, secret/data
exclusions, local documentation links, and shell syntax. The parent `make check`
also passed for all six registry entries. The supplied guide's SHA-256 still
matches its original value recorded in [operations](operations.md).

The initialization scaffold was pushed to Gitea and its `main` commit verified at
`8bed8efd13349c524c185de4285fcc8bb8651325`. The parent registry/context update was
separately pushed and verified at `0c49336cbc77627a74b7ff2e2859a83dbaa790ca`.
This handoff update follows those verified checkpoints; recheck current refs at
the next session. Generated commits have CODEX author/committer identity and the
AI trailer. The unchanged supplied reference was imported separately, retaining
the owner's author identity with CODEX as committer and a co-author disclosure.

Initial synchronization used the parent's documented smart-HTTP fallback through macOS
curl with TLS verification enabled, expected-old-SHA checks, successful server
unpack/ref status, and Gitea API verification.

A later 2026-12-04 retest succeeded after starting `codex --no-daemon resume`
inside VS Code. Normal authenticated Git ref checks, fetches, and push dry-runs
passed for both repositories with TLS verification enabled. A temporary askpass
helper read only the existing Gitea token without exposing or persisting it.
The command process now runs directly under VS Code instead of the old shared
daemon. CLI/VS Code restarts alone had left that daemon running.

The shared daemon was subsequently repaired on the same date. A direct
`command/exec` probe through its Unix WebSocket reproduced the TCP/Git failure;
`thread/loaded/list` reported no loaded sessions. Running the supported
`codex app-server daemon restart` from the working VS Code terminal replaced
the serving process. The same probe then connected successfully, and authenticated
Git ref checks, fetches, and push dry-runs passed for both repositories through
that daemon, with TLS verification enabled. CLI and daemon versions were both
0.174.0. This tested daemon execution directly without starting a model turn.

Normal daemon mode now works; use `codex --yolo` or `codex --yolo resume` for
the owner's requested permissions. `--no-daemon` remains a diagnostic fallback,
not the required startup. The exact OS permission/filter reason for the old
process's failure is not established; no trust, credential, global Git identity,
firewall, or Codex configuration change was needed. `make sync` requires protected
authentication separately from `GLOBAL.env`. See [operations](operations.md) and
the parent's shared Git guidance. No BOATPI5 access or changes were part of this repair.

## Next useful work

Complete the Mac operator test and Step 03/04 client gate using the existing
proof. See the current checkpoint and dated record above; do not repeat initial
inventory or install applications until G1 is supported by client evidence.
Review image/Compose and both repository states before further changes. Actual
navigation feeds remain the final campaign, after software acceptance.
