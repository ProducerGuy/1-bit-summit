"""Compare generated register/renderings on the exact input (no model work)."""
import sys, pathlib,pprint,hashlib,json
r=pathlib.Path(sys.argv[1]).resolve(); p=r/'docs/plans'; sys.path.insert(0,str(p))
import workflow as w
src=(p/'contract.py').read_text(); d=w.derive(w.N,w.DECL,w.CT)
order=['NODES','DEPS','INPUTS','KIND_OWNER','EDGE_POLICY','DECLASSIFY','RECEIPTS']
render=src[:src.index('NODES = ')]+''.join(f'{k} = {pprint.pformat(d[k],width=118,sort_dicts=True)}\n\n' for k in order).rstrip()+'\n'
out={"nodes":w.N,"declarations":{k:{**v,"ops":sorted(v["ops"]),"ra":sorted(v["ra"]),"out":sorted(v["out"])} for k,v in w.DECL.items()}}
for name, data in [('contract.py',render.encode()),('crosswalk.md',w.render_crosswalk(w.CAT).encode()),('workflow.json',json.dumps(out,indent=1,sort_keys=True).encode())]:
 expected=(p/name).read_bytes(); print(name,len(data),len(expected),data==expected,hashlib.sha256(data).hexdigest()); assert data==expected
