"""Verify the frozen source archive before rebuilding."""
from pathlib import Path
import hashlib, subprocess, sys
if not __debug__:
    raise SystemExit("Run without -O.")
root=Path(__file__).resolve().parent
for row in (root/'SHA256SUMS').read_text('utf8').splitlines():
    digest,name=row.split('  ',1)
    assert Path(name).name==name
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest, name
out=subprocess.check_output([sys.executable,'-B','checks.py'],cwd=root)
assert out.decode().splitlines()==(root/'checks.txt').read_text('utf8').splitlines()
print("Hashes and finite checks passed.")
