# Backup and restore verification

Run `python3 examples/backup-restore/verify.py` from the repository root. The demo creates a tar archive and SHA-256 manifest for two fixtures, restores them to a fresh temporary directory, and compares both checksums. It exits with an error if the archive layout or a checksum differs.

This fixture check demonstrates file-level recovery. Service startup and call-path testing belong to an isolated deployment test.
