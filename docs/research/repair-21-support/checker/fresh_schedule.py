"""Synthetic only. Probes the exact schedule certificate semantics of Repair20."""
import pathlib,runpy,sys
p=pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'
w=runpy.run_path(str(p)); sim=w["simulate"].__globals__["simulate"]
def attempt(label, **kw):
 try:
  s=sim(**kw);print(label, "accepted", flush=True);return s
 except Exception as e:
  print(label, type(e).__name__, getattr(e,"code",None), str(e),flush=True)
def show(s, keys):
 if s is not None: print({k:s.get(k) for k in keys},'inherited', {k:s.inherited.get(k) for k in keys},flush=True)
if True:
 print("FRESH A: an already issued prior stage's own continuation when new first stages blocked")
 s=attempt("first",selected={"A4.5train":"A4.4armN"})
 if s:
  print('stage record',dict(s.history[-1]["stage_checkpoints"]))
  ss=attempt("self continuation with first arms blocked", prior=s,predecessors={"A4.4armN":"A4.4armN"},forced={"A4.4arm0":"BLOCKED","A4.4armRaw":"BLOCKED"})
  show(ss,["A4.4arm0","A4.4armRaw","A4.4armN","ARM_CKPT","STAGE_CERT","A4.4cut"])
  sc=attempt("self continuation control",prior=s,predecessors={"A4.4armN":"A4.4armN"})
  show(sc,["A4.4arm0","A4.4armRaw","A4.4armN","ARM_CKPT","STAGE_CERT","A4.4cut"])
 print("FRESH B: primary live request prior data retained vs rerun")
 s=attempt("live request",forced={"A5.lfm2.score":"BLOCKED"})
 keys=["REQ.lfm2","A5.lfm2.conv","A5.lfm2.gen","A5.lfm2.desc","RAW_ASM.lfm2","VA_DESC.lfm2","A5.lfm2.score","DISP.lfm2"]
 show(s,keys)
 if s:
  ss=attempt("resume",prior=s);show(ss,keys)
 print("FRESH C: terminal-first stop no new subjobs")
 s=attempt("terminal first",terminal_first={"DISP.lfm2":"owner_stop"})
 show(s,keys)
