"""Reproduce/fix final row-removal sweep's three REGISTER_HEADERS crash manifestations.
Also independently check shape, wrong header column, extra name and warm cache.
Every call uses actual checker source and its static/synthetic graph. No model.
"""
import hashlib,runpy,sys
from pathlib import Path
p=Path(sys.argv[1])/'workflow.py';w=runpy.run_path(str(p))['simulate'].__globals__
print('workflow SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
assert not w['full_check'](w['N'],w['DECL'],w['CT'],None)
assert w['simulate']().get('T1')=='PASS'
headers=w['REGISTER_HEADERS']; entries=list(headers.items());failures=0;n=0
cases=[]
# Every required-row removal actually failed on the original exhaustive sweep.
for k,h in entries:
    cases.extend([(f'missing {k}',lambda k=k:headers.pop(k)),
                  (f'missing column {k}',lambda k=k,h=h:headers.update({k:h[:-1]})),
                  (f'reordered columns {k}',lambda k=k,h=h:headers.update({k:tuple(reversed(h))})),
                  (f'wrong container {k}',lambda k=k,h=h:headers.update({k:list(h)}))])
cases.extend([('extra filename',lambda:headers.update({'unregistered.tsv':('x',)})),
              ('malformed column',lambda:headers.update({entries[0][0]:(None,)}))])
for label,edit in cases:
    n+=1
    try:
        edit()
        errors=w['full_check'](w['N'],w['DECL'],w['CT'],None)
        try:w['simulate'](); code='ACCEPTED';detail='no refusal'
        except w['PlanningRefusal'] as e:code=e.code;detail=str(e)
        except Exception as e:code=type(e).__name__;detail=str(e)
        ok=bool(errors) and all(not e.startswith('EXCEPTION') for e in errors) and any(e.startswith('schema:') and 'REGISTER_HEADERS' in e for e in errors) and code=='SCHEMA' and 'REGISTER_HEADERS' in detail
        print('PASS' if ok else 'FAIL',label,code,str(errors[:2])[:400],detail[:200],flush=True)
        failures+=not ok
    finally:
        headers.clear();headers.update(entries)
    assert w['REGISTER_HEADERS'] is headers
    assert list(headers.items())==entries
    assert not w['full_check'](w['N'],w['DECL'],w['CT'],None)
    assert w['simulate']().get('T1')=='PASS'
print('Cases',n,'failures',failures);sys.exit(bool(failures))
