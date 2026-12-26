#!/usr/bin/env python3
"""Peer-derived science and scheduling regressions. Static/synthetic only."""
import hashlib
import runpy
import sys
from pathlib import Path

plans = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "plans"
w = runpy.run_path(str(plans / "workflow.py"))["simulate"].__globals__
sim = w["simulate"]
check = w["full_check"]
print("workflow SHA256", hashlib.sha256((plans / "workflow.py").read_bytes()).hexdigest())
print("catalogue SHA256", hashlib.sha256((plans / "catalogue.py").read_bytes()).hexdigest())
count = 0

def require(name, condition):
    global count
    if not condition:
        raise AssertionError(name)
    count += 1
    print("PASS", name)

def refuse(name, **args):
    try:
        sim(**args)
    except ValueError as e:
        require(name + ": " + str(e), True)
    else:
        require(name, False)

require("static clean", not check(w["N"], w["DECL"], w["CT"]))
refuse("common map start P6", start_fixtures={"A4.6":"P6"}, selected={"A4.5train":"A4.6"})
refuse("common map start P5", start_fixtures={"A4.6":"P5"}, selected={"A4.5train":"A4.6"})
refuse("common map conflicts START_SEL", start_fixtures={"A4.startsel":"P1","A4.6":"P0cov"}, selected={"A4.5train":"A4.6"})
s = sim(start_fixtures={"A4.6":"P1"}, selected={"A4.5train":"A4.6"})
require("legal common map P1", s.get("A4.6") == "PASS" and s.history[-1]["start_kinds"].get("A4.6") == "P1")
for start, status in [("P0rtn","PASS"),("P0cov",None)]:
    s = sim(start_fixtures={"A4.4arm0":start}, selected={"A4.5train":"A4.4arm0"}, forced={"CALIB_T.lfm2":"BLOCKED"})
    require("family calibration " + start, s.get("A5.lfm2.conv") == status)
for f, award in [("lfm2","T5a"),("lfm3","T5b")]:
    conv = "A5." + f + ".conv"
    first = sim(forced={conv:"TECH"})
    second = sim(prior=first,primary_retries={conv:"registered_remaining_attempt"})
    require(f + " technical first not a successful conversion record",
            first.get(conv)=="TECH" and conv not in first.history[-1]["primary_recipes"])
    require(f + " successful retry", second.get(conv)=="PASS" and second.get(award)=="PASS")
    require(f + " replica keys identify successful retry",
            second.history[-1]["version"] == "v2"
            and conv in second.history[-1]["primary_recipes"]
            and second.bindings["keys"].get("A6.replay."+award)==(conv,"current")
            and second.bindings["keys"].get("A6.fresh."+award)==(conv,"current"))
    first = sim(forced={conv:"BLOCKED"},terminal_first={"DISP."+f:"owner_stop"})
    second = sim(prior=first)
    require(f + " owner stop prohibits later unstarted primary",
            first.get("DISP."+f)=="OPERATIONAL" and second.get(conv) is None)
# Replicas remain reachable from a completed prior primary, without reviving primary jobs.
first = sim()
second = sim(prior=first)
for f, award in [("lfm2", "T5a"), ("lfm3", "T5b")]:
    require(f + " prior successful primary supports fresh and replay replicas",
            first.get("DISP." + f) == "SCIENTIFIC"
            and all(second.get("A6."+mode+"."+award) == "PASS" for mode in ("fresh", "replay"))
            and second.get("A5."+f+".conv") is None)
    require(f + " only admitted shared static data is carried",
            all(first.get(k) == "PASS" and second.inherited.get(k)=="PASS" and second.get(k) is None
                for k in w["PRIMARY_SHARED_STATIC"][f]))
for table,key,val in [
    ("START_PRODUCERS","P6","NO_NODE"),
    ("START_PRODUCERS","P0cov","RTN"),
    ("PRIMARY_RECORDS","lfm2",tuple(x for x in w["PRIMARY_RECORDS"]["lfm2"] if x!="A5.lfm2.conv")),
    ("PRIMARY_RECORDS","lfm2",w["PRIMARY_RECORDS"]["lfm2"]+("NO_NODE",)),
    ("REFERENCE_BY_FAMILY","unknown","RTN"),
    ("START_CALIB_PORTS","NO_NODE","CALIB_T.lfm2"),
    ("OP_ROLE","BOGUS",["dev"]),
]:
    rows=w[table]
    before=rows.copy()
    try:
        rows[key]=val
        errors=check(w["N"],w["DECL"],w["CT"])
        require("policy mutation rejected: "+table+" "+key, bool(errors))
        print("  ",errors[0])
    finally:
        rows.clear()
        rows.update(before)
require("clean after mutation restoration", not check(w["N"],w["DECL"],w["CT"]))
print(count,"checks passed")
