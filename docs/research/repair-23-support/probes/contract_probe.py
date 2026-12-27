import sys, importlib.util
from pathlib import Path
p=Path(sys.argv[1]).resolve()/ 'docs'/'plans'/'workflow.py'
spec=importlib.util.spec_from_file_location('workflow',p);w=importlib.util.module_from_spec(spec);sys.modules[spec.name]=w;spec.loader.exec_module(w)
print('first',len(w.simulate()))
for name,tamper in [('contract.sha256',lambda b:b'0'*64+b[64:]),('contract.py',lambda b:b+b'\n')]:
 f=p.with_name(name); old=f.read_bytes()
 try:
  f.write_bytes(tamper(old)); print(name,'fresh errors',w.register_record_errors())
  try: print(name,'warm schedule',len(w.simulate()))
  except w.PlanningRefusal as e: print(name,'refusal',e.code,e.detail)
 finally:f.write_bytes(old)
