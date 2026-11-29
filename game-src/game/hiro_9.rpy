image hiro_9a_1 = Movie(play="images/Animated CGs/hiro_9a/Hiro_9a_1.webm", channel='movie', loop=True, size=(1920, 1080))

label day24_hiro_9:
    $ renpy.free_memory()
    if persistent.animations == True:
        show hiro_9a_1 with fade
        play music seagaze loop
        k "*gulp*"
        k "{i}(I was at loss for words as I stared helplessly over Hiro’s nearly-naked body…){/i}"
        k "{i}(Hiro's skin was moist with sweat from the heat, mixing with the frosting from earlier...){/i}"
        k "{i}(My eyes drifted lower down to Hiro's widely spread legs, exposing that cute little hole that was lightly covered with the frosting… It looked so warm and inviting.){/i}"
        k "{i}(Hiro's dick was completely hard now, its tip barely hiding under the apron. He was just as excited as I was for what we were about to do.){/i}"

        voice audio.hiro_vsxh9_line1
        hi "Enjoy, Keitaro~"

        $ shuffle_menu()
        $ working = False
        menu:
            hi "Enjoy, Keitaro~{fast}"
            "Show me what's under that apron.":
                $ working = True
                jump day24_hiro_9b
            "I want to see all of you.":
                $ working = True
                jump day24_hiro_9d
            "I can't hold on any longer.":
                $ working = True
                jump day24_hiro_9a
            "I want to take a peek.":
                $ working = True
                jump day24_hiro_9c

    elif persistent.animations == False:
        scene sx hiro9_1 with fade
        play music seagaze loop
        k "*gulp*"
        k "{i}(I was at loss for words as I stared helplessly over Hiro’s nearly-naked body…){/i}"
        k "{i}(Hiro's skin was moist with sweat from the heat, mixing with the frosting from earlier...){/i}"
        k "{i}(My eyes drifted lower down to Hiro's widely spread legs, exposing that cute little hole that was lightly covered with the frosting… It looked so warm and inviting.){/i}"
        k "{i}(Hiro's dick was completely hard now, its tip barely hiding under the apron. He was just as excited as I was for what we were about to do.){/i}"

        voice audio.hiro_vsxh9_line1
        hi "Enjoy, Keitaro~"

        $ shuffle_menu()
        $ working = False
        menu:
            hi "Enjoy, Keitaro~{fast}"
            "Show me what's under that apron.":
                $ working = True
                jump day24_hiro_9b
            "I want to see all of you.":
                $ working = True
                jump day24_hiro_9d
            "I can't hold on any longer.":
                $ working = True
                jump day24_hiro_9a
            "I want to take a peek.":
                $ working = True
                jump day24_hiro_9c
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
