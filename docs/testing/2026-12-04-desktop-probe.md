# First BOATPI5 desktop proof — 2026-12-04

The owner authorized implementation, selected the MacBook first, and authorized
the stored BOATPI5 password for sudo while retaining SSH key login. Tests ran
on December 4 local time / December 5 UTC. No navigation application, chart,
feed, replay, USB mapping or physical output was enabled.

**Outcome: the isolated desktop is running and protocol smoke tests pass.
The owner reports reliable MacBook VNC and successful Firefox access. Detailed
client acceptance remains incomplete. The Mac-only, single-operator transport
is accepted for the next software bench step; the full G1 client matrix remains
open. OpenCPN build assets are being prepared; qtVlm is not installed.**

## Platform and scope

The verified board is Raspberry Pi 5 Model B Rev 1.1, Ubuntu 26.04.1 LTS,
kernel `7.0.0-1024-raspi`, ARM64. Docker Engine 29.10.1 and Compose 5.8.1 target
the local Unix socket. The initial SSH account needed sudo for Docker; the
owner authorized that method. No group, sudoers or SSH trust change was made.

The 465.8 GiB NVMe contains the ext4 root with 436 GiB free before build. About
15 GiB RAM is usable, with no swap. The 60-second idle sample was 93–100% idle,
mostly 100%; temperature was 55.1°C initially and 51.25°C at its end. No existing
containers were present. Boot warnings were preserved for later commissioning;
this is not a power/cooling/endurance certification. See the parent's
[host inventory](../../../../docs/operations/boatpi5-bench-inventory.md).

Mac16,12, 16 GiB RAM, macOS 27.2.1 were read directly. Installed application
metadata identifies TigerVNC 1.16.2 (build 1.16.2f) and Firefox 161.0.1
(build 16126.11.30). The owner reports an iPad Air M4 on iPadOS 27.2.1 for later
testing. NOAA Traverse City / Grand Traverse Bay chart fixtures are now prepared
on the Mac; GRIB and polar fixtures remain unselected.

Workbook targets remain unchanged. This unit is limited to one controlling
operator and the empty desktop, with 1600×900 resolution. Observer authorization,
RDP evaluation, iPad, VPNs and optional extensions are not passed by implication.

## Implemented boundary and versions

The deployed source archive is `00f21adf8c09dc7871102253633dd2ebb3dd1ce6`.
It was transferred over verified SSH with a locally recorded archive checksum;
no Gitea credentials or workstation private key were transferred. Real paths,
credentials, certificates, manifests and raw logs remain ignored/private.

| Component | Version or image identity |
| --- | --- |
| Ubuntu base | 26.04, `sha256:a8417def3fc37c2d8cf513fe69ef871d415a45a27847779fae461c5047710edd` |
| Xfce session / TigerVNC | 4.20.4-1 / 1.15.0+dfsg-2build1 |
| noVNC / websockify | 1:1.6.0-2 / 0.13.0+dfsg1-2ubuntu1 |
| Desktop image | `sha256:939d71736e09b21648b0c8353417549c880164e5612433ccf2c5d1e648ead25f` |
| Web image | `sha256:8d48b627155ff59597f354cc8429bb3e1b52878501a344fd328b029a24afaaf9` |
| Renderer | Mesa 26.2.4, llvmpipe LLVM 22.1.2; software, no acceleration |

Direct dependencies are pinned and APT signature validation was retained.
Complete package manifests and packaged copyright files are retained inside
the images; transitive versions are recorded, not fully reproducibly locked.
[Build sources and licenses](../../deployment/desktop/README.md) describe that
limit. Images are local to the Pi and have not been distributed.

Both services use UID/GID 1000, read-only roots, dropped capabilities,
no-new-privileges, no device mounts, bounded logs and `on-failure:3`. Desktop
HOME is separate from chart/other-app directories. Mode-0600 Unix access sockets
are inside owner-only directories. SSH forwards them to Mac loopback; **no Pi
TCP ports are published**. Both containers remain on the internal bridge and
an outbound TCP test returned network-unreachable. The browser helper uses TLS,
with pinned certificate verification in tools. Client certificate trust steps
were supplied to the owner; the agent did not inspect the resulting trust store.

The parent boot-start unit is enabled and was exercised with service stop/start.
It starts retained images without builds or pulls. Host reboot is NOT RUN.

## Results and retained failures

