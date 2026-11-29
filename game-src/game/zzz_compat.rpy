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


# -----------------------------------------------------------------------------
# Runtime safety nets.  The repack this iOS build is made from has a handful of
# dangling asset references (the 汉化组 converted images to .webp and dropped a
# few files).  A missing image or movie must not take the whole app down, so
# both paths fall back to something harmless and record the filename.
# -----------------------------------------------------------------------------

init -80 python:

    _zzz_prev_missing_image = config.missing_image_callback

    def _zzz_missing_image(filename):
        if _zzz_prev_missing_image is not None:
            try:
                rv = _zzz_prev_missing_image(filename)
            except Exception:
                rv = None
            if rv is not None:
                return rv
        try:
            seen = list(persistent.zzz_missing_images or [])
            if filename not in seen and len(seen) < 200:
                seen.append(filename)
                persistent.zzz_missing_images = seen
        except Exception:
            pass
        return Text(u"missing image:\n" + filename, size=32, color="#ff4040")

    config.missing_image_callback = _zzz_missing_image

    _zzz_orig_movie_cutscene = renpy.movie_cutscene

    def _zzz_movie_cutscene(*args, **kwargs):
        try:
            return _zzz_orig_movie_cutscene(*args, **kwargs)
        except Exception as e:
            try:
                persistent.zzz_movie_error = "%s: %s" % (type(e).__name__, e)
            except Exception:
                pass
            return True

    renpy.movie_cutscene = _zzz_movie_cutscene
