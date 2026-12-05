"""Seed a new bench profile without changing an existing user's settings."""
import configparser
import os
from pathlib import Path

os.umask(0o077)
directory = Path.home() / ".opencpn"
directory.mkdir(mode=0o700, exist_ok=True)
config = directory / "opencpn.conf"
try:
    with config.open("x") as stream:
        stream.write("""[Settings]
OpenGL=0
ShowStatusBar=1
[Settings/NMEADataSource]
DataConnections=
[ChartDirectories]
ChartDir1=/charts/traverse-city
""")
except FileExistsError:
    pass

settings = configparser.RawConfigParser(strict=False)
settings.read(config)
if settings.get("Settings/NMEADataSource", "DataConnections", fallback="").strip():
    raise SystemExit("Bench profile contains data connections; review it before launch.")
if not Path("/charts/traverse-city").is_dir():
    raise SystemExit("Expected read-only bench chart directory is missing")
