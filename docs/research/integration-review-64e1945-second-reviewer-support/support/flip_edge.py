"""Negative-scale example at exactly 128 weights, synthetic only."""
import numpy as np
w=np.zeros(128);w[:2]=(1,2);s=np.ones(128);s[1]=-1
h=np.eye(128)
r=s@h@w;d=s@h@s
def err(a):return .5*((w-a*s)@h@(w-a*s))
print('r',r,'d',d,'unconstrained scale',r/d,'legal continuous scale',max(0,r/d))
print('unconstrained error',err(r/d),'legal error',err(max(0,r/d)))
assert r/d<0 and err(r/d)<err(0)
