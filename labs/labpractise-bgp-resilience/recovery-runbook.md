# Device access, backup, rollback and reconstruction

## Access and safety

1. Sign into LabPractise and open the authorized BYO topology. Start it in the UI; wait for all ten devices.
2. Click the desired device console; use privileged mode on IOS/EOS. Do not alter management interfaces or credentials. Ansible runs on ansible-01 with the regenerated `~/inventory.yml`; no data-plane cables.
3. Verify `ansible-inventory -i ~/inventory.yml --graph` and `ansible all -i ~/inventory.yml -m ping`. The generated inventory is sensitive; never commit it. MCP is read-only; the operator starts/stops the lab and runs changes.

## Deploy / reconstruct

Recreate the exact ten-node topology using [topology-reference.yml](topology-reference.yml), which is a manual reference, not a vendor import format. Validate actual port mapping, images, interface names, generated inventory groups (`ios`, `eos`, `linux`) and lab privileges. Transfer or copy the four playbooks to a private working directory on the automation host. Run from that directory:

```bash
for play in phase1.yml phase2-bgp.yml phase3-connectivity.yml; do
  ansible-playbook -i ~/inventory.yml "$play" --syntax-check || break
  ansible-playbook -i ~/inventory.yml "$play" || break
done
```

After each phase, verify the expected control plane before proceeding: `show ip interface brief`, `show ip ospf neighbor`, `show ip bgp summary`, `show ip route`. On edges inspect `show ip bgp 10.10.200.0/24`. From both Linux clients use `ping -c 5 10.10.200.10`. Phase 3 restores runtime endpoint addressing without changing the management default route; rerun after reboot if needed. A complete rebuild has not been tested.

## Controlled failure / rollback

In the **isp-a** console only, use `enable`, `configure terminal`, `interface Ethernet0/3`, `shutdown`, `end`. Do not save the failed state. Observe BGP withdrawal and verify ISP-B path and client connectivity. Restore with `enable`, `configure terminal`, `interface Ethernet0/3`, `no shutdown`, `end`. Confirm up/up, established BGP, local preference 200 and both clients receiving replies. Never shut down ISP-A itself for this test; the remote endpoint is attached to it.

## Save and preserve

```bash
umask 077
mkdir -p backups
chmod 700 backups
ansible-playbook -i ~/inventory.yml phase5-backup.yml
chmod 600 backups/*.cfg
sha256sum backups/*.cfg > backups/SHA256SUMS
```

Confirm all six expected names. Raw files may contain credentials and management configuration. Keep them encrypted in an approved private store, inspect/redact before any Git commit, and verify the checksums after copying. Do not publish the generated inventory, account secrets, or actual management addresses. If a later playbook fails, identify the failed task, inspect current state, undo only the affected configuration or replay the known-good lab playbooks after checking inventory; never blindly overwrite management configuration with a stale full backup.

LabPractise retains the topology while subscribed but deletes it when the paid period expires after cancellation. The provider has no native export/restore at this baseline. The six backups were confirmed on the host only; retrieve them using an approved platform-supported method before cancellation if needed. The repository preserves the exercised playbooks, port/address plan and sanitized snippets for reconstruction, not a verified raw backup export. Stop the lab when finished; set credits to zero only after preserving any unique files needed offline. A full offline restore, restart persistence regression and raw backup checksums were not independently verified.
