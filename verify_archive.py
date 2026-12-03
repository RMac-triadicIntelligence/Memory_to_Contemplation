"""Run after extracting the master ZIP to verify its full inventory (Python stdlib)."""
from hashlib import sha256
from pathlib import Path
from sys import exit

root = Path(__file__).resolve().parent
manifest = root / "SHA256SUMS"
expected = {}
for line in manifest.read_text(encoding="utf-8").splitlines():
    digest, name = line.split("  ", 1)
    if name in expected:
        exit(f"Duplicate manifest entry: {name}")
    expected[name] = digest
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p != manifest}
extra = actual - set(expected)
missing = set(expected) - actual
changed = [name for name in sorted(actual & set(expected))
           if sha256((root / name).read_bytes()).hexdigest() != expected[name]]
if extra or missing or changed:
    exit(f"Verification failed. Extra={sorted(extra)} Missing={sorted(missing)} Changed={changed}")
print(f"Verified {len(expected)} files against SHA256SUMS. All files present and hashes match.")
