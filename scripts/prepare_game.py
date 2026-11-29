#!/usr/bin/env python3
"""
Extract the Ren'Py game tree out of the Android APK and undo the path
obfuscation used by the repacker (every path segment is prefixed with "x-").

Result: <out>/game  == a normal Ren'Py 7.4.11 game directory
        (scripts as .rpyc, images/ui/audio/fonts in place)

Usage:
    python3 prepare_game.py --apk game.apk --out project
        -> writes project/game/...
"""

import argparse
import os
import shutil
import sys
import time
import zipfile

GAME_PREFIX = "assets/x-game/"

# Files that only matter for Android packaging and would confuse (or bloat)
# the iOS bundle.  Matched against the *stripped* relative path.
DROP_DIRS = {
    "cache",              # bytecode cache, regenerated at run time
    "saves",              # never ship saves
}
DROP_FILE_PREFIXES = (
    "android-icon",       # launcher icons, iOS uses Media.xcassets
    "android-presplash",
)
DROP_FILE_SUFFIXES = (
    ".rpymc.bak",
)


def strip_name(segment):
    """Undo the repacker's 'x-' prefix on one path segment."""
    if segment.startswith("x-") and len(segment) > 2:
        return segment[2:]
    return segment


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apk", required=True)
    ap.add_argument("--out", required=True, help="project dir; game tree goes to <out>/game")
    ap.add_argument("--keep-raw", action="store_true", help="keep the untouched assets/x-game tree")
    ap.add_argument("--media-only", action="store_true",
                    help="skip scripts (.rpy/.rpyc/.rpyb): used on the iOS job, which "
                         "takes its compiled scripts from the script-compile job")
    args = ap.parse_args()

    out = os.path.abspath(args.out)
    game = os.path.join(out, "game")
    if os.path.isdir(game):
        shutil.rmtree(game)
    os.makedirs(game)

    t0 = time.time()
    written = 0
    skipped = 0
    collisions = 0

    with zipfile.ZipFile(args.apk) as z:
        infos = [i for i in z.infolist() if i.filename.startswith(GAME_PREFIX) and not i.is_dir()]
        print("apk entries under %s: %d" % (GAME_PREFIX, len(infos)))

        for info in infos:
            rel = info.filename[len(GAME_PREFIX):]
            parts = [strip_name(p) for p in rel.split("/") if p]
            if not parts:
                continue

            if args.media_only and parts[-1].endswith((".rpyc", ".rpyb", ".rpymc", ".rpy")):
                skipped += 1
                continue
            if parts[0] in DROP_DIRS:
                skipped += 1
                continue
            base = parts[-1]
            if base.startswith(DROP_FILE_PREFIXES) or base.endswith(DROP_FILE_SUFFIXES):
                skipped += 1
                continue

            dst = os.path.join(game, *parts)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.exists(dst):
                collisions += 1
                print("COLLISION %s" % dst, file=sys.stderr)
                continue

            with z.open(info) as src, open(dst, "wb") as f:
                shutil.copyfileobj(src, f, 1024 * 1024)
            written += 1
            if written % 5000 == 0:
                print("  %d files, %.1fs" % (written, time.time() - t0))

    print("wrote %d files -> %s (skipped %d, collisions %d, %.1fs)"
          % (written, game, skipped, collisions, time.time() - t0))

    # Sanity checks.  In --media-only mode the scripts are supplied by the
    # script-compile job, so only the media directories must be present.
    if args.media_only:
        required = ["images", "Audio", "gui"]
    else:
        required = ["script.rpyc", "screens.rpyc", "options.rpyc", "crack_gallery.rpyc"]
    missing = [r for r in required if not os.path.exists(os.path.join(game, r))]
    if missing:
        print("MISSING expected entries: %s" % missing, file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())