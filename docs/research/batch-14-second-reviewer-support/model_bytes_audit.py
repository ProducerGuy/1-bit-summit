"""Read published Safetensors metadata and compare BF16/F16/F32 tensor bytes.
No model is constructed or executed. Run with local files or public HTTPS URLs.
Example: python model_bytes_audit.py header FILE --out header.json
         python model_bytes_audit.py compare FILE1 model.embed_tokens.weight FILE2 lm_head.weight --out tie.json
HTTP must return exact 206 ranges, rejects a 200/full body. No credentials.
"""
import argparse, hashlib, json, pathlib, re, struct, urllib.request, math
import numpy as np
class Source:
 def __init__(self, p): self.p=p; self.remote=p.startswith('https://');self.size=None
 def read(self,start,n):
  if n==0:return b''
  if not self.remote:
   with open(self.p,'rb') as f: f.seek(start);data=f.read(n)
   self.size=pathlib.Path(self.p).stat().st_size
  else:
   req=urllib.request.Request(self.p,headers={'Range':f'bytes={start}-{start+n-1}','Accept-Encoding':'identity'})
   with urllib.request.urlopen(req,timeout=60) as r:
    if r.status!=206:raise RuntimeError(f'expected 206, got {r.status}')
    m=re.fullmatch(r'bytes (\d+)-(\d+)/(\d+)',r.headers.get('Content-Range',''))
    if not m or tuple(map(int,m.groups()[:2]))!=(start,start+n-1):raise RuntimeError('wrong Content-Range')
    size=int(m.group(3));
    if self.size is not None and size!=self.size:raise RuntimeError('source size changed')
    self.size=size;data=r.read(n+1)
  if len(data)!=n:raise RuntimeError(f'short/long response {len(data)} vs {n}')
  return data
WIDTH={'BF16':2,'F16':2,'F32':4,'F64':8,'I8':1,'U8':1,'BOOL':1,'I16':2,'U16':2,'I32':4,'U32':4,'I64':8,'U64':8,'F8_E4M3':1,'F8_E5M2':1}
def inspect(s):
 prefix=s.read(0,8);n=struct.unpack('<Q',prefix)[0]
 if not 2<=n<=100_000_000:raise ValueError('implausible header length')
 raw=s.read(8,n);h=json.loads(raw)
 intervals=[]
 for name,t in h.items():
  if name=='__metadata__':continue
  a,b=t['data_offsets']; shape=t['shape'];dt=t['dtype'];count=math.prod(shape)
  if not all(isinstance(v,int) and v>=0 for v in shape) or not 0<=a<=b:raise ValueError(name)
  if dt in WIDTH and b-a!=count*WIDTH[dt]:raise ValueError('byte count '+name)
  intervals.append((a,b,name))
 end=0
 for a,b,name in sorted(intervals):
  if a!=end:raise ValueError('gap or overlap '+name)
  end=b
 if s.size!=8+n+end:raise ValueError('file size/header mismatch')
 return {'source':s.p,'file_size_bytes':s.size,'header_length':n,'header_sha256':hashlib.sha256(raw).hexdigest(),'data_start':8+n,'header':h},raw

def compare(a,ka,b,kb):
 ha,_=inspect(a);hb,_=inspect(b);ta=ha['header'][ka];tb=hb['header'][kb]
 if ta['dtype']!=tb['dtype'] or ta['shape']!=tb['shape']:raise ValueError('shape/dtype differ')
 dt=ta['dtype'];n=math.prod(ta['shape']);width=WIDTH[dt];aa=ha['data_start']+ta['data_offsets'][0];bb=hb['data_start']+tb['data_offsets'][0]
 if dt not in ['BF16','F16','F32']:raise ValueError('unsupported numeric comparison')
 h1=hashlib.sha256();h2=hashlib.sha256();bitdiff=numdiff=nan_or_inf=0;maxabs=0.
 def decode(data):
  if dt=='BF16':return (np.frombuffer(data,dtype='<u2').astype('<u4')<<16).view('<f4').astype('float64')
  return np.frombuffer(data,dtype='<f2' if dt=='F16' else '<f4').astype('float64')
 for pos in range(0,n,2**20):
  m=min(n-pos,2**20-pos%2**20);x=a.read(aa+pos*width,m*width);y=b.read(bb+pos*width,m*width)
  h1.update(x);h2.update(y);u=np.frombuffer(x,dtype=f'<u{width}');v=np.frombuffer(y,dtype=f'<u{width}');bitdiff+=int(np.count_nonzero(u!=v))
  xx,yy=decode(x),decode(y);numdiff+=int(np.count_nonzero(xx!=yy));finite=np.isfinite(xx)&np.isfinite(yy);nan_or_inf+=int((~finite).sum());
  if finite.any():maxabs=max(maxabs,float(np.max(np.abs(xx[finite]-yy[finite]))))
 return {'source_a':a.p,'tensor_a':ka,'source_b':b.p,'tensor_b':kb,'shape':ta['shape'],'dtype':dt,'elements':n,'bytes_per_tensor':n*width,'sha256_a':h1.hexdigest(),'sha256_b':h2.hexdigest(),'bit_identical':bitdiff==0,'bit_different_elements':bitdiff,'numeric_unequal_elements_ieee':numdiff,'nonfinite_pairs':nan_or_inf,'max_abs_difference_finite':maxabs,'note':'IEEE NaN != NaN; bit difference counts signed zeros separately; max excludes nonfinite pairs.'}

def main():
 p=argparse.ArgumentParser();sub=p.add_subparsers(dest='cmd',required=True);h=sub.add_parser('header');h.add_argument('file');h.add_argument('--out',required=True);c=sub.add_parser('compare');c.add_argument('file_a');c.add_argument('tensor_a');c.add_argument('file_b');c.add_argument('tensor_b');c.add_argument('--out',required=True);args=p.parse_args()
 if args.cmd=='header':result,raw=inspect(Source(args.file));pathlib.Path(args.out+'.raw').write_bytes(raw)
 else:result=compare(Source(args.file_a),args.tensor_a,Source(args.file_b),args.tensor_b)
 pathlib.Path(args.out).write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
