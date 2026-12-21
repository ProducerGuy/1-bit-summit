from pathlib import Path
import ast,re,shutil
root=Path.cwd(); audit=root/'audit_2b435e9'; supp=root/'deliver_2b435e9/support'
script=supp/'replay/whole_suite_mutants_v9.py'
module=ast.parse(script.read_text())
expect={}
for n in module.body:
 if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('mutants','schema_cases') for t in n.targets):
  name=n.targets[0].id
  expect.update({k:name for k in ast.literal_eval(n.value)})
logs=['whole_suite_mutants_v9.log','whole_suite_completion.log','schema_replay_only.log']
results={k:[] for k in expect}
for f in logs:
 p=audit/f
 if not p.exists():continue
 shutil.copyfile(p,supp/f)
 for l in p.read_text().splitlines():
  m=re.match(r'^(OK|BAD)\s+(\S+)\s',l)
  if m and m[2] in results:results[m[2]].append((m[1],f))
completed=[k for k,v in results.items() if v]; missing=[k for k,v in results.items() if not v]; bad=[k for k,v in results.items() if any(s=='BAD' for s,f in v)]
print('Unique cases',len(completed),'of',len(expect),'bad',len(bad),'missing',missing)
lines=['# Replay accounting, exact local archive 2b435e9','',f'Supplied whole-suite corpus: {len(completed)}/{len(expect)} unique cases observed, {len(bad)} bad by the supplied runner predicate. {len(missing)} not yet independently observed. There are 25 graph/registry mutants and 3 schema cases. A split completion invocation and separate schema replay used the same source runner and case bodies, not a new checker. Duplicate results count once.','', 'The original and split-run logs are included; if any are incomplete, only the rows logged below count. The independent new whole-suite W1-W4 cases are separate. A source-code mutation rejected by the checker is an expected successful test, not a passed broken graph.','', '| Case | Type | Result | Log(s) |','|---|---|---|---|']
for k in expect:
 v=results[k];lines.append(f'| {k} | {expect[k]} | '+(' / '.join(s for s,f in v) if v else 'NOT VERIFIED')+' | '+', '.join(f for s,f in v)+' |')
lines += ['', 'Other executed checks:', '', '- Baseline: 417/417; cmp exit 0; workflow.log and the committed workflow_check.txt have the same SHA-256 (3225a93ccfffb47505ceee56c89a679e6049bf7e20a3c3c8c5798a67e3077d98).', '- first_reviewer_fresh_attacks_v9: 0 misses.', '- recipe_cases_v9: no BAD line.', '- fuzz_schedules_v9 seed 7: 361 accepted, 639 refused, 0 crashes; seed 23: 370 accepted, 630 refused, 0 crashes.', '- Prior direct catalogue, route, disposition and S4 checks run; old fresh_e463.py has obsolete fixture arguments and ends at newly rejected bare unavailability. Its actual log is retained, not counted as a clean replay.', '- Fresh W1-W4 CLI runs: W1/W2/W3 exit 0 with 417/417, W4 exit 1 with no JSON but generic error. Fresh C and I cases in their logs, including the cut witness. No model jobs.', '- Consensus 11 and 12 separate historical replay scripts were not rerun as standalone corpora in this round. The supplied v9 cumulative tests include ported earlier cases; separate older-source outputs are not independently certified.']
(supp/'replay_status.md').write_text('\n'.join(lines)+'\n')
