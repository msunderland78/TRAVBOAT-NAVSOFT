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
exclusions, 29 local documentation links, and shell syntax. The parent `make check`
also passed for all six registry entries. The supplied guide's SHA-256 still
matches its original value recorded in [operations](operations.md).

Standard Git encountered the parent's known pre-TLS connection problem; verified
HTTPS API/ref access succeeded. The navigation remote was empty and the parent
remote matched its local starting commit. Publication of the scaffold is pending
at this pre-push checkpoint; confirm the remote after committing. See
[operations](operations.md) and the parent Git note for the guarded fallback.

## Next useful work

Review the supplied guide against current upstream documentation, inspect
BOATPI5 over the existing SSH key connection, and choose a small reproducible
deployment step. Retain both OpenCPN and qtVlm in scope. Resolve ARM64 packaging,
graphics, display/session behavior, persistence, chart licenses, and access
requirements using the [roadmap](roadmap.md) before adding runnable deployment
assets. Shared Signal K and portal integration stay coordinated by the parent.
