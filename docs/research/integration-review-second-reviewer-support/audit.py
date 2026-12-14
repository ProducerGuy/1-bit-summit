#!/usr/bin/env python3
"""Read-only snapshot audit. Run: python3 audit.py path/to/cc9c583.zip"""
import sys, zipfile, json, hashlib, tempfile, subprocess
from pathlib import Path
p=Path(sys.argv[1])
with zipfile.ZipFile(p) as z:
    assert z.comment.decode()=="cc9c583bdb3f14f7b91c41bebdefa10dcb81b5a5" and z.testzip() is None
    root=z.namelist()[0]
    f={n[len(root):]:z.read(n) for n in z.namelist() if not n.endswith("/")}
print("Snapshot SHA256",hashlib.sha256(p.read_bytes()).hexdigest())
with tempfile.TemporaryDirectory() as td:
    s=Path(td)/"workflow.py";s.write_bytes(f["docs/plans/workflow.py"])
    run=subprocess.run([sys.executable,"-I",str(s)],check=True,capture_output=True,text=True)
    assert s.with_name("workflow.json").read_bytes()==f["docs/plans/workflow.json"]
    assert run.stdout.strip()==f["docs/plans/workflow_check.txt"].decode().strip()
    print("Workflow and recorded output byte-identical (stdout modulo surrounding whitespace).")
g=json.loads(f["docs/plans/workflow.json"])
def anc(n):
    out=set(); todo=[d["on"] for d in g[n]["deps"]]
    while todo:
        x=todo.pop()
        if x not in out:
            out.add(x);todo.extend(d["on"] for d in g[x]["deps"])
    return out
def dep(n):
    return {d["on"]:d["need"] for d in g[n]["deps"]}
ra={k for k,v in g.items() if v["kind"]=="authorization"}
mt=[k for k,v in g.items() if v["runs_model"]]
assert len(mt)==51 and all(ra&dep(k).keys() and "D1" in anc(k) for k in mt)
print("All 51 declared model tasks authorized by graph template.")
# These are facts about the template, not real production gate bypass tests.
for n,needed in [
 ("B13.lfm2.paths","F0"),("B13.lfm3.paths","F0"),("B13.lfm2.paths","RULER_INTEGRITY"),
 ("B13.lfm2.paths","D12"),("B13.lfm3.paths","D12"),
 ("B10parent","D12"),("B10model","D12"),("B8.role","D12"),
 ("B8.role","B8.site"),("B8.role","B8.first"),
 ("A4.5","A4.6"),("A4.6","A4.4"),("T8","A4.5"),
 ("A1.2c","A4.1"),("RTN","D8"),("RTN","A1.1"),("A4.3","A1.2"),
 ("A1.7","B1"),("A6","EVALUATOR"),("A3.score","A3.1"),
 ("B11","X5"),("B2","RA_data")]:
    print("ANCESTOR",n,needed,needed in anc(n))
print("B2 runs_model",g["B2"]["runs_model"],"B8.role kind",g["B8.role"]["kind"])
print("B13 LFM paths",dep("B13.lfm2.paths"))
print("MAP-GAUGE",dep("MAP-GAUGE"),"MAP-1BIT",dep("MAP-1BIT"))
print("A2.4adm",dep("A2.4adm"),"A3.4",dep("A3.4"))
print("A4.5",dep("A4.5"),"A4.7",dep("A4.7"),"T8",dep("T8"))
print("T6-LFM2",dep("T6-LFM2"),"T6-LFM3",dep("T6-LFM3"))
# Missing actual results are intentional in the simulator. Verify state-only semantics.
def ready(n,state,retries=None):
    if state.get(n)=="INVALID_TECHNICAL":
        if (retries or {}).get(n,1)<=0:return False
    elif n in state:return False
    for d in g[n]["deps"]:
        s=state.get(d["on"]); need=d["need"]
        if need=="pass" and s!="PASS":return False
        if need=="cond" and s not in ("PASS","NOT_APPLICABLE"):return False
        if need=="done" and s not in ("PASS","FAIL","INCONCLUSIVE"):return False
    return True
def st(n):return {a:"PASS" for a in anc(n)}
# Demonstrate only a hypothetical graph state, not actual authorized runs.
s=st("A3.score")
assert ready("A3.score",s) and not any(k.startswith("A3.1") for k in s)
print("A3.score state-only ready without any recovery artifact producer; per-file submission required in production.")
s=st("B13.lfm2.paths")
assert ready("B13.lfm2.paths",s) and "F0" not in s
print("LFM audit path state-only ready without F0; needs family-specific audit lock.")
s=st("B8.role")
assert ready("B8.role",s) and "B8.site" not in s and "B8.first" not in s
print("Role predicate state-only ready without site attempt; bind certificate to actual producing instance.")
assert ready("A3.1",{**st("A3.1"),"A3.1":"INVALID_TECHNICAL"})
print("Retry simulator defaults to budget 1 if no registered budget; production must fail closed.")
print("Static checks completed; no models or benchmark data read.")
