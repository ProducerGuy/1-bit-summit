"""Run four archived Safetensors header helpers on the strict malformed-header cases (N18-02).

Usage: python3 -I -B header_cases.py REPO          (python3 -I -B -O header_cases.py REPO: asserts removed)
The helpers are read from the repository checkout REPO, unchanged:
 batch 13: docs/research/batch-13-second-reviewer-support/read_header.py, validate
 batch 14: docs/research/batch-14-second-reviewer-support/model_bytes_audit.py, inspect
 batch 10: docs/research/batch-10-second-reviewer.md lines 570-606 (section 5A code block), header
 batch 7:  docs/research/batch-7-second-reviewer.md lines 686-713 (section 5A code block), get_header
Each source is checked against its SHA-256 below before it runs. The cases are the 24 malformed cases of
consensus-19-replay/science_regressions.py lines 110-135, a missing-field case and three size-consistent variants
(28 malformed cases and one valid control; the boolean payload length applies only to batch 13, whose validate
takes the length as an argument, so the other three helpers are run on 27). Network functions are replaced by
in-memory readers; the parsing code runs unchanged. Prints one row per case and, per helper, the malformed cases
it wrongly accepts. Exits 1 if a source differs from its hash or the valid control is not accepted by all four.
Writes nothing.
"""
import hashlib, io, json, math, re, struct, sys, types, runpy, pathlib

REPO = pathlib.Path(sys.argv[1])
R = REPO / "docs" / "research"
SOURCES = {
    "b13": (R / "batch-13-second-reviewer-support" / "read_header.py", None,
            "e1c9808191d9701235c52cd98c15d3ea75044e9b0204a21166c8cd038a77e2fc"),
    "b14": (R / "batch-14-second-reviewer-support" / "model_bytes_audit.py", None,
            "d8a1103079d4516432963679a9649cd2cb8497d7fb05f60dfd6c6347d1ca0f03"),
    "b10": (R / "batch-10-second-reviewer.md", (570, 606),
            "c4a805a599a746a04db8e0ee6e9d466d0d3984a9f33fd9c056947816424deb69"),
    "b7": (R / "batch-7-second-reviewer.md", (686, 713),
           "961e3a495739c87611d3416589bb2319cb7284e07c9da40c4d5611e985d80084"),
}

def source(tag):
    path, lines, want = SOURCES[tag]
    text = path.read_text()
    if lines:
        text = "".join(text.splitlines(True)[lines[0] - 1:lines[1]])
    got = hashlib.sha256(text.encode()).hexdigest()
    if got != want:
        print("SOURCE CHANGED", tag, path.relative_to(REPO).as_posix(), lines or "", got)
        sys.exit(1)
    return text

def load(tag, extra=None):
    """Run a helper's source as its own module namespace (as runpy.run_path does), labelled by its record."""
    path, lines, _ = SOURCES[tag]
    label = path.relative_to(REPO).as_posix() + ("" if not lines else ":%d-%d" % lines)
    ns = {"__name__": "helper_" + tag, "__file__": label}
    ns.update(extra or {})
    exec(compile(source(tag), label, "exec"), ns)
    return ns

j = lambda x: json.dumps(x, separators=(",", ":")).encode()
item = {"dtype": "BF16", "shape": [2], "data_offsets": [0, 4]}
good = j({"tensor": item, "empty": {"dtype": "F32", "shape": [0, 1], "data_offsets": [4, 4]},
          "scalar": {"dtype": "F16", "shape": [], "data_offsets": [4, 6]}, "__metadata__": {"format": "pt"}})
