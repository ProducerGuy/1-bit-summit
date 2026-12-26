"""Consensus 18, FR-160 and FR-074: resolve every backticked path in the operative markdown files from the file's own
folder; print each that does not resolve, with whether it resolves from the repository root. A bare file name used
as a name (such as `workflow.json`) is printed too; every path in the registers (docs/*.md) and specifications
resolves.
Usage: python3 -I -B register_paths.py REPO"""
import sys, re, os, glob
root = os.path.abspath(sys.argv[1])
files = ["PLAN.md", "README.md"] + sorted(glob.glob(os.path.join(root, "docs", "*.md"))) + sorted(glob.glob(os.path.join(root, "docs", "plans", "*.md"))) + sorted(glob.glob(os.path.join(root, "docs", "specs", "*.md")))
files = [f if os.path.isabs(f) else os.path.join(root, f) for f in files]
pat = re.compile(r"`([^`\s]+?\.(?:md|py|json|txt|csv|tsv|jsonl|sha256))`")
for f in files:
    d = os.path.dirname(f)
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        for m in pat.finditer(line):
            p = m.group(1)
            rel = os.path.exists(os.path.normpath(os.path.join(d, p)))
            fromroot = os.path.exists(os.path.normpath(os.path.join(root, p)))
            if not rel:
                print("%s:%d %s  file-relative=%s root-relative=%s" % (os.path.relpath(f, root), i, p, rel, fromroot))
