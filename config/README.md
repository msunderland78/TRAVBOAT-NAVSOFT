# Navigation configuration templates

Add reviewed, non-secret defaults and `*.env.example` files here as application
configuration is selected. Keep OpenCPN and qtVlm settings distinguishable.
No runtime values or endpoints have been selected by this scaffold.

Actual installation settings belong in ignored `local/`; credentials in
`secrets/`. The parent's `GLOBAL.env` is for tooling and selected connection
details, never a container `env_file`. Do not copy live application profiles into
source control without checking credentials, private positions, and chart paths.
