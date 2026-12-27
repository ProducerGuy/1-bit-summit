"""Manual review of the 129 pairs listed in refresh3/pending.tsv.
IDs are row indices in that exact frozen candidate, not a future census.
Each entry below is a disposition of the registered correction in context.
"""
import json,csv,sys,hashlib
from pathlib import Path
p=Path(sys.argv[1])
d=json.loads((p/"candidate.json").read_text())
rows=d["register"]["disposition"]
pending={int(x["ID"]):x for x in csv.DictReader((p/"pending.tsv").open(),delimiter="\t")}
notes={}
def n(i,note):
 assert i not in notes
 notes[i]=("NOT_AFFECTED",note,"")
def c(i,quote,note):
 assert i not in notes, i
 assert quote in pending[i]["statement"], (i,quote)
 notes[i]=("CORRECTED",note,quote)
n(207,"U3 concerns proxy-score agreement and development validation; the erratum concerns a byte-header acquisition helper and U3 does not use that helper.")
n(547,"U4 states fingerprint hypotheses and holds training history open, not the rank 2 or combined forecast.")
n(351,"The absence of documented methods is an inspection finding, not a claim of kernel-training history or an odds adjustment.")
n(564,"The reported 27B comparison is within one size and format and names no method; it does not use an earlier ternary release's convolution storage to infer training.")
n(538,"The two matched-format releases report different scores but no method. This is not a kernel ablation or a kernel-odds claim.")
for i,scope in [(70,"Qwen card and configuration reading"),(625,"harness and local-server support"),(859,"which runtime paths have been opened"),(19,"the MLX version loading a type"),(262,"update window and processed token count"),(700,"paper reading completion"),(153,"the forensic project reading queue, not acceptance of a training-history claim"),(26,"paper reading provenance"),(577,"receipt of the Batch 5 report")]:
 n(i,f"C row records {scope}. The rank 2 forecast rollback does not change this.")
n(93,"C139 names the binary format/graph contract; the historical range helper is not its validator.")
n(844,"C153 records delivery of Batch 11 and the scope of its figures/development/source tasks; no claim that the range helper is a complete validator.")
n(273,"Bibliographic identification of the sixth whitepaper does not infer a training sequence or kernel effect.")
# C9 header reader. Relevance of broad batch citations is checked separately.
for i,scope in [(644,"filing typography"),(645,"histogram quantiles"),(646,"cage gradient asymptotics"),(647,"benchmark retention and two Liquid AI score sources"),(648,"cage dual-value magnitude growth"),(649,"transfer retention difference"),(651,"DF-SSM's overall bit count"),(652,"S9 figure-viewing scope"),(653,"tokenizer IDs and the transfer event"),(654,"location of Batch 12 recovery results"),(655,"statistical power heuristics"),(658,"S5 experiment size, repository reading, and filing"),(659,"source list length and rounding-scale errors"),(662,"KL score-pair bins and power arithmetic"),(663,"KL close-pair table and missing pointer"),(664,"exact-decimal score bands"),(665,"Pipette packing variance versus repeated scoring"),(666,"S191 gap-band proportions"),(667,"noise sensitivity versus a measured selection threshold"),(671,"different precision-mix rate, below-chance scoring and papers' scores"),(672,"the low-bit results of two papers")]:
 n(i,f"C9 is a parameter-header and byte-layout acquisition record; this correction is about {scope}, not a counts or parser claim it uses.")
for i in (650,673):
 c(i,"with the strict header rules of `docs/plans/map-track.md`, B1 item 2","The operative method is B1, not a historical partial parser; the exact accepted fixture path is also named.")
c(656,"Its strict range-response checks do not imply strict header validation","Explicitly separates the historical HTTP helper from admitted validation, and C9 forbids adopting it unmodified.")
for i in (657,660,661):
 c(i,"is not ready for use: it is unsafe for adoption without repair","The Batch 13 range-reader is expressly marked unsafe, with strict fixtures and production byte checks as the method.")
for i in (668,669):
 c(i,"its offset, shape and width checks are partial","The Batch 14 reader's comparison is distinguished from header validation; the following sentence forbids unmodified adoption.")
# The batch-7 combined erratum contains a staging pin correction. C9 requires the pin.
c(670,"Pin both the repository commit and the weight file's hash.","The compared earlier revision is not staged evidence; the future byte inventory must pin and verify the exact file. No claim of three models, a column-factor range or a benchmark coverage count.")
# Directive ledger records report receipts and disclosed scope, not current forecasts.
for i,scope in [(919,"method and table checking, including what was not confirmed"),(930,"the required single document and no-runs conditions"),(977,"the admitted non-reading of the outside project"),(987,"the runtime merge/date and historical within-run score gap"),(1119,"the no-runs requirement and the remaining read gaps"),(1144,"the addendum's new routes and unfinished source reading"),(1208,"report delivery and its incomplete reading")]:
 n(i,f"The directive-ledger entry records {scope}. The added erratum changes neither this delivery record nor a method required in it.")
