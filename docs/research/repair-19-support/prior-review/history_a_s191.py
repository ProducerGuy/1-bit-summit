"""Recompute FR-256 from archived per-candidate transcription, no model run."""
import csv,itertools,decimal,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path("1-bit-summit-5a4a999")
rows=list(csv.DictReader((p/"docs/research/batch-14-second-reviewer-support/s191_transcription.csv").open()))
D=decimal.Decimal
for cohort in ("Qwen","Devstral"):
    r=[(D(x["composite"]),D(x["KLD"])) for x in rows if x["cohort"]==cohort]
    for inclusive in (True,False):
        pairs=[(a,b) for a,b in itertools.combinations(r,2) if a[0]!=b[0] and (abs(a[0]-b[0])<=D(".02") if inclusive else abs(a[0]-b[0])<D(".02"))]
        wins=sum((a[0]-b[0])*(a[1]-b[1])<0 for a,b in pairs)
        ties=sum(a[1]==b[1] for a,b in pairs)
        pct=100*(wins+.5*ties)/len(pairs)
        print(cohort,"<=" if inclusive else "<","2pp",len(r),"candidates",len(pairs),"pairs",wins,"wins",ties,"proxy ties",f"{pct:.6f}%")
