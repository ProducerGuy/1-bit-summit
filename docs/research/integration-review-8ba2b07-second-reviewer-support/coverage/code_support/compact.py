"""Lossless semantic table projection. No repo code executed or modified; AST literals only.
The exact graph JSON node metadata, dependency order, producer order and declaration fields
are retained. Independent redundant fields reconstructed and compared to each original table.
Crosswalk rendering checked separately against all original byte contents, using reviewed data.
"""
import ast, json, hashlib
from pathlib import Path
from collections import defaultdict
here=Path(__file__).resolve().parent
p=here.parent.parent/'1-bit-summit-8ba2b07/docs/plans'
def parse(name):
    tree=ast.parse((p/name).read_text())
    return {s.targets[0].id:ast.literal_eval(s.value) for s in tree.body if isinstance(s,ast.Assign)}
a=parse('catalogue.py'); c=parse('contract.py')
j=json.loads((p/'workflow.json').read_text())
n=j['nodes']; dl=j['declarations']; sig=a['SIGNATURES']; inputs=a['INTERFACES']
assert set(j)=={'nodes','declarations'} and set(n)==set(dl)==set(sig)
rec=[]
def encode(k, x):
    d=dl[k]; assert set(x)=={'what','kind','deps'}|({'producers'} if x['kind']=='input' else set())
    assert set(d)=={'role','fam','lin','ops','ra','floor','out'}|({'ikind'} if x['kind']=='input' else set())
    assert all(set(t)=={'on','need'} for t in x['deps'])
    row=[k,x['what'],x['kind'],d['role'],d['fam'],d['lin'],d['ops'],d['ra'],d['floor'],d['out'],
         [[t['on'],t['need']] for t in x['deps']]]
    if x['kind']=='input':
        row.extend([d['ikind'],x['producers']])
    return row
for k,x in n.items():rec.append(encode(k,x))
assert len(rec)==655
def decode(rows):
    N,D={},{}
    for k,what,kind,role,fam,lin,ops,ra,floor,out,deps,*tail in rows:
        N[k]={'what':what,'kind':kind,'deps':[dict(on=x,need=y) for x,y in deps]}
        D[k]=dict(role=role,fam=fam,lin=lin,ops=ops,ra=ra,floor=floor,out=out)
        if tail:
            D[k]['ikind'],N[k]['producers']=tail
    return {'nodes':N,'declarations':D}
# Compact textual format stores exact field values and list order; decoding round-trip.
nodefile=here/'nodes_compact.jsonl'; nodefile.write_text(''.join(json.dumps(x,separators=(',',':'),ensure_ascii=False)+'\n' for x in rec))
z=decode([json.loads(s) for s in nodefile.read_text().splitlines()]); assert z==j
# Derive redundant data table fields using only decoded graph, not originals.
N,D=z['nodes'],z['declarations']
deps={k:sorted((t['on'],t['need']) for t in v['deps']) for k,v in N.items()}
nodes={k:{**{f:v for f,v in d.items() if f!='ikind'},'kind':N[k]['kind']} for k,d in D.items()}
ip={k:dict(kind=D[k]['ikind'],producers=sorted(v['producers'])) for k,v in N.items() if v['kind']=='input'}
owners=defaultdict(list)
for k,v in ip.items():owners[v['kind']].append(k)
assert nodes==c['NODES'] and deps==c['DEPS'] and ip==c['INPUTS'] and dict(owners)==c['KIND_OWNER']
sig2={k:(v['kind'],v['role'],v['fam'],v['lin'],tuple(v['ops']),tuple(v['ra']),v['floor'],tuple(v['out'])) for k,v in nodes.items()}
assert sig2==sig
if2={k:(v['kind'],tuple(v['producers']),tuple(sorted((r,need) for r, ds in deps.items() for d,need in ds if d==k))) for k,v in ip.items()}
assert if2==inputs
assert c['DECLASSIFY']=={k:{'port':port,'fields':c['DECLASSIFY'][k]['fields'],'from':list(src),'to':list(to)}
                          for k,(port,src,to) in a['RELEASES'].items()}
# Keep port fields exactly once and exact producer/recipient sets. Include release records
# explicitly even though most graph data overlaps: role boundaries matter.
extras={k:v for k,v in a.items() if k not in ('SIGNATURES','INTERFACES','RELEASES')}
extra_contract={k:v for k,v in c.items() if k not in ('NODES','DEPS','INPUTS','KIND_OWNER')}
def rows(tables):
  for name,t in tables.items():
    for k,v in t.items():
       yield [name,k,v]
