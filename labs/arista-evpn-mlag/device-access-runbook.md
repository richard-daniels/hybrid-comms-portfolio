# Arista cEOS device access runbook

**Scope:** Independent six-switch EVPN/MLAG lab in GitHub Codespaces. This is not the Arista-hosted CloudVision lab.

## Resume and inspect

1. Open [GitHub Codespaces](https://github.com/codespaces) and resume the existing `network-lab-codespaces` environment. Do not create a new Codespace just to regain access.
2. Open a Linux terminal. Confirm the authorized working topology is present.

```bash
TOPO=/workspaces/arista-codespaces-v1/fabric.clab.yml
test -f "$TOPO" && containerlab inspect -t "$TOPO"
```

If all six devices are running, do not redeploy. If the lab has been intentionally stopped, use the [validated lifecycle procedure](validation-2026-12-21.md) to start it. For stopped containers or missing links after an interruption, first preserve the configurations and follow the [recovery runbook](backup-and-rollback-runbook.md). The sanitized GitHub topology and credential-free templates are not deployable replacements for the secured working lab.

## Device inventory

| Node | Role | Management IP | Docker container |
|---|---|---|---|
| s01 | Spine | 172.31.1.1 | clab-arista-evpn-mlag-s01 |
| s02 | Spine | 172.31.1.2 | clab-arista-evpn-mlag-s02 |
| l01 | Leaf, pod0 | 172.31.2.1 | clab-arista-evpn-mlag-l01 |
| l02 | Leaf, pod0 | 172.31.2.2 | clab-arista-evpn-mlag-l02 |
| l03 | Leaf, pod1 | 172.31.2.3 | clab-arista-evpn-mlag-l03 |
| l04 | Leaf, pod1 | 172.31.2.4 | clab-arista-evpn-mlag-l04 |

Management addresses are lab-internal; do not expose them through public port forwarding.

## Readiness and access

Allow approximately 8–10 minutes for EOS boot on the tested four-core Codespace. In the Linux shell:

```bash
timeout 15s docker exec clab-arista-evpn-mlag-s01 \
  systemctl list-jobs --no-pager
timeout 30s docker exec clab-arista-evpn-mlag-s01 \
  /usr/bin/Cli -p 15 -c "show version"
```

Wait for no pending initialization jobs and a responsive CLI. If a command times out, check `docker logs --tail 30 clab-arista-evpn-mlag-s01` and host load before retrying. A running container is not proof of EOS readiness.

Interactive console, using the desired node name:

```bash
NODE=s01
docker exec -it "clab-arista-evpn-mlag-$NODE" /usr/bin/Cli
```

At the EOS prompt, use `enable` when privileged commands are needed. Type `exit` (or press Ctrl-D) to leave EOS and return to the Linux shell. Docker and Containerlab commands belong in Linux, not at the EOS prompt.

Read-only verification from EOS:

```text
show version
show interfaces status
show ip interface brief
show ip bgp summary
show bgp evpn summary
```

On leaves only, use `show mlag`. For all six switches and direct link pings, use the [lifecycle helper](lab-lifecycle.sh) with the authorized topology.

## Ansible eAPI access (authorized account)

From the original Codespace:

```bash
cd /workspaces/arista-codespaces-v1/source
source /workspaces/network-lab-codespaces/.venv/bin/activate
ansible -i inventory.yml AVD_FABRIC -m arista.eos.eos_command \
  -a '{"commands":["show hostname"]}' --ask-vault-pass
```

Use the existing encrypted Vault and authorized credentials; never copy them into either portfolio repository. This read-only check passed on December 20. Do not run AVD build or deploy to recreate credentials until the source-of-truth gap is resolved.

## Safe stop

Save intentional configuration changes only. Stop using the [validated lifecycle procedure](validation-2026-12-21.md), not cleanup or raw Docker-only restart. The secured backup and lifecycle procedures apply only to the independent lab; see [Community Labs](arista-community-labs.md) for the vendor environment.
