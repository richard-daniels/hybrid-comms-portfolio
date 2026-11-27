#!/bin/sh
set -eu
cd "$(dirname "$0")"
sandbox=$(mktemp -d)
trap 'rm -rf "$sandbox"' EXIT
mkdir "$sandbox/local" "$sandbox/remote"
export ANSIBLE_LOCAL_TEMP="$sandbox/local"
export ANSIBLE_REMOTE_TEMP="$sandbox/remote"
export ANSIBLE_NOCOLOR=1
ansible-playbook -i inventory.yml playbook.yml --syntax-check
ansible-playbook -i inventory.yml playbook.yml -e "demo_root=$sandbox/site"
ansible-playbook -i inventory.yml playbook.yml -e "demo_root=$sandbox/site" > "$sandbox/second.log"
cat "$sandbox/second.log"
grep -Eq '^demo[[:space:]]*:[[:space:]].*changed=0[[:space:]].*unreachable=0[[:space:]].*failed=0' "$sandbox/second.log"
grep -Fq 'status: ok' "$sandbox/site/index.html"
printf '%s\n' 'Verified: status page exists and the second run reported changed=0.'
