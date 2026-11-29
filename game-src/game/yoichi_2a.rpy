image yoichi_2_1 = Movie(play="images/Animated CGs/yoichi_2/Yoichi_2_01.webm", channel='movie', loop=True)
image yoichi_2_2 = Movie(play="images/Animated CGs/yoichi_2/Yoichi_2_02.webm", channel='movie', loop=True)
image yoichi_2_3 = Movie(play="images/Animated CGs/yoichi_2/Yoichi_2_03.webm", channel='movie', loop=True)
image yoichi_2_4 = Movie(play="images/Animated CGs/yoichi_2/Yoichi_2_04.webm", channel='movie', loop=True)
image yoichi_2_5 = Movie(play="images/Animated CGs/yoichi_2/Yoichi_2_05.webm", channel='movie', loop=True)

label day16_yoichi_2a:
    $ renpy.free_memory()
    if persistent.animations == True:
        show yoichi_2_1 with fade
        k "…!"

        voice audio.yoichi_vsxy2_line1
        yi "Alright, how’s this pose?"

        voice audio.keitaro_vsxy2_line1
        k "T-That’s… perfect!"
        k "{i}(Ahh… I can’t believe I’m about to take a picture of Yoichi like this…){/i}"
        k "{i}(Well… it’s not like there were any rules about it…){/i}"
        k "{i}(But still… This is the first time I’ll be doing erotic photography…){/i}"

        voice audio.keitaro_vsxy2_line2
        k "*gulp*"
        k "{i}(I really can’t get over how sexy Yoichi’s body is…){/i}"
        k "{i}(His skin is wet and glistening in the sun… Every drop is sliding in between the curves and edges of his muscles...){/i}"
        k "{i}(And with his legs spread wide open… I can almost see the shape of his package bulging so perfectly in that tiny swimsuit…!){/i}"
        k "{i}(It feels like it's been forever since I saw Yoichi's dick... I want to look at it again!){/i}"
        k "{i}(Argh! Why does he have to be so hot?!){/i}"

        show yoichi_2_2 with dissolve
        voice audio.yoichi_vsxy2_line2
        yi "HEY!"

        voice audio.yoichi_vsxy2_line3
        yi "Stop checking me out already! We’re here for the stupid activity, aren’t we?"

        voice audio.keitaro_vsxy2_line3
        k "R-Right…!"

        hide yoichi_2_1
        show yoichi_2_3 with flash
        play sound camerashot
        voice audio.yoichi_vsxy2_line4
        yi "WHAT THE HELL, KEITARO?! You didn’t even let me get ready! You’re supposed to count down, idiot!"

        hide yoichi_2_2
        show yoichi_2_4 with dissolve
        voice audio.keitaro_vsxy2_line4
        k "A-Ah! I’m sorry…! Uh, could you, um, do a different expression then?"

        voice audio.keitaro_vsxy2_line5
        k "M-Maybe something inviting like…. Putting your tongue out?"

        hide yoichi_2_3
        show yoichi_2_5 with dissolve
        voice audio.yoichi_vsxy2_line5
        yi "Haha! Now you’re getting the hang of it!"

        voice audio.keitaro_vsxy2_line6
        k "O… Okay, I’ll take a shot now… Three… two… one…"
    elif persistent.animations == False:
        show sx yoichi2_1 with dissolve
        k "…!"

        voice audio.yoichi_vsxy2_line1
        yi "Alright, how’s this pose?"

        voice audio.keitaro_vsxy2_line1
        k "T-That’s… perfect!"
        k "{i}(Ahh… I can’t believe I’m about to take a picture of Yoichi like this…){/i}"
        k "{i}(Well… it’s not like there were any rules about it…){/i}"
        k "{i}(But still… This is the first time I’ll be doing erotic photography…){/i}"

        voice audio.keitaro_vsxy2_line2
        k "*gulp*"
        k "{i}(I really can’t get over how sexy Yoichi’s body is…){/i}"
        k "{i}(His skin is wet and glistening in the sun… Every drop is sliding in between the curves and edges of his muscles...){/i}"
        k "{i}(And with his legs spread wide open… I can almost see the shape of his package bulging so perfectly in that tiny swimsuit…!){/i}"
        k "{i}(It feels like it's been forever since I saw Yoichi's dick... I want to look at it again!){/i}"
        k "{i}(Argh! Why does he have to be so hot?!){/i}"

        show sx yoichi2_2 with Dissolve(0.25)
        voice audio.yoichi_vsxy2_line2
        yi "HEY!"

        voice audio.yoichi_vsxy2_line3
        yi "Stop checking me out already! We’re here for the stupid activity, aren’t we?"

        voice audio.keitaro_vsxy2_line3
        k "R-Right…!"

        play sound camerashot
        show sx yoichi2_3 with flash
        voice audio.yoichi_vsxy2_line4
        yi "WHAT THE HELL, KEITARO?! You didn’t even let me get ready! You’re supposed to count down, idiot!" with flash

        show sx yoichi2_4 with Dissolve(0.25)
        voice audio.keitaro_vsxy2_line4
        k "A-Ah! I’m sorry…! Uh, could you, um, do a different expression then?"

        voice audio.keitaro_vsxy2_line5
        k "M-Maybe something inviting like…. Putting your tongue out?"

        show sx yoichi2_5 with Dissolve(0.25)
        voice audio.yoichi_vsxy2_line5
        yi "Haha! Now you’re getting the hang of it!"

        voice audio.keitaro_vsxy2_line6
        k "O… Okay, I’ll take a shot now… Three… two… one…"

    jump day16_yoichi_afterpic
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
