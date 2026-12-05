#!/usr/bin/env bash
set -euo pipefail
mapfile -t desktop_pids < "$XDG_RUNTIME_DIR/pids"
expected=2
[[ "${NAV_DIRECT_VNC:-0}" != 1 ]] || expected=3
[[ ${#desktop_pids[@]} == "$expected" ]]
kill -0 "${desktop_pids[@]}"
if [[ "$expected" == 3 ]]; then
    test -S /run/access/direct-vnc.sock
    test -S /run/access/vnc.sock
fi
xdpyinfo >/dev/null
