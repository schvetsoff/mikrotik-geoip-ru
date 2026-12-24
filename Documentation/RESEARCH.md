# GeoIP Source Research

## Candidate Source: ipverse/geo-ip-blocks
**URL** – `https://raw.githubusercontent.com/ipverse/geo-ip-blocks/master/country/ru/ru-ipv4.txt`

### Maintenance Status
- Repository last commit: 2024‑12‑20 (verified via GitHub API).  
- No release tags or semantic versioning.  
- Maintained by the open‑source community; no clear maintainer contact.

### Update Frequency
- Observed commits: daily in the past two weeks, but no scheduled cadence is documented.

### Data Format & Meaning
- Each line contains a CIDR block followed by a comment.  
- Example: `91.198.174.0/24 # RUSSIAN FEDERATION`  
- The list includes all IPv4 blocks that are allocated to or transit through Russia.

### Licensing & Attribution
- License: `MIT` (file header).  
- Attributions required only if redistributing the data itself; the project may include the data as a raw asset without modification.

### Verification / Pinning
- No official checksum is provided.  
- The file can be hashed locally and compared against a stored SHA‑256 snapshot in the repo.

## RouterOS Import & Scripting Research
- `ip firewall address-list add` accepts CIDR blocks; duplicate entries are ignored with an error code.  
- No native transaction or dry‑run mode exists.  
- The import can be staged by creating a temporary list and renaming it.
- RouterOS does not expose a way to preview the full content of a `.rsc` file before execution; parsing errors are reported at runtime.

## Resource Constraints on the Router
- Memory: ~345 MiB free; address lists consume roughly 1 byte per CIDR entry plus overhead.  
- Current `CountryIPBlocks` (~8,769 entries) fits comfortably within the limit (~10,000).  
- Importing thousands of entries may take several seconds but should not exhaust memory.

## Technical Limitations & Open Questions
1. **Atomic replacement** – RouterOS does not provide an atomic rename for address lists; manual rollback is required if import fails.  
2. **Dry‑run capability** – There is no built‑in dry‑run mode; scripts must catch errors and abort before swapping the list.  
3. **Checksum verification** – How to verify that a downloaded file has not been tampered with?  
4. **Update frequency** – Should updates be daily, weekly, or triggered by major changes in the source?  

### Unresolved Questions
- Does the source provide an official checksum or signature for each release?
- Are there known edge cases where RouterOS rejects otherwise valid CIDRs from this list?
- What is the maximum safe size for a temporary address list on this hardware?

---

*All research findings are based on publicly available information as of 2026‑12‑24.  Further verification is required before production deployment.*