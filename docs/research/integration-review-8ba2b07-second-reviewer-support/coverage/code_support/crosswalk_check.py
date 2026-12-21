"""Verify every generated crosswalk row reconstructed from human-reviewed compact records."""
import sys,runpy
from pathlib import Path
sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
p=here.parent.parent/'1-bit-summit-8ba2b07/docs/plans'
c=runpy.run_path(str(here/'compact.py'),run_name='review_projection')
w=runpy.run_path(str(p/'workflow.py'),run_name='review_renderer')
from collections import defaultdict
import json
rebuilt=defaultdict(dict)
for line in (here/'catalogue_extra.jsonl').read_text().splitlines():
    tbl,k,v=json.loads(line)
    rebuilt[tbl][c['tuplify'](k)]=c['tuplify'](v)
rebuilt['SIGNATURES']=c['sig2']
rebuilt['INTERFACES']=c['if2']
rebuilt['RELEASES']={}
for line in (here/'contract_extra.jsonl').read_text().splitlines():
    tbl,k,v=json.loads(line)
    if tbl=='DECLASSIFY':
        rebuilt['RELEASES'][k]=(v['port'],tuple(v['from']),tuple(v['to']))
assert dict(rebuilt)==w['CAT']
result=w['render_crosswalk'](dict(rebuilt)).encode()
assert result==(p/'crosswalk.md').read_bytes()
print('Canonical crosswalk, exact complete bytes from compact-reviewed tables plus raw-read renderer and profile constants:',len(result),'bytes,',result.count(b'\n'),'lines.')
