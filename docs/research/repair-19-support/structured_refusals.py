"""Schema/declaration refusal evidence, without loading a model.
The positive control validates and reaches T1; each negative compares the
named direct refusal with an actual isolated CLI rejection, no traceback
and no rewritten JSON. Names are case-specific. This does not retrofit the
historic suite's prose/fragment assertions.
"""
import pathlib, tempfile, shutil, runpy, subprocess, sys, json
root = pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parents[3]
plans=root/'docs/plans'
guard='if __name__ == "__main__":'
cases=[
 ("S12-recur-shape","RECURSIVE=None","SCHEMA","RECURSIVE"),
 ("FR318-recipe-rule-shape","OP_RULES['pack']=None","SCHEMA","OP_RULES"),
 ("S31-unknown-contract-node","CT['DEPS']['ghost']=[]","SCHEMA","ghost"),
 ("FR306-real-generation","N['T1']['deps']=[d for d in N['T1']['deps'] if d['on']!='A1.2c']; CT.update(derive(N,DECL,CT))","DECLARATION","T1"),
 ("FR314-family-layout","N['A5.lfm2.conv']['deps']=[d for d in N['A5.lfm2.conv']['deps'] if d['on']!='A5.lfm2.layout']; CT.update(derive(N,DECL,CT))","DECLARATION","A5.lfm2.layout"),
 ("FR317-parent-floor","N['B11.qwen']['deps']=[d for d in N['B11.qwen']['deps'] if d['on']!='B3']; CT.update(derive(N,DECL,CT))","DECLARATION","B3"),
]
# Isolated, pristine positive (the full CLI baseline is separately recorded).
scope=runpy.run_path(str(plans/'workflow.py'))['simulate'].__globals__
assert not scope["full_check"](scope["N"],scope["DECL"])
assert scope["simulate"]().get("T1")=="PASS"
print(json.dumps({"positive_control":"static and T1 reachable","result":"PASS"}),flush=True)
for name,mutation,stage,target in cases:
  with tempfile.TemporaryDirectory() as td:
    dst=pathlib.Path(td)/'plans';shutil.copytree(plans,dst,ignore=shutil.ignore_patterns('__pycache__'))
    src=dst/'workflow.py';orig=(dst/'workflow.json').read_bytes()
    ns=runpy.run_path(str(src))['simulate'].__globals__
    exec(mutation,ns)
    try:
      ns['simulate']()
      assert False,(name,'no direct refusal')
    except ns['PlanningRefusal'] as e:
      code,detail=e.code,e.detail
    assert code==stage and target in detail,(name,code,detail)
    text=src.read_text();assert text.count(guard)==1
    src.write_text(text.replace(guard,mutation+'\n\n'+guard))
    r=subprocess.run([sys.executable,'-I','-B',str(src)],capture_output=True,text=True,cwd=dst)
    cli=next((x for x in r.stdout.splitlines() if x.startswith('FAIL Static')),'')
    assert r.returncode==1 and target in cli and 'Traceback' not in r.stderr,(name,r.returncode,cli,r.stderr)
    assert 'Refusal code: ' + stage in r.stdout
    assert '1 checks, 0 passed.' in r.stdout and (dst/'workflow.json').read_bytes()==orig
    print(json.dumps(dict(case=name,stage=stage,reason=detail,target=target,cli_exit=r.returncode,
                          named_static_failure=True,no_output=True,no_traceback=True)),flush=True)
# Verify operand classification uses the supplied declaration copy, not global DECL.
from copy import deepcopy
d=deepcopy(scope["DECL"]);d['B11.qwen']['floor']='B3.parity'
assert scope['operand_role']('B11.qwen','B3.parity',d)=='atlas or floor'
print(json.dumps({"case":"copy-local operand floor","result":"PASS"}),flush=True)
