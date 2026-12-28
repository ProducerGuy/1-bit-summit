#!/usr/bin/env python3
"""Literal review display/acknowledgement helper. Nothing is marked read by display, inventory, hashing, or parsing. A reviewer must actually read each full visible chunk before explicit ack. Never acknowledge truncated output. All roles and bytes recorded; exact identical aliases are inventory only, not separate displays."""
import argparse,hashlib,json,os,sys
from pathlib import Path
base=Path(__file__).resolve().parent; root=base/'input/1-bit-summit-692a61a'
a=argparse.ArgumentParser();a.add_argument('lane',choices=['science','archive','checker','root','root-priority','root-priority2','root-priority3','science-priority','archive-priority','science-tail','science-archive','checker-archive','root-archive','science-archive2','science-extra-archive','checker-extra-archive','science-gap-final']);a.add_argument('command',choices=['status','show','ack','ack-show']);a.add_argument('--limit',type=int,default=32000); a.add_argument('--token');args=a.parse_args()
items=json.loads((base/'assignments'/f'{args.lane}.json').read_text());sp=base/'records'/f'{args.lane}.state.json';lp=base/'records'/f'{args.lane}.ack.jsonl';state=json.loads(sp.read_text()) if sp.exists() else {'index':0,'offset':0,'pending':None,'bytes':0,'chunks':0};
def status():
 print(f"{args.lane}: {state['index']}/{len(items)} complete files; {state['bytes']}/{sum(i['bytes'] for i in items)} acknowledged bytes; {state['chunks']} acknowledged chunks; current offset {state['offset']}; pending {state['pending']['token'] if state['pending'] else 'none'}")
 if state['index']<len(items): print('NEXT',items[state['index']]['path'])
def store(s):
 tmp=sp.with_suffix('.tmp');tmp.write_text(json.dumps(s));os.replace(tmp,sp)
def candidate(limit):
 i,o=state['index'],state['offset'];remaining=limit;out=[]
 while i<len(items) and remaining>0:
  item=items[i];p=root/item['path']; b=p.read_bytes(); assert len(b)==item['bytes'] and hashlib.sha256(b).hexdigest()==item['sha256'];
  if len(b)==0: end=0
  else:
   end=min(len(b),o+remaining)
   if end<len(b):
    # Prefer a reasonably close complete line. Long lines are explicitly byte sliced without omitted content.
    nl=b.rfind(b'\n',o,end)
    if nl>=o+min(remaining//2,4000):end=nl+1
    else:
     while end>o and b[end]&0xc0==0x80:end-=1
   if end<=o:break
  out.append(dict(id=item['id'],path=item['path'],start=o,end=end,size=len(b),sha256=item['sha256'],lines_before=b.count(b'\n',0,o),lines_to=b.count(b'\n',0,end)))
  remaining-=end-o+240
  if end==len(b):i+=1;o=0
  else:o=end;break
 if not out:return None
 token=hashlib.sha256(json.dumps(out,sort_keys=True).encode()).hexdigest()[:16];return {'token':token,'parts':out,'next_index':i,'next_offset':o}
def show():
 if state['index']==len(items):status();return
 pending=state['pending'] or candidate(args.limit)
 assert pending; state['pending']=pending;store(state)
 for p in pending['parts']:
  print(f"\n===== FILE {p['id']}: {p['path']} bytes [{p['start']},{p['end']}) of {p['size']}, LF before/through {p['lines_before']}/{p['lines_to']} =====",flush=True)
  if p['start']==p['end']==0:print('[EMPTY FILE - no lines]')
  else:
   t=(root/p['path']).read_bytes()[p['start']:p['end']].decode('utf-8');sys.stdout.write(t);sys.stdout.flush();
   if not t.endswith('\n'):print()
  print(f"===== END FILE SEGMENT {p['id']} =====",flush=True)
 print(f"\n===== END LITERAL CHUNK {pending['token']}; read fully before ACK; if output truncated DO NOT ACK =====",flush=True)
def ack():
 p=state['pending'];assert p and args.token==p['token'],'ack requires exact literal display token';
 with lp.open('a') as f:f.write(json.dumps(p,sort_keys=True)+'\n');f.flush();os.fsync(f.fileno())
 state['index']=p['next_index'];state['offset']=p['next_offset'];state['bytes']+=sum(x['end']-x['start'] for x in p['parts']);state['chunks']+=1;state['pending']=None;store(state);status()
if args.command=='status':status()
elif args.command=='show':show()
elif args.command=='ack':ack()
else:ack();show()
