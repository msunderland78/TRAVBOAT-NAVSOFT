# Finder exchange and isolated object recovery — 2026-12-05

The owner requested file/object management, chose a Mac Finder share, and approved
the existing BOATPI5 username/password with `192.168.0.0/16` access. qtVlm stays
deferred and all inputs/replay/outputs stay off. This continues Steps 10–11 and
the [earlier object tests](2026-12-05-recovery-and-files.md).

## Finder transfer — PASS for the tested Mac

Parent [ADR 0008](../../../../docs/decisions/0008-navigation-exchange-smb.md) installs
an exchange-only Samba service from signed Ubuntu ARM64 packages at
`2:4.23.6+dfsg-1ubuntu2.4`. Only private IPv4 TCP 445 is added. SMB3 encryption and
signing are required; guest, old protocols, NetBIOS, printers and symlink traversal
are disabled. Existing browser/native services and the desktop image are preserved.

The Mac mounted the share using an in-memory password prompt, without saving the
credential, and negotiated SMB 3.1.1/AES-128-GCM with signing/encryption required.
Finder visibly listed existing route/mark/track GPX and `.bkp` files. Downloading
the full object backup through SMB matched the independent keyed-SSH copy.
Mac uploads, a nested directory and rename matched host hashes; files were 0600
UID/GID 1000 and directories 0700. Fixtures transferred by SMB loaded in the
isolated OpenCPN session. Server-side encrypted put/rename/get/delete also passed.

Negative checks rejected the same-first-eight/wrong-tail password, guest login,
pre-SMB3 negotiation, symlink escape and a disallowed loopback source. The Mac
was the permitted remote source. This is not a claim that every routed client
or VPN path was tried. Finder allows ordinary overwrites and deletions; the CLI
helper's validation/overwrite refusal does not apply to SMB.

## Object backup and recovery — PASS for this same-version database

A fresh manager backup, `BENCH-OBJECTS-2026-12-05-before-files.bkp`, has SHA-256
`25013ff0e7b5e201353c0d1062e880bdce405d927f490b862fea1bf56e1e314b`.
SQLite integrity and every table row match the saved live state. Both keyed SSH
and Mac SMB downloads matched. Independent copies remain in ignored
`backups/opencpn/2026-12-05/` and private evidence.

The disposable container used the exact live desktop image
`sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96`,
separate HOME/access/exchange directories, no network or published ports, the
same scoped render node/group, and read-only chart/credential mounts. Its object
database came from the backup; preferences/chart index were copied separately.
Health/V3D passed in 6.77 seconds. Actual UI showed both routes, the hidden mark
and track; all database rows matched after startup.

In that clone only, the standalone test mark was deleted through the manager,
then a normal app restart confirmed ten route points remained instead of eleven.
The independently saved Mac `.bkp` was uploaded back through SMB. With the clone
app stopped, its current profile was retained for undo and the backup installed
as `navobj.db`. Health returned in 2.35 seconds after app launch; all rows matched
the original backup again and the recovered mark was visibly present.
The first profile-copy attempt caught the transient IPC socket; excluding
`opencpn-ipc` corrected that copy before database replacement.

This tests object restoration and reversal of an object deletion. It does not
test a complete host archive, an application-version migration or image/state
upgrade rollback. The live database was never replaced or edited by this drill.

## Layers — tested with limitations

- Temporary and persistent one-mark GPX layers loaded from the transferred files.
  `List contents` added/removed the persistent mark in the Marks tab; properties
  correctly identified the layer object as non-editable.
- Show-on-chart controls changed the manager's visibility state. On normal app
  restart, temporary layers disappeared and the persistent layer reloaded from
  `.opencpn/layers/BENCH-SMB-PERSIST-03.gpx`.
- The persistent layer had been hidden but reloaded visible; its list-contents
  setting also returned off. Recheck visibility/list state after restart rather
  than relying on the preceding session's selections.
- Deleting the persistent layer removed the internal GPX copy, while the source
  GPX in the clone exchange directory survived. Layer files are separate from
  the navigation-object database backup.
- An initial generated fixture used prefixed GPX element names (`ns0:gpx`, etc.)
  and imported as a zero-item layer. Preserving OpenCPN's original default GPX
  namespace loaded correctly. Check item counts on externally generated GPX;
  parsing as XML alone does not prove OpenCPN accepted its contents.

No new layers or duplicate tracks were imported into the live profile. The
previous duplicate-track import/deletion issue remains unresolved; this turn
did not repeat that risky workflow on owner data or patch OpenCPN.

## Evidence and remaining gates

Private scripts, screenshots, hashes, package/service evidence and snapshots are
under `local/validation/2026-12-05-files-transfer/`. The isolated clone's stopped
profiles remain under the private host `config/object-drill-20261205/` for audit;
its container/access socket/tunnel are removed at closeout. The share remains
enabled and available in Finder; its protected installation backup is separate
from object-only `.bkp` files. See the [operator guide](../opencpn-file-management.md).

The owner corrected the brief later performance concern to **“both are smooth
again.”** No performance settings changed in this work. Full archive restore,
upgrade rollback, host reboot with the new SMB/current browser services, storage
faults, hard power recovery, broader clients and soak remain open. No unattended
soak or boat-input acceptance is implied.

Closeout: SMB stop/start and a fresh Mac encrypted reconnect passed while live
OpenCPN/V3D stayed healthy. All live object rows, settings, charts/indexes, original
exchange files and the desktop shortcut matched the pre-work snapshot. Both live
containers were healthy and the desktop container ID/image/start time/PID were
unchanged. Only hash-verified disposable transfer fixtures were removed; Finder
was reopened showing the ten retained exports/backups.

The stopped SMB configuration/passdb archive was copied off the Pi to protected
`backups/opencpn/2026-12-05/navigation-smb-installed.tar.gz`, mode 0600, 8,602 bytes,
SHA-256 `7410d45ab2f3947dfca69b6dd61bc90d4ca7ddc3417c3b5fe00bcd1b0908851f`.
It contains authentication hashes and must stay out of the share and Git.
Rendered parent templates exactly match deployed config/unit. `testparm` and
systemd unit validation pass. Both repository checks pass; the five existing
browser-bridge tests skip on the Mac without their optional dependency, while
the five exchange-helper and four parent tests run successfully. No browser code
changed in this unit. Documentation links/exclusions and diff whitespace pass.
