# Idempotent Ansible status page

This synthetic example creates and verifies a static health page in a disposable local directory. No remote hosts, escalation, or persistent services are involved.

With Ansible Core available, run `sh examples/ansible/verify.sh` from the repository root. The verifier checks syntax, runs the playbook twice, verifies the content, and cleans up its own sandbox.

| Run | Expected result |
| --- | --- |
| First | The document root and status file are created. |
| Second | The recap shows `changed=0`, `unreachable=0`, and `failed=0`. |

The example uses [Ansible's built-in copy module](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/copy_module.html).

## Recorded local verification

```text
First run   ok=5  changed=2  unreachable=0  failed=0
Second run  ok=5  changed=0  unreachable=0  failed=0
```
