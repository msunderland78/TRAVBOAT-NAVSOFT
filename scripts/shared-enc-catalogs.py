#!/usr/bin/env python3
"""Generate a Chart Downloader source override with shared US ENC defaults.

Read the chart_sources.xml shipped with the installed OpenCPN version. Generate
a new file for review/install as ~/.opencpn/chartdldr_pi-chart_sources.xml.
Does not edit OpenCPN settings, migrate charts, or replace an existing file.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET


def generate(source: bytes, directory: str) -> tuple[bytes, int, int]:
    path = PurePosixPath(directory)
    if not path.is_absolute() or ".." in path.parts or any(
        ch in directory for ch in "\n\r\x00|{}"
    ):
        raise ValueError("Shared directory must be an absolute POSIX path")
    if b"<!DOCTYPE" in source.upper() or b"<!ENTITY" in source.upper():
        raise ValueError("Catalog must not contain DTD/entity declarations")
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    root = ET.fromstring(source, parser=parser)
    if root.tag != "ChartCatalog":
        raise ValueError("Expected an OpenCPN ChartCatalog source definition")
    count = 0
    catalogs = list(root.iter("catalog"))
    for catalog in catalogs:
        url = urlsplit(catalog.findtext("location", ""))
        noaa_enc = (
            url.scheme == "https"
            and url.hostname in {"charts.noaa.gov", "www.charts.noaa.gov"}
            and url.path.startswith("/ENCs/")
        )
        usace_enc = (
            url.scheme == "https"
            and url.hostname == "ienccloud.us"
            and url.path == "/ienc/products/catalog/IENCU37ProductsCatalog.xml"
        )
        if not (noaa_enc or usace_enc):
            continue
        dirs = catalog.findall("dir")
        # The installed standard USACE entry omits type; identify it by its
        # exact catalog URL. NOAA definitions explicitly declare ENC.
        chart_type = catalog.findtext("type")
        valid_type = chart_type == "ENC" or (usace_enc and chart_type is None)
        if len(dirs) != 1 or not valid_type:
            raise ValueError("Expected one directory and supported ENC type")
        dirs[0].text = str(path)
        count += 1
    if not count:
        raise ValueError("No supported NOAA/USACE ENC catalog definitions found")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True), count, len(catalogs)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--directory", required=True)
    args = parser.parse_args()
    source = args.source.read_bytes()
    data, changed, total = generate(source, args.directory)
    # Exclusive creation protects any existing operator override. Generate a new
    # candidate and review it before replacing an installed override on upgrades.
    fd = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as output:
        output.write(data)
    print(json.dumps({
        "catalogs": total,
        "shared_enc_defaults": changed,
        "other_catalogs_preserved": total - changed,
        "source_sha256": hashlib.sha256(source).hexdigest(),
        "output_sha256": hashlib.sha256(data).hexdigest(),
    }, indent=2))


if __name__ == "__main__":
    main()
