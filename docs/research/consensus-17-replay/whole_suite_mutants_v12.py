"""Each mutant must make the unchanged built-in suite fail with a summary line, never pass and never crash; a
malformed declaration must stop the command line with a named Static failure and write no output file.
Usage: python3 -I -B whole_suite_mutants_v12.py <repo root>"""
import pathlib, sys, tempfile, shutil, subprocess, concurrent.futures
root = pathlib.Path(sys.argv[1]) / "docs/plans"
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
    "W3": "CAT['COMPOSITES']['CHILD.lfm2.struct']=(('all',('A5.lfm2.pin',)),); "
          "open(Path(__file__).parent/'crosswalk.md','w').write(render_crosswalk(CAT))",
    "W3b": "CAT['TASK_ASSETS']['H_SCREEN.lfm3']=(('screen embedding model',),False,'steward record'); "
           "open(Path(__file__).parent/'crosswalk.md','w').write(render_crosswalk(CAT))",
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
    "I17d": "CAT['TASK_ASSETS']['SCREEN']=(('candidate source batch','screen embedding model','A1.1'),False,'steward record'); " + RR,
    "I17e": "CAT['TASK_ASSETS']['A4.4armRaw']=(('INIT.race.armRaw','candidate source batch'),True,'development evidence'); " + RR,
    "I17f": "CAT['TASK_ASSETS']['ONGEN.conf']=(('A1.1',),False,'development evidence'); " + RR,
    "I17g": "[d.update(on='F1s') for d in N['A4.7sel']['deps'] if d['on']=='F1s.v2']",
}
schema_cases = {"J19": "N['B1']['kind']=[]", "J20": "DECL['B1']['ops']=None", "J19b": "N['B1']['deps']=None",
                "W4": "CAT['COMPOSITES']['CLAIM_CAND.qwen']=((['all'],('A1.1',)),)",
                "W4b": "CAT['RECIPE_BINDINGS']['A6.replay.T4']=None",
                "W7": "CAT['RECIPE_BINDINGS']['A6.replay.T5a']='A4.5train'; RECIPE_KEYS['A6.replay.T5a']='A4.5train'",
                "M6": "KEY_DOMAIN['A6.replay.T4']=None",
                "P17b": "RECIPE_CONSUMERS.discard('A4.5train')",
                "P17c": "KEY_NAMES.add('FIRST_QUAL')"}
row_named = {"W4": "COMPOSITES row CLAIM_CAND.qwen", "W4b": "RECIPE_BINDINGS row A6.replay.T4",
             "W7": "recipe keys leave the reviewed key domain (A6.replay.T5a)",
             "M6": "KEY_DOMAIN row A6.replay.T4 is None", "P17b": "derived tables RECIPE_CONSUMERS",
             "P17c": "KEY_NAMES registers FIRST_QUAL"}
def run(item, regen=True):
    k, code = item
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        for f in ["contract.py", "contract.sha256", "workflow.py", "catalogue.py", "crosswalk.md", "inventory.md"]:
            shutil.copy(root / f, tmp / f)
        p = tmp / "workflow.py"
        if regen:
            code += "\nCT.update(derive(N,DECL,CT))"
        p.write_text(p.read_text().replace('if __name__ == "__main__":', code + '\n\nif __name__ == "__main__":', 1))
        r = subprocess.run([sys.executable, "-I", "-B", str(p)], capture_output=True, text=True, cwd=tmp)
        summary = next((x for x in r.stdout.splitlines() if "checks," in x), "no summary")
        fails = [x[:400] for x in r.stdout.splitlines() if x.startswith("FAIL ")][:2]
        # the suite's own ending, a failed final assertion, is its summary failure; any other traceback is a crash
        crash = "Traceback" in r.stderr and not r.stderr.rstrip().endswith("AssertionError")
        return k, r.returncode, summary, fails, (tmp / "workflow.json").exists(), crash
bad = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    for k, rc, summary, fails, wrote, tb in pool.map(run, mutants.items()):
        n = summary.split()[0]
        ok = rc != 0 and summary != "no summary" and not summary.startswith(n + " checks, " + n + " passed") and not tb
        bad += not ok
        print("OK  " if ok else "BAD ", k, rc, summary, fails, "crash" if tb else "", flush=True)
for k, code in schema_cases.items():
    k, rc, summary, fails, wrote, tb = run((k, code), regen=False)
    ok = rc == 1 and not wrote and not tb and any("FAIL Static" in f for f in fails) and (
        k not in row_named or any(row_named[k] in f for f in fails))
    bad += not ok
    print("OK  " if ok else "BAD ", k, "schema:", rc, summary, fails, "wrote workflow.json" if wrote else "no output written",
          "traceback" if tb else "", flush=True)
print("%d bad" % bad)
