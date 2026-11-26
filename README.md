# Global Hybrid Communications Platform

**Reference architecture · Personal amateur radio and telecommunications testbed**

## Overview

The platform explores how radio and digital voice networks can interoperate with SIP telephony over resilient IP transport. It also illustrates where SDR workloads, remote access and cloud services fit in the broader design.

## Architecture

![Five logical domains from RF and radio through voice bridging, SIP telephony and WAN transport to external networks](docs/assets/architecture.png)

| Domain | Role in the reference design |
| --- | --- |
| RF and radio | Groups analog and digital radio, RF linking nodes and SDR reception workloads. |
| Digital voice and bridging | Connects compatible radio voice paths to IP voice through switching and linking services. |
| Telephony and SIP | Uses an Asterisk IP PBX and SIP services to illustrate call control and routing. |
| WAN transport | Models a primary WAN and a satellite backup WAN for continuity during a link outage. |
| External networks | Represents the public telephone network and cloud service boundaries. |

The voice path runs through radio nodes, digital voice bridging and the SIP core. SDR data reception and logging are separate workloads within the radio domain.

## Engineering decisions

- **Define integration boundaries.** Record what crosses each interface, which direction it travels, and what happens when a dependency is unavailable.
- **Limit management access.** Treat service access and administrative access as separate design concerns.
- **Design for recovery.** Include expected outage behavior, recovery steps, and evidence of a successful restore in the validation plan.

## Validation

**Reported lab results.** The source graphic reports internal and external voice calls, RF-to-VoIP bridging, SDR data capture and logging, WAN failover, and remote access. Supporting test records are pending public review.

**Publicly validated results.** Pending publication of evidence.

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

The logical diagram is adapted from the system overview. It shows terrestrial primary WAN and satellite failover. The separate test worksheet records the evidence needed to publish measured results.
