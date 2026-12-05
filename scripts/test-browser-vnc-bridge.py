#!/usr/bin/env python3
"""Exercise the bridge against a temporary TLS RFB server, without real secrets."""
import asyncio
import importlib.util
from pathlib import Path
import ssl
import struct
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / 'deployment/desktop/browser-vnc-bridge.py'
spec = importlib.util.spec_from_file_location('bridge', SOURCE)
bridge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bridge)


@unittest.skipIf(sys.version_info < (3, 11), 'Run with Python 3.11+ or in the target image')
class BridgeTests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory(dir='/tmp')
        cls.root = Path(cls.directory.name)
        cls.cert = cls.root / 'cert.pem'
        cls.key = cls.root / 'key.pem'
        subprocess.run(['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes',
                        '-keyout', str(cls.key), '-out', str(cls.cert), '-days', '1',
                        '-subj', '/CN=localhost', '-addext', 'subjectAltName=DNS:localhost',
                        '-addext', 'basicConstraints=critical,CA:TRUE',
                        '-addext', 'keyUsage=critical,digitalSignature,keyCertSign'],
                       check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    async def asyncSetUp(self):
        self.context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        self.context.load_cert_chain(self.cert, self.key)
        self.socket = str(self.root / 'server.sock')
        self.tls_connections = 0
        self.received = []
        self.server = await asyncio.start_unix_server(self.native, self.socket)
        self.adapter = bridge.Bridge(self.socket, bridge.tls_context(str(self.cert)), 'localhost')
        self.listener = await asyncio.start_server(self.adapter.handle, '127.0.0.1', 0)
        self.port = self.listener.sockets[0].getsockname()[1]

    async def asyncTearDown(self):
        self.listener.close()
        self.server.close()
        await self.listener.wait_closed()
        await self.server.wait_closed()
        Path(self.socket).unlink(missing_ok=True)

    async def native(self, reader, writer):
        try:
            writer.write(bridge.VERSION)
            await bridge.expect(reader, bridge.VERSION)
            writer.write(b'\x01\x13')
            await bridge.expect(reader, b'\x13')
            writer.write(b'\x00\x02')
            await bridge.expect(reader, b'\x00\x02')
            writer.write(b'\x00\x01' + bridge.X509PLAIN)
            await bridge.expect(reader, bridge.X509PLAIN)
            writer.write(b'\x01')
            await writer.start_tls(self.context, ssl_handshake_timeout=3)
            self.tls_connections += 1
            while data := await reader.read(65536):
                self.received.append(data)
                writer.write(data)
                await writer.drain()
        except (ConnectionError, ssl.SSLError, asyncio.IncompleteReadError):
            pass
        finally:
            writer.close()

    async def client(self):
        reader, writer = await asyncio.open_connection('127.0.0.1', self.port)
        await bridge.expect(reader, bridge.VERSION)
        writer.write(bridge.VERSION)
        await bridge.expect(reader, b'\x01\x13')
        writer.write(b'\x13')
        await bridge.expect(reader, b'\x00\x02')
        writer.write(b'\x00\x02')
        await bridge.expect(reader, b'\x00\x01' + bridge.PLAIN)
        writer.write(bridge.PLAIN)
        return reader, writer

    async def test_verified_tls_bidirectional_stream(self):
        reader, writer = await self.client()
        payload = bytes(range(256)) * 4096
        writer.write(payload)
        await writer.drain()
        self.assertEqual(await asyncio.wait_for(reader.readexactly(len(payload)), 5), payload)
        self.assertEqual(self.tls_connections, 1)
        writer.close()
        await writer.wait_closed()

    async def test_wrong_hostname_closes_before_frontend_banner(self):
        self.adapter.server_name = 'wrong.invalid'
        reader, writer = await asyncio.open_connection('127.0.0.1', self.port)
        self.assertEqual(await asyncio.wait_for(reader.read(12), 3), b'')
        self.assertEqual(self.received, [])
        writer.close()

    async def test_untrusted_certificate_closes_before_frontend_banner(self):
        self.adapter.context = ssl.create_default_context()
        reader, writer = await asyncio.open_connection('127.0.0.1', self.port)
        self.assertEqual(await asyncio.wait_for(reader.read(12), 3), b'')
        self.assertEqual(self.received, [])
        writer.close()

    async def test_bad_client_version_is_not_forwarded(self):
        reader, writer = await asyncio.open_connection('127.0.0.1', self.port)
        await bridge.expect(reader, bridge.VERSION)
        writer.write(b'RFB 003.003\n')
        self.assertEqual(await asyncio.wait_for(reader.read(1), 3), b'')
        self.assertEqual(self.received, [])
        writer.close()

    async def test_client_limit_rejects_without_upstream(self):
        self.adapter.max_clients = 0
        reader, writer = await asyncio.open_connection('127.0.0.1', self.port)
        self.assertEqual(await asyncio.wait_for(reader.read(12), 3), b'')
        self.assertEqual(self.tls_connections, 0)
        writer.close()


if __name__ == '__main__':
    unittest.main()
