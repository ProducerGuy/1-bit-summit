"""N23-01: the operative queue must retain the existing five C111 decisions.
This checks a specific source alignment, not scientific or execution approval."""
from pathlib import Path
import sys
root = Path(sys.argv[1])
queue = (root / 'docs/research-queue.md').read_text().splitlines()
plan = (root / 'PLAN.md').read_text().splitlines()
a3 = (root / 'docs/plans/conversion-track.md').read_text().splitlines()
row, = [r for r in queue if '| C111 |' in r and r.startswith('| Settle')]
main, = [r for r in plan if r.startswith('| C111 |')]
phase, = [r for r in a3 if 'Row C111 is settled on paper' in r]
for phrase in ('learning-rate schedule', 'budget on sign changes', 'tied matrix', 'scale is its own', 'backward rule'):
    assert all(phrase in r for r in (row, main, phase)), phrase
assert row.endswith('| Open |') and main.endswith('| open |')
assert 'A3 specifications' in row and 'M3' not in row
assert any('C111 is to be settled on paper inside the A3 specifications' in r for r in queue)
print('N23-01 C111: five existing decisions, A3 specification, open status PASS')
