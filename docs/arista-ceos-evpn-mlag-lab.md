# Arista cEOS EVPN/MLAG Lab — December 2026

## Overview
A six-node virtual data-center fabric in GitHub Codespaces uses Arista cEOS 4.34.2F, Containerlab, Ansible and Arista Validated Designs (AVD). The lab comprises two spine switches (`s01`, `s02`) and four leaf switches (`l01`–`l04`).

```text
             s01          s02
               \          /
                \        /
           l01  l02    l03  l04
           [leaf pair]  [leaf pair]
```
*Conceptual roles only; diagram is not a physical port-level wiring map.*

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
