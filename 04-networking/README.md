## 🌐 Networking Fundamentals

My study notes on core networking concepts for DevOps, covering everything from the basics of LANs and WANs through the OSI model, DNS, routing, subnetting, NAT, troubleshooting and cloud networking.

---

## 📑 Table of Contents

1. [Introduction to Fundamentals](#1-introduction-to-fundamentals)
2. [TCP vs UDP](#2-tcp-vs-udp)
3. [The OSI Model](#3-the-osi-model)
4. [The TCP/IP Model](#4-the-tcpip-model)
5. [DNS (Domain Name System)](#5-dns-domain-name-system)
6. [Routing](#6-routing)
7. [Subnetting](#7-subnetting)
8. [NAT (Network Address Translation)](#8-nat-network-address-translation)
9. [Network Troubleshooting](#9-network-troubleshooting)
10. [Cloud Networking](#10-cloud-networking)

---

## 1. Introduction to Fundamentals

A **network** connects devices so they can share information, communicate and share resources.

| Term | Description |
|------|-------------|
| **LAN** (Local Area Network) | Covers a small area such as a home or office; connects devices to share resources |
| **WAN** (Wide Area Network) | Covers a large area such as a city or country; connects multiple LANs |
| **Switch** | Connects devices within the same network and manages data flow inside a LAN |
| **Router** | Directs traffic between networks and connects different networks together |
| **Firewall** | Protects networks from unauthorised access by monitoring and controlling incoming and outgoing traffic |
| **IP Address** | Unique identifier for a device on a network |
| **MAC Address** | Unique identifier assigned to a network interface |
| **Port** | Logical endpoint for communication |
| **Protocol** | A set of rules governing data transmission |

---

## 2. TCP vs UDP

| | **TCP** (Transmission Control Protocol) | **UDP** (User Datagram Protocol) |
|---|---|---|
| Connection | Connection-oriented; requires a "handshake" | Connectionless; no prior communication needed |
| Reliability | Reliable, data arrives in the correct order | Fast but less reliable |
| Extras | Error-checking and flow control | Simple send/receive |
| Use cases | Any bidirectional communication | Real-time applications, DNS, VPN |

---

## 3. The OSI Model

The **Open Systems Interconnection (OSI)** model splits network communication into 7 layers.

**Why do we need a communication model?**
- **Application independence:** developers don't need to understand the underlying network infrastructure.
- **Simplified management:** network equipment is easier to manage.
- **Decoupled innovation:** each layer can evolve independently without affecting the whole system.

| # | Layer | Function | Examples / Components |
|---|-------|----------|-----------------------|
| 7 | **Application** | Provides network services directly to applications (end-user layer) | HTTP, FTP, SMTP, SSH, DNS, IRC |
| 6 | **Presentation** | Translates data between the application layer and the network; makes sure data is in a usable format | Encryption, data formatting: SSL, MPEG, JPEG |
| 5 | **Session** | Manages sessions between applications; establishes, maintains and terminates connections | APIs, sockets, Winsock |
| 4 | **Transport** | Provides reliable end-to-end data transfer; segments and reassembles data | TCP, UDP |
| 3 | **Network** | Decides how data reaches the recipient; handles packet forwarding and routing | IP addresses, routers, ICMP, IPSec, IGMP |
| 2 | **Data Link** | Node-to-node transfer of **frames**; detects (and possibly corrects) errors from the physical layer | MAC addresses, switches, bridges, Ethernet, PPP |
| 1 | **Physical** | Transmits the raw bit stream over a physical medium | Cables (coax, fibre), wireless, hubs, repeaters, NICs |

> 💡 **Data flow:** the **sender** passes data down from Layer 7 to Layer 1, adding headers at each step (encapsulation). The **receiver** passes it back up from Layer 1 to Layer 7, removing them (decapsulation).

---

## 4. The TCP/IP Model

A simpler, 4-layer model used by the modern internet:

| Layer | Protocols |
|-------|-----------|
| **Application** | HTTP, TLS, DNS |
| **Transport** | TCP, UDP |
| **Internet** | IP |
| **Network Access** | Ethernet, Wireless LAN |

---

## 5. DNS (Domain Name System)

DNS **translates domain names into IP addresses**, so humans can navigate the internet using names instead of numbers.

### Components

**Name servers:** servers that load DNS settings and configurations.
- **Authoritative:** resolves the IP address directly.
- **Recursive:** queries other servers to resolve the domain.

**Zone files:** store information about a domain and help name servers answer queries they can't answer directly.

**Records:** entries in a zone file. Each record has:

| Field | Description |
|-------|-------------|
| Record name | The domain name being queried |
| TTL (Time to Live) | How long the record is valid before it needs refreshing |
| Class | Namespace of the record information |
| Type | Type of record (A, AAAA, MX, etc.) |
| Data | The actual information, e.g. the IP address for an A record |

### Common Record Types

| Record | Name | Purpose |
|--------|------|---------|
| `A` | Address (IPv4) | Maps a domain name to an IPv4 address |
| `AAAA` | Address (IPv6) | Maps a domain name to an IPv6 address |
| `CNAME` | Canonical Name | Alias of one name to another, so multiple names can point to the same address |
| `MX` | Mail Exchanger | Specifies the mail server that receives email for the domain |
| `NS` | Name Server | Identifies the name servers for the domain |
| `PTR` | Pointer | Reverse lookup (IP → name) |
| `SOA` | Start of Authority | Holds administrative information about the zone |
| `SRV` | Service Location | Locates specific services |
| `TXT` | Text | Free text, commonly used for verification and SPF (Sender Policy Framework) data |

### How DNS Works

DNS is hierarchical: **Root servers → Top-Level Domain (TLD) servers (e.g. `.com`) → Authoritative name servers → Zone/zone file**.

**Resolution of `www.example.com`:**
1. The user's request goes to a **DNS resolver**.
2. The resolver asks a **root server**, which says to go to the `.com` TLD server.
3. The resolver asks the **TLD server**, which points to the domain's authoritative name server.
4. The resolver asks the **authoritative name server**, which returns the IP address (e.g. `192.0.2.53`).
5. The resolver returns the IP to the user.

- A **Domain Registrar** lets you buy and register domains through its relationships with TLD registries.
- A **DNS Hosting Provider** runs the name servers that host your DNS zones.

### DNS Tools

```bash
nslookup example.com     # Basic DNS information
dig example.com          # Detailed DNS information
dig NS example.com       # Find which name servers a domain uses
```

### The `/etc/hosts` File

A local file that maps domain names to IP addresses. Its entries **take precedence over DNS**.

```
127.0.0.1   localhost
192.168.1.10   myserver.local
```

---

## 6. Routing

**Routing** is the process of choosing the paths data takes across networks, so it reaches its destination efficiently.

**How it works:** routers use **routing tables** to choose the best path.

**Why it matters for DevOps:**
- Optimises network performance
- Ensures reliable application delivery
- Is essential for managing complex infrastructure

| | **Static Routing** | **Dynamic Routing** |
|---|---|---|
| Configuration | Routes set manually by administrators | Routes adjust automatically to network conditions |
| Scalability | Simple but not scalable | Scalable and adaptable |
| Mechanism | Fixed paths | Uses routing protocols to find the best path |

**Common routing protocols:**
- **OSPF** (Open Shortest Path First)
- **BGP** (Border Gateway Protocol)

---

## 7. Subnetting

**Subnetting** divides a network into smaller networks for better management and efficiency.

- **CIDR (Classless Inter-Domain Routing) notation:** a method for allocating IP addresses and routing packets, e.g. `/26`.
- **Subnet mask:** defines which part of an address is the network and which part is the host.

### 🧮 Worked Example: `192.168.1.0/26`

**1. What does `/26` mean?**
An IPv4 address has 32 bits. `/26` means:
- **Network bits:** 26
- **Host bits:** 32 − 26 = **6**

Subnet mask: **`255.255.255.192`**, because the last octet in binary is `11000000` = 192.

**2. Number of usable hosts**

```
Usable hosts = 2^h − 2      (h = number of host bits)
             = 2^6 − 2 = 64 − 2 = 62
```
We subtract 2 because one address is reserved for the **network** and one for **broadcast**.

**3. Network address**

```
Subnet size = 256 − 192 = 64
```
Subnets start at `.0`, `.64`, `.128` and `.192`. Our IP ends in `.0`, so it's in the first subnet.

**4. Broadcast address**
This is the last address before the next subnet (`.64`): **`192.168.1.63`**

**5. Summary**

| Property | Value |
|----------|-------|
| Subnet mask | `255.255.255.192` |
| Network address | `192.168.1.0` |
| First usable IP | `192.168.1.1` |
| Last usable IP | `192.168.1.62` |
| Broadcast address | `192.168.1.63` |
| Usable hosts | **62** |

---

## 8. NAT (Network Address Translation)

NAT **translates private IP addresses to a public IP address**, so devices on an internal network can communicate with the internet.

**Process:**
1. Internal devices use private IP addresses.
2. The router translates the private IP to a public IP.
3. Traffic can now reach external networks.

| Type | Description |
|------|-------------|
| **Static NAT** | Maps one private IP to one public IP |
| **Dynamic NAT** | Maps private IPs to a pool of public IPs |
| **PAT** (Port Address Translation) | Many devices share **one** public IP, told apart by port numbers |

**Benefits for DevOps engineers:**
- Conserves public IP addresses
- Improves network security
- Simplifies network design and management

---

## 9. Network Troubleshooting

**Common issues:**
- Connectivity loss
- Slow network performance
- IP address conflicts
- DNS resolution failures

**Common tools:**

```bash
ping google.com          # Test network connectivity
traceroute google.com    # Trace the path data takes to its destination
nslookup google.com      # Query DNS information
```

---

## 10. Cloud Networking

| Component | Description |
|-----------|-------------|
| **VPC** (Virtual Private Cloud) | Your own private network in the cloud |
| **Subnets** | Subdivisions of your VPC |
| **Gateways** | Connect your VPC to external networks |

---

## 📚 Quick Reference

| Concept | One-liner |
|---------|-----------|
| OSI | 7 layers: **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way (Physical → Application) |
| TCP | Reliable, ordered, connection-based |
| UDP | Fast, connectionless, best-effort |
| DNS | Turns names into IPs |
| Subnet hosts | `2^h − 2` |
| NAT | Private IP ↔ Public IP |

