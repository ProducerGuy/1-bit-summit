"""N21-02: fresh case and path attack of the Repair 27 successor.

Also verify every original privacy class on the current source. Do not insert
personal identifiers into any delivered source or print the injected strings.
"""
import importlib.util
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
root = Path(sys.argv[1]).resolve()
scanner = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root / 'docs/research/repair-27-support/privacy_scan_repair27.py'
spec = importlib.util.spec_from_file_location('privacy', scanner)
privacy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(privacy)
count, bad = privacy.scan(root)
assert not bad and count == sum(p.is_file() for p in root.rglob('*') if '.git' not in p.relative_to(root).parts), (count, bad)
print('Archive control:', count, 'paths, no findings')
# No real name is stored here: the name cases plant a synthetic token whose
# digest is added to the scanner's set for this test only.
import hashlib
assert len(privacy.NAME_DIGESTS) == 7, len(privacy.NAME_DIGESTS)
_PLANTED = "Zqvplanted"
privacy.NAME_DIGESTS = privacy.NAME_DIGESTS | {hashlib.sha256(_PLANTED.lower().encode()).hexdigest()}
with tempfile.TemporaryDirectory() as td:
    t = Path(td)
    (t/'nested').mkdir()
    cases = {
       'dash': (chr(8212), 'em dash'),
       'header': ('12:34:56' + ' +0123', 'time with UTC offset'),
       'iso': ('2026-01-01T12:34:56' + '+01:00', 'time with UTC offset'),
       'unix': ('/' + 'ho' + 'me/example/a', 'absolute machine path'),
       'tmp': ('/' + 't' + 'mp/example/a', 'absolute machine path'),
       'windows': ('C:' + chr(92) + 'example' + chr(92) + 'a', 'absolute machine path'),
       'lowerdrive': ('c:' + chr(92) + 'example' + chr(92) + 'a', 'absolute machine path'),
       'assistant': ('Reviewed by ' + _PLANTED, 'participant name'),
       'vendor': (_PLANTED.lower() + ' review', 'participant name'),
       'connector': ('read through ' + _PLANTED.upper(), 'participant name'),
       'codename': ('asked by ' + _PLANTED, 'participant name'),
       'model-person': ('G' + 'PT replied', 'participant name'),
       'owner-person': ('Pro' + 'ducer approved', 'participant name'),
       'lower-product': ('g' + 'pt replied', 'participant name'),
       'title-product': ('G' + 'pt replied', 'participant name'),
       'lower-owner-action': ('pro' + 'ducer approved', 'participant name'),
       'owner-table': ('| Owner | Pro' + 'ducer | approved |', 'participant name'),
       'owner-identifier': ('owner=' + _PLANTED + '_approved', 'participant name'),
       'signature': ('Co-' + 'authored-by: second reviewer', 'co-author signature'),
    }
    for name,(value,_) in cases.items():
        (t/'nested'/name).write_text(value)
    # Verify a privacy fault in the filename without exposing its value.
    bad_name = 'reviewer_' + _PLANTED + '.md'
    (t/bad_name).write_text('')
    (t/'invalid').write_bytes(bytes([255]))
    allowed = 'Pro'+'ducer Guy; G'+'PT-2; G'+'PT-style; g'+'pt-family; | Reader | Pro'+'ducer | Certificate | Access |; openai/gsm8k; ordinary producer node; producer loop.\n'
    (t/'allowed').write_text(allowed)
    (t/'link').symlink_to(t/'allowed')
    c, findings = privacy.scan(t)
    expected = {('nested/'+name,kind) for name,(_,kind) in cases.items()}
    expected.update({(bad_name,'participant name in path'),('invalid','not a readable UTF-8 regular file'),('link','symlink')})
    actual = {(name,kind) for name,_,kind in findings}
    assert c == len(cases)+3 and actual == expected, 'wrong findings; examine scratch privately'
    print('Injected cases:',len(expected),'of',len(expected),'refused; valid controls accepted')
