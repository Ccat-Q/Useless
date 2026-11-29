#!/usr/bin/env python3
"""
Pack a Ren'Py game directory into a single RPA-3.0 archive.

Why: on iOS every loose file costs a stat() during the startup file-index scan,
and a 30k-file game pays seconds for it.  Ren'Py's own distributions put the
media in an `.rpa`; we do the same, keeping the scripts (.rpyc) and cache/
loose so the engine can find them directly.

Usage:
    pack_rpa.py <game_dir> [--out game/archive.rpa] [--keep]

Packs everything under <game_dir> except:
  *.rpyc / *.rpyb / *.rpymc / *.rpy / *.rpym   (scripts stay loose)
  cache/  saves/                               (engine state)
"""
import argparse
import os
import pickle
import sys
import zlib

HEADER_TEMPLATE = b"RPA-3.0 XXXXXXXXXXXXXXXX YYYYYYYY\n"
assert len(HEADER_TEMPLATE) == 34

SKIP_EXT = (".rpyc", ".rpyb", ".rpymc", ".rpy", ".rpym")
SKIP_DIRS = {"cache", "saves"}


def collect(game_dir):
    out = []
    for root, dirs, names in os.walk(game_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in names:
            if n.lower().endswith(SKIP_EXT):
                continue
            full = os.path.join(root, n)
            rel = os.path.relpath(full, game_dir).replace(os.sep, "/")
            out.append((rel, full))
    out.sort()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("game_dir")
    ap.add_argument("--out", default=None)
    ap.add_argument("--keep", action="store_true", help="keep the loose files")
    ap.add_argument("--key", default="0x42424242")
    ap.add_argument("--exclude-ext", default=".webm,.mp4,.avi,.mkv",
                    help="comma separated extensions kept loose (video needs a real file)")
    args = ap.parse_args()

    game_dir = os.path.abspath(args.game_dir)
    out_path = os.path.abspath(args.out or os.path.join(game_dir, "archive.rpa"))
    key = int(args.key, 16)

    excl = tuple(e.strip().lower() for e in args.exclude_ext.split(",") if e.strip())
    files = [(r, f) for r, f in collect(game_dir) if not r.lower().endswith(excl)]
    # never pack the archive we are writing
    files = [(r, f) for r, f in files if os.path.abspath(f) != out_path]
    if not files:
        print("nothing to pack")
        return 1

    total = 0
    index = {}
    with open(out_path, "wb") as f:
        f.write(HEADER_TEMPLATE)
        for rel, full in files:
            start = f.tell()
            with open(full, "rb") as src:
                while True:
                    chunk = src.read(4 << 20)
                    if not chunk:
                        break
                    f.write(chunk)
            length = f.tell() - start
            index[rel] = [(start ^ key, length ^ key)]
            total += length
        index_pos = f.tell()
        f.write(zlib.compress(pickle.dumps(index, 2), 6))
        f.seek(0)
        f.write(b"RPA-3.0 %016x %08x\n" % (index_pos, key))

    size = os.path.getsize(out_path)
    print("packed %d files, %.1f MiB payload -> %s (%.1f MiB, index at %d)"
          % (len(files), total / 2**20, out_path, size / 2**20, index_pos))

    if not args.keep:
        removed = 0
        for rel, full in files:
            try:
                os.remove(full)
                removed += 1
            except OSError as e:
                print("could not remove %s: %s" % (full, e), file=sys.stderr)
        # prune now-empty directories (bottom-up)
        for root, dirs, names in os.walk(game_dir, topdown=False):
            if os.path.abspath(root) == game_dir:
                continue
            try:
                if not os.listdir(root):
                    os.rmdir(root)
            except OSError:
                pass
        print("removed %d loose files" % removed)

    return 0


if __name__ == "__main__":
    sys.exit(main())
