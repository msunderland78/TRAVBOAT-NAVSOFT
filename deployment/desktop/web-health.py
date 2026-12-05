"""Verify the pinned local TLS endpoint and the fixed VNC backend."""
import socket
import ssl

context = ssl.create_default_context(cafile="/run/secrets/web-cert")
with socket.socket(socket.AF_UNIX) as connection:
    connection.settimeout(3)
    connection.connect("/run/access/web.sock")
    with context.wrap_socket(connection, server_hostname="localhost") as secured:
        secured.sendall(b"GET /vnc.html HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n")
        assert b"200 OK" in secured.recv(1024)
with socket.create_connection(("desktop-probe", 5901), timeout=3) as connection:
    assert connection.recv(12).startswith(b"RFB 003.")
