# Arista EVPN-MLAG Fabric — Engineering Validation and Closeout

**Validation date:** December 21, 2026  
**Scope:** Six-switch virtual fabric, infrastructure recovery, control-plane acceptance, and repeatable lab lifecycle  
**Disposition:** Phase complete — infrastructure and control plane accepted with observations; end-to-end overlay forwarding and resilience tests deferred.

## Executive summary

Recovered a six-node Arista cEOS leaf-spine fabric running in GitHub Codespaces without resizing the host, redesigning the network, or changing the six saved startup configurations. Re-established all expected inter-switch interfaces, verified both MLAG peer relationships, exercised directly connected IPv4 forwarding, confirmed IPv4 BGP and EVPN route exchange, and validated repeatable container creation and teardown.

The final BGP/EVPN/MLAG snapshot at 14:28:39 (Codespaces terminal time) showed all displayed neighbor sessions established, with one nonzero IPv4 BGP outbound queue. No server containers were attached; therefore the validation does not establish end-to-end VXLAN data-plane forwarding or host-facing MLAG failover.

## Environment and topology

| Item | Validated setting |
|---|---|
| Platform | GitHub Codespaces, 4 vCPUs, nominal 16 GB RAM |
| Repository context | network-lab-codespaces |
| Topology | arista-evpn-mlag |
| Containerlab | 0.83.0 |
| Arista cEOS | 4.34.2F (engineering build) |
| Spines | s01, s02; AS 65100 |
| Leaf pair 1 | l01, l02; AS 65101; MLAG pod0 |
| Leaf pair 2 | l03, l04; AS 65102; MLAG pod1 |
| Inter-switch links | 8 routed spine-to-leaf + 4 physical MLAG peer links |
| Underlay links | IPv4 /31; configured MTU 9214 |
| Overlay | Loopback-based BGP EVPN peerings |

## Acceptance results

| Verification area | Evidence | Result |
|---|---|---|
| Containers and EOS CLI | Six running nodes and responsive EOS CLI on each | Pass |
| Physical topology | 12 expected inter-switch links provisioned and connected | Pass |
| Layer 3 interfaces | Expected routed interface addresses and loopbacks up/up; management interfaces up/up | Pass |
| MLAG | 2/2 domains active, connected, peer-link and local interface up, peer configuration consistent | Pass (peer relationship only) |
| Direct IPv4 connectivity | Eight spine-to-leaf tests, 24/24 ICMP replies (0% loss) on earlier recovered deployment | Pass |
| IPv4 BGP | 10/10 unique sessions established (20 neighbor rows counted across endpoints) | Pass with queue observation |
| BGP EVPN | 8/8 unique sessions established (16 neighbor rows counted across endpoints), prefixes received and accepted | Pass — control plane only |
| Saved configuration integrity | 6/6 SHA-256 matches against pre-recovery startup backups at approximately 14:00 | Pass |
| Lifecycle | Successful deployment, shutdown retaining lab directory, and repeated boot/interface validation | Pass |
| End-to-end VXLAN and host MLAG | Server-facing links disconnected; no host traffic or failover tests | Deferred |

### Direct links — earlier recovered deployment (13:58)

| Source | Destination | Average RTT (ms) | Replies |
|---|---|---:|---:|
| s01 | l01 | 0.034 | 3/3 |
| s01 | l02 | 0.029 | 3/3 |
| s01 | l03 | 0.044 | 3/3 |
| s01 | l04 | 0.053 | 3/3 |
| s02 | l01 | 0.048 | 3/3 |
| s02 | l02 | 0.038 | 3/3 |
| s02 | l03 | 0.050 | 3/3 |
| s02 | l04 | 0.043 | 3/3 |

These measurements are virtual-lab observations, not production latency benchmarks. Direct ICMP tests validate attached subnets, not overlay forwarding or jumbo-frame performance. Interfaces and control-plane state were revalidated after a subsequent deployment.

### Final control-plane snapshot (14:28)

| Node | IPv4 BGP established / shown | EVPN established / shown | MLAG |
|---|---:|---:|---|
| s01 | 4/4 | 4/4 | — |
| s02 | 4/4 | 4/4 | — |
| l01 | 3/3 | 2/2 | pod0 active |
| l02 | 3/3 | 2/2 | pod0 active |
| l03 | 3/3 | 2/2 | pod1 active |
| l04 | 3/3 | 2/2 | pod1 active |
| **Endpoint totals** | **20/20** | **16/16** | **2/2 domains** |

Each spine accepted 3 IPv4 prefixes and 4 EVPN prefixes from each leaf. Each leaf accepted 4 IPv4 prefixes from each spine, 7 from its leaf peer, and 8 EVPN prefixes from each spine in the displayed summaries. These are per-neighbor counts, not deduplicated fabric-wide routes. Neighbor uptimes were approximately 14 minutes. All displayed input queues were zero. One IPv4 BGP output queue on s02 toward l02 (100.65.0.7) showed 19; all other displayed output queues were zero. Persistence and cause of this one-time queue observation are unverified.

## Troubleshooting and recovery

