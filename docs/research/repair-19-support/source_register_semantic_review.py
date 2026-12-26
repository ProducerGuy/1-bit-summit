"""Reviewed source-clause index of exact dependency rows.
Static evidence audit, not a new oracle or automatic approval. Group clauses
were independently read against their concrete row groups. Conditional classes
require actual reviewed operation/operand identity; a scope in the declaration
does not by itself prove the operation's truth.
"""
from functools import lru_cache
from collections import Counter
from pathlib import Path
import csv,sys
ROOT=Path(__file__).resolve().parents[3]
P=ROOT/'docs/plans'
sys.path.insert(0,str(P))
import workflow as w
from source_register_coverage import classify
R='shared-rules.md'
C='conversion-track.md'
M='map-track.md'
out=ROOT/'docs/research/repair-19-support'
def rows(name):return list(csv.DictReader((P/name).open(),delimiter='\t'))
operands={(r['consumer'],r['operand']) for r in rows('reviewed-operands.tsv')}
# Normative reviewed-register law permits a deliberately redundant pass requirement,
# but only if another successful mandatory path entails that same status. A direct
# artifact read, typed input, condition, done, or receipt is never justified this way.
@lru_cache(None)
def pass_ancestry(n):
    result=set()
    for d in w.N[n]['deps']:
        if d['need']=='pass':
            result.add(d['on']);result.update(pass_ancestry(d['on']))
    return result
def redundant(c,t):
    if (c,t) in operands or w.N[t]['kind']=='input': return None
    return next((d['on'] for d in w.N[c]['deps'] if d['need']=='pass' and d['on']!=t and t in pass_ancestry(d['on'])),None)
