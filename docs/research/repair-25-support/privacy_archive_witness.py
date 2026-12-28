"""Exercise N21-02 on an extracted archive and injected privacy violations."""
import importlib.util
import sys
import tempfile
from pathlib import Path

root = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location(
    "privacy_scan", root / "docs/research/consensus-21-replay/privacy_scan.py")
privacy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(privacy)
count, bad = privacy.scan(root)
expected = sum(p.is_file() for p in root.rglob("*")
               if ".git" not in p.relative_to(root).parts)
assert count == expected and not bad, (count, expected, bad)
print("Archive control:", count, "files, all scanned, no findings")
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
    }
    for name, (value, _) in cases.items():
        (test / "nested" / name).write_text(value, encoding="utf-8")
    (test / "invalid").write_bytes(bytes([255]))
    count, findings = privacy.scan(test)
    assert count == len(cases) + 1, count
    actual = {(name, kind) for name, _, kind in findings}
    expected = {("nested/" + name, kind) for name, (_, kind) in cases.items()}
    expected.add(("invalid", "not a readable UTF-8 regular file"))
    assert actual == expected, (actual, expected)
    print("Injected cases:", len(expected), "of", len(expected), "refused")
