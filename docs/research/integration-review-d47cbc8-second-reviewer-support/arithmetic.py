"""Recompute archival values and synthetic witnesses; no model execution."""
import json,math,sys,pathlib,statistics
r=pathlib.Path(sys.argv[1])
def zero(name):return next(x for x in json.loads((r/'results/smollm2'/name).read_text()) if x['step']==0)
a,b=zero('main_comp.json'),zero('c96_all.json')
print('raw zero step:',a['step'],b['step'],'seed',a['seed'],b['seed'])
print('body only',100*a['acc'],'all binary',100*b['acc'],'delta',100*(a['acc']-b['acc']), 'one decimal',round(100*(a['acc']-b['acc']),1))
print('KL:',a['kl'],b['kl'],'top agreement:',a['agree'],b['agree'])
print('transfer n equiv/noninferior:',[math.ceil(2*z*z*(1.56*4)**2/25) for z in [3.29,1.645+1.282]])
print('90% T4 SE two/one sided',1.4/(1.96+1.282),1.4/(1.645+1.282))
print('T8 90% one-sided SE:',.01*58.24/(1.645+1.282))
print('Historical retention/step sum/BFCL gap',100*40.88/58.24,.05*582.4,67.4-34.9)
for p,q,m,s in [(0.003,1,1,1),(.003,.5,1,1),(.003,.5,10000,1),(.001,.8,1,1),(.001,.8,1,10),(.001,.8,1,20),(.001,.8,10000,1)]:
 print('widening',p,q,m,s,math.ceil(math.log(.05/(m*s))/math.log1p(-p*q)))
# Same-score student pair can have more discordance than parent/RTN.
parent=[1]*6+[0]*4
rtn=[1]*2+[0]*8
a=[1]*5+[0]*5
b=[0]*5+[1]*5
d=lambda x,y:sum(i!=j for i,j in zip(x,y))/len(x)
print('pilot discordance',d(parent,rtn),'close candidate scores',sum(a)/10,sum(b)/10,'discordance',d(a,b))
print('paired N for .02 delta',math.ceil(10.5*d(parent,rtn)/.02**2),math.ceil(10.5*d(a,b)/.02**2))
# S4 conditional rank is not a cause. Losses are contextual, tail changes with per-row sum.
# Two distributions agreeing strictly on top-1 but with dramatically different margins.
# Temperature scaling after adding a bias does not change ranking.
logits=[3.2,2.8,-1.2,0.1]; bias=[-.7,.2,0,0]
print('S4 temperature invariance',[(t,max(range(4), key=lambda i:(logits[i]+bias[i])/t)) for t in (.1,1,100)])
# Example: H fixed samples can be overfit despite unbiased ex ante estimate.
print('fixed cache CE example: true p=(.5,.5); q=(.99,.01); empirical when sampled token 0:',-math.log(.99),'full',-.5*math.log(.99)-.5*math.log(.01))
# Qwen weight arithmetic from declared dimensions
d0=2048; L=28; ff=6144; emb=151936*d0
mlp=L*3*d0*ff; att=L*d0*(2*2048+2*1024); gain=L*(2*d0+2*128)+d0
print('Qwen matrix body',mlp,att,mlp+att,'MLP fraction',mlp/(mlp+att),'gains',gain,'effective',mlp+att+gain+emb,'stored',mlp+att+gain+2*emb)
print('Qwen strict payload bytes', (mlp+att+gain+emb)*9//64,'group count',(mlp+att+gain+emb)//128)
print('pairs in sign search',math.comb(128,2))
# "exact algebraic symmetry" for RMSNorm scaling at epsilon > 0.
x=1.; eps=1e-6; c=.001
print('finite epsilon RMS scaling:',x/math.sqrt(x*x+eps),c*x/math.sqrt(c*c*x*x+eps))
# QUAL's newly imposed parent guardrail changes an early qualification target substantially.
p=58.24
print("parent guardrail implied point-retention lower boundary at historical mean",100*(p-3)/p)
parent=[60.]*10; floor=[10.]*10; candidate=[45.]*10
print("QUAL example retention",100*sum(candidate)/sum(parent),"anchor differences",candidate[0]-floor[0],"parent differences",candidate[0]-parent[0])
# A correct finite-domain detection probability does not certify universal completeness.
for x in (56,32,48):
    print("joint 90% Bonferroni per-test power required",x,1-.1/x)
