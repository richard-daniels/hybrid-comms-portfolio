# CloudVision hosted-lab architecture

**Design boundary:** The existing independent fabric is accepted for infrastructure and control-plane scope. CloudVision learning takes place separately in Arista's hosted labs. There is no management, telemetry, API, VPN or data-plane connection between them.

```mermaid
flowchart TB
    U["Engineer"]
    subgraph LOCAL["Independent GitHub Codespace — validated baseline"]
        G["Git / AVD source"]
        A["Ansible eAPI / EOS CLI"]
        F["cEOS fabric: 2 spines, 4 leaves"]
        V["Manual BGP / EVPN / MLAG verification"]
        B["Private startup backups / recovery"]
        G --> A --> F
        F --> V
        F --> B
    end
    subgraph HOSTED["Arista-hosted Labs — planned training"]
        P["Arista Labs portal"]
        C["Assigned CloudVision / CVaaS"]
        D["Vendor-provided lab switches"]
        T["Telemetry / review / change control"]
        R["Managed rollback exercise (not yet tested)"]
        P -.-> C
        D -.->|Telemetry| C
        C -.->|Authorized configuration changes| D
        C -.-> T
        T -.-> R
    end
    U --> G
    U -.-> P
    classDef existing fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef planned fill:#fef3c7,stroke:#b45309,color:#78350f
    class G,A,F,V,B existing
    class P,C,D,T,R planned
```

Solid arrows identify an existing workflow (not every operation was re-exercised on December 21); dashed arrows identify planned hosted-lab activities. No arrows cross between the two environments. This diagram complements the unchanged [validated local fabric](validation-2026-12-21.md), and does not alter its configuration.

[CloudVision training design](cloudvision-integration-design.md) | [Arista Community Labs](arista-community-labs.md)
