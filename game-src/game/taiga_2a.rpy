label day16_taiga_2a:
    scene sx taiga2a_1 with fade
    voice audio.taiga_vsxt2a_line1
    t "Are you ready for this?! "
    k "{i}(I could barely believe what I was seeing… All of Taiga’s body was exposed from this angle…){/i}"
    k "{i}(His balls were bulging tightly against his swimsuit, hovering right over my face…){/i}"
    k "{i}(Peeking just past them was his hard and twitching cock… He was obviously excited for this…){/i}"

    scene sx taiga2a_2 with Dissolve(0.25)
    voice audio.taiga_vsxt2a_line2
    t "What, are you just gonna drool over me like before?"

    voice audio.taiga_vsxt2a_line3
    t "Come on, don't hold back! Tell me what you want!"

    $ shuffle_menu()
    $ working = False
    menu:
        t "Come on, don't hold back! Tell me what you want!{fast}"
        "I want to see you cum.":
            scene sx taiga2a_3 with Dissolve(0.25)
            $ working = True
            $ score_taigatop += 1
            jump day16_taiga_2a_a
        "Your dick looks so tasty...":
            scene sx taiga2a_3 with Dissolve(0.25)
            $ working = True
            $ score_taigabot += 1
            jump day16_taiga_2a_b
        "They're so bouncy and juicy.":
            scene sx taiga2a_3 with Dissolve(0.25)
            $ working = True
            $ score_taigabot += 2
            jump day16_taiga_2a_c
        "I want the whole thing.":
            scene sx taiga2a_3 with Dissolve(0.25)
            $ working = True
            $ score_taigabot += 2
            jump day16_taiga_2a_d
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
