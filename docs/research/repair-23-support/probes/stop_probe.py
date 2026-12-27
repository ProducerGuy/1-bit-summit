import sys,importlib.util
from pathlib import Path
p=Path(sys.argv[1]).resolve()/'docs/plans/workflow.py';s=importlib.util.spec_from_file_location('w',p);w=importlib.util.module_from_spec(s);sys.modules[s.name]=w;s.loader.exec_module(w)
for f in w.FAMS:
 sch=w.simulate(terminal_first={'DISP.'+f:'owner_stop'})
 order=w.topo(w.N);d=order.index('DISP.'+f)
 print(f,'disposition',sch.get('DISP.'+f),'receipt',sch.get('RECEIPT.'+f))
 print('primary tasks topologically after stop',[(k,sch[k],order.index(k)) for k in w.primary_task_families(w.N) if w.primary_task_families(w.N)[k]==f and k in sch and order.index(k)>d]); print('stop index',d)
