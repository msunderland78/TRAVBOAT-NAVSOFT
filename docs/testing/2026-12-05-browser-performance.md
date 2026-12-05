# Browser pan/zoom recovery — 2026-12-05

The owner reported slow pan/zoom in Firefox and Chrome, with native TigerVNC
still smooth. After the change and a requested hard refresh, the owner answered
**“Smooth again.”** qtVlm remains on hold; all feeds, replay and outputs remain off.

## Diagnosis and measurements

The Pi was lightly loaded (about 2% CPU, 1 GB of 15 GB RAM, 54.5°C, 2.4 GHz).
Actual V3D, compositor-off, 1600×900 and the established OpenCPN settings were
intact. Chrome used normal noVNC quality 6/compression 2/local scaling. The extra
secondary X-display capture introduced for browser compatibility was the
measured bottleneck. Lower polling interval/higher capture CPU allowance did not
fix it. Disabling framebuffer comparison increased traffic without matching the
primary stream; those probe settings were not adopted.

Concurrent clients requested raw incremental updates of the same 400×240 region
during scripted chart pans. Updates exceeding 10,000 pixels were counted. This
controls the input/region, but measures RFB delivery rather than displayed browser
FPS; simultaneous probes add load. No timed zoom or full-device matrix is claimed.

| Run | Native updates/s | Existing browser updates/s | New path updates/s |
| --- | ---: | ---: | ---: |
| Baseline | 28.26 | 19.59 | — |
| Private adapter comparison | 26.36 | 18.28 | 26.11 |
| Deployed HTTPS path | 31.85 | — | 30.45 |

The final run lasted 12.087 seconds without protocol errors. Median update gaps
were 30.35 ms native / 30.82 ms browser; p95 46.64 / 53.06 ms. Actual Chrome
hard-refreshed, automatically authenticated and visibly displayed the chart.
The owner subsequently confirmed smooth panning and zooming.

## Deployed change

See [ADR 0002](../decisions/0002-browser-primary-framebuffer.md). The selected
release is `fast-web-20261205`, profile `navigation-fast-web.yaml`, private settings
`config/opencpn-fast-web.env`, Compose project `nav-gpu-bench`. It layers the adapter,
supervisor, health check and two noVNC initialization edits onto the retained web
image; no packages were downloaded/upgraded. Parent helper mode is now `plain`.

| Component | Image ID |
| --- | --- |
| Desktop, preserved | `sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96` |
| Web, selected | `sha256:6d2d46a8bb78ffe47cf8fa2f1009f99e5ebaec98633cada2aa0d4a7b23a21dc2` |
| Web, retained rollback | `sha256:72ff2bcf7b03de2f8600cd1aabd09e59e4ab336fa0db858e73a5ac33c9a89154` |

Only the web container was recreated (healthy in 7.0 seconds). Desktop container
`b435a4f7c80d`, its start time and OpenCPN PID 1345 stayed unchanged. Native 5901,
HTTPS 7843, source policies, certificates and graphics/device settings were retained.
Port 443 remains closed. The first deployment attempt stopped at Compose validation
before changing services; replacing nested `extends` with direct base inheritance
fixed its path resolution. Final rendered configuration and deployed source hashes
were checked against the working source.

## Checks and limits

- Child and parent `make check` and `git diff --check` pass.
- Five TLS adapter tests passed in desktop Python 3.12 and the actual web image's
  Python 3.14.4, including 1 MiB bidirectional transport, wrong-name/untrusted-cert
  rejection before frontend negotiation, bad protocol version and client limit.
  The image test ran non-root with no network, read-only root and no capabilities.
  Mac Python 3.9 skips these tests explicitly; it is not a target-runtime pass.
- HTTPS rejects missing credentials and a password with the correct first eight
  characters but wrong ending. With valid HTTPS auth, the primary VNC/PAM path
  independently rejects the same wrong-tail password; valid full login succeeds.
- Page/defaults/handoff/WSS, same-origin destination pinning, `no-store`, no CORS,
  forged-header handling, local scaling and served username patch passed.
  Synthetic execution of served noVNC setting functions proved mandatory login/
  destination precedence over URL/storage values with zero persistent writes.
- Both containers and four parent services are healthy/active. The web container
  has only backend TLS key/cert and public native cert, no native key/PAM hashes,
  no published ports; native socket mount is read-only. An unrelated host user
  cannot access the helper socket. No static credential JSON exists.
- Private comparison processes/socket/tunnel were removed. No application restart,
  route/object edit, chart preference change, new mobile trial or soak occurred.

Evidence is ignored under `local/validation/2026-12-05-browser-performance/`.
`final-audit.txt` records final runtime/source hashes; `source-hashes.json` records
the original staged archive and predates the Compose-only correction. The server
release contains the corrected Compose file. Documentation added afterward does
not imply an additional runtime redeployment.

## Rollback

Private `config/fast-web-before-20261205/` on the host contains the previous parent
selector, direct-native settings, credential helper and its systemd unit. Restore
the helper/unit and reload/restart that helper, then use the retained direct-native
release/settings to recreate **only `opencpn-web`**, with `--no-deps --no-build
--pull never`. Restore the previous selector. Do not start another Compose project
on these sockets or restart the desktop just to roll back the web path. Refresh
browser clients after a switch. Rollback was prepared; it was not exercised after
the successful deployment. Renewed certificates remain in place.
