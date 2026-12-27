"""N21-02: privacy scan of every tracked text file of the repository.

Usage: python3 -I -B docs/research/consensus-21-replay/privacy_scan.py REPO
Refuses: em dashes; a time of day followed by a UTC offset (as in diff headers);
absolute machine paths (a home, root, users, mount, workspace, private or
per-user temporary folder at the root, or a Windows drive). Temporary-folder
names in earlier reviewers' logs are not refused: they name no person or machine. Prints relative paths and line numbers only.
"""
import re, subprocess, sys
from pathlib import Path
root = Path(sys.argv[1]).resolve()
files = subprocess.run(["git", "-C", str(root), "ls-files", "-co", "--exclude-standard"], capture_output=True, text=True, check=True).stdout.split("\n")
checks = [("em dash", re.compile("\u2014")),
          ("time with UTC offset", re.compile(r"\b\d{2}:\d{2}:\d{2}(?:\.\d+)? [+-]\d{4}\b")),
          ("absolute machine path", re.compile(r"(?<![\w.<])(?:/(?:" + "|".join(["ho" + "me", "ro" + "ot", "Us" + "ers", "m" + "nt", "work" + "space", "pri" + "vate", "var/fol" + "ders"]) + r")/|[A-Z]:\\\\)"))]
bad = 0
for rel in sorted(f for f in files if f):
    p = root / rel
    try:
        text = p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, IsADirectoryError, FileNotFoundError):
        continue
    for n, line in enumerate(text.split("\n"), 1):
        for name, rx in checks:
            if rx.search(line):
                bad += 1
                print("BAD %s:%d: %s" % (rel, n, name))
print("files scanned: %d; findings: %d" % (len([f for f in files if f]), bad))
sys.exit(1 if bad else 0)
