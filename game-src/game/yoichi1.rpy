image yoichi_1_1 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_1.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_2 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_2.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_3 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_3.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_4 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_4.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_5 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_5.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_6 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_6.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_7 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_7.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_8 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_8.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_9 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_9.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_10 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_10.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_11 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_11.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_12 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_12.webm", channel='movie', size=(1920,1080), loop=False)
image yoichi_1_12_1 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_12_idle.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_13 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_13.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_14 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_14.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_1_15 = Movie(play="images/Animated CGs/yoichi_1/Yoichi_1_15.webm", channel='movie', size=(1920,1080), loop=True)

label day8_yoichi_1:
    $ renpy.free_memory()
    $ persistent.sx_unlocked.append("Punheta no Festival Esportivo (Yoichi)")
    $ persistent.sx_unlocked.append("Paja olímpica (Yoichi)")
    $ persistent.sx_unlocked.append("Sportsfest Handjob (Yoichi)")
    if persistent.animations == True:
        show yoichi_1_1 with fade
        voice audio.keitaro_vsxy1_line1
        k "Y-Yoichi! Y-Your…!"

        voice audio.yoichi_vsxy1_line1
        yi "I bet you’ve never seen one this big before, huh?! "
        k "{i}(Yoichi is completely exposed in front of me…! I can’t believe this is really happening!){/i}"
        k "{i}(And I couldn’t agree more with what he just said… after finally seeing it up close like this!){/i}"
        k "{i}(I was amazed on how evenly thick it was, from his tip all the way to the base of his shaft…){/i}"
        k "{i}(It’s way bigger than when I saw it as a bulge inside his underwear yesterday…){/i}"
        k "{i}(I should’ve expected no less from someone as muscular as Yoichi…){/i}"

        show yoichi_1_2 with dissolve
        voice audio.yoichi_vsxy1_line2
        yi "Geez, you must’ve been really horny lately! But I totally get it!"

        voice audio.yoichi_vsxy1_line3
        yi "Eh, jacking off by yourself is fine, but it's way more fun when you have someone else to do it with, you know~"

        voice audio.keitaro_vsxy1_line2
        k "A-Ahh… Well…"

        voice audio.yoichi_vsxy1_line4
        yi "Plus, we both know how turned on you are from seeing my bod! Your dick’s been twitching in those shorts all day!"

        hide yoichi_1_1
        show yoichi_1_3 with dissolve
        voice audio.yoichi_vsxy1_line5
        yi "You know you can do more than just stare~ Don’t you wanna touch it?"

        $ shuffle_menu()
        $ working = False
        menu:
            yi "You know you can do more than just stare~ Don’t you wanna touch it?{fast}"
            "Can I really?":
                $ working = True
                voice audio.keitaro_vsxy1_line3b
                k "Can I really…?"

                voice audio.yoichi_vsxy1_line6a
                yi "Of course, you can!"
            "Of course, I do.":
                $ working = True
                $ score_yoichi += 1
                voice audio.keitaro_vsxy1_line3c
                k "O-Of course, I do!"

                voice audio.yoichi_vsxy1_line6b
                yi "Now that’s more like it~!"
            "I want to make you cum.":
                $ working = True
                $ score_yoichi += 2
                voice audio.keitaro_vsxy1_line3d1
                k "I-I do wanna touch it…"

                voice audio.keitaro_vsxy1_line3d2
                k "In fact, I want to make you come…"

                voice audio.yoichi_vsxy1_line6b
                yi "Now that’s more like it~!"
            "I can't do this!":
                $ working = True
                $ score_yoichi -= 1
                voice audio.keitaro_vsxy1_line3a
                k "I-I can’t do this…!"

                voice audio.yoichi_vsxy1_line6a
                yi "Of course, you can!"

        voice audio.yoichi_vsxy1_line7
        yi "Here, go ahead and grab a hold of it! I’ll teach you how to fap the right way!"
        k "{i}(I can feel the heat from Yoichi’s dick on my palm… My hand is already shaking, just wanting to grab it…){/i}"
        k "{i}(Maybe I really should-){/i}"

        voice audio.yoichi_vsxy1_line8
        yi "Come on! Are you gonna do it or what?! Don’t leave me hanging!"

        hide yoichi_1_2
        show yoichi_1_4 with dissolve
        voice audio.keitaro_vsxy1_line4
        k "A-Ah…!"
        k "{i}(Before I realized it, Yoichi had pulled my hand forward onto his dick… It was so warm and thick… It felt so different from my own…){/i}"
        k "{i}(I felt it pulsing against my palm… Yoichi was just as turned on as I was…){/i}"

        voice audio.yoichi_vsxy1_line9
        yi "There we go~ Now hold onto it as tight as you can, got that? I’m gonna move your arm the right way!"

        hide yoichi_1_3
        show yoichi_1_5 with dissolve
        voice audio.yoichi_vsxy1_line10
        yi "Oh yeahhh… Like that…"
        k "{i}(Yoichi started moving my arm, massaging his huge shaft fully…){/i}"
        k "{i}(When my hand reached his lower abdomen, I felt his fluffy bush rub against me… It was a little damp and sweaty from all we did today…){/i}"

        voice audio.yoichi_vsxy1_line11
        yi "I like it a little rougher like this, you know~ So, don’t loosen that grip, alright? "

        hide yoichi_1_4
        show yoichi_1_6 with dissolve
        voice audio.yoichi_vsxy1_line12
        yi "Make sure you rub the tip with your thum- Mmph! Yeah, it feels awesome when you touch right there!"

        voice audio.keitaro_vsxy1_line5
        k "R-Right…"
        k "{i}(I never thought I would do things like this with someone else… And to do it to Yoichi makes it that much more unbelievable…!){/i}"

        hide yoichi_1_5
        show yoichi_1_7 with dissolve
        voice audio.yoichi_vsxy1_line13
        yi "Hey! Don’t think about it too much~! You’re loosening your grip!"

        voice audio.keitaro_vsxy1_line6
        k "A-Ah! S-Sorry!"

        hide yoichi_1_6
        show yoichi_1_8 with dissolve
        k "{i}(I tried to follow Yoichi’s instructions as best as I could, tightening my grip until I heard a soft moan escape from his mouth…){/i}"

        voice audio.yoichi_vsxy1_line14
        yi "T-That’s it, Keitaro… Keep going… just like that…"
        k "{i}(Yoichi’s face had changed as well… His eyes looked a little dazed. He was definitely enjoying this…){/i}"

        hide yoichi_1_7
        show yoichi_1_9 with dissolve
        k "{i}(Suddenly, I felt a little bit of moisture on my hand and noticed Yoichi’s dick had started leaking…){/i}"

        voice audio.yoichi_vsxy1_line15
        yi "Doin’ good, Keitaro… Keep speeding up like that…"
        k "{i}(The little bit of liquid helped me to speed up my strokes, making each one smoother and faster than the last…){/i}"

        voice audio.yoichi_vsxy1_line16
        yi "Pull it as fast and as hard as you can… don’t stop…"

        hide yoichi_1_8
        show yoichi_1_10 with dissolve
        k "{i}(I did just like Yoichi said, moving my hand up and down his shaft as quickly as I could…){/i}"
        k "{i}(With each motion, Yoichi started to moan louder and louder, saying things I never expected to hear…){/i}"

        voice audio.yoichi_vsxy1_line17
        yi "Ahh…. Fuck yeahhh… That feels good…"
        k "{i}(My hand was totally drenched in his precum, with some of it dripping down along my arm, and coating all of Yoichi’s dick…){/i}"

        hide yoichi_1_9
        show yoichi_1_11 with dissolve
        voice audio.yoichi_vsxy1_line18
        yi "Haaaahhhh…. Shit…."
        k "{i}(I could feel Yoichi’s dick pulsing harder than before. His hips were making small thrusting movements… He was getting close…){/i}"

        hide yoichi_1_10
        show yoichi_1_12
        $ renpy.pause (0.75, hard=True)
        hide yoichi_1_11
        show yoichi_1_12_1
        voice audio.yoichi_vsxy1_line19
        yi "Ohhhh…!"

        voice audio.keitaro_vsxy1_line7
        k "W-Woah!"
        k "{i}(I couldn’t believe how much came out of him… He must’ve been really turned on…){/i}"

        hide yoichi_1_12
        show yoichi_1_13 with dissolve
        voice audio.yoichi_vsxy1_line20
        yi "*pant*"
        k "{i}(Yoichi breathed deeply as the last of his cum dripped out, coating my hand, his dick, and even our thighs…){/i}"
        k "{i}(I suddenly noticed that my own dick had started leaking in my pants from all the excitement, making the inside of my underwear sticky and wet…){/i}"

        hide yoichi_1_12_1
        show yoichi_1_14 with dissolve
        voice audio.yoichi_vsxy1_line21
        yi "And there you go! That’s how you fap!"

        voice audio.yoichi_vsxy1_line22
        yi "Can’t you tell how much better that felt, just from watching me?"

        hide yoichi_1_13
        show yoichi_1_15 with dissolve
        voice audio.keitaro_vsxy1_line8
        k "Y-You’re right… You did seem really into it…"

        voice audio.yoichi_vsxy1_line23
        yi "Heh! Hardly! I do it way better myself, after all!"

        voice audio.yoichi_vsxy1_line24
        yi "But you didn’t do too bad for your first try~"

        voice audio.yoichi_vsxy1_line25
        yi "Make sure you don’t forget any of this, got that?"
    elif persistent.animations == False:
        scene sx yoichi1_1 with fade
        voice audio.keitaro_vsxy1_line1
        k "Y-Yoichi! Y-Your…!"

        voice audio.yoichi_vsxy1_line1
        yi "I bet you’ve never seen one this big before, huh?! "
        k "{i}(Yoichi is completely exposed in front of me…! I can’t believe this is really happening!){/i}"
        k "{i}(And I couldn’t agree more with what he just said… after finally seeing it up close like this!){/i}"
        k "{i}(I was amazed on how evenly thick it was, from his tip all the way to the base of his shaft…){/i}"
        k "{i}(It’s way bigger than when I saw it as a bulge inside his underwear yesterday…){/i}"
        k "{i}(I should’ve expected no less from someone as muscular as Yoichi…){/i}"

        show sx yoichi1_2 with Dissolve(0.25)
        voice audio.yoichi_vsxy1_line2
        yi "Geez, you must’ve been really horny lately! But I totally get it!"

        voice audio.yoichi_vsxy1_line3
        yi "Eh, jacking off by yourself is fine, but it's way more fun when you have someone else to do it with, you know~"

        voice audio.keitaro_vsxy1_line2
        k "A-Ahh… Well…"

        voice audio.yoichi_vsxy1_line4
        yi "Plus, we both know how turned on you are from seeing my bod! Your dick’s been twitching in those shorts all day!"

        show sx yoichi1_3 with Dissolve(0.25)
        voice audio.yoichi_vsxy1_line5
        yi "You know you can do more than just stare~ Don’t you wanna touch it?"

        $ shuffle_menu()
        $ working = False
        menu:
            yi "You know you can do more than just stare~ Don’t you wanna touch it?{fast}"
            "Can I really?":
                $ working = True
                voice audio.keitaro_vsxy1_line3b
                k "Can I really…?"

                voice audio.yoichi_vsxy1_line6a
                yi "Of course, you can!"
            "Of course, I do.":
                $ working = True
                $ score_yoichi += 1
                voice audio.keitaro_vsxy1_line3c
                k "O-Of course, I do!"

                voice audio.yoichi_vsxy1_line6b
                yi "Now that’s more like it~!"
            "I want to make you cum.":
                $ working = True
                $ score_yoichi += 2
                voice audio.keitaro_vsxy1_line3d1
                k "I-I do wanna touch it…"

                voice audio.keitaro_vsxy1_line3d2
                k "In fact, I want to make you come…"

                voice audio.yoichi_vsxy1_line6b
                yi "Now that’s more like it~!"
            "I can't do this!":
                $ working = True
                $ score_yoichi -= 1
                voice audio.keitaro_vsxy1_line3a
                k "I-I can’t do this…!"

                voice audio.yoichi_vsxy1_line6a
                yi "Of course, you can!"

        voice audio.yoichi_vsxy1_line7
        yi "Here, go ahead and grab a hold of it! I’ll teach you how to fap the right way!"
        k "{i}(I can feel the heat from Yoichi’s dick on my palm… My hand is already shaking, just wanting to grab it…){/i}"
        k "{i}(Maybe I really should-){/i}"

        voice audio.yoichi_vsxy1_line8
        yi "Come on! Are you gonna do it or what?! Don’t leave me hanging!"

        show sx yoichi1_4 with Dissolve(0.25)
        voice audio.keitaro_vsxy1_line4
        k "A-Ah…!"
        k "{i}(Before I realized it, Yoichi had pulled my hand forward onto his dick… It was so warm and thick… It felt so different from my own…){/i}"
        k "{i}(I felt it pulsing against my palm… Yoichi was just as turned on as I was…){/i}"

        voice audio.yoichi_vsxy1_line9
        yi "There we go~ Now hold onto it as tight as you can, got that? I’m gonna move your arm the right way!"

        show sx yoichi1_5 with Dissolve(0.25)
        voice audio.yoichi_vsxy1_line10
        yi "Oh yeahhh… Like that…"
        k "{i}(Yoichi started moving my arm, massaging his huge shaft fully…){/i}"
        k "{i}(When my hand reached his lower abdomen, I felt his fluffy bush rub against me… It was a little damp and sweaty from all we did today…){/i}"

        voice audio.yoichi_vsxy1_line11
        yi "I like it a little rougher like this, you know~ So, don’t loosen that grip, alright? "

        show sx yoichi1_6 with Dissolve(0.25)
        voice audio.yoichi_vsxy1_line12
        yi "Make sure you rub the tip with your thum- Mmph! Yeah, it feels awesome when you touch right there!"

        voice audio.keitaro_vsxy1_line5
        k "R-Right…"
        k "{i}(I never thought I would do things like this with someone else… And to do it to Yoichi makes it that much more unbelievable…!){/i}"

        show sx yoichi1_7 with Dissolve(0.25)
        voice audio.yoichi_vsxy1_line13
        yi "Hey! Don’t think about it too much~! You’re loosening your grip!"

        voice audio.keitaro_vsxy1_line6
        k "A-Ah! S-Sorry!"

        show sx yoichi1_8 with Dissolve(0.25)
        k "{i}(I tried to follow Yoichi’s instructions as best as I could, tightening my grip until I heard a soft moan escape from his mouth…){/i}"

        voice audio.yoichi_vsxy1_line14
        yi "T-That’s it, Keitaro… Keep going… just like that…"
        k "{i}(Yoichi’s face had changed as well… His eyes looked a little dazed. He was definitely enjoying this…){/i}"

        show sx yoichi1_9 with Dissolve(0.25)
        k "{i}(Suddenly, I felt a little bit of moisture on my hand and noticed Yoichi’s dick had started leaking…){/i}"

        voice audio.yoichi_vsxy1_line15
        yi "Doin’ good, Keitaro… Keep speeding up like that…"
        k "{i}(The little bit of liquid helped me to speed up my strokes, making each one smoother and faster than the last…){/i}"

        voice audio.yoichi_vsxy1_line16
        yi "Pull it as fast and as hard as you can… don’t stop…"

        show sx yoichi1_10 with Dissolve(0.25)
        k "{i}(I did just like Yoichi said, moving my hand up and down his shaft as quickly as I could…){/i}"
        k "{i}(With each motion, Yoichi started to moan louder and louder, saying things I never expected to hear…){/i}"

        voice audio.yoichi_vsxy1_line17
        yi "Ahh…. Fuck yeahhh… That feels good…"
        k "{i}(My hand was totally drenched in his precum, with some of it dripping down along my arm, and coating all of Yoichi’s dick…){/i}"

        show sx yoichi1_11 with Dissolve(0.25)
        voice audio.yoichi_vsxy1_line18
        yi "Haaaahhhh…. Shit…."
        k "{i}(I could feel Yoichi’s dick pulsing harder than before. His hips were making small thrusting movements… He was getting close…){/i}"

        show sx yoichi1_12 with Dissolve(0.25)
        voice audio.yoichi_vsxy1_line19
        yi "Ohhhh…!"

        voice audio.keitaro_vsxy1_line7
        k "W-Woah!"
        k "{i}(I couldn’t believe how much came out of him… He must’ve been really turned on…){/i}"

        show sx yoichi1_13 with Dissolve(0.25)
        voice audio.yoichi_vsxy1_line20
        yi "*pant*"
        k "{i}(Yoichi breathed deeply as the last of his cum dripped out, coating my hand, his dick, and even our thighs…){/i}"
        k "{i}(I suddenly noticed that my own dick had started leaking in my pants from all the excitement, making the inside of my underwear sticky and wet…){/i}"

        show sx yoichi1_14 with Dissolve(0.25)
        voice audio.yoichi_vsxy1_line21
        yi "And there you go! That’s how you fap!"

        voice audio.yoichi_vsxy1_line22
        yi "Can’t you tell how much better that felt, just from watching me?"

        show sx yoichi1_15 with Dissolve(0.25)
        voice audio.keitaro_vsxy1_line8
        k "Y-You’re right… You did seem really into it…"

        voice audio.yoichi_vsxy1_line23
        yi "Heh! Hardly! I do it way better myself, after all!"

        voice audio.yoichi_vsxy1_line24
        yi "But you didn’t do too bad for your first try~"

        voice audio.yoichi_vsxy1_line25
        yi "Make sure you don’t forget any of this, got that?"

    jump day8_aftersx1y
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
