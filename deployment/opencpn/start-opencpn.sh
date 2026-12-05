#!/usr/bin/env bash
set -euo pipefail
umask 077
python3 /usr/local/bin/initialize-opencpn-profile.py
case "${NAV_OPENCPN_OPENGL:-0}" in
    0) exec /usr/bin/opencpn --no_opengl ;;
    1) exec /usr/bin/opencpn ;;
    *) printf 'NAV_OPENCPN_OPENGL must be 0 or 1\n' >&2; exit 1 ;;
esac