# For edge-pair tuple keys, reconstruct key from JSON array; catalogue uses tuples throughout;
# recursively convert where needed to retain per-table original structure and verify full equality.
def tuplify(x): return tuple(tuplify(y) for y in x) if isinstance(x,list) else x
for name,ts in [('catalogue_extra',extras),('contract_extra',extra_contract)]:
   f=here/(name+'.jsonl')
   f.write_text(''.join(json.dumps(row,separators=(',',':'),ensure_ascii=False)+'\n' for row in rows(ts)))
   rebuilt=defaultdict(dict)
   for line in f.read_text().splitlines():
       tbl,k,v=json.loads(line)
       rebuilt[tbl][tuplify(k)]=tuplify(v) if name=='catalogue_extra' else v
   assert dict(rebuilt)==ts
assert set(a)=={'SIGNATURES','INTERFACES','RELEASES','STARTS','OUTPUT_CLASSES','TASK_ASSETS','COMPOSITES','RECIPE_BINDINGS'}
assert set(c)=={'EDGE_POLICY','RECEIPTS','DECLASSIFY','INPUTS','KIND_OWNER','DEPS','NODES'}
# Read every non-table paragraph/comment in the two data files separately (outside AST assignment
# bodies, plus inline comments). Full semantic values above; white space is not substantive.
import tokenize,io
for name in ('catalogue.py','contract.py'):
 raw=(p/name).read_text(); tree=ast.parse(raw)
 with (here/(name+'.prose')).open('w') as f:
  print(ast.get_docstring(tree,clean=False),file=f)
  for tok in tokenize.generate_tokens(io.StringIO(raw).readline):
   if tok.type==tokenize.COMMENT: print(tok.start[0],tok.string,file=f)
# Original JSON exact regeneration with the saved dictionary key order of JSON's canonical renderer.
assert json.dumps(z,indent=1,sort_keys=True)==(p/'workflow.json').read_text()
h=hashlib.sha256((p/'contract.py').read_bytes()).hexdigest()
assert h+'\n'==(p/'contract.sha256').read_text()
print('Lossless exact data round-trip: 655 graph + declaration records; all fields and list order; all seven contract tables; all eight catalogue tables. Exact JSON bytes and contract.sha256 verified.')
for f in [nodefile,*here.glob('*extra.jsonl')]:
 print(f.name, len(f.read_text().splitlines()),f.stat().st_size)
# Human compact rows (no names abridged; missing data is "-"; exact values/list order)
def join(a):return ','.join(a) or '-'
def split(a):return [] if a=='-' else a.split(',')
edge={'pass':'','cond':'?','done':'!','receipt':'~','disp':'%','outcome':'^'}
e_inv={v:k for k,v in edge.items()}
def encode_tsv(row):
    k,what,kind,role,fam,lin,ops,ra,floor,out,ds,*tail=row
    a=[k,what,'/'.join([kind,role,fam,lin,join(ops),join(ra),floor or '-',join(out)]),
       join([edge[n]+d for d,n in ds])]
    if tail:a+= [tail[0],join(tail[1])]
    return '\t'.join(a)
def decode_tsv(line):
    k,what,sg,deps,*tail=line.split('\t')
    kind,role,fam,lin,ops,ra,floor,out=sg.split('/')
    dd=[(s[1:],e_inv[s[0]]) if s[0] in e_inv else (s,'pass') for s in split(deps)]
    row=[k,what,kind,role,fam,lin,split(ops),split(ra),None if floor=='-' else floor,split(out),[list(x) for x in dd]]
    if tail:row.extend([tail[0],split(tail[1])])
    return row
f=here/'nodes_compact.tsv'
f.write_text('\n'.join(map(encode_tsv,rec))+'\n')
assert [decode_tsv(x) for x in f.read_text().splitlines()]==rec
print('Human compact TSV: node, description, kind/role/family/lineage/operations/campaign/floor/outputs, ordered deps, input kind (if any), producers (if any); "-" means empty/null; edge sigil: pass none, ? cond, ! done, ~ receipt, % disp, ^ outcome.')
print(f.name,len(f.read_text().splitlines()),f.stat().st_size)
