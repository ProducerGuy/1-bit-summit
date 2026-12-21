"""Verified lossless text views for repetitive artifacts. The reader inspects all emitted records/ranges.
For deltas, exact retained lines are references to already-read baseline.
For dictionary substitution, tokens are unique and reversible, read each dictionary phrase plus all represented lines.
"""
from pathlib import Path
import hashlib,json,sys,difflib,re,ast
root=Path(__file__).resolve().parent.parent/'1-bit-summit-8ba2b07'
a=root/'docs/research/integration-review-2f69277-second-reviewer-support'
b=root/'docs/research/integration-review-eb08246-second-reviewer-support'
def read(p):return p.read_bytes().decode()
def compress(txt):
    # same schema message is duplicated twice per mutation; identify escaped quotes variants.
    phrases=[]
    for m in re.finditer(r"schema: the contract has tables .{10,400}?required .{10,300}?\]",txt):
        s=m.group()
        if txt.count(s)>2 and s not in phrases:phrases.append(s)
    phrases.sort(key=len,reverse=True)
    out=txt
    pairs=[]
    for s in phrases:
        if out.count(s)<2:continue
        marker=f'@@SCHEMA{len(pairs)}@@'
        assert marker not in txt
        pairs.append((marker,s));out=out.replace(s,marker)
    recon=out
    for marker,s in reversed(pairs):recon=recon.replace(marker,s)
    assert recon==txt
    for marker,s in pairs:print(marker,"=",repr(s))
    return out
def delta(base,p):
    orig=read(base).splitlines(keepends=True); cur=read(p).splitlines(keepends=True)
    print(f'=== {p.relative_to(root)} {len(cur)} lines via {base.relative_to(root)} ===')
    recon=[]
    for tag,i,j,k,l in difflib.SequenceMatcher(None,orig,cur,autojunk=False).get_opcodes():
        if tag=='equal':
            print(f'L{k+1}-{l} == base L{i+1}-{j}')
            recon.extend(orig[i:j])
        elif tag=='delete':
            print(f'base L{i+1}-{j} absent')
        else:
            print(f'L{k+1}-{l} {tag}')
            print(compress(''.join(cur[k:l])),end='')
            recon.extend(cur[k:l])
    assert ''.join(recon).encode()==p.read_bytes()
    print('=== VERIFIED exact reconstruction',hashlib.sha256(p.read_bytes()).hexdigest(),'===')
if sys.argv[1]=='log1':
    base=a/'baseline.txt'
    for p in sorted(a.glob('Y*_full_suite.txt')):delta(base,p)
elif sys.argv[1]=='log2':
    base=a/'baseline.txt'
    for p in sorted((a/'replay').glob('*_full_suite.txt')):
        if p.name!='M14_full_suite.txt':delta(base,p)
elif sys.argv[1]=='m14':delta(a/'baseline.txt',a/'replay/M14_full_suite.txt')
elif sys.argv[1]=='fsm':
    p=a/'fsm_v6.txt';lines=read(p).splitlines(keepends=True)
    print(''.join(lines[:6]),end='');print(compress(lines[6]),end='')
    print('=== VERIFIED exact line 7 dictionary reconstruction ===')
elif sys.argv[1]=='log3':
    base=a/'baseline.txt'
    for p in [b/'full_mutants/E01.txt',b/'full_mutants/E31.txt',b/'replay/M02_full_suite.txt',b/'replay/X05_full_suite.txt',b/'replay/X14_full_suite.txt']:
        delta(base,p)
elif sys.argv[1]=='table':
    # exact TSV value dictionaries: each cell either exact literal or reference to value, no omission.
    p=b/'catalogue_rows'/sys.argv[2];raw=read(p);rows=raw.splitlines(keepends=True)
    header=rows[0];print(header,end='')
    start,end=map(int,sys.argv[3:5])
    fields=[line.removesuffix('\r\n').removesuffix('\n').split('\t') for line in rows[1:]]
    counts={}
    for row in fields[start-2:end-1]:
        for val in row[2:]:counts[val]=counts.get(val,0)+1
    d={s:f'@{i}' for i,s in enumerate([s for s,n in counts.items() if n>2 and len(s)>6])}
    for s,k in d.items():print(k,"=",s)
    print(f'=== {sys.argv[2]} L{start}-{end}; "=" in previous_value means exactly current_value; @ references dictionary ===')
    recon=[]
    for i in range(start,end+1):
        row=fields[i-2]
        out=[d.get(s,s) for s in row]
        if row[2]==row[3]:out[3]='='
        print(f'{i}: '+'\t'.join(out))
        rev={v:k for k,v in d.items()};rr=[rev.get(s,s) for s in out]
        if rr[3]=='=':rr[3]=rr[2]
        ending='\r\n' if rows[i-1].endswith('\r\n') else '\n' if rows[i-1].endswith('\n') else ''
        recon.append('\t'.join(rr)+ending)
    assert ''.join(recon)==''.join(rows[start-1:end])
    print('=== VERIFIED exact TSV reconstruction ===')
