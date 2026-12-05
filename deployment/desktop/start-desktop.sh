#!/usr/bin/env bash
set -euo pipefail
umask 077
test -s /run/secrets/vnc-password
test -w "$HOME"
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/.config"
chmod 700 "$XDG_RUNTIME_DIR"
rm -f /run/access/vnc.sock /run/access/direct-vnc.sock
touch "$XAUTHORITY"
xauth -f "$XAUTHORITY" add "$DISPLAY" MIT-MAGIC-COOKIE-1 "$(python3 -c 'import secrets; print(secrets.token_hex(16))')"

x_pid= session_pid= bridge_pid=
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
    [[ -z "$bridge_pid" ]] || kill -TERM "$bridge_pid" 2>/dev/null || true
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
vnc_access=(-rfbport 5901 -localhost no -rfbunixpath /run/access/vnc.sock
    -SecurityTypes VncAuth -PasswordFile /run/secrets/vnc-password)
if [[ "${NAV_DIRECT_VNC:-0}" == 1 ]]; then
    [[ "${NAV_DIRECT_VNC_USER:-}" =~ ^[a-z_][a-z0-9_-]*$ ]] || {
        printf '%s\n' 'Invalid NAV_DIRECT_VNC_USER' >&2; exit 1;
    }
    for secret in direct-vnc-cert direct-vnc-key direct-vnc-users; do
        test -s "/run/secrets/$secret" && test -r "/run/secrets/$secret"
    done
    # The public-facing native endpoint offers certificate-verified TLS only.
    # PAM checks a dedicated hash file, without host shadow/root privileges.
    vnc_access=(-rfbport -1 -rfbunixpath /run/access/direct-vnc.sock
        -SecurityTypes X509Plain -PAMService navigation
        -PlainUsers "$NAV_DIRECT_VNC_USER"
        -X509Cert /run/secrets/direct-vnc-cert -X509Key /run/secrets/direct-vnc-key)
fi
Xtigervnc "$DISPLAY" -geometry "$geometry" -depth 24 -nolisten tcp \
    "${vnc_graphics[@]}" \
    -auth "$XAUTHORITY" "${vnc_access[@]}" -rfbunixmode 0600 \
    -AlwaysShared -AcceptSetDesktopSize="$resize" \
    -MaxDisconnectionTime=0 -MaxConnectionTime=0 -MaxIdleTime=0 -IdleTimeout=0 &
x_pid=$!
for _ in {1..30}; do
    xdpyinfo >/dev/null 2>&1 && break
    kill -0 "$x_pid"
    sleep 1
done
xdpyinfo >/dev/null
if [[ "${NAV_DIRECT_VNC:-0}" == 1 ]]; then
    # noVNC cannot negotiate X509Plain. Share the same X display on the isolated
    # Compose network and legacy SSH socket. Neither is published on the host.
    # Only the primary native viewer changes resolution; browsers scale locally.
    x0vncserver -display "$DISPLAY" -rfbport 5901 -localhost no \
        -rfbunixpath /run/access/vnc.sock -rfbunixmode 0600 \
        -SecurityTypes VncAuth -PasswordFile /run/secrets/vnc-password \
        -AlwaysShared -AcceptSetDesktopSize=0 \
        -MaxDisconnectionTime=0 -MaxConnectionTime=0 -MaxIdleTime=0 -IdleTimeout=0 &
    bridge_pid=$!
fi
if [[ "${NAV_REQUIRE_V3D:-0}" == 1 ]]; then
    glxinfo -B > /tmp/navigation-renderer.txt
    cat /tmp/navigation-renderer.txt
    grep -Eq '^OpenGL renderer string: V3D([[:space:]]|$)' /tmp/navigation-renderer.txt
fi
dbus-run-session -- xfce4-session &
session_pid=$!
desktop_pids=("$x_pid" "$session_pid")
[[ -z "$bridge_pid" ]] || desktop_pids+=("$bridge_pid")
printf '%s\n' "${desktop_pids[@]}" > "$XDG_RUNTIME_DIR/pids"
# Any unexpected exit fails the container; Compose permits only three retries.
wait -n "${desktop_pids[@]}" || true
exit 1
