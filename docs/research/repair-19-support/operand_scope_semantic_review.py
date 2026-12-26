"""Independent review of existing operand and scope rows; source mapping and
targeted omission tests. Static only. Exact source obligations were transcribed
after reading each grouped row of the register and the relevant plan clauses.
The role rule is not a generator of the production catalogue; it is a test of
the independent flow assignment against the source.
"""
import csv,sys,copy
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[3]
P=ROOT/'docs/plans'
OUT=ROOT/'docs/research/repair-19-support'
sys.path.insert(0,str(P))
import workflow as w
from source_register_semantic_review import step,shared,rows,decisions,C,M,R
# Roles below derive from the material the role may access.
def scope_rule(n):
    if n=='PLAN_CLOSED' or n=='GATE_READY' or n.startswith('RA_') or n in ('AUDIT_AUTH','AUDIT_AUTH_LFM','AUDIT_ONLY_AUTH') or n in decisions:
        return 'owner','shared-rules 2C:51-55,2E:96-103; decision blocks'
    if n.startswith(('REQ.','DISP.')):return 'control','shared-rules 2C:63: exact immutable request and terminal control'
    if n.startswith(('ADMIT_','TDATA.','CALIB_T','H_ADMIT.','H_SPEC.','REPL_TARGET.','RECEIPT.')) or n in ('F2','EXCLUSION.pub','RULER_ITEMS.pub','PROXY_ADMIT','FIXTURE','SELECTED_SET'):
        return 'declass','shared-rules 3:125-131,135,137;2C:63; conversion A6:650,A4.4:563'
    if n.startswith(('V_ALLOC.','H_SCREEN.','ONDESC.','VA_DESC','SCREEN')) or n in ('RULER_ITEMS','EXCLUSION_LOCK','B2.screen','A1.5desc','A5.lfm2.desc','A5.lfm3.desc'):
        return 'steward_priv','shared-rules 3:125-131,137: restricted exclusion and candidate/descendant admission'
    if n.startswith('H_AUTHOR.'):return 'h_author','shared-rules 3:137 independent author receives endpoint only'
    if n.startswith('H_CONFIRM.'):return 'H','shared-rules 3:137 private H evaluator and admitted panel'
    if n.startswith(('A6.replay.','A6.fresh.','INIT.repreplay.','INIT.repfresh.','ONGEN.repreplay.','ONGEN.repfresh.','CKPT.repreplay.','CKPT.repfresh.')):
        return 'replicator','conversion-track.md:650-656: independent isolated exact replay / fresh'
    if n=='A4.4audit':return 'reserve_audit','conversion-track.md:563: locked compared set, independent V_audit'
    if n.startswith(('A1.3rel.','A3.score.','A4.5score','T2score.','T6_CMP','A6.replayscore.','A6.freshscore.','AUDITSCORE.','ANCHOR_','PRED_','FAM_INTEGRITY.','PARENT_ARCHIVE.','R_SCORE.','X5')) or n in ('A1.3parent','A1.3tern','A3.anchor.boole','C55_CORR','RULER_INTEGRITY','RULER_INTEGRITY_CORE') or (n.startswith('A5.lfm') and n.rsplit('.',1)[-1] in ('score','parent','floorscore')) or (n.startswith('B13.lfm') and n.endswith('.gen')):
        return 'evaluator','shared-rules 3:135-138; conversion-track.md A1.3:230-245,2B:55,A5:641,A6:650; map B13:491'
    if n.startswith(('B10model.','PARENT_PATHS')) or n=='B10parent' or (n.startswith('B13.lfm') and n.endswith('.paths')):
        return 'auditor','map-track.md:413-414,490-491; shared-rules 3:135-138 restricted archive/path access'
    if n in ('T0','T2','T3','T4','T5a','T5b','T6','T8','T6-LFM2','T6-LFM3','F-rungs','FIRST_QUAL','QUAL','MAP-M4','MAP-CLOSED','MAP-LFM2','MAP-LFM3') or n.startswith(('T7','R-rungs.','BROAD_CLAIM.','HONLY_CLAIM.','H_CLAIM.','H_REG_','MAP-CHILD.')):
        return 'adjudicator','shared-rules 3:135,137-138; conversion 2B:55,A5:642,A6:650; map B10:414,B13:491'
    for f in ('lfm2','lfm3'):
        if n.startswith((f'B13.{f}.',f'CHILD.{f}.')) or n in (f'B11.{f}',f'MAP-1BIT.{f}',f'PARENT_ATLAS.{f}',f'ROLE_HYP.{f}',f'ROLE_RESULT.{f}',f'CHILD_ROLE_HYP.{f}',f'CHILD_ROLE_RESULT.{f}'):
            return 'fmap_'+f,'map-track.md:445,471,490-491: own family mapping, no transfer quality exposure'
    return 'dev','ordinary admitted development or public structural readiness; shared-rules 3:122-131,135 and task scope'
