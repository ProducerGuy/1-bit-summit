"""K2P arXiv:2609.38898v1 Table B11: 96 parent-revision comparisons.
Not quantization. Search agreement change and independent test accuracy change, in pp.
Every four consecutive pairs belong to one construction archive. No model inference.
"""
import pathlib,csv,numpy as np
P=pathlib.Path(__file__).parent
# Archive groups in published order, three seeds per setting. Columns search delta, test delta.
a=[
[(5,12.75),(3.75,3.92),(6.25,-2.16),(-2.5,0)],
[(-1.25,3.53),(15,16.27),(-2.5,-.59),(-1.25,2.55)],
[(-17.5,-9.02),(-3.75,-2.75),(6.25,14.51),(6.25,-4.31)],
[(0,2.55),(-21.25,-12.75),(1.25,3.33),(0,-.39)],
[(-3.75,-.59),(-6.25,-.2),(-6.25,-1.96),(-6.25,-1.18)],
[(-16.25,-8.82),(-2.5,.98),(-8.75,.39),(-35,-37.65)],
[(7.5,19.7),(-1.25,-12),(3.75,.8),(-2.5,3.7)],
[(-11.25,1.3),(0,12.8),(-20,-7.1),(18.75,23)],
[(-3.75,1.4),(5,16.5),(-8.75,-12.8),(16.25,7.2)],
[(-2.5,-1.2),(-6.25,-2.5),(0,-2),(-1.25,-1.2)],
[(-2.5,2.1),(-3.75,-3.1),(-5,-1.5),(-3.75,-3)],
[(0,-.5),(5,3),(-3.75,-1.3),(-12.5,-11.8)],
[(-48.75,-40.2),(-47.5,-41.5),(-50,-43.5),(-42.5,-35.9)],
[(-27.5,-27.3),(-30,-28.6),(-33.75,-23.3),(-28.75,-30.7)],
[(8.75,11.1),(-15,-13.1),(13.75,2.2),(-11.25,-7.7)],
[(27.5,26.5),(-1.25,-.4),(-13.75,-11),(2.5,2.1)],
[(-7.5,4.4),(16.25,23.9),(6.25,6.9),(-3.75,-.8)],
[(30,33.1),(2.5,.4),(-1.25,1.2),(1.25,1.5)],
[(-3.75,-1.79),(-11.25,-9.31),(-12.5,-7.27),(2.5,-3.06)],
[(-6.25,5.36),(-6.25,1.02),(-20,-7.27),(-31.25,-15.82)],
[(-1.25,-4.59),(-1.25,-2.81),(3.75,-1.4),(-11.25,.64)],
[(-1.25,-2.17),(2.5,-.51),(-1.25,-.38),(-2.5,-.13)],
[(-2.5,0),(0,3.83),(1.25,2.55),(-1.25,-1.53)],
[(-1.25,-3.06),(-5,-2.81),(1.25,-1.02),(-3.75,.13)]]
x=np.array(a);assert x.shape==(24,4,2)
with (P/'k2p_B11_transcription.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['setting','seed','revision','search_agreement_delta_pp','test_accuracy_delta_pp']);
 for i,g in enumerate(a):
  for j,(s,t) in enumerate(g):w.writerow([['Tracking/Q','Tracking/M','Colored/Q','Colored/M','TabMWP/Q','TabMWP/M','QuaRTz/Q','QuaRTz/M'][i//3],[0,20260715,20260609][i%3],j+1,s,t])
# Compare realized decision: only positive search gains accept; ties keep parent.
assert ((x[:,:,0]>0)&(x[:,:,1]>0)).sum()==21
assert ((x[:,:,0]>0)&(x[:,:,1]<0)).sum()==6
rng=np.random.default_rng(14)
for threshold in [2,4,100]:
 s=x[:,:,0];t=x[:,:,1];mask=(abs(t)<=threshold)&(t!=0)
 # realized policy: tie at proxy means keep parent. Directional metric treats tie as half.
 signwin=np.where(s==0,.5,(s*t>0).astype(float))*mask
 regret=np.where(s>0,np.maximum(-t,0),np.maximum(t,0))*mask
 # cluster bootstrap archives. Conditional, descriptive, archive sampling heuristic.
 m=mask.sum(1);v=signwin.sum(1);l=regret.sum(1);ix=rng.integers(0,24,(10000,24));den=m[ix].sum(1);good=den>0
 boot=v[ix].sum(1)[good]/den[good]
 print(threshold,'n',int(mask.sum()),'proxy ties',int(((s==0)&mask).sum()),'agreement',v.sum()/m.sum(),'CI',np.quantile(boot,[.025,.975]),'mean_decision_regret_pp',l.sum()/m.sum())
# B8 actual archive-best minus reserved-selected scores, 24 runs.
r=[2.16,2.55,0,3.33,0,1.96,0,0,0,1.2,2.7,1.7,0,0,0,0,.8,1.5,3.06,2.93,0,0,2.04,0]
print('B8 reserved selection regret mean',np.mean(r),'max',max(r),'zero',r.count(0),'n',len(r))
