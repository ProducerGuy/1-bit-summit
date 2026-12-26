"""Exact M1 dependency-deletion sweep, parallelizable by edge ordinal.

Every dependency edge is removed once while regenerating only the generated
contract tables. The independent catalogue and reviewed TSV registers stay
unchanged. The suite must start clean. No mutation is considered caught by
an exception: one named error, with no exception, is required. The original
semantic-change classification (blocking route still present) is retained.
Run each shard against the same frozen directory, worker 0..nworkers-1;
verify total and disjoint modulo partitions from logs.
"""
import copy, hashlib, importlib.util, os, sys
from pathlib import Path
root = Path(sys.argv[1]).resolve()
wi, wn = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
if not 0 <= wi < wn: raise ValueError('worker ordinal out of range')
p=root/'docs/plans/workflow.py'
spec=importlib.util.spec_from_file_location('workflow', str(p))
w=importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
print('SHA256', hashlib.sha256(p.read_bytes()).hexdigest(), 'worker',wi,'of',wn,flush=True)
base=w.full_check(w.N,w.DECL,w.CT,None)
if base: print('FAIL baseline',base); sys.exit(1)
print('PASS baseline',flush=True)
edges=[(k,d['on']) for k,v in w.N.items() for d in v['deps']]
if len(edges)!=len(set(edges)): print('FAIL duplicate edge ordinals');sys.exit(1)
accepted=meaning=exceptions=0
seen=[]
for i,(k,x) in enumerate(edges):
    if i%wn!=wi:continue
    G,DL,CT=copy.deepcopy(w.N),copy.deepcopy(w.DECL),copy.deepcopy(w.CT)
    G[k]['deps']=[d for d in G[k]['deps'] if d['on']!=x]
    try:
        wait=x in w.walk(G,k,{},w.RECURSIVE,w.BLOCK)
        CT.update(w.derive(G,DL,CT))
        got=w.full_check(G,DL,CT,None)
    except Exception as e:
        got=[f'EXCEPTION {type(e).__name__}: {e}'];wait=None
    named=[e for e in got if not e.startswith('EXCEPTION')]
    exception=len(named)!=len(got)
    if exception or not named: print('FAIL',i,k,x,'wait',wait,got[:2],flush=True)
    accepted+=not named;meaning+=(not named and wait is False);exceptions+=exception
    seen.append(i)
    if len(seen)%50==0: print('progress',len(seen),'last ordinal',i,flush=True)
print('dependencies dropped',len(seen),'of',len(edges),'accepted under M1',accepted,
      'accepted and changing meaning',meaning,'with an exception',exceptions,
      'ordinal range', (min(seen),max(seen)) if seen else None,flush=True)
sys.exit(1 if accepted or exceptions else 0)
