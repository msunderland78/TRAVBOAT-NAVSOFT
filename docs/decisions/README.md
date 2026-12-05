# Navigation architecture decisions

Add numbered ADRs here when a consequential application choice is made. Include
date, status, context, decision, primary evidence, consequences, and validation.
Use the [parent ADR template](../../../../docs/decisions/template.md) as a guide.

The parent has already accepted independent repositories, Cerbo-hosted electrical
Node-RED, and shared Signal K responsibilities. This scaffold applies those
boundaries; navigation bench choices and their remaining acceptance limits are
recorded below.
Record shared infrastructure decisions in the parent repository.

- [ADR 0002 — primary browser framebuffer](0002-browser-primary-framebuffer.md):
  accepted; verified TLS adapter preserves single login and restores browser pan/zoom.

- [ADR 0001 — separate persistent navigation desktops](0001-navigation-desktop-containers.md):
  accepted for isolated desktop and OpenCPN 24.04 userspace bench; full
  application/release acceptance remains pending.
