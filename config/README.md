# Navigation configuration templates

[direct-vnc.env.example](direct-vnc.env.example) adds native certificate/PAM
settings. [fast-web.env.example](fast-web.env.example) adds the selected browser
image/base and verified native certificate name. Merge these into private reviewed
settings; never copy `GLOBAL.env` as a container environment. The parent helper
must use `NAV_BROWSER_AUTH=plain` with `navigation-fast-web.yaml`; retain `vnc`
mode only with the prior browser image.

Add reviewed, non-secret defaults and `*.env.example` files here as application
configuration is selected. Keep OpenCPN and qtVlm settings distinguishable.
[navigation.env.example](navigation.env.example) documents safe placeholders for
the tested desktop proof. Actual source/storage/socket/secret settings are private;
no host TCP port is published. [opencpn.env.example](opencpn.env.example) supplies
application placeholders; [opencpn-v3d.env.example](opencpn-v3d.env.example) adds
inspected GPU permissions. Feed settings remain disabled.

[navigation-exchange.json.example](navigation-exchange.json.example) documents
the keyed-SSH file helper's inspected host exchange path and desktop UID/GID. Copy
only reviewed values into ignored `local/navigation-exchange.json`; the
[file guide](../docs/opencpn-file-management.md) explains GPX transfer and backup
download. It does not import files into OpenCPN.

Actual installation settings belong in ignored `local/`; credentials in
`secrets/`. The parent's `GLOBAL.env` is for tooling and selected connection
details, never a container `env_file`. Do not copy live application profiles into
source control without checking credentials, private positions, and chart paths.
