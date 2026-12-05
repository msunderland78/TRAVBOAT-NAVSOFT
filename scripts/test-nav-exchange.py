#!/usr/bin/env python3
"""Exercise the GPX transfer boundary without SSH, credentials or the Pi."""

import base64
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('nav_exchange', Path(__file__).with_name('nav-exchange.py'))
exchange = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exchange)


class ExchangeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name).resolve()
        self.addCleanup(self.temp.cleanup)

    def call(self, action, name='sample.gpx', data=b'<gpx version="1.1"/>'):
        request = {'directory': str(self.root), 'uid': os.getuid(), 'gid': os.getgid(),
                   'action': action, 'name': name, 'data': base64.b64encode(data).decode()}
        return subprocess.run([sys.executable, '-c', exchange.REMOTE],
                              input=json.dumps(request), text=True, capture_output=True)

    def test_roundtrip_and_private_permissions(self):
        data = b'<gpx version="1.1"><wpt lat="1" lon="2"/></gpx>'
        self.assertEqual(self.call('put', data=data).returncode, 0)
        response = json.loads(self.call('get').stdout)
        self.assertEqual(base64.b64decode(response['data']), data)
        self.assertEqual(response['sha256'], hashlib.sha256(data).hexdigest())
        self.assertEqual((self.root / 'sample.gpx').stat().st_mode & 0o777, 0o600)
        self.assertEqual(len(json.loads(self.call('list').stdout)['files']), 1)

    def test_existing_file_is_never_overwritten(self):
        target = self.root / 'sample.gpx'
        target.write_bytes(b'keep this exact content')
        self.assertNotEqual(self.call('put').returncode, 0)
        self.assertEqual(target.read_bytes(), b'keep this exact content')

    def test_object_backups_are_download_only(self):
        target = self.root / 'objects.bkp'
        target.write_bytes(b'backup fixture')
        response = self.call('get', 'objects.bkp')
        self.assertEqual(response.returncode, 0)
        self.assertEqual(base64.b64decode(json.loads(response.stdout)['data']), target.read_bytes())
        self.assertNotEqual(self.call('put', 'another.bkp').returncode, 0)
        self.assertFalse((self.root / 'another.bkp').exists())

    def test_rejects_traversal_and_symlinks(self):
        for name in ['../escape.gpx', '/absolute.gpx', 'nested/file.gpx']:
            self.assertNotEqual(self.call('put', name).returncode, 0)
        target = self.root / 'private.txt'
        target.write_text('not a transfer file')
        (self.root / 'sample.gpx').symlink_to(target)
        self.assertNotEqual(self.call('get').returncode, 0)
        self.assertNotEqual(self.call('put').returncode, 0)
        self.assertEqual(json.loads(self.call('list').stdout)['files'], [])

    def test_rejects_non_gpx_and_xml_declarations(self):
        for data in [b'<not-gpx/>', b'<gpx', b'<!DOCTYPE gpx><gpx/>',
                     b'<!ENTITY test "value"><gpx/>',
                     '<!DOCTYPE gpx><gpx/>'.encode('utf-16'),
                     '<!DOCTYPE gpx><gpx/>'.encode('utf-16-le')]:
            self.assertNotEqual(self.call('put', data=data).returncode, 0)
            self.assertFalse((self.root / 'sample.gpx').exists())


if __name__ == '__main__':
    unittest.main()
