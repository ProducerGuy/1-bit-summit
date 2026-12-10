#!/usr/bin/env python3
"""Plan-review arithmetic and static dependency checks only. No model execution.
Usage: python3 checks.py /path/to/1-bit-summit-1629d1a.zip
"""
import sys, zipfile, hashlib, json, math, struct, pathlib, re
from statistics import NormalDist
from graphlib import TopologicalSorter, CycleError
z=NormalDist().inv_cdf
root='1-bit-summit-1629d1a/'
commit='1629d1a593161762ef58b2db1d8dfae08a4858fb'
files=['docs/plans/shared-rules.md','docs/plans/conversion-track.md','docs/plans/map-track.md','PLAN.md','docs/ruler-spec.md','docs/trials.md','docs/ranked-work.md','docs/research-queue.md','docs/ideas.md','docs/research/rulings-1-comparison.md','docs/research/rulings-2-comparison.md','docs/research/batch-15-comparison.md']
with zipfile.ZipFile(sys.argv[1]) as a:
    assert a.testzip() is None
    assert a.comment.decode().strip()==commit
    records={}
    for name in files:
        raw=a.read(root+name)
        records[name]={'bytes':len(raw),'lines':len(raw.splitlines()),'sha256':hashlib.sha256(raw).hexdigest()}
    manifest={'archive_comment':commit,'archive_sha256':hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest(),'files':records,'note':'Archive provenance and file identity, not a Git object attestation or reading-completion certificate.'}
    pathlib.Path(__file__).with_name('source_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    a_steps=re.findall(r'^#### (A\d+\.\d+)\b',a.read(root+files[1]).decode(),re.M)+['A5','A6']
    b_steps=re.findall(r'^#### (B\d+)\b',a.read(root+files[2]).decode(),re.M)
    print('Step inventory:',len(a_steps),a_steps,len(b_steps),b_steps)
print('Archive integrity and identifier: PASS')
for power in (.8,.9):
    for delta in (.02,.01):
        n=(z(.975)+z(power))**2*.10/delta**2
        print(f'Paired independent binary design: power={power} delta={delta} d=.10 n={n:.3f}, ceil={math.ceil(n)}')
for s in (2,4,6):
    n=2*(3.29*1.56*s)**2/25
    ni=2*((z(.95)+z(.9))*1.56*s)**2/25
    print(f'Independent-family normal design s={s}: symmetric equivalence={max(5,math.ceil(n))}; one-sided NI={max(5,math.ceil(ni))}')
print('Five-point confirmation true gain 7: SE ceiling',2/(z(.95)+z(.9)))
P=58.24
print('Illustrative parent',P,'5 retention pp raw',.05*P,'T4 retention margin',100*1.4/P,'T8 raw threshold',.99*P,'T8 SE ceiling at parity',.01*P/(z(.95)+z(.9)))
for n in (5,20,100):
    # known variance, one independent replicate vs original mean CI
    print('Replication into original known-sigma CI, n=',n,'probability',2*NormalDist().cdf(z(.975)/math.sqrt(n+1))-1)
for n in (1000,10000):
    print('Single undiscovered role, perfect detection, n=',n,'prevalence bound',1-.05**(1/n))
for p,q,m in ((.003,1,1),(.003,.5,1),(.003,.5,10000)):
    print('Widening p,q,m=',p,q,m,'n for union bound',math.ceil(math.log(.05/m)/math.log1p(-p*q)))
# Exact group layout and expected parameter arithmetic.
N=1720574976
print('Qwen expected tied count',N,'stored duplicate',151936*2048,'stored total',N+151936*2048,'payload',N//128*18)
assert N%128==0
bits=bytes([0x55]*16); payload=struct.pack('<e',1)+bits
assert payload.hex()=='003c'+'55'*16
assert len(payload)==18
print('Alternating canonical payload',payload.hex())
print('B2 original pilot sequences',14*5*128,'max tokens',14*5*128*512)
# Counterexamples independent of any language model.
residual=[100.0]*4
assert all(v==sum(residual)/len(residual) for v in residual)
print('Mean residual removal unchanged for constant 100; zero removal alters output by 100 if output reads it.')
f=lambda a,b:a+b-a*b
assert f(1,1)==f(0,1)==f(1,0)==1 and f(0,0)==0
print('Joint ablation counterexample: OR individual effects 0, joint effect -1.')
def kl(p,q):return sum(a*math.log(a/b) for a,b in zip(p,q))
p=[.5001,.4999]; q=[.4999,.5001]
print('Near-tie KL with flipped argmax',kl(p,q))
p=[.6,.3,.1];q=[.6,.1,.3]
print('Tail KL example full',kl(p,q),'top+tail',kl([.6,.4],[.6,.4]))
# Scale minimization with shared signs, weighted quadratic.
h1,h2,u,v=2.,3.,.25,.75
s=(h1*u+h2*v)/(h1+h2)
actual=h1*(s-u)**2+h2*(s-v)**2
expected=h1*h2/(h1+h2)*(u-v)**2
assert abs(actual-expected)<1e-12
print('Weighted tied scale',s,'minimum cost',actual)
# Possible sequential-order cycle. This is a conditional interpretation, not a claim
# that every scheduler must adopt these edges.
old={'B10':{'X5'},'B11':{'B10'},'B12':{'B11'},'A4.6':{'B12'},'X5':{'A4.6'}}
try:
    list(TopologicalSorter(old).static_order())
    raise AssertionError('expected cycle')
except CycleError as e:print('Potential original sequence cycle',e.args[1])
new={'P0':set(),'B1':{'P0'},'S2a':{'B1'},'A1.2':{'P0'},'B2':{'B1'},'B3':{'B2'},'F0':{'S2a','A1.2','B3'},'T0':{'F0'},'T2':{'F0'},'Vpilot':{'B3','F0'},'S4':{'F0','B3'},'X2released':{'S2a'},'B4p':{'B3'},'B4d':{'B4p','X2released','T2'},'A4.3a':{'F0','Vpilot'},'A4.2':{'A4.3a','T2'},'F1':{'A4.2','Vpilot','S4'},'A4.4':{'F1'},'B5':{'B4p'},'B6':{'B5'},'B7':{'B5'},'B8subset':{'B6','B7'},'B12':{'B8subset'},'A4.6':{'A4.4','B12'},'X5plain':{'A4.4'},'X5enhanced':{'A4.6'},'B8all':{'B8subset'},'B9a':{'B8all'},'B10':{'B9a','X5plain'},'B9b':{'B9a','B10'},'B11released':{'B4d','B6','B8subset'},'B13a':{'P0'},'F2plain':{'X5plain','B13a'},'F2enhanced':{'X5enhanced','B13a'},'LFM2':{'F2plain'},'LFM3':{'LFM2','F2plain'},'B13b':{'B13a','F2plain'},'A6':{'X5plain'}}
order=list(TopologicalSorter(new).static_order())
assert len(order)==len(new)
print('Proposed gate DAG acyclic:',len(order),'nodes; topological example:',', '.join(order))
