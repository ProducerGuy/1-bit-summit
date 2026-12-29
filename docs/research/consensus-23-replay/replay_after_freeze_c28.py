"""Repair 28 after-freeze driver: replay_frozen_c28.py without the two whole-suite packs and the code mutants,
for a rerun of every other invocation after files the full run had used were changed. Repair 28 replay driver: the second reviewer's Repair 27 driver (../repair-27-support/replay_frozen_c27.py),
unchanged except for the additions marked "Repair 28" below. Repair 27 driver: Repair 26 driver (../consensus-22-replay/replay_frozen_c22.py) with explicit Repair 27 additions. Real archive root, external scratch and logs.

No model or external service. Do not run on a moving tree. Stage the current
workflow_check.txt from a successful source-matched checker run first. The
fresh exact-output check below is mandatory before judging a mutant. All logs
are external until the source manifest has been checked. The Repair 19 source
folder, if supplied, must match its historical pins (the witness checks this).

Usage: python3 -I -B replay_after_freeze_c28.py REPO OUT --repair19 DIR --repair21 DIR --repair22-zip ZIP --repair23-zip ZIP [--workers 4]
DIR for --repair19 is the exact Repair 19 archive (pins checked); for --repair21 use the recovered Repair 21 snapshot, not the earlier Repair 20 commit 4b5c211.
"""
import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('repo',type=Path)
ap.add_argument('out',type=Path)
ap.add_argument('--repair19',type=Path,required=True)
ap.add_argument('--repair21',type=Path,required=True)
ap.add_argument('--repair22-zip',type=Path,required=True)
ap.add_argument('--repair23-zip',type=Path,required=True)
ap.add_argument('--workers',type=int,default=4)
a=ap.parse_args();root=a.repo.resolve();out=a.out.resolve();assert not out.is_relative_to(root)
assert (root/'docs/plans/workflow.py').is_file() and not out.exists(), 'use a fresh external output directory'
assert 1<=a.workers<=8
out.mkdir(parents=True);support=root/'docs/research/repair-25-support'
r20=root/'docs/research/consensus-20-replay';r21=root/'docs/research/consensus-21-replay'
r19=root/'docs/research/consensus-19-replay';r18=root/'docs/research/consensus-18-replay'
r22=root/'docs/research/repair-22-support/checker'
r22c=root/'docs/research/consensus-22-replay'   # Repair 26
r27=root/'docs/research/repair-27-support'
r23c=root/'docs/research/consensus-23-replay'   # Repair 28
r19s=root/'docs/research/repair-19-support'
# Independent literal edit table: use the historical runner, not a changed one.
r27ck=r27/'checker'

def snapshot():
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob('*')) if p.is_file() and '.git' not in p.relative_to(root).parts}

before=snapshot(); (out/'frozen-before.json').write_text(json.dumps(before,indent=2)+'\n')

def run(name,cmd,cwd=root):
    print('START',name,flush=True)
    with (out/(name+'.log')).open('wb') as f,(out/(name+'.err')).open('wb') as err:
        p=subprocess.run([sys.executable,'-I','-B',*map(str,cmd)],cwd=cwd,stdout=f,stderr=err)
    (out/(name+'.exit')).write_text(str(p.returncode)+'\n')
    print('EXIT',name,p.returncode,flush=True)
    return name,p.returncode

results=[]
def save():
    (out/'results.tsv').write_text('replay\texit\n'+''.join(f'{n}\t{c}\n' for n,c in results))

n,c=run('generated-current',[r21/'check_generated_current.py',root]); results.append((n,c));save()
if c:
    raise SystemExit('Baseline failed or generated snapshot stale: NO mutant judged')
# Two consolidated historical packs carry the earlier whole-suite edits, rather
# than running obsolete older scripts on knowingly failing baseline layouts.
# The archived parallel copies differ from their originals only in worker count.
# Every named edit alone, not masked by another. Original historical edit 0 was
# superseded by the P6 port; fourth script's edit 6 and 10 overlap, never :all.
specs=[(r20,'p10_make_mutant.py',i) for i in range(1,9)]
specs += [(r20,'p10_make_mutant2.py',i) for i in range(7)]
specs += [(r20,'p10_make_mutant3.py',i) for i in range(2)]
specs += [(r20,'../repair-22-support/checker/p10_retry_port.py',0)]
specs += [(r21,'p10_make_mutant4.py',i) for i in range(11)]
specs += [(r20,'../repair-25-support/n22_01_mutant.py',i) for i in range(3)]
specs += [(r20,'../repair-25-support/n22_03_mutant.py',i) for i in range(2)]
specs += [(r22c,'p10_make_mutant5.py',i) for i in range(4)]   # Repair 26: N20-02, one edit at a time
specs += [(r20,'../repair-27-support/checker/untested_request_member_mutants.py',i) for i in range(6)]  # Repair 27
# Full-suite historical cases refuse only with the exact intended FAIL lines.
def mutant(s):
    folder,script,i=s
    return run(Path(script).stem+'-'+str(i),[folder/'p10_mutant_runner.py',root,'--no-baseline',f'{script}:{i}'])
