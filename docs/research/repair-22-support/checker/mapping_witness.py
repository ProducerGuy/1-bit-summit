"""Planning-only mapping witness: execute from a fresh process against a specified checkout.
No model, protected data, or production gate is executed. --baseline records known defects.
"""
from __future__ import annotations
import argparse
from copy import deepcopy
from pathlib import Path
import sys

ap = argparse.ArgumentParser()
ap.add_argument("checkout", type=Path)
ap.add_argument("--baseline", action="store_true")
a = ap.parse_args()
plans = a.checkout.resolve() / "docs" / "plans"
sys.path.insert(0, str(plans))
import workflow as w

n = errors = 0
def check(label, ok, details=""):
    global n, errors
    n += 1
    errors += not bool(ok)
    print(("PASS" if ok else "FAIL"), label, repr(details))

floors = {
    "qwen": "B3", "relboole": "B3", "relprism": "B3",
    "lfm2": "B13.lfm2.struct", "lfm3": "B13.lfm3.struct",
}
def pass_edges(node):
    return {d["on"] for d in w.N[node]["deps"] if d["need"] == w.P}

pending = {x: w.BLOCKED for x in ("D3", "D5", "D15")}
optional_pending = {x: w.BLOCKED for x in ("B4p", "B7cov", "B7sem")}
s = w.simulate(decisions=pending)
readers = ("B8.first", "B8.site", "B13freeze")
parents_ready = ("F0parent", "RTN", "X2_FILE", "RULER_INTEGRITY_CORE")
audits_ready = ("AUDITSCORE.qwen", "X5", "B10model.qwen", "MAP-CHILD.qwen")
not_ready = ("F0", "T2", "T4", "AUDITSCORE.lfm2", "AUDITSCORE.lfm3")
native = ["B6native"] + ["B13." + f + ".disc" for f in ("lfm2", "lfm3")] + ["CHILD." + c + ".disc" for c in floors]

if a.baseline:
    check("P1 original native discovery independent but no declared port",
          all(w.simulate(forced=optional_pending).get(k) == "PASS" for k in readers)
          and not hasattr(w, "OPPORTUNISTIC_MAP_READS"))
    check("P3 original contradiction: mandatory family dictionary instruction, native routes cannot fit",
          "Train attention and MLP dictionaries from the LFM parent's own activations" in (plans / "map-track.md").read_text()
          and all("dict" not in w.DECL[k]["ops"] for k in native))
    check("P4 original unrelated lock blocks audit-only route",
          all(s.get(k) == "PASS" for k in parents_ready)
          and all(s.get(k) != "PASS" for k in audits_ready), {k:s.get(k) for k in parents_ready+audits_ready})
    for child, p in floors.items():
        k, own = "B10model." + child, "CHILD." + child + ".struct"
        check("P7 original missing direct floor bindings " + child,
              own not in pass_edges(k) and p not in pass_edges(k) and p not in w.CAT["TASK_ASSETS"][k][0])
