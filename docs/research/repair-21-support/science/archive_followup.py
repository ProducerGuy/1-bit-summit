"""Append-only repairs to uncovered, contradicted statements, after full literal reads.
No measurement or historical probability value is overwritten.
"""
from pathlib import Path
import sys
root=Path(sys.argv[1])
items={
'batch-1-findings.md': (
'lines 207 and 228',
'''The 71.6% sign agreement in line 207 is an endpoint statistic. It does not demonstrate that scratch training was excluded; the same endpoint can be reached by different histories. The claim in line 228 that residual writers can grow without changing the function is false in general: for residual $x$ and branch $v$, replacing $x+v$ by $x+2v$ is not a common rescaling unless the vectors have a special relation. Even common positive rescaling need not preserve RMS normalization with nonzero epsilon. The norm-growth mechanism is a hypothesis for I8, not an identified recipe. The original scale and sign statistics are unchanged.'''),
'batch-2-findings.md': (
'lines 23, 35, 126, 184, 209 and 214',
'''The statement before the table in line 23 does not apply to its two PrismML rows: their training procedure is unknown and their embedding/output uses the stated one-bit format. The universal comparisons in lines 35 and 209 do not follow even from that table: its on-policy row gives 88% on question answering against 64% on GSM8K. Treat a differential knowledge loss as a measured observation in specified matched tasks, not a law over bit widths. Line 126 measures discordant endpoint signs or ternary codes; it does not identify training as the mechanism of their difference. Replacing the 8% differing codes was an intervention on a released file, not reversal of a known training history. Line 184 cannot state that all three methods retain full-precision embedding and output when the BitDistill entry at line 163 says "Not stated". For BitDistill the precision remains unverified in this record. Line 214 confuses the attention value projection and attention output projection: in the usual attention graph the value projection reads the residual, and the output projection writes to it after routing, not the value projection alone. A measured value-matrix sensitivity is not a direct residual-writer sensitivity. Keep the numerical findings and experimental motivation, not these categorical interpretations.'''),
'batch-3-findings.md': (
'lines 73, 75, 77 and 246',
'''The cosine-based 18% flip-mass and amplitude estimates at line 73 are conditional on the scale-proportional and bell-shaped approximations. A global cosine near the Gaussian value does not identify the group distributions. The statement that the released scales were trained freely (lines 75 and 77), and line 246's binary choice between the three tested closed rules and free training, are not identifiable from the endpoints. A mismatch rules out those rules at their tested tolerance only; other deterministic constructions and training trajectories remain possible. The proposed S2 comparisons are informative fingerprint tests, not a reconstruction of the scale production procedure. Preserve all the stated estimates with their conditional interpretation.'''),
'batch-3-comparison.md': (
'line 36',
'''The cosine argument summarized here preserves the assumptions in the findings: Gaussian-like weights and scales proportional to group mean. It does not establish bell-shaped group distributions or an exactly measured 18% flipped weight mass. The amplitude estimates likewise depend on the stated approximation. A direct test would require the groups' bytes and explicit weighting; no new observation is inserted here.'''),
'batch-4-findings.md': (
'lines 109, 236, 246, 254, 271 and 272',
'''Line 109 calls the released 1.7B a model trained after conversion, and lines 246 and 271 assume a rebuild already took place. Its producer's history remains unidentified, so scope these as hypotheses about an unknown endpoint, not prerequisites for all recovery methods. Line 236's concluding assertion of consensus on one scale construction is false: the preceding table describes ParetoQ's learned output-row scale initialized by a statistic, QuEST's statistic recomputed without learning, and BinaryLLM's product of a computed value and a learned factor. The product form is a candidate informed by these distinct recipes, not their common implemented recipe. Line 254's measured fingerprint of one known ParetoQ pair would describe that pair, not every ordinary training procedure. The 73% and 70.2% scores in line 272 are from different suites and protocols and do not order the models on a matched ruler; use them as motivation to test, not proof that one route cannot provide the next step. No historical benchmark number is changed.'''),
'batch-5-comparison.md': (
'lines 33 and 38',
'''Line 33's observation is that 99.997% of the 1-bit scales are exactly representable in BF16. This is not evidence that every scale is BF16-exact, or that the producer computed the scales in BF16 rather than rounding or casting at some later stage. Line 38's shared-start/shared-objective control shows one mechanism compatible with the observed conditional sign-reversal rates; it does not identify the shared objective or start as the actual generating procedure. These are forensic constraints, not determined training history.'''),
}
for name,(where,body) in items.items():
 p=root/'docs/research'/name
 text=p.read_text()
 title="## Erratum (Repair 21 follow-up): "+where
 assert title not in text,name
 with p.open("a") as f:f.write("\n\n"+title+"\n\n"+body+"\n")
p=root/'docs/ideas.md'
if p.exists():
 text=p.read_text()
 old='23.3% of all signs changed in the 1-bit file, every scale a BF16 value'
 new='23.3% of all signs changed in the 1-bit file, 99.997% of scales exactly representable in BF16; this does not identify their computation precision'
 assert text.count(old)==1
 p.write_text(text.replace(old,new))
