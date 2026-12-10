"""Static checks of the supplied workflow. No model, no network.
Usage: python check_workflow.py /path/to/repository
"""
import json,sys,math,hashlib
from pathlib import Path
from statistics import NormalDist
root=Path(sys.argv[1]); base=root/'docs/plans'; graph=json.loads((base/'workflow.json').read_text())
def ancestors(n):
    out=set(); stack=[x['on'] for x in graph[n]['deps']]
    while stack:
        x=stack.pop()
        if x not in out:
            out.add(x);stack.extend(d['on'] for d in graph[x]['deps'])
    return out
def ready(n,s):
    return n not in s and all(s.get(x['on']) in (('PASS',) if x['need']=='pass' else ('PASS','COMPLETED_FAIL')) for x in graph[n]['deps'])
def bypass(n, absent):
    s={x:'PASS' for x in ancestors(n)};s.pop(absent,None)
    # This tests the local readiness predicate used by workflow.py, not whether all ancestor states are internally valid.
    return ready(n,s)
print('nodes',len(graph),'edges',sum(len(v['deps']) for v in graph.values()))
for filename in ['shared-rules.md','conversion-track.md','map-track.md','workflow.py','workflow.json','workflow_check.txt']:
    print(hashlib.sha256((base/filename).read_bytes()).hexdigest(),filename)
# True means missing prerequisite in transitive graph, not a demonstrated model failure.
checks=[('B4p','D2','dictionary training approval'),('B4d','A2.3pre','runtime preflight for released models'),('B5overlay','D2','dictionary training approval'),('A3.1','F1p','data-dependent pilot freeze'),('A3.2','F1s','selection freeze'),('A3.2','A1.4','reserve readiness'),('A3.4','A1.4','reserve limit'),('A4.3','F1p','data-dependent pilot freeze'),('A4.1L','D2','relaxed retraining approval'),('A4.5','D12','map threshold (should NOT be prerequisite)'),('A4.6','D2','training approval'),('B4p','D10','MAP-FIRST decision'),('B7','D12','MAP-WIRING decision'),('F0','D6','rung rule (not required until rung)'),('F0','D9','historical rule (should NOT gate integrity)'),('A4.7','D6','rung rule'),('A5.lfm3','EVALUATOR','evaluator transitive'),('B13','D12','LFM closure thresholds')]
for n,d,desc in checks: print(n,d,'present' if d in ancestors(n) else 'ABSENT',desc)
print('F2 map foundation dependencies:',sorted(x for x in ancestors('F2') if x.startswith('B')))
print('T2 ancestors include T0?', 'T0' in ancestors('T2'))
print('T4 ancestors include T0?', 'T0' in ancestors('A4.5'))
print('B10parent ancestors include F2?', 'F2' in ancestors('B10parent'))
print('A4.5 predecessors:',graph['A4.5']['deps'])
print('F2 predecessors:',graph['F2']['deps'])
print('B11 trophies:',graph['B11']['trophies'])
print('MAP-CLOSED trophies:',graph['MAP-CLOSED']['trophies'])
print('A3.score prerequisites:',graph['A3.score']['deps'])
print('T1 attached to:',[(n,v['trophies']) for n,v in graph.items() if 'T1' in v['trophies']])
z=NormalDist();print('closure single delta/SE',z.inv_cdf(.95)+z.inv_cdf(.90))
print('56 tests union-bound delta/SE',z.inv_cdf(.95)+z.inv_cdf(1-.1/56))
for m in [1,10,20,10000]:
    print('widening multiplicity',m,'n',math.ceil(math.log(.05/m)/math.log1p(-.001*.8)))
for s in [4]:
    for label,k in [('equivalence',3.29),('NI',z.inv_cdf(.95)+z.inv_cdf(.90))]:
        print(label,'n per family',math.ceil(2*k*k*(1.56*s)**2/25))
