"""Emit a row-by-row review register for the named tables in 2b435e9.
The source cross-references and judgments below are reviewer annotations, not inferred truth.
No models are loaded.
"""
from pathlib import Path
import runpy,sys,csv,json
root=Path(sys.argv[1]).resolve()
w=runpy.run_path(str(root/'docs/plans/workflow.py'))
def norm(x):
    if isinstance(x,dict): return {k:norm(v) for k,v in sorted(x.items())}
    if isinstance(x,set): return sorted(x)
    if isinstance(x,(tuple,list)): return [norm(v) for v in x]
    return x
rows=[]
def add(tab,key,value,source,assessment='accept row',note=''):
    lines={'SELECTORS':'workflow.py:1155-1161','CONTINUES':'workflow.py:1153','RECIPE_KEYS':'workflow.py:1166-1171',
           'MAP_GUIDED':'workflow.py:1186-1192','COMPARISON_SUBJECTS':'workflow.py:976-988',
           'COMPOSITE_FORMS':'workflow.py:989-993','ASSET_MODELS':'workflow.py:963-972','OPTIONAL':'workflow.py:1263-1289',
           'TASK_ASSETS':'catalogue.py:1749-1968','COMPOSITES':'catalogue.py:1970-1999',
           'OUTPUT_CLASSES':'catalogue.py:1594-1596','SIGNATURES':'catalogue.py:388-393'}
    rows.append([tab,key,json.dumps(norm(value),sort_keys=True),lines[tab],source,assessment,note])
for consumer, candidates in w['SELECTORS'].items():
    for candidate, selector in candidates.items():
        source=('conversion A3.1-A3.4, 390-439; shared 66' if consumer.startswith('A3') else
                'conversion A4.4 550-563 and A4.5 575-576' if candidate.startswith('A4.4') else
                'conversion A4.6 597-600, A4.5 575-576' if candidate.startswith('A4.6') else
                'conversion A4.7 610-611, A4.5 575-576')
        add('SELECTORS',consumer+' <- '+candidate,selector,source,'accept row / reject implementation',
            'C2/C2b' if candidate=='A4.7' else 'C1 if unnamed continuation; H01, J07, J24 for selector mismatch')
for k,ps in w['CONTINUES'].items():
    for p in ps:
        add('CONTINUES',k+' <- '+p,p,'conversion '+('A4.4 550-563' if k.startswith('A4') else 'A3.2 408-419, A3.3 425-426, A3.4 430-439')+'; shared 66-67',
            'accept row / reject implementation','C1 for race; J02/J03/J23 for exact chain')
for k,v in w['RECIPE_KEYS'].items():
    add('RECIPE_KEYS',k,v,'shared 66; conversion A5 629 and A6 (replicate exact award)', 'accept row / reject enforcement','W1/W2; C2/C3/C7/C8')
for k in sorted(w['MAP_GUIDED']):
    if k.startswith(('A4.6','GUIDED','INIT.race.einit')): src='conversion A4.6 579-600; map B12 446-456'
    elif k.startswith('S4'): src='conversion A2.3 357-372; map B4 268-294'
    elif k.startswith('CHILD_ROLE_'): src='map B11 414-445'
    elif '.lfm' in k: src='map B13 458-493'
    else: src='map B4 268-294, B6 320-333, B7 334-351, B8 352-378'
    add('MAP_GUIDED',k,True,src,'accept row','H21/H22; prior J16-J18; classification review only, not an authorization proof')
for k,v in w['COMPARISON_SUBJECTS'].items():
    if k=='A1.4': src='conversion A1.4 item 2, 254'
    elif k.startswith(('A2.3','B4d')): src='conversion A2.3 357-372; map B4 item 6, 283'
    elif k.startswith('A4.1Lf'): src='conversion A4.1 440-456'
    elif k.startswith('A2.4'): src='conversion A2.4 373-386'
    elif k.startswith('CHILD'): src='map B11 441-445'
    elif k.startswith('H_'): src='shared rule 11, 136'
    elif k=='B2.screen': src='map B2 225-251; shared rule 5'
    elif k.startswith('F0rel'): src='conversion A1.6 312-317'
    else: src='conversion A4.4 550-563'
    add('COMPARISON_SUBJECTS',k,v,src,'accept row / incomplete table','I1-I3/W3: other family counterparts and all composite contracts not protected')
