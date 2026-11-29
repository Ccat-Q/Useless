image taiga_6a_1 = Movie(play="images/Animated CGs/taiga_6aa/Taiga_6a_1.webm", size=(1920,1080), loop=True)
image taiga_6a_2 = Movie(play="images/Animated CGs/taiga_6aa/Taiga_6a_2.webm", size=(1920,1080), loop=True)

label day21_taiga_6a:
    $ renpy.free_memory()
    play music seagaze loop
    if persistent.animations == True:
        scene taiga_6a_1 with fade
        k "{i}(Taiga looks so chill lying down on the bed like this… I can’t help but admire his body, even after seeing it so many times…){/i}"
        k "{i}(There’s no way I can get enough of it! The tight muscles of his arms, his smooth pits, firm pecs and hard abs… all the way down to his crotch…){/i}"
        k "{i}(I’ve never actually seen him in only his underwear, but somehow, it’s more of a tease than seeing him naked.){/i}"
        k "{i}(The jockstrap fits him so well, too… It gives off such a confident vibe, with the way his bulge is pressed against the fabric, and his balls are peeking out slightly…){/i}"

        show taiga_6a_2 with dissolve
        voice audio.taiga_vsxt6a_line1
        t "Hey, you gonna start yet? I’m ready over here…"
        k "{i}(Taiga’s tone was calm, but at the same time playful… He was eager for me to massage him. I didn’t want to hold back any longer…){/i}"

        voice audio.keitaro_vsxt6a_line1
        k "R-Right! I’ll start with…"

        $ shuffle_menu()
        $ working = False
        menu:
            k "R-Right! I’ll start with…{fast}"
            "Your chest.":
                $ persistent.sx_unlocked.append("Masaje sexual (Activo) A")
                $ persistent.sx_unlocked.append("Sexo Massagem (Ativo) A")
                $ persistent.sx_unlocked.append("Massage Sex A (Top)")
                $ working = True
                $ score_taiga += 1
                $ score_taigatop +=1
                jump day21_taiga_6a_a
            "Your abs.":
                $ persistent.sx_unlocked.append("Masaje sexual (Activo) B")
                $ persistent.sx_unlocked.append("Sexo Massagem (Ativo) B")
                $ persistent.sx_unlocked.append("Massage Sex B (Top)")
                $ working = True
                $ score_taiga += 1
                $ score_taigabot += 1
                jump day21_taiga_6a_b
            "Your dick.":
                $ persistent.sx_unlocked.append("Masaje sexual (Activo) C")
                $ persistent.sx_unlocked.append("Sexo Massagem (Ativo) C")
                $ persistent.sx_unlocked.append("Massage Sex C (Top)")
                $ working = True
                $ score_taiga += 2
                $ score_taigabot += 2
                jump day21_taiga_6a_c
            "A happy ending.":
                $ persistent.sx_unlocked.append("Masaje sexual (Activo) D")
                $ persistent.sx_unlocked.append("Sexo Massagem (Ativo) D")
                $ persistent.sx_unlocked.append("Massage Sex D (Top)")
                $ working = True
                $ score_taiga += 2
                $ score_taigabot += 3
                jump day21_taiga_6a_d
    elif persistent.animations == False:
        scene sx taiga6a_1 with fade
        k "{i}(Taiga looks so chill lying down on the bed like this… I can’t help but admire his body, even after seeing it so many times…){/i}"
        k "{i}(There’s no way I can get enough of it! The tight muscles of his arms, his smooth pits, firm pecs and hard abs… all the way down to his crotch…){/i}"
        k "{i}(I’ve never actually seen him in only his underwear, but somehow, it’s more of a tease than seeing him naked.){/i}"
        k "{i}(The jockstrap fits him so well, too… It gives off such a confident vibe, with the way his bulge is pressed against the fabric, and his balls are peeking out slightly…){/i}"

        show sx taiga6a_2 with Dissolve(0.25)
        voice audio.taiga_vsxt6a_line1
        t "Hey, you gonna start yet? I’m ready over here…"
        k "{i}(Taiga’s tone was calm, but at the same time playful… He was eager for me to massage him. I didn’t want to hold back any longer…){/i}"

        voice audio.keitaro_vsxt6a_line1
        k "R-Right! I’ll start with…"

        $ shuffle_menu()
        $ working = False
        menu:
            k "R-Right! I’ll start with…{fast}"
            "Your chest.":
                $ working = True
                $ score_taiga += 1
                $ score_taigatop +=1
                jump day21_taiga_6a_a
            "Your abs.":
                $ working = True
                $ score_taiga += 1
                $ score_taigabot += 1
                jump day21_taiga_6a_b
            "Your dick.":
                $ working = True
                $ score_taiga += 2
                $ score_taigabot += 2
                jump day21_taiga_6a_c
            "A happy ending.":
                $ working = True
                $ score_taiga += 2
                $ score_taigabot += 3
                jump day21_taiga_6a_d
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
