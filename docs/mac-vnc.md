# OpenCPN access from the Mac and mobile browsers

Browser pan/zoom was subsequently repaired by sharing the primary framebuffer;
the owner confirms **“Smooth again.”** See [the performance record](testing/2026-12-05-browser-performance.md).
Hard-refresh an already-open browser after the update (Mac: Cmd–Shift–R). Single
HTTPS login and local scaling remain. Primary browser remote-resize is now
possible if explicitly selected; keep one resizing controller. Legacy native SSH
still uses eight-character VncAuth without resizing. The localhost browser now
uses the new helper and needs full username/password manually; that fallback was
not retried after this update.

The preferred native path is now **direct X509Plain TLS**, without an SSH tunnel.
The installed Mac viewer's default selects it, using a scoped trusted CA and the
full BOATPI5 username/password. The owner confirms it opens and fills the window
at 2048×1182. See [direct access and rollback](direct-vnc.md). The localhost SSH
instructions below remain a fallback; that secondary endpoint no longer resizes.

The same login now opens the OpenCPN bench with Traverse City charts. The initial
Step 03/04 desktop proof is stopped and retained; current test URLs/password
remain in the private environment file described below.
Use one controlling operator. The Pi desktop continues when the viewer closes.
Do not log out of Xfce to disconnect; close the viewer window instead.

## Desktop quick launch

Double-click **OpenCPN** on the remote Xfce desktop to reopen it after closing
it. The launcher uses the existing bench startup script, preserving its graphics
settings and input checks. If OpenCPN is already running, use its taskbar button
to restore the window; the launcher does not start a second instance.

The task button is **OpenCPN 5.14.2**, next to **Applications** in the top panel.
If it is absent, select **workspace 1** using the leftmost workspace box near the
top-right, then click the task button. On 2026-12-05, read-only inspection found
OpenCPN still running, minimized on workspace 1 while workspace 3 was selected.
Switching back and clicking the task button visibly restored the chart. No
application or container restart was needed. All clients share this workspace
selection. A desktop-icon click does not restore an existing window.

The installed `~/Desktop/OpenCPN.desktop` is in persistent HOME, owned by the
desktop user and executable (0700), so it survives container restarts/recreation.
The reproducible [launcher template](../deployment/opencpn/opencpn-launcher.desktop)
can be installed there when preparing another persistent HOME. On 2026-12-05,
`desktop-file-validate` passed and the named application icon was visually
verified. No image build, container restart or navigation settings change was
needed. Private installation/check evidence is under
`local/validation/2026-12-05-direct-vnc/desktop-icon-*.txt`.

## Reconnect using the preferred paths

TigerVNC and Firefox are already installed/tested on this Mac; do not repeat the
installation steps just to reconnect. The owner reports both clients are much
better after the V3D change, with TigerVNC perhaps slightly faster.

Open `local/navigation-test-access.env` as text for the saved URLs and password;
do not shell-source it. `local/OPENCPN-ACCESS.md` is a private readable quick
reference without the password. In TigerVNC, use the configured default or load
`local/BOATPI5-OpenCPN.tigervnc`. `DIRECT_NATIVE_VNC_SERVER` supplies the private
address with explicit-port syntax `<BOATPI5_IP>::5901`; use
`DIRECT_NATIVE_VNC_USERNAME` and the full owner-selected BOATPI5 password.
The certificate-verified X509Plain login displays the secure-connection banner.
The scoped public CA is `local/boatpi5-bench-ca.pem`; no password is saved in the
native profile. Sources must be in `192.168.0.0/16` and have a route to BOATPI5.

