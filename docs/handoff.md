# Navigation session handoff

Updated: 2026-12-04.

## Current state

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
reference reserved for the next deployment phase, not an accepted installation
procedure.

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

Review the supplied guide against current upstream documentation, inspect
BOATPI5 over the existing SSH key connection, and choose a small reproducible
deployment step. Retain both OpenCPN and qtVlm in scope. Resolve ARM64 packaging,
graphics, display/session behavior, persistence, chart licenses, and access
requirements using the [roadmap](roadmap.md) before adding runnable deployment
assets. Shared Signal K and portal integration stay coordinated by the parent.
