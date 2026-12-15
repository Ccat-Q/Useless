#!/usr/bin/env python3
"""Upload Labs 3.0.15 (iOS, Godot 4.7) IPA patcher: remove ads + unlock all IAP.

Input : a decrypted IPA (Payload/Upload Labs.app/Upload Labs.pck)
Output: same IPA with scripts/Ads.gdc and scripts/premiums.gdc patched

Patches (GDScript 4.7 binary-token level):
  1. scripts/premiums.gdc — update_premiums(): every platform branch now sets
       premiums[i] = true
     so all premiums/features (ad_remover, permanent_boost, chronomancer, ...)
     become owned -> everything is "free".
  2. scripts/Ads.gdc
     - show_ad(): does not show a rewarded ad anymore; emits `ad_shown`
       and calls reward() directly (still grants the 50-token reward).
     - _ready(): early-return -> skips MobileAds/UMP inits and ad loading.

Run:  python3 patch_uploadlabs.py <base.ipa> <out.ipa>
"""
import sys, os, struct, hashlib, zipfile, io

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gdc_codec as gc

PCK_ENTRY = "Payload/Upload Labs.app/Upload Labs.pck"

# token type codes (GDScriptTokenizer::Token::Type enum, Godot 4.7)
T_IDENTIFIER = 2
T_LITERAL = 3
T_FUNC = 60
T_PASS = 47
T_RETURN = 48
T_PAREN_OPEN = 77
T_PAREN_CLOSE = 78
T_BRACKET_OPEN = 73
T_BRACKET_CLOSE = 74
T_EQUAL = 28
T_COLON = 84
T_PERIOD = 81


# ---------------------------------------------------------------- pck helpers

class Pck:
    def __init__(self, data: bytes):
        assert data[:4] == b'GDPC'
        self.data = data
        (self.version, self.major, self.minor, self.patch,
         self.flags) = struct.unpack_from('<5I', data, 4)
        self.file_base, self.dir_offset = struct.unpack_from('<QQ', data, 24)
        assert self.version == 4
        self.header = data[:self.file_base]
        self.entries = []  # dict: path(bytes), ofs, size, md5, flags
        self._read_dir()

    def _read_dir(self):
        d = self.data
        off = self.dir_offset
        count = struct.unpack_from('<I', d, off)[0]
        off += 4
        for _ in range(count):
            sl = struct.unpack_from('<I', d, off)[0]
            path = d[off + 4: off + 4 + sl]
            off += 4 + sl
            ofs, size = struct.unpack_from('<QQ', d, off)
            md5 = d[off + 16: off + 32]
            flags = struct.unpack_from('<I', d, off + 32)[0]
            off += 36
            self.entries.append(dict(path=path, ofs=ofs, size=size, md5=md5, flags=flags))
        assert off == len(d), (off, len(d))

    def content(self, e):
        return self.data[self.file_base + e['ofs']: self.file_base + e['ofs'] + e['size']]

    def find(self, name: str):
        nb = name.encode()
        for e in self.entries:
            if e['path'].rstrip(b'\x00') == nb:
                return e
        raise KeyError(name)


def build_pck(p: Pck, new_contents: dict) -> bytes:
    """Rebuild the pck with new file contents for entries named in new_contents."""
    # --- data block ---
    datablock = bytearray()
    new_entries = []
    for e in p.entries:
        name = e['path'].rstrip(b'\x00').decode('utf8')
        content = new_contents.get(name, p.content(e))
        # 16-byte alignment (same as original pack)
        while len(datablock) % 16 != 0:
            datablock.append(0)
        e2 = dict(e)
        e2['ofs'] = len(datablock)
        e2['size'] = len(content)
        e2['md5'] = hashlib.md5(content).digest()
        datablock += content
        new_entries.append(e2)

    # --- directory block ---
    dirblock = bytearray()
    dirblock += struct.pack('<I', len(new_entries))
    for e in new_entries:
        path = e['path']
        dirblock += struct.pack('<I', len(path))
        dirblock += path
        dirblock += struct.pack('<QQ', e['ofs'], e['size'])
        dirblock += e['md5']
        dirblock += struct.pack('<I', e['flags'])

    new_dir_offset = p.file_base + len(datablock)
    header = bytearray(p.header)
    struct.pack_into('<Q', header, 0x20, new_dir_offset)  # dir_offset field
    return bytes(header) + bytes(datablock) + bytes(dirblock)


# ------------------------------------------------------------- gdc editing

def _ident(g, t):
    return g['ids'][t['idx']] if t['code'] == T_IDENTIFIER else None


def _find_func(g, name):
    toks = g['tokens']
    for i, t in enumerate(toks):
        if t['code'] == T_FUNC and i + 1 < len(toks) and _ident(g, toks[i + 1]) == name:
            return i
    raise KeyError('func ' + name)


def _line_to_col(g):
    return {ln: g['cols'][idx] for idx, ln in g['lines'].items()}


def _func_body_range(g, fi, l2c):
    """Return (colon_idx, end_idx_exclusive) for the top-level function at token index fi.

    A top-level function ends where the next top-level FUNC starts (a line whose
    original column is 1).  Inner lambdas (FUNC at deeper column) are skipped.
    """
    toks = g['tokens']
    j = fi
    while toks[j]['code'] != T_COLON:
        j += 1
    colon = j
    k = colon + 1
    while k < len(toks):
        if toks[k]['code'] == T_FUNC and l2c.get(toks[k]['line']) == 1:
            break
        k += 1
    return colon, k


