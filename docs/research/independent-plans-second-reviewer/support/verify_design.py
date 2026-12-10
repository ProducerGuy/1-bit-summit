"""Static design checks and synthetic arithmetic only. No model, tokenizer or dataset loaded."""
import json, math, struct
from pathlib import Path
from graphlib import TopologicalSorter
p=Path(__file__).with_name('workflow.json')
w=json.loads(p.read_text()); nodes=w['nodes']; graph={k:set(v['dependencies']) for k,v in nodes.items()}
assert all(d in nodes for ds in graph.values() for d in ds)
order=list(TopologicalSorter(graph).static_order()); assert len(order)==len(nodes)
print(f'Workflow: {len(nodes)} nodes, {sum(map(len,graph.values()))} hard dependency edges, acyclic.')
print('One topological order:',', '.join(order))
def ancestors(n):
    return set(graph[n]).union(*(ancestors(d) for d in graph[n])) if graph[n] else set()
assert 'B-close' not in ancestors('A11-confirm')
assert 'A11-confirm' not in ancestors('B11')
assert 'A12-lfm2' in ancestors('A12-lfm3')
assert 'A12-f2' in ancestors('A12-lfm2') and 'A12-f2' in ancestors('A12-lfm3')
assert 'A02-baseline' not in ancestors('A05')
assert 'B10' not in ancestors('A10') and 'B05' not in ancestors('B10')
# Optional inputs may be selected only before their destination freezes.
all_edges={k:set(v) for k,v in graph.items()}
for e in w['optional_inputs']:
    all_edges[e['destination']].add(e['source'])
assert len(list(TopologicalSorter(all_edges).static_order()))==len(nodes)
print('Independent conversion/map closure, freeze-before-audit, LFM2-first and optional map repair paths verified structurally.')
expected={'T0','T1','T2','T3','T4','T5a','T5b','T6','T7','T8', 'MAP-M0','MAP-M1','MAP-FIRST','MAP-GAUGE','MAP-M2','MAP-WIRING','MAP-M4','MAP-CLOSED','MAP-1BIT-{file}','MAP-LFM2','MAP-LFM3'} | {f'{p}{i}' for p in ['F','R'] for i in range(75,100,5)} | {f'MAP-L{i}-{s}' for i in range(28) for s in ['MLP','ATTN']}
actual={t for n in nodes.values() for t in n['trophy_candidates']}
assert actual==expected, (actual-expected,expected-actual)
print(f'Trophy predicate destinations: {len(actual)}, including 56 site-specific predicates and one dynamic file template.')
# A synthetic packer is a fixture, not the full proposed codec.
def pack(s, b):
    assert len(b)==128 and set(b)<={-1,1} and math.isfinite(s) and s>=0
    return struct.pack('<e',s)+bytes(sum((b[k+j]==1)<<j for j in range(8)) for k in range(0,128,8))
def unpack(a):
    assert len(a)==18
    s=struct.unpack('<e',a[:2])[0]
    return s,[1 if a[2+k//8]>>(k%8)&1 else -1 for k in range(128)]
for k in range(128):
    b=[-1]*128;b[k]=1
    a=pack(.125,b);assert len(a)==18 and unpack(a)==(.125,b)
print('Codec fixture: all 128 sign positions roundtrip, 18 bytes/group, 1.125 bits/weight. Not actual PrismML/runtime parity.')
# Legal coordinated repair synthetic group: H = [[2,-1.8],[-1.8,2]] direct sum I126.
def fit(a,b):
    s=(126-.1*(a+b))/(130-3.6*a*b)
    k=int.from_bytes(struct.pack('<e',s),'little')
    def err(t):
        x,y=t*a+.5,t*b+.5
        return 2*x*x+2*y*y-3.6*x*y+126*(t-1)**2
    return min(err(struct.unpack('<e',i.to_bytes(2,'little'))[0]) for i in range(k-1,k+2))
start=fit(1,1); singles=[fit(-1,1),fit(1,-1)]; pair=fit(-1,-1)
assert pair<start<min(singles)
print('Coordinated repair fixture: start %.9f single %.9f %.9f joint %.9f reduction %.6f%%'%(start,*singles,pair,100*(1-pair/start)))
# Single-site closure does not imply joint closure, mean removal does not imply zero removal.
f=lambda a,b: int(a or b)
assert f(1,1)==f(0,1)==f(1,0) and f(0,0)!=f(1,1)
residual=[2.,2.,2.]; mean=sum(residual)/len(residual)
assert sum((r-mean)**2 for r in residual)==0 and sum(r*r for r in residual)>0
print('Closure counterexamples: redundant paths survive individual removals but fail jointly; constant residual invisible to mean replacement but not zero deletion.')
# Widening detection bounds; no universal completeness claim.
alpha=.05; p0=.001; q=.8
n=math.ceil(math.log(alpha)/math.log1p(-p0*q))
assert (1-p0*q)**n<=alpha
print(f'Independent detection fixture: p={p0}, q={q}, alpha={alpha}, needs n={n}; at n=10000 p_upper={(1-alpha**(1/10000))/q:.8f}.')
# Sample size and raw mean vs retention distinction.
n90=math.ceil((1.96+1.282)**2*.1/.02**2);n80=math.ceil((1.96+.842)**2*.1/.02**2)
assert n90>n80
print(f'Reserve pilot approximation d=.1 delta=.02: n80={n80}, n90={n90}; clustering and strata still require adjustment.')
P=58.24;S=40.88
print(f'Historical illustration only: five retention points={.05*P:.4f} raw points; 99% threshold raw mean={.99*P:.4f}.')
print('PASS static/synthetic checks only. No empirical trophy evidence or model execution.')
