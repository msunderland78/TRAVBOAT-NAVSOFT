#!/usr/bin/env bash
set -euo pipefail
umask 077
python3 /usr/local/bin/initialize-opencpn-profile.py
exec /usr/bin/opencpn --no_opengl
