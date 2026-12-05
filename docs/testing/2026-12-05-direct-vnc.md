# 2026-12-05 — direct native TigerVNC with verified TLS

## Request and result

The owner requested secure native TigerVNC without an SSH tunnel and explicitly
limited any restriction to `192.168.0.0/16`. The new private IPv4 TCP 5901 entry
is installed and enabled. TigerVNC 1.16.2 on the Mac reached a green secure-login
banner, then OpenCPN. The owner confirms **“Opens and fills the window.”**
A subsequent visual check showed the maximized chart and route without gray
margins; the desktop measured 2048×1182. No new comfort/performance score was asked.

The Mac default now selects this direct address, X509Plain only, the scoped public
bench CA, shared access and remote resizing. It contains no saved password.
Initial app-only “No route to host” cleared on retry; Local Network permission
was inspected and already on, with no permission change. Finder did not initially
associate `.tigervnc`; the viewer's saved default was configured instead, retaining
a separate loadable profile and backup of the previous default.

## Selected runtime

- Desktop image: `travboat/opencpn-desktop:direct-vnc-20261205`;
  ID `sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96`.
- Release directory is `direct-vnc-20261205` under the previously documented host
  releases root. Installed launcher/PAM/health/Dockerfile/Compose hashes are in
  private `audit.txt`; these identify actual deployed files independently of
  subsequent documentation commits.
- Base display image `sha256:a051d4d2ac168dbff107a038e6f191804371933df74b284889bcf8050ea514a5`
  is retained, including all its layers. The only added package is Noble ARM64
  `libpam-pwdfile=1.0-1build1`; no package was replaced, removed or upgraded.
- Web image remains `sha256:72ff2bcf7b03de2f8600cd1aabd09e59e4ab336fa0db858e73a5ac33c9a89154`.
  OpenCPN 5.14.2, TigerVNC 1.16.2, Mesa 25.2.8 and V3D 7.1.10.2 remain selected.
- The primary Xtigervnc uses Unix-only X509Plain/PAM. The existing x0vncserver
  supplies the isolated legacy browser/SSH endpoint on the same X display.
  Native primary resizing is enabled; secondary bridge resizing is disabled.
- Parent `navigation-vnc.socket` is enabled and active; its unprivileged proxy
  service is socket-activated and active. Host systemd is 259.5-0ubuntu3.4,
  with BPF support and actual filtering verified. No host package was installed.

## Focused evidence

| Check | Observed result |
| --- | --- |
| Native protocol | Only VeNCrypt / subtype 262 (X509Plain) offered; no VncAuth, anonymous or unencrypted Plain alternative |
| TLS | Trusted certificate/IP validated; TLS 1.2, ECDHE-RSA-CHACHA20-POLY1305 negotiated |
| Full password | Correct full credential accepted; same first eight characters with wrong tail rejected; wrong username rejected |
| Certificate failures | Wrong expected name and unrelated CA bundle rejected before authentication |
| Source policy | Mac source in 192.168/16 connects; host test explicitly bound to 127.0.0.1 times out; live systemd rule is allow 192.168/16, deny all |
| Bind/permissions | Only inspected private IPv4:5901; both VNC Unix sockets and PAM hash file mode 0600, UID/GID 1000 |
| Resize | Direct protocol changed 1600×900 to arbitrary 1877×1033 and restored it; actual maximized native viewer reached 2048×1182 |
| Native use | Owner confirmed chart opens and fills window; visual verification shows OpenCPN chart/route |
| Browser regression | Full HTTPS login and in-memory handoff pass; unauthenticated/wrong-tail requests fail; scale/autoconnect and destination pinning retained; WebSocket reaches same dimensions |
| Browser pixels | Actual framebuffer fetched through HTTPS/WebSocket contains rendered ENC/chart/route and responds to the shared view. Consecutive native/web captures differed while the owner panned; byte equality is not claimed |
| Persistence | Both five-point route geometries/names/5-knot speeds and chart/index hashes preserved; SQLite quick check ok; no new standalone points |
| Graphics/isolation | Health verifies actual V3D; compositor false; required OpenCPN settings retained; one renderD128 rw mapping/group 990, read-only root, cap-drop ALL, no-new-privileges, no Docker published ports |
| Services | Navigation, HTTPS, credential helper, native socket/proxy active; native socket enabled |

Chart viewport/scale changed during resize and owner interaction; persisted route
geometry did not. The final successful switch took 16.7 seconds from service
start to healthy desktop/web. Both access paths were tested directly against the
private host address, independent of the Mac tunnel. The original user tunnel
was retained for rollback; temporary prototype/test tunnels were stopped.

## Experiments and corrections

A Unix-only X509Vnc prototype using a second x0 server demonstrated encryption
and framebuffer delivery, but could not provide arbitrary desktop resizing:
1877×1033 was rejected/fell back to a smaller mode. A previously disconnected
virtual output also caused a layout-mismatch disconnect. It was not published
and was not selected. Keeping Xtigervnc as the native primary preserves arbitrary
monitor sizing, while the browser uses the secondary server and local scaling.

Initial nested Compose `extends` paths failed validation before runtime changes.
The final direct profile extends the baseline once and explicitly retains the
same scoped V3D settings. The first runtime switch used `-rfbport 0`, which for
Xtigervnc means the default display port, conflicting with the browser bridge.
The switch failed and automatically restored the previous working service.
An isolated diagnostic confirmed the collision. `-rfbport -1`, documented by
TigerVNC as disabling TCP, fixed it. A separate isolated startup check then ran
until its deliberate 15-second timeout, followed by the successful deployment.
The final socket unit uses exact-address `FreeBind=yes` and leaves service
ordering to the activated proxy, avoiding a socket-target/network-online boot
ordering cycle. Unit verification and daemon reload passed without interrupting
the accepted viewer; a host reboot was not performed.
No host/public native listener was enabled until full-password private testing
passed. The rollback preserved saved application state.

## Private evidence and remaining gates

All raw evidence is ignored under `local/validation/2026-12-05-direct-vnc/`:
package/build/license records, deployment and rollback logs, source hashes,
route/settings snapshots, protocol/security/browser results and frame captures.
The host's private `config/direct-vnc-before-20261205/` retains previous service
selectors/settings and a stopped HOME archive. No credentials, certificates,
private addresses or raw route geometry are added to this record.

This establishes direct Mac access, not a repeat of all client usability tests.
Browser post-change checks were protocol/framebuffer checks; the previously
accepted iPad workflow was not re-run on the physical device in this change.
Additional monitors, iPhone, routed VPN trials, internal-CA migration, reboot,
restore and soak remain open. No marine inputs, replay, physical outputs or qtVlm
were enabled. See the [access guide](../direct-vnc.md) and
[parent operations](../../../../docs/operations/navigation-native-vnc.md).

## Follow-up: restart after the owner closed OpenCPN

At 17:40 UTC the owner requested restarting the desktop container after closing
OpenCPN. Inspection confirmed no OpenCPN process and a running/unhealthy desktop
container. `docker restart --time 45` on that selected container relaunched the
application automatically; health returned in **11.7 seconds**. The application
health check verified its managed window and actual V3D renderer. Container ID
and image were unchanged, and the web container's start time did not change.
Navigation, native socket/proxy, HTTPS and credential-helper services were active.
No host reboot, image rebuild or manual application launch was performed. Private
evidence is `restart-after-manual-close.txt` in this record's evidence directory.
