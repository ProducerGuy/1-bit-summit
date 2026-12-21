from pathlib import Path
import ast,json,hashlib
name='docs/research/integration-review-2f69277-second-reviewer-support/fsm_v6.txt'
raw=(Path('1-bit-summit-64e1945')/name).read_bytes()
r=next(i for i in json.load(open('full_64e1945/history_b_assignment.json')) if i['path']==name)
assert hashlib.sha256(raw).hexdigest()==r['sha256']
line=raw.decode().splitlines(keepends=True)[6]
header,tail=line.split('[',1)
a=ast.literal_eval('['+tail.rstrip('\n'))
error=a[0].split(' (',1)[1][:-1]
errlist=repr([error])
suffix=' (as submitted: '+errlist+'; snapshot regenerated: '+errlist+')'
print('CHUNK 15/73 history_b\n===== '+name+' L7-7 =====')
print('Header',repr(header))
print('Error E =',repr(error))
print('S =',repr(suffix))
print('L =',repr(errlist))
encoded=[]
for i,v in enumerate(a):
    t=v.replace(suffix,'<S>').replace(errlist,'<L>').replace(error,'<E>')
    assert t.replace('<S>',suffix).replace('<L>',errlist).replace('<E>',error)==v
    encoded.append(t)
    print(i,t)
back=[v.replace('<S>',suffix).replace('<L>',errlist).replace('<E>',error) for v in encoded]
assert header+repr(back)+'\n'==line
print('ALL', len(a), 'records reconstruct exact line with repr(list), prefix header, newline; source SHA verified.')
print('===== END CHUNK 15 =====')
