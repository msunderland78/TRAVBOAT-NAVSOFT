#!/usr/bin/env python3
"""Open the bench tunnel using private settings and existing SSH key access."""
import json
from pathlib import Path
import re
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent.parent
    settings = json.loads((root / "local/probe-access.json").read_text())
    values = {}
    for line in (root.parent.parent / "GLOBAL.env").read_text().splitlines():
        match = re.fullmatch(r"\s*(?:export\s+)?(BOATPI5_IP|BOATPI5_USERNAME)\s*=\s*(.*?)\s*", line)
        if match:
            if match[1] in values:
                raise ValueError("Duplicate BOATPI5 connection key")
            value = match[2]
            if value[:1] in ("'", '"') and value[-1:] == value[:1]:
                value = value[1:-1]
            if not value or any(char.isspace() for char in value) or value.startswith("-"):
                raise ValueError("Invalid BOATPI5 connection value")
            values[match[1]] = value
    target = values["BOATPI5_USERNAME"] + "@" + values["BOATPI5_IP"]
    command = ["ssh", "-N", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
               "-o", "ExitOnForwardFailure=yes", "-o", "ConnectTimeout=12",
               "-o", "ServerAliveInterval=30", "-o", "ServerAliveCountMax=3"]
    for protocol in ("vnc", "web"):
        local = settings[f"local_{protocol}_port"]
        remote = settings[f"remote_{protocol}_socket"]
        if type(local) is not int or not 1024 <= local <= 65535:
            raise ValueError("Invalid tunnel port")
        if not isinstance(remote, str) or not re.fullmatch(r"/[A-Za-z0-9_./-]+", remote):
            raise ValueError("Invalid remote socket path")
        command += ["-L", f"127.0.0.1:{local}:{remote}"]
    command.append(target)
    print(f"TigerVNC server: 127.0.0.1::{settings['local_vnc_port']}", flush=True)
    print(f"Browser (requires certificate trust): https://localhost:{settings['local_web_port']}/vnc.html", flush=True)
    print("Opening SSH tunnel. Leave this terminal open; Ctrl-C closes it.", flush=True)
    try:
        result = subprocess.run(command, stderr=subprocess.PIPE, text=True)
    except KeyboardInterrupt:
        return 0
    if result.returncode:
        error = result.stderr
        for value in values.values():
            error = error.replace(value, "[connection value]")
        print(error, file=sys.stderr)
    return result.returncode


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError) as error:
        print(f"Tunnel settings unavailable or invalid ({type(error).__name__}). See docs/mac-vnc.md.", file=sys.stderr)
        sys.exit(1)
