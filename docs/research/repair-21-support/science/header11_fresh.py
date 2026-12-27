"""Historical Batch 11 range-helper audit. No network, model or weights."""
import importlib.util,json,sys
from pathlib import Path
r=Path(sys.argv[1]).resolve()
def load(p):
    s=importlib.util.spec_from_file_location("h",r/p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m.parse_header
h=load("docs/research/batch-11-second-reviewer-support/read_safetensors_header.py")
ref=load("scripts/tools/strict_safetensors_header.py")
base=b'{"w":{"dtype":"BF16","shape":[2],"data_offsets":[0,4]}}'
cases=[
 ("valid",base),
 ("unknown field",base.replace(b'"shape"',b'"intruder":0,"shape"')),
 ("non-space padding",base+b"\n"),
 ("unpaired surrogate",base.replace(b'"w"',b'"\\ud800"')),
 ("leading whitespace",b" "+base),
]
def outcome(fn):
    try: fn();return "ACCEPTED"
    except Exception as e:return type(e).__name__
for label,raw in cases:
    a=outcome(lambda:h(raw,8+len(raw)+4));b=outcome(lambda:ref(raw,4))
    print(label,a,b)
    assert a=="ACCEPTED"
    assert b==("ACCEPTED" if label=="valid" else "ValueError")
