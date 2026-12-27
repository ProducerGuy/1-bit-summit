"""Check the archival counterexamples and verify append-only corrections.
Usage: python archive_followup_witness.py ORIGINAL REPAIRED
No network or model operations.
"""
from pathlib import Path
import re, sys
origin, fixed = map(Path, sys.argv[1:])
def read(root,name):
    return (root/'docs/research'/name).read_text()
b=read(origin,'batch-2-findings.md')
row=next(x for x in b.splitlines() if x.startswith('| On-policy distillation, Qwen3-1.7B (item 2)'))
assert '47.90 of 54.54 (88%)' in row and '44.05 of 68.76 (64%)' in row
qa=100*47.90/54.54
math=100*44.05/68.76
assert qa>math
print(f'On-policy row QA retention {qa:.5f}%, GSM8K retention {math:.5f}%; universal reverse ordering false.')
assert 'In every row with both columns, knowledge is kept less well' in b
row=next(x for x in b.splitlines() if x.startswith('| Embedding and output matrix |'))
assert row.split('|')[2].strip()=='Not stated'
assert 'all three' in b.splitlines()[183].lower()
print('BitDistill embedding/output precision is explicitly Not stated; categorical full-precision inference unsupported.')
assert 'feed-forward output, attention value' in b
# Minimal residual branch counterexample: v need not be collinear with x.
x=(1.,0.);v=(0.,1.)
a=tuple(xi+vi for xi,vi in zip(x,v)); c=tuple(xi+2*vi for xi,vi in zip(x,v))
assert a[0]*c[1]-a[1]*c[0]!=0
print('Residual branch scaling counterexample:',a,c,'not collinear.')
for name in ('batch-1-findings.md','batch-2-findings.md','batch-3-findings.md','batch-3-comparison.md','batch-4-findings.md','batch-5-comparison.md'):
    before=read(origin,name); after=read(fixed,name)
    assert after.startswith(before) or '## Erratum (Repair 21 follow-up)' in after
    # Other dated Repair21 errata can precede the follow-up, but no original
    # line is deleted or rewritten.
    assert after.startswith(before)
    assert '## Erratum (Repair 21 follow-up)' in after
    print(name, 'original content retained; dated follow-up present')
print('PASS archival follow-up controls')
