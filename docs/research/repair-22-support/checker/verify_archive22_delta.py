"""Verify v4 -> v5 archive correction changes only the reviewed record, citation guard and registers.
Usage: python3 -I -B verify_archive22_delta.py V4_ROOT V5_ROOT
This is a mechanical delta check after literal source and citation review, not a substitute for it.
"""
import json,sys
from pathlib import Path
old,new=(Path(x).resolve() for x in sys.argv[1:3])
for fn in ('workflow.py','workflow.json','catalogue.py','contract.py','reviewed-dependencies.tsv','reviewed-operands.tsv','reviewed-scopes.tsv','reviewed-source-claims.tsv','register_grounding.py','crosswalk.md','inventory.md','shared-rules.md','map-track.md','conversion-track.md'):
 p='docs/plans/'+fn;assert (old/p).read_bytes()==(new/p).read_bytes(),p
for p in ('PLAN.md','docs/specs/s2-fingerprint.md','docs/research/batch-3-findings.md','docs/research/batch-2-findings.md'):
 assert (old/p).read_bytes()==(new/p).read_bytes(),p
print('PASS V4 and V5 graph, plans, source of historic overstatement, and prior scientific evidence byte-identical')
a,b=((r/'docs/research/second-reviewer-repair-22.md').read_text() for r in (old,new));assert b.startswith(a)
assert b[len(a):].startswith('\n## Erratum (Repair 22): batch-3-findings.md line 244, embedding/output precision')
print('PASS append-only correction in Repair22 record; original historical source unchanged')
a,b=(json.loads((r/'docs/plans/research-citation-register.json').read_text()) for r in (old,new)); assert a['citations']==b['citations']
k=lambda x:(x['file'],x['citation_sha256'],x['occurrence'],x['research'],x['erratum_sha256'])
x,y=({k(r):r for r in j['disposition']} for j in (a,b));assert not set(x)-set(y) and len(set(y)-set(x))==20
assert all(x[key]==y[key] for key in x)
extra=[y[key] for key in set(y)-set(x)];assert {z['research'] for z in extra}=={'docs/research/second-reviewer-repair-22.md'}
assert sum(z['outcome']=='CORRECTED' for z in extra)==1 and sum(z['outcome']=='NOT_AFFECTED' for z in extra)==19
print('PASS all 2633 previously reviewed pair rows unchanged; 20 new exact independently reviewed pairs')
a,b=(json.loads((r/'docs/plans/research-amendments.json').read_text()) for r in (old,new));assert len(b['amendments'])==len(a['amendments'])+1==148
by=lambda j:{(r['research'],r['sha256']):r for r in j['amendments']}
x,y=by(a),by(b);assert not set(x)-set(y) and len(set(y)-set(x))==1 and all(x[key]==y[key] for key in x)
assert len(b['ledger_bindings'])==len(a['ledger_bindings'])+1==26
binding=b['ledger_bindings'][-1];assert binding['id']=='N20-05' and len(binding['reuses'])==20 and binding['research']=='docs/research/second-reviewer-repair-22.md'
assert a['ledger_bindings']==b['ledger_bindings'][:-1]
print('PASS 147 earlier amendments and 25 bindings identical; one additional amendment, 26th binding and 20 exact reuses')
a,b=((r/'docs/plans/research_citations.py').read_text() for r in (old,new)); marker='        # The Repair 22 archival precision correction is another reviewed,'; start=b.index(marker); end=b.index('\n\ndef check(root):',start); prior=b[:start].rstrip('\n')+'\n\n\ndef check(root):'+b[end+len('\n\ndef check(root):'):];assert prior==a
print('PASS validator source differs only by explicit N20-05 mandatory-correction guard; final full-check and fresh attacks are separate')
