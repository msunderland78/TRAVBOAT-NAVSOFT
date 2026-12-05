# Single browser login — 2026-12-05

The owner requested automatic VNC authentication after the existing full-password
HTTPS login. The parent now implements this through noVNC's supported dynamic
mandatory settings, with automatic connection and local scaling as defaults.
The URL, certificate and passwords are unchanged.

NGINX verifies the complete BOATPI5 password before passing that request through
a mode-0600 Unix socket to `navigation-credentials.service`. The helper returns
only the first eight characters needed by VNC, in memory with `Cache-Control:
no-store`. It reads no credential file, adds no TCP listener or package, and
uses the host's existing Python 3.14.4. Destination settings and CSP keep the
automatic connection on this entry. Neither page files nor URLs contain secrets.
Native VNC and the localhost browser path retain their normal SSH/password flow.

## Verification

- Verified TLS requests reject missing credentials and passwords with correct
  first eight characters but an incorrect tail. Spoofing the authenticated-user
  header cannot bypass NGINX; NGINX overwrites it after authentication.
- Authenticated handoff returns only the needed VNC prefix, never the full
  password tail. Responses are non-cacheable and provide no cross-origin access.
  The returned credential authenticated the actual HTTPS/WebSocket desktop at
  2048×1181. Native SSH/VNC also still passes; port 443 remains closed.
- The installed noVNC setting initializers were executed with synthetic
  credentials and hostile URL/stored destination overrides. Mandatory password
  and destination settings won; scale/autoconnect defaults applied, with no
  persistent browser-storage writes. This is a JavaScript component check, not
  a simulated claim of a physical browser test.
- Three parent helper tests pass for malformed/unverified requests, minimal
  disclosure and silent error responses. NGINX syntax, helper readiness,
  owner-only directory/socket permissions and active/enabled service checks pass.
  Both containers retained their image IDs, start times and healthy state.
- Mac UI automation stopped after repeated Firefox tab-focus interference. The
  owner then confirmed **“Opens without a second prompt.”** This accepts the
  requested flow; the reply did not identify iPad versus Firefox separately.

No OpenCPN/container restart or image rebuild occurred. The earlier two-prompt
[cleanup record](2026-12-05-access-cleanup.md) is historical. Only the new helper
started and NGINX reloaded. No feeds, routes, graphics or hardware settings changed.

Private evidence and rendered source hashes are in
`local/validation/2026-12-05-single-login/`; rollback restores the previous private
web config/unit/defaults/empty mandatory file before disabling the helper.
The parent [operations record](../../../../docs/operations/navigation-private-https.md)
and [ADR 0005](../../../../docs/decisions/0005-navigation-private-https-bench.md)
own installation and rollback. The original 30-day certificate expiry and wider
recovery/client acceptance work remain open.
