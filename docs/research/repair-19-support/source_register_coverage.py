"""Classify every exact edge/producer row once for FR-319 source-depth review.

These are source-anchor categories, not a pass for semantic correctness. A
derived rule may substantiate a repeated edge only after its node signature,
role, family and subject assignment have independently passed source review.
"""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import sys
ROOT=Path(__file__).resolve().parents[3]
P=ROOT/'docs/plans'
sys.path.insert(0,str(P))
import workflow as w

def classify(x):
    d=x['prerequisite']; c=x['consumer']; q=x['relation']
    if d=='PLAN_CLOSED': return 'closure'
    if d.startswith('RA_'): return 'campaign-use'
    if c.startswith('RA_') and d in ('D1','D2','GATE_READY'): return 'campaign-roots'
    if q=='producer':
        for prefix,name in [('TDATA.','objective-component-producer'),('CKPT.','checkpoint-producer'),
                            ('X2_FILE','strict-file-producer'),('X5','archive-producer')]:
            if c.startswith(prefix): return name
        return 'other-producer'
    if q!='pass': return q
    if d.startswith('EXCLUSION.') or d in ('EXCLUSION_LOCK','STEWARD_READY'): return 'exclusion'
    if d.startswith(('ADMIT_','TDATA.','CALIB_T','PROXY_ADMIT')): return 'data-admission'
    if w.DECL[c].get('floor')==d: return 'declared-own-floor'
    if d in ('B3','B3.parity'): return 'other-floor-parity'
    if d in ('F0','F0parent','RULER_INTEGRITY_CORE','EVALUATOR') or d.startswith(('FAM_LOCK.','FAM_INTEGRITY.','F0rel.','F0tern')):
        return 'scorer-lock' if any(op.startswith(('score','audit_gen')) for op in w.DECL[c]['ops']) else 'other-ruler-lock'
    if d.startswith('INIT.'): return 'task-initializer'
    if (d in ('A1.2build','A1.2layout') or d.startswith(('A5.lfm2.layout','A5.lfm3.layout'))) and 'pack' in w.DECL[c]['ops']:
        return 'direct-own-codec-layout'
    return 'other-pass'

def main():
    source=list(csv.DictReader((P/'reviewed-dependencies.tsv').open(),delimiter='\t'))
    groups=defaultdict(list)
    for row in source: groups[classify(row)].append(row)
    for k,rows in sorted(groups.items()):
        print(k,len(rows),';'.join(f'{s}:{n}' for s,n in Counter(r['source'] for r in rows).most_common(3)))
    print('TOTAL',len(source))
    print('closure kinds',dict(Counter(w.N[x['consumer']]['kind'] for x in groups['closure'])))
    print('task without direct closure',[n for n,d in w.N.items() if d['kind']=='task' and not any(a['on']=='PLAN_CLOSED' for a in d['deps'])])
    print('direct campaign edge not declared',[(x['consumer'],x['prerequisite']) for x in groups['campaign-use'] if x['prerequisite'] not in w.DECL[x['consumer']]['ra']])
    print('condition classes',dict(Counter('decision' if x['prerequisite']=='D8' else 'objective' if x['prerequisite'].startswith('TDATA.') else 'calibration' if x['prerequisite'].startswith('CALIB_T.') else 'OTHER' for x in groups['cond'])))
    print('done policy counts',dict(Counter(x['meaning'] for x in groups['done'])))
    for name in ('reviewed-operands','reviewed-scopes'):
        rows=list(csv.DictReader((P/(name+'.tsv')).open(),delimiter='\t'))
        print(name,len(rows),dict(Counter(row['role'] for row in rows)))
    print('Coverage is class anchoring and explicit residual, not an independent proof of every exact row.')
if __name__=='__main__': main()
