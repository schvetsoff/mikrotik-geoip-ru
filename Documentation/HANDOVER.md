# Handover

## Current State
The project repository is initialized with a clean working tree and the `main` branch tracking the remote.  The only file present at this time is a placeholder README.

## Documentation Overview
- **AGENTS.md** – outlines purpose, safety constraints, agent rules, Git workflow, and status updates.
- **ARCHITECTURE.md** – describes existing network setup and the proposed data pipeline with safe‑update lifecycle.
- **RESEARCH.md** – contains findings on the external GeoIP source, RouterOS import capabilities, resource limits, and open questions.
- **DECISIONS.md** – logs major decisions, their status, reasoning, alternatives, risks, and dates.
- **IMPLEMENTATION_STATUS.md** – tracks what has been completed, verified facts, unverified assumptions, blockers, and next steps.

## Artifact Format Definition
The mandatory RouterOS `.rsc` format is defined in AGENTS.md and ARCHITECTURE.md. All future generators must produce a script that starts with `/ip firewall address-list` and includes one `add` command per IPv4 CIDR, each containing the five required fields.

## Key Decisions & Risks
1. *Documentation first* – no code or CI will be added until the research phase is complete.  This mitigates accidental mis‑configurations on the router.
2. The GeoIP source’s integrity is **unverified**; a checksum mechanism must be established before production use.
3. RouterOS lacks an atomic address‑list replace operation, so rollback logic will rely on manual or scripted restores.

## Pending Questions
- Does `ipverse/geo-ip-blocks` provide a signed or checksummed version of the IPv4 list?
- What is the maximum safe size for temporary address lists on ARM64 RouterOS 7.25.2 with ~345 MiB free memory?
- Is there a way to simulate an import without executing it (dry‑run) in RouterOS scripting?

## Next Action
Finalize research and decide on checksum strategy or fallback verification method. Once resolved, draft the handover for the next agent.

---

*No changes have been committed; all files reside only locally.*