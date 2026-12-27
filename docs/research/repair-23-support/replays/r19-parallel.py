"""Each mutant must make the unchanged built-in suite fail with a summary line, never pass and never crash; a
malformed declaration must stop the command line with a named Static failure and leave workflow.json unchanged.
Every run uses a temporary copy of the whole docs/plans folder (the suite reads inventory.md, shared-rules.md and
crosswalk.md as well as the checker and its tables). Before any mutant, the unmutated suite runs in the same kind of
copy and must pass in full with exit status 0 and leave workflow.json unchanged; otherwise the script stops with an
error, because a mutant caught by a suite that already fails proves nothing.
The mutants are those of ../consensus-17-replay/whole_suite_mutants_v12.py, unchanged: they name checker tables and
graph nodes, never a built-in test ID, so the suite's renamed test IDs need no adaptation. Added to them: the
mutants of the second reviewer's whole-suite scripts that v12 did not hold, each inserted as its own script inserted
it: M01, M02, M05, M06, M11, M13 and M14 of
../integration-review-0d7387d-second-reviewer-support/full_suite_mutations.py and X14 of
../integration-review-bfb09c9-second-reviewer-support/fresh_full_suite.py without regeneration (as_written),
X01 and X05 of that script regenerated, and its X03 regenerated and restated on TDATA.conf.raw (it renames the
confirmation's edge to TDATA.conf, which is now four ports); X03p, the port of X03 to all four ports in
../consensus-12-replay/ffs_v6_p7.py, regenerated; the schema cases W8 and W9 of
../integration-review-8ba2b07-second-reviewer-support/fresh_whole_suite.py and W4e, the empty-list form of W4 in
../integration-review-2b435e9-second-reviewer-support/fresh_whole_suite.py. Also added: P16d, the three tables a
schema case of the suite reads by its first row (INDEPENDENT, ABSENCE, REQUIREMENTS) emptied together, regenerated.
Repair-19 port: all v13 attacks unchanged. Adds closed start/history/reference domain mutations and records
the full evaluated baseline, whose exact workflow.json already matches the frozen graph.
Usage: python3 -I -B whole_suite_mutants_repair19.py <repo root> [--baseline-only] [--only K1,K2,...]"""
import concurrent.futures
import pathlib
import shutil
import subprocess
import sys
import tempfile

