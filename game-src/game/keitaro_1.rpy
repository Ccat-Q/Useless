image keitaro_1_1 = Movie(play="images/Animated CGs/keitaro_1/Keitaro_1_1.webm", channel='movie', size=(1920,1080), loop=True)
image keitaro_1_2 = Movie(play="images/Animated CGs/keitaro_1/Keitaro_1_2.webm", channel='movie', size=(1920,1080), loop=True)
image keitaro_1_3 = Movie(play="images/Animated CGs/keitaro_1/Keitaro_1_3.webm", channel='movie', size=(1920,1080), loop=True)
image keitaro_1_4 = Movie(play="images/Animated CGs/keitaro_1/Keitaro_1_4.webm", channel='movie', size=(1920,1080), loop=True)
image keitaro_1_5 = Movie(play="images/Animated CGs/keitaro_1/Keitaro_1_5.webm", channel='movie', size=(1920,1080), loop=True)
image keitaro_1_6 = Movie(play="images/Animated CGs/keitaro_1/Keitaro_1_6.webm", channel='movie', size=(1920,1080), loop=True)
image keitaro_1_7 = Movie(play="images/Animated CGs/keitaro_1/Keitaro_1_7.webm", channel='movie', size=(1920,1080), loop=False)
image keitaro_1_7_1 = Movie(play="images/Animated CGs/keitaro_1/Keitaro_1_7_idle.webm", channel='movie', size=(1920,1080), loop=True)
image keitaro_1_8 = Movie(play="images/Animated CGs/keitaro_1/Keitaro_1_8.webm", channel='movie', size=(1920,1080), loop=True)

label Keitarou_1:
    $ renpy.free_memory()
    $ persistent.sx_unlocked.append("Paja en la ducha")
    $ persistent.sx_unlocked.append("Punheta no Chuveiro")
    $ persistent.sx_unlocked.append("Shower Fap")
    if persistent.animations == True:
        show keitaro_1_2 with fade
        voice audio.keitaro_vs15_line1
        k "This is bad! really bad!"
        voice audio.keitaro_vs15_line2
        k "I can't go out there with this sticking out!"
        voice audio.keitaro_vs15_line3
        k "How can they talk to each other like that without feeling weird like this..!"
        voice audio.keitaro_vs15_line4
        k "Not only that! Everyone's completely naked too!"
        voice audio.keitaro_vs15_line5
        k "I'm just a regular person! How can I handle all of that..?"
        voice audio.keitaro_vs15_line6
        k "I should finish this quickly before they notice anything..."

        show keitaro_1_3 with dissolve
        voice audio.keitaro_vs15_line7
        k "Hnn!"

        hide keitaro_1_2
        show keitaro_1_4 with dissolve
        voice audio.keitaro_vs15_line8
        k "Mnn..."

        hide keitaro_1_3
        show keitaro_1_5 with dissolve
        voice audio.keitaro_vs15_line9
        k "Nghhh..!"

        hide keitaro_1_4
        show keitaro_1_6 with dissolve
        voice audio.keitaro_vs15_line10
        k "A-Almost there..!"

        hide keitaro_1_5
        show keitaro_1_7
        $ renpy.pause (0.8, hard=True)
        hide keitaro_1_6
        show keitaro_1_7_1
        voice audio.keitaro_vs15_line11
        k "Ahh!"

        hide keitaro_1_7
        show keitaro_1_8 with dissolve
        voice audio.keitaro_vs15_line12
        k "Hah..."
        voice audio.keitaro_vs15_line13
        k "This is really embarrassing... doing this in a place like this!"
        voice audio.keitaro_vs15_line14
        k "I better clean up before they-"
        voice audio.hiro_vs15_line1
        hi "Keitaro, are you done yet? You’re really taking your time in there."
        voice audio.hiro_vs15_line2
        hi "Just follow us to the mess hall after you're done there, okay?"
        voice audio.keitaro_vs15_line15
        k "Y-Yes, I'll catch up!"
    elif persistent.animations == False:
        scene sx keitaro1_2 with fade
        voice audio.keitaro_vs15_line1
        k "This is bad! really bad!"
        voice audio.keitaro_vs15_line2
        k "I can't go out there with this sticking out!"
        voice audio.keitaro_vs15_line3
        k "How can they talk to each other like that without feeling weird like this..!"
        voice audio.keitaro_vs15_line4
        k "Not only that! Everyone's completely naked too!"
        voice audio.keitaro_vs15_line5
        k "I'm just a regular person! How can I handle all of that..?"
        voice audio.keitaro_vs15_line6
        k "I should finish this quickly before they notice anything..."

        show sx keitaro1_3 with Dissolve(0.25)
        voice audio.keitaro_vs15_line7
        k "Hnn!"

        show sx keitaro1_4 with Dissolve(0.25)
        voice audio.keitaro_vs15_line8
        k "Mnn..."

        show sx keitaro1_5 with Dissolve(0.25)
        voice audio.keitaro_vs15_line9
        k "Nghhh..!"

        show sx keitaro1_6 with Dissolve(0.25)
        voice audio.keitaro_vs15_line10
        k "A-Almost there..!"

        show sx keitaro1_7 with Dissolve(0.25)
        voice audio.keitaro_vs15_line11
        k "Ahh!"

        show sx keitaro1_8 with Dissolve(0.25)
        voice audio.keitaro_vs15_line12
        k "Hah..."
        voice audio.keitaro_vs15_line13
        k "This is really embarrassing... doing this in a place like this!"
        voice audio.keitaro_vs15_line14
        k "I better clean up before they-"
        voice audio.hiro_vs15_line1
        hi "Keitaro, are you done yet? You’re really taking your time in there."
        voice audio.hiro_vs15_line2
        hi "Just follow us to the mess hall after you're done there, okay?"
        voice audio.keitaro_vs15_line15
        k "Y-Yes, I'll catch up!"

    jump After_Shower
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
