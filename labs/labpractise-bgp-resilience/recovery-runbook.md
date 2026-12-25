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

LabPractise retains the topology while subscribed but deletes it when the paid period expires after cancellation. The provider has no native export/restore at this baseline. The operator verified an encrypted offline backup of all six files on December 24. The repository preserves the exercised playbooks, port/address plan and sanitized snippets for reconstruction; the raw archive is retained separately. Stop the lab when finished; set credits to zero only after preserving any unique files needed offline. Offline file recovery passed 6/6 checksums. Full device reconstruction and restart persistence regression remain untested.

## Subscription renewal and offline retention

The topology requires 13 monthly capacity credits (US$6.50/month at the quoted rate). To continue next month, keep capacity at 13 and verify the next renewal date and payment method. Stopping the lab is not cancellation. Credits are monthly capacity, not a balance; unused credits do not roll over. Provider support confirmed the topology and configs remain while subscribed and are deleted after the paid term ends if capacity is set to zero.

The six raw backups were located on ansible-01 in `~/engineering-lab/backups/`. Create a portable integrity manifest without redeploying:

```bash
cd ~/engineering-lab/backups
umask 077
chmod 700 .
chmod 600 *.cfg
sha256sum isp-a.cfg isp-b.cfg edge-01.cfg edge-02.cfg core-01.cfg core-02.cfg > SHA256SUMS
sha256sum -c SHA256SUMS
```

Request a supported secure transfer method from LabPractise if the console does not offer one. Store raw files encrypted offline in an owner-controlled location; never upload them or the credential-bearing inventory unencrypted, even to a private repository. Prefer a freshly generated inventory for reconstruction. Verify the same six checksums on the offline copy and test reconstruction in an authorized isolated topology before claiming successful recovery. Offline export and all six recovered configuration checksums passed on December 24. Full device reconstruction remains unverified.

## References

- [LabPractise](https://labpractise.com/) — BYO Lab and support; retention, renewal and export limitations based on provider correspondence.
- [Ansible documentation](https://docs.ansible.com/) — network automation, inventory and secure secret handling.

## Verified offline recovery procedure

On the lab controller, create a restricted temporary directory, package only the six configurations and SHA256SUMS, encrypt with Ansible Vault, then decrypt to a temporary file and compare with the original archive. Record the encrypted archive SHA-256. Download the encrypted file to an independent workstation and verify its SHA-256 before storing it. On the workstation, use a private temporary directory with mode 700, decrypt to a tar.gz file, extract the six configurations and manifest, and run `shasum -a 256 -c SHA256SUMS`. Remove temporary plaintext files at exit. Keep only the encrypted archive in the permanent backup directory. Do not upload it or its password to GitHub. The acceptance record is in [December 24 validation](validation-2026-12-24.md). Full operational reconstruction should occur only in a separate authorized topology; validate inventory, links, OSPF, BGP and client reachability before claiming successful device recovery.