# Family and lineage expectations transcribed from the reviewed plan groups:
# transfer and replica by named family; recovery by original release; formula
# race by parent conversion; neutral joins only for the explicit cross-lineage
# comparison and per-instance mapping/claim registries. The shared set contains
# no unlabelled task-specific family exception.
COMMON={
    'PLAN_CLOSED','GATE_READY','AUDIT_AUTH','AUDIT_AUTH_LFM','AUDIT_ONLY_AUTH',
    'A1.2build','A1.3build','F1p','F2','T6_REG','A4.3','PROXY_PIN','PROXY_ADMIT',
    'B2.screen','RULER_ITEMS','RULER_ITEMS.pub','EXCLUSION_LOCK','EXCLUSION.pub',
    'SCREEN','SCREEN.static','SYNTH_FIX','FIXTURE','VA_GEN','VA_DESC','LABEL_TOOL',
    'AUDITOR_READY','EVALUATOR','RESERVE_AUDITOR_READY','STEWARD_READY'}
def fam_rule(n):
    if n in COMMON or n in decisions or n.startswith('RA_'):return 'shared'
    if n in ('A5.check350','ENG_PIN','INIT.A5.check350','ADMIT_ENG'):return 'lfm2'
    if ('lfm2' in n or 'LFM2' in n or 'T5a' in n):return 'lfm2'
    if ('lfm3' in n or 'LFM3' in n or 'T5b' in n):return 'lfm3'
    return 'qwen'
def lin_rule(n):
    # Exact release tests, S4 and recovery stages. The spelling is only the
    # template label; source rule A3:388-436 fixes the actual original lineage.
    if 'boole' in n or n in ('A2.4','A2.4adm','A3.4','A3.4b','INIT.A3.4','INIT.A3.4b'):
        return 'boole'
    if 'prism' in n or n.startswith(('A3.1','A3.2','A3.3','INIT.early','INIT.late','INIT.A3.1','INIT.A3.2',
                                      'CKPT.early','CKPT.late','ONDESC.early','ONDESC.late','ONGEN.early','ONGEN.late','TDATA.early','TDATA.late')) or n in ('A2.1','A2.3','A2.3pre','A2.4swap','B4d'):
        return 'prism'
    # Formula only, from conversion 2B/A4/A5/A6. Important exceptions are
    # formula-versus-released trophy T4 (neutral join), per-family comparator
    # T6-LFM (neutral join), structural family parent and X2/X5 per-file joins.
    if n.startswith(('A4.1','A4.2','A4.4','A4.5','A4.6','A4.7','A4.rawspec','A4.start','A4.Qscreen','A6.',
                     'INIT.A4.1','INIT.A4.4','INIT.A4.start','INIT.race','INIT.a47','INIT.rawReduced','INIT.conf','INIT.lfm','INIT.repfresh.','INIT.repreplay.',
                     'REPL_TARGET.','T7','T2score.','CKPT.race','CKPT.conf','CKPT.a47','CKPT.lfm','CKPT.repfresh','CKPT.repreplay',
                     'ONGEN.race','ONGEN.conf','ONGEN.a47','ONGEN.lfm','ONGEN.repfresh','ONGEN.repreplay',
                     'ONDESC.race','ONDESC.conf','ONDESC.a47','ONDESC.lfm','ONDESC.repfresh','ONDESC.repreplay',
                     'TDATA.race','TDATA.conf','TDATA.a47','TDATA.lfm','TDATA.repfresh','TDATA.repreplay')) or n in (
        'A1.2c','RTN','T2','T3','T6','T8','T5a','T5b','F-rungs','F1s.v2','FIRST_QUAL','QUAL','ANCHOR_F','PRED_F',
        'RACE_DESIGN','RACE_COMPLETE','ARM_CKPT','STAGE_CERT','START_CAND','START_SEL','GUIDED_CAND','SELECTED_SET','RECIPE_SEL',
        'A5.lfm2.conv','A5.lfm3.conv','A5.lfm2.score','A5.lfm3.score'):
        return 'formula'
    return 'none'
