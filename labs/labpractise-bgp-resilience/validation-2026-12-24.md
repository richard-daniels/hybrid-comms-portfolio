# December 24, 2026 — LabPractise engineering verification

Evidence: live MCP reads and bounded ICMP/traceroute tests, plus operator-executed Ansible playbooks. All addresses below are synthetic test addresses. Dates are local project dates, not a claim about platform clock synchronization.

| Check | Observed result |
| --- | --- |
| Running devices / topology | 10/10 ready; 10/10 specified data links present after adding ISP-A port 3 to EDGE-01 port 1 |
| Ansible management | 9/9 SUCCESS (pong); Paramiko fallback warning did not block the test |
| OSPF | 4/4 unique internal adjacency pairs FULL; edges learned both 10.10.101.0/24 and 10.10.102.0/24 |
| BGP | 4/4 unique sessions established; two enterprise prefixes advertised; remote 10.10.200.0/24 accepted |
| Normal preferred route | EDGE-02 best via 10.10.0.13, AS65001, localpref 200; backup via 10.10.0.9, AS65002 65001, localpref 100 |
| Redistribution | Both cores learned 10.10.200.0/24 via OSPF external type 2, distance 110, metric 1 |
| Initial failure | ISP-A Ethernet0/3 administratively down/down; stale primary peer initially established and both clients lost 5/5 probes |
| Converged failure | EDGE-02 selected AS65002 65001, localpref 100; EDGE-01 selected iBGP via 10.10.0.14; CORE-01 OSPF external route sourced by 10.255.0.2 |
| Primary restoration | ISP-A Ethernet0/3 up/up; EDGE-01 peer 10.10.0.5 Established; EDGE-02 again selected AS65001/localpref 200 |
| Baseline backups | Six named .cfg files confirmed in automation host backup directory; file contents and restore not inspected |

## ICMP samples

| Stage | Source → destination | Sent | Received | Loss | Mean RTT (ms) |
| --- | --- | ---: | ---: | ---: | ---: |
| Normal | client-01 → remote-server | 5 | 5 | 0% | 34.550 |
| Normal | client-02 → remote-server | 5 | 5 | 0% | 75.334 |
| Normal | client-01 → client-02 | 5 | 5 | 0% | 39.687 |
| Normal | remote-server → client-01 | 5 | 5 | 0% | 17.396 |
| Initial outage | client-01 → remote-server | 5 | 0 | 100% | — |
| Initial outage | client-02 → remote-server | 5 | 0 | 100% | — |
| Converged backup | client-01 → remote-server | 5 | 5 | 0% | 35.624 |
| Converged backup | client-02 → remote-server | 5 | 5 | 0% | 52.771 |
| Restored | client-01 → remote-server | 5 | 5 | 0% | 15.659 |
| Restored | client-02 → remote-server | 5 | 5 | 0% | 35.193 |

Short, separate emulation samples; not sustained traffic, a statistical latency benchmark or a continuous outage measurement.

## Observed backup traceroute

```text
1  10.10.101.1    CORE-01
2  10.10.0.17     EDGE-01
3  10.10.0.14     EDGE-02
4  10.10.0.9      ISP-B
5  10.10.0.1      ISP-A
6  10.10.200.10   REMOTE-SERVER
```

Normal traceroute returned ISP-A 10.10.0.5 and destination, with the first two hops not responding. The restored control plane preferred the original path; both endpoints passed ICMP after restoration.

## Engineering finding

EDGE-01 reported keepalive 60 seconds and negotiated hold time 180 seconds, with 13 seconds remaining at one inspection before eventual withdrawal. Remote carrier did not immediately tear down its BGP peering when ISP-A administratively shut the test link. Initial traffic was blackholed, then recovered through ISP-B. Do not infer an exact 180-second outage. The measured data supports converged resilience, not hitless failover. Future controlled tests can use timestamped continuous probes, shorter negotiated timers or BFD, and link delay/loss. No such enhanced test or total ISP-A failure test was performed.

## Offline configuration file recovery — December 24, 2026

| Acceptance check | Result |
| --- | --- |
| Source SHA-256 manifest | 6/6 matched on LabPractise automation host |
| Ansible Vault AES-256 archive | Encryption and decryption passed; decrypted archive matched source bytes |
| Offline export | Encrypted archive SHA-256 matched on independent macOS workstation |
| Offline decryption and extraction | Passed |
| Recovered configurations | core-01, core-02, edge-01, edge-02, isp-a and isp-b all passed SHA-256 checks |
| Operational device reconstruction | Not tested |

Evidence: operator-provided LabPractise and macOS terminal results, including the final `OFFLINE RECOVERY PASSED` output. Initial password and clipboard-transfer attempts did not pass; the second encrypted archive was verified on the source and downloaded as a checksum-matched file before successful offline recovery. No raw configuration, generated inventory, archive contents, or passwords are included in the repository. Temporary plaintext recovery files were created in a restricted directory and removed by the test script; permanent storage retains only the encrypted archive. Operational KO6NIS Ansible, LabPractise management and independent workstation recovery remain separate. This validates file recovery, not configuration application, full device restoration, restart persistence, or a rebuilt fabric.
