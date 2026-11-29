image yoichi_9d_1 = Movie(play="images/Animated CGs/yoichi_9d/Yoichi_9d_1.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_9d_2 = Movie(play="images/Animated CGs/yoichi_9d/Yoichi_9d_2.webm", channel='movie', size=(1920,1080), loop=True)

label yoichi_9:
    $ renpy.free_memory()
    if persistent.animations == True:
        show yoichi_9d_1 with fade
        voice audio.yoichi_vsxy9_line1
        yi "Hhh…"
        k "{i}(Yoichi’s eyes were looking right at me submissively… He was ready for whatever I wanted to do.){/i}"
        k "{i}(With Yoichi all tied up like this, the possibilities were endless… His body was spread out as well, ready to be served…){/i}"

        voice audio.keitaro_vsxy9_line1
        k "Wow, Yoichi… Your body really is incredible… Do you know how sexy you look right now…?"

        show yoichi_9d_2 with dissolve
        k "{i}(Hearing me compliment him, Yoichi got flustered… I loved watching this new side of him, away from the normal tough guy act…){/i}"
        k "{i}(I watched how hard his dick was twitching, and I knew he wanted me to do more than just playful teasing.){/i}"
        k "{i}(Seeing this rare side of him, his entire body vulnerable and inviting me to play with it, I knew what I had to do next.){/i}"

        $ shuffle_menu()
        $ working = False
        menu:
            k "{i}(Seeing this rare side of him, his entire body vulnerable and inviting me to play with it, I knew what I had to do next.){/i}{fast}"
            "Release him.":
                $ working = True
                jump yoichi_9a
            "Ride him.":
                $ working = True
                jump yoichi_9b
            "Use a different toy.":
                $ working = True
                jump yoichi_9c
            "Use more toys.":
                $ working = True
                jump yoichi_9d
    elif persistent.animations == False:
        show sx yoichi9_1 with Dissolve(0.25)
        voice audio.yoichi_vsxy9_line1
        yi "Hhh…"
        k "{i}(Yoichi’s eyes were looking right at me submissively… He was ready for whatever I wanted to do.){/i}"
        k "{i}(With Yoichi all tied up like this, the possibilities were endless… His body was spread out as well, ready to be served…){/i}"

        voice audio.keitaro_vsxy9_line1
        k "Wow, Yoichi… Your body really is incredible… Do you know how sexy you look right now…?"

        show sx yoichi9_2 with Dissolve(0.25)
        k "{i}(Hearing me compliment him, Yoichi got flustered… I loved watching this new side of him, away from the normal tough guy act…){/i}"
        k "{i}(I watched how hard his dick was twitching, and I knew he wanted me to do more than just playful teasing.){/i}"
        k "{i}(Seeing this rare side of him, his entire body vulnerable and inviting me to play with it, I knew what I had to do next.){/i}"

        $ shuffle_menu()
        $ working = False
        menu:
            k "{i}(Seeing this rare side of him, his entire body vulnerable and inviting me to play with it, I knew what I had to do next.){/i}{fast}"
            "Release him.":
                $ working = True
                jump yoichi_9a
            "Ride him.":
                $ working = True
                jump yoichi_9b
            "Use a different toy.":
                $ working = True
                jump yoichi_9c
            "Use more toys.":
                $ working = True
                jump yoichi_9d
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
