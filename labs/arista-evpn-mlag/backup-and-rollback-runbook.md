# Backup and rollback runbook

**Scope:** The independent secured cEOS lab only. Recovery of the container infrastructure and six saved configurations was demonstrated on December 21. A deliberate individual-switch configuration replacement and full AVD regeneration have not been exercised.

## Before changing anything

- Work in the original authorized Codespace. Check device identities, current running and startup configuration state, and baseline protocol status.
- Quiesce other operators/deployments. Do not modify both MLAG peers simultaneously. Keep console access available.
- Back up running and saved startup configurations independently if they differ; do not silently save unwanted running changes.
- Retain an encrypted or access-controlled off-host copy before deleting or replacing a Codespace. Backups may include credentials, password hashes, and private configuration.
- Never restore from the public sanitized template export; never commit live backups or Vault secrets.

## Level 1 — Per-device EOS checkpoint (procedure, not yet tested here)

At the privileged EOS console of the intended device, choose a new unused checkpoint filename and save the pre-change running configuration:

```text
copy running-config flash:pre-change.cfg
```

Review planned differences and make only the intended change. If validation fails, confirm the checkpoint belongs to that device and use the supported EOS configuration replacement command:

```text
configure replace flash:pre-change.cfg
```

This replaces running configuration rather than merging it. Do not use an ignore-errors option. Review any errors, restore console access if needed, and verify interfaces, BGP, EVPN and MLAG (where applicable). Only after operator acceptance save the recovered configuration:

```text
copy running-config startup-config
```

Checkpoint files are sensitive and must remain private. Refer to the [EOS configuration sessions and replacement documentation](https://www.arista.com/en/um-eos/eos-configuration-sessions-overview). Confirm syntax on the installed EOS version before a deliberate rollback exercise.

## Level 2 — Preserve a new six-device startup backup

The local validated directory layout uses switch-specific flash directories. The following bash example copies saved startup files to a new private directory and creates a manifest; it does not change switches.

```bash
(
set -euo pipefail
umask 077
LAB=/workspaces/arista-codespaces-v1/clab-arista-evpn-mlag
BACKUP="$HOME/arista-fabric-backups/$(date +%Y%m%d-%H%M%S)"
mkdir -m 700 -p "$HOME/arista-fabric-backups"
mkdir -m 700 "$BACKUP"
for NODE in s01 s02 l01 l02 l03 l04; do
  test -s "$LAB/$NODE/flash/startup-config"
  cp -- "$LAB/$NODE/flash/startup-config" "$BACKUP/$NODE.cfg"
  chmod 600 "$BACKUP/$NODE.cfg"
  cmp -- "$LAB/$NODE/flash/startup-config" "$BACKUP/$NODE.cfg"
done
(cd "$BACKUP" && sha256sum s01.cfg s02.cfg l0{1,2,3,4}.cfg > SHA256SUMS)
(cd "$BACKUP" && sha256sum -c SHA256SUMS)
printf 'Backup stored at %s\n' "$BACKUP"
)
```

Use the authorized owner's permissions; do not loosen them to work around an error. A manifest generated at backup time verifies later byte integrity, not configuration correctness. The December 21 pre-recovery backup was verified against six startup files; do not claim it already has a manifest unless inspected.

## Level 3 — Fabric recovery and rollback

1. Inspect the lab state with `containerlab inspect` and `docker ps -a`. If EOS is healthy, do not redeploy simply to roll back a single switch.
2. Before any teardown, preserve the existing six startup files and the candidate backup. Compare device identity, management settings and credentials privately. Check a trusted checksum manifest if available.
3. Stop other automation, save only intentional changes and stop the lab with `containerlab destroy -t /workspaces/arista-codespaces-v1/fabric.clab.yml` (no `--cleanup` or `--graceful` in this tested environment). Confirm no matching containers remain and all six flash startup files are retained.
4. **Only if configuration rollback is necessary**, select the precise known-good backup and restore the matching device file to its own flash/startup-config path while stopped. Preserve the pre-restore files separately. Compare each restored file against its backup with `cmp` or SHA-256. Stop if any file or node identity differs. Preserve existing ownership and permissions; check all six before restarting. Infrastructure-only recovery does not require overwriting configurations.
5. Start using the tested command:

```bash
containerlab deploy -t /workspaces/arista-codespaces-v1/fabric.clab.yml \
  --max-workers 6 --skip-post-deploy
```

6. Allow 8–10 minutes for EOS boot, then check CLI readiness, all 12 inter-switch links, 2 MLAG peer domains, 10 unique IPv4 BGP and 8 unique EVPN sessions, and compare the six startup files to the intended backups. Re-run direct underlay ICMP (24 replies expected). For eAPI, use the authorized Vault-backed read-only check in the [device access runbook](device-access-runbook.md).
7. Record evidence, discrepancies and operator acceptance. The expected results reflect the validated baseline, not a guarantee on any future run. The server-facing interfaces are unattached; this is not a host-forwarding or failover test.

If startup persists but fabric links are missing after a Codespace interruption, recreate the lab without cleanup rather than merely starting Docker containers. Do not rebuild AVD or run destructive cleanup to fix this condition.

## CloudVision rollback is a separate training activity

CloudVision change-control and rollback exercises belong in the [Arista-hosted environment](cloudvision-integration-design.md). CloudVision is not responsible for this independent lab's recovery. See the [December 21 evidence](validation-2026-12-21.md) for the completed scope.
