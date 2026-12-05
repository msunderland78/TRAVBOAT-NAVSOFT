# ADR 0001 — separate persistent navigation desktops

- Status: accepted for isolated desktop and OpenCPN 24.04 bench; application/release acceptance pending
- Date: 2026-12-04

## Context

The owner requests a researched plan for containerized OpenCPN and qtVlm on
BOATPI5, with native remote desktop access and browser fallback, persistent
charts/state, network or optional USB inputs, and future SMB/NFS integration.
Existing Tailscale and Cisco DMVPN hardware outside BOATPI5 supplies VPN access.
The owner initially requested no implementation in the planning phase, then
authorized implementation and MacBook-first testing on 2026-12-04.
The owner subsequently endorsed the high-level goals and requested the
[implementation workbook](../implementation-workbook.md): prove software usability
on the bench first, then isolated inputs, with actual navigation data last.

## Options and evidence

The [deployment plan](../deployment-plan.md) compares Xfce/TigerVNC/noVNC with
optional xrdp, Webtop/Selkies, xrdp/Guacamole, a combined application container,
and host-native desktops. It records current upstream sources, candidate ARM64
packages, qtVlm packaging/license uncertainty, and the required tests.

Webtop's current browser transport does not establish shared native RDP access.
Two app containers allow different userspace/dependencies and independent
updates; their resource overhead remains to be measured on BOATPI5.

## Prototype decision

Prototype separate persistent desktop containers, one application/profile each,
with native VNC and noVNC attached to the same display. Evaluate a fixed-target
xrdp VNC gateway for RDP without creating a second session. Share only permitted
chart source files and explicit exports; keep mutable application state separate.

Prefer shared network acquisition. Direct USB access is optional and has a
single owner. Keep active voyage data local; host-managed SMB/NFS is a later
extension. VPN, host storage/network, web entry, and shared Signal K coordination
remain parent responsibilities. No new VPN service is proposed on BOATPI5.

## Consequences and validation

We own the desktop-image maintenance and must prove session continuity,
authentication, ARM64 compatibility, graphics performance, offline startup,
persistence, feed correctness/staleness, restore and rollback. A browser is an
alternative access path, not a redundant navigation computer.

Use the workbook's separate software and integration gates. A passed desktop/
chart/offline test is not evidence of actual feed handling or boat readiness.

Adopt a different transport/base only with recorded evidence from the plan's
acceptance gates. The owner has now authorized the prototype direction.
[Measured proof results](../testing/2026-12-04-desktop-probe.md) support the current
implementation; they do not accept untested application/client/data behavior.
The prototype uses private Unix sockets forwarded through SSH because Docker
did not publish requested loopback ports on an internal-only bridge. This keeps
the runtime isolated and publishes no Pi TCP ports; the parent records that
access boundary in ADR 0004.

## Mac-only application bench checkpoint

The owner now reports reliable TigerVNC and Firefox use and confirms that both
return to the same windows and unsaved text after a ten-minute absence. Both
services remained healthy with zero restarts. This supports retaining the
1600×900 software-rendered desktop/access design for OpenCPN's first bench run.
Numeric interaction timing and complete client acceptance are not yet measured.
Under the owner's Mac-first scope, use one controlling operator, defer optional
RDP while testing applications, and explicitly block untested iPad/observer
capabilities. The Step 04 exit permits recording missing capabilities; this
checkpoint does not claim full G1 or eliminate the later client/access matrix.

## OpenCPN userspace comparison

The initial Ubuntu 26.04 OpenCPN image built and authenticated desktop access
passed, but OpenCPN 5.14.2 never displayed its main window. A second fresh profile
and a core-X-input diagnostic launch did not resolve it. A temporary debugger
backtrace shows the original process waiting in X11 `XIGetClientPointer` through
wxWidgets' mouse-position query during chart-canvas setup; the root cause is not
established. A process-only health check incorrectly labeled this state healthy.
Retain the source/image and diagnostics as a failed startup experiment.

Select the design's Ubuntu 24.04 ARM64 userspace alternative for the OpenCPN
bench, with its own HOME and the same read-only chart sources/access boundary.
The signed, pinned 5.14.2 package now displays its About dialog and Traverse City
ENC detail. Chart indexes, view and settings survived a clean container
recreation. [The deployment record](../../deployment/opencpn/README.md) captures
image IDs, package selection, timings and limitations. BOATPI5's host OS remains
26.04.1 and the TLS helper remains based on the proved 26.04 image.

This accepts the 24.04 application userspace for continued bench testing, not
full application/release readiness. Require a managed application window in the
health check; process existence alone missed the earlier stall. The five-point
route workflow, operator app comfort, broader clients, restore and soak remain
open. Keep the failed 26.04 profile/image and the stopped desktop proof for
comparison/rollback; do not run both stacks against the shared access sockets.

## Performance acceptance remains open

The owner rates OpenCPN 7–8/10, with similar pan/zoom sluggishness in TigerVNC
and Firefox. [Measured software graphics comparisons](../../deployment/opencpn/README.md)
do not justify accepting comfort or switching to CPU OpenGL; the original
settings are restored. Retain 24.04 as the working application baseline while
comparing a GPU-capable desktop server with verified V3D rendering. This does
not select a new server/image or authorize early navigation input integration.
The prospective radar/AIS workload reinforces graphics validation; radar
selection/transport remains with the separate radar project and parent.

## V3D bench selection

The owner explicitly requested GPU rendering. Select upstream TigerVNC 1.16.2
on the proved Ubuntu 24.04 app base, with only the inspected render node and
numeric render group. Actual OpenCPN reports V3D 7.1.10.2; source/image/package
pins and evidence are in the [deployment record](../../deployment/opencpn/README.md).
Parent ADR 0004 owns the device/access boundary. Preserve the software baseline
in a stopped, separate profile for rollback and keep the current Mac endpoints.

Disable Xfce compositing before the app probe and disable OpenCPN's cached
accelerated-pan optimization using its expert setting. These avoid observed
probe failures and persistent chart artifacts, respectively; GPU drawing itself
remains enabled. Require actual V3D in the latest app log for health, beyond GLX
availability. Focused chart correctness, authentication, profile preservation
and recreation pass. Panning and CPU use improved in the small benchmark;
final zoom redraw did not. This selects a bench runtime, not full software or
navigation acceptance. The subsequent owner retest confirms both Mac clients
are much better, with TigerVNC perhaps slightly faster than Firefox; retain the
selected configuration. Formal workflow ratings, broader charts, radar/AIS,
offline/recovery and soak remain open; no feeds or physical outputs are enabled.
