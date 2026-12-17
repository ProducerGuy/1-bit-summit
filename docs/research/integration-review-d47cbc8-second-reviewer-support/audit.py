"""Independent static/synthetic audit. Usage: python3 audit.py REPO_ROOT. No model imports."""
import pathlib, sys, subprocess, tempfile, hashlib
root=pathlib.Path(sys.argv[1]).resolve()
src=root/'docs/plans/workflow.py'; code=src.read_text()
mark='# ================================================================ run'
head,tail=code.split(mark,1)
def setup():
    ns={'__file__':str(src),'__name__':'audit'}
    exec(compile(head,str(src),'exec'),ns)
    exec("""G=N
O=OPS
def add(a,b,need=P): G[a]['deps'].append({'on':b,'need':need})
def drop(a,b): G[a]['deps'][:]=[d for d in G[a]['deps'] if d['on']!=b]
def edge(a,b,need): next(d for d in G[a]['deps'] if d['on']==b)['need']=need
def swap(a,b,c): next(d for d in G[a]['deps'] if d['on']==b)['on']=c
""",ns)
    return ns
mutations=[
("01 remove second-transfer ordering receipt",'drop("A5.lfm3.score","A5.lfm2.done")'),
("02 receipt source becomes awarded claim",'swap("A5.lfm2.done","A5.lfm2.score","T5a")'),
("03 false receipt with no source",'drop("A4.5.done","A4.5score")'),
("04 receipt capability edge replaces receipt edge",'edge("A4.7","A4.5.done",P)'),
("05 unknown role bypasses isolation",'ROLE["A2.4fp.opt"]="unclassified"; add("A2.4fp.opt","A1.3parent",D)'),
("06 unrelated dev imports replication declassifier",'add("A2.4fp.opt","REPL_TARGET")'),
("07 dev reads protected item manifest directly",'add("A2.1","RULER_ITEMS")'),
("08 evaluator gets held-out outcome",'add("A1.3tern","H_CONFIRM",D)'),
("09 jointly erase direct campaign registration",'drop("A4.1Lr","RA_race"); CAMPAIGN.pop("A4.1Lr")'),
("10 omit training operations and authorization jointly",'O["A4.1Lr"]-={"train","readT","teacherQ","selV"}; drop("A4.1Lr","RA_race"); CAMPAIGN.pop("A4.1Lr")'),
("11 erase real family floor by registry weakening",'FLOOR["CHILD.lfm3.disc"]="PLAN_CLOSED"'),
("12 LFM3 generation drops prompt admission",'drop("A5.lfm3.gen","ADMIT_PROMPTS.lfm3")'),
("13 LFM3 primary score drops denominator",'drop("A5.lfm3.score","FAM_INTEGRITY.lfm3")'),
("14 LFM2 comparator drops denominator",'drop("T6_CMP.lfm2","FAM_INTEGRITY.lfm2")'),
("15 original Boole registered as projected anchor",'PRODUCES["A1.3rel.boole"].add("anchor_rec"); G["ANCHOR_R"]["producers"].append("A1.3rel.boole")'),
("16 Qwen screen substitutes LFM3 data admission",'G["ADMIT_D.lfm3"]["producers"]=["B2.screen"]'),
("17 fingerprint masquerades as role hypothesis",'PRODUCES.setdefault("A2.2",set()).add("role_hypothesis"); G["ROLE_HYP"]["producers"].append("A2.2")'),
("18 recovery waits for unrelated formula proxy",'add("A3.1","A4.3",D)'),
("19 erased family calibration operation and dependency",'drop("A5.lfm3.floor","CALIB_T.lfm3"); O["A5.lfm3.floor"].discard("calT_lfm3")'),
("20 unconditional decision with ignored prerequisite",'add("D8","B1")'),
("21 forbidden dependency acquired via done, not capability",'add("A4.4","B12",D); DONE_OK["B12"]="mutated evidence registry"'),
("22 unknown registry role removed",'ROLE.pop("A2.1")'),
("23 false conditional registration",'CONDITIONAL.add("D12"); edge("B13.lfm3.rolelock","D12",C)'),
("24 alternative extra declassifier",'DECLASSIFY["A1.3parent"]="releases all scores"; ROLE["A1.3parent"]="declass"; add("A2.1","A1.3parent",D)'),
("25 receipt carries additional H dependency",'add("A4.5.done","H_CONFIRM",DISP)'),
("26 packing removed from op, output, join together",'O["A4.1Lr"].discard("pack"); PRODUCES["A4.1Lr"].discard("strict_file"); G["X2_FILE"]["producers"].remove("A4.1Lr")'),
("27 model operations record downgraded to empty",'O["B6"].clear(); drop("B6","RA_map"); CAMPAIGN.pop("B6")'),
("28 failed receipt accepted as completion",'G["A4.5.done"]["kind"]="predicate"; G["A4.7"]["deps"]=[d for d in G["A4.7"]["deps"] if d["on"]!="A4.5.done"]; add("A4.7","A4.5.done",P)'),
]
ns=setup()
print("ROOT",root,"workflow sha256",hashlib.sha256(src.read_bytes()).hexdigest())
print("BASELINE STATIC",ns['check'](ns['N'],ns['OPS']))
with tempfile.TemporaryDirectory() as td:
    p=pathlib.Path(td)/'workflow.py'; p.write_text(code)
    res=subprocess.run([sys.executable,str(p)],capture_output=True,text=True)
    print("BASELINE EXIT",res.returncode,"LOG MATCH",res.stdout==(src.parent/'workflow_check.txt').read_text(),"JSON MATCH",p.with_name('workflow.json').read_bytes()==(src.parent/'workflow.json').read_bytes())
    print(res.stdout)
    print("=== INDEPENDENT MUTATIONS ===")
    nstatic=nfull=0
    for name,mut in mutations:
        ns=setup()
        try:
            exec(mut,ns); errors=ns['check'](ns['N'],ns['OPS'])
        except Exception as ex:
            print(name,"SETUP/CHECK ERROR",repr(ex)); continue
        nstatic+=not errors
        # preserve original test harness and registries; mutate fresh graph before main
        helper="""\nG=N\nO=OPS\ndef add(a,b,need=P): G[a]['deps'].append({'on':b,'need':need})\ndef drop(a,b): G[a]['deps'][:]=[d for d in G[a]['deps'] if d['on']!=b]\ndef edge(a,b,need): next(d for d in G[a]['deps'] if d['on']==b)['need']=need\ndef swap(a,b,c): next(d for d in G[a]['deps'] if d['on']==b)['on']=c\n"""
        p.write_text(head+helper+mut+'\n'+mark+tail)
        r=subprocess.run([sys.executable,str(p)],capture_output=True,text=True)
        nfull+=r.returncode==0
        print(name,"STATIC",errors or "ACCEPT","FULL",r.returncode,"FAILS",[x for x in r.stdout.splitlines() if x.startswith("FAIL")][:3],"LAST_EXCEPTION",r.stderr.splitlines()[-1:] if r.returncode else [])
    print("TOTAL STATIC_ACCEPT",nstatic,"FULL_ACCEPT",nfull,"ATTEMPTED",len(mutations))
