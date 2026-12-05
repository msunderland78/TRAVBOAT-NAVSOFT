# OpenCPN certificate renewal, reboot and object management

Date: 2026-12-05. Owner requested cold-start recovery and file/object management,
confirmed physical recovery access, then requested certificate expiry near
December 31, 2028. Chart coverage and boat preferences remain owner-handled;
further access/VPN checks are deferred to the owner. qtVlm stays on hold.

## Runtime and boundaries

Started from child documentation revision `9cb338c5958cf46e9a6dd6347a06887c2919caad`
and parent `6785cc336db34ca1804ccbbc4ac82259cd33d277`. Selected runtime remains
`direct-vnc-20261205`, OpenCPN 5.14.2 / Ubuntu 24.04 ARM64 / TigerVNC 1.16.2 /
Mesa 25.2.8, with actual V3D 7.1.10.2. Desktop image remains
`sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96`.
Neither container image nor container identity changed. No package rebuild,
graphics-setting change, new listener, navigation feed, replay or output occurred.

The owner-authorized direct VNC script performed UI operations over verified
native TLS, with framebuffer inspection. Native and HTTPS protocols were checked;
the physical Mac login and iPad/iPhone interaction were not repeated in this unit.

## Certificates — PASS for installation and protocol verification

The self-signed bench root and shared native/HTTPS leaf now expire
**2028-12-31 18:11:27 UTC** (13:11:27 EST). The internal localhost TLS certificate
expires **2028-12-31 18:11:56 UTC**. Existing keys, subjects and names were retained;
the issuing private key remains on the Mac. Old certificate material is retained
privately for rollback. The requested lifetime was applied to the root too.

Both live direct endpoints served the renewed leaf with name/chain verification.
The backend's new certificate matches the NGINX trust copy. OpenSSL verified the
renewed chain now and at December 30, 2028. NGINX configuration validation passed.
The served Apple trust profile matches the renewed local artifact, and the Mac's
scoped TigerVNC CA file is updated. Devices holding the original root/profile
still have its January 4, 2027 expiry: replace that public trust profile and enable
trust to use the extended lifetime. Device installation remains owner action.

Authenticated HTTPS, same-first-eight/wrong-tail denial, unauthenticated denial,
non-cacheable handoff, pinned destination, WebSocket/RFB login and default scaling
passed after renewal/reboot. TCP 443 stayed closed; existing private 5901/7843
listeners and their separate source policies remain.

## Controlled host reboot — PASS for this clean restart

Preflight found only the two navigation containers running, no failed host units,
valid durable mounts, enabled startup services and ample NVMe free space. OpenCPN
closed normally, then `navigation.service` stopped for a consistent archive.
The archive includes HOME, charts, exchange, selected release/settings, private
access configuration/certificates/secrets and relevant service units. The transient
IPC socket was omitted as expected. The archive includes secrets and stays private.

The final renewed-certificate archive is mode 0600, 1,817,437 bytes, SHA-256
`19dbdd3319312b37e95847b70b8c550292723740f08cfd5a0886928a2cb86b3b`.
Its independent Mac copy matched. No full archive restore was performed.

After `systemctl reboot`, a new boot ID appeared over keyed SSH in **25.1 seconds**;
verified HTTPS reached its expected authentication gate in **46.5 seconds** from
the request. Systemd reported 29.824 seconds of boot time. Navigation, HTTPS and
credential services started automatically; the native socket was listening and
activated its proxy on connection. Both containers became healthy. OpenCPN and
V3D health passed before a native viewer connected. No manual start was required.

Read-only database comparison preserved every original object row. Chart, index,
exchange and desktop-shortcut hashes matched, database integrity was `ok`, and
data connections remained empty. Only nine window/canvas geometry settings changed
as startup returned to 1600×900 from the prior resized Mac session. OpenCPN was
manually maximized again. This does not promise preservation of maximization
across every display-size change. The legacy Mac SSH tunnel ended at reboot.

This was a clean host reboot, not a power interruption, storage failure, full-site
WAN-loss test, backup restore or soak. No other active workload needed recovery.

## File and object operations — mixed results

| Operation | Result |
| --- | --- |
| Existing routes | Original and hidden import copy retain all five points, links and values; both inactive at 5 knots. |
| Standalone mark | Created `BENCH-FILES-MARK-01` via manager, saved name/position/description, exported and reimported identical GPX. One mark retained and persisted after normal close/reopen. Hidden at completion. |
| Static track | Imported an invented three-point/time GPX, inspected and exported it. Name, description, coordinates/order and times survived export. No recording or input feed was used. |
| Reimport existing track | **DEGRADED:** reimport produced two same-name UI entries. Deleting one removed stored track/points although an entry remained displayed; the apparent remaining track vanished after restart. Cause not established. |
| Recover test track | Restored once from the verified export when no track remained. One track/three points survived another normal close/reopen and was visibly present, hidden, in the manager. |
| Desktop shortcut | Reopened the normally closed app; application/V3D health passed. |
| File transfer | New keyed-SSH helper listed/downloaded/exported files and uploaded the GPX fixture. Hashes matched; no service or directory-permission expansion. Local boundary tests cover overwrite refusal, traversal/symlinks, GPX validation and download-only backups. |
| Final object backup | Manager reported success; `.bkp` integrity passed and every object row matched the final live snapshot, including hidden objects. Restore not tested. |

Final stored set: 2 routes, 10 linked route points plus 1 standalone mark, 1 track
with 3 points. Both original route tables/links and every original route-point row
are unchanged. The only restored-track row change was its visibility field.

Final object backup `BENCH-OBJECTS-2026-12-05-final.bkp` has SHA-256
`25013ff0e7b5e201353c0d1062e880bdce405d927f490b862fea1bf56e1e314b`.
The earlier non-final backup has no track and is retained as failure evidence.
The [operator guide](../opencpn-file-management.md) gives transfer/backup steps
and the duplicate-track workaround. No upstream fix is claimed.

## Evidence and remaining work

Private raw evidence is under `local/validation/2026-12-05-recovery-files/`:
preflight, stopped snapshots, archive hashes, certificate inventory/renewal/live
checks, reboot timing, boot/service state, object snapshots, GPX files and UI captures.
Certificate rollback copies and the renewed public profile are under `tls-2028/`.
Mac archives/object backups are under `backups/opencpn/2026-12-05/`; host backup
selectors are in the private evidence. None of these artifacts belongs in Git.

Next useful work is a disposable backup restore/rollback drill and investigation
of repeated track import. Layer operations and broader file workflows remain
untested. Clean reboot evidence closes that subset of Steps 03/09/10; it does not
close the full recovery, client, offline, qtVlm, soak or boat acceptance gates.

Repository checks passed in both projects: child scaffold/links/exclusions, five
exchange-helper tests and shell syntax; parent scaffold and three credential-helper
tests. Diff whitespace checks passed. These checks are separate from the actual
Pi/UI evidence above.