# Current witnesses, not historical logs. The older source attack is not
# inferred from a modern checker or an unpinned archival source.
checks=[('grounding',[r20/'ground_register.py',root,'--report',out/'grounding-report']),
        ('grounding-mutants',[r20/'ground_register.py',root,'--mutants']),
        ('citations',[root/'docs/plans/research_citations.py',root]),
        ('fr330-historical',[r20/'fr330_witness.py',root,out/'fr330-scratch']),
        ('fr330-scope',[support/'fr330_scope_witness.py',root]),
        ('noda',[support/'n22_02_noda_witness.py',root]),
        ('n20-05-prism-archive',[support/'n20_05_prism_archive_witness.py',root]),
        ('discquant',[support/'discquant_witness.py',root]),
        ('batch3-precision',[support/'n22_04_batch3_witness.py',root]),
        ('stop-dispatch',[support/'stop_dispatch_witness.py',root]),
        ('stop-guard-removals',[support/'n22_01_attack_focused.py',root]),
        ('chronology-guard-removals',[support/'n22_03_attack_focused.py',root]),
        ('chronology',[support/'n22_03_preissue.py',root]),
        ('chronology-exhaustion',[support/'n22_03_exhaustion_interaction.py',root]),
        ('privacy',[r21/'privacy_scan.py',root]),
        ('privacy-injections',[support/'privacy_archive_witness.py',root]),
        ('ledger-paths',[support/'ledger_paths_witness.py',root]),
        ('science-counterexamples',[support/'science_witness.py']),
        ('header-cases',[r20/'header_cases.py',root]),
        ('header-cases-optimized',['-O',r20/'header_cases.py',root]),
        ('fr332',[r21/'fr332_exhaustion.py',root]),
        ('fr330-repair24-pins',[r21/'fr330_consensus21_pins.py',root]),
        ('fr330-repair22-pins',[r22/'fr330_repair22_binding.py',root]),
        ('fr330-repair22-removals',[r22/'fr330_followup_binding_removals.py',root]),
        ('fr330-changed-context',[r22/'fr330_changed_amendment_context.py',root]),
        ('mapping',[r22/'mapping_witness.py',root]),
        ('closed-primary',[support/'closed_primary_current_witness.py',root]),
        ('retry-removal',[r22/'retry_removal_witness.py',root]),
        ('recompute-figures',[r20/'recompute_figures.py',root]),
        ('b13',[r20/'b13_mutant.py',root]),
        ('cli-vocabulary',[r20/'cli_vocab_mutant.py',root]),
        ('header-source',[r20/'header_source_mutants.py',root]),
        ('register-mutants',[r20/'register_mutants.py',root]),
        ('history-branch',[r20/'history_branch_probe.py',root]),
        ('cage-removals',[r20/'cage_rule_removals.py',root]),
        ('p10-equivalent',[r20/'p10_redundant_probe.py',root]),
        ('science-regressions',[r19/'science_regressions.py',root]),
        ('cage',[root/'scripts/cage_projection_check.py']),
        ('script-plants',[r19/'scripts_planted_cases_v19.py',root]),
        ('archive-numbers',[r18/'archive_numbers.py',root]),
        ('archive-moved-blocks',[support/'archive_proof_repair25.py',root]),
        ('flip-sets',[r18/'flip_sets.py',root]),
        ('u3-table',[r18/'u3_table.py',root]),
        ('seed-counts',[r18/'seed_counts.py',root,'0.58']),
        ('verifier-exits',[r18/'verifier_exit_status.py',root]),
        ('fr308',[r18/'fr308_twins.py',root]),
        ('exclusion-reach',[r18/'exclusion_lock_reach.py',root])]
checks += [(f'p09-m{i}',[r20/f'p09_m{i}.py',root]) for i in range(1,5)]
# Repair 26: the consensus 22 pins, the name-aware privacy scan and its injections, and the restored Repair 24 scan.
checks += [('fr330-consensus22-pins',[r22c/'fr330_consensus22_pins.py',root]),
           ('privacy-names',[r22c/'privacy_scan.py',root]),
           ('privacy-names-injections',[r22c/'privacy_archive_witness.py',root]),
           ('privacy-repair24',[r27/'replay_privacy_repair24.py',root])]