root = pathlib.Path(sys.argv[1]) / "docs/plans"
args = sys.argv[2:]
only = set(args[args.index("--only") + 1].split(",")) if "--only" in args else None
RR = "open(Path(__file__).parent/'crosswalk.md','w').write(render_crosswalk(CAT))"
mutants = {
    "Y19": "N['ONGEN.conf']['deps'].append({'on':'B8.all','need':P})",
    "Y01": "DECL['A4.5train']['lin']='none'",
    "Y02": "DECL['A5.lfm2.conv']['fam']='shared'",
    "Y04": "[d.update(need=P) for d in N['A4.5train']['deps'] if d['on']=='TDATA.conf.raw']",
    "Y06": "N['INIT.conf']['deps']=[d for d in N['INIT.conf']['deps'] if d['on']!='D6']",
    "Y08": "N['INIT.early']['deps']=[d for d in N['INIT.early']['deps'] if d['on']!='L_rec']",
    "Y16": "DECL['B1']['out'].add('UNREGISTERED_ARTIFACT')",
    "Y07": "N['INIT.race.arm0']['deps']=[d for d in N['INIT.race.arm0']['deps'] if d['on']!='RACE_DESIGN']",
    "F01": "N['A4.6']['deps']=[d for d in N['A4.6']['deps'] if d['on']!='INIT.race.a46']",
    "F05": "N['VA_DESC']['deps'].append({'on':'B8.all','need':P})",
    "E01": "N['A4.startgen']['deps'].append({'on':'B8.all','need':P})",
    "E02": "N['A4.7']['deps'].append({'on':'B8.all','need':P})",
    "E30": "[d.update(on='INIT.race.arm0') for d in N['A4.5train']['deps'] if d['on']=='INIT.conf']",
    "E31": "[d.update(on='INIT.race.armRaw') for d in N['A4.4arm0']['deps'] if d['on']=='INIT.race.arm0']",
    "G02": "N['A4.4spec']['deps'].append({'on':'A4.4pilot','need':P})",
    "G04": "N['TDATA.race.teacher']['deps']=[d for d in N['TDATA.race.teacher']['deps'] if d['on']!='A4.4pilot']",
    "J16": "N['A3.3early']['deps'].append({'on':'B8.all','need':P})",
    "J17": "N['A4.3']['deps'].append({'on':'B8.all','need':P})",
    "J18": "N['A4.4audit']['deps'].append({'on':'B8.all','need':P})",
    "H19": "N['T3']['deps']=[d for d in N['T3']['deps'] if d['on']!='A4.4armRaw']",
    "H20": "N['RACE_COMPLETE']['deps']=[d for d in N['RACE_COMPLETE']['deps'] if d['on']!='A4.4pilot']",
    "H26": "OPTIONAL.pop('A4.4armRaw')",
    "H27": "TEMPLATE_PROFILES['A3.1']=('kl',)",
    "H28": "SELECTORS['A4.5train']['A4.6']='A4.4'",
    "H29": "CONTINUES['A4.4armN']=('A4.4armRaw',)",
    "W1": "RECIPE_KEYS['A6.replay.T4']='T8'",
    "W2": "RECIPE_KEYS['A6.replay.T5a']='A5.lfm3.conv'",
    "W3": "CAT['COMPOSITES']['CHILD.lfm2.struct']=(('all',('A5.lfm2.pin',)),); " + RR,
    "W3b": "CAT['TASK_ASSETS']['H_SCREEN.lfm3']=(('screen embedding model',),False,'steward record'); " + RR,
    "H30": "COMPOSITE_FORMS.pop('X5')",
    "H31": "COMPARISON_SUBJECTS['H_SCREEN.lfm2']={'screen embedding model'}",
    "H32": "OPTIONAL.pop('A4.4cut')",
    "H33": "RECIPE_KEYS['A6.fresh.T8']='T8'; CAT['RECIPE_BINDINGS']['A6.fresh.T4']='T8'; RECIPE_KEYS['A6.fresh.T4']='T8'",
    "W5": "CAT['TASK_ASSETS']['B11.lfm2']=(('A5.lfm2.pin',),False,'restricted evidence'); " + RR,
    "W6": "CAT['TASK_ASSETS']['A4.4cut']=(('A1.1',),False,'development evidence'); " + RR,
    "W10": "CAT['COMPOSITES']['CLAIM_CAND.lfm3']=(('all',('A5.lfm2.pin','A5.lfm3.conv')),); "
           "COMPOSITE_FORMS['CLAIM_CAND.lfm3']=(('all',{'A5.lfm2.pin','A5.lfm3.conv'}),); " + RR,
    "I16a": "CAT['TASK_ASSETS']['A5.lfm2.floor']=(('A5.lfm3.pin',),False,'development evidence'); " + RR,
    "I16b": "CAT['TASK_ASSETS']['A4.4cut']=(('ARM_CKPT',),False,'development evidence'); " + RR,
    "I16c": "CAT['TASK_ASSETS']['A3.1']=(('INIT.A3.1',),True,'development evidence'); " + RR,
    "I16d": "CAT['TASK_ASSETS']['A5.lfm3.conv']=(('INIT.lfm3',),True,'development evidence'); " + RR,
    "I16e": "OPERAND_ROLES['A2.3']['A1.1']='comparison file'; " + RR,
    "I16f": "N['A4.2']['deps']=[d for d in N['A4.2']['deps'] if d['on']!='RTN']",
    "I16g": "N['A4.2']['deps']=[d for d in N['A4.2']['deps'] if d['on']!='A1.1']",
    "I16h": "DECL['A4.4audit']['ops'].add('teacherQ')",
    "P16a": "SPECIAL_CLOSURES.pop('A4.4cut')",
    "P16b": "KEY_DOMAIN['A6.replay.T5a']=('A4.5train','REPL_TARGET.T5a'); RECIPE_KEYS['A6.replay.T5a']='A4.5train'; "
            "CAT['RECIPE_BINDINGS']['A6.replay.T5a']='A4.5train'; " + RR,
    "P16c": "KEY_DOMAIN['A5.lfm2.conv']=('F2','FIRST_QUAL')",
    "M1": "CAT['TASK_ASSETS']['A4.7sel']=(('A1.1',),False,'development evidence'); " + RR,
    "M2": "CAT['TASK_ASSETS']['A3.score.boole']=(('A1.1',),False,'restricted evidence'); " + RR,
    "M3": "CAT['TASK_ASSETS']['B10model.lfm2']=(('PARENT_ATLAS.lfm2','X5.lfm2'),False,'restricted evidence'); " + RR,
    "M4": "TERMINAL_REASONS.add('unapproved_control')",
    "M5": "OPERAND_ROLES['A2.3']['RTN']='comparison file'; " + RR,
    "P17a": "CONDITIONAL['D1']={'consumers':['A1.1']}",
    "I17a": "OPERAND_CONTRACT['A3.score.boole']={'A1.1':'subject'}",
    "I17b": "ON_REFERENCE.add('A4.7sel')",
    "I17c": "SCREENED['SCREEN']='A1.5gen'",
    "I17d": "CAT['TASK_ASSETS']['SCREEN']=(('candidate source batch','screen embedding model','A1.1'),False,"
            "'steward record'); " + RR,
    "I17e": "CAT['TASK_ASSETS']['A4.4armRaw']=(('INIT.race.armRaw','candidate source batch'),True,"
            "'development evidence'); " + RR,
    "I17f": "CAT['TASK_ASSETS']['ONGEN.conf']=(('A1.1',),False,'development evidence'); " + RR,
    "I17g": "[d.update(on='F1s') for d in N['A4.7sel']['deps'] if d['on']=='F1s.v2']",
    "P16d": "INDEPENDENT.clear(); ABSENCE.clear(); REQUIREMENTS.clear()",
    "X01": "CT['DECLASSIFY']['RECEIPT.a45'].update(port='freeze', fields=PORT_SCHEMA['freeze'][:])",
    "X03": "next(d for d in N['A4.5train']['deps'] if d['on']=='TDATA.conf.raw')['on']='TDATA.race.raw'",
    "X03p": "[d.__setitem__('on', d['on'].replace('TDATA.conf.','TDATA.race.')) for d in N['A4.5train']['deps'] "
            "if d['on'].startswith('TDATA.conf.')]",
    "X05": "DECL['A4.5score']['ops'].remove('score'); N['A4.5score']['deps']=[d for d in N['A4.5score']['deps'] if "
           "d['on']!='RA_eval']; DECL['A4.5score']['ra'].clear()",
    "R19_SYNTH_OPERAND": "CAT['TASK_ASSETS']['A1.7']=(('A1.1','INIT.A1.7'),True,'development evidence'); " + RR,
    "R19_MAP_OPERAND": "CAT['TASK_ASSETS']['A4.6']=(('A1.1','INIT.race.a46','TDATA.race.teacher'),True,'development evidence'); " + RR,
    "R19_MAP_EXPORT": "DECL['B12']['out'].remove('x4_role_weights_qwen')",
    "M01": "N['T1']['deps']=[x for x in N['T1']['deps'] if x['on']!='A1.2c']",
    "M02": "N['A1.2layout']['deps']=[x for x in N['A1.2layout']['deps'] if x['on']!='B1']",
    "M05": "CT['DECLASSIFY']['RECEIPT.a45']['fields'].append('recipe_identity')",
    "M06": "N['DISP.a45']['deps'].append({'on':'T4','need':P})",
    "M11": "CT['EDGE_POLICY'][('T4','A4.5score')]['statuses'].append('TECH')",
    "M13": "N['A3.1']['deps'].append({'on':'A4.3','need':P})",
    "M14": "CT['OPEN']=set()",
    "X14": "CT['DEPS']['ghost']=[]; CT['INPUTS']['ghost']={'kind':'ghost','producers':[]}; "
           "CT['KIND_OWNER']['ghost']=['ghost']",
}
# inserted without regenerating the snapshot, as their own scripts inserted them; every other mutant is regenerated
as_written = {"M01", "M02", "M05", "M06", "M11", "M13", "M14", "X14"}
schema_cases = {"J19": "N['B1']['kind']=[]", "J20": "DECL['B1']['ops']=None", "J19b": "N['B1']['deps']=None",
                "W4": "CAT['COMPOSITES']['CLAIM_CAND.qwen']=((['all'],('A1.1',)),)",
                "W4b": "CAT['RECIPE_BINDINGS']['A6.replay.T4']=None",
                "W7": "CAT['RECIPE_BINDINGS']['A6.replay.T5a']='A4.5train'; RECIPE_KEYS['A6.replay.T5a']='A4.5train'",
                "M6": "KEY_DOMAIN['A6.replay.T4']=None",
                "P17b": "RECIPE_CONSUMERS.discard('A4.5train')",
                "P17c": "KEY_NAMES.add('FIRST_QUAL')",
                "W4e": "CAT['COMPOSITES']['CLAIM_CAND.qwen']=(([],('A1.1',)),)",
                "W8": "CAT['COMPOSITES']['CLAIM_CAND.lfm2']=(('all',('A5.lfm2.pin',)),('one_of',('A5.lfm2.pin',"
                      "'A5.lfm2.conv')))",
                "W9": "CAT['COMPOSITES']['CLAIM_CAND.lfm2']=(({},('A5.lfm2.pin',)),)"}