CASES = [
 ("valid control", good, 6),
 ("tensor duplicate", b'{"tensor":' + j(item) + b',"tensor":' + j(item) + b'}', 4),
 ("tensor field duplicate", b'{"tensor":{"dtype":"BF16","dtype":"F32","shape":[2],"data_offsets":[0,4]}}', 4),
 ("metadata duplicate", b'{"__metadata__":{"x":"a","x":"b"},"tensor":' + j(item) + b'}', 4),
 ("nonstring metadata", j({"tensor": item, "__metadata__": {"a": 1}}), 4),
 ("metadata object absent", j({"tensor": item, "__metadata__": []}), 4),
 ("unknown dtype", j({"tensor": {**item, "dtype": "UNKNOWN"}}), 4),
 ("bool dim", j({"tensor": {**item, "shape": [True]}}), 4),
 ("float dim", j({"tensor": {**item, "shape": [2.0]}}), 4),
 ("negative dim", j({"tensor": {**item, "shape": [-2]}}), 4),
 ("bool offset", j({"tensor": {**item, "data_offsets": [False, 4]}}), 4),
 ("float offset", j({"tensor": {**item, "data_offsets": [0, 4.0]}}), 4),
 ("bad byte size", j({"tensor": {**item, "shape": [1]}}), 4),
 ("gap", j({"tensor": {**item, "data_offsets": [1, 5]}}), 5),
 ("overlap", j({"tensor": item, "other": item}), 4),
 ("out of range", j({"tensor": item}), 3),
 ("trailing payload", j({"tensor": item}), 5),
 ("unknown field", j({"tensor": {**item, "fake": True}}), 4),
 ("missing field", j({"tensor": {"dtype": "BF16", "shape": [2]}}), 4),
 ("invalid UTF8", b'{"\xff":' + j(item) + b'}', 4),
 ("nonstandard JSON constant", b'{"tensor":{"dtype":"BF16","shape":[NaN],"data_offsets":[0,4]}}', 4),
 ("non-object top level", b"[]", 0),
 ("empty input", b"", 0),
 ("non-space padding", j({"tensor": item}) + b"\n", 4),
 ("boolean payload length", j({"tensor": item}), True),
 ("unpaired surrogate", b'{"\\ud800":' + j(item) + b'}', 4),
 # size-consistent variants: the malformed value leaves the byte count right,
 # so a refusal can only come from a check of that rule itself
 ("tensor field duplicate, same width", b'{"tensor":{"dtype":"BF16","dtype":"F16","shape":[2],"data_offsets":[0,4]}}', 4),
 ("bool dim, size-consistent", j({"tensor": {**item, "shape": [True, 2]}}), 4),
 ("negative dims, size-consistent", j({"tensor": {**item, "shape": [-2, -1]}}), 4),
]

def file_bytes(raw, count):
    return struct.pack("<Q", len(raw)) + raw + b"\0" * int(count)

# batch 13: validate(data, payload)
b13 = load("b13")
def run13(raw, count):
    return b13["validate"](raw, count)

# batch 14: inspect(Source) with a local in-memory source
b14 = load("b14")
class Mem:
    def __init__(self, data): self.data = data; self.p = "mem"; self.size = len(data)
    def read(self, start, n):
        out = self.data[start:start + n]
        if len(out) != n: raise RuntimeError("short/long response")
        return out
def run14(raw, count):
    return b14["inspect"](Mem(file_bytes(raw, count)))

# batch 10: header(url) with span() replaced by an exact in-memory range reader
stub = types.ModuleType("requests"); sys.modules["requests"] = stub
b10 = load("b10")
def run10(raw, count):
    data = file_bytes(raw, count)
    def span(url, start, end):
        out = data[start:end + 1]
        if len(out) != end - start + 1: raise RuntimeError("Short response")
        return out, len(data)
    b10["header"].__globals__["span"] = span
    return b10["header"]("mem")

# batch 7: get_header(repo, rev, filename, file_size) with prefix() and hf_hub_url replaced
def run7(raw, count):
    data = file_bytes(raw, count)
    def prefix(url, start, n):
        out = data[start:start + n]
        if len(out) != n: raise IOError("Truncated response")
        return out
    ns = load("b7", {"struct": struct, "json": json, "math": math, "re": re,
                     "hf_hub_url": lambda repo, f, revision=None: "mem", "prefix": prefix})
    return ns["get_header"]("r", "v", "f", len(data))

def outcome(fn, raw, count):
    try:
        fn(raw, count)
        return "ACCEPTED"
    except AssertionError as e:
        return "refused by assert"
    except (KeyError, TypeError, AttributeError, IndexError, UnicodeError) as e:
        return "traceback " + type(e).__name__
    except json.JSONDecodeError as e:
        return "traceback JSONDecodeError"
    except (ValueError, RuntimeError, OSError) as e:
        return "refused " + type(e).__name__
HELPERS = [("batch-13 read_header.validate", run13), ("batch-14 model_bytes_audit.inspect", run14),
           ("batch-10 5A header", run10), ("batch-7 5A get_header", run7)]
print("case\t" + "\t".join(h for h, _ in HELPERS))
accepted = {h: [] for h, _ in HELPERS}
for tag, raw, count in CASES:
    row = []
    for h, fn in HELPERS:
        if count is True and h != "batch-13 read_header.validate":
            row.append("n/a (count from file length)"); continue
        o = outcome(fn, raw, count); row.append(o)
        if o == "ACCEPTED" and tag != "valid control": accepted[h].append(tag)
    print(tag + "\t" + "\t".join(row))
print()
for h, _ in HELPERS:
    print(f"{h}: wrongly accepts {len(accepted[h])}: " + "; ".join(accepted[h]))
print("python -O (asserts removed):", "yes" if not __debug__ else "no")
control = [outcome(fn, CASES[0][1], CASES[0][2]) for _, fn in HELPERS]
sys.exit(0 if control == ["ACCEPTED"] * len(HELPERS) else 1)
