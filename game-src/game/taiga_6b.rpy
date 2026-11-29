image taiga_6ba_1 = Movie(play="images/Animated CGs/taiga_6ba/Taiga_6ba_1.webm", size=(1920,1080), loop=True)
image taiga_6ba_2 = Movie(play="images/Animated CGs/taiga_6ba/Taiga_6ba_2.webm", size=(1920,1080), loop=True)

label day21_taiga_6b:
    $ renpy.free_memory()
    play music seagaze loop
    if persistent.animations == True:
        show taiga_6ba_1 with fade
        k "{i}(Taiga looks so chill lying down on the bed like this… I can’t help but admire his body, even after seeing it so many times…){/i}"
        k "{i}(There’s no way I can get enough of it! His broad, manly shoulders, his firm back, and tight waist… all the way down to his plump butt.){/i}"
        k "{i}(I’ve never actually seen him in only his underwear, but somehow, it’s hardly hiding anything… ){/i}"
        k "{i}(That jockstrap makes him look so vulnerable and open from here… And I can just barely see his balls, trying to peek out from underneath him…){/i}"

        show taiga_6ba_2 with dissolve
        voice audio.taiga_vsxt6a_line1
        t "Hey, you gonna start yet? I’m ready over here…"
        k "{i}(Taiga’s tone was calm, but at the same time playful… He was eager for me to massage him. I didn’t want to hold back any longer…){/i}"

        voice audio.keitaro_vsxt6a_line1
        k "R-Right! I’ll start with…"

        $ shuffle_menu()
        $ working = False
        menu:
            k "R-Right! I’ll start with…{fast}"
            "...Your back!":
                $ persistent.sx_unlocked.append("Masaje sexual (Pasivo) A")
                $ persistent.sx_unlocked.append("Sexo Massagem (Passivo) A")
                $ persistent.sx_unlocked.append("Massage Sex A (Bottom)")
                $ working = True
                $ score_taiga += 1
                $ score_taigabot += 1
                jump day21_taiga_6b_a
            "...Your butt!":
                $ persistent.sx_unlocked.append("Masaje sexual (Pasivo) B")
                $ persistent.sx_unlocked.append("Sexo Massagem (Passivo) B")
                $ persistent.sx_unlocked.append("Massage Sex B (Bottom)")
                $ working = True
                $ score_taiga += 1
                $ score_taigatop += 1
                jump day21_taiga_6b_b
            "...Your hole.":
                $ persistent.sx_unlocked.append("Masaje sexual (Pasivo) C")
                $ persistent.sx_unlocked.append("Sexo Massagem (Passivo) C")
                $ persistent.sx_unlocked.append("Massage Sex C (Bottom)")
                $ working = True
                $ score_taiga += 2
                $ score_taigatop += 3
                jump day21_taiga_6b_c
            "A happy ending.":
                $ persistent.sx_unlocked.append("Masaje sexual (Pasivo) D")
                $ persistent.sx_unlocked.append("Sexo Massagem (Passivo) D")
                $ persistent.sx_unlocked.append("Massage Sex D (Bottom)")
                $ working = True
                $ score_taiga += 2
                $ score_taigatop += 2
                jump day21_taiga_6b_d
    elif persistent.animations == False:
        scene sx taiga6b_1 with fade
        k "{i}(Taiga looks so chill lying down on the bed like this… I can’t help but admire his body, even after seeing it so many times…){/i}"
        k "{i}(There’s no way I can get enough of it! His broad, manly shoulders, his firm back, and tight waist… all the way down to his plump butt.){/i}"
        k "{i}(I’ve never actually seen him in only his underwear, but somehow, it’s hardly hiding anything… ){/i}"
        k "{i}(That jockstrap makes him look so vulnerable and open from here… And I can just barely see his balls, trying to peek out from underneath him…){/i}"

        show sx taiga6b_2 with Dissolve(0.25)
        voice audio.taiga_vsxt6a_line1
        t "Hey, you gonna start yet? I’m ready over here…"
        k "{i}(Taiga’s tone was calm, but at the same time playful… He was eager for me to massage him. I didn’t want to hold back any longer…){/i}"

        voice audio.keitaro_vsxt6a_line1
        k "R-Right! I’ll start with…"

        $ shuffle_menu()
        $ working = False
        menu:
            k "R-Right! I’ll start with…{fast}"
            "...Your back!":
                $ working = True
                $ score_taiga += 1
                $ score_taigabot += 1
                jump day21_taiga_6b_a
            "...Your butt!":
                $ working = True
                $ score_taiga += 1
                $ score_taigatop += 1
                jump day21_taiga_6b_b
            "...Your hole.":
                $ working = True
                $ score_taiga += 2
                $ score_taigatop += 3
                jump day21_taiga_6b_c
            "A Happy Ending.":
                $ working = True
                $ score_taiga += 2
                $ score_taigatop += 2
                jump day21_taiga_6b_d
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
