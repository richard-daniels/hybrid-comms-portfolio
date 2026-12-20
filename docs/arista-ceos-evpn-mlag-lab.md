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
This is a **working baseline**, not a completed production or end-to-end test. Reproducibility of AVD-generated credentials, clean rebuild/redeploy, and end-to-end forwarding remain open. No private credentials, account hashes, Vault files or recovery snapshots are published here.

## Standalone PowerPoint and runtime status (16:01, December 18, 2026)

[Arista cEOS lab baseline (7 slides)](Arista_cEOS_Lab_Baseline_2026-12-18.pptx). Earlier control-plane checks recorded all four leaves in MLAG Active state with peer links up, eight established EVPN sessions to the spines, and four Vxlan1 interfaces up. At 16:01, Containerlab reported all six containers as **exited** and Docker refused CLI access. The reason for exit has not been established. The saved baseline does not prove current runtime health.

For recovery, resume the existing Codespace and check Docker exit status. Try Containerlab's lifecycle start, then verify all 24 expected Ethernet endpoints (12 links) and rerun protocol and eAPI checks. If interfaces are absent, preserve and verify existing startup configurations and backup before a Containerlab redeploy **without cleanup**. Avoid raw Docker-only restart as proof of fabric recovery. Do not rebuild AVD or discard the saved files during initial recovery.

## Published topology and architecture

- [Notional spine-leaf architecture PNG](assets/arista-ceos-notional-architecture.png) (baseline slide 2).
- [Reviewed sanitized EOS and AVD configuration baseline](../labs/arista-evpn-mlag/baseline-2026-12-18/README.md). Published December 20, 2026: six device templates, full Containerlab topology with relative startup paths, Ansible inventory, group variables and build/deploy/validation playbooks. The export was reviewed against the recorded topology; it is reference-only, not a newly validated deployment.
