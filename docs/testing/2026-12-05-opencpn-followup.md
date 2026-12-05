# OpenCPN offline, display and browser follow-up — 2026-12-05

The owner requested continued OpenCPN work, postponed qtVlm, requested adaptive
monitor sizing and iPad/iPhone browser access without device SSH tunnels. Mobile
scope is connection/informal use, not the full usability matrix. The owner
accepts temporary self-signed certificate trust and has an internal CA for later.

## GPX speed and offline chart work

The 5-to-6-knot round-trip defect is explained by the 5.14.2 source: export omits
the built-in 5-knot value, while the route constructor uses the configured
6-knot boat default when no speed is supplied. The
[exchange guide](../opencpn-display-and-exchange.md) links the release code and
documents `scripts/gpx-route-speed.py`. This helper writes an explicit confirmed
speed into a separate GPX; it does not modify OpenCPN or its database.

Four focused tests pass for preservation of other route/waypoint XML, explicit
speed/idempotence, rejection of conflicting speeds, ambiguous/missing route names
and invalid numeric values. Applied the helper to the actual application export
with confirmed 5 knots. Imported a temporary distinct-GUID test copy through
OpenCPN, then verified all five names/order/coordinates (within GPX rounding),
5 knots and 19m13s in the database and Properties. It retained those values after
restart. Deleted only that temporary test copy through Route Manager; the
original and hidden import copy remain. Re-export from stock OpenCPN can omit
5 again: the workaround is required for each relevant transfer.

Both desktop and web containers had no external default route. TCP connections
to two external IPs failed with network unreachable, and external DNS resolution
failed. Restarted both existing services under that unchanged isolation; health
returned in about 9 seconds. Routes, selected preferences and all five chart/index
hashes persisted; internal canvas height changed from 825 to 849. SQLite quick
check passed, and the ENC chart and route Properties
rendered. Native RFB access worked; fresh noVNC HTML/JS/CSS requests were also
served locally through verified TLS. This proves the focused application/chart
startup without container WAN access. The host/Mac retained networking; full
site WAN-loss, host reboot and combined-software Step 09 are not claimed.

## Display change

`AcceptSetDesktopSize=0` in the original launcher prevented viewer resizing.
A runtime `vncconfig` change was rejected, so a small display-only image layer
adds configurable startup geometry and resize policy. All existing image layers,
packages, scoped render device and graphics settings are retained.

| Item | Selected value/result |
| --- | --- |
| Display source | `d3c6cf1db30c4e8bcb6214e709130eb7668f90eb` |
| Prior V3D source/base | `a2b1dde5540fb5d3a3cb7bf93edfafb6588c8da5` |
| Display image ID | `sha256:a051d4d2ac168dbff107a038e6f191804371933df74b284889bcf8050ea514a5` |
| Base image ID | `sha256:c10cf351f81f6afba91cebc77fdfef73d7dcf005406c5916740ef4d9ff18e311` |
| Web image | Unchanged, `sha256:72ff2bcf7b03de2f8600cd1aabd09e59e4ab336fa0db858e73a5ac33c9a89154` |
| Startup / policy | 1600×900; `NAV_ACCEPT_RESIZE=1` |
| Selection/recreation | Healthy in about 17 seconds; route and chart/index comparisons passed |
| Native viewer | Mac TigerVNC 1.16.2 reports `RemoteResize` enabled by default |
| Maximized result | Desktop changed to 2048×1182 and filled the current viewer without gray margins |
| Other physical monitors | Not independently exercised by automation |

The layer build used the inspected local base, no pull and no build-network
access. BuildKit warned that the required base argument has no default; the
argument was explicitly provided and the base ID checked. An initial overlapping
service-start request canceled the planned stop; the rollback restored the prior
selection. Retried the operations sequentially and verified the successful
selection. No host reboot or route loss occurred.

One controlling viewer should resize the shared desktop. Secondary/mobile
browsers use `resize=scale`, preserving aspect ratio without resizing the Mac's
desktop; different aspect ratios can still have margins. UI/font sizing and
performance on larger monitors remain separate choices, not new benchmark results.

## Private HTTPS entry

The parent now owns the private NGINX entry under
[ADR 0005](../../../../docs/decisions/0005-navigation-private-https-bench.md).
It reaches the same TLS Unix socket and VNC-authenticated desktop without a Mac
relay. Verified private-address listener, fresh assets, correct-password access
and wrong-password rejection through TLS WebSocket, and 403 rejection of a
non-permitted loopback source. Backend TLS verification remains on. No raw VNC
port or public/wildcard web listener was added; feeds/outputs remain disabled.

The service needed explicit temporary paths inside its writable runtime directory;
its first configuration test correctly rejected attempts to use read-only
`/var/lib/nginx`. A strict Python 3.14 TLS check also rejected the first leaf
certificate's missing Authority Key Identifier. Reissued it with AKI/SKI and
retested successfully, without disabling verification. Private trust uses a
temporary self-signed root and a matching server certificate, valid for 30 days;
the signing key remains on the Mac. The optional Apple trust profile contains
only the public root certificate, no management payload or private key.

The owner tried the supplied browser URL and reports: **“that website works
great ... it scales perfectly in the browser ... the certificate worked fine
too.”** This accepts the requested informal browser trial. The reply did not
identify which device/browser or whether the trust profile was installed; do not
invent separate iPad/iPhone results or a trust-installation procedure performed.
The full mobile matrix is deferred at the owner's request. VPN paths, IPv6,
internal-CA migration and production authorization remain open.

Private evidence and TLS material are under ignored
`local/validation/2026-12-05-opencpn-followup/`; the saved access file contains
the current direct-browser URL. Before display changes, backed up the database
and private service/image selectors. Rollback selectors are retained under the
host's `config/before-display-2026-12-05/`; restore them and restart only the
navigation service to return to the original fixed desktop. Parent HTTPS can be
stopped independently, leaving native SSH access available.

Validation: both repository scaffold checks and whitespace checks passed; four
GPX tests passed. The installed NGINX config and unit hash-match their rendered
reviewed templates. These source checks are separate from the live bench tests.
