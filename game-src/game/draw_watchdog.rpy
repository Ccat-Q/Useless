







init -90 python:
    import os
    import time

    def _draw_watchdog():
        draw = renpy.display.draw
        if draw is None:
            return False
        
        upd = getattr(draw, "update", None)
        if callable(upd):
            return False
        
        
        lines = []
        lines.append("time: %s" % time.strftime("%Y-%m-%d %H:%M:%S"))
        lines.append("draw type: %r (id=%s)" % (type(draw), id(draw)))
        lines.append("update value: %r" % (upd,))
        try:
            lines.append("instance dict: %r" % (vars(draw),))
        except Exception as e:
            lines.append("vars(draw) failed: %r" % (e,))
        lines.append("config.skipping: %r" % (renpy.config.skipping,))
        try:
            lines.append("game context: %s" % renpy.game.context().current)
        except Exception:
            pass
        
        try:
            path = os.path.join(renpy.config.basedir, "draw_watchdog.txt")
            with open(path, "a") as f:
                f.write("\n".join(lines) + "\n---\n")
        except Exception:
            pass
        
        
        try:
            delattr(draw, "update")
        except Exception:
            pass
        if not callable(getattr(draw, "update", None)):
            try:
                draw.update = type(draw).update.__get__(draw, type(draw))
            except Exception:
                pass
        
        
        return True

    config.needs_redraw_callbacks.append(_draw_watchdog)







    if config.developer:
        _orig_check_infinite_loop = renpy.execution.check_infinite_loop
        _watchdog_install_time = time.time()
        
        def _lenient_check_infinite_loop():
            
            
            if time.time() - _watchdog_install_time < 1800:
                renpy.execution.il_statements = 0
                return
            _orig_check_infinite_loop()
        
        renpy.execution.check_infinite_loop = _lenient_check_infinite_loop
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
