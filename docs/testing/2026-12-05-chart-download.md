# Chart Downloader internet access — 2026-12-05

The owner reported that Chart Downloader could not download the Lake Michigan
catalog, then explicitly requested normal internet access, stating that BOATPI5
will always be behind a firewall. The former offline-only desktop network is no
longer the desired steady-state configuration. All marine inputs/replay/outputs
remain disabled.

## Cause and correction

The visible error named NOAA's `13Region_ENCProdCat.xml`. OpenCPN logged
`Couldn't resolve host name`. The host reached verified public HTTPS, but the
desktop had only the internal `nav-gpu-bench_bench` bridge, no default route and
failed external DNS. This was the intentional bench network configuration, not
an observed NOAA outage, plugin installation failure or certificate problem.

New [navigation-online.yaml](../../deployment/compose/navigation-online.yaml)
preserves the existing fast-web desktop/browser configuration and adds a normal
Docker bridge to the desktop, with `gw_priority: 1`. Docker chooses its subnet;
no address or interface was guessed. The internal display bridge remains shared
with the browser helper. No download allowlist, proxy or outbound firewall rule
was added. Upstream firewall policy remains owner-managed.

Selected runtime release is `online-20261205`, with the new Compose profile and
the existing `config/opencpn-fast-web.env`. Both images remain exactly:

- Desktop: `sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96`.
- Web: `sha256:6d2d46a8bb78ffe47cf8fa2f1009f99e5ebaec98633cada2aa0d4a7b23a21dc2`.

The profile was validated against the previous rendered configuration: only the
desktop network attachment and release build-context path differed. Compose
created the network with `--no-recreate`, then it was attached to the running
desktop. Neither container nor app restarted; IDs, images, start times and PIDs
matched. Parent `/etc/travboat/navigation.env` selects the new profile for future
starts. A subsequent normal Compose reconciliation may recreate containers to
adopt their new definition; persistent HOME/charts/exchange are unchanged.

Initial preflight caught nested-extends path resolution and a validation script
assuming Compose retained an explicit `internal: false` field. Both were corrected
before any network or running-container change. The selected profile follows the
existing one-level extends pattern and validates successfully.

## Results

| Check | Observed result |
| --- | --- |
| Desktop internet | Default route present, public DNS resolves, verified HTTPS to the exact NOAA catalog returns 200 and valid XML (429,967 bytes). |
| Actual plugin | Update succeeded; Download Charts displays **195 charts total, 0 updated, 195 new**. No bulk chart download was initiated by the agent. |
| Persistent downloads | Catalog saved in `~/Charts/ENC/US_REGION13` within durable HOME. Apply recorded that chart directory alongside the original read-only bench charts. |
| Live navigation state | Every route/mark/track row and all original chart/exchange files match the pre-change snapshot; data connections remain empty. |
| Existing access | Both containers healthy; private 5901/7843/445 listeners retained; no Docker-published ports or raw 6080 listener added. Native framebuffer and HTTPS/full-password/WebSocket handoff checks pass. |
| Persistence limits | Selected Compose/boot configuration is verified. No new host reboot, recreate, WAN-loss campaign or soak was run. |

Downloaded catalog SHA-256:
`9279e29e59876b17e5c986cefa7e1e2a9a6eee548eb9c260ecd983b38b21ad22`.
Profile SHA-256:
`370eab06a68824ab6ccd304ecb70de11734d0677265d31adb2642de588c5dd5a`.
Private evidence/screenshots are in `local/validation/2026-12-05-chart-download/`.
The previous selector/container inventory is retained under host private
`config/online-before-20261205/`; the previous release was not modified.

For an intentional diagnostic rollback, disconnect the desktop from the new
internet bridge and restore the saved selector. Do not do this as routine cleanup:
it deliberately restores the download failure and contradicts the owner's normal
internet preference. Offline usability remains a WAN-loss test, not a standing
restriction on chart/plugin downloads.

## Operator continuation

Use **Options → Charts → Chart Downloader**, select a catalog and **Update**.
In **Download Charts**, select the wanted charts and download them. Keep downloaded
charts in the configured persistent HOME path; the original `/charts/traverse-city`
mount remains read-only. A catalog is the chart index, not the chart data itself.
Coverage/preferences remain owner-managed.

Sources: [OpenCPN Chart Downloader](https://www.opencpn.org/wiki/dokuwiki/doku.php?id=opencpn:manual_basic:quick_start_guide:chart_installation:chartdownloader),
[Docker networking/default gateways](https://docs.docker.com/engine/network/),
[Compose networks](https://docs.docker.com/reference/compose-file/networks/).

Repository checks passed in both projects, including documentation links,
exclusions, five exchange-helper tests, four parent tests and shell syntax. The
five existing browser unit tests skipped on the Mac without their optional
dependency; the actual verified-HTTPS/full-password/WebSocket handoff regression
checks passed. No browser code or image changed in this unit.
