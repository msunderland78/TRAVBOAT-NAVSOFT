# BOATPI5 test run — TEMPLATE, NOT EXECUTED

Copy this template to ignored `local/validation/` or `logs/validation/` for raw
results. Publish a separate sanitized summary under `docs/testing/` only after
execution. Follow the [implementation workbook](../implementation-workbook.md).
Do not put credentials, licensed charts, private screenshots or raw location
history in a committed record. Replace placeholders with evidence, not assumptions.

## Run identity and scope

| Field | Value |
| --- | --- |
| Run ID / start and finish UTC | NOT RUN |
| Operator / observer | Pending |
| Workbook steps and design A-IDs | Pending |
| Milestone | Software bench / isolated input / actual integration — choose one |
| Navigation Git commit / parent commit | Pending |
| Host OS / kernel / architecture / memory | Pending direct verification |
| Docker endpoint / Engine / Compose | Pending |
| Selected features / explicitly deferred features | Pending |
| Navigation inputs allowed in this run | NONE for Steps 00–12 |
| Recovery method and affected services | Pending |
| Previous known-good record / snapshot | Pending |

## Version and configuration manifest

| Component | Exact version / digest / hash | Source and license evidence | Configuration reference |
| --- | --- | --- | --- |
| Desktop base / Xfce / TigerVNC | Pending | Pending | Private reference |
| noVNC / websockify / HTTPS entry | Pending | Pending | Private reference |
| RDP gateway, if selected | Pending | Pending | Private reference |
| OpenCPN / selected plugins | Pending | Pending | Private reference |
| qtVlm / required assets | Pending | Pending | Private reference |
| Mac OS / native client / browser | Pending | Pending | Resolution/scaling |
| iPad OS / native client / Safari | Pending | Pending | Resolution/scaling |
| Other selected clients | Pending | Pending | Pending |

Record actual host paths, mounts, UID/GIDs, ports, bindings, secrets-file references
and resource/log limits privately. Public summary describes ownership and behavior
without revealing settings. Record build provenance and any uncommitted changes;
a clean immutable candidate is needed for acceptance.

## Fixtures and criteria

| Fixture | Source / permission / checksum | Expected content | Applicable step |
| --- | --- | --- | --- |
| Chart set and coverage | Pending | Raster/vector, symbols/extent | Pending |
| Saved GRIB / polar | Pending | Times, units, routing task | Pending |
| Invented BENCH route | Pending | Five waypoints, expected order | Pending |
| Synthetic/replay feed | NOT ALLOWED before Step 13 | Values, cadence, timestamps | Deferred |
| Actual source | NOT ALLOWED before Step 14 | Contract/reference instrument | Deferred |

Targets: record initial workbook targets or justified changes **before** testing.
List required client/protocol/network-path combinations and optional ones separately.

## Individual test — duplicate this section for each case

- Test ID / workbook step / design A-ID:
- Outcome: **NOT RUN**
- Client / protocol / LAN or specific VPN / resolution:
- Prerequisites and starting state:
- Changes since the last comparable run:
- Exact actions, in order:
  1. Pending.
  2. Pending.
- Expected result / target:
- Observed result, including operator-visible behavior:
- Time UTC / evidence reference / relevant version:
- Ten interaction timings (if applicable), median / worst and measurement method:
- Route task time / usability rating (1–5) / specific frustrations:
- Host/container memory, CPU, disk, thermal, restart measurements:
- Saved-state / session PID comparison, if applicable:
- Cleanup / restoration performed and verified:
- Issue ID and next experiment if not PASS:

Do not merge reconnect and restart results: a viewer reconnect should preserve
the process; a container recreation should create new processes and retain saved
state. Record data reconnect separately once data testing is allowed.

## Issue and experiment log

| Issue | Severity / outcome | Reproduction and evidence | One change to test | Result / retest ID | Remaining impact |
| --- | --- | --- | --- | --- | --- |
| Pending | Blocker / major / minor; FAIL or DEGRADED | Pending | Pending | NOT RUN | Pending |

Blocker: cannot proceed or risks data loss/unintended output. Major: required
workflow unstable, slow or impractical. Minor: limited inconvenience with a
documented workaround. Record accepted minor limitations explicitly; preserve
failed attempts rather than replacing them with the eventual passing result.

## Soak record, when applicable

| Checkpoint | Both app states / viewers | Memory / CPU / temperature / disk | Workload and interaction result | Exceptions |
| --- | --- | --- | --- | --- |
| Start | NOT RUN | Pending | Pending | Pending |
| 1 hour | NOT RUN | Pending | Pending | Pending |
| 4 hours | NOT RUN | Pending | Pending | Pending |
| 12 hours | NOT RUN | Pending | Pending | Pending |
| 24 hours | NOT RUN | Pending | Pending | Pending |

Record sampling interval, log bounds, unattended intervals, WAN-outage interval,
background host activity and any restarts. Link actual sample data privately.

## Gate decision and handoff

- Gate evaluated / date: NOT RUN.
- Required tests passed / failed / degraded / blocked / not run:
- Deferred optional features and resulting support limits:
- Accepted minor issues, impact, workaround and acceptance evidence:
- Last known-good configuration and recovery snapshot:
- What is proven; what is explicitly still untested:
- Next permitted step and its prerequisites:
- Sanitized docs/ADR/operations updates:
- Local checks / CODEX commit / verified Gitea remote commit:

For G3 use: **Software validated on the bench; navigation-data and boat integration
not yet validated.** Use this wording only after the gate actually passes.
