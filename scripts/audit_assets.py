#!/usr/bin/env python3
"""
Audit every asset path referenced by the .rpy sources against the files that
actually ship in game/.

Resolution mirrors Ren'Py + the game's own asset_fallback.rpy:
  * try the path as-is, then with the "images/" prefix (Ren'Py 7 default)
  * try the extension substitutions the game implements
    (.png -> .jpg/.jpeg/.webp, .jpg -> .png/.webp, ...)
  * optionally the reverse (strip a leading "images/")

Usage: audit_assets.py <game_dir> [--report out.txt]
Exit code 1 if any reference stays unresolved.
"""
import argparse
import os
import re
import sys

ASSET_EXT = (".png", ".jpg", ".jpeg", ".webp", ".tga", ".bmp",
             ".ogg", ".mp3", ".opus", ".wav", ".webm", ".avi", ".mp4",
             ".ttf", ".otf", ".ttc")
_EXT = r"(?:png|jpe?g|webp|tga|bmp|ogg|mp3|opus|wav|webm|avi|mp4|ttf|otf|ttc)"
# quotes are matched independently so a path may contain the other quote char
PAT = re.compile(r'"([^"\n]{1,200}?\.' + _EXT + r')"|\'([^\'\n]{1,200}?\.' + _EXT + r')\'', re.I)
FALLBACK = {
    ".png": [".jpg", ".jpeg", ".webp"],
    ".jpg": [".png", ".webp"],
    ".jpeg": [".jpg", ".png", ".webp"],
    ".webp": [".png", ".jpg"],
    ".tga": [".png", ".jpg", ".webp"],
    ".bmp": [".png", ".jpg", ".webp"],
}


def build_index(game_dir):
    files = set()
    for root, dirs, names in os.walk(game_dir):
        dirs[:] = [d for d in dirs if d not in ("cache", "saves", "tl")]
        rel = os.path.relpath(root, game_dir)
        for n in names:
            p = n if rel == "." else os.path.join(rel, n)
            files.add(p.replace(os.sep, "/"))
    return files


def unresolved(path, files):
    base, ext = os.path.splitext(path)
    ext = ext.lower()
    cands = [path]
    for c in FALLBACK.get(ext, []):
        cands.append(base + c)
    for c in list(cands):
        if c.startswith("images/"):
            cands.append(c[len("images/"):])
        else:
            cands.append("images/" + c)
    for c in cands:
        if c in files:
            return None
    return cands


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("game_dir")
    ap.add_argument("--report")
    ap.add_argument("--media-dir", default=None,
                    help="directory that holds the real asset files (default: game_dir)")
    args = ap.parse_args()

    files = build_index(args.media_dir or args.game_dir)
    refs = {}
    for root, dirs, names in os.walk(args.game_dir):
        dirs[:] = [d for d in dirs if d not in ("cache", "saves")]
        for n in names:
            if not n.endswith(".rpy"):
                continue
            p = os.path.join(root, n)
            try:
                text = open(p, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            for m in PAT.finditer(text):
                ref = m.group(1) or m.group(2)
                if ref.startswith(("http:", "https:", "data:")):
                    continue
                line = text.count("\n", 0, m.start()) + 1
                refs.setdefault(ref, []).append("%s:%d" % (os.path.relpath(p, args.game_dir), line))

    bad = {}
    for ref, where in refs.items():
        miss = unresolved(ref, files)
        if miss is not None:
            bad[ref] = (where, miss)

    print("distinct asset refs: %d, unresolved: %d" % (len(refs), len(bad)))
    rows = []
    for ref in sorted(bad):
        where, cands = bad[ref]
        rows.append("%-60s %-40s %s" % (ref, ",".join(where[:3]), "|".join(cands[:4])))
    for r in rows[:80]:
        print("  " + r)
    if len(rows) > 80:
        print("  ... %d more" % (len(rows) - 80))

    if args.report:
        with open(args.report, "w") as f:
            for r in rows:
                f.write(r + "\n")
        print("report ->", args.report)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
