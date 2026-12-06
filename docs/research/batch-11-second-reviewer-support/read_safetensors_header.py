"""Read public Safetensors metadata via exact, bounded HTTP byte ranges only.
No authentication, weight download, model loading or inference. Use an immutable
public model revision. Run --self-test to check parsing on synthetic metadata.
Unknown dtype codes and inconsistent sizes deliberately fail closed.
"""
import hashlib
import json
import math
import re
import struct
import sys
import urllib.request

# Whole-byte element widths for the common Safetensors types. Unknown/new
# packed types are not guessed; add explicit validated support if needed.
WIDTH = {'BOOL': 1, 'U8': 1, 'I8': 1, 'F8_E4M3': 1, 'F8_E5M2': 1,
         'F8_E8M0': 1, 'I16': 2, 'U16': 2, 'F16': 2, 'BF16': 2,
         'I32': 4, 'U32': 4, 'F32': 4, 'I64': 8, 'U64': 8, 'F64': 8}

def get_range(url, start, end):
    req = urllib.request.Request(url, headers={'Range': f'bytes={start}-{end}',
                                              'Accept-Encoding': 'identity'})
    with urllib.request.urlopen(req, timeout=30) as r:
        if r.status != 206:
            raise RuntimeError(f'Expected HTTP 206, got {r.status}; not reading full response')
        cr = r.headers.get('Content-Range', '')
        m = re.fullmatch(rf'bytes {start}-{end}/(\d+)', cr)
        if not m or int(m[1]) <= end:
            raise RuntimeError(f'Incorrect Content-Range: {cr}')
        if r.headers.get('Content-Encoding', 'identity').lower() != 'identity':
            raise RuntimeError('Unexpected Content-Encoding')
        n = end - start + 1
        b = r.read(n + 1)
        if len(b) != n:
            raise RuntimeError('Short or oversized range')
        return b, int(m[1]), cr, r.headers.get('ETag')

def unique_dict(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON key {key}')
        result[key] = value
    return result

def parse_header(raw, total):
    header = json.loads(raw, object_pairs_hook=unique_dict)
    if not isinstance(header, dict):
        raise ValueError('Expected a JSON object')
    payload = total - 8 - len(raw)
    if payload < 0:
        raise ValueError('Header extends beyond file')
    spans = []
    count = 0
    for name, t in header.items():
        if name == '__metadata__':
            if not isinstance(t, dict) or not all(isinstance(x, str) for x in t.values()):
                raise ValueError('Invalid metadata')
            continue
        a, b = t['data_offsets']
        shape = t['shape']
        dtype = t['dtype']
        if dtype not in WIDTH:
            raise ValueError(f'Unknown/unsupported dtype {dtype} for {name}')
        if not isinstance(shape, list) or any(type(x) is not int or x < 0 for x in shape):
            raise ValueError(f'Invalid shape for {name}')
        if type(a) is not int or type(b) is not int or not 0 <= a <= b <= payload:
            raise ValueError(f'Invalid offsets for {name}')
        numel = math.prod(shape)
        if b - a != numel * WIDTH[dtype]:
            raise ValueError(f'Byte count mismatch for {name}')
        spans.append((a,b,name))
        count += numel
    end = 0
    for a,b,name in sorted(spans):
        if a != end:
            raise ValueError(f'Hole or overlap before {name}')
        end = b
    if end != payload:
        raise ValueError('Unaccounted payload bytes')
    return {'header':header, 'tensor_count': len(spans), 'stored_elements':count,
            'payload_bytes':payload, 'file_bytes':total,
            'header_sha256':hashlib.sha256(raw).hexdigest()}

def self_test():
    raw = b'{"w":{"dtype":"BF16","shape":[2,3],"data_offsets":[0,12]}}'
    assert parse_header(raw, len(raw)+8+12)['stored_elements'] == 6
    for bad in [raw.replace(b'0,12',b'0,11'), raw.replace(b'2,3',b'2,4'),
                raw.replace(b'"w":',b'"w":{},"w":')]:
        try:
            parse_header(bad, len(bad)+8+12)
        except (ValueError, KeyError, TypeError):
            continue
        raise AssertionError('Malformed header accepted')
    print('Synthetic metadata self-test PASS (no network, weights or inference)')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: read_safetensors_header.py PUBLIC_RESOLVE_URL | --self-test')
    if sys.argv[1] == '--self-test':
        self_test()
    else:
        url = sys.argv[1]
        first, total, cr1, etag1 = get_range(url,0,7)
        n = struct.unpack('<Q', first)[0]
        if n == 0 or n > 100_000_000 or n+8 > total:
            raise RuntimeError(f'Invalid header length {n}')
        raw, total2, cr2, etag2 = get_range(url,8,7+n)
        if total != total2 or (etag1 and etag2 and etag1 != etag2):
            raise RuntimeError('File identity or length changed between ranges')
        out = parse_header(raw,total)
        out.update({'source_url':url,'http_status':[206,206],'content_ranges':[cr1,cr2],
                    'etags':[etag1,etag2]})
        print(json.dumps(out,indent=2))
