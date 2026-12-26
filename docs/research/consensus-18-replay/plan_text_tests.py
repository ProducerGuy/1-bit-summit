"""Consensus 18: the text tests of the plain repairs of PLAN.md and README.md (section 4C). Each test fails on
ed8ba1e's PLAN or README and passes on the repair commit. Exits 1 if any test fails.
Usage: python3 -I -B plan_text_tests.py REPO"""
import re, sys, os
R = sys.argv[1]; P = open(os.path.join(R, 'PLAN.md')).read(); RM = open(os.path.join(R, 'README.md')).read()
AP = os.path.join(R, 'docs/research/plan-sections-1a-1b-2026-12-26.md')
A = open(AP).read() if os.path.exists(AP) else ''   # the archive does not exist before the repair commit
fails = 0
def absent(txt, pat, name):
    global fails
    hits = [m.start() for m in re.finditer(pat, txt)]
    print(('PASS' if not hits else 'FAIL'), name, len(hits)); fails += bool(hits)
def present(txt, pat, name):
    global fails
    ok = re.search(pat, txt) is not None; print(('PASS' if ok else 'FAIL'), name); fails += not ok
for pat in ['previously failed tasks', 'which change to the conversion caused it', 'retention gained per', 'checked against the ruler',
            'Work queue', 'low-cost agent', 'Nothing blocks', 'single place', 'ternary rung', 'second operating point', 'if it is adopted',
            r"owner's choice", r"owner's word\)", r'\| Goal \| Odds \|', '3.5 against 33', 'retrained for', 'by retraining alone',
            'sit on the re-parameterization side', 'Twenty-one', r'(?<![\d.])2\.76(?!\d)(?!, value)', 'free trained numbers', 'not computed',
            'Two independent public runs', 'five whitepapers here', 'None of the five whitepapers',
            'about two million parameters', r'1\.007 bits', r'3\.16 bits', 'better in 5 of 9', r'D1 to D5\)', 'written, decisions open', 'open, kept current',
            'Still to read: the LFM rows', 'section 1B, step', 'batch-15-findings.md`, section 1G, and',
            r'7\.85 d/delta', 'by a third to a half', r'Below about 1\.33x', 'cubic polynomial', 'three free numbers per channel', 'Seven arms attribute',
            'tested as an equivalence', "Twelve arms", "first update at the teacher is not zero", "Until that check has run", "raw result files now in this workspace",
            r"Qwen3-0\.6B, 1\.7B and 4B in which", "two are closed, nine", "Reading open", "is to be read directly", "to be confirmed at source, C56",
            "top-k logits plus the remaining", "fix the seed count for T4 from it", "specified after the research queue", "to be written now"]:
    absent(P, pat, 'PLAN no ' + pat)
for m in re.finditer(r'identical weights', P): print('CHECK identical weights at', P.count('\n', 0, m.start()) + 1, P[m.start()-60:m.end()+40].replace('\n', ' '))
for pat in [r'1\.82, 36\.4%', r'KL 1\.82 ', r'1\.82 for both']: absent(P, pat, 'PLAN no ' + pat)
present(P, r'four free numbers per channel', 'H11 four')
present(P, r'\| C143 \| Per-benchmark margin and statistical form fixed by D3, D5 and D6', 'C143 head')
present(A, r'\| Goal \| Odds \|', 'archive holds odds table'); present(A, r'1\.22 bits per weight should be 1\.21', 'archive erratum 1.21'); present(A, 'two papers', 'archive erratum two papers')
for pat in ['every one of 21', 'In every converted model that works', 'Every script takes its input paths']: absent(RM, pat, 'README no ' + pat)
present(RM, r'`docs/plans/`', 'README lists docs/plans')
sec = P[P.index('## 9. Checklist'):P.index('## 10.')]
bad = [l.split('|')[1].strip() for l in sec.split('\n') if l.startswith('| C') and l.rstrip().rstrip('|').split('|')[-1].strip() not in ('done', 'open')]
print(('PASS' if not bad else 'FAIL'), 'checklist statuses done/open', bad); fails += bool(bad)
print('FAILS', fails)
sys.exit(1 if fails else 0)
