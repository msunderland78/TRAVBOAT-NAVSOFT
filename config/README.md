# Navigation configuration templates

Add reviewed, non-secret defaults and `*.env.example` files here as application
configuration is selected. Keep OpenCPN and qtVlm settings distinguishable.
[navigation.env.example](navigation.env.example) documents safe placeholders for
the tested desktop proof. Actual source/storage/socket/secret settings are private;
no host TCP port is published. Application/feed settings are not selected yet.

Actual installation settings belong in ignored `local/`; credentials in
`secrets/`. The parent's `GLOBAL.env` is for tooling and selected connection
details, never a container `env_file`. Do not copy live application profiles into
source control without checking credentials, private positions, and chart paths.
