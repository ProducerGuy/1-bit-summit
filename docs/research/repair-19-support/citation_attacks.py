"""FR-330 synthetic conformance attacks: no model or network."""
from pathlib import Path
from tempfile import TemporaryDirectory
import copy, importlib.util, json, sys
ROOT=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location("citation",ROOT/"docs/plans/research_citations.py")
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
def write(root,path,data):
    p=root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding="utf8")
def make(root):
    write(root,"PLAN.md","# Plan\nA method from batch 2.\nS1. Source (batch-2-findings.md).\nSee S1.\n")
    write(root,"README.md","# Readme\n")
    write(root,"docs/research/batch-2-findings.md","# Old\nWrong claim.\n\n## Erratum (consensus 19)\nCorrected statement.\n")
    write(root,"docs/research/batch-2-comparison.md","# Comparison\nSecond source.\n")
    write(root,"docs/research/a-replay/README.md","# Readme\n- **Erratum (consensus 18).** Change.\n")
    write(root,"docs/plans/shared-rules.md","# Rules\nRead docs/research/a-replay/README.md\n")
    cites=mod.census(root); amended=mod.amendment_census(root)
    rows=[]
    for c in cites:
        for a in amended:
            if a["research"] in c["research"]:
                rows.append(dict(file=c["file"],citation_sha256=c["sha256"],occurrence=c["occurrence"],
                                 research=a["research"],erratum_sha256=a["sha256"],disposition="READ_SOURCE_WITH_ERRATA"))
    return dict(schema=1,citations=cites,disposition=rows,notice="routing"),dict(schema=1,amendments=amended,notice="routing",ledger_bindings=[])
def reject(label,fn,needle):
    try:fn()
    except ValueError as e:
        assert needle in str(e),(label,e,needle)
        print("PASS reject",label,str(e))
    else:raise AssertionError("accepted "+label)
with TemporaryDirectory() as tmp:
    r=Path(tmp); reg, amendments=make(r)
    assert mod.validate(r,reg,amendments)==(4,2,4)
    print("PASS positive exact, indirect, nested and batch citations")
    for name,fn,needle in [
      ("lost binding",lambda x:x["disposition"].pop(),"MISSING_OR_EXTRA_REUSE"),
      ("duplicate binding",lambda x:x["disposition"].append(x["disposition"][0]),"MISSING_OR_EXTRA_REUSE"),
      ("unreviewed",lambda x:x["disposition"][0].update(disposition="PENDING"),"UNREVIEWED"),
      ("wrong amendment",lambda x:x["disposition"][0].update(erratum_sha256="wrong"),"MISSING_OR_EXTRA_REUSE"),
      ("unhashable field",lambda x:x["disposition"][0].update(file=[]),"DISPOSITION_TYPE"),
      ("boolean schema",lambda x:x.update(schema=True),"CITATION_SCHEMA"),
      ("extra field",lambda x:x.update(unknown=1),"CITATION_SCHEMA"),
    ]:
        bad=copy.deepcopy(reg);fn(bad)
        reject(name,lambda:mod.validate(r,bad,amendments),needle)
    path=r/"PLAN.md";old=path.read_text();path.write_text(old+"Another claim from batch 2.\n")
    reject("new citation",lambda:mod.validate(r,reg,amendments),"CITATION_DRIFT")
    path.write_text(old)
    path=r/"docs/research/batch-2-findings.md";old=path.read_text();path.write_text(old.replace("Corrected statement.","Different correction."))
    reject("changed erratum",lambda:mod.validate(r,reg,amendments),"AMENDMENT_DRIFT")
    path.write_text(old)
    path=r/"docs/research/a-replay/README.md";path.write_text("# Readme\n")
    reject("missing nested erratum",lambda:mod.validate(r,reg,amendments),"AMENDMENT_DRIFT")
print("PASS all FR330 fixture cases; no semantic review implied")
# Actual checked-out correction links, including every live reuse of the
# newly corrected records. This is a routing proof, not a semantic proof.
reg=mod.load(ROOT/mod.INDEX); amendment=mod.load(ROOT/mod.AMENDMENTS)
print('PASS actual checked-out registry',mod.validate(ROOT,reg,amendment))
assert len(amendment['ledger_bindings'])>=7
bad=copy.deepcopy(amendment)
assert bad['ledger_bindings'][0]['reuses']
bad['ledger_bindings'][0]['reuses'].pop()
reject('one ledger live reuse omitted',lambda:mod.validate(ROOT,reg,bad),'LEDGER_REUSE_MISSING')
bad=copy.deepcopy(amendment);bad['ledger_bindings'].pop()
reject('one ledger correction omitted',lambda:mod.validate(ROOT,reg,bad),'LEDGER_CORRECTION_MISSING')

# Peer found Python's numeric equality accepted ill-typed records. Preserve exact
# current corpus and mutate every representative structural/numeric type.
for name,change,needle in [
    ('bool occurrence',lambda x:x['citations'][0].update(occurrence=True),'CITATION_DRIFT'),
    ('float occurrence',lambda x:x['citations'][0].update(occurrence=1.0),'CITATION_DRIFT'),
    ('float line',lambda x:x['citations'][0].update(line=float(x['citations'][0]['line'])),'CITATION_DRIFT'),
    ('tuple citations',lambda x:x.update(citations=tuple(x['citations'])),'TABLE_TYPE'),
    ('list notice',lambda x:x.update(notice=[]),'CITATION_SCHEMA'),
]:
    bad=copy.deepcopy(reg);change(bad);reject(name,lambda:mod.validate(ROOT,bad,amendment),needle)
for name,change,needle in [
    ('bool live reuse',lambda x:x['ledger_bindings'][0]['reuses'][0].update(occurrence=True),'LEDGER_REUSE_MISSING'),
    ('float live reuse',lambda x:x['ledger_bindings'][0]['reuses'][0].update(occurrence=1.0),'LEDGER_REUSE_MISSING'),
    ('float erratum end',lambda x:x['amendments'][0].update(end=float(x['amendments'][0]['end'])),'AMENDMENT_DRIFT'),
    ('list amendment notice',lambda x:x.update(notice=[]),'AMENDMENT_SCHEMA'),
]:
    bad=copy.deepcopy(amendment);change(bad);reject(name,lambda:mod.validate(ROOT,reg,bad),needle)
