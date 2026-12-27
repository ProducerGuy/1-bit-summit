"""Repair23 static/synthetic red-green witness, exact snapshots supplied by caller.

No model jobs. File mutations occur on temporary copies only. The cache
witness tests one process across real filesystem changes and restorations.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from copy import deepcopy
from tempfile import TemporaryDirectory
import hashlib,shutil,sys

def module_at(name,path):
    spec=spec_from_file_location(name,path)
    m=module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)
    return m

def cache(root,label,expect_refusal):
    with TemporaryDirectory() as tmp:
        repo=Path(tmp)/'repo';shutil.copytree(root,repo)
        for p in [repo,*repo.rglob('*')]:p.chmod(p.stat().st_mode|0o200)
        plans=repo/'docs/plans';w=module_at('workflow',plans/'workflow.py')
        control=w.simulate(); print(label,'baseline schedule',len(control),flush=True)
        cases=[
          ('research-amendments.json',lambda b:b+b'\n'),
          ('research-citation-register.json',lambda b:b+b'\n'),
          ('contract.sha256',lambda b:b'0'*64+b[64:]),
          ('contract.py',lambda b:b+b'\n'),
          ('catalogue.py',lambda b:b+b'\n'),
          ('research-amendments.json',lambda b:None)
        ]
        observations=0
        for name,fn in cases:
            p=plans/name; original=p.read_bytes(); bad=fn(original)
            try:
                if bad is None:p.unlink()
                else:p.write_bytes(bad)
                try:
                    w.simulate(); rejected=False; message='accepted'
                except w.PlanningRefusal as e:
                    rejected=True;message=f'{e.code}: {e.detail}'
                print(label,name,'removed' if bad is None else 'changed',message,flush=True)
                if expect_refusal: assert rejected, (label,name,message)
                else: assert not rejected, (label,name,message)
                observations+=1
            finally:p.write_bytes(original)
            assert w.simulate()==control,(label,name,'restored control failed')
            print(label,name,'restored positive control',flush=True);observations+=1
        return observations

def bindings(root):
    rc=module_at('research_citations',root/'docs/plans/research_citations.py')
    reg,amd=(rc.load(root/p) for p in (rc.INDEX,rc.AMENDMENTS))
    print('binding positive',rc.validate(root,reg,amd),flush=True)
    record='docs/research/second-reviewer-completion-23.md'
    obs=0
    def reject(r,a,code,label):
        nonlocal obs
        try:rc.validate(root,r,a)
        except rc.FR330Error as e:
            assert e.code==code,(label,e.code,code); print('PASS',label,code,flush=True);obs+=1
        else:raise AssertionError(label+' accepted')
    for subject in sorted(rc.REQUIRED_REPAIR23):
        entry=next(x for x in amd['amendments'] if x['research']==record and x['text'].startswith('## Erratum (Repair 23): '+subject))
        def match(b):return (b['id'],b['research'],b['erratum_sha256'])==('N20-05',record,entry['sha256'])
        a=deepcopy(amd);a['ledger_bindings']=[b for b in a['ledger_bindings'] if not match(b)]
        reject(reg,a,'FR330_LEDGER_CORRECTION_MISSING',subject+' binding deleted')
        a=deepcopy(amd); b=next(b for b in a['ledger_bindings'] if match(b))
        assert b['reuses'];b['reuses'].pop()
        reject(reg,a,'FR330_LEDGER_REUSE_MISSING',subject+' one reuse removed')
        r=deepcopy(reg);p=next(x for x in r['disposition'] if x['research']==record and x['erratum_sha256']==entry['sha256'])
        p.update(outcome='PENDING',note='',quote='')
        reject(r,amd,'FR330_UNREVIEWED',subject+' one review removed')
    return obs

if __name__=='__main__':
    mode=sys.argv[1];root=Path(sys.argv[2]).resolve()
    if mode=='old': n=cache(root,'Repair22 red',False)
    elif mode=='new': n=cache(root,'Repair23 green',True)
    elif mode=='bindings':n=bindings(root)
    else:raise SystemExit('use old/new/bindings')
    print(mode, n,'expected observations')
