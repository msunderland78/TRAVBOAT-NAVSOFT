# Navigation session handoff

## OpenCPN stopping point — 2026-12-05

The owner requested a documented stopping point. OpenCPN work is paused; leave
the working bench available and wait for the next owner-selected task. qtVlm is
still on hold, downloaded/static-inspected only. No unattended burn-in or further
testing has started. This is a usable bench checkpoint, not full software or
boat acceptance. Earlier checkpoints below are historical where superseded here.

The closeout made documentation changes only. A fresh read-only check found both
containers healthy with zero restart counts and the same IDs/start times.
`navigation.service`, `navigation-web.service`, `navigation-credentials.service`,
`navigation-vnc.socket` and `navigation-smb.service` are active/enabled. Graphics
settings remain OpenGL/expert/smooth pan enabled and accelerated panning disabled;
navigation connections are empty and the object database integrity check passes.

| Final item | Saved state |
| --- | --- |
| Selected runtime | `online-20261205`, `deployment/compose/navigation-online.yaml`, existing private `config/opencpn-fast-web.env`; normal outbound internet |
| Desktop image | `sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96` |
| Web image | `sha256:6d2d46a8bb78ffe47cf8fa2f1009f99e5ebaec98633cada2aa0d4a7b23a21dc2` |
| Access | Direct verified native TLS 5901, single-login HTTPS 7843 with default local scaling, encrypted Finder share 445; no Mac tunnel required |
| Certificates | Bench root/direct certificates expire December 31, 2028 at 18:11:27 UTC; internal backend 29 seconds later; older device profiles need replacement |
| ENC downloads | All 12 catalogs use `/home/ubuntu/Charts/ENC/Shared`; 3,481 unique stored base charts, no duplicate IDs or nested region folders; 3,413 indexed paths |
| RNC library | 3,146 files verified in `/exchange/Charts/NOAA-RNC/Charts/NOAA_RNC`; 2,106 raster charts indexed; original ZIP/manifest retained in Archives |
| Chart selection | Saved `ENC only` active group 1; `Raster only` group 2; right-click Chart Groups or keys 1/2/0 for ENC/raster/all |
| Data boundary | Static chart/object bench only; navigation feeds, replay and physical outputs disabled |

