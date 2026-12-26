"""Malformed byte-header fixtures for current B1 referenced archived readers; static only."""
import runpy, tempfile, struct, pathlib, sys
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "1-bit-summit-5a4a999")
r13=runpy.run_path(str(root/'docs/research/batch-13-second-reviewer-support/read_header.py'))
r14=runpy.run_path(str(root/'docs/research/batch-14-second-reviewer-support/model_bytes_audit.py'))
cases=[
 ("valid",b'{"a":{"dtype":"U8","shape":[1],"data_offsets":[0,1]}}', b'\0'),
 ("float offsets",b'{"a":{"dtype":"F16","shape":[1],"data_offsets":[0.0,2.0]}}',b'\0'*2),
 ("boolean offsets",b'{"a":{"dtype":"U8","shape":[1],"data_offsets":[false,true]}}',b'\0'),
 ("boolean shape",b'{"a":{"dtype":"U8","shape":[true],"data_offsets":[0,1]}}',b'\0'),
 ("unknown dtype",b'{"a":{"dtype":"BOGUS","shape":[1],"data_offsets":[0,1]}}',b'\0'),
 ("duplicate names",b'{"a":{"dtype":"U8","shape":[1],"data_offsets":[0,1]},"a":{"dtype":"U8","shape":[1],"data_offsets":[0,1]}}',b'\0'),
 ("invalid metadata",b'{"__metadata__":false,"a":{"dtype":"U8","shape":[1],"data_offsets":[0,1]}}',b'\0'),
]
with tempfile.TemporaryDirectory() as tmp:
 p=pathlib.Path(tmp)/"synthetic.safetensors"
 for name,h,payload in cases:
  p.write_bytes(struct.pack('<Q',len(h))+h+payload)
  fns=[("batch13",lambda:r13['validate'](h,len(payload))),("batch14",lambda:r14['inspect'](r14['Source'](str(p))))]
  for reader,fn in fns:
   try: fn(); out="ACCEPTED"
   except Exception as e: out="REJECTED "+type(e).__name__+": "+str(e)
   print(name,reader,out)
