<div align="center">
  <h1>🌐 Network Engineering Lab</h1>
  <p><b>TCP/IP, Subnetting, DNS/DHCP, Routing, Firewalls & Python Diagnostic Tools</b></p>
  <p>
    <img src="https://img.shields.io/badge/Networking-TCP%2FIP-0d1117?style=for-the-badge&logo=cisco&logoColor=38bdf8" alt="TCP/IP" />
    <img src="https://img.shields.io/badge/DNS_%26_DHCP-Troubleshooting-0d1117?style=for-the-badge&logo=cloudflare&logoColor=a855f7" alt="DNS DHCP" />
    <img src="https://img.shields.io/badge/Python-Network_Diagnostics-0d1117?style=for-the-badge&logo=python&logoColor=38bdf8" alt="Python" />
  </p>
</div>

---

## 🎯 Objective

This repository serves as a **Network Engineering & Troubleshooting lab**, combining structured reference documentation (TCP/IP, subnetting, DNS, DHCP, routing, and firewalls) with executable Python diagnostic utilities.

---

## 🏗️ Lab Network Topology

```mermaid
flowchart TB
    ISP(["🌐 Upstream ISP / WAN"]) --> FW["Edge Firewall / NAT Router\n203.0.113.1"]
    FW --> CoreSW["Core L3 Switch / VLAN Trunk"]

    subgraph VLAN10["VLAN 10 — Management & Infra (10.10.10.0/24)"]
        DNS["DNS / DHCP Server\n10.10.10.10"]
        Mon["Monitoring Host\n10.10.10.20"]
    end

    subgraph VLAN20["VLAN 20 — Application Tier (10.10.20.0/24)"]
        App1["App Server 01\n10.10.20.11"]
        App2["App Server 02\n10.10.20.12"]
    end

    subgraph VPN["Site-to-Site / Remote VPN"]
        Tunnel["WireGuard / IPsec Tunnel\n10.10.99.0/24"]
    end

    CoreSW --> VLAN10
    CoreSW --> VLAN20
    FW <-->|"Encrypted Tunnel"| Tunnel
```

---

## 📁 Directory Structure

```text
network-engineering-lab/
├── README.md
├── .gitignore
├── docs/
│   ├── tcp-ip-and-subnetting.md       # OSI/TCP-IP layers & CIDR reference
│   ├── dns-dhcp-troubleshooting.md    # DNS resolution & DHCP DORA workflow
│   └── routing-and-firewalls.md       # ip route, ss, tcpdump & firewall checks
└── scripts/
    ├── subnet_calc.py                 # Executable CIDR/subnet calculator
    └── net_diag.py                    # Executable DNS + TCP latency diagnostic CLI
```

---

## 🚀 Practical Usage

### 1. Calculate Subnet Details
```bash
python3 scripts/subnet_calc.py 10.10.20.0/24
```

### 2. Run DNS & TCP Connectivity Diagnostics
```bash
python3 scripts/net_diag.py --host github.com --port 443 --timeout 3.0
```

---

## 🔐 Security Best Practices

- **Segmented VLANs:** Separate management, application, and VPN traffic with explicit firewall rules between subnets.
- **No Sensitive Captures:** `.pcap` and `.log` files are excluded via `.gitignore` to avoid leaking internal IP layouts or payload data.
- **Least-Privilege Firewalling:** Default-deny inter-VLAN policies with explicit port/protocol allowlists.

---

## 🔮 Future Improvements

- Add Containerlab or GNS3 topology definitions for multi-router BGP/OSPF simulations.
- Add automated traceroute and MTU path-discovery script.
