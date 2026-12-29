"""N21-02: exercise the consensus 22 scanner on an extracted archive and injected privacy violations."""
import importlib.util
import sys
import tempfile
from pathlib import Path

root = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location(
    "privacy_scan", root / "docs/research/consensus-22-replay/privacy_scan.py")
privacy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(privacy)
count, bad = privacy.scan(root)
expected = sum(p.is_file() for p in root.rglob("*")
               if ".git" not in p.relative_to(root).parts)
assert count == expected and not bad, (count, expected, bad)
print("Archive control:", count, "files, all scanned, no findings")
# No real name is stored here: the name cases plant a synthetic token whose
# digest is added to the scanner's set for this test only.
import hashlib
assert len(privacy.NAME_DIGESTS) == 7, len(privacy.NAME_DIGESTS)
_PLANTED = "Zqvplanted"
privacy.NAME_DIGESTS = privacy.NAME_DIGESTS | {hashlib.sha256(_PLANTED.lower().encode()).hexdigest()}
with tempfile.TemporaryDirectory() as td:
    test = Path(td)
    (test / "nested").mkdir()
    cases = {
        "dash": (chr(8212), "em dash"),
        "header": ("12:34:56" + " +0123", "time with UTC offset"),
        "iso": ("2026-01-01T12:34:56" + "+01:00", "time with UTC offset"),
        "unix": ("/" + "ho" + "me/example/a", "absolute machine path"),
        "tmp": ("/" + "t" + "mp/example/a", "absolute machine path"),
        "windows": ("C:" + chr(92) + "example" + chr(92) + "a", "absolute machine path"),
        "lowerdrive": ("c:" + chr(92) + "example" + chr(92) + "a", "absolute machine path"),
        "assistant": ("Reviewed by " + _PLANTED, "participant name"),
        "vendor": (_PLANTED.lower() + " review", "participant name"),
        "connector": ("read through " + _PLANTED.upper(), "participant name"),
        "codename": ("asked by " + _PLANTED, "participant name"),
        "model-person": ("G" + "PT replied", "participant name"),
        "owner-person": ("Pro" + "ducer approved", "participant name"),
    }
    for name, (value, _) in cases.items():
        (test / "nested" / name).write_text(value, encoding="utf-8")
    (test / "invalid").write_bytes(bytes([255]))
    allowed = "Pro" + "ducer Guy; G" + "PT-2; G" + "PT-style; | Reader | Pro" + "ducer | Access |; openai/gsm8k\n"
    (test / "allowed").write_text(allowed, encoding="utf-8")
    (test / "link").symlink_to(test / "allowed")
    count, findings = privacy.scan(test)
    assert count == len(cases) + 2, count
    actual = {(name, kind) for name, _, kind in findings}
    expected = {("nested/" + name, kind) for name, (_, kind) in cases.items()}
    expected.add(("invalid", "not a readable UTF-8 regular file"))
    expected.add(("link", "symlink"))
    assert actual == expected, (actual, expected)
    print("Injected cases:", len(expected), "of", len(expected), "refused")
