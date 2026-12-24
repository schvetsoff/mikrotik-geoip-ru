# mikrotik-geoip-ru

This project uses the Russian IPv4 CIDR list from [antonme/GeoIP](https://github.com/antonme/GeoIP). The upstream file is `russia.ipv4.cidr.txt` which is generated from MaxMind GeoLite2 data.  The list is licensed under the MaxMind GeoLite2 End‑User License Agreement; redistribution of the raw CIDR data requires attribution to MaxMind.

The local generator downloads the latest upstream file, validates it, normalises and sorts the entries, then generates a RouterOS `.rsc` script named `geoip-ru-ipv4.rsc`.  The generated script contains one `add address=…` command per CIDR with comment "RUSSIAN FEDERATION", disabled=no, dynamic=no, list=CountryIPBlocks.

To generate the artifact locally:
```
python -m pip install --no-deps .
python geoip_generator.py
```
The script will overwrite `geoip-ru-ipv4.rsc` only if the content changes.

A project that maintains an up‑to‑date IPv4 GeoIP address list for Russia on a MikroTik hAP ax³ router.

## Scope
* Only the `CountryIPBlocks` IPv4 address list is updated.
* IPv6, routing tables, firewall mangle rules, and the separate `ru‑seg` list are **not** modified.
* The repository contains documentation, research, and future CI pipelines but no code or scripts yet.

## Architecture & Workflow
See the [Documentation](./Documentation) folder for a detailed description of the network architecture, data pipeline, safety constraints, and current research status.

## Current Status
The repository is initialized with a clean `main` branch.  All documentation files have been created; no code or CI has been added yet.

## Next Steps
1. Complete the GeoIP source verification (checksum/signature).
2. Finalise RouterOS import safety checks and rollback strategy.
3. Draft deployment scripts and GitHub Actions once the research is solidified.

---

*No secrets or credentials are present in this repository.*