schema_cases.update({
    "R19_START_P6": "START_PRODUCERS['P6']='NO_NODE'",
    "R19_START_COV": "START_PRODUCERS['P0cov']='RTN'",
    "R19_PRIMARY_LOST": "PRIMARY_RECORDS['lfm2']=PRIMARY_RECORDS['lfm2'][1:]",
    "R19_PRIMARY_UNKNOWN": "PRIMARY_RECORDS['lfm2']+=('NO_NODE',)",
    "R19_CALIB_LOST": "START_CALIB_KINDS.remove('P0cov')",
    "R19_CALIB_UNKNOWN": "START_CALIB_PORTS['NO_NODE']='CALIB_T.lfm2'",
    "R19_ROUTE_UNKNOWN": "START_ROUTE_NODES.add('NO_NODE')",
    "R19_REFERENCE": "REFERENCE_BY_FAMILY['unknown']='RTN'",
    "R19_OP_ROLE": "OP_ROLE['BOGUS']=['dev']",
    "R19_START_SEL": "START_SEL_KINDS+=('P6',)",
    "R19_HEADER_DEP": "REGISTER_HEADERS.pop('reviewed-dependencies.tsv')",
    "R19_HEADER_SCOPE": "REGISTER_HEADERS.pop('reviewed-scopes.tsv')",
    "R19_HEADER_OPERAND": "REGISTER_HEADERS.pop('reviewed-operands.tsv')",
    "R19_HEADER_COLS": "REGISTER_HEADERS['reviewed-dependencies.tsv']=REGISTER_HEADERS['reviewed-dependencies.tsv'][::-1]",
    "R19_HEADER_UNKNOWN": "REGISTER_HEADERS['unknown.tsv']=('id',)",
    "R19_HEADER_NONE": "REGISTER_HEADERS=None",
    "R19_HEADER_ROW_NONE": "REGISTER_HEADERS['reviewed-operands.tsv']=None",
    "R19_HEADER_KEY_TYPE": "REGISTER_HEADERS[23]=('fields',)",
})
row_named = {"W4": "COMPOSITES row CLAIM_CAND.qwen", "W4b": "RECIPE_BINDINGS row A6.replay.T4",
             "W7": "recipe keys leave the reviewed key domain (A6.replay.T5a)",
             "M6": "KEY_DOMAIN row A6.replay.T4 is None", "P17b": "derived tables RECIPE_CONSUMERS",
             "P17c": "KEY_NAMES registers FIRST_QUAL", "W4e": "COMPOSITES row CLAIM_CAND.qwen",
             "W8": "COMPOSITES row CLAIM_CAND.lfm2", "W9": "COMPOSITES row CLAIM_CAND.lfm2"}
