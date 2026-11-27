"""Create, restore, and verify an archive of two synthetic fixtures."""
from hashlib import sha256
from pathlib import Path
import tarfile
import tempfile

FIXTURE_DIR = Path(__file__).with_name("fixtures")
FILES = ("notes.txt", "service.txt")


def checksum(data: bytes) -> str:
    return sha256(data).hexdigest()


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="portfolio-restore-") as scratch:
        sandbox = Path(scratch)
        archive = sandbox / "fixtures.tar.gz"
        manifest = {name: checksum((FIXTURE_DIR / name).read_bytes()) for name in FILES}
        (sandbox / "SHA256SUMS").write_text(
            "".join(f"{digest}  {name}\n" for name, digest in manifest.items()),
            encoding="ascii",
        )
        with tarfile.open(archive, "w:gz") as bundle:
            for name in FILES:
                bundle.add(FIXTURE_DIR / name, arcname=name, recursive=False)

        restore = sandbox / "restored"
        restore.mkdir()
        with tarfile.open(archive, "r:gz") as bundle:
            members = bundle.getmembers()
            if sorted(member.name for member in members) != sorted(FILES):
                raise RuntimeError("Unexpected or duplicate archive member")
            for member in members:
                if not member.isfile():
                    raise RuntimeError(f"Expected a regular file: {member.name}")
                source = bundle.extractfile(member)
                if source is None:
                    raise RuntimeError(f"Missing file data: {member.name}")
                with source:
                    (restore / member.name).write_bytes(source.read())

        manifest_text = (sandbox / "SHA256SUMS").read_text(encoding="ascii")
        for line in manifest_text.splitlines():
            expected, name = line.split("  ", 1)
            if checksum((restore / name).read_bytes()) != expected:
                raise RuntimeError(f"Checksum mismatch: {name}")
        print(manifest_text, end="")
        print(f"Verified: {len(manifest)}/{len(FILES)} restored files matched SHA-256.")


if __name__ == "__main__":
    main()
