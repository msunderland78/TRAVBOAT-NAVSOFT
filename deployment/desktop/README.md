# Disposable desktop proof

Build and run only after workbook Steps 00–02 and host-specific settings exist.
`deployment/compose/desktop-probe.yaml` uses two separate images: Xfce/TigerVNC
and noVNC/websockify. Both run as numeric UID/GID 1000 with a read-only root,
dropped capabilities, no devices, no host network/socket, and bounded logs.
The desktop HOME is durable; separate socket directories hold transient
mode-0600 access sockets, inside mode-0700 host directories. The dedicated internal
bridge has no default external route; no IPv4/IPv6 host ports are published.
Native access requires the SSH tunnel in [the Mac guide](../../docs/mac-vnc.md).

The web helper uses TLS over a Unix listening socket and a fixed VNC destination. The entire web endpoint is
behind the same authenticated SSH access boundary; the VNC handshake requires
its own password. This is not a shared portal or an unrestricted LAN web service.
Browser certificate trust and cross-client interaction still need operator tests.

The image pins the official Ubuntu 26.04 digest verified on ARM64 on 2026-12-04.
Direct package versions are pinned from signature-checked Ubuntu metadata.
Transitive dependencies are recorded in `/usr/local/share/navigation/packages.tsv`
in each image; they are not fully locked by this first proof. Freeze the accepted
image IDs and retain them locally. Rebuilds need a new manifest and affected tests.
Nothing is downloaded or installed at container startup.

Primary sources and terms:

- [Ubuntu official image](https://hub.docker.com/_/ubuntu): ARM64 supported;
  individual packages carry their own notices in `/usr/share/doc/*/copyright`.
- [TigerVNC Ubuntu package](https://packages.ubuntu.com/resolute/tigervnc-standalone-server)
  and [upstream license](https://github.com/TigerVNC/tigervnc/blob/master/LICENCE.TXT):
  retain GPL notices and component exceptions.
- [Xfce licensing](https://www.xfce.org/about): GPL/LGPL component licenses;
  retain packaged copyright files.
- [noVNC](https://github.com/novnc/noVNC/blob/master/LICENSE.txt): MPL 2.0 and
  third-party notices; [websockify](https://github.com/novnc/websockify/blob/master/COPYING): LGPL 3.0.
- [Tini](https://github.com/krallin/tini/blob/master/LICENSE): MIT.

Use the workbook's `navdc` helper, with `--project-directory` set to the source
root so build contexts resolve correctly. This host currently requires sudo for
Docker; the authorized password is supplied privately, never via Compose.

`restart: on-failure:3` bounds process retries. The parent owns a boot-start unit
for the proof; Docker's on-failure policy alone does **not** guarantee startup
after host reboot. Health checks do not restart a hung process. Planned reboot,
recovery and soak tests remain separate from a successful container start.

Rollback: stop/disable only the named proof's parent boot unit, run `navdc down`
without volume deletion, retain the profile/secret backup and evidence, and leave
other Docker projects untouched. Do not globally prune images or volumes.

The first runtime experiment found Docker 29.10.1 accepted loopback port bindings
on this internal-only bridge but did not publish them. Preserve the isolation:
[OpenSSH supports forwarding local TCP to remote Unix sockets](https://man.openbsd.org/ssh#L~2),
which keeps stable endpoints across container recreation without a second network.
Both socket options were checked against the installed TigerVNC/websockify tools.
