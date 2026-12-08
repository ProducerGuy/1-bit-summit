"""Independent arithmetic checks for Batch14. No model code or inference."""
import math
import numpy as np
from scipy.integrate import quad
for H in [0.25,1,4]:
 for gp in [.1,1.,10.]:
  ga=.01;gs=100.;sig2=.7
  f=lambda g:sig2/(H**2*gs)/(1+(g/gp)**2)
  E0=quad(f,-ga,ga,epsabs=1e-20)[0]
  E1=quad(lambda g:f(g)*(g/gs)**2,-ga,ga,epsabs=1e-24)[0]
  r=ga/gp;pred=(gp/gs)**2*(r/math.atan(r)-1)
  assert math.isclose(E1/E0,pred,rel_tol=1e-8)
  print('H',H,'pole',gp,'integral ratio',E1/E0,'formula',pred)
p=np.array([.51,.49]);a=np.array([.49,.51]);b=np.array([.90,.10])
print('KL counterexample',sum(p*np.log(p/a)),sum(p*np.log(p/b)))
assert sum(p*np.log(p/a))<sum(p*np.log(p/b)) and a.argmax()==1 and b.argmax()==0
print('vocab elements',151936*2048,'bytes',2*151936*2048,'index implied',2*(1720574976+151936*2048))
print('rollout mean completion',264338320/76800,'cap percentage',10974/76800*100)
for gap in [.02,.01,.005]:print('gap',gap,'80% power', [math.ceil(7.849*d/gap**2) for d in [.1,.25,.5]],'90% power d=.25',math.ceil(10.507*.25/gap**2))
print('fixed 20 candidate Hoeffding N',math.ceil(math.log(800)/(2*.005**2)))
