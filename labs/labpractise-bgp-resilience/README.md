# Multi-vendor BGP resilience and network automation

**ENG-MULTIVENDOR-BGP-RESILIENCE-V1 · LabPractise BYO Lab · December 24, 2026**

Independent, isolated engineering lab; not a production network or a connection to the operational hybrid communications platform.

## Architecture

![Notional LabPractise architecture and validation](../../docs/assets/labpractise-bgp-notional-architecture.png)

[LabPractise BGP resilience baseline (7 slides)](../../docs/LabPractise_BGP_Resilience_Lab_Baseline_2026-12-24.pptx) · [7-page PDF](../../docs/LabPractise_BGP_Resilience_Lab_Baseline_2026-12-24.pdf) · [Engineering brief, slide 15](../../docs/hybrid-comms-employer-brief-2026-12-24-v15.pptx) · [PDF viewing copy, page 15](../../docs/hybrid-comms-employer-brief-2026-12-24-v15.pdf) · [LabPractise](https://labpractise.com/) · [Ansible documentation](https://docs.ansible.com/).

Ten nodes, ten data-plane links, four Cisco IOS (IOL) routers, two Arista EOS edges, three Linux endpoints, one Ansible controller. The controller has zero data ports and reaches nine managed nodes through the platform management network; MCP supplies read-only inspection and validation. The operator launches the lab and runs the playbooks.

```mermaid
flowchart TD
    A["ISP-A · AS65001"] ---|eBGP| B["ISP-B · AS65002"]
    A ---|primary eBGP| E1["EDGE-01 · AS65010"]
    B ---|backup eBGP| E2["EDGE-02 · AS65010"]
    E1 ---|iBGP and OSPF| E2
    E1 ---|OSPF| C1["CORE-01"]
    E2 ---|OSPF| C2["CORE-02"]
    C1 ---|OSPF| C2
    C1 --- H1["CLIENT-01"]
    C2 --- H2["CLIENT-02"]
    A --- S["REMOTE-SERVER"]
    M["ANSIBLE-01 · management only"] -. logical management .-> A
    M -. logical management .-> B
    M -. logical management .-> E1
    M -. logical management .-> E2
    M -. logical management .-> C1
    M -. logical management .-> C2
    M -. logical management .-> H1
    M -. logical management .-> H2
    M -. logical management .-> S
```

### Address and port plan

| Endpoint | Address | Endpoint | Address |
| --- | --- | --- | --- |
| isp-a Ethernet0/1 | 10.10.0.1/30 | isp-b Ethernet0/1 | 10.10.0.2/30 |
| isp-a Ethernet0/3 | 10.10.0.5/30 | edge-01 Ethernet1 | 10.10.0.6/30 |
| isp-b Ethernet0/2 | 10.10.0.9/30 | edge-02 Ethernet1 | 10.10.0.10/30 |
| edge-01 Ethernet2 | 10.10.0.13/30 | edge-02 Ethernet2 | 10.10.0.14/30 |
| edge-01 Ethernet3 | 10.10.0.17/30 | core-01 Ethernet0/1 | 10.10.0.18/30 |
| edge-02 Ethernet3 | 10.10.0.21/30 | core-02 Ethernet0/1 | 10.10.0.22/30 |
| core-01 Ethernet0/2 | 10.10.0.25/30 | core-02 Ethernet0/2 | 10.10.0.26/30 |
| core-01 Ethernet0/3 | 10.10.101.1/24 | client-01 eth1 | 10.10.101.10/24 |
| core-02 Ethernet0/3 | 10.10.102.1/24 | client-02 eth1 | 10.10.102.10/24 |
| isp-a Ethernet0/2 | 10.10.200.1/24 | remote-server eth1 | 10.10.200.10/24 |

OSPF process 100, area 0; passive client interfaces; four internal point-to-point adjacency pairs. eBGP across provider links, iBGP between the enterprise edges with next-hop-self. The edge inbound policy accepts only 10.10.200.0/24, preferring ISP-A (local preference 200) over ISP-B (100); outbound policy permits only the two enterprise LAN /24s. Selective BGP-to-OSPF redistribution imports only the remote-server prefix, so the cores need no BGP process.

## Recorded outcome

4/4 OSPF adjacencies FULL; 4/4 unique BGP sessions established; 9/9 Ansible management checks passed. Four baseline ICMP checks yielded 20/20 replies. On primary uplink shutdown, both clients initially lost all five packets each; the backup path subsequently delivered 10/10 replies, and restoration delivered 10/10 with ISP-A preferred again. Observed BGP hold time was 180 seconds; precise interruption duration was not measured continuously. This is failover/failback after convergence, not uninterrupted service.

- [Detailed validation evidence](validation-2026-12-24.md)
- [Device access, save, rollback and reconstruction](recovery-runbook.md)
- [Reference topology and address plan](topology-reference.yml) (manual recreation, not importable)
- [Phase 1: addressing and OSPF](ansible/phase1.yml)
- [Phase 2: BGP and policy](ansible/phase2-bgp.yml)
- [Phase 3: selective redistribution and endpoint addressing](ansible/phase3-connectivity.yml)
- [Phase 5: save and back up](ansible/phase5-backup.yml)
- [Configuration snippets](configs/) derived from the deployed playbooks; not complete device configuration backups.

The four Ansible playbooks were read back from the actual automation host. The repository omits platform-generated management IPs, credential-bearing inventory and full running/backup configurations. December 24 offline recovery: the operator encrypted the six original configuration backups with Ansible Vault AES-256, verified the archive on the lab controller, downloaded the encrypted archive to an independent macOS workstation and matched its SHA-256 checksum. Decryption and extraction succeeded, and all six recovered configuration hashes matched the original manifest. Device-level restoration into a new topology remains untested. Linux runtime addressing is recreated by Phase 3. Rebuild from the templates requires a fresh generated inventory and repeat verification.

## Limits and next work

The tested failure is the ISP-A to EDGE-01 uplink, not an ISP-A device outage; the remote server is single-attached to ISP-A. BFD, timer tuning, impairment testing and a full independent rebuild remain future work. Separate lab environments (CML, cEOS Codespaces, hosted CloudVision training) are unchanged. No real operational or proprietary training data is included.
