# Routing & Firewall Troubleshooting

## Routing Checks
- Inspect kernel routing table: `ip route show`
- Verify longest-prefix match and default gateway (`default via <GW_IP> dev <IFACE>`).
- Trace hop-by-hop path: `traceroute -n <target_ip>` or `mtr -n <target_ip>`.

## Firewall & Socket Inspection
- Check listening sockets: `ss -tulnp`
- Inspect `nftables` or `iptables` ruleset before assuming an application crash.
- Capture packets on a specific port during troubleshooting:
  ```bash
  tcpdump -ni any port 443 -c 20
  ```
