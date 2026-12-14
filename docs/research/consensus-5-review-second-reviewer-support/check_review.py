#!/usr/bin/env python3
"""Read-only archive audit. Run with current archive and optional cc9c583 archive.
No model imports, no network, no real data. The graph is a template simulator.
"""
import sys, zipfile, hashlib, json, subprocess, tempfile
from pathlib import Path
p=Path(sys.argv[1])
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    assert z.comment==b'28f49cc99a7b5965b03eaa02674fc0f5c92357a8'
    root=z.namelist()[0]
    f={n[len(root):]:z.read(n) for n in z.namelist() if not n.endswith('/')}
print('Snapshot',hashlib.sha256(p.read_bytes()).hexdigest(),'files',len(f))
with tempfile.TemporaryDirectory() as td:
    q=Path(td)/'workflow.py';q.write_bytes(f['docs/plans/workflow.py'])
    r=subprocess.check_output([sys.executable,'-I',str(q)])
    assert q.with_name('workflow.json').read_bytes()==f['docs/plans/workflow.json']
    assert r==f['docs/plans/workflow_check.txt']
    print('Generated graph and transcript byte-identical.')
    print(r.decode().splitlines()[0]);print('Readiness/scenario PASS count',sum(x.startswith('PASS ') for x in r.decode().splitlines()))
    if len(sys.argv)>2:
        q=Path(td)/'prior_audit.py';q.write_bytes(f['docs/research/integration-review-second-reviewer-support/audit.py'])
        old=subprocess.check_output([sys.executable,'-I',str(q),sys.argv[2]])
        assert old==f['docs/research/integration-review-second-reviewer-support/audit.txt']
        print('Filed cc9c583 audit reproduced byte-for-byte.')
        with zipfile.ZipFile(sys.argv[2]) as z:
            assert z.testzip() is None and z.comment==b'cc9c583bdb3f14f7b91c41bebdefa10dcb81b5a5'
            prefix=z.namelist()[0];oldfiles={n[len(prefix):]:z.read(n) for n in z.namelist() if not n.endswith('/')}
        print('Changed paths:')
        for k in sorted(f.keys()|oldfiles.keys()):
            if f.get(k)!=oldfiles.get(k): print(' ',k,'added' if k not in oldfiles else 'removed' if k not in f else 'changed')
g=json.loads(f['docs/plans/workflow.json'])
def ancestors(n):
    visited=set();stack=[x['on'] for x in g[n]['deps']]
    while stack:
        k=stack.pop()
        if k not in visited:visited.add(k);stack.extend(x['on'] for x in g[k]['deps'])
    return visited
def path(a,b):
    if a==b:return [a]
    for d in g[a]['deps']:
        x=d['on'];v=path(x,b)
        if v:return [a]+v
    return None
def ready(n,s):
    allowed={'pass':{'PASS'},'cond':{'PASS','NOT_APPLICABLE'},'done':{'PASS','FAIL','INCONCLUSIVE'}}
    return n not in s and all(s.get(x['on']) in allowed[x['need']] for x in g[n]['deps'])
ra={k for k,v in g.items() if v['kind']=='authorization'}; mt=[k for k,v in g.items() if v['runs_model']]
assert len(mt)==57 and all(ra & {x['on'] for x in g[n]['deps']} and 'D1' in ancestors(n) for n in mt)
print('Direct authorization: all 57 declared model tasks; D1 present.')
for n in ('A4.1','T2score','A4.5','B10parent','B11.boole','A3.4'):
    x=path(n,'A1.2import');print('Import chain',n,':',' -> '.join(x) if x else 'none')
assert 'A1.2import' not in ancestors('A4.1')
assert 'A1.2import' in ancestors('T2score') and 'A1.2import' in ancestors('B10parent')
for n in ('RECIPE_SEL','REC_SEL','ROLE_RESULT','X2_FILE'):
    v=g[n];assert v['kind']=='input' and v['producers'] and not (set(v['producers']) & {d['on'] for d in v['deps']})
    print('Input',n,'producers',v['producers'],'direct prerequisites',v['deps'])
print('X2 missing direct emitters:',sorted(set(['RTN','A4.1','A4.2','A4.4','A4.6','A4.7','A3.1','A3.2','A3.3early','A3.3late','A3.4'])-set(g['X2_FILE']['producers'])))
assert 'RTN' not in g['X2_FILE']['producers'] and 'A4.1' not in g['X2_FILE']['producers']
# This demonstrates exactly why production must distinguish a typed input from an executable task.
for n in ('RECIPE_SEL','REC_SEL','ROLE_RESULT','X2_FILE'):
    s={a:'PASS' for a in ancestors(n)}
    assert ready(n,s) and not(set(g[n]['producers'])&set(s))
    print('Simulator topology only:',n,'locally ready with no producer state; production must require actual certificate.')
for n in ('SCREEN','B2.screen','B2','A1.5','A1.4','B8.first','B8.site','B8.role','B13.lfm2.paths'):
    print('Direct edges',n,g[n]['deps'])
s={a:'PASS' for a in ancestors('A1.5')};s['SCREEN']='FAIL'
assert ready('A1.5',s)
print('A1.5 locally ready after SCREEN FAIL; no admitted corpus typed input in graph. Valid failure can route another source, not grant admission.')
assert 'A1.3build' not in ancestors('B2.screen')
print('B2.screen does not depend on A1.3build or a separate frozen exclusion reference node; add source identity gate, not scorer execution.')
assert 'D12_ROLE' not in ancestors('B8.first') and 'D12_ROLE' not in ancestors('B8.site')
print('Role discovery not gated on D12_ROLE (intended); confirmatory subjob needs pre-test lock enforced by production, not just certificate issuance.')
print('A4.6 has no declared strict-start input; check actual V-selected start certificate in production.')
for n in ('B1','A1.2build','A1.3build'):
    print('Day-zero',n,g[n]['deps'],'runs_model',g[n]['runs_model'])
    assert not g[n]['runs_model']
print('Review checks complete. No model or benchmark data executed.')
