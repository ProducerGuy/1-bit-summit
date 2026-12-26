"""U3: do cheap measures rank trained binary students the way next-token accuracy does?
Reads a fixed list of smol_train.py training logs from the results folder given as the argument: the two main runs
(main_comp.json, main_round.json) and the six pilot runs, whose logs are committed as the printed output
pilot_*.txt (their JSON lines are read). Reports rank correlation with accuracy for KL, top-token agreement and
perplexity over (a) all trained checkpoints, (b) the close set: checkpoints from the compensating start only,
(c) checkpoints from the rounding start only. Accuracy is on 4,032 held-out positions; its standard error is printed."""
import json, os, sys, numpy as np
from scipy.stats import spearmanr
LOGS = ['main_comp.json', 'main_round.json', 'pilot_comp_0.0003.txt', 'pilot_comp_0.001.txt', 'pilot_comp_0.003.txt',
        'pilot_round_0.001.txt', 'pilot_round_0.003.txt', 'pilot_round_0.01.txt']
def read(path):
    if path.endswith('.json'): return json.load(open(path))
    return [json.loads(line) for line in open(path) if line.startswith('{')]
rows = []
for name in LOGS:
    log = read(os.path.join(sys.argv[1], name))
    if any('init' not in r for r in log): print(f"skipped {name}: a record has no init field"); continue
    for r in log:
        rows.append((name.rsplit('.', 1)[0], r['init'], r['step'], r['kl'], r['agree'], r['ppl'], r['acc']))
seen = set(); uniq = []
for r in rows:
    key = (r[1], round(r[3], 6), round(r[6], 6))
    if key not in seen: seen.add(key); uniq.append(r)
def rep(name, sel):
    if len(sel) < 4: print(f"{name}: too few"); return
    a = np.array([[r[3], r[4], r[5], r[6]] for r in sel]); acc = a[:, 3]
    print(f"{name}: {len(sel)} checkpoints, accuracy {acc.min():.3f} to {acc.max():.3f}; rank correlation with accuracy: "
          f"KL {spearmanr(-a[:, 0], acc)[0]:+.2f}, agreement {spearmanr(a[:, 1], acc)[0]:+.2f}, perplexity {spearmanr(-a[:, 2], acc)[0]:+.2f}")
rep('all', uniq); rep('compensating start', [r for r in uniq if r[1] == 'comp']); rep('rounding start', [r for r in uniq if r[1] == 'round'])
close = [r for r in uniq if r[6] >= 0.16]; rep('accuracy at least 16%', close)
print(f"standard error of one accuracy figure near 18%: {np.sqrt(0.18 * 0.82 / 4032):.4f}")
for r in sorted(uniq, key=lambda r: -r[6])[:14]: print(f"  {r[0]:>22} step {r[2]:>3}  KL {r[3]:.3f}  agree {r[4]:.3f}  ppl {r[5]:8.1f}  acc {r[6]:.4f}")
