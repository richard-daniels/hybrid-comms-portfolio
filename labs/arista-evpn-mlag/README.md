# Arista cEOS EVPN/MLAG lab baseline

**Platform:** cEOSLab 4.34.2F · Containerlab · Ansible · Arista Validated Designs.

## Published artifacts

- [Reviewed December 18 baseline — six EOS configuration templates, inventory, AVD inputs and playbooks](baseline-2026-12-18/README.md).
- [Full sanitized Containerlab topology YAML](baseline-2026-12-18/fabric.clab.yml) with six relative startup-config references.
- [Original topology-only YAML](fabric.topology-only.clab.yml) captured before the startup configuration references were activated; retained for provenance.
- [Standalone baseline PowerPoint (8 slides)](../../docs/Arista_cEOS_Lab_Baseline_2026-12-18.pptx), with a notional architecture diagram.

The actual sanitized export from the original Codespace was reviewed on December 20, 2026. All six nodes, 12 links and management IPs match the recorded baseline. No passwords, Vault files, recovery snapshots, logs or firmware image are included. **Reference templates only: do not deploy as-is.**

## Evidence and limitations

- Four leaves reported MLAG Active, consistent peer configuration and up peer links.
- Eight leaf-to-spine EVPN sessions were established; Vxlan1 was up on all leaves.
- Six eAPI hostname checks passed after credential synchronization.
- [December 20 recovery and validation](validation-2026-12-20.md): 6/6 running, 24/24 link endpoints up, 8/8 EVPN sessions, four Active MLAG leaves, four VXLAN interfaces, 6/6 eAPI checks, and 10/10 bidirectional cross-pod VRF1 diagnostic loopback replies with zero loss. Host-to-host traffic, clean AVD regeneration and full ANTA remain untested.

## Exporting a future baseline

The [read-only sanitized export helper](export-sanitized.py) selects intended device configs, topology, inventory, group variables and playbooks in the original Codespace. Review every future ZIP for credentials and configuration consistency before sharing or committing it. Do not deploy the sanitized export.
