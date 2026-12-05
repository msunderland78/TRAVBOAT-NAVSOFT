#!/usr/bin/env python3
"""Transfer GPX files and download object backups using keyed SSH; never import."""

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys


ROOT = Path(__file__).resolve().parent.parent
LIMIT = 16 * 1024 * 1024
REMOTE = r'''
import base64, hashlib, json, os, re, stat, sys
from pathlib import Path
from xml.etree import ElementTree as ET

def main():
    q = json.load(sys.stdin)
    root = Path(q['directory'])
    if not root.is_absolute() or root.resolve() != root:
        raise ValueError('Exchange directory must be an absolute resolved path')
    limit = 16 * 1024 * 1024
    directory = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        if q['action'] == 'list':
            files = []
            for entry in os.scandir(directory):
                if entry.name.lower().endswith(('.gpx', '.bkp')) and entry.is_file(follow_symlinks=False):
                    files.append({'name': entry.name, 'bytes': entry.stat().st_size})
            return {'files': sorted(files, key=lambda item: item['name'])}
        name = q['name']
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*\.(gpx|bkp)', name, re.I):
            raise ValueError('Use a simple GPX/BKP filename, without directory components')
        if q['action'] == 'get':
            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=directory)
            with os.fdopen(fd, 'rb') as stream:
                info = os.fstat(stream.fileno())
                if not stat.S_ISREG(info.st_mode) or info.st_size > limit:
                    raise ValueError('Expected a regular transfer file no larger than 16 MiB')
                data = stream.read(limit + 1)
            if len(data) > limit:
                raise ValueError('Transfer file exceeds 16 MiB')
            return {'data': base64.b64encode(data).decode(), 'sha256': hashlib.sha256(data).hexdigest()}
        if q['action'] != 'put' or not name.lower().endswith('.gpx'):
            raise ValueError('Unsupported operation')
        data = base64.b64decode(q['data'], validate=True)
        if len(data) > limit:
            raise ValueError('GPX file exceeds 16 MiB')
        document = data.decode('utf-8-sig')
        if '\x00' in document or '<!DOCTYPE' in document.upper() or '<!ENTITY' in document.upper():
            raise ValueError('GPX must be UTF-8 without NULs or DTD/entity declarations')
        if ET.fromstring(document).tag.rsplit('}', 1)[-1] != 'gpx':
            raise ValueError('Expected a GPX document')
        fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=directory)
        try:
            with os.fdopen(fd, 'wb') as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
                os.fchown(stream.fileno(), q['uid'], q['gid'])
        except BaseException:
            os.unlink(name, dir_fd=directory)
            raise
        return {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    finally:
        os.close(directory)

try:
    print(json.dumps(main()))
except Exception as error:
    print(json.dumps({'error': type(error).__name__}), file=sys.stderr)
    sys.exit(1)
'''


def credentials():
    needed = {'BOATPI5_IP', 'BOATPI5_USERNAME', 'BOATPI5_PASSWORD'}
    values = {}
    for line in (ROOT.parent.parent / 'GLOBAL.env').read_text().splitlines():
        match = re.match(r'^\s*(?:export\s+)?([A-Za-z_][A-Za-z_0-9]*)\s*=\s*(.*?)\s*$', line)
        if match and match[1] in needed:
            value = match[2]
            if value[:1] in ('"', "'") and value[-1:] == value[:1]:
                value = value[1:-1]
            values[match[1]] = value
    if values.keys() != needed:
        raise ValueError('Missing required BOATPI5 connection keys')
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('list')
    get = sub.add_parser('get')
    get.add_argument('name')
    get.add_argument('local_file', type=Path)
    put = sub.add_parser('put')
    put.add_argument('local_file', type=Path)
    put.add_argument('--name', help='Destination filename; defaults to the local basename')
    args = parser.parse_args()
    os.umask(0o077)
    config = json.loads((ROOT / 'local/navigation-exchange.json').read_text())
    request = {'action': args.action, 'directory': config['remote_exchange_directory'],
               'uid': config['desktop_uid'], 'gid': config['desktop_gid']}
    if args.action == 'get':
        if args.local_file.exists() or args.local_file.is_symlink():
            raise ValueError('Local destination already exists; choose a new filename')
        request['name'] = args.name
    elif args.action == 'put':
        with args.local_file.open('rb') as stream:
            data = stream.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError('GPX file exceeds 16 MiB')
        request.update(name=args.name or args.local_file.name, data=base64.b64encode(data).decode())
    auth = credentials()
    result = subprocess.run(
        ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=10',
         auth['BOATPI5_USERNAME'] + '@' + auth['BOATPI5_IP'],
         "sudo -S -p '' -- python3 -c " + shlex.quote(REMOTE)],
        input=auth['BOATPI5_PASSWORD'] + '\n' + json.dumps(request), text=True,
        capture_output=True, timeout=60,
    )
    if result.returncode:
        # Do not echo remote stdout, request payloads, or authentication material.
        raise RuntimeError('Transfer failed; check connectivity, filename, permissions and whether the destination exists')
    response = json.loads(result.stdout)
    if args.action == 'list':
        for item in response['files']:
            print(f"{item['bytes']:>9}  {item['name']}")
    elif args.action == 'get':
        data = base64.b64decode(response['data'], validate=True)
        if len(data) > LIMIT or hashlib.sha256(data).hexdigest() != response['sha256']:
            raise ValueError('Downloaded file failed its size/hash check')
        with args.local_file.open('xb') as stream:
            stream.write(data)
        print(f"Downloaded {args.name}; SHA-256 {response['sha256']}")
    else:
        if response['sha256'] != hashlib.sha256(data).hexdigest():
            raise ValueError('Uploaded file failed its hash check')
        print(f"Uploaded {request['name']}; SHA-256 {response['sha256']}")


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(f'Exchange failed: {error}', file=sys.stderr)
        sys.exit(1)
