# OpenCPN deployment assets

## Package preparation — 2026-12-04 local / December 5 UTC

The [official download page](https://opencpn.org/OpenCPN/info/downloadopencpn.html)
lists stable OpenCPN 5.14.2 and directs Ubuntu users to the OpenCPN PPA.
[package-selection.json](package-selection.json) records the selected ARM64
`opencpn` and architecture-independent `opencpn-data` artifacts at
`1:5.14.2+dfsg-1~bpo26.04~1~ppa1` for Ubuntu 26.04 (resolute). This is an
artifact selection, not a complete dependency lock or tested application image.

Downloads used HTTPS verification. The archive signing fingerprint was read from
the [Launchpad API](https://api.launchpad.net/1.0/~opencpn/+archive/ubuntu/opencpn).
Existing Pi GnuPG tools checked the signed InRelease in a temporary user-owned
directory; neither sudo nor installation was needed. The first verification
stopped because a second signature's public key was missing. Both signatures
verified after obtaining that additional key, with the original Launchpad API
fingerprint still required. The signed index digest, both package sizes and
SHA-256 values matched. Package headers identify ARM64/all respectively; `file`
identified `/usr/bin/opencpn` as an AArch64 ELF binary. Temporary Pi files were
removed. No OpenCPN executable or package maintainer script was run.

Raw metadata, packages and both verification attempts remain in ignored
`local/validation/2026-12-05-opencpn/`. Dependencies include wxWidgets 3.2, GTK3,
Mesa/OpenGL and WebKit through the wx webview library. Their resolution, versions,
image size and runtime behavior must still be checked during the build.
Use a repository-scoped keyring and APT `Signed-By`; do not disable signatures.

Upstream [LICENSING](https://github.com/OpenCPN/OpenCPN/blob/master/LICENSING)
identifies GPL-2.0-or-later project code with several third-party licenses.
Preserve the packaged copyright file and its referenced license texts. The
inspected package copyright SHA-256 is
`515396bdf1b4a4cfd76396737bb1e04ca5b608b522a5a645381082239e23216f`.
Third-party package/plugin/chart obligations remain distinct. Binaries are not
committed or distributed in this repository.

## Chart fixture prepared for the owner's cruising area

The owner selected Traverse City, Michigan / Great Lakes. Downloaded directly
from the [NOAA ENC catalog](https://charts.noaa.gov/ENCs/ENCs.shtml) over HTTPS,
the 09 Coast Guard District archive contains 955 base cells, including Traverse
City and Grand Traverse Bay. Its 54,171,609-byte snapshot has SHA-256
`911894c398a266254b150714816d30db3d9d7b26ff93901bdc2a73cc5b538a0c`.
ZIP CRC checks passed; chart rendering and actual coverage remain untested.

For the first indexing/pan/zoom test, four individual exchange sets were also
downloaded and verified for ZIP integrity. Keep each set's updates and ancillary
files together; do not copy only its `.000` file.

| Cell | Catalog description | Edition.update | Compilation scale |
| --- | --- | --- | --- |
| US5MI57M | Grand Traverse Bay, Traverse City | 8.1 | 1:12,000 |
| US4MI2KQ | Grand Traverse Bay, West Arm | 1.2 | 1:90,000 |
| US4MI2KR | Grand Traverse Bay, East Arm | 1.0 | 1:90,000 |
| US4MI2LR | Grand Traverse Bay | 1.2 | 1:90,000 |

Archives, extracted sets, retrieval dates, per-file archive digests, catalog
and agreement are retained in ignored `charts/noaa-great-lakes/2026-12-05/`
and the validation directory above. The focused sets are under `traverse-city/`;
use only those initially, then separately measure indexing the larger set.
The recorded hashes identify this bench snapshot, not future chart updates.
NOAA permits downloading and use under its
[ENC agreement](https://charts.noaa.gov/ENCs/ENC_Agreement.shtml), which also
describes update responsibility and redistribution restrictions. This is an
offline bench fixture; Canadian-water coverage is not established by this set.
Attribution: Office of Coast Survey (2001), NOAA Electronic Navigational Charts,
National Oceanic and Atmospheric Administration, accessed 2026-12-05,
[dataset DOI](https://doi.org/10.25923/jyyk-j845).

## Next execution step

The [Mac-only transport checkpoint](../../docs/testing/2026-12-04-desktop-probe.md)
now supports the first single-operator application bench; full G1 remains open.
Build the OpenCPN desktop using the proved
non-root, software-rendered, isolated desktop/access pattern with its own durable
HOME and read-only chart mounts. Record the resolved dependency manifest, actual
image digest and About-dialog version. Autostart must not download packages or
charts. Keep all inputs, plugins that contact live services, and outputs disabled.
Exercise chart display, five-waypoint route editing/export/import, application
restart and container recreation before adding qtVlm. OpenCPN is not installed
yet; no chart rendering, route or application persistence result is claimed.

The Dockerfile extends the retained desktop image
`travboat/navigation-desktop:probe-00f21adf8c09dc7871102253633dd2ebb3dd1ce6`.
Before building, require its local ID to equal
`sha256:939d71736e09b21648b0c8353417549c880164e5612433ccf2c5d1e648ead25f`.
The PPA key file contains public keys only. Signed APT metadata plus the selected
package digests are checked during build. The full installed manifest is retained
in `/usr/local/share/navigation/packages.tsv`; dependencies remain recorded,
not completely locked. The root build context permits only listed build assets.

`deployment/compose/navigation.yaml` uses its own application HOME, read-only
chart directory, writable `/exchange`, internal network and the existing private
socket/TLS boundary. Copy `config/opencpn.env.example` to ignored installation
storage and fill only inspected paths. Stop the proof before reusing its sockets.
The parent's new `navigation.service` selects a separate Compose project; it must
not run alongside the proof when sharing the same access sockets.

Xfce autostarts OpenCPN with OpenGL disabled initially. A new profile has no
data connections and points to `/charts/traverse-city`. Existing settings are
preserved; a nonempty data-connection configuration refuses the bench launch.
The health check covers X/session and application process existence, not GUI
responsiveness. Closing OpenCPN leaves its desktop available but makes the
application health check fail until reopened. Shutdown requests a normal app
quit before ending Xfce/X; runtime validation of that behavior is still pending.
