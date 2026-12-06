"""Recompute from transcribed published tables. No model operations."""
import math,csv
from pathlib import Path
from statistics import mean
from scipy.stats import spearmanr,kendalltau
D=Path(__file__).parent
# S177 Tables 4,7,10; GPQA,MMLU-Pro,IFEval,IFBench,Multi-IF,math,BFCLv4
qad={
'230M':[[25.05,20.23,71.79,38.64,38.13,28.54,19.94],[26.20,19.56,65.20,34.02,33.86,23.53,16.17],[24.95,20.14,68.72,37.48,36.59,26.17,19.93]],
'350M':[[29.41,20.98,77.10,39.21,45.31,28.28,21.64],[24.55,19.18,73.75,33.17,38.68,18.62,19.29],[29.31,21.04,75.76,36.97,43.17,25.93,20.51]],
'1.2B':[[36.26,43.50,86.45,43.12,60.72,12.67,24.04],[33.56,40.28,84.64,38.27,57.88,5.67,23.64],[32.44,42.01,86.36,43.07,59.92,11.93,23.88]]}
with (D/'qad_task_differences.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['model','task','BF16','PTQ_Q4_0','QAD_Q4_0','PTQ_minus_BF16','QAD_minus_BF16','QAD_minus_PTQ'])
 for model,(t,p,q) in qad.items():
  print(model, 'means',*[round(mean(a),4) for a in [t,p,q]], 'retention',100*mean(q)/mean(t),'gap recovered',100*(mean(q)-mean(p))/(mean(t)-mean(p)))
  for task,a,b,c in zip(['GPQA','MMLU-Pro','IFEval','IFBench','Multi-IF','AIME25' if model=='1.2B' else 'GSM8K','BFCLv4'],t,p,q):w.writerow([model,task,a,b,c,round(b-a,2),round(c-a,2),round(c-b,2)])
score=[32.46,25.20,28.30,36.10]
for k,v in {'teacher_KL':[.870,1.276,1.050,.506],'own_KL':[.870,.721,.619,.621],'weight_error_relative':[0,-.01,3.31,4.25]}.items():print('QAD Table 2', k, 'Spearman',spearmanr(v,score).statistic,'Kendall',kendalltau(v,score).statistic)
# PLAN.md lines 453-461: transcription, not reproduced evaluation
x=[0,4096,12800,38400,76800,153600,230400]
a=[[2.54,2.54,2.17,1.94,1.87,1.74,1.69],[27.7,24,29.6,34.1,35.1,37.5,38.3],[14.4,13.8,15.3,18.1,18.9,19.7,20.8]]
b=[[2.75,2.38,2.11,1.81,1.70,1.61,1.56],[31.5,30.9,33.6,36.4,37.9,39,40.3],[16.2,16.4,17,19,19.5,20.7,22]]
with (D/'plan_2L_transcribed.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['arm','tokens','KL','agreement','accuracy'])
 for k,v in [('binary_matrices',a),('embedding_untouched',b)]:
  w.writerows([k,*r] for r in zip(x,*v));print(k,'KL rank',spearmanr(v[0],v[2]).statistic,'agree rank',spearmanr(v[1],v[2]).statistic)
print('pooled',spearmanr(a[0]+b[0],a[2]+b[2]).statistic,spearmanr(a[1]+b[1],a[2]+b[2]).statistic)
for delta in [.05,.05*.5824]:print('paired n for 90% power, d=.2, delta=',delta, math.ceil((1.959964+1.281552)**2*(.2-delta**2)/delta**2))
print('95% CI +- .02 paired n',math.ceil(1.959964**2*.2/.02**2))
print('QAD cross format gain retained',.47/2.24,1.22/1.91)
print('LFM3 QAD retention',80.4/81.8,'PTQ',77.9/81.8,'gap',2.5/3.9)
print('S71 ratios',.45883/.01773,1.25735/.03015)
print('Flint approx physical bpw',8*8.96/32)
print('SMD rounding energy relative improvement',1-.022/.366)
