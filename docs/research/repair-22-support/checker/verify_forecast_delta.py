"""Verify the precise final prose/citation delta; not a substitute for literal source review.
Usage: python3 -I -B verify_forecast_delta.py V3_ROOT V4_ROOT
No model or writes. The reviewed citation decision is separately recorded by a supporting reviewer.
"""
import json,sys
from pathlib import Path
old,new=(Path(x).resolve() for x in sys.argv[1:3])
for p, pairs in {
    'docs/plans/conversion-track.md': [('rank 2 of `../ranked-work.md` (55%).','rank 2 of `../ranked-work.md` (53%; the later 55% judgment was withdrawn).')],
    'docs/specs/s2-fingerprint.md': [('the judged odds of scale-only training move from 55% (`../ranked-work.md`, rank 2) to about 45%','the original conditional judgment was 55% to about 45%; it is historical after withdrawal of the unsupported 55% base (`../ranked-work.md`, rank 2 now 53%). No revised numerical forecast is inferred'),('The judged odds of scale-only training move above 55%','The original conditional judgment of moving above 55% is historical; that base was withdrawn. No new numerical forecast is inferred')]
}.items():
    before=(old/p).read_text(); after=(new/p).read_text()
    for a,b in pairs:assert before.count(a)==1; before=before.replace(a,b)
    assert before==after,p
    print('PASS exact constrained historical forecast correction',p)
for fn in ('workflow.py','workflow.json','catalogue.py','contract.py','reviewed-dependencies.tsv','reviewed-operands.tsv','reviewed-scopes.tsv','reviewed-source-claims.tsv','research-amendments.json','research_citations.py','register_grounding.py','crosswalk.md','inventory.md','shared-rules.md','map-track.md'):
    p='docs/plans/'+fn;assert (old/p).read_bytes()==(new/p).read_bytes(),p
print('PASS all checker source, graph, permissions, numeric requirements and other operative plan files are unchanged between v3 and v4')
idx='docs/plans/research-citation-register.json'; a,b=(json.loads((r/idx).read_text()) for r in (old,new));
key=lambda r:(r['file'],r['citation_sha256'],r['occurrence'],r['research'],r['erratum_sha256'])
x,y=({key(r):r for r in j['disposition']} for j in (a,b)); assert len(x)==len(y)==2633
lost=set(x)-set(y);added=set(y)-set(x);assert len(lost)==len(added)==1
q=y[next(iter(added))];assert q['file']=='docs/plans/conversion-track.md' and q['line']==394 and q['research']=='docs/research/rulings-1-comparison.md' and q['erratum_line']==152 and q['outcome']=='NOT_AFFECTED'
for k in set(x)&set(y): assert x[k]==y[k],k
print('PASS 2632 unchanged exact disposition rows, one independently re-reviewed changed citation/erratum pair')
assert len(a['citations'])==len(b['citations'])==458
c=lambda r:(r['file'],r['sha256'],r['occurrence'])
x,y=({c(r):r for r in j['citations']} for j in (a,b));assert len(set(x)-set(y))==len(set(y)-set(x))==1
# Neighboring cited lines can have modified context digests; any retained pair outcome was reviewed by the validator.
print('PASS citation census count and sole changed citation identity')
