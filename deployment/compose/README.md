# Navigation Compose definitions

Current selection is [navigation-fast-web.yaml](navigation-fast-web.yaml): the
direct-native desktop plus a primary-framebuffer browser adapter. It extends the
base directly to avoid nested relative `extends` resolution. Use reviewed
[fast-web settings](../../config/fast-web.env.example) on top of direct-native
settings; parent handoff mode must be `plain`. No Docker ports are published.
See [ADR 0002](../../docs/decisions/0002-browser-primary-framebuffer.md) for mounts,
certificate verification, full authentication, deployment and coordinated rollback.

[desktop-probe.yaml](desktop-probe.yaml) is the retained ARM64 disposable proof (currently stopped):
separate persistent Xfce/TigerVNC and TLS noVNC services on an internal bridge.
No host ports or devices are published. SSH forwards private Unix sockets.
See [build/operation notes](../desktop/README.md), [the bench record](../../docs/testing/2026-12-04-desktop-probe.md)
and [Mac access](../../docs/mac-vnc.md). Private settings are required.

[navigation.yaml](navigation.yaml) retains the software OpenCPN baseline.
[navigation-v3d.yaml](navigation-v3d.yaml) extends it for the selected GPU bench
with one inspected render node and numeric group. Each runtime uses its own
persistent HOME, read-only charts and writable exchange folder.
See [the application bench record](../opencpn/README.md). Never run it alongside
the proof when they share access sockets. qtVlm, RDP and navigation-device mappings
remain future work after the corresponding workbook gates. Shared portal/network ownership stays with
the parent. The Gemini reference is preserved, not an installation script.
