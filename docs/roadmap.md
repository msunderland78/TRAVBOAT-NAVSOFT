# Navigation roadmap

## Current owner priority

**Stop OpenCPN work here, at the owner's request on 2026-12-05.** Keep the current
installation available and preserve its configuration. Resume only for the next
owner-selected task; qtVlm remains on hold. No unattended burn-in, further recovery
exercise or data integration is scheduled. See the [closeout](handoff.md#opencpn-stopping-point--2026-12-05).

The deferred work is:

- Long burn-in and broad software acceptance; full-site WAN loss and recovery of
  the final online/web/SMB combination. The earlier clean reboot predates these changes.
- Hard-power/storage failure recovery, full archive restoration and image/state
  upgrade rollback; current same-version object restore is only one subset.
- Duplicate-track import/deletion, stock GPX planned-speed omission, layer
  visibility/list reset after restart, and the unexplained full chart-rebuild exit.
- Unindexed ENC bases, four RNC datum warnings, and owner-led chart coverage/
  preferences. Existing integrity checks do not establish chart accuracy/currentness.
- iPhone/other monitors and broader clients only as selected by the owner;
  informal iPad acceptance and current Mac results stand.
- Isolated synthetic/replay navigation inputs after the software gate; actual
  navigation feeds, USB/boat integration and physical outputs remain last.

### Saved application progress

The [ENC sounding repair](testing/2026-12-05-enc-soundings.md) restored detailed
chart quilting after removing an accidentally registered cache directory. Follow
up the unexpected app exit during full index rebuild before treating bulk import
as accepted. The subsequent [shared ENC library](testing/2026-12-05-enc-library.md)
consolidation and normal chart scan passed: six catalogs use one destination,
complete files and all previously indexed IDs are retained. The subsequent
[default-folder correction](testing/2026-12-05-enc-defaults.md) now makes NOAA
ENC additions use Shared automatically and consolidates Region 4. At that earlier
checkpoint there were 1,532 unique sets and 1,496 indexed IDs. The final inventory
is 12 catalogs, 3,481 unique stored bases and 3,413 indexed ENC paths; 68 stored
bases remain unindexed for later investigation. The final downloader recheck
confirmed the same paths/override, no duplicate IDs or nested region folders, and
a correct proposed Shared destination for new Region 8. Preserve
different-scale geographic overlap; regenerate/review the private source-list
override on OpenCPN upgrades so new upstream catalog definitions are not hidden.

The owner's [legacy RNC extraction](testing/2026-12-05-rnc-extraction.md) now passes:
3,146 files verified, 2,106 raster charts indexed and a representative raster
display checked. Twenty-eight other KAPs are non-georeferenced reference pages.
Four indexed charts log datum warnings; review those before relying on them.
Whole-library edition/coverage/accuracy acceptance remains open; this does not
establish Elk/Torch Lake coverage. See the
[file workflow](opencpn-file-management.md#legacy-noaa-raster-chart-library).
Saved ENC only / Raster only groups allow switching with chart-focused 1/2/0
(ENC/raster/all); the menu and both renderings pass. ENC only was left selected.

Normal outbound internet is now explicitly required behind the owner's firewall.
The [Chart Downloader correction](testing/2026-12-05-chart-download.md) passes on
the actual NOAA Lake Michigan catalog. Keep `online-20261205` selected; offline
usability remains a WAN-loss test, not a standing network restriction.

**qtVlm is on hold, and OpenCPN work is now paused.** The
[follow-up record](testing/2026-12-05-opencpn-followup.md) covers the GPX speed
workaround, focused isolated startup, adaptive display and direct private HTTPS.
The current Mac monitor fills correctly at 2048×1182. The owner confirms the
browser works great on iPad, scales perfectly and the certificate worked fine.
The entry now uses port 7843, one full-password HTTPS login with automatic VNC
handoff and default local scaling. The owner confirms no second prompt; see the
[single-login record](testing/2026-12-05-single-login.md). The informal browser
trial is accepted; the full mobile matrix is deferred. Other
physical monitor sizes can be checked when used.

Direct native TLS is implemented and owner-confirmed, restricted to the requested
192.168/16 source range. Full-password/certificate/filtering/resize tests pass;
see [native access evidence](testing/2026-12-05-direct-vnc.md). A later browser
pan/zoom regression was traced to secondary capture and repaired with the primary
stream. The owner confirms “Smooth again”; [performance/authentication evidence](testing/2026-12-05-browser-performance.md)
is recorded. Recovery/soak of that revised web helper remains open; the previous
clean reboot predates it. Internal-CA migration remains available later.

The persistent OpenCPN desktop shortcut is installed. Restarting the desktop
container after manual app close relaunched it and returned health in 11.7 seconds.
A later missing-window report was resolved by selecting workspace 1 and restoring
the minimized taskbar entry, with no restart. See [desktop operation](mac-vnc.md#desktop-quick-launch).
A later [clean host reboot](testing/2026-12-05-recovery-and-files.md) passed with
SSH back in 25.1 seconds and verified HTTPS in 46.5 seconds. Automatic app startup,
V3D and saved routes/charts passed; power interruption, full archive restore and
soak remain open.

Finder exchange and same-version object-database restoration in a disposable
offline container now pass, including recovery after test-mark deletion. Temporary
and persistent layer operations were exercised; visibility/list settings reset on
restart. See the [file/restore record](testing/2026-12-05-files-transfer.md).
Full archive restore and image/state upgrade rollback remain open. Reimporting
an existing track produced duplicate UI entries; deleting
one removed the stored track. The test track was restored and restart-verified,
but this workflow remains DEGRADED. Avoid duplicate track import/deletion with
owner data. See the [file guide](opencpn-file-management.md).

Chart coverage and boat preferences are owner-handled. Further access/VPN checks
are deferred to the owner. Full-site WAN loss remains separate. Bench root, native,
HTTPS and backend certificates now last through December 31, 2028; earlier device
trust profiles need replacement. Internal-CA migration remains optional later.
Any plugins/weather/radar work needs a selected workflow; all navigation feeds
and outputs remain disabled.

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
3. The owner confirmed physical recovery access and a clean host reboot now
   passes. Further VPN/access checks are owner-deferred; actual power interruption,
   physical devices and navigation inputs remain untested.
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
   not faster. The five-point `BENCH-OPENCPN-01` edit/save/reopen/export/import
   geometry and app/container persistence checks now pass. Day/dusk/night and
   server wheel events work, and both viewers display matching route properties.
   The owner rates the current Mac workflow 5/5 and reports it working properly.
   Automated Mac viewer clicks were unreliable; the owner explicitly authorized
   direct VNC control for the UI tests. Export omitted planned speed, so the copy
   imported at 6 knots instead of 5; it was corrected and retained hidden. Check
   speed after import; the later explicit-speed helper is a tested workaround.
   Focused isolated startup also passes. See the
   [workflow record](testing/2026-12-05-route-workflow.md) and follow-up above.
   qtVlm 6.0.1 remains downloaded/static-inspected only and is on hold; its packaging terms,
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
| Graphics and devices | V3D verified; current Mac route workflow rated 5/5; broader clients/charts, nighttime readability and sustained headless operation remain open; serial/USB integration is later |
| Charts and data | Sources/licenses, offline coverage, storage/update/backup policy, GPX planned-speed loss and broader route/track exchange |
| Remote access | Direct native TLS and single-login HTTPS selected/tested for the scoped bench; iPhone, further monitors, external VPN paths, observer access and optional RDP remain open |
| Marine feeds | Shared Signal K endpoint/access, application input adapters, AIS source priority and freshness thresholds |
| Operations | Persistent state, app/container startup and clean host reboot verified; consistent archives/object backup saved and checked. Restore/rollback, hard power recovery, resource budgets, retention and soak remain open. Certificates renewed through December 31, 2028 |
| Licensing | Scaffold license and applicable upstream/third-party distribution terms |

The first inventory verified Pi 5/ARM64, Ubuntu 26.04.1, Docker 29.10.1, Compose
5.8.1 and NVMe storage. Software desktop proof is distinct from full host,
application, client and boat acceptance. The dated record preserves failed
startup/network/health-check experiments and their successful focused retests.