def clause(src,node,target=None):
    if src in step:
        loc,desc=step[src];return src+':'+loc,desc
    if src.startswith(R+'#'):
        hd=src.split('#',1)[1]
        a=shared(node,target,hd)
        if a:return R+':'+a[0],a[1]
        if hd=='2E':return R+':2E:96-103; D13:318','Static bootstrap readiness or owner authorization'
        if hd=='2C':return R+':2C:51-63','Scoped model task/request/campaign authority'
        if hd=='3':return R+':3:125-138','Exact admitted corpus, actor, release or independent claim context'
def emit(filename,items):
    with (OUT/filename).open('w') as f:
        wr=csv.DictWriter(f,fieldnames=list(items[0]),delimiter='\t');wr.writeheader();wr.writerows(items)
def main():
    operands=rows('reviewed-operands.tsv')
    scopes=rows('reviewed-scopes.tsv')
    err=[];out=[]
    for r in operands:
        c,t,role=r['consumer'],r['operand'],r['role']
        anchor,meaning=clause(r['source'],c,t)
        # Family and lineage of actual named input are inspected, not inferred
        # merely from its reader's role. Explicit cross-lineage comparators and
        # shared/different-context initialization are allowed only via reviewed
        # exact cases described by the step clause.
        if t in w.N:
            d=w.DECL[t];expected=d['fam']+'/'+d['lin']
            if r['scope']!=expected:err.append((c,t,'declared operand scope inconsistent',expected,r['scope']))
        elif r['scope']!='inventory':err.append((c,t,'not a graph node and not inventory'))
        source_rule={
           'reference teacher':'inventory 1A:51: exact effective parent for live comparisons/queries',
           'initializer':'inventory 1A:51 and shared-rules 2C:65-66: exact own verified start',
           'admitted data':'inventory 1A:51 and shared-rules 3:127-131: exact manifest, purpose and family',
           'subject':'inventory 1A:51: exact artifact or registered composite',
           'atlas or floor':'inventory 1A:51 and map B11:445: exact scoped role/graph/floor certificate',
           'teacher output':'inventory 1A:51 and map B10:413-414: exact sealed reference archive',
           'comparison file':'inventory 1A:51 and source step named actual comparison file',
           'admitted tool':'inventory 1A:51 and shared-rules 2C:53: exact admitted auxiliary',
           'candidate data':'shared-rules 3:127: pre-admission screened source only',
        }[role]
        out.append({**r,'reviewed_clause':anchor,'normative_operand_rule':source_rule,'step_contract':meaning})
    # Independent explicit identity expectations for the high-risk repeated
    # reference and comparison operands. Their exact model is dictated by the
    # family/lineage protocol, never inferred from whichever ancestor exists.
    reference_checked=0; comparison_checked=0
    expected_cmp={
        'A1.4':'PILOT_PAIR',
        'A2.3':'A1.2import.prism','A2.3.boole':'A1.2import.boole',
        'A2.3pre':'A1.2import.prism','A2.3pre.boole':'A1.2import.boole',
        'A2.4':'A1.2import.boole','A2.4swap':'A1.2import.prism',
        'B4d':'A1.2import.prism','B4d.boole':'A1.2import.boole'}
    for r in operands:
        c,t,role=r['consumer'],r['operand'],r['role']
        if role=='reference teacher':
            f=w.DECL[c]['fam']
            expected={'qwen':'A1.1','lfm2':'A5.lfm2.pin','lfm3':'A5.lfm3.pin'}.get(f)
            reference_checked+=1
            if t!=expected:err.append((c,t,'wrong exact reference',expected))
        elif role=='comparison file':
            comparison_checked+=1
            if t!=expected_cmp.get(c):err.append((c,t,'wrong named comparison',expected_cmp.get(c)))
    print('Exact family reference identities tested:',reference_checked,'and exact named comparison identities:',comparison_checked)
    emit('source-register-operands-reviewed.tsv',out)
    out=[]
    for r in scopes:
        n=r['node'];anchor,meaning=clause(r['source'],n)
        role,rule=scope_rule(n)
        if role!=r['role']:err.append((n,'role',role,r['role']))
        if fam_rule(n)!=r['family']:err.append((n,'family',fam_rule(n),r['family']))
        if lin_rule(n)!=r['lineage']:err.append((n,'lineage',lin_rule(n),r['lineage']))
        # Actual family and lineage labels retained from the reviewed row and
        # independently checked against the plan's named groups in the report.
        out.append({**r,'reviewed_clause':anchor,'normative_scope_rule':rule,'step_contract':meaning,'independent_role':role,'independent_family':fam_rule(n),'independent_lineage':lin_rule(n)})
    emit('source-register-scopes-reviewed.tsv',out)
    print('Existing exact operand rows viewed:',len(operands),dict(Counter(r['role'] for r in operands)))
    print('Existing exact scope rows viewed:',len(scopes),dict(Counter(r['role'] for r in scopes)))
    print('Identity/role consistency findings:',err)
    # Explicit affirmative omission probes found by source reading: graph dependency
    # alone is insufficient. Verify that the independent row contract refuses a
    # catalogue that removes the invoked operand even when its graph edge survives.
    actual={(r['consumer'],r['operand'],r['role']) for r in operands}
    for node,operand,role,ref in (
       ('A1.7','SYNTH_FIX','admitted data','conversion-track.md:328'),
       ('A4.6','X4_READY','atlas or floor','conversion-track.md:602'),
       ('A4.6einit','X4_READY','atlas or floor','conversion-track.md:602'),
    ):
        row=w.CAT['TASK_ASSETS'][node][0]
        omission=w.row_contract_errors(node,[x for x in row if x!=operand],w.DECL,w.N)
        ok=(node,operand,role) in actual and operand in row and any('must bind '+operand+' ' in s for s in omission)
        print('PASS' if ok else 'FAIL',ref,node,operand,role,'omission refuses:',omission)
        if not ok:err.append((node,operand,'omission not refused'))
    # Protected data are separately bound through the typed port contract, not an
    # invented model-subject role. Actual panel identity tests are a production gate
    # obligation, not proven by this graph.
    for f in ('qwen','lfm2','lfm3'):
        n='H_CONFIRM.'+f; x='H_ADMIT.'+f
        ok=any(d['on']==x and d['need']=='pass' for d in w.N[n]['deps'])
        print('PASS' if ok else 'FAIL','protected H panel port',n,x)
        if not ok:err.append((n,x,'missing protected port'))
    # X4 is an actual emitted role/effect artifact, not a Boolean predicate.
    # A renamed/status-only producer cannot satisfy the input even if a broken
    # snapshot is regenerated. Check the source-required exact producer and
    # type plus two independently broken full_check inputs.
    kind='x4_role_weights_qwen'
    x=w.N['X4_READY']
    expected=('Native rebuild','development-safe X4 role/effect weights certificate')
    ok=(x['kind']=='input' and x['producers']==['B12'] and not x['deps']
        and kind in w.DECL['B12']['out'] and w.DECL['X4_READY'].get('ikind')==kind
        and w.CAT['OUTPUT_CLASSES'][kind]==expected
        and w.CAT['INTERFACES']['X4_READY']==(kind,('B12',),(('A4.6','pass'),('A4.6einit','pass'),('INIT.race.einit','pass'))))
    print('PASS' if ok else 'FAIL','exact X4 typed producer and readers',x)
    if not ok:err.append(('X4_READY','wrong actual artifact binding'))
    for mutation in ('status-only','no emitted artifact'):
        g,dl,ct=copy.deepcopy(w.N),copy.deepcopy(w.DECL),copy.deepcopy(w.CT)
        if mutation=='status-only':g['X4_READY']['producers']=['B8.role']
        else:dl['B12']['out'].remove(kind)
        try:
            ct.update(w.derive(g,dl,ct))
            failures=w.full_check(g,dl,ct,None)
            ok=bool(failures) and not any(s.startswith('EXCEPTION') for s in failures) and any('X4_READY' in s or 'B12' in s for s in failures)
        except Exception as exc:
            failures=[str(exc)];ok=False
        print('PASS' if ok else 'FAIL','X4 mutation',mutation,failures[:5])
        if not ok:err.append(('X4_READY',mutation,failures))
    print('Final findings',err)
    return bool(err)
if __name__=='__main__':raise SystemExit(main())
