"""Re-execute original exhaustive judge on every row/column job affected by
REGISTER_HEADERS repair; assert full before/after job identities unchanged.
Pass final frozen repository alone (compare the recorded exact job census),
or old and final frozen repositories to check exact ordered identities too.
Static/synthetic only. Does not rerun any unrelated mutation.
"""
import sys, hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[3]
original=root/'docs/research/consensus-18-replay/row_removal_sweep.py'
s=original.read_text(); anchor='bound = [(k, g[k]) for k in m.POLICY_NAMES]'
assert s.count(anchor)==1
paths=sys.argv[1:]
assert len(paths) in (1,2), "pass final, or old and final repository roots"
final=paths[-1]; all_jobs=[]
for folder in paths:
    sys.argv=[str(original),folder]; ns={}; exec(s.split(anchor)[0],ns)
    j=ns['jobs']; print(folder,len(j),'header jobs',sum(x[1][0]=='REGISTER_HEADERS' for x in j),flush=True); all_jobs.append(j)
assert all(len(j)==7364 and hashlib.sha256('\n'.join(sorted(repr(x) for x in j)).encode()).hexdigest()=='ecaf0098421d3f97d236169d7d328a6756a98969055db8b0d75f0fd829fc4bc2' for j in all_jobs)
if len(all_jobs)==2: assert all_jobs[0]==all_jobs[1]
print('PASS all 7364 job identities match recorded census; same-process order checked with two paths; affected header jobs 23',flush=True)
sys.argv=[str(original),final]
# A pure filter of the exact job enumeration. The original judge, object
# snapshot, restore, output and exit status are preserved verbatim.
exec(s.replace(anchor,"jobs = [j for j in jobs if j[1][0] == 'REGISTER_HEADERS']\nassert len(jobs) == 23\n"+anchor),{})
