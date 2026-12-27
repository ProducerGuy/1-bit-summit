"""Check the preserved archive and the exact scope of the final five errata."""
from pathlib import Path
import csv,hashlib,sys
src=Path(sys.argv[1]);dst=Path(sys.argv[2])
support=dst/'docs/research/repair-21-support/science'
manifest=list(csv.DictReader((support/'third_pass_manifest.tsv').open(),delimiter='\t'))
assert len(manifest)==15
for r in manifest:
 b=(src/r['file']).read_bytes()
 assert r['status']=='FULL'
 assert len(b)==int(r['bytes'])
 assert len(b.decode().splitlines())==int(r['lines'])
 assert hashlib.sha256(b).hexdigest()==r['sha256']
print('15 read-manifest exact hashes, bytes and lines reconcile')
def archival(name,l,claim,correction):
 p=Path('docs/research')/name
 orig=(src/p).read_bytes()
 now=(dst/p).read_bytes()
 assert now.startswith(orig),p
 assert claim in orig.decode().splitlines()[l-1]
 assert correction in now[len(orig):].decode()
 print(name,l,'append-only correction verified')
archival('batch-5-findings.md',40,'90.80 means thinking was on','score of 90.80 does not identify thinking mode')
archival('batch-8-findings.md',27,'come from unconstrained gradient training','does not establish unconstrained gradient training')
archival('batch-8-findings.md',235,'far below PrismML at equal size','32B against PrismML ternary at 1.7B')
archival('batch-15-findings.md',249,'no elementwise nonlinearity','two elementwise products')
archival('batch-10-second-reviewer.md',158,'input widths divide 128','128 divides the dense matrix input widths')
archival('batch-10-second-reviewer.md',275,'tails do not divide 128','not divisible by 128')
archival('integration-review-e4632b6-second-reviewer-support/replay/README.md',5,'F01 to F27','F22 was replaced by E36')
assert 'E36 every map-track task failed' in (src/'docs/research/integration-review-e4632b6-second-reviewer-support/replay/first_reviewer_fresh_attacks_v8.py').read_text().splitlines()[138]
assert 'F22 was replaced by E36' in (src/'docs/research/consensus-13-replay/README.md').read_text().splitlines()[8]
# Scalar reduction of the gated-convolution formula: with B=C=X=k=O=1,
# one nonzero tap and normalized scalar input u as formal independent input,
# output is u**3, not linear in u. Sign/scale encoding is nonidentifying
# under the documented sign times max(abs(scale),1e-5) decoder.
f=lambda u:u*u*u
assert f(2)==8*f(1)!=2*f(1)
assert max(abs(-0.5),1e-5)==max(abs(0.5),1e-5)
assert 2048%128==0 and 128%2048!=0
assert (64+64)%128==0
assert 32!=1.7
i25=(dst/'docs/ideas.md').read_text().splitlines()[32]
assert 'cubic in the normalized inputs' in i25 and 'multilinear in the separate factors' in i25
print('polynomial, signed-encoding, divisor and mismatched-size witnesses pass; I25 distinction explicit')
