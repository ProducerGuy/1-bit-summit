#!/usr/bin/env python3
"""Static tiny nonzero eigenvalue counterexample to exact scale refit."""
import sys,pathlib,numpy as np
p=pathlib.Path(sys.argv[1])/'scripts/flip_price_check.py'
ns={};exec(p.read_text().split('\nfails = 0',1)[0],ns)
M=1e12; s=np.ones(2); w=s*32768.; eps=np.spacing(M)
H=np.array([[M+eps,-M],[-M,M+eps]])
c,e,star=ns['legal_scale'](w,s,H)
true_c=32768.;v=w-true_c*s;true_e=.5*v@H@v
print('H eig',np.linalg.eigvalsh(H),'d',s@H@s, 'r',s@H@w, 'returned',c,e,star, 'known legal',true_c,true_e)
print('null classified',ns['null'](s@H@s,s,H))
assert c==0 and e>0 and true_e==0
