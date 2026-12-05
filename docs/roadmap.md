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

1. Review the proposed direction, then use the plan's phased gates when the
   owner requests implementation. No deployment was authorized in the research phase.
2. Inspect BOATPI5 over the existing SSH key connection. Record OS/kernel/ARM64,
   Docker/Compose versions, existing services, storage, graphics/serial devices,
   resource headroom, and management access without changing the host baseline.
3. Prove one persistent desktop on Mac/iPad with native and browser access;
   evaluate RDP access to that same display before adopting it.
4. Validate candidate ARM64 packages, qtVlm's version/dependencies and applicable
   license/redistribution terms; freeze versions only after the plan's gates pass.
   Coordinate shared host/network work with the parent and update the ADR status
   when a choice is accepted.

## Application proofs and integration

- Build reproducible, versioned installation assets with persistent application
  settings, licensed chart storage, and offline startup.
- Demonstrate both applications with an agreed replayed position/AIS feed;
  record display behavior, input support, and CPU/RAM/graphics use on BOATPI5.
- Validate selected browser and remote desktop clients, authentication, session
  isolation/profile locking, and disconnect/reconnect behavior.
- Coordinate shared Signal K/AIS inputs and the proposed portal route; document
  data freshness and source priority.
- Exercise restart, lost feeds/WAN, bounded logs/storage, backup restore, and
  upgrade/rollback before declaring a deployment ready.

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
