#!/usr/bin/env python3
"""Create a local, credential-bearing CML YAML without modifying the template."""
from getpass import getpass
from pathlib import Path
import os
import re

HERE = Path(__file__).resolve().parent
BASENAME = "Cisco-Enterprise-Dual-WAN-Lab-v2.1-Portable"
TEMPLATE = HERE / (BASENAME + ".template.yaml")
OUTPUT = HERE / "local" / (BASENAME + ".yaml")
PLACEHOLDERS = {
    "__CML_HQ_FW_ENABLE_PASSWORD__": "HQ-FW enable",
    "__CML_REMOTE_FW_ENABLE_PASSWORD__": "REMOTE-FW enable",
    "__CML_HQ_PC_PASSWORD__": "HQ-PC login",
    "__CML_REMOTE_PC_PASSWORD__": "REMOTE-PC login",
}


def substitute(template, passwords):
    if set(passwords) != set(PLACEHOLDERS):
        raise ValueError("Expected exactly four lab credential fields.")
    if len(set(passwords.values())) != len(PLACEHOLDERS):
        raise ValueError("Use a different password for every device.")
    for marker in PLACEHOLDERS:
        password = passwords[marker]
        if not re.fullmatch(r"[A-Za-z0-9]{16,24}", password):
            raise ValueError("Use 16–24 ASCII letters/digits per password.")
        if template.count(marker) != 1:
            raise ValueError("Incorrect placeholder count in template.")
        template = template.replace(marker, password)
    if re.search(r"__CML_[A-Z_]+__", template):
        raise ValueError("Unresolved placeholder remains.")
    return template


def main():
    if OUTPUT.exists():
        raise SystemExit("Rendered output already exists. Move it securely before rendering again.")
    template = TEMPLATE.read_text(encoding="utf-8")
    passwords = {}
    for marker, label in PLACEHOLDERS.items():
        passwords[marker] = getpass(f"{label} lab password: ")
    rendered = substitute(template, passwords)
    OUTPUT.parent.mkdir(mode=0o700, exist_ok=True)
    fd = os.open(OUTPUT, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        stream.write(rendered)
    print(f"Created {OUTPUT}; keep it out of Git.")


if __name__ == "__main__":
    main()
