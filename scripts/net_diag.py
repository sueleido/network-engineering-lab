#!/usr/bin/env python3
"""Network diagnostics CLI for DNS resolution and TCP port latency checks."""

from __future__ import annotations

import argparse
import json
import socket
import sys
import time


def diagnose_target(host: str, port: int, timeout: float = 2.0) -> dict:
    dns_start = time.monotonic()
    try:
        resolved_ips = sorted({info[4][0] for info in socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)})
        dns_ms = round((time.monotonic() - dns_start) * 1000.0, 2)
    except socket.gaierror as exc:
        return {
            "host": host,
            "port": port,
            "dns_resolved": False,
            "resolved_ips": [],
            "tcp_reachable": False,
            "error": f"DNS resolution failed: {exc}",
        }

    tcp_start = time.monotonic()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            tcp_ms = round((time.monotonic() - tcp_start) * 1000.0, 2)
            return {
                "host": host,
                "port": port,
                "dns_resolved": True,
                "dns_ms": dns_ms,
                "resolved_ips": resolved_ips,
                "tcp_reachable": True,
                "tcp_connect_ms": tcp_ms,
                "error": None,
            }
    except OSError as exc:
        return {
            "host": host,
            "port": port,
            "dns_resolved": True,
            "dns_ms": dns_ms,
            "resolved_ips": resolved_ips,
            "tcp_reachable": False,
            "tcp_connect_ms": None,
            "error": str(exc),
        }


def main() -> int:
    parser = argparse.ArgumentParser(description="DNS & TCP Network Diagnostics")
    parser.add_argument("--host", required=True, help="Target hostname or IP")
    parser.add_argument("--port", type=int, default=443, help="Target TCP port (default: 443)")
    parser.add_argument("--timeout", type=float, default=2.0, help="Timeout in seconds")
    args = parser.parse_args()

    result = diagnose_target(args.host, args.port, args.timeout)
    print(json.dumps(result, indent=2))
    return 0 if result["tcp_reachable"] else 1


if __name__ == "__main__":
    sys.exit(main())
