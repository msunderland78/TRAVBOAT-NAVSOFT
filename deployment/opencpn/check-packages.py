"""Check the two selected artifacts before installing; APT verifies metadata."""
import hashlib
import json
from pathlib import Path
import sys

selection = json.loads(Path(sys.argv[1]).read_text())
directory = Path(sys.argv[2])
for package in selection["packages"]:
    files = list(directory.glob(f"{package['package']}_*.deb"))
    if len(files) != 1:
        raise SystemExit(f"Expected one archive for {package['package']}")
    data = files[0].read_bytes()
    if len(data) != package["size"] or hashlib.sha256(data).hexdigest() != package["sha256"]:
        raise SystemExit(f"Artifact mismatch: {package['package']}")
    print(f"Verified selected artifact: {package['package']} {package['version']}")
