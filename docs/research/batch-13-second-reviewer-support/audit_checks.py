import csv, math, struct, itertools, pathlib, statistics
P=pathlib.Path(__file__).parent
# Independent scalar Q1_0 reference for the observed wire layout; no model loaded.
def pack(w):
    if len(w)!=128 or not all(math.isfinite(x) for x in w): raise ValueError('invalid group')
    d=sum(map(abs,w))/128
    signs=bytearray(16)
    for i,x in enumerate(w): signs[i//8]|=(x>=0)<<(i%8)
    return struct.pack('<e',d)+signs
def unpack(b):
    if len(b)!=18: raise ValueError('invalid payload')
    d=struct.unpack('<e',b[:2])[0]
    return [d*(1 if b[2+i//8]>>(i%8)&1 else -1) for i in range(128)]
w=[1.,-1.]*64
assert pack(w).hex()=='003c'+'55'*16 and unpack(pack(w))==w
assert pack([0.]*128).hex()=='0000'+'ff'*16
print('Q1_0 fixture',pack(w).hex(), 'bytes',len(pack(w)))
print('g128 bpw',18*8/128,'g64 bpw',10*8/64)
print('rollout cap fraction',10974/76800,'minimum cap-token share',10974*8192/264338320)
print('SD-SA from scratch tokens',26*20*1024*2000,'CPT example',8*8*1024*100)
for q in [.49,.7]:
    kl=.5*math.log(.5/q)+.5*math.log(.5/(1-q))
    print('ranking counterexample',q,kl)
# Prior transcription, not a freshly downloaded author dataset. Pairwise concordance
# counts lower KLD vs higher downstream composite; ties are reported, excluded.
rows=list(csv.DictReader((P/'s191_prior_transcription.csv').open()))
for cohort in sorted(set(r['cohort'] for r in rows)):
    a=[r for r in rows if r['cohort']==cohort]
    for zone in ['all','silent']:
        b=[r for r in a if zone=='all' or r['zone']=='silent']
        c=d=t=0
        for x,y in itertools.combinations(b,2):
            z=(float(y['KLD'])-float(x['KLD']))*(float(x['composite'])-float(y['composite']))
            c+=z>0; d+=z<0; t+=z==0
        sel=min(b,key=lambda r:float(r['KLD']))
        regret=max(float(r['composite']) for r in b)-float(sel['composite'])
        print(cohort,zone,'n',len(b),'concordant',c,'discordant',d,'ties',t,'agreement',c/(c+d),'regret',round(regret,6))
