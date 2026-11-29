image hunter_1_1 = Movie(play="images/Animated CGs/hunter_1/Hunter_1_1.webm", channel='movie', loop=True, size=(1920, 1080))
image hunter_1_2 = Movie(play="images/Animated CGs/hunter_1/Hunter_1_2.webm", channel='movie', loop=True, size=(1920, 1080))
image hunter_1_3 = Movie(play="images/Animated CGs/hunter_1/Hunter_1_3.webm", channel='movie', loop=True, size=(1920, 1080))
image hunter_1_4 = Movie(play="images/Animated CGs/hunter_1/Hunter_1_4.webm", channel='movie', loop=True, size=(1920, 1080))
image hunter_1_5 = Movie(play="images/Animated CGs/hunter_1/Hunter_1_5.webm", channel='movie', loop=True, size=(1920, 1080))
image hunter_1_6 = Movie(play="images/Animated CGs/hunter_1/Hunter_1_6.webm", channel='movie', loop=True, size=(1920, 1080))
image hunter_1_7 = Movie(play="images/Animated CGs/hunter_1/Hunter_1_7.webm", channel='movie', loop=False, size=(1920, 1080))
image hunter_1_7_1 = Movie(play="images/Animated CGs/hunter_1/Hunter_1_7_idle.webm", channel='movie', loop=True, size=(1920, 1080))
image hunter_1_8 = Movie(play="images/Animated CGs/hunter_1/Hunter_1_8.webm", channel='movie', loop=True, size=(1920, 1080))

