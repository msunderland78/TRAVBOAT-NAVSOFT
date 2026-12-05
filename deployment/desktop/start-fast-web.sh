#!/usr/bin/env bash
set -euo pipefail
umask 077
test -S /run/native/direct-vnc.sock
test -s /run/secrets/native-cert
test -n "${NAV_NATIVE_TLS_NAME:-}"
rm -f /tmp/browser-vnc.sock /run/access/web.sock
bridge_pid= web_pid=
cleanup() {
    trap - EXIT TERM INT
    [[ -z "$web_pid" ]] || kill -TERM "$web_pid" 2>/dev/null || true
    [[ -z "$bridge_pid" ]] || kill -TERM "$bridge_pid" 2>/dev/null || true
    wait 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 0' TERM INT
python3 /usr/local/bin/browser-vnc-bridge.py \
    --listen-unix /tmp/browser-vnc.sock \
    --upstream-unix /run/native/direct-vnc.sock \
    --certificate /run/secrets/native-cert \
    --server-name "$NAV_NATIVE_TLS_NAME" &
bridge_pid=$!
for _ in {1..50}; do
    [[ ! -S /tmp/browser-vnc.sock ]] || break
    kill -0 "$bridge_pid"
    sleep 0.1
done
test -S /tmp/browser-vnc.sock
/usr/bin/websockify --ssl-only --cert=/run/secrets/web-cert \
    --key=/run/secrets/web-key --web=/usr/share/novnc \
    --unix-listen=/run/access/web.sock --unix-listen-mode=0600 \
    --unix-target=/tmp/browser-vnc.sock &
web_pid=$!
printf '%s\n' "$bridge_pid" "$web_pid" > /tmp/web-pids
wait -n "$bridge_pid" "$web_pid" || true
exit 1