else:
    check("Final local full static check", not w.full_check(w.N,w.DECL))
    check("Final local complete register grounding check", not w.register_grounding_errors())
    s0 = w.simulate(forced=optional_pending)
    check("P1 native/discovery/freeze readiness while measurements pending",
          all(s0.get(k) == "PASS" for k in readers) and all(s0.get(k) != "PASS" for k in optional_pending),
          {k:s0.get(k) for k in readers + tuple(optional_pending)})
    for reader, ports in w.OPPORTUNISTIC_MAP_READS.items():
        for producer, kind, mode in ports:
            for need in (w.P, w.D):
                g = deepcopy(w.N)
                g[reader]["deps"].append({"on":producer,"need":need})
                wanted = f"oracle: nonblocking mapping reader {reader} must not depend on {producer}"
                check(f"P1 no-dependency oracle ({need}) {reader}/{producer}", wanted in w.extra_rules(g,w.DECL,w.CT))
    port = w.OPPORTUNISTIC_MAP_READS
    for reader, replacement in (
        ("B13freeze", (("B4p","parent_measurement_qwen","evidence"),)),
        ("B8.site", (("B7sem","wiring_coverage_qwen","evidence"),)),
        ("B8.first", ()),
    ):
        old = port[reader]
        try:
            port[reader] = replacement
            wanted = f"OPPORTUNISTIC_MAP_READS disagrees with the reviewed domain for {reader}"
            check("P1 known-name port mutation " + reader, any(wanted in x for x in w.full_check(w.N,w.DECL)))
        finally:
            port[reader] = old
    check("P3 eight native signatures exclude dictionary fit and model-assisted labels",
          all(not (w.DECL[k]["ops"] & {"dict","labelModel"}) and "LABEL_TOOL" not in pass_edges(k) for k in native))
    check("P3 all five separate B11 gauge templates retain dictionary and intervention work",
          all({"dict","interv"} <= w.DECL["B11."+c]["ops"] for c in floors))
    # Inject an unauthorized dictionary operation into each native signature; the independently reviewed catalogue must object.
    for k in native:
        dl = deepcopy(w.DECL); dl[k]["ops"].add("dict")
        got = w.catalogue_rules(w.N,dl,w.CT)
        check("P3 unauthorized dictionary operation " + k,
              any(f"catalogue: the signature of {k} differs in operations" in e for e in got), got[:1])
    check("P4 independent audit route, counted and LFM claims remain pending",
          all(s.get(k) == "PASS" for k in parents_ready+audits_ready)
          and all(s.get(k) != "PASS" for k in not_ready), {k:s.get(k) for k in parents_ready+audits_ready+not_ready})
    refused = w.simulate(decisions={**pending,"AUDIT_ONLY_AUTH":w.BLOCKED})
    check("P4 no audit-only authority, no independent audit or child closure",
          all(refused.get(k) != "PASS" for k in ("AUDITSCORE.qwen","MAP-CHILD.qwen")))
    check("P4 Qwen has F0parent and no unconditional receipt; family audits own receipt only",
          "F0parent" in pass_edges("AUDITSCORE.qwen") and "F0" not in pass_edges("AUDITSCORE.qwen")
          and not any(d["need"] == w.RC for d in w.N["AUDITSCORE.qwen"]["deps"])
          and all({d["on"] for d in w.N["AUDITSCORE."+f]["deps"] if d["need"]==w.RC} == {"RECEIPT."+f}
                  for f in ("lfm2","lfm3")))
    g = deepcopy(w.N)
    g["AUDITSCORE.qwen"]["deps"].append({"on":"F0","need":w.P})
    check("P4 restoring counted F0 gate fails explicit no-wait oracle",
          "oracle: AUDITSCORE.qwen must not wait for F0" in w.extra_rules(g,w.DECL,w.CT))
    for child, p in floors.items():
        k, own = "B10model."+child, "CHILD."+child+".struct"
        check("P7 exact direct floor handles and separate primary floor " + child,
              {own,p} <= pass_edges(k) and {own,p} <= set(w.CAT["TASK_ASSETS"][k][0])
              and w.DECL[k]["floor"] == own)
        for operand in (own,p):
            g = deepcopy(w.N)
            g[k]["deps"] = [d for d in g[k]["deps"] if d["on"] != operand]
            expected = f"catalogue: {k} must read {operand} through its own direct pass edge"
            check("P7 individual floor edge deletion " + k + "/" + operand,
                  expected in w.extra_rules(g,w.DECL,w.CT))
        dl = deepcopy(w.DECL); dl[k]["floor"] = p
        got = w.catalogue_rules(w.N,dl,w.CT)
        check("P7 swapped primary floor " + k,
              any(f"catalogue: the signature of {k} differs in floor" in e for e in got), got[:1])

print(f"{n-errors}/{n} checks. {'Frozen baseline defect reproduction' if a.baseline else 'Mapping lane planning witness'}. No model run.")
print("No artifact-instance receipt admission, frozen-manifest access, archive-prefix replay, or production gate is simulated here.")
sys.exit(1 if errors else 0)
