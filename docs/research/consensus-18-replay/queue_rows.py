"""Consensus 18, FR-161: research-queue section 7's rows against PLAN.md's open checklist rows, and the count its
header states.
Usage: python3 -I -B queue_rows.py REPO"""
import sys, re
root=sys.argv[1]
open_rows=set()
for line in open(root+"/PLAN.md",encoding="utf-8"):
    m=re.match(r"\| (C\d+) \|",line)
    if m and not line.rstrip().rstrip("|").split("|")[-1].strip().lower().startswith("done"): open_rows.add(m.group(1))
q=open(root+"/docs/research-queue.md",encoding="utf-8").read().split("## 7.")[1]
listed=[]
for line in q.split("\n"):
    if line.startswith("| ") and not line.startswith("| Kind") :
        cell=line.split("|")[2]
        for a,b in re.findall(r"C(\d+) to C(\d+)",cell): listed+= ["C%d"%i for i in range(int(a),int(b)+1)]
        cell=re.sub(r"C\d+ to C\d+","",cell); listed+=re.findall(r"C\d+",cell)
print("PLAN open:",len(open_rows),"listed:",len(listed),"duplicates:",len(listed)-len(set(listed)))
print("open, not listed:",sorted(open_rows-set(listed))); print("listed, not open:",sorted(set(listed)-open_rows))
print("header:",re.search(r"has (\d+) rows marked open",q).group(1))
