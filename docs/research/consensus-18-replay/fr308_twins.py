"""Consensus 18, design file FR-308: the Boole-branch nodes with lineage none and, for each, its PrismML twin (the
name with boole replaced by prism, or failing that with .boole removed) and the twin's lineage; the nodes whose twin
does not carry prism are listed. Usage: python3 -I -B fr308_twins.py REPO"""
import importlib.util, os, sys
spec = importlib.util.spec_from_file_location("workflow", os.path.join(sys.argv[1], "docs/plans/workflow.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
boole = sorted(k for k in m.N if "boole" in k.lower() and m.DECL[k]["lin"] == "none")
print(len(boole), "Boole-branch nodes with lineage none")
prism, other = 0, []
for k in boole:
    twins = [t for t in (k.replace("boole", "prism"), k.replace(".boole", "")) if t != k and t in m.N][:1]
    if twins and m.DECL[twins[0]]["lin"] == "prism":
        prism += 1
    else:
        other.append("%s (%s)" % (k, "twin %s, lineage %s" % (twins[0], m.DECL[twins[0]]["lin"]) if twins else "no twin"))
print(prism, "have a twin with lineage prism; the others:", "; ".join(other))