1. Identified simultaneous container terminations and missing virtual links after a Codespaces interruption; restarting the containers alone did not restore the links.
2. Preserved all six saved startup configurations before recovery.
3. Recreated container infrastructure without cleanup to retain persistent configuration artifacts.
4. Used six deployment workers and skipped automatic post-deployment tasks; allowed about 8–10 minutes for EOS initialization before manual verification.
5. Validated Linux fabric interfaces, EOS readiness, physical and Layer 3 interfaces, both MLAG peer domains, direct ICMP connectivity, and BGP/EVPN neighbor state.
6. Confirmed saved configuration integrity through SHA-256 comparison and validated a repeatable start/stop lifecycle.

High host load and temporary terminal disconnections occurred during concurrent EOS boot. No container OOM termination was reported; the exact cause of the earlier freezes remains unconfirmed. Automatic post-deployment tasks were skipped, and not every skipped task was individually validated. This is a working recovery procedure for this lab, not a universal Containerlab performance recommendation.

## Repeatable lifecycle runbook

From the existing Codespaces Linux terminal:

### Start

```bash
containerlab deploy \
  -t /workspaces/arista-codespaces-v1/fabric.clab.yml \
  --max-workers 6 \
  --skip-post-deploy
```

Wait for EOS initialization (observed ~8 minutes; allow 8–10 minutes). Container-running status alone is not readiness.

```bash
containerlab inspect -t /workspaces/arista-codespaces-v1/fabric.clab.yml

timeout 15s docker exec clab-arista-evpn-mlag-s01 \
  systemctl list-jobs --no-pager

timeout 30s docker exec clab-arista-evpn-mlag-s01 \
  /usr/bin/Cli -p 15 -c "show version"
```

Expect no pending initialization jobs and a responsive CLI. If needed, inspect logs before initiating a redeployment.

### Stop

Save only intentional configuration changes before stopping. Confirm there are no other active deployment or destroy commands.

```bash
containerlab destroy -t /workspaces/arista-codespaces-v1/fabric.clab.yml

docker ps -a --filter name=clab-arista-evpn-mlag-

find /workspaces/arista-codespaces-v1/clab-arista-evpn-mlag \
  -name startup-config -type f
```

Expected: no remaining lab containers and six persisted startup configuration files. Do not add cleanup unless deliberately resetting the lab. Omit graceful shutdown on this specific environment because it previously stalled. Retain a private off-host copy of the pre-recovery startup backups. No raw configurations, credentials or hash values are published.

## Observations and deferred work

- Both leaf pairs have one inactive server-facing MLAG port; Po10/Po20 were disconnected and host containers were not part of this phase.
- Dual-primary detection is disabled in the displayed MLAG state; split-brain protection and failure recovery were not tested.
- The isolated s02 outbound queue observation can be rechecked with `show ip bgp summary`; no configuration change is warranted from that snapshot alone.
- Direct host-to-host VXLAN forwarding, VTEP/VNI-specific verification, failover/convergence timing, jumbo-frame traffic, and production readiness are outside the acceptance scope.
- No additional redeployments or topology changes are required for this phase closeout.

## Portfolio-ready summary

> Recovered and validated a six-node Arista cEOS EVPN-MLAG leaf-spine fabric in GitHub Codespaces. Established a repeatable Containerlab lifecycle, preserved all six startup configurations using SHA-256 verification, validated 12 inter-switch links and two active MLAG peer domains, confirmed 10 IPv4 BGP and 8 EVPN sessions established, and achieved 24/24 successful direct underlay ICMP probes on the recovered deployment. Documented startup constraints, control-plane acceptance, and deferred data-plane and failover testing.

## Evidence

Based on user-supplied terminal outputs dated December 20–21, 2026, including the December 21 consolidated CLI capture at 14:28:39 (terminal time), earlier 13:58 connectivity capture, 14:00 SHA-256 check, and subsequent lifecycle and interface checks. This record summarizes the independently exercised secured lab, not a live availability monitor.

## Validated topology and separate control-plane scope

The existing architecture image remains accurate. This compact diagram distinguishes connected inter-switch links from unattached server endpoints. Each line to a leaf represents one routed link; each thick labeled MLAG line represents two physical peer links.

```mermaid
flowchart TD
    S1["s01 • AS 65100"]
    S2["s02 • AS 65100"]
    subgraph P0["MLAG pod0 • AS 65101"]
      L1["l01"]
      L2["l02"]
      L1 ===|"Po3: 2 links"| L2
    end
    subgraph P1["MLAG pod1 • AS 65102"]
      L3["l03"]
      L4["l04"]
      L3 ===|"Po3: 2 links"| L4
    end
    S1 --- L1
    S1 --- L2
    S1 --- L3
    S1 --- L4
    S2 --- L1
    S2 --- L2
    S2 --- L3
    S2 --- L4
    L1 -.- H1["h01: Po10 unattached"]
    L2 -.- H1
    L3 -.- H2["h02: Po20 unattached"]
    L4 -.- H2
```

Eight distinct spine-to-leaf EVPN sessions and ten distinct IPv4 BGP sessions (including two intra-pod leaf sessions) were established. Dashed endpoint connections are intended only, not connected or validated.

The [December 20 evidence](validation-2026-12-20.md) remains separate: it includes previous Vxlan1, eAPI and cross-pod diagnostic loopback validation. The [sanitized baseline](baseline-2026-12-18/README.md) was compared structurally against observed addressing and BGP peers and remains reference-only; its bytes are not claimed to equal the secured live startup backups. The [lifecycle helper](lab-lifecycle.sh) is an operator aid tested with shell syntax checks and mocked command dispatch, not a newly live-tested automation deployment.
