"""Independent FR-319 class-scope witness; no model, no graph/review-register evidence for the grounder.

Run against the unmodified checkout: expected 17 strong false accepts.
Run against a patched checkout: expected zero strong false accepts. One weak alternate co-mention is a separate P8 question.
Optional --core is the standalone proposed register_grounding.py, to test without editing original archive.
"""
import argparse, importlib.util, pathlib, sys
ap=argparse.ArgumentParser()
ap.add_argument('root',type=pathlib.Path)
ap.add_argument('--core',type=pathlib.Path)
a=ap.parse_args()
root=a.root.resolve();plans=root/'docs/plans'
sys.path.insert(0,str(plans))
import workflow as w
spec=importlib.util.spec_from_file_location("scope_grounder",a.core or plans/'register_grounding.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
G,results=g.run(root,plans,None,w=w)
bad=[r for r in results if r[3]!="grounded"]
print('baseline positive controls: %d of %d grounded; %d ungrounded'%(len(results)-len(bad),len(results),len(bad)))
assert not bad, bad[:5]
cases=[
("X5.lfm3","A1.3parent","producer","shared-rules.md#5"),
("X5.lfm2","A5.lfm3.score","producer","shared-rules.md#5"),
("X5.relboole","A1.3rel.prism","producer","shared-rules.md#5"),
("X5","A6.freshscore.T4","producer","shared-rules.md#5"),
("X5","A1.3parent","producer","shared-rules.md#5"),
("INIT.race.arm0","ENG_PIN","pass","shared-rules.md#2C"),
("INIT.race.arm0","PROXY_PIN","pass","shared-rules.md#2C"),
("INIT.lfm2","A1.1","pass","shared-rules.md#2C"),
("INIT.A3.1","F2","pass","shared-rules.md#2C"),
("INIT.race.arm0","REPL_TARGET.T5b","pass","shared-rules.md#2C"),
("INIT.lfm2","REC_SEL.prism","pass","shared-rules.md#2C"),
("INIT.early","X4_READY","pass","shared-rules.md#2C"),
("INIT.race.einit","START_SEL","pass","shared-rules.md#2C"),
("INIT.conf","FAM_LOCK.lfm3","pass","shared-rules.md#2C"),
("CHILD.qwen.struct","CHILD.qwen.struct","pass","map-track.md#B11"),
("INIT.early","A1.1","pass","shared-rules.md#2C"),
("A4.4armRaw","TDATA.race.teacher","pass","shared-rules.md#2C"),
]
misses=[]
weak=[]
for c,p,rel,src in cases:
    assert c in w.N and p in w.N
    # check the edge is fabricated; even real output names must not create source evidence.
    assert p not in [d['on'] for d in w.N[c]['deps']]
    assert p not in w.N[c].get('producers',())
    hit=G.ground_in(src,c,p,rel,"dep")
    other=G.search(c,p,rel,"dep")
    chosen=hit or (other[1] if other else None)
    if chosen and chosen[0] == "clause-undirected":
        weak.append((c,p))
        verdict="WEAK CO-MENTION (P8 only; not directional evidence)"
    elif chosen:
        misses.append((c,p))
        verdict="STRONG FALSE ACCEPT"
    else:
        verdict="REFUSED"
    print('%s %s %s %s'%(c,p,verdict,str(hit or other)))
print('STRONG FALSE ACCEPTS:',len(misses),'of',len(cases))
print('WEAK CO-MENTIONS:',len(weak),'of',len(cases))
sys.exit(bool(misses))
