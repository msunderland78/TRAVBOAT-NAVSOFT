#!/usr/bin/env bash
set -euo pipefail
/usr/local/bin/desktop-health.sh
pgrep -x opencpn >/dev/null
if [[ "${NAV_REQUIRE_V3D:-0}" == 1 ]]; then
    grep -Eq '^OpenGL renderer string: V3D([[:space:]]|$)' /tmp/navigation-renderer.txt
fi
# A live process can stall before showing a window. Only managed, mapped
# application windows count; this is still not a GUI responsiveness test.
for window in $(xprop -root _NET_CLIENT_LIST | sed 's/.*# //; s/,//g'); do
    if xprop -id "$window" WM_CLASS 2>/dev/null | grep -Eq '"(Opencpn|opencpn)"'; then
        exit 0
    fi
done
exit 1
