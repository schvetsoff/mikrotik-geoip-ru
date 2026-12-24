#!/usr/bin/env python3
"""
GeoIP generator for mikrotik-geoip-ru.
Downloads Russian IPv4 CIDR list from antonme/GeoIP,
validates, normalises, and writes RouterOS .rsc file.
Also generates coverage comparison against existing CountryIPBlocks.rsc.
"""

from __future__ import annotations

import os
import sys
import tempfile
import pathlib
import urllib.request
import ipaddress
import shutil
import re
from typing import List, Set

UPSTREAM_URL = "https://raw.githubusercontent.com/antonme/GeoIP/master/russia.ipv4.cidr.txt"
OUTPUT_FILE = pathlib.Path("geoip-ru-ipv4.rsc")
COMPARISON_REPORT = pathlib.Path("geoip-ru-ipv4-comparison.md")


def download_upstream(url: str) -> str:
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            if resp.status != 200:
                raise ValueError(f"HTTP {resp.status} for {url}")
            data = resp.read().decode("utf-8")
    except Exception as exc:
        raise ValueError(f"Failed to download {url}: {exc}") from exc
    if not data.strip():
        raise ValueError("Upstream file is empty")
    return data


def parse_cidr_list(content: str) -> List[ipaddress.IPv4Network]:
    nets: Set[ipaddress.IPv4Network] = set()
    for lineno, raw in enumerate(content.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        try:
            net = ipaddress.IPv4Network(line, strict=True)
        except Exception as exc:  # pragma: no cover - malformed lines
            continue
        nets.add(net)
    sorted_nets = sorted(nets, key=lambda n: (int(n.network_address), n.prefixlen))
    return sorted_nets


def generate_rsc(networks: List[ipaddress.IPv4Network]) -> str:
    lines = ["/ip firewall address-list"]
    for net in networks:
        lines.append(f"add address={net} comment=\"RUSSIAN FEDERATION\" disabled=no dynamic=no list=geoip-ru-ipv4")
    return "\n".join(lines) + "\n"


def write_atomic(path: pathlib.Path, content: str) -> None:
    tmp = tempfile.NamedTemporaryFile(delete=False, dir=path.parent, suffix=".tmp", mode="w", encoding="utf-8")
    try:
        tmp.write(content)
        tmp.close()
        if path.exists():
            shutil.copymode(path, tmp.name)
        os.replace(tmp.name, str(path))
    finally:
        try:
            os.remove(tmp.name)
        except OSError:
            pass


def load_rsc_networks(rsc_path: pathlib.Path) -> List[ipaddress.IPv4Network]:
    with open(rsc_path, "r", encoding="utf-8") as f:
        raw = f.read()
    collapsed = "".join(line.strip() for line in raw.splitlines())
    nets: List[ipaddress.IPv4Network] = []
    for part in collapsed.split("add"):
        if not part:
            continue
        m = re.search(r"address=([^\\s]+)", part)
        if not m:
            continue
        addr_str = m.group(1)
        try:
            net = ipaddress.IPv4Network(addr_str, strict=True)
        except Exception:
            continue
        nets.append(net)
    return nets


def collapse_networks(nets: List[ipaddress.IPv4Network]) -> List[ipaddress.IPv4Network]:
    return list(ipaddress.collapse_addresses(nets))


def network_count(nets: List[ipaddress.IPv4Network]) -> int:
    return sum(net.num_addresses for net in collapse_networks(nets))


def main() -> None:
    try:
        upstream_text = download_upstream(UPSTREAM_URL)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)

    try:
        new_nets = parse_cidr_list(upstream_text)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)

    rsc_content = generate_rsc(new_nets)
    write_atomic(OUTPUT_FILE, rsc_content)

    old_path = pathlib.Path("CountryIPBlocks.rsc")
    if old_path.exists():
        old_nets = load_rsc_networks(old_path)
        old_collapsed = collapse_networks(old_nets)
        new_collapsed = collapse_networks(new_nets)
        old_count = sum(net.num_addresses for net in old_collapsed)
        new_count = sum(net.num_addresses for net in new_collapsed)
        report_lines = [
            "# GeoIP Coverage Comparison",
            f"Old prefix count: {len(old_nets)}",
            f"New prefix count: {len(new_nets)}",
            f"Old address space (addresses): {old_count:,}",
            f"New address space (addresses): {new_count:,}"
        ]
        COMPARISON_REPORT.write_text("\n".join(report_lines), encoding="utf-8")
    else:
        COMPARISON_REPORT.write_text("# No existing CountryIPBlocks.rsc to compare.", encoding="utf-8")


if __name__ == "__main__":
    main()
