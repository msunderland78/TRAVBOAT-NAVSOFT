# Private browser access cleanup — 2026-12-05

The owner confirmed the original HTTPS entry worked well on iPad, including
scaling and certificate trust. They then selected port **7843**, reuse of the
BOATPI5 password, full-password HTTPS login plus the same VNC password, and
scaling as the website default. qtVlm remains on hold.

## Changes

- Parent NGINX now listens on the existing private IPv4 address at 7843; 443 is
  closed. No raw VNC port or public listener was added. The high-port service
  needs no Linux capabilities.
- HTTPS Basic login uses the BOATPI5 username and a SHA-512 crypt password hash.
  The owner explicitly extended `BOATPI5_PASSWORD` use beyond sudo for these
  two prompts. HTTPS checks the full password; legacy VNC checks its first eight
  characters. SSH remains keyed and TLS verification remains enabled.
- The VNC secret was updated in place to preserve the existing bind mount.
  Ignored mode-0600 Mac credential references now hold the selected password.
  No credential appears in URLs, frontend configuration or Git.
- Authenticated `defaults.json` supplies `{"resize":"scale"}` and `mandatory.json`
  is empty. The root redirects to `/vnc.html` without a query. Client preferences
  and URL settings may override the default. This applies to the private HTTPS
  entry; localhost browser access through SSH retains its own settings.

## Results and limits

Verified TLS requests on 7843 accepted the full password. Missing credentials
and a password with the same first eight characters but a wrong tail received
401 for the page, both settings files and WebSocket endpoint. Authenticated root
redirect and settings contents passed. The installed noVNC initialization code
reads these defaults before client overrides; no application image patch was needed.

Native SSH/VNC and HTTPS/WebSocket both authenticated with the new password and
reached the same 2048×1181 desktop. The previous VNC password was rejected. Port
443 refused connections. NGINX syntax, all four rendered configuration hashes,
empty capability sets, active services and both healthy containers passed.
Only the web service restarted/reloaded; app/web images and the application
session were retained. Existing authenticated native sessions were not forced off.

The certificate is unchanged, including its original 30-day expiry. A repeat
iPad check on the new port/login and iPhone use are not yet recorded; the full
mobile matrix remains deferred. No new chart, route, graphics, offline or
hardware acceptance is claimed by these protocol/configuration checks.

Private evidence is in `local/validation/2026-12-05-access-cleanup/`. The host's
private config backup retains the old config/unit/VNC credential; current URLs
and login references are in `local/navigation-test-access.env`. Parent
[ADR 0005](../../../../docs/decisions/0005-navigation-private-https-bench.md) and
[HTTPS operations](../../../../docs/operations/navigation-private-https.md)
own the service and rollback procedures.
