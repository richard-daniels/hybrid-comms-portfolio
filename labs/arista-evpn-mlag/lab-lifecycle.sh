#!/usr/bin/env bash
# Operator-reviewed lab workflow. Does not provision credentials or change EOS configuration.
set -euo pipefail

usage() {
  printf 'Usage: %s {start|status|ready|verify|stop} /path/to/authorized/fabric.clab.yml\n' "$0" >&2
  printf 'Use the secured local topology, never the sanitized reference export.\n' >&2
  exit 2
}

[[ $# -eq 2 ]] || usage
action=$1
topo=$2
[[ -f "$topo" ]] || { echo "Topology file not found: $topo" >&2; exit 2; }
grep -Eq '^name:[[:space:]]+arista-evpn-mlag[[:space:]]*$' "$topo" || {
  echo 'Unexpected topology name; refusing to operate.' >&2; exit 2;
}
if grep -Eqi '^#[[:space:]]*(REFERENCE ONLY|Topology transcribed)' "$topo"; then
  echo 'Reference-only topology; use your authorized secured lab instead.' >&2
  exit 2
fi

nodes=(s01 s02 l01 l02 l03 l04)
cli() {
  local node=$1 command=$2
  timeout 30s docker exec "clab-arista-evpn-mlag-$node" /usr/bin/Cli -p 15 -c "$command"
}

case "$action" in
  start)
    containerlab deploy -t "$topo" --max-workers 6 --skip-post-deploy
    echo 'Allow 8–10 minutes for EOS boot; run ready before verification.'
    ;;
  status)
    containerlab inspect -t "$topo"
    ;;
  ready)
    for node in "${nodes[@]}"; do
      printf '\n=== %s: startup jobs ===\n' "$node"
      timeout 15s docker exec "clab-arista-evpn-mlag-$node" systemctl list-jobs --no-pager
      cli "$node" "show version"
    done
    echo 'Confirm no pending startup jobs and responsive CLIs before proceeding.'
    ;;
  verify)
    for node in "${nodes[@]}"; do
      printf '\n=== %s: interfaces and control plane ===\n' "$node"
      cli "$node" "show interfaces status"
      cli "$node" "show ip interface brief"
      cli "$node" "show ip bgp summary"
      cli "$node" "show bgp evpn summary"
      if [[ "$node" == l* ]]; then cli "$node" "show mlag"; fi
    done
    for node in s01 s02; do
      if [[ "$node" == s01 ]]; then
        ips=(100.65.0.1 100.65.0.5 100.65.0.9 100.65.0.13)
      else
        ips=(100.65.0.3 100.65.0.7 100.65.0.11 100.65.0.15)
      fi
      for ip in "${ips[@]}"; do
        printf '\n=== %s -> %s ===\n' "$node" "$ip"
        cli "$node" "ping $ip repeat 3"
      done
    done
    echo 'Review output manually: 10 IPv4 BGP and 8 EVPN unique sessions, two active MLAG pairs, 24/24 direct ICMP replies. Command success alone is not acceptance.'
    ;;
  stop)
    echo 'Stop removes containers but retains lab directory. Save intentional changes before stopping.'
    containerlab destroy -t "$topo"
    ;;
  *) usage ;;
esac