For a browser, use `DIRECT_BROWSER_URL` on HTTPS 7843 as described below. Neither
preferred path needs the Mac tunnel. The older `NAV_TEST_*` localhost URLs are
SSH fallbacks; see [the tunnel instructions](#connect-through-the-existing-ssh-key).

The shared session starts at 1600×900 and accepts resizing through the direct
native TLS endpoint. Mac TigerVNC
1.16.2 has `RemoteResize` on by default: reconnect, then maximize the viewer.
The tested desktop expanded to 2048×1182 with no gray margins. Other monitor
dimensions still need owner verification. Keep secondary/mobile viewers on
local scaling (`resize=scale`) so they do not resize the shared desktop.
The desktop terminal belongs to the isolated container. The earlier missing
`ping` command and absent external default route were expected bench limitations,
not evidence of failed SSH. No container network change is needed to resume.
The [handoff](handoff.md#next-session-checklist) identifies the remaining work.

## Direct private browser access

The access file now includes `DIRECT_BROWSER_URL` and a public trust-profile URL.
This parent-owned HTTPS entry works through the owner's private routing without
a Mac relay or SSH on iPad/iPhone, at `https://<BOATPI5_IP>:7843/`. Port 443
is closed. The HTTPS entry permits RFC1918 sources; native VNC has the narrower
owner-requested 192.168/16 policy. The HTTPS login takes the
BOATPI5 username and full password from `GLOBAL.env`; noVNC now receives the VNC
credential automatically after that check. The owner confirms there is no second
prompt. Native TigerVNC still takes the same password. The owner explicitly
selected this reuse. Never put credentials
in the URL. The plain `/` or `/vnc.html` URL defaults to local scaling; no
`?resize=scale` is needed. Saved settings and explicit URL options can override
the default. The owner accepts temporary self-signed certificate trust, with their
internal CA planned later. The profile contains only the public temporary root.
If needed, install it manually, then enable its trust in **Settings → General →
About → Certificate Trust Settings**, following
[Apple's guidance](https://support.apple.com/en-us/102390). The temporary chain
now expires **December 31, 2028 at 18:11:27 UTC**. The profile was replaced during
renewal; a device holding the original root still has its January 4, 2027 expiry.
Install/trust the replacement profile to get the longer lifetime. The Mac
TigerVNC scoped CA is already updated. Owner device installation remains pending;
see [renewal evidence](testing/2026-12-05-recovery-and-files.md).

This is an informal mobile connection trial, not the full usability matrix.
The owner reports the supplied browser URL works great, scales perfectly and
the certificate worked fine, subsequently confirming iPad use. The updated
single-login flow has passed protocol checks and owner confirmation; that reply
did not distinguish iPad from Firefox. iPhone use remains unconfirmed.
If an existing browser preference defeats the scale default, use noVNC's scaling
setting or explicitly append `?resize=scale` to the private browser URL.
See the [display/exchange guide](opencpn-display-and-exchange.md) and
[follow-up evidence](testing/2026-12-05-opencpn-followup.md) and
[access cleanup](testing/2026-12-05-access-cleanup.md), followed by the
[single-login record](testing/2026-12-05-single-login.md).

## Viewer installation reference

The viewer is already installed on this Mac. These are the steps used for the
recorded 1.16.2 installation, not a request to upgrade or reinstall it.

1. Open the [official TigerVNC release page](https://github.com/TigerVNC/tigervnc/releases/latest).
   The release checked for this run is **1.16.2**. Follow its SourceForge download
   link and select `TigerVNC-1.16.2.dmg`, the universal macOS viewer.
2. Open the disk image, copy **TigerVNC Viewer** into **Applications**, and eject
   the disk image. Launch the installed application.
3. If macOS blocks opening, confirm it came from that official release before
   using [Privacy & Security’s Open Anyway](https://support.apple.com/guide/mac-help/open-a-mac-app-from-an-unknown-developer-mh40616/mac). Do not
   disable Gatekeeper globally. No VNC server or Mac Screen Sharing service is
   needed on the MacBook.

Upstream documents the [Mac universal download](https://tigervnc.org/) and
[server address syntax](https://tigervnc.org/doc/vncviewer.html). Exact macOS
prompts and this client's usability are recorded during the operator test.

## Connect through the existing SSH key

This is the legacy fallback only. Run the tunnel, then connect TigerVNC to
`127.0.0.1::15901` or Firefox to `https://localhost:16443/vnc.html`. Both require
the Mac tunnel to remain running. The localhost browser bypasses the parent
HTTPS login/handoff/defaults and retains its own prompt and client settings.
With fast-web it requires the full username/password and reaches the resizable
primary stream; keep local scaling. Only the legacy native VNC endpoint is
limited to eight-character authentication and cannot resize. The localhost
browser fallback has not been retested since this update.

The installation record creates ignored `local/probe-access.json` with local
integer ports `local_vnc_port` and `local_web_port`, plus absolute remote paths
`remote_vnc_socket` and `remote_web_socket`. The helper reads only the two BOATPI5 connection keys from the
parent's `GLOBAL.env`; it does not read the Pi password or change SSH trust.

From Terminal in this repository:

```sh
python3 scripts/nav-tunnel.py
```

Leave that Terminal window running. Enter the printed `127.0.0.1::PORT` address
in TigerVNC's **VNC server** field; the **double colon** means an explicit port.
Enter the owner-selected password saved in ignored `local/probe-vnc-password.txt`.
It now matches `BOATPI5_PASSWORD` at the owner's request.
Do not paste passwords into a command or a URL. Do not enable passwordless VNC.

At the owner's request, the current test URLs, shared VNC/browser password,
tunnel command and certificate path are also saved in ignored
`local/navigation-test-access.env` with mode 0600. Open it as text; do not
shell-source it. It now contains the shared BOATPI5/VNC password; it contains no
Gitea credentials. Protect it as a host credential.
The browser URL works in Firefox; Safari is not a prerequisite. The tunnel must
remain running for either localhost endpoint to work.

The tunnel encrypts the entire Mac-to-Pi path, including the LAN segment after
an external VPN gateway. Plain VNC exists only on the isolated bench bridge and
a mode-0600 Unix socket. SSH forwards that socket to Mac loopback; no Pi TCP
raw VNC port is published. The separate parent-owned HTTPS entry is described
above; do not publish raw VNC on the LAN.
The legacy VNC password is an additional session credential, not the network
security boundary. Its [first eight characters are significant](https://tigervnc.org/doc/vncpasswd.html).

If the helper reports a local port conflict, stop the existing tunnel or select
another unused **local** port in its private JSON file. If SSH reports a changed
host key, stop and verify host identity through the established management path.

## Historical first operator test

These steps describe the original disposable desktop proof; do not repeat them
just to reconnect. Later route, resize and iPad results are in the
[handoff](handoff.md). The broader client/observer gates remain open.

1. Confirm a 1600×900 Xfce desktop appears. Keep resizing disabled for the first
   test; client scaling is distinct from changing the server resolution.
2. Open Mousepad from the application menu. Type `BENCH-SESSION`, save a copy in
   the home directory, then add an unsaved line and leave the editor open.
3. Try typing, right-click, drag, scrolling, selection and clipboard. Report
   unreadable text, incorrect keys, or pauses over two seconds.
4. Close TigerVNC and reconnect. Confirm the unsaved line and window are still
   present. Disconnect all viewers for ten minutes and repeat.
5. Report viewer version, reconnect time and comfort rating from 1–5. Browser
   switching and the later iPad test remain separate results.

The HTTPS browser helper targets the same display. Its bench certificate is
saved privately and must be trusted on the test client before browser acceptance.
Do not bypass a certificate error or use a plaintext LAN URL. The parent-owned
production HTTPS/portal and off-LAN VPN tests remain later work.
