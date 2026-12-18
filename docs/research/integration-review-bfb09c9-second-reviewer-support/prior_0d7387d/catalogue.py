"""Render every contract entry and graph declarations for independent review."""
import ast,json,runpy,sys,hashlib,pathlib
root=pathlib.Path(sys.argv[1]); w=runpy.run_path(str(root/'docs/plans/workflow.py')); c=w['CT']; g=w['N']; d=w['DECL']
source=(root/'docs/plans/contract.py').read_text(); tree=ast.parse(source)
tables=['NODES','INPUTS','EDGE_POLICY','DECLASSIFY','RECEIPTS','CROSS_SCOPE','KIND_OWNER']
lines={}
for n in tree.body:
    if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name):
        name=n.targets[0].id
        if isinstance(n.value,ast.Dict): lines[name]={ast.literal_eval(k):k.lineno for k in n.value.keys if k is not None}
        else: lines[name]={'_':n.lineno}
def canon(v):
    if isinstance(v,set):return sorted(v)
    return str(v)
out=pathlib.Path(sys.argv[2])
with (out/'contract_entry_ledger.tsv').open('w') as f:
    f.write('table\tline\tkey\tentry\tgraph_dependencies\n')
    for name in tables:
        entries=c[name].items() if isinstance(c[name],dict) else ((str(x),x) for x in sorted(c[name]))
        for k,v in entries:
            line=lines[name].get(k,lines[name].get('_','?'))
            deps=';'.join(x['on']+':'+x['need'] for x in g[k]['deps']) if name=='NODES' else ''
            f.write(f'{name}\t{line}\t{k}\t{json.dumps(v,default=canon,sort_keys=True,separators=(",",":"))}\t{deps}\n')
with (out/'catalogue_counts.txt').open('w') as f:
    for n in tables: print(n,len(c[n]),file=f)
    for n in sorted(c):
        if n.isupper() and n not in tables:
            print(n,lines.get(n,{}).get('_',min(lines.get(n,{}).values(),default='?')),len(c[n]) if hasattr(c[n],'__len__') else c[n],file=f)
    print('Expected equality from shipped derive:',{k:c[k]==v for k,v in w['derive'](g,d).items()},file=f)
