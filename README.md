[![Rich Daniels — IT, network and systems integration, SATCOM, secure communications and RF; wireless, VoIP, networks, SDR, cloud services and automation with Ansible, Linux/RHEL and Unix.](docs/assets/banner.png)](docs/assets/banner.png)

# Global Hybrid Communications Platform

**Reference architecture · Personal amateur radio and telecommunications testbed**

**Rich Daniels**<br>
IT | Network & Systems Integration Engineer | SATCOM | Secure Communications | RF<br>


## 60-second engineering overview

This independent portfolio demonstrates network architecture, resilient IP transport, systems integration, automation and verification. Start with the [employer-facing portfolio](https://richard-daniels.github.io/hybrid-comms-portfolio/#case-studies) or the [15-page engineering brief (PDF)](https://github.com/richard-daniels/hybrid-comms-portfolio/raw/2e1cf3d01390e933df3908d8feab96605f685357/docs/hybrid-comms-employer-brief-2026-12-24-v15.pdf).

| Featured engineering case study | Demonstrated result |
| --- | --- |
| [Cisco CML enterprise dual-WAN](labs/cml/dual-wan/v2.1/README.md) | Ten-node topology, two FULL OSPF neighbors, 8/8 bidirectional cross-site ICMP replies in the recorded baseline; controlled backup-path selection and restoration. Six missed replies were observed during the transition, not a formal convergence measurement. |
| [Arista cEOS EVPN/MLAG fabric](labs/arista-evpn-mlag/validation-2026-12-21.md) | Six switches, 12/12 inter-switch links, 10 IPv4 BGP sessions, eight EVPN sessions, two active MLAG domains, 24/24 direct underlay replies on the earlier recovered run and verified lifecycle. Host-to-host VXLAN and failover remain deferred. |
| [Multi-vendor BGP resilience and Ansible](labs/labpractise-bgp-resilience/README.md) | 4/4 OSPF and 4/4 BGP sessions; 9/9 management checks; 20/20 normal ICMP replies and 10/10 after converged failover and restoration. Initial outage had 100% loss in two short tests. |
| [Multi-region IPv6 transport](#december-2026--multi-region-ipv6-transport-validation) | Toronto–Tokyo WireGuard-over-Tailscale transport, source-preserving routing and successful recovery of both cloud nodes after controlled reboot. Verification covers the exercised IPv6 path, not general service availability. |

**Technical skills:** Cisco IOS, OSPF, VLANs, Arista EOS, BGP EVPN/VXLAN, MLAG, IPv6, policy-based routing, Ansible/AVD, BGP route policy, MCP-assisted verification, Containerlab, CML, Linux/RHEL, Unix, cloud infrastructure, satellite communications, RF, SIP/VoIP and systems integration. The project records distinguish observed test outcomes from deferred work.

## Engineering evidence index

Find existing engineering artifacts by project and evidence type. The records distinguish observed results from design intent, historical tests, and deferred work.

| Engineering project | Architecture | Validation | Implementation & recovery | Brief |
| --- | --- | --- | --- | --- |
| Global hybrid communications | [System architecture](https://richard-daniels.github.io/hybrid-comms-portfolio/case-study.html#architecture) · [Topology](docs/assets/public-network-topology.png) | [Verification](https://richard-daniels.github.io/hybrid-comms-portfolio/lab-artifacts.html#december-validation) · [WAN evidence](https://richard-daniels.github.io/hybrid-comms-portfolio/lab-artifacts.html#failover) | [Public examples](examples/README.md) · [Technical reference](https://richard-daniels.github.io/hybrid-comms-portfolio/technical-reference.html) | [15-slide PPTX](https://github.com/richard-daniels/hybrid-comms-portfolio/raw/2e1cf3d01390e933df3908d8feab96605f685357/docs/hybrid-comms-employer-brief-2026-12-24-v15.pptx) · [PDF](https://github.com/richard-daniels/hybrid-comms-portfolio/raw/2e1cf3d01390e933df3908d8feab96605f685357/docs/hybrid-comms-employer-brief-2026-12-24-v15.pdf) |
| Cisco CML dual-WAN | [Diagram](docs/assets/cisco-cml-notional-architecture.png) | [Recorded checks](labs/cml/dual-wan/v2.1/README.md#verification-checklist) | [YAML](labs/cml/dual-wan/v2.1/Cisco-Enterprise-Dual-WAN-Lab-v2.1-Portable.template.yaml) · [Templates & recovery](labs/cml/dual-wan/v2.1/README.md#local-import-and-recovery) | [7-slide PPTX](docs/Cisco_CML_Dual_WAN_Lab_Baseline_v2.1_2026-12-18.pptx) |
| Arista cEOS EVPN/MLAG | [Diagram](docs/assets/arista-ceos-notional-architecture.png) | [Closeout](labs/arista-evpn-mlag/validation-2026-12-21.md) · [Earlier checks](labs/arista-evpn-mlag/validation-2026-12-20.md) | [EOS / AVD / topology](labs/arista-evpn-mlag/README.md#published-artifacts) · [Recovery](labs/arista-evpn-mlag/backup-and-rollback-runbook.md) | [8-slide PPTX](docs/Arista_cEOS_Lab_Baseline_2026-12-18.pptx) |
| LabPractise multi-vendor BGP | [Diagram](docs/assets/labpractise-bgp-notional-architecture.png) | [Test results](labs/labpractise-bgp-resilience/validation-2026-12-24.md) | [Configs & playbooks](labs/labpractise-bgp-resilience/README.md) · [Recovery](labs/labpractise-bgp-resilience/recovery-runbook.md) | [7-slide PPTX](docs/LabPractise_BGP_Resilience_Lab_Baseline_2026-12-24.pptx) · [PDF](docs/LabPractise_BGP_Resilience_Lab_Baseline_2026-12-24.pdf) |
| Multi-region IPv6 transport | [Transport design](https://richard-daniels.github.io/hybrid-comms-portfolio/case-study.html#multi-region-ipv6) | [Reboot verification](#december-2026--multi-region-ipv6-transport-validation) | Operational configs withheld | [Case study](https://richard-daniels.github.io/hybrid-comms-portfolio/case-study.html#multi-region-ipv6) |

For a quick review, start with the employer brief and featured case studies above. For hands-on review, follow the implementation and recovery links. Public examples are sanitized or synthetic; operational credentials and raw backups are excluded.

## December 2026 — Multi-vendor BGP resilience and automation

December 24 LabPractise BYO baseline: ten nodes and ten data links, 9/9 Ansible management checks, four FULL OSPF adjacency pairs and four established eBGP/iBGP sessions. Four normal ICMP checks yielded 20/20 replies. Both clients initially lost all probes after primary uplink shutdown; the converged backup and restored primary each delivered 10/10 replies. The negotiated BGP hold timer was 180 seconds; exact outage duration was not measured. The exercise validates converged failover and failback, not uninterrupted service or total provider failure.

December 24 offline recovery: the operator encrypted the six original configuration backups with Ansible Vault AES-256, verified the archive on the lab controller, downloaded the encrypted archive to an independent macOS workstation and matched its SHA-256 checksum. Decryption and extraction succeeded, and all six recovered configuration hashes matched the original manifest. Device-level restoration into a new topology remains untested.

[Architecture, IP plan and exercised playbooks](labs/labpractise-bgp-resilience/README.md) · [Validation evidence](labs/labpractise-bgp-resilience/validation-2026-12-24.md) · [Device access, backup and reconstruction](labs/labpractise-bgp-resilience/recovery-runbook.md).

The independently exercised CML and Arista Codespaces baselines remain unchanged; original engineering brief slides 1–14 are preserved, and slide 15 adds the LabPractise diagram and evidence.

## December 2026 — Arista cEOS EVPN/MLAG Codespaces Lab

December 21 closeout: 6/6 switches, 12/12 inter-switch links, 2/2 active MLAG domains, 10/10 unique IPv4 BGP sessions, 8/8 EVPN sessions and 6/6 startup-config SHA-256 matches. Direct underlay ICMP returned 24/24 replies (0% loss) on the earlier recovered deployment. Repeatable start/stop was validated on the existing four-core Codespace. End-to-end VXLAN host forwarding and failover remain untested. December 20 evidence separately includes 6/6 eAPI hostname checks, 4/4 Vxlan1 interfaces up, and 10/10 bidirectional cross-pod VRF1 diagnostic loopback replies. See the [December 21 closeout](labs/arista-evpn-mlag/validation-2026-12-21.md) and [December 20 evidence](labs/arista-evpn-mlag/validation-2026-12-20.md).


### Operator procedures and hosted CloudVision learning

- [Device access](labs/arista-evpn-mlag/device-access-runbook.md) and [backup/rollback](labs/arista-evpn-mlag/backup-and-rollback-runbook.md).
- [Arista Community Labs and original Codespaces](labs/arista-evpn-mlag/arista-community-labs.md).
- [Hosted CloudVision training design](labs/arista-evpn-mlag/cloudvision-integration-design.md) and [separate-environment architecture diagram](labs/arista-evpn-mlag/cloudvision-architecture.md).
- [Repository validation correction](labs/arista-evpn-mlag/repository-validation-2026-12-21.md).

CloudVision is planned for Arista-hosted lab exercises only, not the independent Containerlab fabric. No change to EOS, topology or presentation artifacts is required.

## Standalone network lab baselines

The 15-slide public employer brief covers the hybrid communications platform. Slide 13 integrates the operational network, Cisco CML dual-WAN baseline, and Arista cEOS EVPN/MLAG fabric as separate validation environments in a notional architecture. Slide 14 presents the December 21 control-plane and lifecycle closeout, with December 20 diagnostic loopback evidence retained separately. Slide 15 adds the independent LabPractise multi-vendor BGP/OSPF and Ansible architecture, with December 24 validation and limitations. The full December 21 closeout is linked above. The standalone PowerPoints use a common dark-navy, teal and Calibri design, and each includes a notional architecture diagram.

Open the [engineering evidence index](#engineering-evidence-index) for the Cisco CML, Arista cEOS and LabPractise standalone briefs (7, 8 and 7 slides respectively), including the LabPractise PDF viewing copy.

- [Cisco CML v2.1 portable YAML, ten node configuration templates and recovery procedure](labs/cml/dual-wan/v2.1/README.md) — sanitized from the exercised baseline; local credential substitution and repeat validation required.
- [Arista cEOS configuration baseline and topology](labs/arista-evpn-mlag/README.md) — reviewed six EOS templates, full Containerlab YAML, inventory, AVD variables and playbooks; sanitized reference-only export and lifecycle runbook.

## Overview

Asterisk, DVSwitch, and AllStarLink 3 (ASL3) run together on a cloud VPS. The Raspberry Pi 4B runs OpenMediaVault only, and the Raspberry Pi 5 is the dedicated ADS-B receiver.

The platform uses resilient IP transport for amateur radio linking and SIP telephony. It also illustrates where SDR workloads, remote access and cloud services fit in the broader design.

## Architecture

![Separate amateur radio and telephone routes, with shared Asterisk services and endpoint permissions](docs/assets/architecture.png)

| Domain | Role in the reference design |
| --- | --- |
| RF and radio | Groups analog and digital radio, RF linking nodes and SDR reception workloads. |
| Digital voice and bridging | Connects compatible radio voice paths to IP voice through switching and linking services. |
| Telephony and SIP | Uses an Asterisk IP PBX and SIP services to illustrate call control and routing. |
| WAN transport | Models a primary WAN and a satellite backup WAN for continuity during a link outage. |
| External networks | Represents the public telephone network and cloud service boundaries. |

The radio route uses a hotspot, DVSwitch and AllStarLink 3. The telephone route uses Asterisk and a SIP provider. Controlled tests confirmed direct radio dialing from three internal extensions. The inbound IVR uses a separate transfer context limited to internal phones. See the [amateur radio operating boundary](docs/technical-reference.html#regulatory).

## December 2026 — Distributed Communications Architecture

The engineering testbed now has separate Asterisk/AllStarLink 3/DVSwitch voice and RF services and a FreeSWITCH/FSPBX multimedia service. They exchange approved SIP audio routes across a private encrypted overlay. Native SIP clients, browser-based WebRTC, audio/video conferencing and a controlled external SIP video test were exercised in operator-accepted laboratory checks.

The public telephone service remains logically separated from private amateur-radio paths. Communications privacy includes TLS/SRTP on compatible private endpoint paths, while the private inter-PBX trunk uses encrypted overlay transport. This is not a claim of end-to-end media encryption for all public or external legs.

Engineering change control, Git/Ansible configuration management, security review and verification tracking support the reference baseline. Full deployment-template reconciliation, broader endpoint regression, automated certificate deployment and disaster-recovery exercises remain follow-on work, not completed validations.

[View the distributed architecture diagram](docs/assets/distributed-architecture.svg) · [Read the December validation summary](docs/lab-artifacts.html#december-validation) · [Architecture case study](docs/case-study.html#distributed-architecture)

## December 2026 — Multi-Region IPv6 Transport Validation

A Toronto–Tokyo infrastructure lab demonstrated public IPv6 connectivity across regional cloud nodes using **WireGuard tunneling over a Tailscale private overlay**. The design applied **source-preserving IPv6 forwarding and policy-based routing** so the remote node could use its designated public IPv6 address without changing its native internet connectivity.

**Automated recovery** used systemd-managed WireGuard services and explicit startup ordering for persistent address assignment. Controlled reboots of **both nodes** passed post-startup verification: encrypted tunnel services and routing recovered, the remote public IPv6 address was restored, and source-bound outbound IPv6 connectivity was confirmed. The tests validate reboot recovery and the exercised IPv6 path; they do not establish general application availability or network failover performance.

The diagrams and measurements below represent earlier historical baselines unless individually dated otherwise.

## Engineering decisions

- **Define integration boundaries.** Record what crosses each interface, which direction it travels, and what happens when a dependency is unavailable.
- **Limit management access.** Treat service access and administrative access as separate design concerns.
- **Design for recovery.** Include expected outage behavior, recovery steps, and evidence of a successful restore in the validation plan.

## Validation

**Reported lab results.** The April 2026 lab overview reported internal and external voice calls, RF-to-VoIP bridging, SDR data capture and logging, WAN failover, and remote access. Supporting test records are pending public review.

**November 2026 controlled tests.** The two inbound numbers, both outbound routes, and internal transfers passed two-way audio checks. Direct radio access passed from all three internal extensions, and a private radio client passed transmit and receive audio. A staging run matched the active statements in five installed Asterisk files. The [public validation summary](docs/lab-artifacts.html#voice-validation) gives the evidence sources and remaining limits.

**Planned validation.** The existing showcase checklist informs the public test plan.

| Check | Evidence to capture |
| --- | --- |
| SIP and radio interoperability | Bidirectional audio checks and a dated pass/fail record for each approved test route. |
| WAN failover and recovery | An outage and recovery timeline, including how active sessions behave. |
| Voice performance | Repeatable measurements under defined load and network conditions. |
| Backup and restore | A controlled restore followed by a functional check. |

[Engineering portfolio](https://richard-daniels.github.io/hybrid-comms-portfolio/) · [GitHub profile](https://github.com/richard-daniels)

- [Logical network architecture](https://richard-daniels.github.io/hybrid-comms-portfolio/case-study.html#architecture)
- [Reference bill of materials](https://richard-daniels.github.io/hybrid-comms-portfolio/case-study.html#bom)
- [Satellite WAN failover test worksheet](https://richard-daniels.github.io/hybrid-comms-portfolio/lab-artifacts.html#failover)
- [Annotated codeplug field map](https://richard-daniels.github.io/hybrid-comms-portfolio/lab-artifacts.html#codeplug)

The April 2026 figures are historical observations without a linked configuration revision or test-run record. The failover worksheet lists the measurements needed to reproduce them.

[Download the employer-facing engineering brief (PowerPoint)](https://github.com/richard-daniels/hybrid-comms-portfolio/raw/2e1cf3d01390e933df3908d8feab96605f685357/docs/hybrid-comms-employer-brief-2026-12-24-v15.pptx) · [15-page PDF viewing copy](https://github.com/richard-daniels/hybrid-comms-portfolio/raw/2e1cf3d01390e933df3908d8feab96605f685357/docs/hybrid-comms-employer-brief-2026-12-24-v15.pdf) for the logical diagram, reference BOM, and reported failover observation.

[Technical architecture and ADS-B operations](https://richard-daniels.github.io/hybrid-comms-portfolio/technical-reference.html) documents the voice and telemetry paths, example segmentation, and Ansible, Linux/RHEL, and Unix skills.

The lab uses the Ubiquiti UniFi Network GUI and WLAN controller for routing, switching, wireless APs, VLANs, and WAN failover. The [failover worksheet](https://richard-daniels.github.io/hybrid-comms-portfolio/lab-artifacts.html#failover) defines the timing and evidence for each check.

The fifteen-slide public engineering brief covers the component overview, routing, reference equipment, automation, ADS-B telemetry, network topology, and equipment inventory. Slide-by-slide references should be verified against the current presentation before being published.

## Asset credits

- [Public network topology](docs/assets/public-network-topology.png) shows the telephone, amateur radio, private remote access, WAN, and telemetry routes without site-specific addresses or identifiers.
- [Public equipment inventory](docs/assets/public-equipment-inventory.png) groups equipment and services by role. The graphic uses text for vendor and model names.

- [Arista cEOS EVPN/MLAG notional architecture](docs/assets/arista-ceos-notional-architecture.png) — slide 2 of the approved Arista lab presentation.
- [Cisco CML enterprise dual-WAN notional architecture](docs/assets/cisco-cml-notional-architecture.png) — slide 2 of the approved Cisco CML lab presentation.
- [LabPractise multi-vendor BGP resilience notional architecture](docs/assets/labpractise-bgp-notional-architecture.png) — engineering brief slide 15. Original architecture by Rich Daniels; LabPractise is the emulation platform. Cisco, Arista and Ansible are technology identifiers, not endorsements.

The first two graphics are public adaptations of the detailed private topology and inventory slides. Cisco and Arista lab graphics are renders of their standalone baseline diagrams; LabPractise is rendered from slide 15 of the updated engineering brief.

The public homepage displays the high-legibility portfolio banner. Earlier banner versions used Simple Icons and Lucide Terminal; the associated [third-party notices](docs/third-party-notices.txt) are retained. The canonical [system architecture and routing diagram](docs/assets/architecture.png) shows the overall system and its access boundaries. Historical measurements remain in the validation records.

This portfolio documents personal projects developed independently of federal employment. It does not imply employer or government endorsement.

## Runnable examples and configuration worksheets

[Browse the public lab examples](examples/) for the Ansible idempotence demo, checksum-verified fixture restore, annotated ASL3/Asterisk/DVSwitch excerpts, and radio codeplug planning worksheets.


## December 2026 presentation reconciliation

The replacement fifteen-slide brief and role-level graphics describe the distributed voice and multimedia baseline. Historical test records remain historical; production template reconciliation and recovery validation remain deferred.
