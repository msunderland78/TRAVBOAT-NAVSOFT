#!/usr/bin/env bash
set -euo pipefail
umask 077
python3 /usr/local/bin/initialize-opencpn-profile.py
if [[ "${NAV_REQUIRE_V3D:-0}" == 1 ]]; then
    # On this Xvnc/V3D stack, compositing intermittently prevents the wxGTK
    # graphics probe from acquiring a current context. Set this before probing.
    if xfconf-query -c xfwm4 -p /general/use_compositing >/dev/null 2>&1; then
        xfconf-query -c xfwm4 -p /general/use_compositing -s false
    else
        xfconf-query -c xfwm4 -p /general/use_compositing -n -t bool -s false
    fi
fi
touch /tmp/navigation-app-started
case "${NAV_OPENCPN_OPENGL:-0}" in
    0) exec /usr/bin/opencpn --no_opengl ;;
    1) exec /usr/bin/opencpn ;;
    *) printf 'NAV_OPENCPN_OPENGL must be 0 or 1\n' >&2; exit 1 ;;
esac
