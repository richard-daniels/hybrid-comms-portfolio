# CloudVision architecture and hosted-lab training design

**Status:** Hosted-lab learning plan, selected December 21, 2026. No deployment or integration has been performed. Do not install CloudVision Portal (CVP) in Containerlab or onboard the independent six-switch fabric to CloudVision.

## Decision and rationale

The independent lab has four vCPUs and nominal 16 GB RAM. Six concurrent cEOS boots previously caused high load and terminal interruptions. Preserve the validated fabric rather than adding a CloudVision appliance or remote CloudVision management dependency. Use an assigned CloudVision Portal or CloudVision as a Service (CVaaS) environment only through Arista's authorized hosted labs.

[CloudVision architecture diagram — separate environments](cloudvision-architecture.md)

| Capability | Independent Containerlab lab | Arista-hosted CloudVision lab |
|---|---|---|
| cEOS leaf-spine fabric | Existing, 6 switches; control-plane accepted | Vendor-provided topology |
| Intended config | Git, AVD source, sanitized templates | Vendor lab inputs |
| Device access | EOS CLI, Ansible eAPI | Lab-provided console or SSH |
| Configuration deployment | Direct eAPI workflow; clean regeneration deferred | Lab-guided workflow; authorized CVP/CVaaS if available |
| Verification | CLI, direct ICMP; full ANTA deferred | Lab-guided validation and telemetry |
| Backup/rollback | Secured startup files, documented recovery | Lab-guided managed change control and rollback |
| Connection between environments | None | None |

## Proposed hosted workflow

1. Launch an entitled Arista CloudVision lab. Confirm the assigned management endpoint and device inventory; if CVaaS onboarding is necessary, follow that lab's documented steps and keep tokens out of Git.
2. Observe inventory, topology, telemetry and baseline configuration. Record non-sensitive evidence.
3. Stage a small reversible change using the lab's supported configuration mechanism (e.g., a configlet or Studio workspace). Review intended versus running configuration; restrict the change to the assigned sandbox.
4. Review, approve and execute change control according to lab instructions. Verify the resulting state and telemetry.
5. Create and review a rollback change, execute it, and validate return to known-good state. Record the outcome before closing the session.
6. Record completed steps and sanitized evidence in a separate dated hosted-lab validation record. Stop if the lab or entitlement is unavailable.

Arista AVD's [cv_deploy role documentation](https://avd.arista.com/stable/ansible_collections/arista/avd/roles/cv_deploy/index.html) describes the supported CloudVision workflow, including configuration deployment and change controls. It is a reference for hosted learning only; no deployment playbook, token, enrollment config, topology or local EOS template is added or changed.

## Sources and prerequisites

- [Official CVaaS and AVD Demo — EVPN MLAG](https://aclabs.arista.com/cvaas-cvaas-and-avd-demo--evpn-mlag/): check current hosted availability and manual onboarding requirements.
- [CloudVision Change Control and Rollback](https://labguides.testdrive.arista.com/2026.2/cloudvision_portal/cvp_configlet_cc/).
- [Device access](device-access-runbook.md) and [backup/recovery](backup-and-rollback-runbook.md) remain the operator procedures for the independent fabric.

CloudVision inventory, telemetry, configuration deployment, change approval and rollback are planned training competencies, not implemented or verified portfolio capabilities. Neither the validated topology nor the 14-slide briefs need modification to reflect an isolated learning environment.
