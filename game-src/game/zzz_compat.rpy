# =============================================================================
# zzz_compat.rpy -- Ren'Py 7 -> 8 compatibility shims for this game
#
# Camp Buddy 汉化版 V2.3 was built for Ren'Py 7.4.11.  Ren'Py 8 changed the
# default `config.search_prefixes` from ["", "images/"] to [""], so every
# image reference written as "UI/logo.png" (i.e. relative to game/images/)
# stops resolving and the game dies while drawing the splash screen.
# Restoring the 7.x default fixes the whole class of references at once.
# =============================================================================

init -1000 python:
    config.search_prefixes = [ "", "images/" ]
