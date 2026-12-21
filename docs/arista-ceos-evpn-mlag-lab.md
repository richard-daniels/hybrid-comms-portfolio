# Arista cEOS EVPN/MLAG Lab — December 2026

## Overview
A six-node virtual data-center fabric in GitHub Codespaces uses Arista cEOS 4.34.2F, Containerlab, Ansible and Arista Validated Designs (AVD). The lab comprises two spine switches (`s01`, `s02`) and four leaf switches (`l01`–`l04`).

The physical virtual topology consists of eight spine-to-leaf links (each leaf connects to both spines) plus two links per MLAG pair. See the editable notional architecture in the baseline presentation.

## Evidence from 18 December 2026
- Containerlab inspection: all six cEOS containers running.
- Ansible eAPI hostname verification with encrypted Vault credential: six of six successful.
- Startup configuration and account synchronization checks: six of six passed.
- Local recovery snapshot created successfully without restarting the containers.

## How to access
This is an **interactive Codespaces lab**, not a public hosted network service. Authorized users resume their Codespace at https://github.com/codespaces, then run:

```bash
containerlab inspect -t /workspaces/arista-codespaces-v1/fabric.clab.yml
docker exec -it clab-arista-evpn-mlag-s01 Cli
```

Within the EOS CLI, run `enable` and read-only commands such as `show version` or `show interfaces status`. Paths assume the documented Codespaces workspace layout; cloning this portfolio alone does not instantiate the lab.

## Engineering workflow
AVD build uses `eos_designs` and `eos_cli_config_gen`; deployment uses `eos_config_deploy_eapi`; validation playbook uses `anta_runner`.

## Validation boundary
This is a **working baseline**, not a completed production or end-to-end test. Reproducibility of AVD-generated credentials, clean AVD rebuild/redeploy, full ANTA and host-to-host forwarding remain open; cross-pod VRF1 diagnostic loopback forwarding passed on December 20. No private credentials, account hashes, Vault files or recovery snapshots are published here.

## Standalone PowerPoint and historical runtime status (16:01, December 18, 2026)

[Arista cEOS lab baseline (8 slides)](Arista_cEOS_Lab_Baseline_2026-12-18.pptx). Earlier control-plane checks recorded all four leaves in MLAG Active state with peer links up, eight established EVPN sessions to the spines, and four Vxlan1 interfaces up. At 16:01, Containerlab reported all six containers as **exited** and Docker refused CLI access. The reason for exit has not been established. The saved baseline does not prove current runtime health.

For recovery, resume the existing Codespace and check Docker exit status. Try Containerlab's lifecycle start, then verify all 24 expected Ethernet endpoints (12 links) and rerun protocol and eAPI checks. If interfaces are absent, preserve and verify existing startup configurations and backup before a Containerlab redeploy **without cleanup**. Avoid raw Docker-only restart as proof of fabric recovery. Do not rebuild AVD or discard the saved files during initial recovery.

## December 20 recovery and revalidation

The original secured fabric was recreated using protected startup configurations after lifecycle start restored only management interfaces. Six switches, 12 fabric links, eight EVPN sessions, four Active MLAG leaves, four VXLAN interfaces and six Vault-backed eAPI checks passed. Cross-pod VRF1 diagnostic loopback pings passed in both directions: 10/10 replies, zero loss. See the [dated recovery and validation record](../labs/arista-evpn-mlag/validation-2026-12-20.md) for scope and measured RTTs. The latest evidence is dated, not live status.

## Published topology and architecture

- [Notional spine-leaf architecture PNG](assets/arista-ceos-notional-architecture.png) (baseline slide 2).
- [Reviewed sanitized EOS and AVD configuration baseline](../labs/arista-evpn-mlag/baseline-2026-12-18/README.md). Published December 20, 2026: six device templates, full Containerlab topology with relative startup paths, Ansible inventory, group variables and build/deploy/validation playbooks. The export was reviewed against the recorded topology; it is reference-only, not a newly validated deployment.

## December 21 acceptance and repeatable lifecycle

December 21 closeout: 6/6 switches, 12/12 inter-switch links, 2/2 active MLAG domains, 10/10 unique IPv4 BGP sessions, 8/8 EVPN sessions and 6/6 startup-config SHA-256 matches. Direct underlay ICMP returned 24/24 replies (0% loss) on the earlier recovered deployment. Repeatable start/stop was validated on the existing four-core Codespace. End-to-end VXLAN host forwarding and failover remain untested. December 20 evidence separately includes 6/6 eAPI hostname checks, 4/4 Vxlan1 interfaces up, and 10/10 bidirectional cross-pod VRF1 diagnostic loopback replies.

See [December 21 validation and runbook](../labs/arista-evpn-mlag/validation-2026-12-21.md). For the secured lab, deploy with six workers and skip post-deploy; allow 8–10 minutes, then verify CLI readiness and control-plane state manually. Stop by destroying the lab without cleanup; the graceful option stalled in this environment. Do not deploy the sanitized configuration reference as-is. The 18 December topology image remains correct; its date is retained for provenance.
