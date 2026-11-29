init python:
    def _hanhua_should_show():
        if not hasattr(_hanhua_should_show, 'shown'):
            _hanhua_should_show.shown = False
        if not _hanhua_should_show.shown:
            _hanhua_should_show.shown = True
            return True
        return False

label before_main_menu:
    if _hanhua_should_show():
        scene hanhua_splash with dissolve
        $ renpy.pause(3.0, hard=True)


        scene onlayer master
    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