The final downloader recheck found the complete saved downloader section identical
to the pre-chart-group backup and the source override unchanged. All 66 targeted
ENC definitions still specify Shared. The actual existing Lake Michigan Edit
dialog and prospective Region 8 Add dialog show Shared with no suffix. No catalog
was added or downloaded by that recheck. Some Local path labels append the
catalog XML filename; this does not change the installation directory. Details
and evidence are in the [defaults record](testing/2026-12-05-enc-defaults.md#final-downloader-recheck).

Deferred work is in the [roadmap](roadmap.md#current-owner-priority): burn-in,
full-site WAN loss, final-service cold-start recovery, hard-power/storage faults,
full archive/upgrade rollback, broader selected clients, and eventually isolated
then actual navigation data. Recorded application issues remain: duplicate-track
import/deletion, GPX speed omission (helper available), layer visibility reset,
full-index-rebuild exit, 68 currently unindexed ENC bases and four RNC datum
warnings. Twenty-eight other KAPs are non-georeferenced reference pages, not
extraction failures. Coverage/preferences remain owner-led. None blocks stopping
work now; do not silently mark these gates passed.

Private closeout state is `local/validation/2026-12-05-closeout/state.txt`.
New screenshots and downloader inspection are in
`local/validation/2026-12-05-downloader-recheck/`. Earlier detailed test records,
protected backups, chart archives and access files retain their documented paths.
The preboot full archive predates later web/SMB/network/chart work; it is not a
complete backup of this final installation. This closeout created no new full
archive and performed no restart, recovery or soak test.

Closeout repository checks passed: child `make check` (five exchange tests pass,
five browser bridge tests skipped by dependency guards), parent `make check`
(four tests pass), and both whitespace checks. These documentation checks do not
extend the recorded application/client acceptance scope.

## Current chart-group checkpoint

The owner wants rasters only occasionally. Added persistent **ENC only** and
**Raster only** groups using the application's Chart Groups settings. They
include the Shared ENC root and extracted RNC Charts root respectively. The
chart right-click menu provides both plus **All Active Charts**. Actual shortcuts
**1 = ENC only**, **2 = Raster only**, **0 = All Active Charts** passed; both
chart types rendered at the owner's current Traverse City view. Left **ENC only**
selected. No charts were removed, rescanned or moved; index hash, navigation
objects, original bench charts and container identity/start time match before.
Health and disabled inputs remain intact. No restart was performed.

Private evidence is `local/validation/2026-12-05-chart-groups/`; protected host
profile/index backup is `config/chart-groups-before-20261205/`. See
[switching instructions](opencpn-file-management.md#switch-between-enc-and-raster).
The raster-selected Florida view in the prior checkpoint is historical.

## Current RNC extraction checkpoint

The owner copied `NOAA_RNC.zip` into the Finder Archives folder; Mac expansion had
failed. The ZIP is valid on BOATPI5. Extracted as UID/GID 1000 into a temporary
directory outside chart scan roots, checked every member CRC and reread every
file for SHA-256 verification, then published to
`/exchange/Charts/NOAA-RNC/Charts/NOAA_RNC`. All 3,146 files passed. The original
6,117,563,772-byte ZIP and a full extraction manifest remain under Archives;
expanded files total 6,117,178,438 bytes. Approximately 447 GB remained free.

Normal chart scan indexed 2,106 raster charts. The other 28 KAP members are
cover/index/notes/profile pages with no georeferencing, all retained. Four indexed
charts logged unsupported/unknown datum warnings; IDs are in the
[extraction record](testing/2026-12-05-rnc-extraction.md). Actual raster display
passed after selecting a blue chart-bar entry. Current display is the Florida
Atlantic coast raster quilt near 1:442,000; click an available green chart-bar
entry to return to ENC. No claim is made for whole-library positional accuracy,
freshness or Elk/Torch Lake coverage. Mac expansion's cause is undiagnosed.

Finder sees all extracted files; three representative SMB reads match the Pi's
hashes. All 3,413 ENC paths indexed before this operation remain. The owner added
more ENCs between earlier checkpoints and this task, so earlier library counts
are historical. Objects/original bench chart hashes, container identity/start,
graphics and disabled inputs are retained; health passes. No restart/rebuild,
package, image, mount, service or parent access-policy change occurred.

Evidence is `local/validation/2026-12-05-rnc-extraction/`, with a copied manifest.
Host rollback profile/index/object backup is `config/rnc-extraction-before-20261205/`.
The [operator guide](opencpn-file-management.md#legacy-noaa-raster-chart-library)
has Finder and application paths. qtVlm stays deferred. Earlier pending RNC
references below are historical where superseded by this checkpoint.

## Current ENC catalog defaults checkpoint

The owner found that selecting Shared in Add Catalog still appended
`US_REGION03`. Region 4 had consequently downloaded into `Shared/US_REGION04`,
with 451 cells: 348 complete identical duplicates and 103 new cells. This is now
corrected. Seven configured catalogs point directly at Shared; it contains 1,532
unique complete cell sets and no active duplicate IDs. Normal chart scan passes;
all 1,496 previously indexed IDs remain and no nested Region 4 paths remain in
the index. Thirty-six stored base files were already unindexed before this merge
and are retained for follow-up. Original routes/marks/tracks and bench charts match.

Installed the plugin's per-user source-list override at
`~/.opencpn/chartdldr_pi-chart_sources.xml`, generated from this image's packaged
source list. Its 65 NOAA ENC choices and standard USACE ENC now propose Shared
directly. Actual Region 3 and Maine dialogs confirm this without selecting a
different directory; 31 unrelated/provider/overlay definitions are unchanged.
This is persistent HOME data, with no package/image/service replacement.
Regenerate/review the override on an OpenCPN/source-list upgrade using
`scripts/shared-enc-catalogs.py`; the complete override otherwise shadows new
packaged catalog definitions. Do not restore the earlier suffix workaround.

Host rollback is `config/enc-defaults-before-20261205/`, including the original
Region 4 folder and settings/index/status manifests. Private evidence is
`local/validation/2026-12-05-region4/`. See the
[defaults/migration record](testing/2026-12-05-enc-defaults.md). The owner enabled
the top menu bar; `ShowMenuBar=1` is retained. Graphics, disabled inputs and
container identity/start time remain unchanged; the desktop is healthy. Region 3
and Maine were inspected as prospective catalogs, not added/bulk-downloaded by
the agent. RNC receipt/extraction and qtVlm remain pending/deferred as before.
Earlier checkpoints below are historical where superseded here.

## Current shared ENC library checkpoint

The owner authorized consolidating all downloads into one folder. All six existing
catalogs (Lake Michigan, Michigan, Virginia, Maryland, USACE inland and Great Lakes)
now use `/home/ubuntu/Charts/ENC/Shared`. There are 1,429 unique complete cell sets,
including 1,320 NOAA and 109 USACE cells. All repeated cell directories were
byte-identical, including updates/companions. Original catalog/status files were
preserved and per-cell update metadata merged; every catalog shows zero new/updated
charts against its retained catalog. No bulk redownload was needed.

Old catalog folders and the Great Lakes charts mistakenly downloaded into
`.opencpn` were moved into protected host `config/enc-library-before-20261205/`.
The four original read-only bench charts are untouched but no longer separately
registered. Chart Files now contains only Shared and the prepared RNC Charts
folder. Normal Scan Charts and Update Database completed without an app exit.
The index contains 1,398 unique charts, including all 1,087 previously indexed
IDs plus 311 newly available IDs. Thirty-one retained base files fail initialization
and were also absent from the old index; investigate separately, without claiming
all stored charts render. Detailed Traverse City soundings remain visible.
A normal close/reopen retained the shared paths/index and detailed display.
Objects and original chart hashes match; graphics/inputs and both container
identities/start times are unchanged, and both containers are healthy.

Raw evidence is `local/validation/2026-12-05-enc-library/`; see the
[consolidation record](testing/2026-12-05-enc-library.md) and
[operator instructions](opencpn-file-management.md#enc-chart-selection-and-overlapping-catalogs).
The later default-folder override above supersedes the initial manual folder
selection advice. The RNC download/import remains pending.
Earlier checkpoints below describe historical state where superseded here.

## Current ENC display checkpoint

The owner reported missing dense soundings at Traverse City. An incorrectly
registered `/home/ubuntu/.opencpn` chart folder exposed generated SENC files as
chart sources and interfered with the quilt. Removed that registration and
rebuilt the index; cache/source files were retained. The app exited during the
rebuild, so the corrected folder list and enabled quilting were saved while it
was stopped, then Normal start recovered it. The index has no cache-source paths.
Soundings/pier detail are restored and the 1:12,000 harbor ENC automatically
joins the quilt on zoom. Current view is Traverse City at approximately 1:9,000.
Objects/original chart hashes match, container identity is unchanged, health
passes, and inputs remain off. Rebuild-exit cause remains unresolved.

The owner asked about duplicate downloads: Michigan and Lake Michigan folders
contain 150 identical overlapping base-chart IDs. Both folders also contain
unique coverage. The subsequent shared-library consolidation is recorded above.
Do not delete distinct charts merely because geographic coverage overlaps.
See the [repair/inventory record](testing/2026-12-05-enc-soundings.md).
The RNC archive below is still pending.

## Current legacy RNC staging checkpoint

The owner is downloading an approximately 5.7 GB legacy NOAA RNC collection.
Prepared `Charts/NOAA-RNC/Archives` and `Charts/NOAA-RNC/Charts` in the existing
Finder exchange share, with desktop UID/GID 1000 and mode 0700. Only
`/exchange/Charts/NOAA-RNC/Charts` is registered in OpenCPN's Chart Files list.
See the [file guide](opencpn-file-management.md#legacy-noaa-raster-chart-library).
This is persistent local NVMe storage through the existing `/exchange` mount;
no service, image, mount or access-policy change was needed. This RNC library is
intentionally Finder-writable; original ENC libraries/profiles remain private.

Approximately 462 GB was free. A small Mac SMB upload matched its host/container
hash and was removed. Raw evidence is `local/validation/2026-12-05-rnc-staging/`;
prechange settings are in host `config/rnc-staging-before-20261205/`.
The owner's download is still in progress: no RNC archive has been transferred,
extracted, indexed or visually validated. Next: receive the completed archive,
inspect its format/paths/expanded size, extract without overwriting existing data,
scan the registered folder and check actual chart coverage/edition/rendering.
No additional Elk/Torch Lake coverage is established. qtVlm remains on hold.

## Current internet and Chart Downloader checkpoint

The owner explicitly wants normal internet access; BOATPI5 is behind the owner's
firewall. The former internal-only desktop network caused the NOAA catalog error
(`Couldn't resolve host name`, no default route). It is corrected with a normal
outbound Docker bridge on the desktop. No proxy/allowlist/outbound blocking was
added. Keep the internal display bridge and existing inbound login/TLS policies.

Selected release is now **`online-20261205`**, profile
**`deployment/compose/navigation-online.yaml`**, using the existing private
`config/opencpn-fast-web.env`. Desktop and web image IDs below are unchanged.
The bridge was attached live; container IDs/start times/PIDs and app stayed intact.
Parent boot selector is updated; no host reboot/recreate was needed or tested.

The actual Chart Downloader update now displays **195 Lake Michigan charts**.
The catalog resides in persistent `~/Charts/ENC/US_REGION13`; Apply saved this
chart directory. Bulk chart downloads and coverage selection remain owner work.
Routes/marks/tracks, original charts/exchange files and disabled feeds were retained.
Both containers/access services and browser handoff checks pass. See
[the download record](testing/2026-12-05-chart-download.md) for checks, sources,
limits and rollback. Private evidence is `local/validation/2026-12-05-chart-download/`;
host rollback is `config/online-before-20261205/`.

Do not put the desktop back into internet isolation during routine maintenance.
Offline navigation is still a WAN-loss behavior to test, not a standing download
block. Earlier `fast-web-20261205` selection references below are historical;
its images/settings remain the basis of the current online profile.

## Current Finder and object-recovery checkpoint

The owner selected Finder sharing and approved the existing BOATPI5 login with
`192.168.0.0/16` access. Parent `navigation-smb.service` now exports only
`OpenCPN-Exchange` on private TCP 445, requiring SMB3 encryption/signing. Finder
shows the existing files; actual Mac SMB 3.1.1 transfers, hashes, ownership,
full-password checks and source filtering pass. Exact connection details are in
ignored `local/OPENCPN-ACCESS.md`; see [the file guide](opencpn-file-management.md)
and [parent service operations](../../../docs/operations/navigation-smb.md).
The share remains local storage inside OpenCPN as `/exchange`; it is independent
of desktop startup. No password was saved in Mac Keychain.

A fresh complete object backup was saved and independently copied to the Mac.
Restoration into a separate offline container using the exact current desktop
image passed, including visible routes/mark/track and every database row. After
deleting the clone's test mark and restarting, restoration from the Mac backup
recovered it and all original rows. This closes the same-version object-database
restore subset, not full-host archive recovery or upgrade rollback.

Temporary/persistent layer creation, list contents, read-only properties, restart
and deletion were exercised only in the clone. Temporary layers disappeared;
persistent GPX reloaded, but hidden/list selections reset. Recheck layer controls
after restart and keep source GPX separately from `.bkp`. A prefixed-namespace
generated fixture loaded zero items; preserving the default GPX namespace worked.
The earlier duplicate-track issue remains open; avoid reimporting loaded tracks.

The clone container/socket/tunnel are removed; stopped profiles remain in private
host `config/object-drill-20261205/` for audit. Raw evidence is
`local/validation/2026-12-05-files-transfer/`. The complete object backup remains
`backups/opencpn/2026-12-05/BENCH-OBJECTS-2026-12-05-before-files.bkp` and has the
same verified hash as `-final.bkp`. A separate protected SMB installation backup
is indexed by the test record; the earlier preboot archive predates this service.
Live desktop identity/settings/objects and charts were preserved. SMB service
stop/start and Mac reconnect passed while OpenCPN stayed healthy.

The owner clarified **“both are smooth again”** after the brief later native-VNC
concern. No performance configuration changed. Read the
[file/restore record](testing/2026-12-05-files-transfer.md). Next recovery work is
full archive/image-state rollback, storage failure handling and revised-service
boot/soak; qtVlm remains on hold and all marine inputs/replay/outputs remain off.
Earlier checkpoints below are historical where superseded here.

## Current browser performance checkpoint

The owner reported slow pan/zoom in Firefox and Chrome while native VNC stayed
smooth. Secondary X-display capture was the bottleneck. Browser now consumes the
primary framebuffer through a private verified-TLS adapter; the owner confirms
**“Smooth again.”** Actual Chrome auto-connected without a second prompt.

Selected release: `fast-web-20261205`, profile `navigation-fast-web.yaml`, private
`config/opencpn-fast-web.env`. Web image is
`sha256:6d2d46a8bb78ffe47cf8fa2f1009f99e5ebaec98633cada2aa0d4a7b23a21dc2`.
Desktop remains `sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96`
from the direct-native layer; container/start time/app PID were unchanged. Only
web was recreated (healthy in 7.0 seconds). Parent credential helper now uses
`NAV_BROWSER_AUTH=plain` and returns the full username/password in memory.

Live measurements: browser 30.45 / native 31.85 region updates per second, versus
19.59 / 28.26 before. These are RFB delivery samples, not browser-rendered FPS.
TLS/full-password/pinning/isolation checks pass. No listeners, filters, graphics
settings, certificates or route objects changed. Local browser scaling remains
default; an explicit remote-resize selection now reaches the primary server, so
keep one resizing controller. Legacy native SSH uses the old secondary server;
the localhost browser uses the new helper and needs manual full credentials.

Read [ADR 0002](decisions/0002-browser-primary-framebuffer.md) and the
[test/rollback record](testing/2026-12-05-browser-performance.md). Raw evidence is
`local/validation/2026-12-05-browser-performance/`; host rollback files are in
`config/fast-web-before-20261205/`. Final deployed code hashes match source.
Private comparison processes/socket/tunnel are stopped. The earlier clean host
reboot predates this web profile; revised-helper recovery and soak remain open.
Continue file/restore work next. Earlier checkpoints below are historical where
superseded by this section.

Updated: 2026-12-05. Certificates extended through December 31, 2028; clean
host reboot passed; file/object workflow recorded, including a track-import issue.

## Recovery and files checkpoint

The owner chose cold-start recovery and file/object management next, confirmed
physical access to recover the Pi, and requested longer certificate validity.
Chart coverage and boat preferences are owner-handled; further access/VPN checks
are deferred to the owner. qtVlm remains on hold and all feeds/replay/outputs off.

The self-signed bench root and live native/HTTPS leaf expire **2028-12-31
18:11:27 UTC**; internal backend TLS expires 29 seconds later. Existing keys/names
are preserved, issuing key stays on the Mac, and scoped Mac CA is updated. Served
leaf/profile and HTTPS handoff verification passed. Earlier device profiles still
have the original January 4, 2027 expiry; the owner needs to install/trust the
replacement public profile for the extended lifetime. No new device trial was run.

After a stopped backup and controlled reboot, SSH returned in **25.1 seconds**
and verified HTTPS in **46.5 seconds**. OpenCPN/V3D and both containers recovered
automatically before a native viewer connected. Original objects, charts, indexes
and shortcut were retained. Only window/canvas geometry changed; OpenCPN was
maximized again at startup size 1600×900. The prior Mac SSH tunnel ended. Runtime
release/images and container identities are unchanged. No hard power cut occurred.

Manager tests added hidden `BENCH-FILES-MARK-01` and an invented three-point
`BENCH-FILES-TRACK-01`. Mark round trip/persistence and track export passed.
**Repeated track import is DEGRADED:** importing an existing track produced two
UI entries; deleting one removed the stored track despite an entry still visible.
It vanished on app restart. Restoring the exported GPX once recovered the track;
a subsequent close/reopen and final backup verified one track/three points.
Original routes and all original route points/links remain unchanged. Avoid
reimporting/deleting apparent duplicates with owner data; cause is unresolved.

Use [the file guide](opencpn-file-management.md) and `scripts/nav-exchange.py` for
keyed-SSH GPX upload/download and `.bkp` download. Private configuration is
`local/navigation-exchange.json`. Final object backup is
`backups/opencpn/2026-12-05/BENCH-OBJECTS-2026-12-05-final.bkp`; it includes both
routes, the mark and track, and all rows match the live database. The earlier
non-final `.bkp` has no track and is failure evidence. Full preboot archive with
renewed certs is `backups/opencpn/2026-12-05/opencpn-before-reboot-cert2028.tar.gz`,
independently copied/hash-verified, mode 0600 and containing secrets. It predates
the new mark/track, which are covered by the final object backup and GPX exports.

Read [the test record](testing/2026-12-05-recovery-and-files.md) for results/limits.
Raw evidence and rollback material are in ignored
`local/validation/2026-12-05-recovery-files/`. Next: disposable backup restore/rollback
and investigation of duplicate track import; layer operations remain untested.
Clean reboot is proven, but hard power recovery, full-site WAN loss, restore and
soak remain open. Earlier sections below are historical where superseded.

## Current operator checkpoint

Use the [README access instructions](../README.md#open-opencpn): direct native TLS
5901 or private HTTPS 7843, both without SSH and sharing the same desktop. Exact
addresses/usernames are in ignored `local/navigation-test-access.env` and the
password-free quick reference `local/OPENCPN-ACCESS.md`. Do not default back to
localhost/tunnel instructions. The current Mac monitor and informal iPad browser
use are accepted; iPhone and other monitors remain unconfirmed. qtVlm is on hold.

At approximately 17:51 UTC, the owner reported the desktop was doing nothing.
Inspection found OpenCPN PID 71 still running, its window Iconic on workspace 1,
and current workspace 3. The direct VNC script selected workspace 1 and clicked
its taskbar button; the chart visibly returned. No app restart, container restart
or settings change occurred. The desktop shortcut intentionally does nothing
while OpenCPN runs, so use the taskbar to restore it. Private inspection evidence:
`local/validation/2026-12-05-direct-vnc/minimized-window.txt`.

This documentation reconciliation changed no runtime, service, credential or
network settings and ran no new application acceptance campaign. Dated records
below retain the earlier checkpoints; the top/current sections take precedence.
Documentation checks passed (`make check`, local links/exclusions/shell syntax
and `git diff --check`); the private access reference is ignored and mode 0600.

## Direct native TLS checkpoint

The owner-requested **OpenCPN desktop icon** is now installed in persistent
`~/Desktop/OpenCPN.desktop` (mode 0700, desktop UID/GID). It uses the existing
bench startup script when the application is closed and avoids starting a second
instance. Syntax and visible icon/name were verified; application health still
passes. No image rebuild or restart was needed. See [Mac access](mac-vnc.md).

Follow-up at 17:40 UTC: the owner manually closed OpenCPN, then requested a
desktop-container restart. Before restart, the container was running/unhealthy
and OpenCPN was absent. Restarting only that same container relaunched OpenCPN
and returned it to healthy in 11.7 seconds, with its managed window and V3D
verified. The image/container ID stayed unchanged; the web container was not
restarted. Access services remained active. This is a container restart test,
not a host reboot or crash-recovery test. Evidence is
`local/validation/2026-12-05-direct-vnc/restart-after-manual-close.txt`.

Native TigerVNC now connects directly without SSH, restricted to
`192.168.0.0/16` on private TCP 5901. X509Plain verifies the certificate and checks
the full owner-selected BOATPI5 username/password. The owner confirms **“Opens
and fills the window.”** The actual Mac viewer shows the chart at 2048×1182.
The saved Mac default selects this entry, the scoped bench CA and remote resizing;
no password is stored in that profile. See [direct access](direct-vnc.md) and
[deployment evidence](testing/2026-12-05-direct-vnc.md).

Selected desktop image is now
`sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96`,
release `direct-vnc-20261205`, using `navigation-direct-vnc.yaml`. It adds only
Noble ARM64 `libpam-pwdfile=1.0-1build1` and launcher/health/PAM changes to the
previous display image. The primary Xtigervnc serves native TLS through a private
Unix socket; the existing x0vncserver shares that display for the internal browser
and legacy SSH endpoint. The browser/SSH bridge does not resize; use the direct
native viewer for resizing and browser local scaling. Graphics/application
packages/settings, device permissions and the web image are preserved.

Parent `navigation-vnc.socket` is active/enabled with a socket-activated
unprivileged proxy. TLS identity, full-password positive/negative tests, actual
CIDR allow/deny, arbitrary resizing, browser single-login/framebuffer and route/
chart persistence pass. The owner-confirmed iPad workflow remains accepted;
physical iPad/iPhone use was not repeated in this change. Existing web/helper
services are active. All marine feeds/replay/outputs remain disabled.

Raw evidence, source hashes and the previous Mac default are under ignored
`local/validation/2026-12-05-direct-vnc/`. Current endpoints/profile are indexed
by `local/navigation-test-access.env`. The host private
`config/direct-vnc-before-20261205/` retains old selectors/settings and a stopped
HOME backup. Initial deployment hit an internal port collision and automatically
rolled back; isolated diagnosis and `-rfbport -1` corrected it before successful
selection. The successful startup took 16.7 seconds. Temporary test tunnels are
stopped; the original user tunnel remains available as a legacy fallback.
Do not redeploy merely because later documentation commits differ from the
release name. Host reboot, restore, soak, wider monitors and internal-CA renewal
remain open. qtVlm stays on hold.


## Earlier OpenCPN browser/display checkpoint

The owner has put qtVlm on hold. Continue OpenCPN, adaptive monitor sizing and
informal iPad/iPhone browser use. Do not require the full mobile usability matrix
for the requested connection trial. See the
[follow-up record](testing/2026-12-05-opencpn-followup.md) for results and limits.

The GPX speed issue is diagnosed: 5.14.2 omits 5 knots on export and uses the
receiver's configured default on import. The tested
[explicit-speed helper](opencpn-display-and-exchange.md) preserves confirmed speed
in a separate GPX. The temporary verification route was deleted; the original
and hidden import copy remain at 5 knots. Stock re-export can omit speed again.

Focused offline startup passed: both containers had no external default route,
external TCP and DNS failed, and charts/routes survived a 9-second restart.
This does not replace full-site WAN-loss, reboot, restore or soak tests.

The selected display source is now `d3c6cf1db30c4e8bcb6214e709130eb7668f90eb`,
a launcher-only image layer on the existing `a2b1dde...` V3D runtime. Image ID:
`sha256:a051d4d2ac168dbff107a038e6f191804371933df74b284889bcf8050ea514a5`.
Packages, rendering settings, device permissions and the web image are unchanged.
Startup is 1600×900 with remote resizing enabled. Maximizing Mac TigerVNC changed
the desktop to 2048×1182 and removed gray margins on the current monitor. Use
one resizing viewer; mobile/secondary browsers use `resize=scale`.

Parent `navigation-web.service` now provides direct private HTTPS, independent
of the Mac tunnel, using NGINX 1.28.3-2ubuntu1.14 and temporary private certificate
trust. At that checkpoint native VNC remained SSH-only; the direct TLS section above supersedes it. Both services are active/enabled, the distro
NGINX service is masked, and raw VNC is not published. Browser URL and trust
profile URL are in ignored `local/navigation-test-access.env`. Certificate trust
is temporary (30 days); the owner's internal CA can sign later. The owner confirms
the supplied website works great, scales perfectly in the browser and the
certificate worked fine; the owner subsequently identified the successful device
as the iPad. Do not require the deferred full mobile matrix. iPhone use is unconfirmed.

At the owner's request, the private entry now uses port **7843**, with 443 closed.
HTTPS login takes the BOATPI5 username and full `BOATPI5_PASSWORD` from `GLOBAL.env`.
The parent now hands the verified credential to noVNC in memory, supplying the
eight characters used by legacy VNC and removing the second prompt. The owner
confirms OpenCPN opens without a second prompt; the reply did not distinguish
iPad from Firefox. Automatic connection and local scaling are defaults. A new
owner-only Unix helper serves authenticated, non-cacheable mandatory settings;
the VNC destination is pinned so URL overrides cannot redirect the credential.
The legacy SSH endpoint remains available; direct native TLS now checks the full password. See the
[single-login record](testing/2026-12-05-single-login.md).
The owner explicitly authorized this reuse. Both new-password access paths pass,
the old VNC password fails, and HTTPS rejects a wrong tail with the correct first
eight characters. Saved access details are updated privately. The plain `/` or
`/vnc.html` URL defaults to scaling via noVNC `defaults.json`; saved client settings
and URL overrides remain available. No application restart or image change was
needed. The earlier [cleanup record](testing/2026-12-05-access-cleanup.md) preserves
the initial two-prompt checkpoint; the single-login record supersedes that flow.

Private evidence/selectors are indexed in
`local/validation/2026-12-05-opencpn-followup/display-deployment.json`.
Earlier checkpoint descriptions below remain historical where superseded.

## Route workflow checkpoint

The existing key-based SSH tunnel is running again, with TigerVNC and Firefox
connected to the same OpenCPN session. `navigation.service` is active/enabled;
both GPU containers are healthy and the proof service is inactive. Deliberate
application/container restarts were tested; no host restart, package change,
image build or redeployment occurred.

`BENCH-OPENCPN-01` now exists with five waypoints, `BENCH-01` through `BENCH-05`,
on the Grand Traverse Bay charts. After initial GPX creation, the owner explicitly
authorized the existing direct VNC control script. Move, temporary insert/delete,
rename/save/reopen, application GPX export and import-copy geometry checks pass.
The owner subsequently rated the current Mac workflow **5/5**, saying it is
working properly after being asked to try both viewers. Separate per-client
scores were not supplied. Both viewers show matching route properties.

Read-only SQLite checks confirm two routes of five points each in persistent
`~/.opencpn/navobj.db`, no standalone marks and integrity `ok`. The original is
visible; `BENCH-OPENCPN-01-IMPORT` is hidden. Both are inactive at 5 knots.
The actual app export is `/exchange/BENCH-OPENCPN-01-export.gpx`; unlike the
earlier generated fixture, this file came from Route Manager. It omitted planned
speed: import used the 6-knot default. The copy was corrected to 5 in Properties.
**Check planned speed after import; the round trip is not lossless.**

Routes and five chart/index hashes survived normal application and container
restarts; health returned in about 3 and 13 seconds respectively. Changed depth
units and outer window geometry persisted. Internal canvas dimensions changed
after container restart; final maximized frame-position fields also changed on
relaunch. The [workflow record](testing/2026-12-05-route-workflow.md) details these
limits. Day/dusk/night and server wheel handling worked. Final view is daylight,
feet and maximized, with the original route centered.

Connections remain empty and the required graphics settings are unchanged.
Private evidence is under `local/validation/2026-12-05-route-workflow/`, with
creation evidence retained under `local/validation/2026-12-05-routes/`.
The later follow-up above supplies the speed workaround and focused offline
check. Full software gates remain open; qtVlm is postponed by the owner.

## GitHub co-authorship checkpoint

The owner approved existing and future shared attribution in this project,
the parent and every sub-project. All 26 navigation commits already existed
on GitHub; the repair adds Matthew Sunderland's GitHub-linked co-author trailer
while preserving every file tree, original author/committer identity and date.
The reference import keeps its human author and existing CODEX co-author.
Both Gitea and GitHub histories were verified at the rewritten checkpoint
`1d89b65f32a2b7fdb0e29e3688ba43fee34775f5`, and GitHub recognizes the owner
as co-author. This helper/documentation update follows that checkpoint and uses
normal synchronization. Contribution graphs can take up to 24 hours to refresh.

Both scaffold checks passed. Temporary-repository tests verified the two helpers'
message modes, trailer deduplication, staged-only behavior, unchanged human
configuration and operation guards. All historical trees, original messages,
identities and dates were checked against the pre-repair history.

The helper now emits CODEX author/committer, the AI disclosure and
`Co-authored-by: Matthew Sunderland <210285349+msunderland78@users.noreply.github.com>`.
The [operations record](operations.md#git-and-attribution) and
[commit-ID map](coauthorship-map-2026-12-05.json) cover backups and recovery.
Do not merge the old history into main; preserve local work before realigning
any older clone. Deployed source IDs below still identify the actual historical
releases. No host access, redeployment, restart or navigation test occurred.
Continue Step 05 using the existing runtime and checklist below.

## Next-session checklist

The owner has paused OpenCPN work. Use this checklist only when a new task is
requested; it is not permission to resume tests automatically or start qtVlm.

The GPU service remains active/enabled. Current selection is `online-20261205`,
retaining the direct-native desktop and fast-web images while enabling normal
outbound internet. The live desktop remains 2048×1182; no restart occurred for
the network correction. The legacy Mac tunnel ended during the earlier reboot.
Recheck live state on resume rather than assuming viewers/tunnels survived sleep.
No unattended campaign was started; an idle interval is not a soak test.

1. Read both repositories' instructions/READMEs, this handoff and Git status.
   The current online network profile and unchanged fast-web images are recorded above.
   Its base display
   source is `d3c6cf1db30c4e8bcb6214e709130eb7668f90eb`. Later documentation
   does not imply redeployment.
2. Prefer the configured direct TigerVNC default or direct private HTTPS; neither
   needs the Mac tunnel. The legacy tunnel endpoints remain: native VNC is
   `127.0.0.1::15901`; Firefox is `https://localhost:16443/vnc.html`.
   The shared password is saved in ignored mode-0600
   `local/navigation-test-access.env`. The Mac tunnel may end during sleep or
   shutdown; if needed run `python3 scripts/nav-tunnel.py`, retaining key SSH
   and certificate/host-key verification. Do not create a duplicate listener.
   Only those localhost fallback addresses need the tunnel. Clients
   share one resizable desktop; local browser scaling does not change its
   resolution. Use direct native TLS for remote resizing; the legacy SSH
   bridge does not resize. Close the viewer to disconnect, not the Xfce session.
3. Check the existing service/health and current app window without restarting
   them. If the window is missing, check workspace 1 and the top-panel task
   button before restarting anything. The desktop icon opens a closed app but
   does not raise an already-running instance. Preserve V3D, compositor-off and
   cached-pan-off settings below. Never
   start the retained software/proof stacks on the active sockets. The owner
   explicitly approved the GLOBAL.env Pi password for sudo and subsequently the
   bench HTTPS/VNC and selected SMB login; SSH stays keyed.
4. Read the route workflow record before repeating tests. The five-waypoint
   original and hidden import copy already exist; do not import more duplicates
   just to resume. Editing, export/import geometry, restart persistence and
   current Mac workflow feedback are recorded. Keep both routes inactive.
5. Read the recovery/file record and preserve the retained hidden mark/track.
   Avoid importing an already-loaded track; duplicate deletion lost the stored
   test track. Use the Finder share or retained SSH helper and verified backups.
   Same-version object restore and layer lifecycle now have disposable evidence.
   Deferred recovery work includes full archive/image-state rollback; do not repeat reboot
   merely to resume. Chart coverage/preferences and further access checks are
   owner-handled/deferred. The renewed device trust profile needs owner install.
   qtVlm stays on hold and OpenCPN waits for the next selected task. Day/night
   function is checked, not nighttime readability.
   Full-site WAN loss, hard power recovery, broader clients, combined operation
   and soak remain open. No feeds, radar/AIS replay or physical outputs before
   the relevant gates.

The owner already confirms the GPU result is much better in both clients, with
TigerVNC perhaps slightly faster than Firefox. Do not repeat the graphics
comparison or ask again for that qualitative result without a new issue. The
earlier 7–8/10 rating describes the software baseline, not a new GPU score.
The later 5/5 rating applies to this route workflow, not every remaining client
or a new timed graphics comparison.

### Saved context and private evidence

| Record | Contents |
| --- | --- |
| [Application bench record](../deployment/opencpn/README.md) | Selected source/image/package pins; GPU failures and fixes; measured timings and owner feedback; rollback |
| [Workbook](implementation-workbook.md), [roadmap](roadmap.md) | Remaining steps and acceptance limits |
| `local/validation/2026-12-05-closeout/`, `local/validation/2026-12-05-downloader-recheck/` | Final read-only service/image/chart state; unchanged downloader settings, existing/new catalog UI checks |
| `local/validation/2026-12-05-rnc-extraction/`, `local/validation/2026-12-05-chart-groups/` | Complete RNC extraction verification, indexed/skipped charts, SMB reads and actual ENC/raster switching |
| [Mac access](mac-vnc.md), [operations](operations.md) | Reconnection, administration, storage and Git procedures |
| `local/validation/2026-12-05-v3d/deployment.json` | Exact private service/settings/HOME/access/rollback selectors and runtime image IDs |
| `local/validation/2026-12-05-v3d/` | GPU build/runtime evidence, package manifest, screenshots, corrected and failed benchmarks |
| `local/validation/2026-12-05-route-workflow/` | Route edits/export/import, metadata discrepancy, settings/hash snapshots, restart timings and client screenshots |
| `local/validation/2026-12-05-opencpn-followup/` | GPX workaround, isolated startup, display layer/selection, private HTTPS tests, temporary TLS material and trust profile |
| `local/validation/2026-12-05-access-cleanup/` | Port/login/default-scaling verification, service/template hashes and private rollback credential |
| `local/validation/2026-12-05-single-login/` | Handoff deployment/rollback selectors, protocol and installed noVNC initialization checks, owner confirmation |
| `local/validation/2026-12-05-opencpn/`, `local/validation/2026-12-04-inventory/` | Earlier app/userspace and transport evidence |
| `backups/opencpn/2026-12-05/opencpn-before-v3d.tar.gz` | Mode-0600 stopped software backup, independently copied and hash-verified; includes secrets |
| `local/validation/2026-12-05-direct-vnc/` | Native TLS/filter/resize evidence, source hashes, restart-after-close, desktop shortcut and workspace diagnosis |
| `local/navigation-test-access.env`, `local/OPENCPN-ACCESS.md` | Preferred direct entries, usernames/profile/CA paths; the env file also contains the protected password |
| `local/probe-access.json` | Legacy Mac tunnel endpoints/socket paths |
| `local/validation/2026-12-05-recovery-files/` | Reboot/certificate checks, object snapshots, duplicate-track issue, GPX exports and final backup validation |
| `local/navigation-exchange.json` | Inspected exchange path and desktop UID/GID for the keyed-SSH helper |
| `backups/opencpn/2026-12-05/opencpn-before-reboot-cert2028.tar.gz` | Consistent preboot archive with renewed certificates; contains secrets; off-Pi hash verified |
| `backups/opencpn/2026-12-05/BENCH-OBJECTS-2026-12-05-final.bkp` | Final manager backup including hidden mark/track; integrity and all object rows verified |

These private files are intentionally not committed; they remain in this Mac
workspace. The temporary GPU comparison tunnel was stopped after selection;
the original user tunnel was retained. Temporary Gitea askpass helpers are removed
after synchronization. No password belongs in these committed records.

## V3D implementation checkpoint before the display layer

**OpenCPN now uses the BOATPI5 V3D GPU.** The selected runtime source is
`a2b1dde5540fb5d3a3cb7bf93edfafb6588c8da5`, using Ubuntu 24.04 ARM64,
OpenCPN 5.14.2, upstream TigerVNC 1.16.2 and Mesa 25.2.8. Actual OpenCPN logs
report `V3D 7.1.10.2`, OpenGL 3.1 / GLSL 1.40 and framebuffer/vertex buffers.
See the [application bench record](../deployment/opencpn/README.md) for image
IDs, pins, sources, failed variants, measurements and rollback details.

The owner authorized implementation, MacBook-first testing and then V3D work.
SSH remains key-based with strict host-key verification; the GLOBAL.env password
is authorized for sudo only. Direct inventory verifies Pi 5 Model B Rev 1.1,
Ubuntu 26.04.1 ARM64, kernel 7.0.0-1024-raspi, Docker 29.10.1, Compose 5.8.1 and
NVMe storage. No host packages, group membership, sudoers, device permissions,
routing or VPN settings were changed for GPU work.

Parent `navigation.service` is active/enabled and selects `nav-gpu-bench` on the
existing owner-only SSH-forwarded access sockets. Its unit source remains
`40789132e10e3efebfdb8c0701d3e09da9163730`; parent ADR 0004 authorizes only the
inspected render node. The desktop maps `/dev/dri/renderD128` read/write with
numeric supplementary group 990. It remains UID/GID 1000, root filesystem
read-only, capabilities dropped, no-new-privileges, internal bridge and no host
TCP publication. No card, USB or navigation device is mapped. OpenCPN's peer
REST listener is internal only, not forwarded/published or paired.

The working software baseline (`nav-applications`, source
`3d954bd41bf695784d5166f9433c6bdc5109673d`) is stopped with its separate HOME,
image and private service selectors retained. `navigation-probe.service` stays
stopped/disabled; its empty-desktop proof and the failed Ubuntu 26.04 application
profile are also retained. Never run any two stacks against the shared sockets.
Exact settings, HOME, image IDs and rollback selectors are in ignored
`local/validation/2026-12-05-v3d/deployment.json` and private host configuration.

Two GPU corrections are required. The launcher disables Xfce compositing before
the OpenCPN graphics probe; otherwise that probe intermittently reports `Missing
GL version` despite working V3D GLX. App settings are `OpenGL=1`,
`SmoothPanZoom=1`, `OpenGLExpert=1`, `UseAcceleratedPanning=0`. The cached panning
optimization produced persistent faded/ghosted soundings; disabling it removed
the defect in repeated chart drags while retaining hardware rendering. New GPU
profiles receive these defaults; existing profiles are preserved. Do not
re-enable the panning cache without a fresh correctness test.

The selected image passed managed-window startup, actual V3D rendering, Traverse
City ENC display, native authentication, wrong-password rejection and pinned TLS/
WebSocket smoke on the usual Mac endpoints. Clean stop took 3 seconds; recreation
returned both services healthy in 17 seconds. Maximized chart view/settings and
all four SENC/index hashes persisted. Health now requires the latest OpenCPN
startup to report V3D; an intentional software-canvas launch was rejected and
then restored. Health does not prove chart correctness or responsiveness. No
host reboot, full restore, long soak or actual input test has been performed.

The owner previously confirmed reliable TigerVNC and **Firefox**, ten-minute
reconnect with the same windows and unsaved text, and rated chart interaction
7–8/10 with similar sluggishness in both clients. Mac metadata: TigerVNC 1.16.2,
Firefox 161.0.1, Mac16,12 / 16 GiB / macOS 27.2.1. In the GPU retest the owner
reports both clients are much better, with TigerVNC perhaps slightly faster than
Firefox. This confirms a substantial practical improvement over the earlier
DEGRADED software baseline. No new numeric score or complete workflow acceptance
was supplied; keep those separate from this positive qualitative result.
The same URLs/password remain
in ignored mode-0600 `local/navigation-test-access.env`, now also identifying the
GPU runtime. The existing tunnel is unchanged. Safari was not tested.

Corrected GPU desktop measurements: ten zooms median/worst final change
0.312/0.341 s, ten short drags 0.378/0.418 s; baseline 0.192/0.230 and
0.597/0.692 s respectively. Median first change was 0.048 s for zoom and 0.082 s
for pan; pan settled about 0.036 s after release versus 0.200 s previously.
OpenCPN CPU-seconds for the two action sets fell from 1.45/3.13 to 0.35/2.01.
Panning and CPU use improved; final zoom redraw did not. These are small,
instrumented desktop samples with differing viewer encoding loads, not client
latency/FPS or acceptance under radar/AIS load. Earlier cache-enabled or
no-viewer runs remain recorded, not promoted as the corrected result.

Four complete NOAA Traverse City / Grand Traverse Bay ENC sets remain mounted
read-only; Connections is empty. Ownship's default South Carolina position is
not a live fix. The stopped pre-GPU software-profile/config/source/secret backup
was copied to the Mac and its SHA-256 verified; archive details are in the bench
record. This is independent backup transfer evidence, not a restore test.

The later route workflow checkpoint above records edit/save/export/import,
restart persistence, display-mode tests and owner 5/5 feedback. Planned-speed
round-trip loss and remaining chart/offline tasks still need disposition.
Mac single-operator transport
supports Step 05; full G1 stays open (iPad/observer blocked, optional RDP deferred).
The owner reports an iPad Air M4 on 27.2.1 for later tests. qtVlm 6.0.1 is still
Mac-downloaded/static-inspected only; packaging/redistribution terms remain
unresolved. Both VPN paths, combined operation, GRIB/polar, offline startup,
reboot, restore, rollback and 24-hour soak remain open.

All navigation inputs, replay and outputs stay disabled. Software acceptance
precedes isolated replay; actual navigation feeds and boat integration are last.
Radar transport/selection stays in RAYMARINE-RADAR. V3D success does not establish
radar/plugin compatibility or navigation readiness.

## Historical planning checkpoints

The following sections describe earlier documentation-only work and initialization;
the implementation checkpoint above supersedes their NOT RUN statements.

## Implementation workbook checkpoint

The owner endorsed the high-level goals and requested a separate step-by-step
implementation, test and validation plan. The new
[workbook](implementation-workbook.md) provides Steps 00–14, future commands with
execution locations, expected results, troubleshooting, usability/performance
targets, recovery/rollback, a 24-hour soak and explicit milestone gates. Its
[test-record template](testing/test-record-template.md) captures failed/degraded
experiments as well as passes. All execution steps remain NOT RUN.

The updated owner priority is software usability first, with actual navigation
data last. Steps 00–12 keep all navigation inputs disabled; Step 13 adds isolated
synthetic/replay only after software acceptance; Step 14 is actual feed/USB/boat
integration. The design's phase order and acceptance interpretation, roadmap and
parent context now follow that sequence. Desktop architecture remains proposed;
no BOATPI5 connection, implementation assets or runtime tests were performed.

Documentation validation passed in both repositories. The child check covered
63 local documentation links and shell helpers; all seven future shell examples
in the workbook also passed `bash -n` without execution. The supplied Gemini
file's SHA-256 still matches the original. These are documentation checks, not
host/application/client acceptance results.

## Design planning checkpoint

The owner clarified that the Webtop reference is a Google Gemini response and
requested research and a detailed future implementation plan only. The completed
[deployment plan](deployment-plan.md) proposes separate persistent ARM64 desktops,
VNC/noVNC sharing one session per app, and an optional xrdp VNC gateway. It compares
Webtop/Selkies and other alternatives, records current package evidence, and
defines phased implementation, acceptance tests, backup/rollback, network/USB
data handling, native qtVlm mobile use, and later SMB/NFS storage.

The owner already provides Tailscale and Cisco DMVPN on dedicated hardware outside
BOATPI5. No VPN service on the Pi is proposed. This context is recorded in the
parent separately. [ADR 0001](decisions/0001-navigation-desktop-containers.md) is
proposed. Its recommendations have not been deployed or tested on the Pi.

OpenCPN 5.14.2 ARM64 packages were found in the Ubuntu 24.04/26.04 PPA indexes.
qtVlm lists a 6.0.1 Bookworm/Pi 5 64-bit archive on one download page while another
still lists 5.12.28; the downloaded manual identifies version 6.0.0. The plan
records this discrepancy and packaging/license, graphics, and client validation
gates. No navigation binaries were executed and BOATPI5 was not contacted. The
original Gemini file remains unchanged; downloaded reference material is not committed.

## Historical initialization state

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
reference evaluated by the deployment plan, not an accepted installation procedure.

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

Keep the accepted GPU, route, direct-native and browser behavior. Continue
OpenCPN chart coverage/update policy, consistent backup/restore and rollback,
coordinated host recovery/reboot and scoped soak planning. Check iPhone/additional
monitors when used, validate both existing VPN routes and full-site WAN loss,
and replace the temporary certificates with internal-CA trust. qtVlm remains on
hold. Review the current checklist and deployed revision before changing services;
actual navigation feeds remain the final campaign after software acceptance.
