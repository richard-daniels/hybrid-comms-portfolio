# Arista cEOS EVPN/MLAG — recovery and validation, December 20, 2026

**Result: recovered and verified in the original secured GitHub Codespace.** The following summarizes operator-supplied terminal output from the December 20 recovery exercise (approximately 21:53–21:58 local terminal time). It is a dated record, not a live availability monitor.

## Recovery sequence

- On December 18, the six-node fabric had passed the control-plane and management checks; a later inspection found every container exited. December 20 inspection recorded exit code 255 and no OOM kill on any of the six. The underlying shutdown cause is not established.
- Containerlab start brought all six cEOS 4.34.2F containers back, but only management interfaces were present. A running container alone did not establish fabric health.
- The existing six startup configurations were protected and their backups verified before Containerlab recreated the fabric from the saved topology and local startup configurations. No cleanup of saved configuration was requested. All twelve fabric connections were restored.
- Privileged EOS read-only checks and Vault-backed Ansible eAPI checks were used after redeployment. No raw credentials, password hashes, Vault material, backup files or unsanitized logs are published.

## Acceptance evidence

| Check | Observed result |
| --- | --- |
| Containerlab inspection | 6/6 switches running (two spines, four leaves) |
| Linux data-plane link interface status | 24/24 eth1–eth4 endpoints UP and LOWER_UP, representing 12 links |
| EVPN BGP adjacency | 8/8 distinct leaf-to-spine sessions established |
| MLAG | 4/4 leaves Active; both pairs connected, consistent peer configuration and peer links up |
| VXLAN interface | 4/4 Vxlan1 interfaces up/up |
| Ansible eAPI management | 6/6 expected hostnames returned SUCCESS, changed=false |

## Tenant VRF1 bidirectional diagnostic traffic

| Direction | Source → destination (Loopback101) | Replies | Loss | Mean RTT |
| --- | --- | --- | --- | --- |
| Pod0 to pod1 | l01 100.64.101.3 → l03 100.64.101.5 | 5/5 | 0% | 2.652 ms |
| Pod1 to pod0 | l03 100.64.101.5 → l01 100.64.101.3 | 5/5 | 0% | 2.636 ms |

These source-bound VRF1 ICMP tests demonstrate cross-pod diagnostic loopback reachability in the recovered fabric. They do not establish workload performance or L2 host-to-host traffic forwarding.

## Remaining boundaries

- Ethernet10/Ethernet20 endpoint hosts are not attached; host-to-host forwarding and failover tests remain open.
- Clean AVD regeneration/deployment with reproducible local credentials, full ANTA execution and direct remote-VTEP list revalidation were not demonstrated by this exercise.
- Ansible warned about the world-writable source directory and ignored automatic ansible.cfg discovery; correct the directory permissions or explicitly use a trusted configuration before future automation. The cryptography deprecation warning did not prevent the six successful checks.
- The [sanitized configuration baseline](baseline-2026-12-18/README.md) remains reference-only; locally restore the authorized credentials and validate before using it.
- Codespaces can stop; verify runtime and fabric links on resume rather than assuming this record proves present availability.

The [standalone baseline PowerPoint](../../docs/Arista_cEOS_Lab_Baseline_2026-12-18.pptx) retains the original December 18 slides and adds the December 20 validation result.
