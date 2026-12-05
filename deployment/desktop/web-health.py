"""Verify the local TLS endpoint and backend name without failed VNC logins."""
import os
from pathlib import Path
import socket
import ssl

context = ssl.create_default_context(cafile="/run/secrets/web-cert")
with socket.socket(socket.AF_UNIX) as connection:
    connection.settimeout(3)
    connection.connect("/run/access/web.sock")
    with context.wrap_socket(connection, server_hostname="localhost") as secured:
        secured.sendall(b"GET /vnc.html HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n")
        assert b"200 OK" in secured.recv(1024)
# Reading an RFB banner then disconnecting counts toward TigerVNC's security
# failure blacklist. Never use an unauthenticated RFB connection as a heartbeat.
# Desktop process/X health is checked separately; authenticated end-to-end
# interaction belongs to the acceptance test, not a recurring probe.
socket.getaddrinfo(os.environ.get("NAV_VNC_HOST", "desktop-probe"), 5901, type=socket.SOCK_STREAM)
if os.environ.get("NAV_FAST_WEB") == "1":
    pids = Path('/tmp/web-pids').read_text().splitlines()
    assert len(pids) == 2
    for pid in pids:
        os.kill(int(pid), 0)
    assert Path('/tmp/browser-vnc.sock').is_socket()
    assert Path('/run/native/direct-vnc.sock').is_socket()
