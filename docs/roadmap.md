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

1. Implementation is authorized. [The first bench run](testing/2026-12-04-desktop-probe.md)
   directly inspected BOATPI5, prepared isolated storage/access, and deployed the
   desktop proof. Server/protocol/persistence smoke passes; G1 is still open.
2. The owner reports successful MacBook VNC and Firefox use. Complete remaining
   [MacBook VNC](mac-vnc.md) interaction/timing. The ten-minute reconnect and
   unsaved-state browser switching now pass by owner report; broader Step 04
   acceptance remains open. The owner reports an iPad
   Air M4 on 27.2.1 for later testing. RDP and observer permissions remain pending.
3. Finish VPN route and onsite recovery checks before depending on them. No host
   reboot, physical device or actual navigation input was tested.
4. OpenCPN 5.14.2 now runs in a pinned Ubuntu 24.04 ARM64 container after the
   26.04 application startup stalled. Four NOAA Traverse City / Grand Traverse
   Bay ENC sets are indexed, and real chart detail is displayed. About version,
   empty connections and chart/view persistence after recreation pass; see the
   [bench record](../deployment/opencpn/README.md). The owner rated the software baseline 7–8/10 with
   similar pan/zoom sluggishness, recorded as DEGRADED. Smoothing and
   llvmpipe OpenGL trials did not resolve it. V3D is now selected for continued
   bench testing, with the panning-cache defect avoided and actual GPU rendering,
   chart correctness and recreation verified. The owner now confirms both clients
   are much better, with TigerVNC perhaps slightly faster than Firefox. Preserve
   that qualitative result alongside the benchmark, whose final zoom redraw was
   not faster. The five-point `BENCH-OPENCPN-01` fixture is now imported, visible
   in both viewers and verified in the persistent SQLite database. Complete its
   manual edit/save/reopen/export/import workflow, restart persistence and formal
   workflow ratings; no new numeric score was supplied. Automated viewer clicks
   were unreliable during creation; the owner's mouse worked, and the supported
   GPX import command provided the fixture. See the
   [route creation record](testing/2026-12-05-route-creation.md).
   qtVlm 6.0.1 remains downloaded/static-inspected only; its packaging terms,
   dependency/runtime checks and GRIB/polar selection remain open.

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
| Runtime | OpenCPN 24.04 container selected for bench; qtVlm userspace/packaging and full application acceptance remain open |
| Graphics and devices | V3D rendering verified and Mac interaction substantially improved by owner report; formal workflow ratings, broader charts and sustained headless operation remain open; serial/USB integration is later |
| Charts and data | Sources/licenses, offline coverage, storage/update/backup policy, route/track exchange |
| Remote access | Browser and RDP/VNC selection, client acceptance, session semantics, network bindings and authenticated access |
| Marine feeds | Shared Signal K endpoint/access, application input adapters, AIS source priority and freshness thresholds |
| Operations | Persistent host paths, startup/recovery, health checks, resource budgets, retention and restore procedure |
| Licensing | Scaffold license and applicable upstream/third-party distribution terms |

The first inventory verified Pi 5/ARM64, Ubuntu 26.04.1, Docker 29.10.1, Compose
5.8.1 and NVMe storage. Software desktop proof is distinct from full host,
application, client and boat acceptance. The dated record preserves failed
startup/network/health-check experiments and their successful focused retests.
