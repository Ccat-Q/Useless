#!/usr/bin/env bash
# Assemble the Ren'Py "base/" directory that the renios Xcode template copies
# into the iOS app bundle.  Layout produced:
#
#   base/main.py            <- renpy.py bootstrap
#   base/renpy/             <- engine python package (+ common/*.rpyc)
#   base/lib/python2.7/     <- portable stdlib used by the static CPython
#   base/game/              <- the visual novel itself
#
# Usage: assemble_base.sh <sdk_dir> <game_dir> <dest_base_dir> [unlock_rpyc ...]
set -euo pipefail

SDK=${1:?sdk dir}
GAME=${2:?prepared game dir}
BASE=${3:?destination base dir}
shift 3 || true

echo "== assemble base =="
echo "sdk : $SDK"
echo "game: $GAME"
echo "base: $BASE"

rm -rf "$BASE"
mkdir -p "$BASE"

# 1. Bootstrap script.  In a Ren'Py distribution renpy.py is shipped as main.py.
cp "$SDK/renpy.py" "$BASE/main.py"

# 2. Engine python package (includes renpy/common and the precompiled .rpyc).
cp -R "$SDK/renpy" "$BASE/renpy"
# Ship the engine's common scripts as bytecode only: a read-only app bundle
# cannot be recompiled, and stale sources would shadow the .rpyc.
find "$BASE/renpy/common" -name '*.rpy' -delete 2>/dev/null || true
find "$BASE/renpy/common" -name '*.rpym' -delete 2>/dev/null || true

# 3. Portable stdlib tree for the statically linked CPython.
if [ -d "$SDK/lib/python3.12" ]; then
    STDLIB=python3.12
else
    STDLIB=python2.7
fi
mkdir -p "$BASE/lib"
cp -R "$SDK/lib/$STDLIB" "$BASE/lib/$STDLIB"
# No extension modules can be dlopen()ed from an app bundle: the iOS build
# links them into libpython2.7.a instead.  Keep the directory but empty it.
if [ -d "$BASE/lib/$STDLIB/lib-dynload" ]; then
    find "$BASE/lib/$STDLIB/lib-dynload" -type f ! -name empty.txt -delete
fi
# The engine's stdlib is shipped sourceless (.pyc); Python 3 imports those in
# place, no __pycache__ needed.

# 4. The game.  Hardlink when possible: a full copy of the game is ~1.8 GB and
# APFS/ext4 both allow it, which keeps the CI runner's disk use down.
mkdir -p "$BASE/game"
if cp -al "$GAME/." "$BASE/game/" 2>/dev/null; then
    echo "game hardlinked"
else
    echo "game copied (hardlink unavailable)"
    ( cd "$GAME" && tar cf - . ) | ( cd "$BASE/game" && tar xf - )
fi

# 5. The compiled game scripts (Ren'Py 7 -> 8 converted sources, compiled by the
# script-compile job) are overlaid after the media has been extracted.
if [ -n "${RPYC_TAR:-}" ]; then
    tar xzf "$RPYC_TAR" -C "$BASE/game"
    echo "overlaid $(basename "$RPYC_TAR")"
fi
if [ -d "$(dirname "$GAME")/../unlock" ]; then
    :
fi

# Keep game/cache: it carries the pre-built bytecode / screen / analysis caches
# produced by the compile job.  Without them the engine recompiles every python
# block at launch, which is exactly what trips the iOS launch watchdog
# (0x8BADF00D, 10 s scene-update) on a game this size.
if [ -d "$BASE/game/cache" ]; then
    ls -la "$BASE/game/cache"
else
    echo "WARNING: game/cache is missing -> first launch would recompile everything" >&2
fi

echo "== base contents =="
du -sh "$BASE"/* | sort -h
echo "game scripts: $(find "$BASE/game" -name '*.rpyc' | wc -l) rpyc, $(find "$BASE/game" -name '*.rpy' | wc -l) rpy"