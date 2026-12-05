#!/usr/bin/env python3
"""Make a confirmed route speed explicit in a separate OpenCPN GPX export.

OpenCPN 5.14.2 omits 5 knots during export but imports an omitted speed using
the receiving boat default. Never infer the intended speed from a GPX omission.
"""

import argparse
from decimal import Decimal, InvalidOperation
import os
from pathlib import Path
from xml.dom import minidom

GPX = "http://www.topografix.com/GPX/1/1"
OCPN = "http://www.opencpn.org"


def children(node, namespace, name):
    return [n for n in node.childNodes if n.nodeType == n.ELEMENT_NODE
            and n.namespaceURI == namespace and n.localName == name]


def text(node):
    return "".join(n.data for n in node.childNodes
                   if n.nodeType in (n.TEXT_NODE, n.CDATA_SECTION_NODE))


def explicit_speed(data, route_name, knots):
    speed = Decimal(knots)
    if not speed.is_finite() or speed <= 0:
        raise ValueError("Planned speed must be a finite positive number in knots")
    # GPX does not require a DTD; reject it rather than processing entities.
    if b"<!DOCTYPE" in data.upper() or b"<!ENTITY" in data.upper():
        raise ValueError("DTD/entity declarations are not supported")
    doc = minidom.parseString(data)
    root = doc.documentElement
    if root.namespaceURI != GPX or root.localName != "gpx":
        raise ValueError("Expected GPX 1.1")
    # Keep the prefix OpenCPN's importer recognizes, and reject conflicting use.
    if root.getAttribute("xmlns:opencpn") != OCPN:
        raise ValueError("Expected the OpenCPN export namespace declaration")
    routes = [r for r in children(root, GPX, "rte")
              if len(children(r, GPX, "name")) == 1
              and text(children(r, GPX, "name")[0]) == route_name]
    if len(routes) != 1:
        raise ValueError("Route name must match exactly one route")
    route = routes[0]
    extensions = children(route, GPX, "extensions")
    if len(extensions) != 1:
        raise ValueError("Expected one route extensions element in app export")
    ext = extensions[0]
    existing = children(ext, OCPN, "planned_speed")
    if len(existing) > 1:
        raise ValueError("Duplicate route speeds")
    if existing:
        if Decimal(text(existing[0])) != speed:
            raise ValueError("Existing speed differs; refusing to overwrite it")
        return data
    node = doc.createElementNS(OCPN, "opencpn:planned_speed")
    node.appendChild(doc.createTextNode(format(speed, "f")))
    ext.appendChild(node)
    return doc.toxml(encoding="UTF-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path, help="New file; never overwritten")
    parser.add_argument("--route", required=True, help="Exact route name")
    parser.add_argument("--knots", required=True, help="Speed confirmed in Properties")
    args = parser.parse_args()
    try:
        result = explicit_speed(args.input.read_bytes(), args.route, args.knots)
        fd = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as out:
            out.write(result)
    except (ValueError, InvalidOperation, OSError) as error:
        parser.exit(1, f"Export unchanged: {error}\n")
    print("Wrote separate GPX with confirmed planned speed; source unchanged.")


if __name__ == "__main__":
    main()