| Test | Result and evidence |
| --- | --- |
| Read-only inventory / G0 bench subset | PASS for this Mac-only disposable proof. External VPN routes and onsite recovery remain unverified; no host reboot was attempted. |
| First Docker command | FAIL: socket permissions. Resolved through explicit owner-authorized sudo; no access-group change. |
| First Xvnc startup | FAIL: unsupported `-Disconnect=0`; bounded retries stopped. Removed that flag after checking installed options; shared display starts healthy. |
| First host port publication | FAIL: Docker accepted loopback mappings on an internal-only bridge but created no listeners. Replaced with supported Unix sockets, preserving network isolation. |
| Native RFB authentication | PASS: only VncAuth offered; wrong password rejected; correct password accepted through SSH. |
| Render/input/reconnect smoke | PASS: 1600×900 framebuffer inspected, keyboard input delivered to Mousepad, unsaved text visible after reconnect. This is an automated protocol client, not the Mac viewer usability test. |
| TLS/noVNC static page | PASS with pinned certificate/hostname verification; local browser assets served. |
| WebSocket transport | PASS after fixing the health check: authenticated TLS WebSocket reaches the 1600×900 display after ten repeated health checks and helper restart. |
| Browser health check | FAIL initially: reading an RFB banner then closing counted as a security failure and eventually blacklisted the helper. Replaced with verified TLS-page and DNS checks; desktop has its own X/process health. Authentication and blacklist protection remain enabled. |
| Helper isolation | PASS: restarting only the web helper retained X server, session and editor PIDs. |
| Graceful stop | PASS: both containers exited 0 without OOM, about two seconds for the observed stop. |
| Saved-state recreation | PASS: new desktop container ID; saved editor file SHA-256 unchanged and reopened after recreation. |
| Backup | Initial stopped backup copied to Mac; SHA-256 matched. It predates the final health-check correction and retains that older source configuration. Full restore and a release backup are NOT RUN. |
| Resource spot check | Desktop 339.6 MiB, helper 44.66 MiB, about 14 GiB host MemAvailable, 54.55°C; not an app/soak result. |
| Mac native operator feedback | Owner reports VNC is "pretty reliable". Exact timing, clipboard and full interaction checklist remain unmeasured. |
| Mac browser operator feedback | Owner explicitly used Firefox and reports the browser "works great too". Safari was not tested; exact unsaved-state continuity across clients remains to confirm. |
| Desktop resolution / terminal | Server remains 1600×900 with client resizing disabled; viewer scaling was not inspected. The desktop terminal is inside the isolated container. `ping` is absent and there is no external default route; this does not indicate failed SSH. |
| Ten-minute viewer absence | PASS, owner-reported: both VNC and Firefox work after the wait, with the same windows and unsaved text. No agent viewer connection, desktop restart or desktop change was made during the interval. Subsequent host inspection found both services healthy, zero restarts and no OOM. Reconnect duration was not measured. |

Raw evidence is in ignored `local/validation/2026-12-04-inventory/`. It includes
the failed experiments, source hashes, package manifests, image IDs, screenshots,
Compose/runtime state, socket permissions, process IDs and file checksums.

## Next gate

The owner confirmed the same windows and unsaved text after the ten-minute wait
through both clients. VNC is selected for the single-operator Mac bench, with
Firefox as fallback. This supports the next application step under the owner's
Mac-first scope and Step 04's provision to explicitly record missing capabilities.
It is not full G1/client-matrix acceptance: iPad acceptance is blocked pending
the later actual-device test, observer access is unavailable until a server-side
view-only policy is implemented/tested, and optional RDP is deferred while the
working VNC/browser pair is used to test applications. RDP is not rejected or
claimed equivalent. No second operator/observer is supported in this run.

Continue [Mac VNC setup](../mac-vnc.md) for detailed gestures, clipboard, numeric
comfort ratings and timing. Complete those and the broader client/access matrix
before software-release acceptance. None of these missing tests is waived.

OpenCPN is the next application step for this scoped bench. qtVlm follows its independent
artifact/license and software tests. No application, chart, offline boot,
full restore, soak, VPN or marine-input acceptance is claimed by this record.

Preparation during the viewer-absence interval verified signed OpenCPN ARM64
package artifacts and downloaded NOAA charts for the owner's Traverse City /
Great Lakes area. See [the preparation record](../../deployment/opencpn/README.md).
Only temporary package inspection files were used on the Pi and removed; no
package was installed or executed. The charts remain on the Mac. Saved test
access details are in ignored `local/navigation-test-access.env`, mode 0600.
