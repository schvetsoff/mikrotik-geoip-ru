# Project Agents

## Purpose & Scope
The `mikrotik-geoip-ru` project maintains an up‑to‑date IPv4 GeoIP address list for Russia on a MikroTik hAP ax³ router. All agent work is confined to the Git repository and the documented deployment pipeline; direct interaction with the router is **only** performed by authorized operators as part of the deployment step.

## Safety Constraints
- Do **not** modify or delete existing address lists (`CountryIPBlocks`, `ru‑seg`) on the router.
- Preserve the current firewall mangle rules and routing configuration.
- Never flush connection tracking during routine updates unless explicitly required by a verified procedure.

## Agent Rules
| Action | Allowed? | Notes |
|--------|----------|-------|
| Edit documentation files (AGENTS.md, etc.) | ✅ | Must preserve existing content; never alter README.md beyond the overview. |
| Modify source code or tests | ✅ | Only after approval and review. |
| Commit changes to Git | ❌ | This task **must not** commit or push. |
| Access the MikroTik router | ❌ | Unless explicitly authorized by a human operator. |

## Research & Verification
All research findings must be documented in `Documentation/RESEARCH.md`. Claims that cannot be verified should be marked as *Unresolved*.

## Git Workflow Expectations
- Use the existing Kanban workflow (if available) for task management.
- All changes are made on feature branches; merges to `main` happen via pull requests reviewed by a designated maintainer.

## Artifact Format (Mandatory)
The project must generate a RouterOS `.rsc` script that is directly importable by the router. The script **must** start with `/ip firewall address-list` and contain one `add` command per IPv4 CIDR, each including:
- `address=<IPv4 CIDR>`
- `comment="RUSSIAN FEDERATION"`
- `disabled=no`
- `dynamic=no`
- `list=CountryIPBlocks`

No other RouterOS commands or human‑readable output are allowed. The format must be deterministic and suitable for automated testing.

## Status Updates & Handover
When an agent completes a milestone, update `Documentation/IMPLEMENTATION_STATUS.md` and create a handover in `Documentation/HANDOVER.md`. No secrets or credentials may be committed.