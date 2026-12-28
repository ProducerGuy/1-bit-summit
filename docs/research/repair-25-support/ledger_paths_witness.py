"""Every ledger defect test cell points to a real path, not an unattached label."""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
ledger = root / "docs/plans/closure-ledger.md"
rows = []
for line in ledger.read_text().splitlines():
    cells = line.split("|")
    if len(cells) == 8 and cells[4].strip() in ("OPEN", "FIXED", "CONFIRMED"):
        ident, test = cells[1].strip(), cells[6]
        paths = []
        for item in re.findall(r"`([^`]+)`", test):
            p = (ledger.parent / item).resolve()
            if p.is_relative_to(root) and p.exists():
                paths.append(item)
        rows.append((ident, paths))
bad = [ident for ident, paths in rows if not paths]
print("Ledger rows:", len(rows), "with an existing evidence path:", len(rows)-len(bad))
print("Rows without evidence path:", bad)
sys.exit(bool(bad))