n(1346,"I22 proposes a latent-magnitude initializer motivated by a displacement model and explicitly untested; the rank 2 forecast rollback is not its evidence.")
n(1394,"I20 reads the tied snapshot as compatible with multiple histories and expressly rejects identification; its S5 comparison motivation and own historical probabilities do not assert the withdrawn rank 2 forecast.")
n(1439,"I23 keeps voice/target differences as a hypothesis and requires matched controls. Rank 2 scale-only forecast's rollback does not price or identify the I23 hypothesis.")
for i,scope in [(1294,"filing edits"),(1295,"patent histogram quantiles"),(1296,"gradient discrepancy asymptotics"),(1297,"baseline benchmark sets and distinct distillation reports"),(1298,"dual beyond the top weight growth"),(1299,"transfer retention subtraction"),(1300,"header-parser qualification"),(1301,"DF-SSM gross bit count"),(1302,"C9 parser adoption"),(1303,"published low-bit paper counts, column factors and exact pin"),(1304,"3-bit mixture, below-chance scores and low-bit measurements"),(1305,"number of paper/model results"),(1306,"historical header checks")]:
 n(i,f"I29 is a strict binary all-tensor format rationale and kernel/gain experiment, not a claim of {scope}. Its layout and kernel odds do not use the corrected result.")
c(1307,"This is not a controlled ablation or an identified training sequence","I29 does not take a later publication as a second training pass or any proof of changed targets.")
c(1308,"historical 40% judgment before the withdrawn 40%-to-30% change","The odds change is visibly withdrawn; the earlier judgment is not an observed effect.")
c(1309,"differ in their stated storage of convolution, recurrence and normalization tensors","I29 states the observed release configuration and explicitly denies a controlled ablation; it gives no IQ3 rate.")
n(1500,"Conversion cites C140's format/strict graph additions; the Batch 11 reader is an acquisition artifact and not a layout rule or a validator.")
n(1780,"This is an index of research records and registers for both plans, not validation of the range reader.")
n(1815,"This is an index of research records and registers, and does not quote a scale-only or joint forecast.")
n(1839,"This is an index of the historical research, not an inference that a kernel training sequence was measured.")
n(1943,"Run 1's correction concerns a rich-format release pair and a sign-training forecast; it explicitly denies retraining identification and does not price kernel retention.")
c(2004,"53% | The dated forecast before the later unsupported two-point raise","Rank 2 returns to the dated forecast and states the reason the 55% increase is withdrawn.")
c(2005,"its training history is not identified","Rank 2 now confines the tied matrix claim to compatible sampled snapshot rows and withdraws the odds increase tied to the assumed training history.")
n(2006,"Rank 2 uses the dated Batch 5 research forecast, not a numerical measurement from the absent earlier plan copy.")
c(2007,"compatible with plain rounding; its training history is not identified","The snapshot-compatible reading motivates an experiment, not an identified mechanism.")
n(2008,"Rank 2 is a sign-frozen scale-training hypothesis; it does not use the PRISM 7B third-outcome rate.")
c(1951,"whether the released file arose from such training is not identified by its weights","The premise required to extrapolate the binary start result is expressly unknown.")
n(1952,"The combined historical forecast paragraph describes sign training and the stated supports, not M1/S4 failure categories or the compensating-start node.")
n(1953,"No MBPP retention ratio is quoted in this paragraph.")
n(1954,"The paragraph does not assign invalidity from below-chance scores or identify a repair from a margin.")
n(1955,"The paragraph does not state the flip-mass scale ratios or use the disputed 65/67 forecast as a newly inferred estimate.")
c(1956,"whether the released file arose from such training is not identified by its weights","A matching snapshot is not an observed training trajectory.")
n(1957,"No block substitution is interpreted causally, and no algebraic folding is used here.")
n(1958,"No QuEST spread is quoted.")
c(1959,"motivating a controlled sign-search hypothesis, not a free-choice guarantee","This adopts the fingerprint's hypothesis status instead of identifying an original cause.")
n(1960,"No larger-teacher trend or QuEST spread is stated.")
c(1961,"which motivates, but does not establish, the many-layer hypothesis","The extrapolation remains a hypothesis; no folding exactness or uniquely required repair asserted.")
n(1962,"The paragraph does not establish bit-identical symmetry from real arithmetic.")
n(1963,"No block-location result or cause of Boole's score difference is claimed.")
n(1964,"No list or number of differing benchmark outcomes is quoted.")
n(1965,"No count of agreeing benchmark scores, displacement growth or sign-reversal rate from the ternary 0.8B study is quoted.")
n(1966,"No taskwise share of the 4.09 point gap is claimed.")
c(1967,"motivating a controlled sign-search hypothesis, not a free-choice guarantee","The near-coin signs motivate a controlled hypothesis without identifying free signs or a procedure.")
n(1968,"No benchmark agreement count or displacement magnitude rate is used.")
n(1969,"No covariance projection formula is stated.")
n(1970,"No flip-price sign, cage projection distance, or tied bit-budget figure is stated.")
c(1971,"for one neuron with sign weights almost every solution is isolated and training finds rare connected ones","The next clause explicitly calls the many-layer extrapolation a hypothesis and does not identify the released pattern as trained.")
n(1972,"No information-bound or raw-bit information fraction is quoted.")
n(1973,"No Spectra ratios or paper acquisition order claimed.")
n(1974,"No AF1 Gemma teacher-relative retention is quoted.")
n(2011,"The Boole and PrismML published percentages are attributed to their maker's own run, not a causal block damage diagnosis.")
n(1985,"Rank 10 discusses published work and a pending pin, not use of the historical header script.")
c(1986,"C18 remains open for the exact staging pin","Both the exact staging pin and the count of papers/models are scoped correctly; no column factor or benchmark coverage is asserted.")
c(1987,"two published papers (four models)","Count and pin are corrected; neither the mixture rate nor above-chance assumption is claimed.")
c(1988,"two published papers (four models); DF-SSM keeps 69% on one task with an 8-bit embedding","Correct paper/model count and explicit one-task embedding caveat.")
n(1989,"Rank 10 does not endorse a historical byte reader.")
c(1926,"run 2 returns to the earlier 53%, with the later 55% kept as a historical judgment only","Rank 11 reflects the rollback and leaves the historical judgment intact.")
c(1927,"that reading is not identified by the weights","Rank 11 directly qualifies the training-history reading, and revises the forecast that depended on it.")
n(1928,"Rank 11's 3.3 point slice and 6.2 within-run gap are attributed to the outside studies in the comparison, not estimates from the absent plan copy.")
c(1929,"that reading is not identified by the weights","No location of slack or known original training history assigned from the released snapshots.")
n(1930,"Rank 11 does not use the PRISM 7B third-outcome rate.")
for i,scope in [(2238,"the queue's ordering and remaining kernel reading"),(2038,"recipe and recall article reading status"),(2111,"the outside forensics material opened and its trial roles"),(2100,"harness and runtime facts only")]:
 n(i,f"The research queue states {scope}, not the rank 2 or combined forecast.")
