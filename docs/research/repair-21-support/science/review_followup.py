"""Review of the 146 pairs in followup_pending2, tied to that frozen candidate.
Explicit reviewed pairs, not a default or sweeping unaffected stamp.
"""
import json,sys
from pathlib import Path
p=Path(sys.argv[1]);base=Path(sys.argv[2])
d=json.loads((p/'candidate.json').read_text())
pending={x['id']:x for x in json.loads((p/'pending.json').read_text())}
rows=d['register']['disposition']
notes={}
def n(ids,note):
 for i in ids:
  assert i not in notes,i
  notes[i]=('NOT_AFFECTED',note,'')
def c(ids,quote,note):
 for i in ids:
  assert i not in notes and quote in pending[i]['statement'],(i,quote)
  notes[i]=('CORRECTED',note,quote)
# Checklist C-rows: reading/provenance and exact distinct claims.
n([22],"C8's upstream runtime version does not infer how scales were computed or why signs matched.")
n([30],"C112 records S33/PRISM reading completion, not the outside study's scale arithmetic.")
n([66,70],"C51 records WinQ reset/noise reading, not a measured distribution from cosine or a scale-production rule.")
n([77],"C3's model card and configuration reading is independent of scale forensic interpretation.")
n([83,87],"C114 records report delivery and resulting tests; not an identified weight-training history.")
n([141],"C37 records discrete-weight optimization and sampler results; none uses an inferred history of the released model.")
n([164],"C100 records outside project reading, not how its observed BF16-exact values were computed.")
n([195],"C115 records work returned and trial/idea indexing; no assertion of training history or shared scale recipe.")
n([275],"C56's token-window arithmetic is unrelated to BF16 representability or shared-start causality.")
n([289],"C53 marks published recipes read, not one common scale computation or an identified history.")
n([345],"C5 records losses, schedules, code gaps; it does not assert BitDistill embedding or output precision.")
n([469],"C109 records delivery of Batch 2, not its universal knowledge claim or V-as-writer interpretation.")
n([475],"C57 records obtaining ParetoQ table values; none changed.")
n([506],"C102 records paper coverage, not a unique causal mechanism or training trajectory.")
c([560,564,568],"neither history is identified","U4 qualifies the inference: signed and nonnegative scales are compatible with multiple assignment mechanisms and multiple training histories; it does not infer Gaussian group distributions or a generating shared objective from observed endpoints.")
n([599],"C120 indexes the Batch 5 return and new ideas, not a method-of-production assertion.")
n([607,611],"C7 records the independent reproduction study review, not the released scale rule or measured flip mass.")
n([650],"C4 concerns scoring harness and local server support; not production precision of scales.")
n([663],"C31 records reading scale-training and folding papers, not a shared scale procedure or producer history.")
n([704,707],"C77 records four source checks (tied runtime layout, S53 scores, BinaryLLM scale search and BitDistill loss); no claim about unknown training histories or BitDistill head precision.")
n([712,716],"C34 records reading the reasoning-distillation papers, not scale-production, distribution or exact flip-mass claims.")
n([724,727,733],"C62 lists and records the primary papers and their reading completion; the corrections are to separate historical observations/interpretation.")
n([796,800],"C108 records source opening, not a measured group distribution or production algorithm.")
n([824],"C122 records survey, SAGE storage accounting and PV-Tuning prior art; not the categorical knowledge or training claims.")
n([845],"C105 records Batch 1 delivery, not the disputed claims about sign agreement or normalization.")
n([897],"C6 records runtime implementation and caveats, not the observed scales' historical computation precision.")
# Directive-ledger: scope/reception of particular work, not agreement to all its claims.
n([950],"Delivery record explicitly lists verified CAT-Q/ScaleQ results, wrong LR-QAT attribution and unconfirmed sources, none corrected by this BF16/history erratum.")
n([962],"Records compliance with the no-form, no-model-run request, not scale precision.")
n([969],"Records zero-sign convention, wrong score attribution, missing released files. The BF16 history and cross-suite order corrections do not change these.")
n([994,997],"Records report format, placement and disclosure, not the scientific claims withdrawn.")
n([1013],"Explicitly records inability to open outside project, no assertion about the producer's objective.")
n([1021],"Records use of alternate routes, proposal and no runs, not proof of scratch exclusion or residual scaling.")
n([1025],"Records MLX version, wrong demo default and scoring-gap denominator error; new erratum does not address these.")
n([1045],"Records paper table checks, code coverage, task/generic text mix and deployment statement specific to ScaleQ/CAT-Q, not scratch exclusion or a residual symmetry.")
n([1046,1050],"Records distillation paper reading and mismatched prompt controls; not Gaussian covariance or freely trained scales.")
n([1062,1068],"Records delivery/no scripts and incomplete repository reading, not scale or training history.")
n([1083],"Records read ablations and incomplete code; no assertion of BitDistill head precision.")
n([1092],"Records source checks and two abstract-only readings, not universal knowledge retention or V-writer claims.")
n([1151],"Records optimizer/sampler source checks and unresolved data selection, not a released model trajectory.")
n([1200],"Records independently checked EfficientQAT and grouping algebra, not common scale construction or end-to-end history.")
n([1207],"Records markdown format and artifact count, no scientific claim.")
n([1216],"Records LFQ ablation reading and obsolete version coverage, not claims of how a released model was trained.")
n([1246,1249,1253],"Records report format/disclosure only, no disputed scientific claim.")
n([1259,1263],"Records WinQ paper/code facts and limits, not released model scale assignment.")
n([1274],"Records unresolved forensic sources, not a trained/scratch conclusion.")
n([1296,1300],"Records source coverage and definitions, not endorsement of the conditional group-mass estimate as observed.")
n([1311],"Records tool data audit, coverage and omissions, not scale/projection inference.")
# Direct scientific claims: check current statements preserve corrected scope.
n([1413],"Initializer I22 is derived conditional on untested I21 and explicitly warns of reversing useful released signs; it does not infer BF16 computation or shared objective.")
n([1438],"I1 concerns an algebraic reordering and explicit finite-precision certification; not V writing, universal knowledge loss or sign provenance.")
n([1444],"I1 distinguishes exact algebra from finite precision; does not prescribe the three incompatible scale recipes as identical or rank unmatched scores.")
c([1497],"constrains the candidate mechanisms and does not identify the procedure","I20 explicitly states a known pair's fingerprint can only constrain the candidate histories; it does not identify the released body's history or rank mismatched rulers.")
c([1505],"99.997% of scales exactly representable in BF16; this does not identify their computation precision","I20 now states the precise reported proportion and denies computation-precision identification.")
n([1468,1472,1476],"I14 concerns on-policy trial motivation and reported outcomes, not an inferred scale rule, Gaussian group distribution, trained-from-parent history or cross-suite recipe superiority.")
n([1514],"I23 labels target/voice mechanism hypothesis and explicitly says weights and outputs do not establish it. No BF16 compute precision or sign provenance is asserted.")
c([1533],"8% of codes differing from direct rounding in the same basis","I13 uses endpoint difference and the measured code-replacement intervention, not the claimed trained 8%; no V writer or universal knowledge inference.")
n([1551],"I6 proposes a decision-margin objective and labels it untested; not a scratch-exclusion or normalization-symmetry assertion.")
n([1651],"A4.7 cites the dated 52% on-policy forecast, not a particular scale computation or a trained released history.")
n([1844,1880,1883,1887,1891,1899],"Index of research records and registers; not endorsement of an individual disputed inference.")
c([2011],"that reading is not identified by the weights","Rank 11 records the original interpretation of the outside study without identifying the producer's procedure. Its score and dated odds rows do not claim BF16 computation precision.")
c([2015,2018],"which the released weights do not identify","Rank 1 explicitly withdraws the raise based on a trained-sign interpretation and leaves the dated 72% forecast; no Gaussian scale estimate assumed.")
n([2032],"Ranked research item 6 records prior reading and dated forecast; it neither gives BitDistill head precision nor declares all knowledge loss universal. The comparison with the start is a historical judgment, not a matched-ruler result.")
n([2037],"Ranked research item 2 cites ThinkBit's scale-only evidence and historical odds, not a scratch/history or residual scaling proof.")
c([2039,2041,2046,2050],"whether the released file arose from such training is not identified by its weights","Combined discussion qualifies the many-layer hypothesis and training history and keeps the joint odds open; no group distribution, universal knowledge or unique scale recipe asserted.")
n([2070],"Ranked research item 5 concerns optimization evidence and a sign-change budget, not a trained original history.")
n([2075],"Ranked research item 4 states a dated scoped knowledge-route judgment and explicit historical-table denominator; it does not assert universal knowledge loss or no other legal repair.")
n([2086],"Ranked research item 8 records candidate settings and dated forecasts, not all scale recipes sharing this choice or comparative ranking from unmatched rulers.")
n([2093],"Ranked research item 1 concerns tool-data overlap and task-specific loss by harness, not scratch exclusion or normalization.")
c([2102],"its training history is not identified","Rank 2's frozen-sign arm is motivated by compatible snapshot rows; computation precision and training objective are not asserted.")
c([2107],"a forecast, not an identified history","Ranked research item 3 explicitly treats the original end-to-end training probability as a judgment, not exclusion of scratch.")
n([2112],"Ranked research item 7 confines block effects to the measured model and explicitly denies unique cause; no shared scale recipe or released-model history.")
# Research queue rows name actual completed readings and dependent work, not endorsement.
n([2121,2125],"Queue Batch 3 indexes fingerprint, distillation and sign-training readings, not an identified production rule.")
n([2129],"Queue E records ParetoQ/QuEST reading and scope of candidate training settings, not that they share one scale rule.")
n([2135,2138,2144],"Queue G records the specific paper-reading backlog and completion, not the disputed endpoint reasoning or scale precision.")
n([2155],"Queue Batch 1 records tool overlap target and resulting trials, unrelated to scratch exclusion or normalization.")
n([2167,2171],"Queue C records WinQ reading and sign-movement budget scope, no Gaussian or production precision inference.")
n([2174,2178],"Queue A records sources, a question whether the scale statistic is a stored-format convention, and tests to run; not an answer identifying the generating rule.")
n([2194],"Queue D records decisions-paper coverage and planned diagnostic evidence, not training-history or common scale-recipe assertion.")
n([2205,2208,2212],"Queue B records reasoning-distillation research, not claims of universal knowledge loss or exact group distributions.")
n([2216],"Queue I concerns runtime availability and harness facts, not scale computation provenance.")
n([2228],"Queue H names forensics coverage and schedule/count measurements, not their producer's actual computation precision.")
n([2234],"Queue F records prior scale-training and algebraic symmetry studies, not common scale product recipe or matched-ruler comparative claim.")
n([2300],"Queue Batch 2 records topic and resulting trials, not a categorical scientific generalization.")
n([2320],"Queue Batch 4 records topic and resulting trials, not the claim that all scale recipes agree or a known producer history.")
n([2346,2350,2354,2362],"Queue summary of completed reading and remaining runtime reading, not an inference from forensic observations.")
n([2412],"S1 cites tool overlap measurement and names the query threshold analogy, not sign agreement or residual scaling.")
n([2420],"S4's opening-line probe describes counts and explicitly denies inference of external teacher/training data; nothing about BF16 computation or shared start/goal is claimed.")
c([2424],"FP16 storage and BF16 representability measured as separate predicates","S2 explicitly treats representability and storage as separate, and refuses to identify training from the fingerprint.")
n([2431,2437,2445],"M3 lists candidate settings with source conflicts and power requirements; the correction to the claimed common scale construction does not invalidate the separately proposed product arm, and no BitDistill head precision or causal knowledge law underlies it.")
c([2455,2463],"which is compatible with untrained scales but does not identify them","M2 ties the proposed arm to a controlled intervention and keeps snapshot history open; no scale-computation precision inference or unmatched comparison establishes a preferred conversion.")
n([2471],"S4 uses descriptive counts and matched interventions; no opening line or cosine establishes training history.")
n([2492],"M1 records descriptive failure labels, frozen scoring and the four score kinds; it does not identify how stored scales were produced.")
# The I20 correction changed the line's review identity for older pairs.
# Review the previous correction scopes against only the changed BF16 fraction clause and the full I20 row.
n([1495,1498],"I20 reports no QuEST relative validation spread or teacher-strength relation.")
c([1496,1499],"constrains the candidate mechanisms and does not identify the procedure","I20 already states the nonidentification of the fingerprint; the changed BF16 fraction is itself scoped to observed values.")
n([1500],"I20 proposes reading frozen checkpoints, not a function-preserving fold or finite-precision parity claim.")
n([1501],"I20 reports the two releases' nine-point score comparison but does not locate or assign its causal source.")
n([1502],"I20 concerns fingerprints and its own dated 95/60 odds, not the revised rank 2 or combined forecast.")
c([1503],"though a released file does not identify whether it was trained","I20 had already withdrawn the producer history inference; the new BF16 precision qualifier strengthens this.")
n([1504],"I20 uses the independently reported release comparison, not a figure known only from the absent historical plan.")
n([1506],"I20 cites sign/subset facts and same-run total; no taskwise or count decomposition of the 4.09-point gap.")
n([1507,1510],"I20 cites sign-agreement statistics, not the corrected random-displacement growth, benchmark count or 0.8B sign-vs-code measurement.")
n([1508],"No five-benchmark gap decomposition quoted in I20.")
c([1509],"a like or unlike fingerprint constrains the candidate mechanisms and does not identify the procedure","I20 records empirical subset agreement as targets for a comparison, not permission to rechoose signs or an identified training procedure.")
assert set(notes)==set(pending),(set(pending)-set(notes),set(notes)-set(pending))
for i,(outcome,note,quote) in notes.items():
 rows[i].update(outcome=outcome,note=note,quote=quote)
