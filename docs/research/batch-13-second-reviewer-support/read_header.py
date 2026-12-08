#!/usr/bin/env python3
"""Metadata only. No model loader. Usage: read_header.py REPO FULL_COMMIT FILE OUTDIR.
Reject non-range responses before reading their bodies. Save exact header bytes.
"""
import sys, urllib.request, urllib.parse, re, struct, json, hashlib, math, pathlib
SIZES={'BOOL':1,'U8':1,'I8':1,'I16':2,'U16':2,'F16':2,'BF16':2,'I32':4,'U32':4,'F32':4,'I64':8,'U64':8,'F64':8,'F8_E4M3':1,'F8_E5M2':1}
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError('duplicate JSON key '+k)
        out[k]=v
    return out
def validate(data,payload):
    obj=json.loads(data,object_pairs_hook=unique); spans=[]
    for name,t in obj.items():
        if name=='__metadata__': continue
        shape=t['shape']; a,b=t['data_offsets']; dtype=t['dtype']
        if any(type(x)!=int or x<0 for x in shape): raise ValueError(name+' shape')
        if not 0<=a<=b<=payload or b-a!=math.prod(shape)*SIZES[dtype]: raise ValueError(name+' offsets')
        spans.append((a,b,name))
    end=0
    for a,b,name in sorted(spans):
        if a!=end: raise ValueError(name+' gap or overlap')
        end=b
    if end!=payload: raise ValueError('trailing payload')
    return obj
def read_range(url,a,b,total=None):
    req=urllib.request.Request(url,headers={'Range':f'bytes={a}-{b}','Accept-Encoding':'identity','User-Agent':'summit-metadata-audit/1'})
    with urllib.request.urlopen(req,timeout=30) as r:
        m=re.fullmatch(r'bytes (\d+)-(\d+)/(\d+)',r.headers.get('Content-Range',''))
        if r.status!=206 or not m: raise ValueError('server did not honor byte range')
        x,y,z=map(int,m.groups())
        if (x,y)!=(a,b) or (total is not None and z!=total): raise ValueError('inconsistent Content-Range')
        data=r.read(b-a+2)
        if len(data)!=b-a+1: raise ValueError('bad response length')
        return data,z
if __name__=='__main__':
    if sys.argv[1:]==['--self-test']:
        assert validate(b'{"a":{"dtype":"F16","shape":[2,3],"data_offsets":[0,12]}}',12)['a']['shape']==[2,3]
        try: validate(b'{"a":{"dtype":"F16","shape":[2,3],"data_offsets":[0,10]}}',10)
        except ValueError: pass
        else: raise AssertionError('invalid length accepted')
        print('synthetic header checks passed'); sys.exit(0)
    repo,rev,file,out=sys.argv[1:]
    if not re.fullmatch('[0-9a-f]{40}',rev): raise ValueError('full commit SHA required')
    url='https://huggingface.co/'+repo+'/resolve/'+rev+'/'+urllib.parse.quote(file)
    prefix,total=read_range(url,0,7); n=struct.unpack('<Q',prefix)[0]
    if not 0<n<=100_000_000 or n+8>total: raise ValueError('invalid header length')
    data,_=read_range(url,8,7+n,total); obj=validate(data,total-8-n)
    p=pathlib.Path(out);p.mkdir(parents=True,exist_ok=True); stem=repo.replace('/','__')+'__'+rev+'__'+file.replace('/','__')
    (p/(stem+'.header.bin')).write_bytes(prefix+data)
    (p/(stem+'.json')).write_text(json.dumps(obj,indent=2))
    (p/(stem+'.provenance.json')).write_text(json.dumps({'url':url,'file_length':total,'header_length':n,'header_sha256':hashlib.sha256(prefix+data).hexdigest(),'tensor_count':len(obj)-('__metadata__' in obj)},indent=2))
