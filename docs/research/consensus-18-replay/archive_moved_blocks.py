"""Consensus 18, FR-088 (S-21): every line of the archive of PLAN sections 1A and 1B that is not its header (lines 1
to 3), a heading, a blank line or an erratum (an "Errata" line and what follows it up to the next heading) occurs
verbatim in PLAN.md of the commit before the one that added the archive (ed8ba1e), read from the repository's
history. The commit is found from the history, never by a fixed hash; before the archive is committed it is HEAD.
A COMMIT argument names it explicitly. Exits 1 otherwise.
Usage: python3 -I -B archive_moved_blocks.py REPO [COMMIT]"""
import os
import subprocess
import sys

root = sys.argv[1]
ARCH = "docs/research/plan-sections-1a-1b-2026-12-26.md"
arch = open(os.path.join(root, ARCH), encoding="utf-8").read().split("\n")


def git(*args):
    return subprocess.run(["git", "-C", root] + list(args), capture_output=True, text=True, check=True).stdout


if len(sys.argv) > 2:
    base = git("rev-parse", "--verify", sys.argv[2] + "^{commit}").strip()
else:
    added = git("log", "--diff-filter=A", "--format=%H", "--", ARCH).split()
    base = git("rev-parse", "--verify", (added[-1] + "^" if added else "HEAD") + "^{commit}").strip()
plan = set(git("show", base + ":PLAN.md").split("\n"))
skip, checked, missing = False, 0, []
for i, line in enumerate(arch, 1):
    if i <= 3 or not line.strip():
        continue
    if line.startswith("#"):
        skip = False
        continue
    if line.lower().startswith("errat"):
        skip = True
        continue
    if skip:
        continue
    checked += 1
    if line not in plan:
        missing.append(i)
print("%d moved lines checked against PLAN.md at %s; not verbatim: %s" % (checked, base[:12], missing or "none"))
sys.exit(1 if missing or not checked else 0)
