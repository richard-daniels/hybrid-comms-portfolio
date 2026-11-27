# UniFi VLAN and WAN policy worksheet

This is a design worksheet for a disposable lab. VLAN IDs are fictional. IPv4 prefixes are from documentation-only space. Assign addresses appropriate for your own isolated environment if you implement the design.

| Role | Example VLAN | Documentation prefix | Intent |
| --- | ---: | --- | --- |
| Management | 110 | 192.0.2.0/24 | Admin workstation, UniFi Network console, and device management |
| Voice and RF | 120 | 198.51.100.0/24 | SIP endpoints, PBX path, and radio integration |
| Telemetry | 130 | 203.0.113.0/25 | ADS-B receiver, feed egress, and health reporting |
| Guest | 140 | 203.0.113.128/25 | Internet-only client access |

| Policy | Example intent | How to verify |
| --- | --- | --- |
| Management | Allow designated admin clients to reach required management interfaces. Keep device management off guest and telemetry networks. | Authorized admin access succeeds. Guest access to the console fails. |
| Voice | Permit approved SIP signaling and RTP paths needed by the endpoints and voice service. Keep RF patch access operator-controlled. | A lab call has two-way audio. Guest and telemetry clients cannot reach the PBX management interface. |
| Telemetry | Allow the receiver to reach its required outbound feeds and heartbeat service. Restrict access to its management interface. | A fixture heartbeat succeeds and a guest cannot reach receiver administration. |
| Guest | Internet access with required gateway services. Deny access to the three lab segments. | Public reachability succeeds and test probes to management, voice, and telemetry fail. |
| Switches and APs | Map each SSID or access port to its intended VLAN and carry only needed tagged networks on uplinks. | Test clients obtain an address in the expected segment and retain the expected access policy. |
| WAN | Prefer terrestrial WAN with satellite backup. Verify any traffic-routing policy still permits the intended failover. | Record selected route, active-call impact, time to a new two-way call, and failback separately. |

Use the [failover evidence worksheet](https://richard-daniels.github.io/hybrid-comms-portfolio/lab-artifacts.html#failover) to record observed results. Reference: [RFC 5737](https://www.rfc-editor.org/info/rfc5737/), [UniFi VLANs](https://help.ui.com/hc/en-us/articles/9761080275607-Creating-Virtual-Networks-VLANs), [UniFi isolation](https://help.ui.com/hc/en-us/articles/18965560820247-Implementing-Network-and-Client-Isolation-in-UniFi), and [UniFi WAN failover](https://help.ui.com/hc/en-us/articles/360052548713-WAN-Failover-Load-Balancing-and-Port-Remapping-on-UniFi-Gateways).
