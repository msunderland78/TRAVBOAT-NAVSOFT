#!/usr/bin/env bash
set -euo pipefail
mapfile -t desktop_pids < "$XDG_RUNTIME_DIR/pids"
[[ ${#desktop_pids[@]} == 2 ]]
kill -0 "${desktop_pids[@]}"
xdpyinfo >/dev/null
