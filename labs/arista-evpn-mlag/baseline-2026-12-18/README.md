# Arista cEOS EVPN/MLAG — sanitized configuration baseline

**Observed baseline:** December 18, 2026 | **Export reviewed:** December 20, 2026

This is the reviewed export of the actual Codespaces lab's AVD intended configurations and source inputs, not a reconstructed example. It complements the [lab record](../README.md) and [baseline PowerPoint](../../../docs/Arista_cEOS_Lab_Baseline_2026-12-18.pptx).

## Architecture

| Role | Nodes | ASN | Tenant segment |
| --- | --- | --- | --- |
| Spine | s01, s02 | 65100 | EVPN transit |
| MLAG pod0 | l01, l02 | 65101 | VLAN 100 / VNI 10100 |
| MLAG pod1 | l03, l04 | 65102 | VLAN 200 / VNI 10200 |

The fabric uses cEOSLab 4.34.2F, two spines, four leaves, eight routed spine-leaf connections and four MLAG peer connections. The shared tenant VRF1 uses L3 VNI 1. Containerlab management addressing uses the isolated lab subnet 172.31.0.0/16. The image archive is not included.

## Configuration-controlled artifacts

- [Full Containerlab topology and relative startup paths](fabric.clab.yml)
- [Ansible inventory](source/inventory.yml)
- EOS intended configurations: [s01](source/intended/configs/s01.cfg), [s02](source/intended/configs/s02.cfg), [l01](source/intended/configs/l01.cfg), [l02](source/intended/configs/l02.cfg), [l03](source/intended/configs/l03.cfg), [l04](source/intended/configs/l04.cfg).
- AVD variables: [fabric](source/group_vars/AVD_FABRIC.yml), [leaf groups](source/group_vars/AVD_FABRIC_LEAFS.yml), [endpoints](source/group_vars/AVD_FABRIC_ENDPOINTS.yml), [tenants](source/group_vars/AVD_FABRIC_TENANTS.yml), [common settings](source/group_vars/all.yml).
- AVD playbooks: [build](source/playbooks/avd_build.yml), [deploy](source/playbooks/avd_deploy.yml), [validate](source/playbooks/avd_validate.yml).
- [Original export provenance](README-EXPORT.txt). The export's requested second review was completed before publication.

## Review and safe-use boundary

The 17 exported files were reviewed for credentials and structural consistency. All six management IPs match the inventory and topology; all 12 link definitions match the original topology-only record; all six startup paths resolve to included configs. The EOS reference templates retain the observed BGP, MLAG, VLAN and VXLAN design. Sanitization removed credential-bearing lines, including BGP authentication; no Vault file, password hash, local backup, logs or cEOS image is included. Reference-only comments were added to the configuration and YAML files; otherwise the sanitized export content is retained.

**Do not deploy these templates as-is.** The removal of account and BGP authentication material means the templates are not a functional substitute for the secured live baseline. For authorized lab use, restore local account and BGP authentication securely outside Git, configure Ansible Vault and credential persistence in the AVD source, adapt the Codespaces-specific interpreter path and certificate trust settings, then review and validate before deploying. The common variable file's TLS certificate validation setting reflects an isolated lab only; enable appropriate validation for other environments.

The endpoint source defines interfaces Ethernet10/Ethernet20 for hosts that are not attached in this six-node topology. Those ports and end-to-end forwarding are not established by the recorded validation.

## Recorded evidence versus open tests

On December 18, six eAPI hostname checks succeeded, four MLAG leaves were Active, eight leaf-to-spine EVPN sessions were established and four Vxlan1 interfaces were up. At the later 16:01 inspection all six containers were exited. On December 20 the original secured Codespace passed container recreation, all 12 links and repeated EVPN, MLAG, VXLAN and eAPI checks; cross-pod VRF1 diagnostic loopbacks returned 10/10 replies with zero loss. See the [dated recovery and validation record](../validation-2026-12-20.md). The export review does not establish that the sanitized templates are deployable; host-to-host forwarding, clean AVD regeneration and full ANTA remain open.

## December 21 review and lifecycle supplement

December 21 closeout: 6/6 switches, 12/12 inter-switch links, 2/2 active MLAG domains, 10/10 unique IPv4 BGP sessions, 8/8 EVPN sessions and 6/6 startup-config SHA-256 matches. Direct underlay ICMP returned 24/24 replies (0% loss) on the earlier recovered deployment. Repeatable start/stop was validated on the existing four-core Codespace. End-to-end VXLAN host forwarding and failover remain untested.

The six published EOS templates retain their sanitized device settings, which match the observed interface addressing and BGP peer assignments. The live configurations matched the separate pre-recovery backups, not these sanitized files. Credentials and BGP authentication must remain locally provisioned outside Git. The [latest closeout](../validation-2026-12-21.md) and [lifecycle helper](../lab-lifecycle.sh) describe the revised deployment and manual checks; verification of a fresh AVD rebuild from the sanitized inputs remains deferred.
