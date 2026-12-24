# Decision Log

## Decision: Establish Documentation Foundation
**Status:** Proposed
**Reasoning:** The project requires a clear, shared context before any implementation. Documenting purpose, safety constraints, and architecture ensures that all future agents operate with the same assumptions.
**Alternatives considered:**
- Create documentation on the fly during coding sessions (rejected – leads to fragmentation).
- Use an external wiki (rejected – not integrated into repo workflow).
**Risks & Consequences:** None identified; the decision is purely procedural.
**Date:** 2026‑12‑24

## Decision: Artifact Format Mandatory
**Status:** Proposed
**Reasoning:** All agents and future CI pipelines must produce an import‑ready `.rsc` file following the format defined in AGENTS.md and ARCHITECTURE.md. The format includes a `/ip firewall address-list` header and one `add` command per IPv4 CIDR with explicit fields.