row_named.update({k: v.split("[")[0].split(".")[0].split("+")[0] for k,v in schema_cases.items() if k.startswith("R19_")})
row_named.update({k:"REGISTER_HEADERS" for k in schema_cases if k.startswith("R19_HEADER_")})
GUARD = 'if __name__ == "__main__":'
JSON = (root / "workflow.json").read_bytes()


def run(item, regen=True):
    """One run in a temporary copy of the whole docs/plans folder: the exit status, the summary line, the first two
    failures, whether workflow.json changed, and whether the run crashed (any traceback is a crash: the suite ends
    with an exit status, never an assertion)."""
    k, code = item
    with tempfile.TemporaryDirectory() as tmp:
        plans = pathlib.Path(tmp) / "plans"
        shutil.copytree(root, plans, ignore=shutil.ignore_patterns("__pycache__", "*.tmp"))
        p = plans / "workflow.py"
        if code is not None:
            if regen:
                code += "\nCT.update(derive(N,DECL,CT))"
            src = p.read_text()
            assert src.count(GUARD) == 1, "the checker's main guard must occur once"
            p.write_text(src.replace(GUARD, code + "\n\n" + GUARD, 1))
        if k == "baseline":
            # Keep a visible running log; same fresh copy, same command and byte check.
            log = root.parent.parent / "baseline-check.log"
            err = root.parent.parent / "baseline-error.log"
            with log.open("w") as out, err.open("w") as e:
                r = subprocess.run([sys.executable, "-u", "-I", "-B", str(p)], stdout=out, stderr=e,
                                   text=True, cwd=plans)
            r.stdout, r.stderr = log.read_text(), err.read_text()
        else:
            r = subprocess.run([sys.executable, "-I", "-B", str(p)], capture_output=True, text=True, cwd=plans)
        summary = next((x for x in r.stdout.splitlines() if " checks, " in x), "no summary")
        fails = [x[:400] for x in r.stdout.splitlines() if x.startswith("FAIL ")][:2]
        changed = (plans / "workflow.json").read_bytes() != JSON
        crash = "Traceback" in r.stderr
        refusal = next((x.split(': ',1)[1] for x in r.stdout.splitlines() if x.startswith("Refusal code: ")), None)
        return k, r.returncode, summary, fails, changed, crash, refusal


