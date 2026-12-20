#!/usr/bin/env python3
"""Read-only export of the six-node lab's intended configs and AVD YAML.

Run using the existing Codespaces Python venv (PyYAML required). This does
not read the Vault file, local-secrets.json, recovery snapshots or image
archives; does not call Docker/Ansible; does not change the running lab.
Review the resulting archive before sharing. It is NOT a deployable config.
"""
from pathlib import Path
import re
import zipfile
import yaml

BASE = Path("/workspaces/arista-codespaces-v1")
SOURCE = BASE / "source"
NODES = ("s01", "s02", "l01", "l02", "l03", "l04")
DEST = BASE / "arista-sanitized-export.zip"
MARKER = "REPLACE_LOCALLY"
# Whole lines in EOS CLI, and YAML key names. Err on the side of omission.
CRED_WORD = re.compile(
    r"(?i)(?:^|[\s_:-])(?:password|passwd|passphrase|secret|sha512_password|"
    r"sha256_password|auth_key|authentication_key|private_key|api_key|"
    r"access_token|token|community|pre_shared_key|preshared_key|"
    r"shared_key|vault|ssh_key|key_string|key-string)(?:$|[\s_:=.-])"
)
RISK_KEY = re.compile(
    r"(?i)(?:password|passwd|passphrase|secret|credential|"
    r"private.?key|api.?key|auth.?key|authentication.?key|"
    r"token|community|vault|(?:^|[_-])key(?:$|[_-]))"
)
RISK_VALUE = re.compile(
    r"\$ANSIBLE_VAULT|\$[156y]\$|\$2[aby]\$|"
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"(?i:bearer\s+[A-Za-z0-9._/-]{12,}|https?://[^/\s:@]+:[^/\s@]+@)"
)
SKIP_PATH = re.compile(r"(?i)(vault|secret|credential|backup|previous|recovery|\.new\.|\.old\.|~$)")

class SanitizeLoader(yaml.SafeLoader):
    pass

SanitizeLoader.add_constructor("!vault", lambda loader, node: MARKER)
SanitizeLoader.add_multi_constructor(
    "!", lambda loader, suffix, node: MARKER
)

def sanitize(value):
    if isinstance(value, dict):
        clean = {}
        for key, item in value.items():
            if RISK_KEY.search(str(key)):
                clean[key] = MARKER
            else:
                clean[key] = sanitize(item)
        return clean
    if isinstance(value, list):
        return [sanitize(item) for item in value]
    if isinstance(value, str):
        if RISK_VALUE.search(value):
            return MARKER
        if "\n" in value:
            return sanitize_cli(value)
        if CRED_WORD.search(value) and not re.fullmatch(r"\{\{\s*[A-Za-z0-9_.]+\s*\}\}", value):
            # Do not publish inline CLI credentials inside YAML scalar values.
            return MARKER
    return value

def sanitize_cli(text):
    if re.search(r"-----BEGIN [A-Z ]*PRIVATE KEY-----", text):
        raise ValueError("Private key block detected; export stopped.")
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if (
            re.match(r"(?i)^(username\s|enable\s+(?:secret|password)\s|"
                     r"snmp-server\s+community\s|key\s+|key-string\s+)", stripped)
            or CRED_WORD.search(stripped)
            or RISK_VALUE.search(stripped)
        ):
            # Leave a comment instead of the original credential line.
            lines.append("! Credential-bearing or sensitive line omitted from public template")
        else:
            lines.append(line)
    return "\n".join(lines) + "\n"

def read_yaml(path):
    raw = path.read_text(encoding="utf-8")
    if raw.lstrip().startswith("$ANSIBLE_VAULT"):
        raise ValueError("Encrypted YAML encountered; export stopped.")
    return yaml.load(raw, Loader=SanitizeLoader)

def main():
    if DEST.exists():
        raise SystemExit(f"Archive already exists: {DEST}. Rename it before rerunning.")
    for path in (BASE / "fabric.clab.yml", SOURCE / "inventory.yml"):
        if not path.is_file():
            raise SystemExit(f"Required file missing: {path}")
    files = {}
    for node in NODES:
        f = SOURCE / "intended" / "configs" / f"{node}.cfg"
        if not f.is_file():
            raise SystemExit(f"Required intended configuration missing: {f}")
        files[f"source/intended/configs/{node}.cfg"] = sanitize_cli(f.read_text())
    topo = sanitize(read_yaml(BASE / "fabric.clab.yml"))
    for node in NODES:
        entry = topo["topology"]["nodes"][node]
        if "startup-config" in entry:
            entry["startup-config"] = f"source/intended/configs/{node}.cfg"
    files["fabric.clab.yml"] = yaml.safe_dump(topo, sort_keys=False)
    files["source/inventory.yml"] = yaml.safe_dump(
        sanitize(read_yaml(SOURCE / "inventory.yml")), sort_keys=False
    )
    for dirname in ("group_vars", "playbooks"):
        root = SOURCE / dirname
        if not root.is_dir():
            continue
        for f in sorted(root.rglob("*")):
            if (
                not f.is_file()
                or f.is_symlink()
                or f.suffix.lower() not in (".yml", ".yaml")
                or SKIP_PATH.search(str(f.relative_to(root)))
            ):
                continue
            files[f"source/{dirname}/{f.relative_to(root).as_posix()}"] = yaml.safe_dump(
                sanitize(read_yaml(f)), sort_keys=False
            )
    # Do not include any raw config, backup, Vault material, logs or images.
    for name, data in files.items():
        if RISK_VALUE.search(data):
            raise ValueError(f"Possible secret remained in {name}; no archive created.")
    files["README-EXPORT.txt"] = (
        "Sanitized candidate export of the observed Arista lab, for manual review.\n"
        "Credential-bearing lines removed; sensitive YAML values replaced; "
        "startup-config paths made relative.\n"
        "Do not deploy or publish without further review. No passwords, "
        "Vault files, logs or recovery snapshots intentionally included.\n"
        "The export is not a new runtime validation.\n"
    )
    with zipfile.ZipFile(DEST, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)
    DEST.chmod(0o600)
    print(f"Created {DEST} ({len(files)} reviewed-input files).")
    print("Upload this ZIP for a second credential and configuration review; do not commit it directly.")

if __name__ == "__main__":
    main()
