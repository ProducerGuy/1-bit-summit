from pathlib import Path
import ast,json,hashlib
name='docs/research/integration-review-eb08246-second-reviewer-support/replay/fsm_v6_p7.txt'
raw=(Path('1-bit-summit-8ba2b07')/name).read_bytes()
r=next(i for i in json.load(open('exhaustive_8ba2b07/history_b_assignment.json')) if i['path']==name)
assert hashlib.sha256(raw).hexdigest()==r['sha256']
line=raw.decode().splitlines(keepends=True)[6]
header,tail=line.split('[',1)
a=ast.literal_eval('['+tail.rstrip('\n'))
error=a[0].split(' (',1)[1][:-1]
errlist=repr([error])
suffix=' (as submitted: '+errlist+'; snapshot regenerated: '+errlist+')'
print('CHUNK 51/53 history_b\n===== '+name+' L7-7 =====')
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
print('ALL 178 records (0 through 177) reconstruct exact line with repr(list), prefix header, newline; source SHA verified.')
print('===== END CHUNK 51 =====')
