# Arista cEOS EVPN/MLAG lab baseline

**Platform:** cEOSLab 4.34.2F · Containerlab · Ansible · Arista Validated Designs.

## Published artifacts

- [Reviewed December 18 baseline — six EOS configuration templates, inventory, AVD inputs and playbooks](baseline-2026-12-18/README.md).
- [Full sanitized Containerlab topology YAML](baseline-2026-12-18/fabric.clab.yml) with six relative startup-config references.
- [Original topology-only YAML](fabric.topology-only.clab.yml) captured before the startup configuration references were activated; retained for provenance.
- [Standalone baseline PowerPoint (8 slides)](../../docs/Arista_cEOS_Lab_Baseline_2026-12-18.pptx), updated for the December 21 closeout, with a notional architecture diagram.

The actual sanitized export from the original Codespace was reviewed on December 20, 2026. All six nodes, 12 links and management IPs match the recorded baseline. No passwords, Vault files, recovery snapshots, logs or firmware image are included. **Reference templates only: do not deploy as-is.**

## December 21 engineering closeout

December 21 closeout: 6/6 switches, 12/12 inter-switch links, 2/2 active MLAG domains, 10/10 unique IPv4 BGP sessions, 8/8 EVPN sessions and 6/6 startup-config SHA-256 matches. Direct underlay ICMP returned 24/24 replies (0% loss) on the earlier recovered deployment. Repeatable start/stop was validated on the existing four-core Codespace. End-to-end VXLAN host forwarding and failover remain untested. December 20 evidence separately includes 6/6 eAPI hostname checks, 4/4 Vxlan1 interfaces up, and 10/10 bidirectional cross-pod VRF1 diagnostic loopback replies.

- [December 21 validation and detailed runbook](validation-2026-12-21.md).
- [Lifecycle helper](lab-lifecycle.sh) for a pre-authorized, credential-provisioned local topology; do not apply it to the sanitized export.

## Operations and hosted CloudVision learning

- [Device access runbook](device-access-runbook.md): EOS console, eAPI and readiness.
- [Backup and rollback runbook](backup-and-rollback-runbook.md): preserved startup configurations, recovery and an untested per-switch rollback procedure.
- [Arista Community Labs and original Codespaces](arista-community-labs.md).
- [CloudVision hosted-lab training design](cloudvision-integration-design.md) and [management architecture diagram](cloudvision-architecture.md).
- [Repository validation correction](repository-validation-2026-12-21.md): formatting-only correction and verified private CI pass.

CloudVision is reserved for authorized Arista-hosted labs; CVP/CVaaS is not deployed on or connected to the independent four-core Containerlab environment. The existing fabric, configurations and presentation baseline remain unchanged.

## Earlier evidence and limitations

- Four leaves reported MLAG Active, consistent peer configuration and up peer links.
- Eight leaf-to-spine EVPN sessions were established; Vxlan1 was up on all leaves.
- Six eAPI hostname checks passed after credential synchronization.
- [December 20 recovery and validation](validation-2026-12-20.md): 6/6 running, 24/24 link endpoints up, 8/8 EVPN sessions, four Active MLAG leaves, four VXLAN interfaces, 6/6 eAPI checks, and 10/10 bidirectional cross-pod VRF1 diagnostic loopback replies with zero loss. Host-to-host traffic, clean AVD regeneration and full ANTA remain untested.

## Exporting a future baseline

The [read-only sanitized export helper](export-sanitized.py) selects intended device configs, topology, inventory, group variables and playbooks in the original Codespace. Review every future ZIP for credentials and configuration consistency before sharing or committing it. Do not deploy the sanitized export.
