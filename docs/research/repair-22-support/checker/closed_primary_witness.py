"""Attack p10 edit 6 after preserving earlier live stages. Static/synthetic only."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,runpy
import sys
root=Path(sys.argv[1]).resolve()
def evaluate(repo):
    w=runpy.run_path(str(repo/'docs/plans/workflow.py'))
    sim=w['simulate']
    nodes=('A5.lfm2.gen','A5.lfm2.conv','INIT.lfm2')
    s=sim(forced={k:w['BLOCKED'] for k in nodes},terminal_first={'DISP.lfm2':'owner_stop'})
    assert s['DISP.lfm2']=='OPERATIONAL' and s['RECEIPT.lfm2']=='PASS' and all(k not in s for k in nodes)
    t=sim(prior=s)
    return {k:t.get(k) for k in nodes}
control=evaluate(root)
assert all(v is None for v in control.values()),control
print('PASS original integrated guard preserves unstarted closed work',control)
with TemporaryDirectory() as d:
    repo=Path(d)/'tree'
    shutil.copytree(root,repo,ignore=shutil.ignore_patterns('__pycache__','.git'))
    p=repo/'docs/plans/workflow.py'
    old='if k in st or k in closed_primary or forced.get(k) == BLOCKED:'
    new='if k in st or forced.get(k) == BLOCKED:'
    text=p.read_text(); assert text.count(old)==1
    p.write_text(text.replace(old,new))
    mutant=evaluate(repo)
    assert any(v=='PASS' for v in mutant.values()),mutant
    print('PASS p10 deletion provably reissues closed, previously unstarted work',mutant)
