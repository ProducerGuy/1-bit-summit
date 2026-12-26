"""Direct review of live text against the repair's operative rulings."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
r=lambda path:(ROOT/path).read_text()
s=r("docs/plans/shared-rules.md");c=r("docs/plans/conversion-track.md");m=r("docs/plans/map-track.md")
p=r("PLAN.md");i=r("docs/plans/inventory.md");q=r("docs/specs/s1-tool-data-screen.md")
historical=r("docs/research/batch-15-findings.md")
cases={
 "N18-03 live B11 D-only and historical qualification": all(x in m.split("#### B11.",1)[1].split("#### B12.",1)[0] for x in ("D-only importance weighting","section 2D is descriptive","superseded")),
 "N18-03 research erratum covers 2D": "section 2D reserve evidence" in historical and "reserve" in historical.split("section 2D reserve evidence",1)[1],
 "N18-03 handoffs D only": "Hand-offs X3 and X4 are built from D only, never from R, H or V." in s,
 "FR-323 three required screening gate cases": "three exclusion-index cases" in s and "positive controls" in s,
 "FR-319 register source doctrine": "reviewed-dependencies.tsv" in s,
 "FR-334 H13 explicitly unregistered": "H13, bits follow redundancy (unregistered hypothesis)" in p and "not strict under D4" in p,
 "FR-330 citations and errata before build": "python3 docs/plans/research_citations.py" in s and "not the truth of the source" in s,
 "FR-315 matched fixed corpus control": "A3.3early.fixed" in c and "A3.3late.fixed" in c and "same teacher-distribution loss" in c,
 "FR-328 no post-score defaults": "A4.3" in c and "defaults" in c.split("#### A4.2",1)[1].split("#### A4.3",1)[0],
 "FR-329 transfer label": "not-worse test pass" in c.split("### 2C.",1)[1].split("## 3.",1)[0],
 "FR-324 actual semantic proof": "B7validate" in m and "wirecheck" in m,
 "FR-325 parent lock": "F0parent" in c and "need not wait for any conversion" in m,
 "FR-326 matched-rank PCA classified": "dictionary-fit operations" in m.split("#### B4.",1)[1].split("#### B5.",1)[0],
 "FR-327 named audit approval": "AUDIT_ONLY_AUTH" in s,
 "FR-317 X4 handoff requires actual B12 package": all(x in next(line for line in s.splitlines() if line.startswith("| X4 |")) for x in ("check 4 validates that role (B8)","B12 emits its complete compatible X4 evidence package")),
 "FR-321 comparator registry precedes challenger campaign": "before the relevant challenger development campaign begins" in next(line for line in i.splitlines() if line.startswith("| LFM T6 comparators |")),
 "FR-317 raw and independently verified answers do not require teacher targets": "Raw and independently verified-answer objectives use their own registered component contract; no parent answer is required there." in i,
 "FR-312 plain-route fixtures retain registered foundations": s.count("with every map-track task beyond the registered B1/B2/B3 foundations failed")==2 and "with every map-track task failed" not in s,
}
for k,v in cases.items(): print("PASS" if v else "FAIL",k)
print(f"{sum(cases.values())}/{len(cases)} text anchors passed; semantic review separate")
raise SystemExit(not all(cases.values()))
