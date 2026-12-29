# TCP/IP & Subnetting Reference

## OSI vs TCP/IP Model

| TCP/IP Layer | Protocols / Concepts | Common Diagnostic Tools |
| :--- | :--- | :--- |
| Application | HTTP/HTTPS, DNS, DHCP, SSH | `curl`, `dig`, `nslookup` |
| Transport | TCP (stateful, 3-way handshake), UDP | `ss`, `netstat`, `nc`, `tcpdump` |
| Internet | IPv4/IPv6, ICMP, Routing | `ip route`, `traceroute`, `ping` |
| Link | Ethernet, ARP, VLANs (802.1Q) | `ip link`, `ip neigh`, `ethtool` |

## Common CIDR Masks

| Prefix | Netmask | Total IPs | Usable Hosts |
| :--- | :--- | :--- | :--- |
| `/24` | `255.255.255.0` | 256 | 254 |
| `/25` | `255.255.255.128` | 128 | 126 |
| `/26` | `255.255.255.192` | 64 | 62 |
| `/28` | `255.255.255.240` | 16 | 14 |
| `/30` | `255.255.255.252` | 4 | 2 (point-to-point) |
