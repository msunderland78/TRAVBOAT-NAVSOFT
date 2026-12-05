#!/usr/bin/env bash
set -euo pipefail
umask 077
test -s /run/secrets/vnc-password
test -w "$HOME"
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/.config"
chmod 700 "$XDG_RUNTIME_DIR"
rm -f /run/access/vnc.sock
touch "$XAUTHORITY"
xauth -f "$XAUTHORITY" add "$DISPLAY" MIT-MAGIC-COOKIE-1 "$(python3 -c 'import secrets; print(secrets.token_hex(16))')"

x_pid= session_pid=
cleanup() {
    trap - TERM INT EXIT
    if [[ -x /usr/local/bin/stop-navigation-app ]]; then
        /usr/local/bin/stop-navigation-app || true
    fi
    # Give the session a chance to save before its X server disappears.
    if [[ -n "$session_pid" ]]; then
        kill -TERM "$session_pid" 2>/dev/null || true
        for _ in {1..10}; do
            kill -0 "$session_pid" 2>/dev/null || break
            sleep 1
        done
    fi
    [[ -z "$x_pid" ]] || kill -TERM "$x_pid" 2>/dev/null || true
    wait 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 0' TERM INT
vnc_graphics=()
if [[ -n "${NAV_RENDER_NODE:-}" ]]; then
    test -c "$NAV_RENDER_NODE"
    test -r "$NAV_RENDER_NODE" && test -w "$NAV_RENDER_NODE"
    vnc_graphics=(-rendernode "$NAV_RENDER_NODE")
fi
geometry="${NAV_DESKTOP_GEOMETRY:-1600x900}"
resize="${NAV_ACCEPT_RESIZE:-0}"
[[ "$geometry" =~ ^[1-9][0-9]{2,3}x[1-9][0-9]{2,3}$ ]] || {
    printf '%s\n' 'Invalid NAV_DESKTOP_GEOMETRY' >&2; exit 1;
}
[[ "$resize" == 0 || "$resize" == 1 ]] || {
    printf '%s\n' 'NAV_ACCEPT_RESIZE must be 0 or 1' >&2; exit 1;
}
Xtigervnc "$DISPLAY" -geometry "$geometry" -depth 24 -nolisten tcp \
    "${vnc_graphics[@]}" \
    -auth "$XAUTHORITY" -rfbport 5901 -localhost no \
    -rfbunixpath /run/access/vnc.sock -rfbunixmode 0600 \
    -SecurityTypes VncAuth -PasswordFile /run/secrets/vnc-password \
    -AlwaysShared -AcceptSetDesktopSize="$resize" \
    -MaxDisconnectionTime=0 -MaxConnectionTime=0 -MaxIdleTime=0 -IdleTimeout=0 &
x_pid=$!
for _ in {1..30}; do
    xdpyinfo >/dev/null 2>&1 && break
    kill -0 "$x_pid"
    sleep 1
done
xdpyinfo >/dev/null
if [[ "${NAV_REQUIRE_V3D:-0}" == 1 ]]; then
    glxinfo -B > /tmp/navigation-renderer.txt
    cat /tmp/navigation-renderer.txt
    grep -Eq '^OpenGL renderer string: V3D([[:space:]]|$)' /tmp/navigation-renderer.txt
fi
dbus-run-session -- xfce4-session &
session_pid=$!
printf '%s\n' "$x_pid" "$session_pid" > "$XDG_RUNTIME_DIR/pids"
# Any unexpected exit fails the container; Compose permits only three retries.
wait -n "$x_pid" "$session_pid" || true
exit 1
