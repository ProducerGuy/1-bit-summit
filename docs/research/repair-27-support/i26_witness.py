"""I26's anatomy and claim are read against the recorded LFM3 architecture, not a model run."""
import math
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[3]
source = (root / 'docs/research/batch-10-findings.md').read_text()
ideas = (root / 'docs/ideas.md').read_text()
rules = (root / 'docs/plans/conversion-track.md').read_text()


def verify(source, ideas, rules):
    arch = source.split('### 2B. The graph', 1)[1].split('### 2C.', 1)[0]
    tensor = source.split('### 3B. Every kind of tensor, and how the format applies', 1)[1].split('### 3C.', 1)[0]
    assert 'Width 2,048' in arch and '24 blocks' in arch
    assert '`o = operator(norm_in(h))`, `o = norm_out(o)`, `h = h + o`' in arch
    assert '`f = mlp(norm_in2(h))`, `f = norm_out2(f)`, `h = h + f`' in arch
    assert '`W2(silu(W1 x) * (W3 x))`' in arch
    assert 'Feed-forward, three matrices in each of 24 blocks' in arch
    assert 'Attention queries, keys, values, projection out, 11 blocks' in arch
    assert 'Head-gate matrices, 16 by 2,048, 11 blocks' in arch
    assert 'Convolution projections in and out, 13 blocks' in arch
    assert '| Gain after a sublayer | No | No | Yes, 48 vectors | Cannot be moved: it sits after a normalization and before the residual sum | 16 groups if made binary |' in tensor
    assert 'Normalization gains are under the binary rule in the strict track. The named track keeps gains in 16 bits' in rules
    # The 24 blocks have two post-sublayer gains per block, but 153 block matrices.
    gains = 24 * 2
    matrices = 24 * 3 + 11 * (4 + 1) + 13 * 2
    assert (gains, gains * 2048, matrices) == (48, 98304, 153)
    row, = [r for r in ideas.splitlines() if r.startswith('| I26 |') and r.count('|') == 9]
    cells = row.split('|')[1:-1]
    assert len(cells) == 8
    claim, evidence, limit, odds = cells[3:7]
    assert 'after every converted matrix' not in claim
    assert 'learned gain per channel before residual addition' in claim
    assert 'uniform positive scaling of a sublayer\'s final output matrix' in claim
    assert 'zero-epsilon idealization' in claim and 'actual norm epsilon and arithmetic are checked' in claim
    assert 'In the named 16-bit gain track' in claim
    assert 'The 48 gain vectors do not follow the individual converted matrices inside those sublayers' in claim
    assert 'with frozen signs the strict arm trains only legal group scales' in claim
    assert 'batch-10-findings.md`, sections 2B and 3B' in evidence
    assert 'not the strict target, where those 98,304 gains are binary' in limit
    assert odds.strip() == 'LFM3-1.7B converts at least as well as LFM2-1.2B under one recipe: 60%'
    assert '| I26 | LFM3 post-sublayer gains as a named 16-bit arm against strict gain scales, a diagnostic of A5 |' in ideas
    return gains, matrices


def norm(v, g, eps):
    d = math.sqrt(sum(x*x for x in v) / len(v) + eps)
    return [gi*xi/d for xi, gi in zip(v, g)]


print('PASS I26 source and eight-cell claim: %d gain vectors; %d block matrices; 98,304 post-sublayer gains; original odds retained' % verify(source, ideas, rules))
v, g = [1., 3.], [2., 4.]
scaled = [2*x for x in v]
assert norm(v, g, 0.) == norm(scaled, g, 0.)
assert norm(v, g, 1e-3) != norm(scaled, g, 1e-3)
print('PASS final-output positive scaling cancels at epsilon zero, not exactly at finite epsilon')
controls = [
    ('per-matrix claim', source, ideas.replace('The 48 gain vectors do not follow the individual converted matrices inside those sublayers', 'training has a 16-bit gain per output channel after every converted matrix'), rules),
    ('unrestricted strict gains', source, ideas.replace('with frozen signs the strict arm trains only legal group scales', 'the strict arm learns an independent 16-bit gain per channel'), rules),
    ('unqualified finite epsilon', source, ideas.replace('zero-epsilon idealization; the actual norm epsilon and arithmetic are checked', 'actual finite-precision architecture'), rules),
    ('wrong gain count in architecture', source.replace('Yes, 48 vectors', 'Yes, 153 vectors'), ideas, rules),
]
for label, src, idea, rule in controls:
    assert (src, idea, rule) != (source, ideas, rules)
    try:
        verify(src, idea, rule)
    except AssertionError:
        print('PASS refused ' + label)
    else:
        raise SystemExit('FAIL admitted ' + label)