# Repair 27: independent cases, original historical scripts preserved.
checks += [('privacy-repair27',[r27/'privacy_scan_repair27.py',root]),
           ('privacy-repair27-injections',[r27/'privacy_archive_witness_repair27.py',root]),
           ('n20-05-repair27',[r27/'n20_05_witness.py']),
           ('n20-02-members',[r27ck/'primary_member_witness.py',root]),
           ('n20-02-member-mutants',[r27ck/'targeted_mutants.py',root,'1']),
           ('fr330-repair27-pins',[r27/'fr330_repair27_pins.py',root]),
           ('c111',[r27/'c111_witness.py',root]),
           ('c165',[r27/'c165_witness.py',root]),
           ('c165-mutant',[r27/'c165_mutation.py',root]),
           ('i26',[r27/'i26_witness.py',root]),
           ('archive-record-counts',[r27/'archive_record_witness.py',a.repair22_zip.resolve(),a.repair23_zip.resolve()]),
           ('row-header-one',[r27/'row_header_replay_honest.py',a.repair19.resolve()]),
           ('row-header-two-control',[r27/'row_header_replay_honest.py',a.repair19.resolve(),a.repair19.resolve()])]
# Repair 28: the consensus 23 pins, the ledger-test witness, and every script a
# ledger test cell names as current that no earlier driver ran.
checks += [('fr330-consensus23-pins',[r23c/'fr330_consensus23_pins.py',root]),
           ('ledger-tests',[r23c/'ledger_tests_witness.py',root]),
           ('blocks-lines',[r18/'blocks_lines.py',root]),
           ('plan-numbers',[r18/'plan_numbers.py',root]),
           ('plans-numbers',[r18/'plans_numbers.py',root]),
           ('register-paths',[r18/'register_paths.py',root]),
           ('cage-certificate-fp16',[root/'docs/research/integration-review-64e1945-second-reviewer-support/full_read/research_b_support/cage_certificate_fp16.py',root]),
           ('grouping-counterexample',[root/'docs/research/integration-review-8ba2b07-second-reviewer-support/coverage/grouping_counterexample.py',root]),
           ('s4-check',[root/'docs/research/integration-review-e4632b6-second-reviewer-support/s4_check.py',root]),
           ('decision-blocks',[r19s/'decision_blocks.py',root]),
           ('dependency-attacks',[r19s/'dependency_attacks.py',root]),
           ('fixture-reason-cases',[r19s/'fixture_reason_cases.py',root/'docs/plans/workflow.py']),
           ('independent-science-attacks',[r19s/'independent_science_attacks.py',root]),
           ('plan-blocks-depends',[r19s/'plan_blocks_depends.py',root]),
           ('structured-refusals',[r19s/'structured_refusals.py',root]),
           ('wiring-cases',[r19s/'wiring_cases.py',root]),
           ('wiring-source-claims',[r19s/'wiring_source_claims.py',root]),
           ('fuzz-histories-v11',[r18/'../consensus-16-replay/fuzz_histories_v11.py',root,'1','200']),
           ('completion-witness',[root/'docs/research/repair-23-support/probes/completion_witness.py','new',root]),
           ('routing-witness',[root/'docs/research/repair-23-support/probes/routing_witness.py','new',root]),
           ('integration-attacks-expected',[r23c/'expected_cases.py',root,'integration_attacks']),
           ('plan-text-attacks-expected',[r23c/'expected_cases.py',root,'plan_text_attacks']),
           ('export-grounding-evidence',[root/'docs/research/repair-22-support/grounding/export_grounding_evidence.py',root,out/'grounding-export'])]
if a.repair21:
    checks.extend([('race',[r22/'race_witness.py',a.repair21.resolve(),root]),('prior-retry',[support/'adversarial_current_witness.py',a.repair21.resolve(),root])])
else: print('NOT RUN: Repair 21 comparative race and retry witnesses require their historical baseline',flush=True)
if a.repair19:checks.append(('repair19-annotation',[r20/'repair19_annotation_attack.py',root,a.repair19.resolve()]))
else:print('NOT RUN: historical Repair 19 annotation attack requires authenticated prior archive',flush=True)
# Independent jobs use separate scratch copies. Two historic runners each have
# four internal workers; parallelize current witnesses with these without
# oversubscribing the heavy full-suite executions indefinitely.
with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers+2) as pool:
    futures=[]
    for name,script in []:  # after-freeze rerun: the packs are not rerun
        rel='docs/research/repair-23-support/replays/'+script
        futures.append(pool.submit(run,name,[r20/'run_earlier_replay.py',root,rel]))
    futures.extend(pool.submit(run,n,cmd) for n,cmd in checks)
    # after-freeze rerun: the code mutants are not rerun
    for future in concurrent.futures.as_completed(futures):
        results.append(future.result());save()
after=snapshot();(out/'frozen-after.json').write_text(json.dumps(after,indent=2)+'\n')
if before!=after:
    print('FAIL frozen source changed',flush=True);raise SystemExit(1)
print('Frozen source unchanged:',len(before),'files; invocations',len(results),'bad',sum(c!=0 for _,c in results),flush=True)
raise SystemExit(any(c!=0 for _,c in results))