ns=setup(); sim=ns['simulate']; TECH=ns['TECH']
print("=== BASELINE SCHEDULE WITNESSES ===")
cases=[
("invalid denominator, source score cannot run",{"FAM_INTEGRITY.lfm2":"FAIL","A5.lfm2.score":TECH},["A5.lfm2.score","A5.lfm2.done","A5.lfm3.conv","A5.lfm3.score"]),
("conversion failure, source score cannot run",{"A5.lfm2.conv":"FAIL","A5.lfm2.score":TECH},["A5.lfm2.score","A5.lfm2.done","A5.lfm3.score"]),
("first confirmation training failure",{"A4.5train":"FAIL","A4.5score":TECH},["A4.5score","A4.5.done","A4.7"]),
("no qualifying Qwen and no LFM child packed",{"QUAL":"FAIL"},["F2","A5.lfm2.conv","A5.lfm3.conv","RTN","X2_FILE","CHILD.lfm2.struct","CHILD.lfm3.struct","CHILD.lfm3.role"]),
("only Qwen T4 awarded",{"T8":"FAIL","T5a":"FAIL","T5b":"FAIL"},["T4","REPL_TARGET","A6.train","A6.score","A6.score.lfm2","A6.score.lfm3","T7"]),
("Qwen map D denied, family floors cannot substitute",{"B3":"FAIL"},["B11","B13.lfm2.struct","CHILD.lfm2.struct"]),
("no dictionary technical outcome",{"B4p":"BLOCKED_DEPENDENCY"},["B5native","B5overlay","B13freeze"]),
("formula proxy unavailable",{"A4.3":"BLOCKED_DEPENDENCY"},["A4.4spec","A4.4"]),
("failed ordinary scientific result",{"B4p":"FAIL"},["B5native","B5overlay","B13freeze"]),
("only bare admission outputs; failed descendant screen",{"A1.5gen":"FAIL","A1.5desc":"FAIL","SCREEN":"FAIL"},["SCREEN.static","ADMIT_T","ADMIT_PROMPTS.lfm2","ADMIT_D.lfm3","CALIB_T.lfm3","A1.5"]),
("floor score unavailable",{"T2score":"FAIL"},["T2score","A4.5score","ANCHOR_F","QUAL","F2"]),
("no qualifying Qwen; H can still run on Qwen",{"QUAL":"FAIL"},["F2","H_CLAIM","H_ALLOC","H_CONFIRM","BROAD_CLAIM"]),
]
for name,forced,keys in cases:
    st=sim(ns['N'],forced=forced)
    print(name, forced, {k:st.get(k,"UNREACHED") for k in keys})
print("bare input readiness:",ns['can_run']({"EXCLUSION_LOCK":"PASS"},"ADMIT_T"),"no producers in input state")
print("=== REGISTRY WITNESSES ===")
for k in ("A1.2c","A2.3pre","A4.4audit","A6.train","A6.score.lfm2","B11","CHILD.lfm3.disc","B13.lfm3.disc","H_CONFIRM","B10model.lfm3","A4.7","T3","A3.4","A4.5.done","A5.lfm2.done"):
    if k in ns['N']: print(k, ns['N'][k],sorted(ns['OPS'][k]),ns['ROLE'][k],ns['FLOOR'].get(k))
print("OPS without explicit requirements:",sorted((ns['MODEL_OPS']|ns['STATIC_OPS'])-set(ns['REQUIRES'])))
print("ROLE values",sorted(set(ns['ROLE'].values())))
print("family B11 floor",ns['FLOOR'].get("B11","B3"),"Qwen D required", "ADMIT_D" in ns['capability'](ns['N'],"B11",{}))
