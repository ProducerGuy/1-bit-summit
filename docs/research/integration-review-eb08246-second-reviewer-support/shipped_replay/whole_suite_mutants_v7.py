"""Each mutant must make the unchanged built-in suite fail. Usage: python3 -I -B whole_suite_mutants_v7.py <repo root>"""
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
}
def run(item):
    k, code = item
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        for f in ["contract.py", "contract.sha256", "workflow.py", "catalogue.py", "crosswalk.md", "inventory.md"]:
            shutil.copy(root / f, tmp / f)
        p = tmp / "workflow.py"
        code += "\nCT.update(derive(N,DECL,CT))"
        p.write_text(p.read_text().replace('if __name__ == "__main__":', code + '\n\nif __name__ == "__main__":', 1))
        r = subprocess.run([sys.executable, "-I", "-B", str(p)], capture_output=True, text=True)
        return k, r.returncode, next((x for x in r.stdout.splitlines() if "checks," in x), "no summary"), \
            [x[:200] for x in r.stdout.splitlines() if x.startswith("FAIL ")][:2]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    for res in pool.map(run, mutants.items()):
        print(*res, flush=True)
