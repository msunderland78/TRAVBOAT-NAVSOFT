# Navigation roadmap

## Repository foundation

- [x] Initialize independent Git/Gitea identity and application instructions.
- [x] Create README, deployment/configuration folders, operations notes, and checks.
- [x] Preserve the owner-supplied deployment reference unchanged.
- [x] Record parent context and the owner's BOATPI5 platform report.

## Next: review and inventory

- [x] Review the Gemini reference and research current desktop/application options.
- [x] Write the [deployment and acceptance plan](deployment-plan.md), including
  two-container recommendation, shared sessions, existing external VPNs, network
  and USB inputs, local persistence, qtVlm mobile, and later SMB/NFS.
- [x] Record the recommendation in a [proposed ADR](decisions/0001-navigation-desktop-containers.md).
- [x] Create the [implementation workbook](implementation-workbook.md) and
  [test-record template](testing/test-record-template.md), with separate software,
  isolated-input and actual-data acceptance gates.

1. The owner endorsed the high-level goals and requested an execution/testing
   plan, not deployment. Use workbook Steps 00–01 when implementation is requested:
   prepare the test record and read-only inventory. All execution remains NOT RUN.
2. Inspect BOATPI5 over the existing SSH key connection. Record OS/kernel/ARM64,
   Docker/Compose versions, existing services, storage, graphics/serial devices,
   resource headroom, and management access without changing the host baseline.
3. Prove one persistent desktop on Mac/iPad with native and browser access;
   evaluate RDP access to that same display before adopting it.
4. Validate candidate ARM64 packages, qtVlm's version/dependencies and applicable
   license/redistribution terms; freeze versions only after the plan's gates pass.
   Coordinate shared host/network work with the parent and update the ADR status
   when a choice is accepted.

## First campaign: software usability without navigation inputs

- Build reproducible, versioned installation assets with persistent application
  settings, licensed chart storage, and offline startup.
- Demonstrate both applications using static charts, saved GRIB/polar samples and
  invented routes. Record graphics, interaction quality, task timings, operator
  ratings and CPU/RAM use separately and together. No navigation inputs yet.
- Validate selected browser and remote desktop clients, authentication, session
  isolation/profile locking, disconnect/reconnect and both existing VPN paths.
- Exercise recreation, coordinated reboot, lost WAN, bounded logs/storage,
  backup restore, upgrade/rollback and a 24-hour combined software soak.
- Evaluate optional native-mobile static workflows, explicit file exchange and
  SMB/NFS only if selected; document deferred features without counting them passed.
- Complete workbook G3: software accepted on the bench, actual navigation and
  boat integration still untested. Record failures/degraded behavior and retests.

## Final campaign: inputs and actual boat integration

- After G3, coordinate shared Signal K/NMEA contracts and run isolated synthetic/
  replay fixtures against both apps (G4). Test invalid/stale values, priorities,
  duplicates, reconnect, alarm behavior and absence of unintended outputs.
- Connect actual navigation feeds only in the final workbook stage (G5), after
  isolated validation. Add optional identified USB/mobile feeds one at a time.
- Revalidate relevant performance, offline operation and recovery with real load
  and the actual boat installation before making integration-readiness claims.

## Open decisions

| Area | Still to establish |
| --- | --- |
| Runtime | Host versus container per application, base userspace, package versions/digests, display method |
| Graphics and devices | Available acceleration, headless behavior, actual serial/USB devices and least-required permissions |
| Charts and data | Sources/licenses, offline coverage, storage/update/backup policy, route/track exchange |
| Remote access | Browser and RDP/VNC selection, client acceptance, session semantics, network bindings and authenticated access |
| Marine feeds | Shared Signal K endpoint/access, application input adapters, AIS source priority and freshness thresholds |
| Operations | Persistent host paths, startup/recovery, health checks, resource budgets, retention and restore procedure |
| Licensing | Scaffold license and applicable upstream/third-party distribution terms |

BOATPI5's Raspberry Pi 5/16 GB/Ubuntu Server 26.04 and configured Docker/Compose
are owner-reported context, not undecided product choices. Their exact installed
versions and operation still need direct inspection.