n(2142,"This heading describes the order of previously agreed batches, not reader validity.")
n(2294,"The S4 probe describes opening-line counts and explicitly denies a training-history inference; the scale-only forecast is not used.")
n(2297,"S2's proposed fingerprint is descriptive and does not claim the historical training trajectory, scale-only odds or joint odds.")
n(2315,"M3 records candidate training settings and D6 confirmation; the rank 2 forecast rollback is not used to choose arms.")
n(2331,"M2 treats matching snapshots as compatible with untrained scales but not identifying them; its arm is from S4 intervention, not a rank 2 odds threshold.")
n(2338,"S4 is a descriptive damage and intervention trial; no rank 2 forecast or presumed tied-matrix history selects an arm.")
n(2358,"M1 is a descriptive scoring and failure split; the historical forecast is not an admission condition.")
assert set(notes)==set(pending),(set(pending)-set(notes),set(notes)-set(pending))
for i,(outcome,note,quote) in notes.items():
    assert rows[i]["outcome"]=="PENDING"
    rows[i].update(outcome=outcome,note=note,quote=quote)
# Bindings retain their accepted scope; only the explicitly checked citation
# census changes their reuse identities. Add the three new corrections.
a=d["amendments"]
for research,ident,scope in [
 ("docs/research/batch-11-second-reviewer.md","N18-02","Historical range reader is not a validator"),
 ("docs/research/bonsai-2-5-whitepaper-notes.md","N16-02","Training-history and kernel-forecast scope"),
 ("docs/research/batch-5-comparison.md","N16-02","Rank 2 forecast rollback and historical joint estimate"),
]:
    new=[e for e in a["amendments"] if e["research"]==research and "(Repair 21)" in e["text"].splitlines()[0]]
    if not new: # two other named repair labels
        new=[e for e in a["amendments"] if e["research"]==research and "repair" in e["text"].splitlines()[0].lower()]
    assert len(new)==1,(research,[e["text"].splitlines()[0] for e in new])
    a["ledger_bindings"].append({"id":ident,"research":research,"erratum_sha256":new[0]["sha256"],"scope":scope,"reuses":[]})
for b in a["ledger_bindings"]:
    b["reuses"]=sorted(({"file":r["file"],"sha256":r["citation_sha256"],"occurrence":r["occurrence"]}
        for r in rows if r["research"]==b["research"] and r["erratum_sha256"]==b["erratum_sha256"]),
        key=lambda x:(x["file"],x["sha256"],x["occurrence"]))
(p/"reviewed.json").write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
print("Reviewed",len(notes),"pairs,",sum(n[0]=="CORRECTED" for n in notes.values()),"corrected,",sum(n[0]=="NOT_AFFECTED" for n in notes.values()),"unaffected")
