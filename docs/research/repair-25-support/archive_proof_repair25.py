"""S-21 current successor: exact earlier proof plus only the approved erratum.
Historical verifier and its expected original contextual digest remain unchanged.
Usage: python3 -I -B archive_proof_repair25.py REPOSITORY
"""
import importlib.util
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(sys.argv[1]).resolve()
OLD = ROOT / "docs/research/repair-19-support/archive_proof.py"
spec = importlib.util.spec_from_file_location("proof", OLD)
proof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(proof)

# Exact approved suffix, four lines following all 67 earlier archive lines.
# Do not weaken the archived verifier's exact original context or block digest.
ERRATUM_SHA = "d335c9684e2cee0458b14b5c3b92cd7c6fbb5db1ffcdbba2907c589794f4307b"
PREFIX_LINES = 67
SUFFIX_LINES = 4

def inspect(source, target):
    lines = target.splitlines(keepends=True)
    prefix = b"".join(lines[:PREFIX_LINES])
    suffix = b"".join(lines[PREFIX_LINES:])
    n = proof.inspect(source, prefix)
    if len(lines) != PREFIX_LINES + SUFFIX_LINES:
        raise ValueError("S21_REPAIR25_ERRATUM_LAYOUT")
    if sha256(suffix).hexdigest() != ERRATUM_SHA:
        raise ValueError("S21_REPAIR25_ERRATUM_DIGEST")
    return n

source = (ROOT / proof.SOURCE).read_bytes()
target = (ROOT / proof.TARGET).read_bytes()
n = inspect(source, target)
print(f"PASS S-21: {n} original lines including headings and blanks in four ordered exact blocks, unchanged original context and separately pinned approved erratum")
lines = target.splitlines(keepends=True)
attacks = {
    "changed byte": target.replace(b"90% | Engineering only", b"91% | Engineering only", 1),
    "swapped rows": b"".join(lines[:12]+[lines[13],lines[12]]+lines[14:]),
    "duplicate moved row": b"".join(lines[:13]+[lines[12]]+lines[13:]),
    "removed row": b"".join(lines[:12]+lines[13:]),
    "changed contextual header": b"X"+target[1:],
    "added claim": target+b"\nExtra claim.\n",
    "altered correction": target.replace(b"not a universal first-update guarantee", b"a universal first-update guarantee", 1),
    "removed correction": b"".join(lines[:67]),
    "reordered correction": b"".join(lines[:68]+[lines[69],lines[68]]+lines[70:]),
}
for name, bad in attacks.items():
    assert bad != target
    try:
        inspect(source, bad)
    except ValueError as exc:
        print(f"PASS reject {name}: {exc}")
    else:
        raise AssertionError(f"accepted {name}")
try:
    inspect(source+b"X", target)
except ValueError as exc:
    print(f"PASS reject altered source: {exc}")
else:
    raise AssertionError("accepted altered source")
print("S21 REPAIR25 CASES BAD: 0")
