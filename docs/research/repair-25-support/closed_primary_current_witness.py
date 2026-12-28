"""Historical p10 edit 6 witness with explicit independent history-guard outcome.

The original Repair22 closed_primary_witness.py is preserved unchanged. Repair25
independently validates issuance chronology; on the repaired tree the same
branch deletion may be refused by that named check before returning a schedule.
This successor accepts only the historically demonstrated unsafe schedule or the
precise added history rejection, and never accepts a generic exception.
Default requires the exact named rejection on the current tree. Add --historical
to witness the original failure on an older revision. Static/synthetic only. No
writes to supplied repository.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import runpy
import sys

ROOT = Path(sys.argv[1]).resolve()
NODES = ('A5.lfm2.gen', 'A5.lfm2.conv', 'INIT.lfm2')
OLD = 'if k in st or k in closed_primary or forced.get(k) == BLOCKED:'
NEW = 'if k in st or forced.get(k) == BLOCKED:'
SAME = 'the simulator issued a malformed schedule: its history dispatches request work after operational disposition at v1'
LATER = 'the simulator issued a malformed schedule: its history dispatches primary request work after an earlier disposition at v2'

def evaluate(repo):
    w = runpy.run_path(str(repo/'docs/plans/workflow.py'))
    sim = w['simulate']
    stopped = sim(forced={k:w['BLOCKED'] for k in NODES}, terminal_first={'DISP.lfm2':'owner_stop'})
    assert stopped['DISP.lfm2'] == 'OPERATIONAL' and stopped['RECEIPT.lfm2'] == 'PASS'
    assert all(k not in stopped for k in NODES)
    later = sim(prior=stopped)
    return {k:later.get(k) for k in NODES}

control = evaluate(ROOT)
assert all(v is None for v in control.values()), control
print('PASS unstarted disposed primary work remains absent', control)
with TemporaryDirectory() as d:
    repo = Path(d)/'tree'
    shutil.copytree(ROOT, repo, ignore=shutil.ignore_patterns('__pycache__','.git'))
    p = repo/'docs/plans/workflow.py'
    s = p.read_text()
    assert s.count(OLD) == 1
    p.write_text(s.replace(OLD, NEW))
    try:
        mutant = evaluate(repo)
    except RuntimeError as e:
        assert str(e) in (SAME, LATER), str(e)
        print('PASS historical deletion rejected by independent named history guard:', str(e))
    else:
        assert any(v == 'PASS' for v in mutant.values()), mutant
        print('PASS historical deletion reissues closed unstarted work:', mutant)
        if '--historical' not in sys.argv[2:]:
            raise AssertionError('Repaired revision must not return this unsafe mutant schedule')
print('PASS historical mutation remains non-equivalent')
