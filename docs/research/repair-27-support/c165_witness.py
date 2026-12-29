"""N20-04: exact historical count alignment with the original review and ledger."""
from pathlib import Path
import sys
root=Path(sys.argv[1])
plan=(root/'PLAN.md').read_text().splitlines()
review=(root/'docs/research/consensus-20.md').read_text().splitlines()
ledger=(root/'docs/plans/closure-ledger.md').read_text().splitlines()
row,=[r for r in plan if r.startswith('| C165 |')]
original,=[r for r in review if r.startswith('2. Of the 45 entries')]
account,=[r for r in ledger if r.startswith('| Review of Repair 19 |')]
assert '31 are confirmed and 14 are rejected' in original
assert 'three regressions, one of them outside the 45 entries (N20-01)' in original
assert 'six further groups' in original
assert '21 (14 returned + 1 additional regression + 6 new)' in account
assert 'confirmed 31 entries, returned 14, found three regressions (two within the returned entries and one outside them) and six further groups' in row
assert 'seven new groups' not in row
assert 14+1+6==21
print('N20-04 C165: 31 confirmed, 14 returned, three regressions with two overlaps, six further groups, 21 outstanding PASS')
