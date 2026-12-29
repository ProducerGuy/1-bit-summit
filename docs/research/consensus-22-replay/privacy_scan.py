"""N21-02 (successor of consensus-21-replay/privacy_scan.py, which it extends with participant names): scan every delivered text file in a checkout or extracted ZIP.

Usage: python3 -I -B docs/research/consensus-22-replay/privacy_scan.py REPO
Refuses a participant's personal or product name (shared rules 2A item 1:
participants are identified by role only; "Producer Guy" and model or
dataset names such as GPT-2, GPT-style and openai/gsm8k are allowed), em
dashes, times of day followed by UTC offsets, absolute machine paths,
symlinks, and files that cannot be read as UTF-8. The repository is
a text-only deliverable. Git metadata is not part of the delivered tree.
Captured temporary machine paths are redacted as well. Prints relative paths
and line numbers only; never copies an offending value.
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


CHECKS = [
    ("participant name", re.compile(r"\b" + "G" + r"PT\b(?![-\u2011]?(?:\d|style|family))")),
    ("participant name", re.compile(r"\b" + "Pro" + r"ducer\b(?! Guy)(?! \|)")),
    ("em dash", re.compile("\u2014")),
    ("time with UTC offset", re.compile(r"\b\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?\s*[+-]\d{2}:?\d{2}\b")),
    ("absolute machine path", re.compile(
        r"(?<![\w.<])(?:/(?:" + "|".join(
            ["ho" + "me", "ro" + "ot", "Us" + "ers", "m" + "nt",
             "work" + "space", "pri" + "vate", "var/fol" + "ders",
             "t" + "mp", "var/t" + "mp"])
        + r")/|[A-Z]:[\\/]|[a-z]:[\\/][^\s\\/]+[\\/])")),
]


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
                if _named(line):
                    findings.append((name, n, "participant name"))
                for kind, rx in CHECKS:
                    if rx.search(line):
                        findings.append((name, n, kind))
    return count, sorted(findings)


def main():
    count, findings = scan(sys.argv[1])
    for name, line, kind in findings:
        print("BAD %s:%d: %s" % (name, line, kind))
    print("files scanned: %d; findings: %d" % (count, len(findings)))
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
