









init -100 python:


    _asset_fallback_active = False

    def _asset_fallback(filename):
        global _asset_fallback_active
        
        
        if _asset_fallback_active:
            return None
        
        import os.path
        base, ext = os.path.splitext(filename)
        
        
        candidates = {
            ".png":  [".jpg", ".jpeg", ".webp"],
            ".jpg":  [".png", ".webp"],
            ".jpeg": [".jpg", ".png", ".webp"],
            ".webp": [".png", ".jpg"],
            ".tga":  [".png", ".jpg", ".webp"],
            ".bmp":  [".png", ".jpg", ".webp"],
        }
        
        _asset_fallback_active = True
        try:
            # Ren'Py 8 dropped the implicit "images/" search prefix that 7.x had,
            # so try both the bare path and the images/-prefixed one.
            search = [ext.lower()] + candidates.get(ext.lower(), [])
            for cand in search:
                for prefix in ("", "images/"):
                    alt = prefix + base + cand
                    if renpy.loadable(alt):
                        return alt
            # and the opposite direction: images/foo -> foo
            if base.startswith("images/"):
                for cand in search:
                    alt = base[len("images/"):] + cand
                    if renpy.loadable(alt):
                        return alt
        finally:
            _asset_fallback_active = False
        
        return None

    config.loadable_callback = _asset_fallback

    def _missing_image(filename):
        
        
        alt = _asset_fallback(filename)
        if alt is not None:
            return renpy.display.im.Image(alt)
        return None

    config.missing_image_callback = _missing_image
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
