"""Static/synthetic comparison of retry cases. No execution authorization or model jobs.
Usage: python3 -I -B checker24_adversarial.py REPOSITORY
"""
import importlib.util, sys
from pathlib import Path
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'docs/plans'))
spec=importlib.util.spec_from_file_location("wf",root/"docs/plans/workflow.py")
wf=importlib.util.module_from_spec(spec); sys.modules["wf"]=wf; spec.loader.exec_module(wf)
S="A5.lfm2.score"; C="A5.lfm2.conv"; G="A5.lfm2.gen"; D="DISP.lfm2"; R="RECEIPT.lfm2"; L="A5.lfm3.score"; T=wf.TECH; O=wf.OPERATIONAL
F="crash"; B="oom"; AUTH="registered_remaining_attempt"
def run(label,**kw):
    try:
        s=wf.simulate(**kw)
    except wf.PlanningRefusal as e:
        print(label, "REFUSED", e.code, e.detail); return
    except Exception as e:
        print(label, "ERROR", type(e).__name__, str(e)); return
    relevant=[S,C,G,D,R,L]
    print(label,{k:s.get(k) for k in relevant}, "inherited",{k:s.inherited[k] for k in relevant if k in s.inherited}, "attempts",s.history[-1]["primary_attempts"])
    return s
for f in (F,B,None):
    for name,pairs in (("score-only",((S,F),)),("conv-only",((C,F),)),("score+conv",((S,F),(C,F)))):
        p={"lfm2":(2,pairs)}
        faults={S:f} if f else {}
        q=run(f"{name}/{f} initial",forced={S:T},primary_retry_policies=p,primary_faults=faults)
        run(f"{name}/{f} same",forced={S:T,D:O},primary_retry_policies=p,primary_faults=faults)
        run(f"{name}/{f} later",prior=q,forced={D:O})
        run(f"{name}/{f} retry",prior=q,primary_retries={S:AUTH})
q=run("two-job first conv fail",forced={C:T},primary_faults={C:F},primary_retry_policies={"lfm2":(3,((C,F),(S,F)))})
v2=run("two-job conv retry + first score fail",prior=q,primary_retries={C:AUTH},forced={S:T},primary_faults={S:F})
v3=run("two-job score retry ineligible fault",prior=v2,primary_retries={S:AUTH},forced={S:T,D:O},primary_faults={S:B})
run("two-job after exhausted",prior=v3)
run("two-job after exhausted retry",prior=v3,primary_retries={S:AUTH})
run("stop from before initial request",terminal_first={D:"owner_stop"},primary_retry_policies={"lfm2":(2,((S,F),))})
q=run("stop while blocked initial",forced={C:wf.BLOCKED,G:wf.BLOCKED},primary_retry_policies={"lfm2":(2,((S,F),))})
run("stop after previous blocked",prior=q,terminal_first={D:"owner_stop"})
print("ORDER",[(wf.topo(wf.N).index(k),k) for k in (D,G,C,S)])