# Explicit repeated class requirements (the relation itself is defined separately).
classes={
'closure':(R,'2C:51-59;2E:96,103','Every executable task/request/authorization under the closed plan'),
'campaign-use':(R,'2C:51-53,64','Direct exact scoped campaign for each model operation'),
'campaign-roots':(R,'2C:64','Each authorization directly rests on D1,D2,GATE_READY'),
'cond':(R,'2C:62,65-66; conversion-track.md A5:640','D8 exact consumer, approved objective components, or family calibration keyed to frozen start'),
'declared-own-floor':(R,'2C:64; map-track.md B3:264,B11:445,B13:490','Own declared subject floor'),
'direct-own-codec-layout':(R,'2C:75; conversion-track.md A1.2:198,A5:640,A6:650','Strict writer actual family layout and codec'),
'disp':(R,'2C:63','Own disposition consumed once by own receipt'),
'outcome':(R,'2C:63','Own scorer observation; does not block'),
'receipt':(R,'2C:63; conversion-track.md A5:642-644,A4.7:613','Exact scoped receipt at registered boundary'),
'scorer-lock':(R,'2C:64; conversion-track.md A1.3:243-245,A5:639-644,A6:650; map-track.md B13:491','Per-family scoring lock, evaluator, integrity with enumerated exception'),
'strict-file-producer':(R,'2C:75','Actual registered strict-file producers only'),
'archive-producer':(M,'B10:413-414; shared-rules.md X5','Exact archive family and file scope'),
'task-initializer':(R,'2C:65-66; inventory.md 1A:51','Direct verified initializer per actual recipe/stage'),
}
# Clauses, not only headings. Every group was read as the concrete source plus all
# rows of that group. Deliberate repeated templates use the same substantive clause
# (e.g. B11 child role-test pipeline); line numbers in the text can move on amendment.
# Source ranges include the Work/Passes predicates where the Depends-on bullet is
# an abbreviated description.
step={
C+'#2A':('28-43','Trophy evidence; comparator registry -> per-package prep -> non-R preflight -> protocol lock -> evaluator -> matching paired scores. T8 guarded cohort/anchor/predecessor also 2B:55'),
C+'#2B':('49-57','Exact cohort, lineage anchor and predecessor on one ruler; QUAL and immutable FIRST_QUAL; no rung from candidate alone'),
C+'#A1.1':('148-158','X0, candidate parity and fixture, D8 and resolved effective head before teacher'),
C+'#A1.2':('164-202','Independent codec, importer, layout, own RTN and fixture T1c generation'),
C+'#A1.3':('230-245','C55 paired actual binary/ternary archive; item manifest; independent parent protocol; comparator preflight and core versus complete ruler integrity'),
C+'#A1.4':('253-266','Pilot two fixed files: effective parent and one of RTN/covariance/import; D and V_pilot; write and admit before reserve allocation, immutable selection/audit panels'),
C+'#A1.5':('269-295','Effective teacher generation on admitted prompts, descendant screen, exact RTN initializer for pilot gradient verification'),
C+'#A1.6':('306-317','Separate per-protocol F0parent/F0/F0rel, F1 pilot and versioned reserve selection, recovery lock, F2'),
C+'#A1.7':('323-328','Actual parent-bound RTN initializer, backend and synthetic fixtures, pre-data pilot protocol'),
C+'#A2.1':('335-345','Each named release import and parent B1 configuration check, Prism fingerprint'),
C+'#A2.2':('349-355','Generic codec and B1 pinned manifest'),
C+'#A2.3':('359-371','Exact release configuration, effective parent and non-R fixture runtime preflight, own D/parent floor and RTN null comparator'),
C+'#A2.4':('377-384','Independent Prism/Boole fingerprints, optional source pairs, projection pilot and loss admission, exact block-swap files'),
C+'#A3.1':('388-402','Lineage restart and selected stage checkpoint, per-lineage candidate and selected-cohort certificates, recovery lock and separate selector/rung'),
C+'#A3.2':('408-419','Chosen stage-1 checkpoint and T/D/V policy; no ruler selection'),
C+'#A3.3':('425-428','Matched exact early or late start; separate fixed teacher and on-policy ports; pair requires actual valid completed arms'),
C+'#A3.4':('434-436','Admitted Boole projection separate lineage; two stages and chosen checkpoint'),
C+'#A4.1':('444-455','RTN and independent covariance floor, separate scorers, D/V forward and training ladder controls'),
C+'#A4.2':('465-474','P1 analytic start, terminal proxy/fallback, exact parent+two floor files, D-only fixed screen and T calibration'),
C+'#A4.3':('480-496','Exact proxy pin, corpus admission, own verified initializer and generic codec'),
C+'#A4.4':('509-565','Distinct legal starts, fixed KL pilot vs objective-neutral spec, stage and checkpoint certificates, complete-design vs reduced raw lane, cut evidence, independent selector audit'),
C+'#A4.5':('569-579','Exact selector, selected start, immutable independent fresh cohort and request/score distinction'),
C+'#A4.6':('584-602','Typed X4 role, independent shared-start / E_init route, fixed arms, own selector and matched controls'),
C+'#A4.7':('607-613','Prior receipt (not outcome), own reserve version and further candidate selector'),
C+'#A5':('638-646','Each family pin/layout, own prompt/descendant/calibration, parent integrity and exact request artifact; 350M check'),
C+'#A6':('650-656','Per-award exact replay and fresh replica, family/recipe/data/authorization binding, separate scores and predicates'),
M+'#B1':('206-223','Byte inventory evidence and M0'),
M+'#B2':('229-250','B1 tokenizer, independently screened D, admitted data only'),
M+'#B3':('254-264','Candidate-graph parity on FIXTURE, separate production floor from frozen A1.1 and D'),
M+'#B4':('276-291','Own site basis, parent measurement, per-release first view with matching preflight and RTN, S4 join; B4p own result optional'),
M+'#B5':('296-320','Native ledger independent of dictionary; compatible basis for overlay and M2'),
M+'#B6':('326-334','Native labels always, optional model and compatible overlay, no model hypothesis as validation'),
M+'#B7':('341-350','Native exact graph, measured coverage, provisional semantics, validated role-conditioned semantic edges'),
M+'#B8':('358-379','Native discovery, role hypothesis/result, independent D12 locks, distinct site evidence, complete unique ROLE_SET and site universe'),
M+'#B9':('385-394','Compatible all-site evidence, non-site residual ledger, joint causal confirmation and widening, whole-map predicate'),
M+'#B10':('401-414','Per-family parent archive, role/path protocol, own typed exact child X5 and parent paths/atlas, audit scope'),
M+'#B11':('416-445','Own-model child structural floor/read, role discovery+confirmation and inventory+site set, validated wiring and joint closure; parent reference and three damage views'),
M+'#B12':('447-460','One exact validated role, admitted D, effect controls, no unrelated map closure'),
M+'#B13':('470-494','Independent native method freeze; family pin, D, structure, role/site/path locks and emitted certificates; isolated family audit; actual validated wiring and closure'),
}
decisions={'D1':204,'D2':211,'D3':219,'D4':231,'D5':244,'D6':251,'D7':261,'D8':271,'D9':278,'D10':288,'D11':297,'D12':306,'D13':318,'D14':326,'D15':334}
def shared(c,t,h):
    # Explicit shared template semantics; per-family and per-context expansions
    # reviewed by reading all grouped nodes, not by token mention matching.
    if h=='2C':
        if c.startswith(('A3.','A4.Qscreen')):return ('2C:57,65-66; conversion-track.md A3:388-436,A4.2:474','Exact lineage/stage selector, scorer and gated D diagnostic')
        if c.startswith(('REQ.','DISP.')) or c in ('A4.5score','A5.lfm2.score','A5.lfm3.score'):return ('2C:63','Immutable exact request and scorer/disposition binding')
        if c.startswith('AUDITSCORE.'):return ('2C:63; conversion-track.md A5:642; map-track.md B10:414','Audit-only authorization on exact file; own receipt exception')
        if c=='F1p':return ('D2:211; conversion-track.md A1.6:313','Frozen pre-data campaign design')
    if h=='2E' and c=='EVALUATOR':return ('2E:96-101; conversion-track.md A1.3:231-237; D13:318','Approved evaluator installed against versioned scorer contract')
    if h=='3':
        if c in ('RULER_ITEMS','RULER_ITEMS.pub','EXCLUSION_LOCK','EXCLUSION.pub'):return ('3 rule 5:125-127; conversion-track.md A1.3:232-234','Steward item manifest, same exclusion index, opaque identity only')
        if c.startswith(('ADMIT_','CALIB_T','FIXTURE')):
            return ('3 rule 5:127-131; conversion-track.md A1.4:266,A1.5:295,A5:640','Per-corpus exact explicit approved screen/admission; source-only alternatives and distinct descendants/allocated reserve/fixture scopes')
        if c.startswith(('CKPT.','ONGEN.','ONDESC.','TDATA.','RAW_ASM','VA_')):
            return ('2C:65-66; 3 rule 5:127-131; conversion-track.md A1.5:295,A3.3:426,A4.4:520,537,552,A5:640,A6:650','Same-context versioned own student, raw component, own teacher/screen, independently verified descendants with exact purpose')
        if c in ('SCREEN','SCREEN.static'):return ('3 rule 5:125-131','Static and model-assisted screen under exact exclusion reference lock')
        if c.startswith(('CLAIM_CAND.','R_SCORE.','H_','BROAD_CLAIM.','HONLY_CLAIM.')):
            return ('3 rule 11:137','Exact claim registration, independent author scope, screen/admission, candidate/reference and H result, exclusive H_R/H_ONLY evidence')
    if h=='5':return ('5 handoff table X2/X4/X5; map-track.md B10:413-414,B11:445,B12:460','Typed exact strict/released file, scoped role ticket, archive by scored family and artifact')
    if h in decisions:return (f'{h}:{decisions[h]}','Exact decision Blocks obligation; indirect or conditional alternatives checked by plan_blocks_depends.py')
    return None
