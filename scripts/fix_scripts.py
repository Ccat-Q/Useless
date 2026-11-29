#!/usr/bin/env python3
"""
Normalise .rpy sources that were decompiled from a Ren'Py 7.4 (Python 2) rpyc so
that they compile under Ren'Py 8.6 (Python 3 / SDL3 / iOS 27 toolchain).

Two families of fixes:

  * python 2 -> python 3 syntax inside `python:` blocks
  * Ren'Py 7 -> Ren'Py 8 screen-language drift that the decompiler emits
    (bare screen properties, empty screen bodies, ...)

Every transformation is idempotent and reported, so the script can run on each
CI build and on the decompiled tree in place.

Usage: fix_scripts.py <game_dir> [--report report.txt]
"""

import argparse
import os
import re
import sys

PY2_RULES = [
    # except X, e:  ->  except X as e:
    (re.compile(r"^(\s*)except\s+([^,:]+),\s*([A-Za-z_][\w.]*)\s*:", re.M),
     r"\1except \2 as \3:"),
    # raise X, y  ->  raise X(y)
    (re.compile(r"^(\s*)raise\s+([A-Za-z_][\w.]*),\s*(.+)$", re.M),
     r"\1raise \2(\3)"),
    # xrange -> range
    (re.compile(r"\bxrange\("), "range("),
    # unicode(x) -> str(x)
    (re.compile(r"\bunicode\("), "str("),
    # dict.iteritems()/itervalues()/iterkeys()
    (re.compile(r"\.iteritems\(\)"), ".items()"),
    (re.compile(r"\.itervalues\(\)"), ".values()"),
    (re.compile(r"\.iterkeys\(\)"), ".keys()"),
    # long literal
    (re.compile(r"\blong\("), "int("),
    # print >>file, x  (rare)
    (re.compile(r"^(\s*)print\s*>>\s*([^,]+),\s*(.+)$", re.M), r"\1print(\3, file=\2)"),
    # print x  ->  print(x)
    (re.compile(r"^(\s*)print\s+(?!\()(.+?)\s*$", re.M), r"\1print(\2)"),
    # string exceptions / old-style unicode escapes left as is
]

SCREEN_RULES = [
    # bare `selected` / `insensitive` screen property at end of a statement
    # (valid in 7.x, needs an explicit value in 8.x)
    (re.compile(r"(?<![\w.])selected[ \t]*$", re.M), "selected True"),
    # `textbutton`/`button` with a trailing bare `insensitive`
    (re.compile(r"(?<![\w.])insensitive[ \t]*$", re.M), "insensitive True"),
    # 7.x accepted `at transform` on statements; 8.x wants `at transform` only on
    # displayables - leave alone unless lint complains.
]


def fix_empty_screens(text):
    """`screen foo():` followed by a dedent (or EOF) is invalid in Ren'Py 8."""
    lines = text.split("\n")
    out = []
    changed = 0
    for i, line in enumerate(lines):
        out.append(line)
        m = re.match(r"^(\s*)screen\s+[\w.]+\s*(?:\([^)]*\))?\s*:?\s*$", line)
        if not m:
            continue
        indent = len(m.group(1))
        # find next non-blank, non-comment line
        j = i + 1
        while j < len(lines) and (lines[j].strip() == "" or lines[j].strip().startswith("#")):
            j += 1
        if j >= len(lines) or (len(lines[j]) - len(lines[j].lstrip())) <= indent:
            if not line.rstrip().endswith(":"):
                out[-1] = line.rstrip() + ":"
            out.append(" " * (indent + 4) + "pass")
            changed += 1
    return "\n".join(out), changed


def process(path):
    with open(path, "r", encoding="utf-8", errors="surrogateescape") as f:
        text = f.read()
    orig = text
    applied = {}

    for rx, repl in SCREEN_RULES + PY2_RULES:
        text, n = rx.subn(repl, text)
        if n:
            applied[rx.pattern] = n

    text, n = fix_empty_screens(text)
    if n:
        applied["empty-screen-body"] = n

    if text != orig:
        with open(path, "w", encoding="utf-8", errors="surrogateescape") as f:
            f.write(text)
    return applied


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("game_dir")
    ap.add_argument("--report", default=None)
    args = ap.parse_args()

    totals = {}
    files = []
    for root, dirs, names in os.walk(args.game_dir):
        dirs[:] = [d for d in dirs if d not in ("cache", "saves")]
        for n in names:
            if n.endswith(".rpy"):
                files.append(os.path.join(root, n))

    touched = 0
    for p in sorted(files):
        applied = process(p)
        if applied:
            touched += 1
            for k, v in applied.items():
                totals[k] = totals.get(k, 0) + v
            print("fixed %s: %s" % (os.path.relpath(p, args.game_dir), applied))

    print("== %d/%d files changed" % (touched, len(files)))
    for k, v in sorted(totals.items(), key=lambda kv: -kv[1]):
        print("  %6d  %s" % (v, k))

    if args.report:
        with open(args.report, "w") as f:
            for k, v in sorted(totals.items(), key=lambda kv: -kv[1]):
                f.write("%d\t%s\n" % (v, k))
    return 0


if __name__ == "__main__":
    sys.exit(main())