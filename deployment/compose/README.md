# Navigation Compose definitions

[desktop-probe.yaml](desktop-probe.yaml) is the current ARM64 disposable proof:
separate persistent Xfce/TigerVNC and TLS noVNC services on an internal bridge.
No host ports or devices are published. SSH forwards private Unix sockets.
See [build/operation notes](../desktop/README.md), [the bench record](../../docs/testing/2026-12-04-desktop-probe.md)
and [Mac access](../../docs/mac-vnc.md). Private settings are required.

Application Compose, RDP and optional device mappings remain future work after
the corresponding workbook gates. Shared portal/network ownership stays with
the parent. The Gemini reference is preserved, not an installation script.