claims=rows('reviewed-source-claims.tsv')
claim_pairs={(r['consumer'],r['target'],r['relation']):r for r in claims}

def annotation(row):
    c,t,q,src=row['consumer'],row['prerequisite'],row['relation'],row['source']
    cat=classify(row)
    if cat in classes:
        f,l,m=classes[cat];return ('class',f+':'+l,m)
    if q=='pass':
        via=redundant(c,t)
        if via:return ('redundant scheduling',R+':2C:60;7:173','Exact reviewed register plus another unconditional pass route through '+via+'; not an operand or typed input')
    if (c,t,q) in claim_pairs:
        r=claim_pairs[c,t,q]
        hits=[str(i) for i,l in enumerate((P/r['file']).read_text().splitlines(),1) if r['verbatim_phrase'] in l]
        return ('explicit claim',r['file']+':'+','.join(hits),r['verbatim_phrase'])
    if src in step:
        loc,m=step[src];return ('reviewed step group',src+':'+loc,m)
    if src.startswith(R+'#'):
        p=shared(c,t,src.split('#',1)[1])
        if p:return ('reviewed shared group',R+':'+p[0],p[1])
    return ('unsupported',src,'No specific class or step clause grounded')
def main():
    rr=rows('reviewed-dependencies.tsv')
    records=[]
    for r in rr:
        state,citation,rule=annotation(r)
        records.append({**r,'review_status':state,'reviewed_clause':citation,'semantic_rule':rule})
    with (out/'source-register-semantic-review.tsv').open('w') as f:
        writer=csv.DictWriter(f,fieldnames=list(records[0]),delimiter='\t');writer.writeheader();writer.writerows(records)
    print('dependency rows by grounding',dict(Counter(r['review_status'] for r in records)))
    print('unsupported non-redundant rows')
    for r in records:
        if r['review_status']=='unsupported':print(r['consumer'],r['relation'],r['prerequisite'],r['source'])
    print('Important: reviewed step groups are semantic clause review of the listed templates, not a claim that source text proves every actual asset/operation classification or production behavior.')
    print('Exact operand/scope semantic re-review is separately documented by operand_scope_semantic_review.py and its row annotations; no automatic source heading match establishes that layer.')
if __name__=='__main__':main()
