"""FR330 Repair 23 cross-record scope diversion: old/new adversarial witness.

Use: python routing_witness.py old|new|unfixed ROOT [repair22-only|repair23-only]
The 'unfixed' mode uses ROOT's implementation expecting the red outcome;
this can demonstrate an unfixed earlier repair without a captured module.
The 'old' mode uses a captured pre-scope-guard implementation; 'new' uses
the implementation from the supplied exact repository. Both use the actual
reviewed JSON and unchanged archive from ROOT. Attacks are in-memory only.
Fabricated pair notes are deliberate adversarial input, never review evidence.
"""
from copy import deepcopy
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import hashlib
import sys

COMPLETION='docs/research/second-reviewer-completion-23.md'
DIVERSION='docs/research/batch-1-findings.md'
REPAIR22='batch-3-findings.md line 244, embedding/output precision'
PIPETTE_OLD='pipette-quality-rows.md lines 3, 40 and 76, between-file differences'
PIPETTE_NEW='pipette-quality-rows.md lines 3, 31–33, 37, 40 and 76, between-file differences and format scope'
EXPECTED={
    REPAIR22: ('docs/research/batch-3-findings.md', 'line 244'),
    'batch-10-findings.md lines 128, 168 and 256, tied embedding precision': ('docs/research/batch-10-findings.md', 'lines 128, 168, 256'),
    'batch-11-recovery-comparison.md lines 38 and 72, fixed-sign nonnegative scales': ('docs/research/batch-11-recovery-comparison.md', 'lines 38, 72'),
    'batch-12-findings.md lines 36, 68 and 70, Triolet vocabulary and exceptions': ('docs/research/batch-12-findings.md', 'lines 36, 68, 70'),
    'batch-9-findings.md lines 13, 104-105, 107, 131-132, 147 and 151, capped sign movement': ('docs/research/batch-9-findings.md', 'lines 13, 104-105, 107, 131-132, 147, 151'),
    'fingerprint-displacement-reading.md lines 14-55 and 69-75, conditional displacement model': ('docs/research/fingerprint-displacement-reading.md', 'lines 14–55 and 69–75'),
    PIPETTE_OLD: ('docs/research/pipette-quality-rows.md', 'lines 3, 40, 76'),
    PIPETTE_NEW: ('docs/research/pipette-quality-rows.md', 'lines 3, 31–33, 37, 40, 76'),
}

def module_at(path):
    spec=spec_from_file_location('scope_attack_subject', path)
    mod=module_from_spec(spec)
    sys.modules[spec.name]=mod
    spec.loader.exec_module(mod)
    return mod

def pairkey(row):
    return (row['file'], row['citation_sha256'], row['occurrence'],
            row['research'], row['erratum_sha256'])

def load_entry(amd, heading):
    record=COMPLETION if heading!=REPAIR22 else 'docs/research/second-reviewer-repair-22.md'
    marker='## Erratum (Repair 23): ' if heading!=REPAIR22 else '## Erratum (Repair 22): '
    selected=[e for e in amd['amendments'] if e['research']==record
              and e['text'].splitlines()[0]==marker+heading]
    assert len(selected)==1, heading
    return selected[0]

