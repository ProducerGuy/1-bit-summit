"""Replay the archived Repair 19 header witness with exact mode reporting.

Usage: python3 -I -B row_header_replay_honest.py FINAL_REPAIR19
   or: python3 -I -B row_header_replay_honest.py OLD_REPAIR19 FINAL_REPAIR19
The original census digest, job enumeration, filter, judge, and status are
unchanged. The output names path positions without disclosing machine paths.
"""
import hashlib
from pathlib import Path

historical = Path(__file__).resolve().parents[1] / 'consensus-19-replay/row_header_replay_v19.py'
source = historical.read_bytes()
assert hashlib.sha256(source).hexdigest() == '2fc55ad3c186e87257fd669518ba45dd53893c80e9f5448aff5265a19804c446'
source = source.decode('utf-8')
old = "print(folder,len(j),'header jobs',sum(x[1][0]=='REGISTER_HEADERS' for x in j),flush=True)"
new = "print('path',len(all_jobs)+1,len(j),'header jobs',sum(x[1][0]=='REGISTER_HEADERS' for x in j),flush=True)"
assert source.count(old) == 1
source = source.replace(old, new)
old = "print('PASS all 7364 job identities match recorded census; same-process order checked with two paths; affected header jobs 23',flush=True)"
new = """print('PASS all 7364 job identities match recorded census; ' + ('same-process order checked with two paths' if len(all_jobs)==2 else 'single-path census only, no ordered comparison') + '; affected header jobs 23',flush=True)"""
assert source.count(old) == 1
source = source.replace(old, new)
exec(compile(source, str(historical), 'exec'), {'__file__': str(historical), '__name__': '__main__'})
