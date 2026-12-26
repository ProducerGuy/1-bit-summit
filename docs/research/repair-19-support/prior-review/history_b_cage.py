#!/usr/bin/env python3
"""Static adversarial check of the repaired cage certificate."""
import sys,pathlib,numpy as np
p=pathlib.Path(sys.argv[1])/'scripts/cage_projection_check.py'
scope={};exec(p.read_text().split('\nfails = 0',1)[0],scope)
y=np.array([np.nextafter(0.,1.)]);c=1.;r2=1e-20
w=scope['project'](y,c,r2);wrong=-w
print('y',y,'nearest projected point',w,'wrong sign',wrong,'product',wrong*y)
try:
 scope['certify'](wrong,y,c,r2)
except RuntimeError as e:
 print('wrong sign correctly refused',e);sys.exit(1)
print('BUG: certificate accepts wrong sign on nonzero coordinate (sign product underflows to -0.0)')
assert y[0]>0 and wrong[0]<0 and w[0]>0 and wrong[0] != w[0]