def attack(rc, reg, amd, heading, kind):
    r,a=deepcopy(reg),deepcopy(amd)
    entry=load_entry(a,heading)
    identity=(entry['research'],entry['sha256'])
    target,place=EXPECTED[heading]
    assert [(c['record'],c['place']) for c in entry['corrects']]==[(target,place)]
    old=rc.expected_pairs(r['citations'],a['amendments'])
    if kind=='route':
        entry['corrects'][0]['record']=DIVERSION
    elif kind=='place':
        entry['corrects'][0]['place']='line 1'
    else:
        raise AssertionError(kind)
    new=rc.expected_pairs(r['citations'],a['amendments'])
    lost=set(old)-set(new); added=set(new)-set(old)
    if kind=='route':
        assert lost and added, (heading,lost,added)
        assert all(k[3:]==identity for k in lost|added)
    else:
        assert not lost and not added
    old_rows={pairkey(x):x for x in r['disposition']}
    rows=[]
    for k,e in sorted(new.items()):
        if k in old_rows and old_rows[k]['via']==e['via']:
            # Leave unchanged dispositions exactly intact.
            rows.append(old_rows[k])
        else:
            # Maliciously supply a syntactically valid but false review
            # for the newly created or rerouted pair.
            assert k[3:]==identity
            rows.append({'file':k[0], 'line':e['line'], 'citation_sha256':k[1],
                         'occurrence':k[2], 'research':k[3],
                         'erratum_line':e['erratum_line'], 'erratum_sha256':k[4],
                         'via':e['via'], 'outcome':'NOT_AFFECTED',
                         'note':'Adversarial fabricated disposition for diverted target; not a review.',
                         'quote':''})
    r['disposition']=rows
    # Coordinated refresh: the binding itself and erratum identity survive,
    # but its required live uses now follow the manipulated target.
    binding=[b for b in a['ledger_bindings']
             if b['id']=='N20-05' and (b['research'],b['erratum_sha256'])==identity]
    assert len(binding)==1
    binding[0]['reuses']=[{'file':k[0],'sha256':k[1],'occurrence':k[2]}
                         for k in sorted(new) if k[3:]==identity]
    return r,a,len(lost),len(added)

def main(mode,root,selection='all'):
    assert mode in ('old','new','unfixed')
    assert selection in ('all','repair22-only','repair23-only')
    code=Path(__file__).with_name('research_citations_unpatched.py') if mode=='old' else root/'docs/plans/research_citations.py'
    rc=module_at(code)
    reg,amd=(rc.load(root/p) for p in (rc.INDEX,rc.AMENDMENTS))
    assert DIVERSION in rc.records(root)
    before={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in (rc.INDEX,rc.AMENDMENTS,COMPLETION,'docs/research/second-reviewer-repair-22.md')}
    control=rc.validate(root,reg,amd)
    print(mode,'code sha256:',hashlib.sha256(code.read_bytes()).hexdigest(),flush=True)
    print(mode,'unchanged genuine positive',control,flush=True)
    observed=0
    # Exactly one independently transcribed Pipette correction is appropriate
    # to the supplied snapshot. No scope is inferred from the checker.
    headings={e['text'].splitlines()[0] for e in amd['amendments'] if e['research']==COMPLETION}
    pipette=[h for h in (PIPETTE_OLD,PIPETTE_NEW) if '## Erratum (Repair 23): '+h in headings]
    assert len(pipette)==1,pipette
    chosen=set(EXPECTED)-{PIPETTE_OLD,PIPETTE_NEW}|set(pipette)
    for heading in sorted(chosen):
        if selection=='repair22-only' and heading!=REPAIR22: continue
        if selection=='repair23-only' and heading==REPAIR22: continue
        for kind in ('route','place'):
            r,a,lost,added=attack(rc,reg,amd,heading,kind)
            try:
                result=rc.validate(root,r,a)
            except rc.FR330Error as err:
                assert mode=='new' and err.code=='FR330_LEDGER_CORRECTION_SCOPE',(heading,kind,err)
                detail=err.code
            else:
                assert mode in ('old','unfixed'),(heading,kind,'unexpected acceptance',result)
                detail='ACCEPTED mutant'
            print(mode,kind,heading,'lost',lost,'added',added,detail,flush=True)
            observed+=1
            # Neither in-memory mutation nor validator may disturb the
            # unchanged authentic input. Revalidate it after every attack.
            assert rc.validate(root,reg,amd)==control,(heading,kind,'positive changed')
            print(mode,kind,'restored genuine positive',flush=True)
            observed+=1
    after={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in before}
    assert before==after
    print(mode,observed,'expected observations; exact reviewed inputs unchanged',flush=True)

if __name__=='__main__':
    main(sys.argv[1],Path(sys.argv[2]).resolve(),*(sys.argv[3:4]))
