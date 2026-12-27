"""Repair 20 historical reproduction, using only pinned archives and static evidence.

Usage: python3 -I -B archive_replay.py <repair20-or-repaired-root> <directory-of-original-three-zips> [<original-repair19-root>]
No language model is loaded. All writes go into a temporary directory.
"""
import csv
import hashlib
import pathlib
import shutil
import subprocess
import sys
import tempfile
import zipfile

root, archive_dir = map(lambda x: pathlib.Path(x).resolve(), sys.argv[1:3])
research = root / 'docs/research'
support = research / 'repair-19-support'
expected = {
    '64e1945': 'a6fcd7eec53da59cb52e6e908b98a54853b2db875f6f67094bab4ee4829ed2e3',
    '8ba2b07': 'e60c22d8491ef705b8ca40ebf0828efb14410525ddf6a893e3d4d7f180bfb458',
    '2b435e9': 'd1d3b33a3fe45e63e94470a0c5bf1f120652f8dae0f9a5bbbc3ecc1ad4b36e45',
}
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def same(label, got, expected_bytes):
    assert got == expected_bytes, label
    print('PASS', label, 'sha256', hashlib.sha256(got).hexdigest())
def run(*args):
    return subprocess.run([sys.executable, '-I', '-B', *map(str,args)], check=True, capture_output=True).stdout
def extract(zp, out, tag):
    assert sha(zp) == expected[tag], tag
    with zipfile.ZipFile(zp) as z:
        assert z.testzip() is None
        for p in z.namelist():
            rel = pathlib.PurePosixPath(p)
            assert not rel.is_absolute() and '..' not in rel.parts and rel.parts[0] == '1-bit-summit-'+tag
        z.extractall(out)
    return out/('1-bit-summit-'+tag)

with tempfile.TemporaryDirectory() as td:
    p = pathlib.Path(td)
    old = {t: extract(archive_dir/('1-bit-summit-'+t+'.zip'), p, t) for t in expected}
    src64 = research / 'integration-review-64e1945-second-reviewer-support/full_read'
    m64 = p/'mapped64'; shutil.copytree(src64,m64)
    m8src = research/'integration-review-8ba2b07-second-reviewer-support/coverage'
    m8 = p/'mapped8'; shutil.copytree(m8src,m8)
    for pat,new,h in [('check_g*_zip.py','check_radix_package.py','bbae7dd45fed9e5ed238fe30250859014faa24a901b22b26ffbd20eb3d306c40'),
                       ('exp_g*3.py','exp_equivalence_note.py','512a4cfca07dd6f7203623c83060aa085bf016fb0bdc62c528ba46fd6c35f957')]:
        for tag in ['64e1945','8ba2b07']:
            matches=list((old[tag]/'scripts/toy').glob(pat)); assert len(matches)==1 and sha(matches[0])==h
            src=matches[0]
            if tag=='64e1945':
                for f in [m64/'research_a_assignment.json',m64/'research_a_ranges.tsv']:
                    text=f.read_text()
                    assert 'scripts/toy/'+new in text
                    f.write_text(text.replace('scripts/toy/'+new,'scripts/toy/'+src.name))
            else: src.rename(src.with_name(new))
    same('N20-05 historical 64e1945 coverage',run(m64/'verify_full_read.py',archive_dir/'1-bit-summit-64e1945.zip',old['64e1945'],m64),(src64/'coverage_verification.log').read_bytes())
    same('N20-05 historical 8ba2b07 coverage',run(m8/'verify_coverage.py',old['8ba2b07']),(m8src/'verify_coverage.log').read_bytes())
    j=p/'judge'; j.mkdir()
    # Historic judge scripts execute only the pre-run declaration/setup from their runner.
    shutil.copytree(root/'docs/plans',j/'docs/plans')
    names={'final-main-parallel-raw.jsonl':'parallel-mutants-raw.jsonl',
           'final-early-static-parallel-raw.jsonl':'parallel-remaining-static-raw.jsonl',
           'final-extra-dynamic-parallel-raw.jsonl':'parallel-extra-dynamic-raw.jsonl',
           'final-exact-baseline.log':'baseline-check.log','final-exact-baseline-error.log':'baseline-error.log'}
    for original,name in names.items(): shutil.copyfile(support/original,j/name)
    shutil.copyfile(support/'final-exact-baseline-runner.log',p/'judge-replay.log')
    runner=support/'whole_suite_mutants_repair19.py'
    # Declaration order here is the recorded old case catalogue. The raw logs are archival,
    # not a run of Repair21.
    if len(sys.argv)>3:
        frozen19=pathlib.Path(sys.argv[3])
        shutil.rmtree(j/'docs/plans')
        shutil.copytree(frozen19/'docs/plans',j/'docs/plans')
        same('N20-06 archived 98-case judge',run(support/'judge_static_mutants.py',runner,j),(support/'final-static-mutants.log').read_bytes())
        same('N20-06 archived 106-case judge',run(support/'judge_parallel_replay.py',runner,j,support/'whole-suite-mutants-raw.jsonl'),(support/'whole-suite-mutants-final.log').read_bytes())
        same('FR319 Repair19 annotation witness',run(research/'consensus-20-replay/repair19_annotation_attack.py',root,frozen19),(research/'consensus-20-replay/repair19_annotation_attack.log').read_bytes())
    else:
        print('N20-06 archived judges and FR319 pre-fix witness require the original Repair19 snapshot; not run')
    # Verify the exact historical coverage inventory retained the corrected filing hashes
    # and original CRLF line endings; archive errata after those historic bytes are allowed.
    coverage = support/'coverage.tsv'
    raw=coverage.read_bytes(); assert raw.count(b'\r\n')==raw.count(b'\n')==1032
    rows=list(csv.DictReader(coverage.open(),delimiter='\t')); assert len(rows)==len({r['path'] for r in rows})==1031
    for path in ['docs/research/second-reviewer-repair-19.md','docs/research/consensus-19-replay/peer-readme.md']:
        row=next(r for r in rows if r['path']==path)
        file=root/path
        # The stored bytes precede appended consensus20 errata.
        n=int(row['bytes'])
        assert hashlib.sha256(file.read_bytes()[:n]).hexdigest()==row['sha256']
    print('PASS N20-07 filing digests and 1032 CRLF lines')
print('PASS archival replays')
