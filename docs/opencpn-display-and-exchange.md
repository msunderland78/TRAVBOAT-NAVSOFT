# OpenCPN display and GPX exchange

## Planned speed in GPX

OpenCPN 5.14.2 omits route speed when it equals its built-in 5-knot default,
but initializes an imported route using the receiving application's configured
boat speed. With this bench's 6-knot boat default, an omitted 5 becomes 6.
The release's [export code](https://github.com/OpenCPN/OpenCPN/blob/Release_5.14.2/model/src/nav_object_database.cpp),
[route constructor](https://github.com/OpenCPN/OpenCPN/blob/Release_5.14.2/model/src/route.cpp)
and [default constant](https://github.com/OpenCPN/OpenCPN/blob/Release_5.14.2/model/include/model/route.h)
explain the observed behavior.

Confirm the intended route speed in Properties, export normally, then make the
speed explicit in a separate file before transfer. For this 5-knot bench route:

```sh
python3 scripts/gpx-route-speed.py /path/to/export.gpx /path/to/explicit-speed.gpx \
  --route BENCH-OPENCPN-01 --knots 5
```

Paths are placeholders. The helper preserves other XML content, refuses an
ambiguous route name, conflicting existing speed, or an existing output file,
and creates mode-0600 output. It never guesses speed or edits application state.
Check speed/estimated duration in the receiving application. Re-exporting from
unmodified OpenCPN can omit 5 again; use the helper on each relevant export.
This is a workaround, not a patched upstream application. Other applications
may not support OpenCPN-specific GPX metadata.

## Desktop sizing

The selected `fast-web-20261205` runtime retains the direct-native desktop,
starts at 1600×900 and permits resizing through primary native TLS and browser
connections. Browser local scaling remains the default. Only the legacy native
SSH secondary server has resizing disabled. The current Mac fills its
viewer at 2048×1182. See [direct access](direct-vnc.md) for the current profile.

The following display-layer settings describe the retained base/rollback profile;
do not redeploy it merely to reconnect. The base launcher defaults to the original
fixed 1600×900 policy. Set
`NAV_ACCEPT_RESIZE=1` in the private GPU settings to allow a controlling viewer
to request a different desktop size. `NAV_DESKTOP_GEOMETRY` selects startup
geometry, not each viewer's display scale.

`Dockerfile.display` adds only the revised launcher to the inspected existing
V3D image. Build with `--pull=false` and `--build-arg NAV_DISPLAY_BASE=<retained-tag>`
after verifying that tag's image ID; do not rebuild graphics packages to change
display policy. Select the resulting pinned image and source through the usual
private service settings. Keep the old image/settings for rollback.

The installed Mac TigerVNC 1.16.2 reports `RemoteResize` enabled by default in
`--help`; its Options dialog does not expose a resize checkbox. Reconnecting and
maximizing requested 2048×1182 successfully. Use one controlling viewer.
Full-screen/window changes should then request the
corresponding desktop dimensions. noVNC's `resize=remote` now reaches the primary
server and can resize the shared session. Prefer default `resize=scale` to fit the
existing desktop locally and preserve its aspect ratio; margins can remain when
screen proportions differ. These
settings are documented by [TigerVNC](https://tigervnc.org/doc/vncviewer.html)
and [noVNC](https://novnc.com/noVNC/docs/EMBEDDING.html).

Use local scaling on secondary/mobile viewers to avoid competing resize
requests. The parent private HTTPS entry now serves `defaults.json` with
`{"resize":"scale"}`, so `/` and `/vnc.html` need no resize query. This is a default:
saved browser settings and explicit URL options can override it. The SSH-tunneled
localhost entry bypasses this parent configuration and retains its own settings.
Larger desktop dimensions and UI/font scaling are separate choices;
retain the tested V3D/compositor/panning settings. Actual monitor and client
results belong in the session test record, not assumptions from these options.
