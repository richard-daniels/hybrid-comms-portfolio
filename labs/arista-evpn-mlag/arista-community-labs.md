# Arista Community Labs and Codespaces

**Decision (December 21, 2026):** Retain independent cEOS/Containerlab for the verified fabric, and use hosted Arista Labs for CloudVision training. Do not provision CloudVision in the resource-constrained independent Codespace.

| Environment | Purpose | Access |
|---|---|---|
| Independent network-lab-codespaces | Validated six-switch cEOS EVPN/MLAG fabric; local AVD/eAPI and manual verification | [GitHub Codespaces](https://github.com/codespaces) — resume the existing authorized instance |
| Original Arista Community Labs repository | Vendor reference and historical Codespaces | [aristanetworks/aclabs](https://github.com/aristanetworks/aclabs) |
| Arista-hosted Labs | Vendor-sponsored training environment; CloudVision exercises when entitled | [labs.arista.com](https://labs.arista.com/) |

An original Codespace associated with `aristanetworks/aclabs` was previously listed; its present availability and runtime state have not been verified. Keep it separate and do not delete or recreate it as part of recovering the independent lab. The independent topology is `/workspaces/arista-codespaces-v1/fabric.clab.yml`; use the [device-access runbook](device-access-runbook.md) there only.

## Hosted learning path

1. Sign in using the existing registered Arista account. Open the available lab catalog.
2. Open the official [CVaaS and AVD Demo — EVPN MLAG](https://aclabs.arista.com/cvaas-cvaas-and-avd-demo--evpn-mlag/) or an available CloudVision-focused lab. Confirm access, lab entitlements and instructions before launching.
3. Follow that lab's own SSH aliases, topology, credentials and lifecycle. Do not use the independent lab's management addresses or credentials in a vendor lab.
4. The published EVPN/MLAG demo describes a direct eAPI workflow (`make build`, `make deploy`, `make test`) and optional CVaaS deployment only after authorized manual onboarding and appropriate CloudVision service token/URL configuration. The current guide notes a transition from Codespaces to hosted infrastructure and temporary removal of automated CVaaS onboarding. Check the guide again at launch; availability may change.
5. For CloudVision practice, use the assigned management tenant or portal and the lab-provided devices exclusively. Follow the [CloudVision change-control and rollback lab](https://labguides.testdrive.arista.com/2026.2/cloudvision_portal/cvp_configlet_cc/) and [telemetry and dashboard lab](https://labguides.testdrive.arista.com/2025.1/cloudvision_portal/cvp_tele_dash/) if available.
6. End the hosted session per the provider's instructions. Save only permitted sanitized observations; never publish tokens, credentials, live tenant identifiers, or unapproved screenshots.

## Evidence boundary

The independent December 21 acceptance is documented [here](validation-2026-12-21.md). No CloudVision onboarding, change-control exercise or managed rollback was performed on that fabric. Hosted CloudVision completion is a future learning record, not an additional outstanding requirement for closing the independent lab.

Reference: [Arista Community Labs documentation](https://aclabs.arista.com/) and [historical Codespaces quickstart](https://aclabs.arista.com/codespaces-quickstart/).
