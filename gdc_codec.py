#!/usr/bin/env python3
"""Godot 4.7 .gdc (GDSC binary token buffer) codec: decode <-> encode with editing."""
import struct, subprocess

# Token type codes (index in GDScriptTokenizer::Token::Type enum, from gdscript_tokenizer.h)
T_EMPTY = 0
T_ANNOTATION = 1
T_IDENTIFIER = 2
T_LITERAL = 3
T_TOKEN_BYTE_MASK = 0x80
T_TOKEN_MASK = 0x7F


def zstd_decompress(data: bytes) -> bytes:
    p = subprocess.run(['zstd', '-d', '--stdout'], input=data, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError('zstd decompress failed: %r' % p.stderr[:300])
    return p.stdout


def zstd_compress(data: bytes) -> bytes:
    p = subprocess.run(['zstd', '-3', '--stdout', '--no-check'], input=data, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError('zstd compress failed: %r' % p.stderr[:300])
    return p.stdout


def _decode_variant(b, off):
    """Decode one Godot 4.7 Variant. Returns (value, new_off, raw_bytes)."""
    start = off
    header = struct.unpack_from('<I', b, off)[0]; off += 4
    t = header & 0xFF
    f64 = bool(header & (1 << 16))
    if t == 0:  # NIL
        return None, off, b[start:off]
    if t == 1:  # BOOL
        v = struct.unpack_from('<I', b, off)[0] != 0; off += 4
        return v, off, b[start:off]
    if t == 2:  # INT
        if f64: v = struct.unpack_from('<q', b, off)[0]; off += 8
        else: v = struct.unpack_from('<i', b, off)[0]; off += 4
        return v, off, b[start:off]
    if t == 3:  # FLOAT
        if f64: v = struct.unpack_from('<d', b, off)[0]; off += 8
        else: v = struct.unpack_from('<f', b, off)[0]; off += 4
        return v, off, b[start:off]
    if t in (4, 21):  # STRING / STRING_NAME
        n = struct.unpack_from('<i', b, off)[0]; off += 4
        s = b[off:off+n].decode('utf8', 'replace'); off += n
        off += (4 - n % 4) % 4
        return s, off, b[start:off]
    if t == 22:  # NODE_PATH
        v = struct.unpack_from('<I', b, off)[0]; off += 4
        raise ValueError('NODE_PATH not supported in this helper')
    if t == 27:  # DICTIONARY
        count = struct.unpack_from('<i', b, off)[0] & 0x7FFFFFFF; off += 4
        out = {}
        for _ in range(count):
            k, off, _ = _decode_variant(b, off); v, off, _ = _decode_variant(b, off)
            out[str(k)] = v
        return out, off, b[start:off]
    if t == 28:  # ARRAY
        if (header >> 16) & 3: raise ValueError('typed array unsupported')
        count = struct.unpack_from('<i', b, off)[0] & 0x7FFFFFFF; off += 4
        out = []
        for _ in range(count):
            v, off, _ = _decode_variant(b, off); out.append(v)
        return out, off, b[start:off]
    raise ValueError('variant type %d unsupported' % t)


def decode(gdc: bytes):
    """Decode a full .gdc file (GDSC header + optional zstd).

    Returns dict with: version, dsize, ids, consts (raw bytes list), const_vals,
    lines: {idx: line}, cols: {idx: column}, tokens: list of dicts, and raw fields.
    """
    assert gdc[:4] == b'GDSC', gdc[:4]
    version, dsize = struct.unpack_from('<II', gdc, 4)
    assert version == 101, version
    content = gdc[12:] if dsize == 0 else zstd_decompress(gdc[12:])
    assert len(content) == dsize
    ic, cc, tlc, tc = struct.unpack_from('<IIII', content, 0)
    off = 16
    ids = []
    for _ in range(ic):
        n = struct.unpack_from('<I', content, off)[0]; off += 4
        cps = []
        for j in range(n):
            raw = content[off:off+4]; off += 4
            cps.append(struct.unpack('<I', bytes(x ^ 0xB6 for x in raw))[0])
        ids.append(''.join(chr(c) for c in cps))
    consts = []
    const_vals = []
    for _ in range(cc):
        v, noff, raw = _decode_variant(content, off)
        consts.append(raw); const_vals.append(v); off = noff
    lines = {}
    for _ in range(tlc):
        i, v = struct.unpack_from('<II', content, off); off += 8
        lines[i] = v
    cols = {}
    for _ in range(tlc):
        i, v = struct.unpack_from('<II', content, off); off += 8
        cols[i] = v
    toks = []
    for _ in range(tc):
        tt = struct.unpack_from('<I', content, off)[0]
        if tt & T_TOKEN_BYTE_MASK:
            off += 4
        else:
            tt &= 0xFF; off += 1
        line = struct.unpack_from('<I', content, off)[0]; off += 4
        code = tt & T_TOKEN_MASK
        idx = tt >> 8
        toks.append(dict(code=code, idx=idx, line=line, tt=tt))
    assert off == len(content), (off, len(content))
    return dict(version=version, dsize=dsize, ic=ic, cc=cc, tlc=tlc, tc=tc,
                ids=ids, consts=consts, const_vals=const_vals,
                lines=lines, cols=cols, tokens=toks)


def encode(g: dict) -> bytes:
    """Re-encode dict -> .gdc bytes (zstd compressed, GDSC header)."""
    content = bytearray()
    content += struct.pack('<IIII', len(g['ids']), len(g['consts']), len(g['lines']), len(g['tokens']))
    for s in g['ids']:
        content += struct.pack('<I', len(s))
        for ch in s:
            w = struct.pack('<I', ord(ch))
            content += bytes(x ^ 0xB6 for x in w)
    for raw in g['consts']:
        content += raw
    for i, v in g['lines'].items():
        content += struct.pack('<II', i, v)
    for i, v in g['cols'].items():
        content += struct.pack('<II', i, v)
    for t in g['tokens']:
        code = t['code']; idx = t.get('idx', 0)
        tt = code | (idx << 8)
        if code != 0:
            content += struct.pack('<I', tt | T_TOKEN_BYTE_MASK)
        else:
            content += bytes([tt & 0xFF])
        content += struct.pack('<I', t['line'])
    comp = zstd_compress(bytes(content))
    return b'GDSC' + struct.pack('<II', 101, len(content)) + comp


def rebuild_line_maps(tokens, line_to_col):
    """Recompute token_lines/token_columns maps after editing tokens.

    Matches Godot's own rule: entry for token i when token[i].line > token[i-1].line.
    line_to_col maps a line number to the column recorded for its first token originally.
    """
    lines = {}; cols = {}
    for i in range(1, len(tokens)):
        if tokens[i]['line'] > tokens[i-1]['line']:
            lines[i] = tokens[i]['line']
            cols[i] = line_to_col.get(tokens[i]['line'], 1)
    return lines, cols
