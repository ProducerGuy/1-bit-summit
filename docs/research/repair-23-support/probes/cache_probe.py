import sys, importlib.util
from pathlib import Path
p=Path(sys.argv[1]).resolve()/ 'docs'/'plans'/'workflow.py'
spec=importlib.util.spec_from_file_location('workflow',p)
w=importlib.util.module_from_spec(spec);sys.modules[spec.name]=w;spec.loader.exec_module(w)
print('baseline schedule',len(w.simulate()),flush=True)
f=p.with_name('research-amendments.json'); orig=f.read_bytes()
try:
 f.write_bytes(orig+b'\n')
 print('fresh exact check',w.register_record_errors(),flush=True)
 try: print('warm schedule',len(w.simulate()),flush=True)
 except w.PlanningRefusal as e: print('warm refusal',e.code,e.detail,flush=True)
finally:f.write_bytes(orig)
