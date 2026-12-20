# Arista cEOS EVPN/MLAG topology baseline

**Source:** December 18, 2026 Codespaces terminal record of `/workspaces/arista-codespaces-v1/fabric.clab.yml`. The [topology-only YAML](fabric.topology-only.clab.yml) preserves the six cEOS 4.34.2F nodes, management addressing, eight spine-to-leaf connections and four MLAG peer connections (12 links). The management subnet is lab-only.

The observed fabric later used AVD-generated startup configurations. This captured YAML is the topology **before** startup paths were activated; it is not a complete recreation of the tested configuration and should not be deployed as if it were the final baseline. The six sanitized intended/startup configurations and AVD source variables are pending export from the existing Codespace. No Vault file, local credential, password hash, image tarball or recovery snapshot is included.

## Evidence and limitations

- Four leaves reported MLAG Active, consistent peer configuration and up peer links.
- Eight leaf-to-spine EVPN sessions were established; Vxlan1 was up on all leaves.
- Six eAPI hostname checks passed after credential synchronization.
- Endpoint forwarding, a clean AVD rebuild/redeploy and restart recovery are not established. The latest recorded inspection at 16:01 showed six exited containers.

See the [standalone baseline presentation](../../docs/Arista_cEOS_Lab_Baseline_2026-12-18.pptx) and the portfolio's notional architecture diagram for the verified design and limits.

## Exporting the existing baseline

The [read-only sanitized export helper](export-sanitized.py) reads only the selected intended device configs, topology, inventory, group variables and playbooks in the original Codespace. Review the generated ZIP before sharing. Do not deploy it or commit it directly; the templates require a second configuration and credential review.
