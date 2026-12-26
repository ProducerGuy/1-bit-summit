"""Closed Safetensors header parser for synthetic B1 fixtures.

No tensor data is read, hashed, loaded or evaluated. The byte count supplied to
parse_header must come from the same immutable object as the header. This is
one reference for a production gate, not the gate itself (which additionally
pins the file, source, manifest, data ownership and every tensor payload hash).
"""
import argparse
import hashlib
import json
import math
import os
import struct

WIDTH = {
    "BOOL": 1, "U8": 1, "I8": 1, "I16": 2, "U16": 2, "F16": 2, "BF16": 2,
    "I32": 4, "U32": 4, "F32": 4, "I64": 8, "U64": 8, "F64": 8,
    "F8_E4M3": 1, "F8_E5M2": 1,
}
MAX_HEADER = 100_000_000

def unique(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"duplicate JSON key: {k!r}")
        out[k] = v
    return out

def reject_constant(value):
    raise ValueError(f"nonstandard JSON constant: {value}")

def utf8_string(text):
    if not isinstance(text, str):
        return False
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        return False
    return True

def parse_header(raw, payload_bytes):
    if type(payload_bytes) is not int or payload_bytes < 0:
        raise ValueError("payload byte count must be a nonnegative integer")
    if not isinstance(raw, bytes) or not 2 <= len(raw) <= MAX_HEADER or not raw.startswith(b"{"):
        raise ValueError("invalid header bytes")
    try:
        text = raw.decode("utf-8", errors="strict")
        h, pos = json.JSONDecoder(object_pairs_hook=unique,parse_constant=reject_constant).raw_decode(text)
        if any(c != " " for c in text[pos:]):
            raise ValueError("only ASCII space padding is allowed after the header object")
    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise ValueError("invalid UTF-8 JSON header") from exc
    if not isinstance(h, dict):
        raise ValueError("header must be an object")
    if "__metadata__" in h:
        md = h["__metadata__"]
        if not isinstance(md, dict) or any(not utf8_string(k) or not utf8_string(v) for k,v in md.items()):
            raise ValueError("metadata must map strings to strings")
    intervals = []
    for name, t in h.items():
        if name == "__metadata__":
            continue
        if not utf8_string(name) or not isinstance(t, dict):
            raise ValueError(f"invalid tensor name/record: {name!r}")
        if set(t) != {"dtype", "shape", "data_offsets"}:
            raise ValueError(f"{name!r}: unexpected or missing tensor fields")
        dtype, shape, offsets = t["dtype"], t["shape"], t["data_offsets"]
        if not isinstance(dtype, str) or dtype not in WIDTH:
            raise ValueError(f"{name!r}: unsupported dtype")
        if not isinstance(shape, list) or any(type(v) is not int or v < 0 for v in shape):
            raise ValueError(f"{name!r}: shape requires nonnegative integer dimensions, not booleans or floats")
        if not isinstance(offsets, list) or len(offsets) != 2 or any(type(v) is not int for v in offsets):
            raise ValueError(f"{name!r}: offsets require two integers, not booleans or floats")
        a, b = offsets
        if not 0 <= a <= b <= payload_bytes:
            raise ValueError(f"{name!r}: offset range outside payload")
        if b - a != math.prod(shape) * WIDTH[dtype]:
            raise ValueError(f"{name!r}: byte size disagrees with shape/dtype")
        intervals.append((a, b, name))
    end = 0
    for a, b, name in sorted(intervals):
        if a != end:
            raise ValueError(f"{name!r}: gap or overlap")
        end = b
    if end != payload_bytes:
        raise ValueError("trailing unclaimed payload")
    return h

def read_header(stream, file_length):
    if type(file_length) is not int or file_length < 10:
        raise ValueError("invalid file length")
    prefix = stream.read(8)
    if not isinstance(prefix,bytes) or len(prefix) != 8:
        raise ValueError("short header length prefix")
    n, = struct.unpack("<Q", prefix)
    if not 2 <= n <= MAX_HEADER or 8+n > file_length:
        raise ValueError("invalid header length")
    raw = stream.read(n)
    if not isinstance(raw,bytes) or len(raw) != n:
        raise ValueError("short header read")
    h = parse_header(raw, file_length - 8 - n)
    return {"header":h, "data_start":8+n, "file_size_bytes":file_length,
            "header_with_prefix_sha256":hashlib.sha256(prefix + raw).hexdigest()}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="local immutable file; no payload will be read")
    args = p.parse_args()
    try:
        with open(args.file, "rb") as f:
            result = read_header(f, os.fstat(f.fileno()).st_size)
    except (OSError, ValueError) as e:
        p.exit(1, f"refused: {e}\n")
    print(json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False))

if __name__ == "__main__":
    main()
