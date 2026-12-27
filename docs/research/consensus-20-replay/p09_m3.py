"""p09 probe 3: operand drops behind the confirmed INV, FR-316, FR-317, FR-326 entries, FR-320's unconditional port, FR-307's reason.
Usage: python3 -I -B p09_m3.py REPO (or the plans folder). Each case must print "refused" with
named errors; exits 1 if any case is ACCEPTED or ends in an EXCEPTION. Writes nothing."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import p09_mutants as M
W = M.setup(sys.argv[1])
run = M.run
def drop_operand(k, x):
    def f(W):
        s, st, ret = W.CAT["TASK_ASSETS"][k]
        W.CAT["TASK_ASSETS"][k] = (tuple(y for y in s if y != x), st, ret)
    return f
for k in ("B11.qwen", "B11.relprism", "B11.relboole"):
    run("INV: %s drops B3 operand, edge kept" % k, drop_operand(k, "B3"))
run("INV: A1.7 drops SYNTH_FIX", drop_operand("A1.7", "SYNTH_FIX"))
run("INV: A4.6 drops X4_READY", drop_operand("A4.6", "X4_READY"))
run("INV: A4.6einit drops X4_READY", drop_operand("A4.6einit", "X4_READY"))
run("FR-316: A4.startP2 drops A4.2", drop_operand("A4.startP2", "A4.2"))
run("FR-317: A4.2 drops ADMIT_D", drop_operand("A4.2", "ADMIT_D"))
run("FR-326: B4p drops B3", drop_operand("B4p", "B3"))
# FR-320: unconditional calibration
def calp(W):
    for d in W.N["A5.lfm2.conv"]["deps"]:
        if d["on"] == "CALIB_T.lfm2": d["need"] = "pass"
run("FR-320: A5.lfm2.conv needs CALIB_T.lfm2 always (graph only)", calp)
# FR-307: done reason swap
def reason(W):
    W.CT["EDGE_POLICY"][("RACE_COMPLETE","A4.startgen")]["reason"] = "VALID_RECORD"
run("FR-307: optional target given VALID_RECORD in contract", reason)
M.finish()