def patch_premiums(g):
    """premiums[i] = <anything>  ->  premiums[i] = true   for the 3 platform branches."""
    toks = g['tokens']
    # locate the constant index for literal `true`
    true_idx = None
    for i, v in enumerate(g['const_vals']):
        if v is True:
            true_idx = i
            break
    assert true_idx is not None

    n_edit = 0
    for i, t in enumerate(toks):
        if t['code'] != T_IDENTIFIER:
            continue
        v = _ident(g, t)
        # anchor: RHS start of the three assignments (GlobalSteam / billing_owned / Globals)
        if v not in ('GlobalSteam', 'billing_owned', 'Globals'):
            continue
        # require: tokens[i-1] == '=' and tokens[i-5] == 'premiums' '[' i ']'
        if (i >= 5 and toks[i-1]['code'] == T_EQUAL
                and _ident(g, toks[i-5]) == 'premiums'
                and toks[i-4]['code'] == T_BRACKET_OPEN
                and toks[i-3]['code'] == T_IDENTIFIER and _ident(g, toks[i-3]) == 'i'
                and toks[i-2]['code'] == T_BRACKET_CLOSE):
            line = t['line']
            # delete the RHS: from i to end of this logical line
            j = i
            while j < len(toks) and toks[j]['line'] == line:
                j += 1
            newtok = dict(code=T_LITERAL, idx=true_idx, line=line)
            toks[i:j] = [newtok]
            n_edit += 1
    assert n_edit == 3, n_edit

    # rebuild line/column maps
    l2c = {ln: col for idx, ln in g['lines'].items() for col in [g['cols'][idx]]}
    g['lines'], g['cols'] = gc.rebuild_line_maps(toks, l2c)
    g['tc'] = len(toks)
    return g


def patch_ads(g):
    toks = g['tokens']

    l2c = _line_to_col(g)
    # ---------------- 1) show_ad(): emit ad_shown + reward() directly
    fi = _find_func(g, 'show_ad')
    colon, end = _func_body_range(g, fi, l2c)
    body = toks[colon + 1:end]
    # grab the original `ad_shown.emit()` tokens from the body
    q = None
    for i in range(len(body) - 4):
        if (_ident(g, body[i]) == 'ad_shown' and body[i+1]['code'] == T_PERIOD
                and _ident(g, body[i+2]) == 'emit' and body[i+3]['code'] == T_PAREN_OPEN
                and body[i+4]['code'] == T_PAREN_CLOSE):
            q = i
            break
    assert q is not None
    emit_tokens = body[q:q + 5]
    emit_line = emit_tokens[0]['line']
    reward_line = emit_line + 1

    reward_idx = g['ids'].index('reward')
    new_body = [dict(t) for t in emit_tokens] + [
        dict(code=T_IDENTIFIER, idx=reward_idx, line=reward_line),
        dict(code=T_PAREN_OPEN, idx=0, line=reward_line),
        dict(code=T_PAREN_CLOSE, idx=0, line=reward_line),
    ]
    toks[colon + 1:end] = new_body

    # ---------------- 2) _ready(): early return (skip MobileAds/UMP init)
    fi = _find_func(g, '_ready')
    colon, end = _func_body_range(g, fi, l2c)
    first_line = toks[colon + 1]['line']
    toks[colon + 1:end] = [dict(code=T_RETURN, idx=0, line=first_line)]

    # rebuild line/column maps
    l2c = {ln: col for idx, ln in g['lines'].items() for col in [g['cols'][idx]]}
    g['lines'], g['cols'] = gc.rebuild_line_maps(toks, l2c)
    g['tc'] = len(toks)
    return g


def patch_pck_bytes(pck_bytes: bytes) -> bytes:
    p = Pck(pck_bytes)

    ads = p.find('scripts/Ads.gdc')
    prem = p.find('scripts/premiums.gdc')

    g = gc.decode(p.content(ads))
    patch_ads(g)
    new_ads = gc.encode(g)

    g = gc.decode(p.content(prem))
    patch_premiums(g)
    new_prem = gc.encode(g)

    return build_pck(p, {'scripts/Ads.gdc': new_ads, 'scripts/premiums.gdc': new_prem})


# ------------------------------------------------------------------- IPA io

def patch_ipa(in_path: str, out_path: str):
    zin = zipfile.ZipFile(in_path)
    items = zin.infolist()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as zout:
        for info in items:
            data = zin.read(info.filename)
            if info.filename == PCK_ENTRY:
                print('patching', info.filename, len(data), '->', end=' ')
                data = patch_pck_bytes(data)
                print(len(data))
            zi = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            zi.compress_type = info.compress_type
            zi.external_attr = info.external_attr
            # do not carry a stale crc/size: let zipfile recompute
            zout.writestr(zi, data)
    zin.close()
    with open(out_path, 'wb') as f:
        f.write(buf.getvalue())
    print('wrote', out_path, os.path.getsize(out_path))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('usage: patch_uploadlabs.py <base.ipa> <out.ipa>'); sys.exit(1)
    patch_ipa(sys.argv[1], sys.argv[2])
