"""Independent synthetic wiring probes; no models loaded."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "docs/plans"))
import workflow as w

def passed(s, *nodes):
    return all(s.get(n) == "PASS" for n in nodes)

def absent(s, *nodes):
    return all(s.get(n) is None for n in nodes)

def run_tests():
    cases = [
        ("parent-only protocol and benchmark paths independent of strict format and conversion rulings",
         {"forced": {"A1.2layout": w.BLOCKED}, "decisions": {"D3": "FAIL", "D5": "FAIL", "D15": "FAIL"}},
         lambda s: passed(s, "F0parent","A1.3parent","RULER_INTEGRITY_CORE","B10parent")
         and absent(s, "F0","RTN","A4.1cov","A4.5score")),
        ("truthful reduced lane runs with full race inputs pending, not a T3 award",
         {"forced": {"A1.5": w.BLOCKED, "A4.3": w.BLOCKED}, "selected": {"A4.5train": "A4.4armReduced"}},
         lambda s: passed(s,"A4.rawspec","INIT.rawReduced","A4.4armReduced","A4.4rawsel","A4.5train","A4.5score")
         and absent(s,"RACE_COMPLETE","T3")),
        ("native roles and family-map freeze do not wait for optional labelling or dictionary basis",
         {"forced": {"LABEL_TOOL": w.BLOCKED, "B4.basis": w.BLOCKED}},
         lambda s: passed(s,"B6native","B8.first","B13freeze","B13.lfm2.struct","B13.lfm3.struct")
         and absent(s,"B6model","B4p")),
        ("causal wiring failure cannot be substituted by structural coverage with maximal other progress",
         {"forced": {"B7validate":"FAIL","B13.lfm2.wirecheck":"FAIL","CHILD.qwen.wirecheck":"FAIL"}},
         lambda s: passed(s,"B7native","B7cov","B5native","B13.lfm2.struct","CHILD.qwen.struct")
         and absent(s,"MAP-WIRING","MAP-CLOSED","MAP-LFM2","MAP-CHILD.qwen")),
        ("P2 cannot start from unrelated surviving generator when P1 failed",
         {"forced": {"A4.2":"FAIL"}},
         lambda s: absent(s,"A4.startP2") and passed(s,"RTN","A4.1cov","A4.startgen")),
        ("complete design cannot finish while P6 pending",
         {"forced": {"A4.startP6":w.BLOCKED},"selected":{"A4.5train":"A4.4armReduced"}},
         lambda s: absent(s,"RACE_COMPLETE","T3") and passed(s,"A4.5score")),
        ("comparator preflight failure leaves candidate scoring valid",
         {"forced": {"T6_PREFLIGHT.qwen":"FAIL","T6_PREFLIGHT.lfm2":"FAIL"}},
         lambda s: passed(s,"A4.5score","A5.lfm2.score","A5.lfm3.score")
         and absent(s,"T6","T6-LFM2","T6_LOCK.qwen","T6_LOCK.lfm2")),
        ("on-policy and fixed recovery controls are independent until the exact matched record",
         {"forced": {"A3.3early":w.BLOCKED,"A3.3late.fixed":w.BLOCKED}},
         lambda s: passed(s,"A3.3early.fixed","A3.3late")
         and absent(s,"A3.3match.early","A3.3match.late")),
        ("a calibrated winner needs each family's own admission, no cross-family substitute",
         {"forced": {"CALIB_T.lfm2":w.BLOCKED},"selected":{"A4.5train":"A4.4arm0"},
          "start_fixtures":{"A4.4arm0":"P0cov"}},
         lambda s: passed(s,"FIRST_QUAL","F2","A5.lfm3.conv") and absent(s,"A5.lfm2.conv","A5.lfm2.floor","A5.lfm2.score")),
        ("an uncalibrated RTN winner has no family calibration dependency; covariance floor still waits",
         {"forced": {"CALIB_T.lfm2":w.BLOCKED},"selected":{"A4.5train":"A4.4armReduced"}},
         lambda s: passed(s,"F2","A5.lfm2.conv","A5.lfm2.score","A6.fresh.T5a") and absent(s,"A5.lfm2.floor")),
        ("failed exclusion lock emits no admitted data or real-data training component; synthetic fixtures remain lawful",
         {"forced":{"EXCLUSION_LOCK":"FAIL"}},
         lambda s: absent(s,*[n for n in w.N if "ADMIT" in n or n.startswith(("TDATA.","CALIB_T")) or n=="V_READY"])
         and passed(s,"SYNTH_FIX","A1.7","F0parent")),
        ("weight-only start generation does not wait for the activation-calibration port",
         {"forced": {"CALIB_T":w.BLOCKED}},
         lambda s: passed(s,"A4.startgen.weight","RTN","A4.5score") and absent(s,"A4.startgen")),
        ("C55 paired correlation refuses a technical score failure, not merely a poor score",
         {"forced":{"A1.3tern":"TECH"}},
         lambda s: absent(s,"C55_CORR") and passed(s,"A1.3parent","A1.3rel.prism","A4.5score")),
        ("C55 and T0 cannot substitute a valid ternary score for an absent binary archive",
         {"forced":{"A1.3rel.prism":"TECH"}},
         lambda s: absent(s,"C55_CORR","RULER_INTEGRITY","T0") and passed(s,"A1.3tern","A1.3parent","A4.5score")),
        ("matched control comparison cannot count a failed control as a scientific measurement",
         {"forced":{"A3.3early.fixed":"FAIL","A3.3late":"FAIL"}},
         lambda s: absent(s,"A3.3match.early","A3.3match.late")
         and passed(s,"A3.3early","A3.3late.fixed","A4.5score")),
        ("LFM layout failure blocks family conversion, packing, replica eligibility, but not independent family audit",
         {"forced": {"A5.lfm2.layout": "FAIL"}},
         lambda s: passed(s,"A5.lfm3.conv","B13.lfm2.struct","B13.lfm2.gen")
         and absent(s,"A5.lfm2.conv","A5.lfm2.floor","A6.fresh.T5a")),
    ]
    fails=0
    for label, kw, check in cases:
        try:
            s=w.simulate(**kw)
            ok=check(s)
        except Exception as e:
            ok=False
            print("  refusal/error:",type(e).__name__,str(e))
        print(("PASS" if ok else "FAIL"),label)
        if not ok:
            fails+=1
    print(f"{len(cases)-fails}/{len(cases)} independent cases")
    return fails
if __name__=="__main__":
    raise SystemExit(bool(run_tests()))
