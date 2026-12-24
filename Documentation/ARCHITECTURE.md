# Architecture Overview

## Existing Network Architecture
The router is a MikroTik hAP ax³ running RouterOS 7.25.2 on ARM64 with 1 GiB RAM and ~345 MiB free memory. The device uses address lists for country classification:
- `CountryIPBlocks` – contains ~8,769 IPv4 blocks tagged *RUSSIAN FEDERATION*.
- `ru‑seg` – a separate list with 33 entries that must remain untouched.
Firewall mangle rules reference these lists to classify traffic. Russian destinations are routed directly; foreign traffic is tunneled via an AmneziaWG VPN.

## Proposed Data Pipeline
1. **Source** – Pull the latest IPv4 block list for Russia from a trusted external repository (currently `https://raw.githubusercontent.com/ipverse/geo-ip-blocks/master/country/ru/ru‑ipv4.txt`).
2. **Validation** – Run offline checks on the data: format, duplicate CIDRs, overlap with existing entries.
3. **Generation** – Convert validated blocks into a RouterOS‑compatible `.rsc` script that recreates `CountryIPBlocks`.
4. **Publication** – Commit the generated file to this repository and expose it via HTTPS.
5. **Deployment** – The router fetches the artifact, imports it in a safe manner, and switches the active list.

## Responsibilities
External generator (agent or CI) handles source retrieval, validation, and `.rsc` generation.
Router operator runs the import script; this task is performed manually by an authorized user, not automatically from the repo.

## Artifact Format (Mandatory)
The project must generate a RouterOS `.rsc` script that is directly importable by the router.  The script **must** start with `/ip firewall address-list` and contain one `add` command per IPv4 CIDR, each including:
- `address=<IPv4 CIDR>`
- `comment="RUSSIAN FEDERATION"`
- `disabled=no`
- `dynamic=no`
- `list=CountryIPBlocks`
No other RouterOS commands or human‑readable output are allowed.  The format must be deterministic and suitable for automated testing.

## Safe Update Lifecycle
1. **Import to a temporary list** (`CountryIPBlocks_tmp`).
2. **Validate** that all entries are present and no errors were reported.
3. **Swap**: delete or rename `CountryIPBlocks`, then rename `CountryIPBlocks_tmp` to `CountryIPBlocks`.
4. **Rollback**: if validation fails, keep the old list and abort.

All steps must be logged; any failure should leave the router in its previous working state.

## Failure Handling & Rollback
- The import command (`/ip firewall address-list add`) returns an error for duplicate entries; scripts should capture this.
- A dry‑run mode can be simulated by parsing the `.rsc` without executing it, but RouterOS does not provide a native transaction API.
- If the new list fails to load, operators must restore the old list manually from backup or from the previous commit in the repo.

## Security Boundaries & Trust Assumptions
- The router only downloads artifacts over HTTPS; no authentication is required.
- The external source is assumed trustworthy after research (see `Documentation/RESEARCH.md`).
- No secrets are stored in this repository.

---

*This document distinguishes the current network state from the proposed pipeline and outlines safety constraints.*