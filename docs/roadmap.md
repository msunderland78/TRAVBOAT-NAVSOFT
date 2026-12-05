# Navigation roadmap

## Repository foundation

- [x] Initialize independent Git/Gitea identity and application instructions.
- [x] Create README, deployment/configuration folders, operations notes, and checks.
- [x] Preserve the owner-supplied deployment reference unchanged.
- [x] Record parent context and the owner's BOATPI5 platform report.

## Next: review and inventory

1. Review `Deploy OpenCPN on Ubuntu Webtop.txt` against current primary sources.
   Verify Webtop and OpenCPN ARM64 availability, relevant Ubuntu userspace,
   graphics needs, persistence, startup behavior, and browser/RDP/VNC sessions.
   Treat the file's sample credentials, ports, permissions, and commands as
   unverified examples. Record corrected instructions separately.
2. Inspect BOATPI5 over the existing SSH key connection. Record OS/kernel/ARM64,
   Docker/Compose versions, existing services, storage, graphics/serial devices,
   resource headroom, and management access without changing the host baseline.
3. Verify qtVlm's ARM64 installation path and license/redistribution terms.
4. Select a small initial deployment and record its evidence and tradeoffs in
   an ADR. Coordinate any shared host/network change with the parent repository.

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