label day8_hunter_1:
    $ renpy.free_memory()
    $ persistent.sx_unlocked.append("Paja olímpica (Hunter)")
    $ persistent.sx_unlocked.append("Punheta no Festival Esportivo (Hunter)")
    $ persistent.sx_unlocked.append("Sportsfest Handjob (Hunter)")
    if persistent.animations == True:
        show hunter_1_1 with fade
        voice audio.keitaro_vsxu1_line1
        k "Hunter… You have such a cute body…."

        voice audio.hunter_vsxu1_line1
        hu "Mnn…"
        k "{i}(Hunter’s figure is so smooth and flawless… It really is perfect.){/i}"
        k "{i}(His dick is so warm in my hand… I can feel it pulsing…){/i}"
        k "{i}(He must be really into this too…!){/i}"

        voice audio.keitaro_vsxu1_line2
        k "I’ll make you feel really good, okay?"

        show hunter_1_2 with dissolve
        voice audio.hunter_vsxu1_line2
        hu "A-Ah! Keitaro!"
        k "{i}(Hunter’s entire body shivered the moment my tongue began to graze his nipple…){/i}"
        k "{i}(I could feel his dick twitching, anticipating every movement my tongue made off his chest….){/i}"

        hide hunter_1_1
        show hunter_1_3 with dissolve
        k "{i}(I started to move my hand back and forth, massaging his dick but being careful to not pull too hard on his foreskin…){/i}"

        voice audio.hunter_vsxu1_line3
        hu "Haa…. Haa…"
        k "{i}(Hunter's nipple hardened under my tongue as I continued to stroke his dick at a gentle pace...){/i}"

        hide hunter_1_2
        show hunter_1_4 with dissolve
        voice audio.hunter_vsxu1_line4
        hu "K-Keitaro.... It feels really.... w-weird..."
        k "{i}(I could feel the precum starting to leak out of his dick. His breathing was getting more ragged as well.){/i}"

        hide hunter_1_3
        show hunter_1_5 with dissolve
        k "{i}(With every stroke of my palm, his dick leaked more and more of those slick, translucent juices.){/i}"
        k "{i}(And feeling his nipple stiffen under and over my tongue, I knew he was getting closer...){/i}"

        voice audio.keitaro_vsxu1_line3
        k "Don’t hold back, Hunter…"

        hide hunter_1_4
        show hunter_1_6 with dissolve
        voice audio.keitaro_vsxu1_line4
        k "Mmhh!"
        k "{i}(As my lips fully wrapped around his nipple, I could feel Hunter’s body shudder with excitement.){/i}"

        voice audio.hunter_vsxu1_line5
        hu "K-Keitaro..! I’m gonna-"

        hide hunter_1_5
        show hunter_1_7
        $ renpy.pause(0.75, hard=True)
        hide hunter_1_6
        show hunter_1_7_1
        voice audio.hunter_vsxu1_line6
        hu "Haa… ahhh…!"
        k "{i}(My hand could feel his whole body quiver as he came onto me, his hot, white load spilling all over my arm…){/i}"


        hide hunter_1_7
        show hunter_1_8 with dissolve
        voice audio.hunter_vsxu1_line7
        hu "Haahhh…"
        k "{i}(Hunter's shallow breathing returned to normal as I slowly tugged my hand down his shaft, letting the last of his juices drip onto my palm.){/i}"
    elif persistent.animations == False:
        scene sx hunter1_1 with fade
        voice audio.keitaro_vsxu1_line1
        k "Hunter… You have such a cute body…."

        voice audio.hunter_vsxu1_line1
        hu "Mnn…"
        k "{i}(Hunter’s figure is so smooth and flawless… It really is perfect.){/i}"
        k "{i}(His dick is so warm in my hand… I can feel it pulsing…){/i}"
        k "{i}(He must be really into this too…!){/i}"

        voice audio.keitaro_vsxu1_line2
        k "I’ll make you feel really good, okay?"

        show sx hunter1_2 with Dissolve(0.25)
        voice audio.hunter_vsxu1_line2
        hu "A-Ah! Keitaro!"
        k "{i}(Hunter’s entire body shivered the moment my tongue began to graze his nipple…){/i}"
        k "{i}(I could feel his dick twitching, anticipating every movement my tongue made off his chest….){/i}"

        show sx hunter1_3 with Dissolve(0.25)
        k "{i}(I started to move my hand back and forth, massaging his dick but being careful to not pull too hard on his foreskin…){/i}"

        voice audio.hunter_vsxu1_line3
        hu "Haa…. Haa…"
        k "{i}(Hunter's nipple hardened under my tongue as I continued to stroke his dick at a gentle pace...){/i}"

        show sx hunter1_4 with Dissolve(0.25)
        voice audio.hunter_vsxu1_line4
        hu "K-Keitaro.... It feels really.... w-weird..."
        k "{i}(I could feel the precum starting to leak out of his dick. His breathing was getting more ragged as well.){/i}"

        show sx hunter1_5 with Dissolve(0.25)
        k "{i}(With every stroke of my palm, his dick leaked more and more of those slick, translucent juices.){/i}"
        k "{i}(And feeling his nipple stiffen under and over my tongue, I knew he was getting closer...){/i}"

        voice audio.keitaro_vsxu1_line3
        k "Don’t hold back, Hunter…"

        show sx hunter1_6 with Dissolve(0.25)
        voice audio.keitaro_vsxu1_line4
        k "Mmhh!"
        k "{i}(As my lips fully wrapped around his nipple, I could feel Hunter’s body shudder with excitement.){/i}"

        voice audio.hunter_vsxu1_line5
        hu "K-Keitaro..! I’m gonna-"

        show sx hunter1_7 with Dissolve(0.25)
        voice audio.hunter_vsxu1_line6
        hu "Haa… ahhh…!"
        k "{i}(My hand could feel his whole body quiver as he came onto me, his hot, white load spilling all over my arm…){/i}"

        show sx hunter1_8 with Dissolve(0.25)
        voice audio.hunter_vsxu1_line7
        hu "Haahhh…"
        k "{i}(Hunter's shallow breathing returned to normal as I slowly tugged my hand down his shaft, letting the last of his juices drip onto my palm.){/i}"

    jump day8_afterhunter1
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
