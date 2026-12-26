"""Offline exact block proof of S-21; no git history or network needed."""
from hashlib import sha256
from pathlib import Path
import sys

BASE = "911ad9d97e38990a08fbee04c941dded2b5ed34e"
SOURCE_SHA = "e7e90a05c6da5e406fddb33f005902dfcb0a18d98534b3add8735ea8160679bc"
EXTRAS_SHA = "e6f0074a1bd8b621a18939f61a4ea8ceed1605d88364cf92ae20a86a887c3130"
SOURCE = "docs/research/repair-19-support/historical/PLAN-911ad9d.md"
TARGET = "docs/research/plan-sections-1a-1b-2026-12-26.md"
# Independent block boundaries verified on the public pinned earlier blob and
# the archived document. Inclusive line coordinates; no dropped nonblank lines.
# Archive has a new contextual header and errata, not part of the moved text.
BLOCKS = ((17,30,7,20), (77,96,29,48), (111,116,52,57), (122,130,59,67))

def inspect(source, target):
    if sha256(source).hexdigest() != SOURCE_SHA:
        raise ValueError("S21_SOURCE_DIGEST")
    old = source.splitlines(keepends=True)
    new = target.splitlines(keepends=True)
    checked = set()
    last_old = last_new = 0
    for a,b,c,d in BLOCKS:
        if a <= last_old or c <= last_new or b-a != d-c:
            raise ValueError("S21_BLOCK_ORDER")
        # Treat an absent final newline as a file boundary, not a change of
        # the line's bytes. Within a block every line, including blank, counts.
        if [x.rstrip(b"\n") for x in old[a-1:b]] != [x.rstrip(b"\n") for x in new[c-1:d]]:
            raise ValueError(f"S21_MOVED_BLOCK source {a}-{b} archive {c}-{d}")
        checked.update(range(c,d+1))
        last_old,last_new=b,d
    # Bind archived prose to exact blocks rather than accepting arbitrary
    # non-moved text. New header/errata occupy the known explicit ranges.
    extras = set(range(1,len(new)+1))-checked
    allowed = set(range(1,7)) | set(range(21,29)) | {49,50,51,58}
    if extras != allowed:
        raise ValueError(f"S21_ARCHIVE_LAYOUT {sorted(extras ^ allowed)}")
    if sha256(b"".join(new[i-1] for i in sorted(extras))).hexdigest() != EXTRAS_SHA:
        raise ValueError("S21_NEW_CONTEXT_DIGEST")
    return sum(b-a+1 for a,b,_,_ in BLOCKS)

def main():
    root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[3]
    source=(root/SOURCE).read_bytes(); target=(root/TARGET).read_bytes()
    n=inspect(source,target)
    print(f"PASS S-21: {n} original lines, including headings and blank lines, in four ordered exact blocks; source {BASE} SHA-256 {SOURCE_SHA}")
    lines=target.splitlines(keepends=True)
    attacks={
        "changed byte":target.replace(b"90% | Engineering only",b"91% | Engineering only",1),
        "swapped rows":b"".join(lines[:12]+[lines[13],lines[12]]+lines[14:]),
        "duplicate moved row":b"".join(lines[:13]+[lines[12]]+lines[13:]),
        "removed row":b"".join(lines[:12]+lines[13:]),
        "changed contextual header":b"X"+target[1:],
        "added claim":target+b"\nExtra claim.\n",
    }
    for name,bad in attacks.items():
        try: inspect(source,bad)
        except ValueError as e: print(f"PASS reject {name}: {e}")
        else: raise AssertionError(f"accepted {name}")
    try: inspect(source+b"X",target)
    except ValueError as e: print(f"PASS reject altered source: {e}")
    else: raise AssertionError("accepted altered source")
if __name__=="__main__":main()
