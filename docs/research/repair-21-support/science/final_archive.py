"""Append only the remaining confirmed historical slips, not superseded policies."""
from pathlib import Path
import sys,hashlib
root=Path(sys.argv[1]);frozen=Path(sys.argv[2]);support=root/'docs/research/repair-21-support/science'
names='''batch-10-followup-second-reviewer.md batch-10-second-reviewer.md batch-13-comparison.md batch-13-second-reviewer.md batch-14-findings.md batch-14-second-reviewer.md batch-15-comparison.md batch-15-findings.md batch-4-pair-search-comparison.md batch-5-findings.md batch-7-findings.md batch-7-second-reviewer.md batch-8-findings.md batch-9-findings.md batch-9-second-reviewer.md'''.split()
archive={
'batch-5-findings.md':('line 40','The MATH-500 score of 90.80 does not identify thinking mode. That setting must be established from the actual ScaleQ harness; the difference from PrismML\'s reported 74.0 is not proof of which mode was used. Retain the score pair and mark this comparison\'s thinking mode unverified.'),
'batch-8-findings.md':('lines 27 and 235','A signed stored scale proves that it is not literally a nonnegative magnitude statistic at that byte location; it does not establish unconstrained gradient training. A sign-flipped encoding of the same group is another explanation, as batch 9 findings section 3C notes (line 230). The loader\'s floor does not identify the method that chose the scale. Line 235 compares training-free binary BWLA at 32B against PrismML ternary at 1.7B, not equal-sized models or equally precise models. Preserve the reported GSM8K retention observations at their stated sizes and protocols; they do not constitute a same-size test of a training effect.'),
'batch-15-findings.md':('line 249','The gated short-convolution has two elementwise products, so it is nonlinear. It has no separate pointwise nonlinear activation function in the stated bias-free polynomial sublayer. Its degree-three expression is for the sublayer as a function of the normalized inputs; it does not make the entire residual block or input normalization polynomial.'),
'batch-10-second-reviewer.md':('lines 158 and 275','The divisibility statements have their operands reversed. 128 divides the dense matrix input widths exactly, not the reverse. For the proposed tail pool, if its total number of entries is not divisible by 128, reject the strict layout until a padding policy is frozen. The grouping proposal and its evidence are otherwise unchanged.'),
'integration-review-e4632b6-second-reviewer-support/replay/README.md':('line 5','The original README\'s consensus 18 erratum (../../consensus-13-replay/README.md, line 9) also applies to this historical copy. F22 was replaced by E36 in v8: the copied first_reviewer_fresh_attacks_v8.py has E36 at line 139. Thus the list is F01 to F21, F23 to F27 and E36, not all F01 to F27.'),
}
def append():
 for name,(where,body) in archive.items():
  p=root/'docs/research'/name
  title='## Erratum (Repair 21 final archival pass): '+where
  assert title not in p.read_text(),name
  with p.open('a') as f:f.write('\n\n'+title+'\n\n'+body+'\n')
def manifest():
 out=['file\tsha256\tbytes\tlines\tstatus\tmethod']
 for name in names:
  p=frozen/'docs/research'/name;b=p.read_bytes()
  out.append(f'docs/research/{name}\t{hashlib.sha256(b).hexdigest()}\t{len(b)}\t{len(b.decode().splitlines())}\tFULL\tliteral sequential chunks; omissions from tool truncation re-read')
 (support/'third_pass_manifest.tsv').write_text('\n'.join(out)+'\n')
if __name__=='__main__':
 append()
 ideas=root/'docs/ideas.md'
 value=ideas.read_text()
 for old,new in [('The block has no elementwise activation (it is multilinear in its input)','The block has no separate pointwise nonlinear activation function (it is multilinear separately in its branch factors, and cubic in the normalized inputs)'),('The block is multilinear. The factor','The block is multilinear in the separate factors. The factor')]:
  assert value.count(old)==1
  value=value.replace(old,new)
 ideas.write_text(value)
 manifest()
 print('archive files',len(archive),'full literal archive reads',len(names))
