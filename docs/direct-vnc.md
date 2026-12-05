# Direct encrypted TigerVNC access

The owner requested native access without SSH, permitting only source addresses
in `192.168.0.0/16`. Direct TigerVNC now uses TCP 5901 on the inspected private
BOATPI5 IPv4 address. The owner confirms OpenCPN opens and fills the maximized
window. The browser remains on HTTPS 7843 with its accepted single-login flow.
Both access paths reach the same desktop; all navigation inputs remain disabled.

## Mac use

Open the installed TigerVNC app and connect. Its saved default now selects the
private address, `SecurityTypes=X509Plain`, the scoped bench CA file, shared
access and `RemoteResize=1`. Use the BOATPI5 username and **full** password selected
by the owner from `GLOBAL.env`. The native login shows a green secure-connection
banner. No password is saved in the viewer configuration.

Private connection details are in `local/navigation-test-access.env`. A separate
`local/BOATPI5-OpenCPN.tigervnc` profile can be loaded using TigerVNC's **Load**
button; macOS did not initially associate this extension with the viewer.
The saved `DIRECT_NATIVE_VNC_SERVER` uses `<BOATPI5_IP>::5901`; the double colon
specifies an explicit port. `DIRECT_NATIVE_VNC_USERNAME` records the login name.
For a copyable local reference, see ignored `local/OPENCPN-ACCESS.md`.
[Desktop operation](mac-vnc.md#desktop-quick-launch) covers reopening the app,
restoring a minimized window and finding it on workspace 1.

The default file is `~/.config/tigervnc/default.tigervnc`, with its previous SSH
configuration backed up in the private evidence directory. Certificate trust is
scoped to `local/boatpi5-bench-ca.pem`; hostname/IP and chain verification remain
on. Other computers need this public CA and their own profile, or the owner's
internal CA once the bench certificate is replaced. No private key is needed on
a client. The renewed root and shared native/HTTPS certificate expire
**December 31, 2028 at 18:11:27 UTC**. The scoped Mac CA has been updated. Clients
holding the earlier root need the renewed public certificate/profile to benefit
from the longer expiry; no private key is distributed. See the
[renewal/recovery record](testing/2026-12-05-recovery-and-files.md).

Maximize the direct viewer to resize the desktop. The tested Mac session reached
2048×1182. Keep one resizing controller; browsers use local scaling by default.
Close a viewer to disconnect, without logging out of Xfce. A Mac SSH tunnel is
no longer needed for this native or the private HTTPS path.

## Runtime and security boundary

The parent owns the private TCP listener and CIDR filtering under
[ADR 0006](../../../docs/decisions/0006-navigation-native-tls.md). It uses the
existing systemd socket proxy, running as the socket owner with no capabilities,
to carry unchanged TLS bytes to the desktop's mode-0600 `direct-vnc.sock`.
There are no Docker published ports, wildcard host listeners or IPv6 listeners.
The owner-selected `192.168.0.0/16` restriction applies to this native entry;
the previously accepted HTTPS source policy is unchanged.

The selected [fast-web Compose profile](../deployment/compose/navigation-fast-web.yaml)
uses the existing TigerVNC 1.16.2 primary X server with **X509Plain only**. This
means a certificate-authenticated encrypted connection followed by username/full
password authentication; it does not offer an unencrypted Plain or legacy VncAuth
fallback. `libpam-pwdfile` checks a dedicated mode-0600 SHA-512 crypt hash file.
`PlainUsers` permits only the selected bench username. No host shadow file, host
PAM change, extra capability, sudoers change or password-based SSH is involved.

The browser now uses the same primary framebuffer through a private adapter
that negotiates noVNC's VeNCrypt Plain inside HTTPS and verified X509Plain
upstream. It authenticates the full username/password against the same PAM store.
See [ADR 0002](decisions/0002-browser-primary-framebuffer.md). Default browser
scaling stays local; an explicit remote-resize option can resize the shared
primary desktop, so retain one resizing controller.

The existing TigerVNC `x0vncserver` still shares the X display on the isolated
network at port 5901 and original `vnc.sock` for legacy native SSH access. Its
VncAuth checks eight characters and it does not resize. Do not expose it on the
host network. The localhost browser reaches the new primary-stream web helper,
without parent handoff, so it requires the full username/password manually.

The primary server deliberately uses `-rfbport -1` (not zero) to disable its TCP
socket inside the container. The legacy capture server owns internal TCP 5901. All three
processes (X server, Xfce session, legacy capture server) are supervised and checked.
The optional mode leaves the earlier Compose profiles available for rollback.

## Build and configuration

Use [Dockerfile.direct-vnc](../deployment/opencpn/Dockerfile.direct-vnc) on the
inspected display image. It adds only Ubuntu Noble ARM64
`libpam-pwdfile=1.0-1build1`, the dedicated PAM service and the launcher/health
changes. See [package selection](../deployment/opencpn/direct-vnc-package-selection.json).
The package manifest comparison found no replacements/upgrades/removals; V3D,
Mesa, OpenCPN and TigerVNC packages and device permissions are preserved.

Add the values in [the settings example](../config/direct-vnc.env.example) to a
private copy of the existing reviewed settings, select the new image and Compose
file through the parent service selectors, then validate `docker compose config
--quiet`. Keep certificates, TLS keys and username/hash files outside Git and
readable only by the desktop UID. The native hash is a dedicated copy of the
owner-authorized HTTPS login hash; it is not a plaintext password file.

Before switching: retain the prior image/selectors, stop gracefully, save a
consistent HOME backup and capture route/chart/settings evidence. Start the new
profile and verify private X509Plain authentication before enabling the host
listener. Verify allowed and denied sources, TLS identity, full-password negative
tests, browser handoff/framebuffer, native resize, V3D and persistence. The
[deployment record](testing/2026-12-05-direct-vnc.md) records the actual results.
The parent operations record covers socket activation and filtering checks.

Rotate HTTPS hash, native PAM hash and legacy VNC secret together when the shared
password changes. Recreate the desktop after replacing mounted secret files so
it sees the new inodes. Renew the mounted certificate/key and restart the desktop;
recreate the fast-web container to update its mounted public native trust anchor,
and reload the web entry as needed. Keep the CA private key off BOATPI5.

## Rollback and remaining work

Stop/disable the parent native socket and stop its proxy service to remove the
network entry. For full runtime rollback, stop `navigation.service` while it
still points to the new profile, restore the saved previous selectors, and start
it using the retained display image. Restore the Mac's saved previous default
profile and use its SSH tunnel if returning to the original access method.
Do not start the old software/proof stacks on the active access sockets.

This is a single-operator bench, not production multi-user authorization. VPN
paths and further monitors are owner-deferred. Certificate extension and a clean
host reboot now pass; backup restore, hard power recovery, CA migration and soak
remain separate gates. No Pi VPN, public exposure or marine feed was added.
