"""N21-02: successor of consensus-22-replay/privacy_scan.py.

The old scanner and its exact witnesses are preserved. This checks known
participant identifiers in content and paths, with case and identifier-boundary
coverage, and the explicit co-author signature ban in shared-rules 2A item 1.
The generic technical term producer is not a participant name; capital use in
an exact table header and the permitted commit attribution are not violations.
This is a guard for known names and obvious signatures, not a substitute for a
reviewer's semantic examination of authorship or cited external evidence.
"""
import hashlib
import re
import sys
from pathlib import Path

# Participant names are matched by the SHA-256 of each lower-cased token, so
# that no name is stored in the repository. A token is a run of letters and
# digits; an underscore, a dot or any other character separates tokens.
NAME_DIGESTS = frozenset({
    "09cf980b5ff304ac11b7f6d2c5c263da2a867425798ef5cc5d2ebcf55c4fcd23",
    "60965168ce762e949600281ba6d01fee136e5b6e8257b1f216f9025ed324474c",
    "6f9edcd3408cbda14a837e6a44fc5b7f64ccc9a2477c1498fcb13c777ffb9605",
    "87842a2c9a74c3c2e0d534fde1a6b9990e3393ccee6103b212cd42561d81683b",
    "c70eca6b0f88f44d81a41311647e50fda1ac454ec04ffd442b0eb4743a993131",
    "c857d09db23e6822e3600bc06ad8d58f92ed62bc8efd81c753f77048662cb97d",
    "e12ce8285efc67c6d93d3a122e2589ed95089bcbb775ba5634d94e2b8385db07",
})
_TOKEN = re.compile(r"[A-Za-z0-9]+")


def _named(text):
    return any(hashlib.sha256(t.lower().encode()).hexdigest() in NAME_DIGESTS for t in _TOKEN.findall(text))


# An underscore delimits a name in a filename or machine-style identifier,
# unlike Python's ordinary word boundary. Do not match within unrelated words.
_LEFT = r"(?<![^\W_])"
_RIGHT = r"(?![^\W_])"
_PROD = "Pro" + "ducer"
_MODEL_ABBREVIATION = re.compile(r"(?i)" + _LEFT + "G" + "PT" + _RIGHT + r"(?![-_\u2011]?(?:\d|style\b|family\b))")
_OWNER = re.compile(_LEFT + _PROD + _RIGHT + r"(?! Guy(?![^\W_]))")
# Lowercase producer is ordinary domain vocabulary. A clear conversational
# action by that word as actor, or a standalone owner/author table cell, is not.
_OWNER_ACTION = re.compile(r"(?i)" + _LEFT + _PROD + _RIGHT + r"\s+(?:approved|asked|said|signed|reviewed|responded|replied|requested|stated|wrote)\b")
_OWNER_TABLE = re.compile(r"(?i)\|\s*(?:project owner|owner|author|reviewer)\s*\|\s*" + _PROD + r"\s*\|")
_HEADER = "| Reader | " + _PROD + " | Certificate | Access |"
_SIGNATURE = re.compile(r"(?i)^\s*co-authored-by\s*:")
# Exact reviewed exceptions can retain a cited external scholarly author or
# source that happens to share a known participant identifier. Each exception
# would need explicit path, complete line digest and documented review; none
# is required by the extant research. A generic prose assertion is not a bypass.
REVIEWED_EXTERNAL_LINES = frozenset()
CHECKS = [
    ("em dash", re.compile("\u2014")),
    ("time with UTC offset", re.compile(r"\b\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?\s*[+-]\d{2}:?\d{2}\b")),
    ("absolute machine path", re.compile(
        r"(?<![\w.<])(?:/(?:" + "|".join(
            ["ho" + "me", "ro" + "ot", "Us" + "ers", "m" + "nt",
             "work" + "space", "pri" + "vate", "var/fol" + "ders",
             "t" + "mp", "var/t" + "mp"])
        + r")/|[A-Z]:[\\/]|[a-z]:[\\/][^\s\\/]+[\\/])")),
]


def participant(text, path=False):
    if _named(text) or _MODEL_ABBREVIATION.search(text) or _OWNER_ACTION.search(text) or _OWNER_TABLE.search(text):
        return True
    return bool(_OWNER.search(text if path else text.replace(_HEADER, "")))


def scan(root):
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError("not a repository directory")
    count = 0
    findings = []
    pending = [root]
    while pending:
        directory = pending.pop()
        for path in sorted(directory.iterdir()):
            if path == root / ".git":
                continue
            name = path.relative_to(root).as_posix()
            if participant(path.name, path=True):
                findings.append((name, 0, "participant name in path"))
            if path.is_symlink():
                findings.append((name, 0, "symlink"))
                continue
            if path.is_dir():
                pending.append(path)
                continue
            count += 1
            try:
                if not path.is_file():
                    raise OSError("not a regular file")
                text = path.read_text(encoding="utf-8")
            except (UnicodeError, OSError):
                findings.append((name, 0, "not a readable UTF-8 regular file"))
                continue
            for n, line in enumerate(text.splitlines(), 1):
                if participant(line) and (name, hashlib.sha256(line.encode()).hexdigest()) not in REVIEWED_EXTERNAL_LINES:
                    findings.append((name, n, "participant name"))
                if _SIGNATURE.search(line):
                    findings.append((name, n, "co-author signature"))
                for kind, rx in CHECKS:
                    if rx.search(line):
                        findings.append((name, n, kind))
    return count, sorted(findings)


def main():
    count, findings = scan(sys.argv[1])
    for name, line, kind in findings:
        # Never echo an offending identifier embedded in a relative path.
        safe = "<path-sha256:" + hashlib.sha256(name.encode()).hexdigest() + ">" if participant(name, path=True) else name
        print("BAD %s:%d: %s" % (safe, line, kind))
    print("files scanned: %d; findings: %d" % (count, len(findings)))
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
