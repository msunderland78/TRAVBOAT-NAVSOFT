"""Fetch the reviewed upstream artifact over verified HTTPS, then check its pin."""
import hashlib
import json
from pathlib import Path
import urllib.request

selection = json.loads(Path(__file__).with_name("tigervnc-selection.json").read_text())
with urllib.request.urlopen(selection["url"], timeout=90) as response:
    if not response.url.startswith("https://"):
        raise SystemExit("Expected HTTPS artifact delivery")
    data = response.read(selection["size"] + 1)
if len(data) != selection["size"] or hashlib.sha256(data).hexdigest() != selection["sha256"]:
    raise SystemExit("TigerVNC artifact differs from reviewed selection")
Path("/tmp/tigervncserver.deb").write_bytes(data)
print("Verified pinned TigerVNC ARM64 artifact")