# Keep existing reviewed bindings, add new followup errata by exact hash.
a=d["amendments"]
for e in a["amendments"]:
 if not e["text"].startswith("## Erratum (Repair 21 follow-up):"):continue
 ident="N16-02"
 scope=e["corrects"][0]["statement"]
 a["ledger_bindings"].append({"id":ident,"research":e["research"],"erratum_sha256":e["sha256"],"scope":scope,"reuses":[]})
 if e["research"].endswith("batch-2-findings.md"):
  a["ledger_bindings"].append({"id":"N20-05","research":e["research"],"erratum_sha256":e["sha256"],"scope":"BitDistill embedding precision and B2 categorical/computational claim corrections","reuses":[]})
for b in a["ledger_bindings"]:
 b["reuses"]=sorted(({"file":r["file"],"sha256":r["citation_sha256"],"occurrence":r["occurrence"]}
    for r in rows if r["research"]==b["research"] and r["erratum_sha256"]==b["erratum_sha256"]), key=lambda x:(x["file"],x["sha256"],x["occurrence"]))
(p/"reviewed.json").write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
print("Reviewed",len(notes),"pairs,",sum(n[0]=="CORRECTED" for n in notes.values()),"corrected,",sum(n[0]=="NOT_AFFECTED" for n in notes.values()),"unaffected")
