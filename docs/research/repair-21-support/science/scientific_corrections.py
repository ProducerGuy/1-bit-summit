"""Static check of repaired reader adoption and forecast provenance. No model runs.
Usage: python3 -I -B scientific_corrections.py REPOSITORY
"""
from pathlib import Path
import sys, re
root=Path(sys.argv[1])
def read(p):return (root/p).read_text()
def row(p,id):
 return next(x for x in read(p).splitlines() if x.startswith("| "+id+" |"))
def must(label,cond):
 print(("PASS" if cond else "FAIL")+" "+label)
 if not cond: raise SystemExit(1)
c9=row("PLAN.md","C9")
must("C9 explicitly historic reader and strict B1 adoption", "strict range-response checks do not imply strict header validation" in c9 and "not as a B1 validator" in c9 and "scripts/tools/strict_safetensors_header.py" in c9)
must("batch 11 added erratum documents malformed cases","historical range-reader" in read("docs/research/batch-11-second-reviewer.md") and "acquisition" in c9)
r1=row("docs/ranked-work.md","1")
r2=row("docs/ranked-work.md","2")
r10=row("docs/ranked-work.md","10")
r11=row("docs/ranked-work.md","11")
i29=row("docs/ideas.md","I29")
hist1=next(x for x in read("docs/research/batch-5-findings.md").splitlines() if x.startswith("| Sign and scale training from the same model reaches a step |"))
hist2=next(x for x in read("docs/research/batch-5-comparison.md").splitlines() if x.startswith("| Sign and scale training reaches a step |"))
hist3=next(x for x in read("docs/research/batch-5-comparison.md").splitlines() if x.startswith("| Scale-only training reaches a step |"))
histk=next(x for x in read("docs/research/bonsai-2-5-whitepaper-notes.md").splitlines() if x.startswith("| Binary kernels cost under one point"))
def ends(line):return tuple(map(int,re.findall(r'(?<!\w)(\d+)%',line)))[:2]
print("archived lifts: rank 1",ends(hist1),ends(hist2),"rank 2",ends(hist3),"kernel",ends(histk))
must("rank1 baseline 67 -> 71 -> 72",ends(hist1)==(67,71) and ends(hist2)==(71,72) and "72% |" in r1)
must("rank1 provenance split","from 67% to 71%" in r11 and "from 71% to 72%" in r11 and "section 7" in r11)
must("rank2 53 -> 55 historical; 53 retained", ends(hist3)==(53,55) and "53% |" in r2 and "53% to 55%" in r2 and "assumption is withdrawn" in r2)
must("rank2 erratum present","increase from 53% to 55% is therefore not retained" in read("docs/research/batch-5-comparison.md"))
must("kernel 40 -> 30 historical; 40 retained", ends(histk)==(40,30) and "historical 40% judgment" in i29 and "withdrawn 40%-to-30%" in i29)
must("C18 open in all current rank-10 summary", "C18 remains open for the exact staging pin" in r10 and "two published papers (four models)" in r10)
must("no new joint probability from the marginal forecasts", "marginal judgments of 72% and 53% alone do not give the probability" in read("docs/ranked-work.md"))
must("one-neuron boundary is explicit","for one neuron with sign weights" in read("docs/ranked-work.md") and "does not establish, the many-layer hypothesis" in read("docs/ranked-work.md"))
print("all scientific correction predicates pass")
