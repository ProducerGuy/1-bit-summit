"""Each mutant must make the unchanged built-in suite fail with a summary line, never pass and never crash; a
malformed declaration must stop the command line with a named Static failure and write no output file.
Usage: python3 -I -B whole_suite_mutants_v9.py <repo root>"""
import pathlib, sys, tempfile, shutil, subprocess, concurrent.futures
root = pathlib.Path(sys.argv[1]) / "docs/plans"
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
}
schema_cases = {"J19": "N['B1']['kind']=[]", "J20": "DECL['B1']['ops']=None", "J19b": "N['B1']['deps']=None"}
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
        fails = [x[:200] for x in r.stdout.splitlines() if x.startswith("FAIL ")][:2]
        # the suite's own ending, a failed final assertion, is its summary failure; any other traceback is a crash
        crash = "Traceback" in r.stderr and not r.stderr.rstrip().endswith("AssertionError")
        return k, r.returncode, summary, fails, (tmp / "workflow.json").exists(), crash
already={line.split()[1] for line in pathlib.Path('audit_2b435e9/whole_suite_mutants_v9.log').read_text().splitlines() if line.startswith(('OK  ', 'BAD '))}
mutants = {k:v for k,v in mutants.items() if k not in already}
print('completion pass skipped completed:', sorted(already), 'remaining:', list(mutants), flush=True)
bad = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    for k, rc, summary, fails, wrote, tb in pool.map(run, mutants.items()):
        n = summary.split()[0]
        ok = rc != 0 and summary != "no summary" and not summary.startswith(n + " checks, " + n + " passed") and not tb
        bad += not ok
        print("OK  " if ok else "BAD ", k, rc, summary, fails, "crash" if tb else "", flush=True)
for k, code in schema_cases.items():
    k, rc, summary, fails, wrote, tb = run((k, code), regen=False)
    ok = rc == 1 and not wrote and not tb and any("FAIL Static" in f for f in fails)
    bad += not ok
    print("OK  " if ok else "BAD ", k, "schema:", rc, summary, fails, "wrote workflow.json" if wrote else "no output written",
          "traceback" if tb else "", flush=True)
print("%d bad" % bad)
