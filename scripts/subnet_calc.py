#!/usr/bin/env python3
"""CIDR / IPv4 Subnet Calculator using Python's ipaddress module."""

from __future__ import annotations

import argparse
import ipaddress
import json
import sys


def calculate_subnet(cidr: str) -> dict:
    net = ipaddress.ip_network(cidr, strict=False)
    hosts = list(net.hosts()) if net.num_addresses <= 65536 else []
    first_usable = str(hosts[0]) if hosts else (str(net.network_address + 1) if net.num_addresses > 2 else str(net.network_address))
    last_usable = str(hosts[-1]) if hosts else (str(net.broadcast_address - 1) if net.num_addresses > 2 else str(net.broadcast_address))
    usable_count = max(net.num_addresses - 2, 0) if net.version == 4 and net.prefixlen < 31 else net.num_addresses

    return {
        "cidr": str(net),
        "version": net.version,
        "network_address": str(net.network_address),
        "broadcast_address": str(net.broadcast_address) if net.version == 4 else None,
        "netmask": str(net.netmask),
        "prefix_length": net.prefixlen,
        "total_addresses": net.num_addresses,
        "usable_hosts": usable_count,
        "first_usable": first_usable,
        "last_usable": last_usable,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="CIDR / Subnet Calculator")
    parser.add_argument("cidr", help="IPv4/IPv6 CIDR block (e.g., 10.0.1.0/24)")
    args = parser.parse_args()

    try:
        info = calculate_subnet(args.cidr)
    except ValueError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2

    print(json.dumps(info, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
