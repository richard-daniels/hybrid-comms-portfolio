# Cisco Enterprise Dual-WAN Lab v2.1

**Status:** validated CML lab baseline, sanitized for source control. The original v2.1 Portable YAML was independently imported and exercised in CML on December 18, 2026. Version 1 was decommissioned and archived. This directory is isolated from the operational infrastructure and its Ansible inventory/playbooks.

## Files

- `Cisco-Enterprise-Dual-WAN-Lab-v2.1-Portable.template.yaml`: ten-node, ten-link CML topology and embedded startup configurations, derived from the validated export.
- `configs/`: individual IOSv, IOSvL2, ASAv day-0 and Alpine desktop startup configuration templates for review or node-level recovery. They mirror the YAML's embedded configurations.
- `render-local.py`: optional local-only credential substitution helper. It produces a separate import file in the ignored `local/` directory. It does not contact or modify CML.

## Local import and recovery

1. Retain the independently validated, credential-bearing original export in secure storage. Do not commit it.
2. On a trusted workstation with Python 3, run `python3 render-local.py` from this directory. Enter four unique lab-only passwords (16–24 ASCII letters/digits; prompts do not echo). The helper refuses to overwrite an existing rendered file.
3. Import `local/Cisco-Enterprise-Dual-WAN-Lab-v2.1-Portable.yaml` as a separate lab. Keep the current working lab intact. Select compatible local CML node images if required (IOSv, IOSvL2, ASAv and Desktop).
4. Start the lab and verify the tests below. The sanitized template itself has not been live-imported; the original credential-bearing baseline was. Do not import the template directly or use it as production configuration.
5. Store the rendered file securely and never commit it. The `local/` folder is ignored in this repository. Do not copy rendered files outside that ignored folder into Git.

The ASAv enable password lines and Alpine `PASSWORD=` assignments contain four distinct placeholders; original enable password hashes and default desktop passwords are not stored. Generated ASAv serial and configuration checksum metadata were omitted. The desktop username remains `cisco`; routing and addressing are unchanged. Public CA trust anchors in the ASAv baseline are retained. The individual templates should likewise be personalized locally if used independently.

## Verification checklist

| Test | Expected result |
| --- | --- |
| HQ-PC to its gateway `10.10.10.1` | Successful ping |
| REMOTE-PC to its gateway `10.20.20.1` | Successful ping |
| HQ-PC `10.10.10.100` to REMOTE-PC `10.20.20.100`, and reverse | Four replies each, 0% loss in the recorded baseline tests |
| EDGE `show ip ospf neighbor` | Two FULL neighbors under normal operation |
| EDGE `show ip route 10.20.20.0` | ISP-A next hop `10.255.0.2`, forward metric 20 |
| Controlled shutdown of EDGE Gi0/0 | ISP-B next hop `10.255.0.10`, forward metric 200; traffic resumes |
| Restore EDGE Gi0/0 | ISP-A next hop and forward metric 20 return |
| Save EDGE configuration | `write memory` succeeds |

The CML test observed six missing ICMP replies during the transition (approximately six seconds at a nominal one-second interval). This is an observed lab traffic interruption, not a formal OSPF convergence measurement or a production availability guarantee. The external route remains OSPF E2 metric 20; the internal forwarding cost changes with the selected path.

## Configuration management

The original working export remains the recovery artifact. This sanitized, Git-tracked template is the reproducible design baseline. Treat node configurations as derived copies of the embedded YAML: when making future changes, update the canonical template and regenerate matching node templates. No operational Ansible changes are needed because CML applies the embedded node configurations on deployment. Future CML API automation, if needed, should be separate from the production playbooks.

## Standalone baseline presentation

[Architecture, evidence, and recovery baseline](../../../../docs/Cisco_CML_Dual_WAN_Lab_Baseline_v2.1_2026-12-18.pptx) (7 slides).
