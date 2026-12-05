#!/usr/bin/env bash
set -euo pipefail
/usr/local/bin/desktop-health.sh
pgrep -x opencpn >/dev/null
