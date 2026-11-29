screen gameover_screen():
    modal True
    add "BGs/gameover.jpg"
    button xsize 1920 ysize 1080 action [Hide("gameover", dissolve), Function(renpy.full_restart)]
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
