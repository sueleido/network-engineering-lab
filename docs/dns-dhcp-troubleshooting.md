# DNS & DHCP Troubleshooting Guide

## DNS Troubleshooting Workflow
1. Verify local resolver configuration (`/etc/resolv.conf` or `resolvectl status`).
2. Test direct resolution against a specific nameserver:
   ```bash
   dig @1.1.1.1 example.com A +short
   ```
3. Check for NXDOMAIN vs SERVFAIL vs timeout (firewall blocking UDP/TCP port `53`).

## DHCP DORA Process
1. **Discover:** Client broadcasts (`0.0.0.0` -> `255.255.255.255`, UDP `67/68`).
2. **Offer:** DHCP server offers an IP lease, subnet mask, gateway, and DNS servers.
3. **Request:** Client requests the offered lease.
4. **Acknowledge:** Server confirms the lease and timer (`T1` renewal at 50%, `T2` rebinding at 87.5%).