k, rc, summary, fails, changed, crash, refusal = run(("baseline", None))
n = summary.split()[0]
if not (rc == 0 and summary.startswith(n + " checks, " + n + " passed") and not fails and not changed and not crash):
    sys.exit("baseline: the unmutated suite does not pass in a copy of docs/plans (exit %s, %s, %s%s%s); no mutant is "
             "judged" % (rc, summary, fails, ", workflow.json changed" if changed else "", ", crash" if crash else ""))
print("baseline: the unmutated suite passes in a copy of docs/plans:", summary, flush=True)
if "--baseline-only" in args:
    sys.exit(0)
bad = 0
# This catalogue distinguishes the checker from production: these semantic-policy amendments
# are caught by an unchanged later built-in test, rather than by static preflight.
suite_only = {"H27", "H28", "H29", "H31", "P16a", "M4", "P17a", "P16d"}
pick = [(key, code, key not in as_written) for key, code in mutants.items() if only is None or key in only]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    for k, rc, summary, fails, changed, tb, refusal in pool.map(lambda job: run(job[:2], regen=job[2]), pick):
        n = summary.split()[0]
        ok = (rc == 1 and summary != "no summary" and not summary.startswith(n + " checks, " + n + " passed")
              and not changed and not tb
              and (refusal in {"SCHEMA","CYCLE","DECLARATION"}
                   or (k in suite_only and refusal is None and bool(fails))))
        bad += not ok
        print("OK  " if ok else "BAD ", k, rc, summary, refusal or ("SUITE" if fails else None), fails, "workflow.json changed" if changed else "",
              "crash" if tb else "", flush=True)
for k, code in schema_cases.items():
    if only is not None and k not in only:
        continue
    k, rc, summary, fails, changed, tb, refusal = run((k, code), regen=False)
    ok = rc == 1 and not changed and not tb and refusal == "SCHEMA" and any("FAIL Static" in f for f in fails) and (
        k not in row_named or any(row_named[k] in f for f in fails))
    bad += not ok
    print("OK  " if ok else "BAD ", k, "schema:", rc, summary, refusal, fails,
          "workflow.json changed" if changed else "workflow.json unchanged", "traceback" if tb else "", flush=True)
print("%d bad" % bad)
sys.exit(1 if bad else 0)
