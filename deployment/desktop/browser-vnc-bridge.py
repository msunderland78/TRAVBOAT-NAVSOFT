#!/usr/bin/env python3
"""Adapt private VeNCrypt Plain to verified X509Plain on the primary X server.

The frontend is for the isolated HTTPS/websockify backend only. Never publish
its TCP port. Password authentication remains in TigerVNC/PAM; this process
neither stores nor interprets credentials. TLS uses Python's standard library.
"""

import argparse
import asyncio
import os
from pathlib import Path
import ssl
import struct


VERSION = b'RFB 003.008\n'
VENCRYPT = b'\x13'
PLAIN = struct.pack('!I', 256)
X509PLAIN = struct.pack('!I', 262)


async def expect(reader, value):
    if await reader.readexactly(len(value)) != value:
        raise ValueError('Unexpected protocol negotiation')


async def upstream(socket_path, context, server_name):
    reader, writer = await asyncio.open_unix_connection(socket_path)
    try:
        await expect(reader, VERSION)
        writer.write(VERSION)
        await expect(reader, b'\x01' + VENCRYPT)
        writer.write(VENCRYPT)
        await expect(reader, b'\x00\x02')
        writer.write(b'\x00\x02')
        await expect(reader, b'\x00\x01' + X509PLAIN)
        writer.write(X509PLAIN)
        await expect(reader, b'\x01')
        await writer.start_tls(context, server_hostname=server_name,
                               ssl_handshake_timeout=10)
        return reader, writer
    except BaseException:
        writer.close()
        raise


async def frontend(reader, writer):
    writer.write(VERSION)
    await expect(reader, VERSION)
    writer.write(b'\x01' + VENCRYPT)
    await expect(reader, VENCRYPT)
    writer.write(b'\x00\x02')
    await expect(reader, b'\x00\x02')
    writer.write(b'\x00\x01' + PLAIN)
    await expect(reader, PLAIN)


async def pipe(reader, writer):
    while data := await reader.read(65536):
        writer.write(data)
        await writer.drain()


class Bridge:
    def __init__(self, socket_path, context, server_name, max_clients=16):
        self.socket_path = socket_path
        self.context = context
        self.server_name = server_name
        self.max_clients = max_clients
        self.active = 0

    async def handle(self, reader, writer):
        if self.active >= self.max_clients:
            writer.close()
            return
        self.active += 1
        remote = None
        tasks = []
        try:
            async with asyncio.timeout(15):
                incoming, remote = await upstream(
                    self.socket_path, self.context, self.server_name)
                # Verify upstream identity before accepting any credentials.
                await frontend(reader, writer)
            tasks = [asyncio.create_task(pipe(reader, remote)),
                     asyncio.create_task(pipe(incoming, writer))]
            await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        except (OSError, ValueError, EOFError, asyncio.IncompleteReadError,
                TimeoutError):
            pass  # Never log credentials, buffers, or request-specific errors.
        finally:
            for task in tasks:
                task.cancel()
            if tasks:
                await asyncio.gather(*tasks, return_exceptions=True)
            writer.close()
            if remote is not None:
                remote.close()
            self.active -= 1


def tls_context(certificate):
    context = ssl.create_default_context(cafile=certificate)
    # Trust exactly the mounted native server certificate as an anchor.
    # Name, dates and signature verification remain enabled.
    context.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN
    return context


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    listener = parser.add_mutually_exclusive_group(required=True)
    listener.add_argument('--listen-unix')
    listener.add_argument('--listen-port', type=int)
    parser.add_argument('--upstream-unix', required=True)
    parser.add_argument('--certificate', required=True)
    parser.add_argument('--server-name', required=True)
    args = parser.parse_args()
    os.umask(0o077)
    bridge = Bridge(args.upstream_unix, tls_context(args.certificate), args.server_name)
    if args.listen_unix:
        path = Path(args.listen_unix)
        # The supervisor owns this private socket directory and removes stale
        # socket files before starting. Do not replace an existing listener.
        if path.exists():
            raise SystemExit('Listener path already exists')
        server = await asyncio.start_unix_server(bridge.handle, str(path))
        path.chmod(0o600)
    else:
        if not 1024 <= args.listen_port <= 65535:
            raise SystemExit('Invalid private backend port')
        server = await asyncio.start_server(bridge.handle, '0.0.0.0', args.listen_port)
    async with server:
        await server.serve_forever()


if __name__ == '__main__':
    asyncio.run(main())
