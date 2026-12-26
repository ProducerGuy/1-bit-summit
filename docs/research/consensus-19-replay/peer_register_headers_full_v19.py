"""Exact mandatory-register schema attack after exhaustive sweep.
All 23 original header-related removal jobs (three rows, three emptied rows,
17 individual columns), plus every column replacement, duplication, wrong
row/outer container, extra filename. All direct checks warm the cache, reject
by SCHEMA, and restore/validate the same original table object. Representative
actual CLI checks plus every removal run in isolated full plans copies.
"""
import hashlib,runpy,sys,subprocess,tempfile,shutil
from pathlib import Path
p=Path(sys.argv[1])/'workflow.py'; w=runpy.run_path(str(p))['simulate'].__globals__
print('workflow SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
assert not w['full_check'](w['N'],w['DECL'],w['CT'],None)
assert w['simulate']().get('T1')=='PASS'
headers=w['REGISTER_HEADERS']; entries=list(headers.items()); base=w['graph_identity'](w['N'],w['CT']); failures=0
cases=[]
for k,h in entries:
    cases.append((f'missing {k}',f'REGISTER_HEADERS.pop({k!r})',True,True))
    cases.append((f'empty header {k}',f'REGISTER_HEADERS[{k!r}]=()',True,True))
    for i,col in enumerate(h):
        cases.append((f'remove {k} column {i} {col}',f'REGISTER_HEADERS[{k!r}]={h[:i]+h[i+1:]!r}',True,True))
        cases.append((f'change {k} column {i} {col}',f'REGISTER_HEADERS[{k!r}]={h[:i]+("NO_COLUMN",)+h[i+1:]!r}',False,False))
    for label,val in [('duplicate',h+(h[0],)),('reordered',tuple(reversed(h))),('list',list(h)),('malformed column',(None,)+h[1:]),('not header',None)]:
        cases.append((f'{label} {k}',f'REGISTER_HEADERS[{k!r}]={val!r}',False,label in ('duplicate','list')))
cases.extend([('extra filename',"REGISTER_HEADERS['unregistered.tsv']=('x',)",False,True),
              ('integer filename',"REGISTER_HEADERS[9]=('x',)",False,True),
              ('outer list','REGISTER_HEADERS=list(REGISTER_HEADERS.items())',False,True),
              ('outer None','REGISTER_HEADERS=None',False,True),
              ('outer proxy','REGISTER_HEADERS=MappingProxyType(REGISTER_HEADERS)',False,True)])
assert sum(c[2] for c in cases)==23
src=p.read_text(); guard='if __name__ == "__main__":';assert src.count(guard)==1
cli_n=0
for label,edit,orig_case,cli in cases:
    try:
        exec(edit,w)
        errors=w['full_check'](w['N'],w['DECL'],w['CT'],None)
        try: changed=w['graph_identity'](w['N'],w['CT'])!=base
        except Exception:changed=True # malformed shape cannot reuse an identity; public simulate must reject below
        try:w['simulate']();code='ACCEPTED';detail='no refusal'
        except w['PlanningRefusal'] as e:code=e.code;detail=str(e)
        except Exception as e:code=type(e).__name__;detail=str(e)
        ok=changed and bool(errors) and all(not e.startswith('EXCEPTION') for e in errors) and any(e.startswith('schema:') and 'REGISTER_HEADERS' in e for e in errors) and code=='SCHEMA' and 'REGISTER_HEADERS' in detail
        print('PASS' if ok else 'FAIL','direct',label,code,flush=True);failures+=not ok
    finally:
        w['REGISTER_HEADERS']=headers;headers.clear();headers.update(entries)
    assert w['REGISTER_HEADERS'] is headers and list(headers.items())==entries
    assert w['graph_identity'](w['N'],w['CT'])==base
    assert not w['full_check'](w['N'],w['DECL'],w['CT'],None)
    assert w['simulate']().get('T1')=='PASS'
    if cli:
        cli_n+=1
        with tempfile.TemporaryDirectory() as td:
            dst=Path(td)/'plans';shutil.copytree(p.parent,dst,ignore=shutil.ignore_patterns('__pycache__'))
            q=dst/'workflow.py';q.write_text(src.replace(guard,edit+'\n\n'+guard))
            manifest=dst/'workflow.json'; before=manifest.read_bytes()
            r=subprocess.run([sys.executable,'-I','-B',str(q)],capture_output=True,text=True,cwd=dst)
            ok=(r.returncode==1 and 'Traceback' not in r.stderr and 'FAIL Static:' in r.stdout and 'REGISTER_HEADERS' in r.stdout and 'Refusal code: SCHEMA' in r.stdout and '1 checks, 0 passed.' in r.stdout and manifest.read_bytes()==before)
            print('PASS' if ok else 'FAIL','CLI',label,'exit',r.returncode,'unchanged output',manifest.read_bytes()==before,flush=True);failures+=not ok
print('Direct cases',len(cases),'including all',sum(c[2] for c in cases),'original header row jobs; CLI cases',cli_n,'failures',failures,flush=True)
sys.exit(bool(failures))