for k,v in w['COMPOSITE_FORMS'].items():
    src={'CLAIM_CAND.qwen':'shared rule 11, 136; inventory 51','SELECTED_SET':'conversion A4.4 550-563; inventory 51','T6_REG':'conversion section 2A T6 comparators; inventory 51'}[k]
    add('COMPOSITE_FORMS',k,v,src,'accept row / incomplete table','W3: default all reflects edited constituents, not independent required identities')
for k,v in w['ASSET_MODELS'].items():
    add('ASSET_MODELS',k,v,'inventory 28, 51, 130, 144-150, 268; conversion T6 comparators','accept row / reject nested enforcement','I3: family scope not applied inside composite')
for k,v in w['OPTIONAL'].items():
    if k.startswith('A4.4'): src='conversion A4.4 520, 561-563; shared 62,70'
    elif k.startswith('A4.1Lf'): src='conversion A4.1 440-456'
    elif k=='A4.2': src='conversion A4.2 457-475 and A4.4 550-563'
    elif k=='A4.3': src='conversion A4.3 476-497'
    elif k.startswith('B13'): src='map B13 458-493'
    elif k.startswith('CHILD'): src='map B11 441-445'
    elif k=='B4p': src='map B4 268-294'
    elif k=='B6model': src='map B6 320-333'
    else: src='map B7 334-351'
    add('OPTIONAL',k,v,src,'accept permission / reject evidence rule','C4,C6,C6b,C9; permission is not evidence')
cat=w['CAT']
changed=['A1.4','A2.3','A2.3.boole','A2.3pre','A2.3pre.boole','A2.4','A2.4swap','A4.1Lf.cov','A4.1Lf.rtn','B4d','B4d.boole','CHILD.relboole.struct','CHILD.relprism.struct']
for k in changed:
    src=next((r[4] for r in rows if r[0]=='COMPARISON_SUBJECTS' and r[1]==k),'map B11 441-445')
    add('TASK_ASSETS',k,cat['TASK_ASSETS'][k],src,'accept changed row')
for k,v in cat['COMPOSITES'].items():
    if k.startswith('CHILD'): src='map B11 441-445; inventory 51'
    elif k.startswith('B13'): src='map B13 458-493'
    elif k.startswith('CLAIM_CAND'): src='shared rule 11, 136; inventory 51'
    elif k=='A2.4adm': src='conversion A2.4 373-386'
    elif k.startswith(('F0','FAM_LOCK')): src='conversion A1.6 312-317; A5'
    elif k.startswith(('PARENT_ARCHIVE','X5')): src='shared X5 160; map B10 408-412; inventory 51'
    elif k=='SELECTED_SET': src='conversion A4.4 550-563; inventory 51'
    else: src='conversion T6 comparators; inventory 51'
    add('COMPOSITES',k,v,src,'accept shipped row / reject incomplete validation','I1/I3/W3; no claim that every production manifest has been verified')
for f in ['qwen','lfm2','lfm3']:
    k='h_items_'+f
    add('OUTPUT_CLASSES',k,cat['OUTPUT_CLASSES'][k],'shared rule 11, 136; inventory 40,81','accept changed row')
    k='H_AUTHOR.'+f
    add('SIGNATURES',k,cat['SIGNATURES'][k],'shared rule 11, 136; inventory 40,81','accept changed row')
out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
out.writerow(['table','entry','shipped_value','declaration','plan_source','ruling','test_or_limit'])
out.writerows(rows)
