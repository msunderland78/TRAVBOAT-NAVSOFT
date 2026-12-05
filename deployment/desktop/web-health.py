"""Verify the pinned local TLS endpoint and the fixed VNC backend."""
import socket
import ssl
import urllib.request

context = ssl.create_default_context(cafile="/run/secrets/web-cert")
with urllib.request.urlopen("https://localhost:6080/vnc.html", context=context, timeout=3) as response:
    assert response.status == 200
with socket.create_connection(("desktop-probe", 5901), timeout=3) as connection:
    assert connection.recv(12).startswith(b"RFB 003.")
