label day16_taiga_2b:
    scene sx taiga2b_1 with fade
    voice audio.taiga_vsxt2b_line1
    t "Are you ready for this?! "
    k "{i}(I could barely believe what I was seeing… All of Taiga’s body was exposed from this angle…){/i}"
    k "{i}(His butt was curved tightly in his swimsuit, hovering right over my face…){/i}"
    k "{i}(Peeking just past it was his hard and twitching cock… He was obviously excited for this…){/i}"

    show sx taiga2b_2 with Dissolve(0.25)
    voice audio.taiga_vsxt2b_line2
    t "What, are you just gonna drool over me like before?"

    voice audio.taiga_vsxt2b_line3
    t "You're just as hard as I am, so no bullshit excuses this time!"

    voice audio.taiga_vsxt2b_line4
    t "Come on, don't hold back! Tell me what you want!"

    $ shuffle_menu()
    $ working = False
    menu:
        t "Come on, don't hold back! Tell me what you want!{fast}"
        "Maybe I can put it in.":
            show sx taiga2b_3 with Dissolve(0.25)
            $ working = True
            $ score_taigatop += 1
            jump day16_taiga_2b_a
        "I want to play with you.":
            show sx taiga2b_3 with Dissolve(0.25)
            $ working = True
            $ score_taigatop += 2
            jump day16_taiga_2b_b
        "Your ass looks tasty.":
            show sx taiga2b_3 with Dissolve(0.25)
            $ working = True
            $ score_taigabot += 1
            jump day16_taiga_2b_c
        "I want to make you cum...":
            show sx taiga2b_3 with Dissolve(0.25)
            $ working = True
            $ score_taigatop += 3
            jump day16_taiga_2b_d
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
