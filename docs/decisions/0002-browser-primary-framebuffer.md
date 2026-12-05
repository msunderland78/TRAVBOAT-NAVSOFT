# ADR 0002: use the primary framebuffer for browser access

- Date: 2026-12-05
- Status: Accepted for the isolated OpenCPN bench

## Context

After direct native TLS was introduced, the owner reported slow pan/zoom in both
Firefox and Chrome while TigerVNC stayed smooth. The browser's secondary
`x0vncserver` captured the primary X display again. Simultaneous region-update
measurements reproduced the difference; capture-rate tuning did not resolve it.
See [the measurements and deployment](../testing/2026-12-05-browser-performance.md).

## Decision

Keep the desktop image, primary X server, graphics settings and native TLS entry.
Use [the fast-web profile](../../deployment/compose/navigation-fast-web.yaml) to
replace only the browser container. noVNC consumes the primary framebuffer via
a small [protocol adapter](../../deployment/desktop/browser-vnc-bridge.py):

`browser → HTTPS/WSS → websockify → private Unix adapter → verified X509Plain → primary Xtigervnc`

noVNC 1.6.0 supports VeNCrypt Plain, but cannot negotiate the native X509Plain
transport directly. The adapter negotiates those two fixed protocol variants
and upgrades the upstream using Python's standard TLS implementation. It trusts
the mounted public native certificate, checks its name and validity, then relays
bytes in both directions with backpressure. Password authentication remains in
the primary TigerVNC/PAM service. The adapter does not parse or store credentials.

Plain authentication exists only inside the HTTPS/WebSocket transport and between
processes on an owner-only Unix socket. Production creates no adapter TCP port.
The native public entry still offers **X509Plain only**. Its certificate key and
PAM hash are not mounted into the web container. The internal network, non-root
UID, read-only root, dropped capabilities and scoped GPU permissions are retained.

The parent credential helper uses `NAV_BROWSER_AUTH=plain` to hand off the full
username/password after HTTPS verification. The child patches two noVNC UI
initialization sites to supply its existing username support. Mandatory settings
override URL/storage destinations and stay in memory. The patch fails on an
unexpected upstream source version. See parent
[ADR 0007](../../../../docs/decisions/0007-navigation-browser-primary-stream.md).

The supervisor fails the container if either websockify or the adapter dies.
Negotiation is bounded to 15 seconds and 16 simultaneous adapter clients; this
is not a 15-second lifetime limit on authenticated sessions. Health checks inspect
processes/sockets and verified HTTPS without repeated unauthenticated RFB probes.

## Consequences and validation

The owner confirms pan/zoom is **“Smooth again.”** The deployed browser measured
30.45 large region updates/s alongside native 31.85, compared with 19.59 browser
and 28.26 native before the change. These are protocol samples, not rendered FPS.
Actual Chrome reopened the chart without a second prompt. Full-password rejection,
TLS failures, destination pinning, in-memory initialization and runtime isolation
were tested. No OpenCPN restart or route edit was needed.

Browser scaling remains local by default. Because it now reaches the primary
server, an explicit `resize=remote` can change the shared desktop; retain one
resizing controller. The older secondary VncAuth server remains for legacy native
SSH access only. The tunneled localhost browser now uses the new web container:
it needs the full username/password manually, as it bypasses the parent handoff.

Certificate replacement must also recreate this web container so its mounted
public trust anchor follows the native server. Rollback restores the prior web
image and parent helper mode together; it need not restart the desktop. The test
record identifies private rollback files. Soak and recovery of this revised web
profile remain open; the earlier clean host reboot predates this change.

## Primary references

- [noVNC 1.6.0 RFB negotiation](https://raw.githubusercontent.com/novnc/noVNC/v1.6.0/core/rfb.js)
- [TigerVNC x0vncserver](https://tigervnc.org/doc/x0vncserver.html)
- [TigerVNC Xvnc security options](https://tigervnc.org/doc/Xvnc.html)
