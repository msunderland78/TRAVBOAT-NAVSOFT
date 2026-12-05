# Navigation integration boundaries

Status: isolated OpenCPN V3D bench running; navigation-data interfaces remain planned.
No navigation feed has been connected. See the [application record](../deployment/opencpn/README.md).

The [deployment plan](deployment-plan.md) now proposes separate persistent
navigation desktops with native VNC, noVNC browser fallback, and an optional
xrdp gateway to validate against the same display. See the
[ADR](decisions/0001-navigation-desktop-containers.md); the desktop proof is implemented,
while application architecture acceptance still awaits the workbook gates.

The [overall architecture](../../../docs/architecture.md),
[integration conventions](../../../docs/integration.md), and
[accepted ADRs](../../../docs/decisions/0001-repository-boundaries.md) define the
shared system. The [README reference map](../README.md#overall-project-references)
links the other parent decisions and sources.

The [implementation workbook](implementation-workbook.md) governs execution order:
software usability, clients, offline operation and recovery are validated on the
bench with navigation inputs disabled. Isolated replay follows software acceptance;
actual boat feeds and optional USB integration are last.

| Owner | Navigation relationship |
| --- | --- |
| TRAVBOAT-OVERALL | Shared BOATPI5 infrastructure/network, portal/NGINX, Signal K service coordination, contracts, system health and release coordination |
| TRAVBOAT-NAVSOFT | OpenCPN/qtVlm deployment, application configuration and storage, graphics/display sessions, navigation acceptance and operations |
| NMEA2000-ESP32 | Boat-data acquisition/mapping from the selected Waveshare ESP32-S3-POE-ETH-8DI-8DO path; navigation consumes agreed feeds |
| SD-RADIO-AIS | AIS source integration/priority; retain the owner's Digital Yacht AIS-6000 label separately from the likely AIT6000 match until confirmed |
| RAYMARINE-RADAR | Quantum radar transport/rendering and Exodus Radar/mayara; any navigation overlay requires separate compatibility validation |
| VICTRON-NODE-RED | Electrical automation on Cerbo GX MK3 using Venus OS Large; electrical control stays outside navigation |
| DOCUMENT-REPO | Boat manuals, notes/diagrams, and future knowledge/maintenance workflows; navigation stores its own deployment procedures |

## Marine data

The parent coordinates the shared Signal K service. Its placement, versions,
endpoints, authentication, and navigation adapters remain open. Determine which
inputs each selected application supports before configuring a direct Signal K
connection or a bridge such as NMEA 0183. Do not create a competing shared service
inside this project without coordinated design work.

Preserve source identity, observation time, units, true/magnetic references, and
stale/missing states. Agree on AIS source priority and avoid loops or duplicated
targets. After the software acceptance gate, the first data-integration exercise
replays the same known position/AIS fixture to both applications, then exercises
data loss and reconnection. Connect actual navigation sources only after that
isolated exercise passes, in the workbook's final stage.

Routes, tracks, and waypoint exchange need documented formats, file ownership,
and conflict handling. Exporting a route is separate from transmitting an
autopilot command. Initial work uses static charts and invented routes without
position input; later data integration is observation/simulation. Physical output
is outside this scaffold.

The owner-selected Finder transfer path now uses parent-owned
[encrypted SMB](../../../docs/operations/navigation-smb.md) to this application's
existing exchange directory. Inside the container it remains local `/exchange`.
The child owns object import/export and backup validation; the parent owns the
SMB service, credentials and network policy. Live profiles/charts are unshared,
and SMB availability is not required for local OpenCPN operation.

## Display and portal

The accepted bench now has [direct native TLS](direct-vnc.md) and private HTTPS
access to the same OpenCPN desktop. The parent owns private host listeners and
source filtering; the child owns native authentication and the internal browser
bridge. This does not establish the future portal or WAN acceptance.

`/navigation/` is the parent's proposed route. Choose a tested launch/link/proxy
strategy after verifying the application's display transport, authentication,
URL-prefix support, session ownership, and graphics performance. Browser, VNC,
and RDP approaches in the supplied guide are candidates, not selected services.

The overall portal must support local/WAN clients on PCs, tablets, phones, and
TV/Firestick browsers. The supplied guide also discusses Mac/iPad access.
Test touch/keyboard/remote interaction and simultaneous sessions explicitly.
Keep onboard use independent of WAN and keep data acquisition running when a
viewer closes or disconnects. Coordinate WAN access with the existing network
design before exposing ports.

The owner supplies Tailscale and Cisco DMVPN on dedicated hardware outside
BOATPI5. Navigation uses the Pi's actual private address through those gateways;
it does not add a VPN container. The parent owns route/firewall validation and
HTTPS entry. Native qtVlm on iPhone/iPad is a separate application/data-consumer
workflow, with its own state and chart entitlements, rather than a shared desktop.

Keep active navigation state and essential charts local initially. Future
SMB/NFS mounts or exports belong to the parent host/storage layer; containers
receive scoped directories. Network-share loss must not silently substitute an
empty directory or remove the only copy of needed offline charts.

## Operations contract to complete

For each application, record the tested version/build, runtime placement,
persistent paths and backup ownership, credentials, device permissions, ports,
health checks, resource use, and restart/rollback procedures. Include stale feed,
lost browser, cold boot, power-loss recovery, and offline chart availability in
acceptance evidence. The parent will reference tested child revisions rather
than automatically deploying the latest commit.
