image taiga_1_1 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_1.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_2 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_2.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_3 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_3.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_4 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_4.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_5 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_5.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_6 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_6.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_7 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_7.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_8 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_8.webm", channel='movie', loop=False, size=(1920, 1080))
image taiga_1_8_1 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_8_idle.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_9 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_9.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_10 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_10.webm", channel='movie', loop=False, size=(1920, 1080))
image taiga_1_10_1 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_10_idle.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_11 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_11.webm", channel='movie', loop=True, size=(1920, 1080))
image taiga_1_12 = Movie(play="images/Animated CGs/taiga_1/Taiga_1_12.webm", channel='movie', loop=True, size=(1920, 1080))

label day16_taiga_1:
    $ renpy.free_memory()
    $ persistent.sx_unlocked.append("Paja de Taiga")
    $ persistent.sx_unlocked.append("Punheta do Taiga")
    $ persistent.sx_unlocked.append("Taiga's Fap")
    if persistent.animations == True:
        show taiga_1_1 with fade
        voice audio.taiga_vsxt1_line1
        t "*huff* *huff*"

        voice audio.taiga_vsxt1_line2
        t "That was close…"
        k "{i}(What’s Taiga doing back there…?){/i}"

        show taiga_1_2 with dissolve
        voice audio.taiga_vsxt1_line3
        t "Tch… This is so annoying…"

        voice audio.taiga_vsxt1_line4
        t "Why do I have this stupid boner out of nowhere?!"
        k "...!"

        voice audio.taiga_vsxt1_line5
        t "Good thing nobody’s awake yet… This wouldn’t have been a problem if we were back at camp… "

        voice audio.taiga_vsxt1_line6
        t "I'll look like a fucking idiot if I'm stuck with this…"
        k "{i}(Wait… Is he gonna-){/i}"

        hide taiga_1_1
        show taiga_1_3 with dissolve
        voice audio.taiga_vsxt1_line7
        t "Haa…."
        k "{i}(Wah…! Taiga really stripped!){/i}"
        k "{i}(I can’t believe I get another chance to see his dick like this…){/i}"

        $ shuffle_menu()
        $ working = False
        menu:
            k "{i}(I can’t believe I get another chance to see his dick like this…){/i}{fast}"
            "Yummy...":
                $ working = True
                $ score_taigabot +=1
                k "{i}(It looks so… yummy.){/i}"
            "He looks so sexy...":
                $ working = True
                $ score_taigatop +=1
                k "{i}(Seeing him exposed like this… He looks really sexy…){/i}"
            "I wonder what it feels like...":
                $ working = True
                $ score_taigabot += 2
                k "{i}(His dick is standing straight up and twitching… I wonder what it feels like…){/i}"
            "I want to see him cum...":
                $ working = True
                $ score_taigatop += 2
                k "{i}(He looks like he’s about to explode… I want to see him cum…){/i}"

        k "{i}(Gah! Why am I thinking like this again?!){/i}"

        voice audio.taiga_vsxt1_line8
        t "This is all ‘your’ fault…!"

        voice audio.taiga_vsxt1_line9
        t "Why the hell were you so close to me last night?!"
        k "{i}(Huh? Is he talking about me…?){/i}"

        voice audio.taiga_vsxt1_line10
        t "And your stupid boner was right up against me... ugh!"
        k "{i}(Ack! He did notice! I'm screwed!){/i}"

        hide taiga_1_2
        show taiga_1_4 with dissolve
        voice audio.taiga_vsxt1_line11
        t "Shit… This thing just won’t go down… "

        voice audio.taiga_vsxt1_line12
        t "Better finish this quickly before someone else sees me here…"
        k "{i}(Oh no, I can’t let him catch me…!){/i}"

        hide taiga_1_3
        show taiga_1_5 with dissolve
        voice audio.taiga_vsxt1_line13
        t "Hahhh…"
        k "{i}(Wah! He’s really doing it…!){/i}"
        k "{i}(Who knows how mad he’ll be if he finds out I’m watching…){/i}"
        k "{i}(Should I really be spying on him like this..?!){/i}"

        voice audio.taiga_vsxt1_line14
        t "Ahh… Hah…."
        k "{i}(But… I can’t resist it…){/i}"
        k "{i}(Seeing Taiga touching himself like this is just so…. sexy.){/i}"

        hide taiga_1_4
        show taiga_1_6 with dissolve
        voice audio.taiga_vsxt1_line15
        t "Grrrhh…"
        k "{i}(He’s really going at it… I can see his arm moving faster…){/i}"

        voice audio.taiga_vsxt1_line16
        t "Rrghh… Grrh…"
        k "{i}(His moans are getting louder too… I can clearly hear him even from this far away…){/i}"
        k "{i}(He’s feeling so good he doesn’t even notice….){/i}"

        hide taiga_1_5
        show taiga_1_7 with dissolve
        voice audio.taiga_vsxt1_line17
        t "H-Hahhh… Fuck…."
        k "{i}(H-He’s leaking… He must be close…!){/i}"

        voice audio.taiga_vsxt1_line18
        t "Aaahhh… K-Keitaro… "
        k "{i}(Did he just call my name…?!){/i}"

        hide taiga_1_6
        show taiga_1_8
        $ renpy.pause(0.75, hard=True)
        hide taiga_1_7
        show taiga_1_8_1
        voice audio.taiga_vsxt1_line19
        t "Ooohhh…!"

        voice audio.taiga_vsxt1_line20
        t "Hah! Ahh…!"
        k "{i}(Wah… Taiga’s so hot…){/i}"

        hide taiga_1_8
        show taiga_1_9 with dissolve
        voice audio.taiga_vsxt1_line21
        t "Arghh… Hah…!"
        k "{i}(What? He’s still going…?!){/i}"

        hide taiga_1_8_1
        show taiga_1_10
        $ renpy.pause(0.5, hard=True)
        hide taiga_1_9
        show taiga_1_10_1
        voice audio.taiga_vsxt1_line22
        t "GRAH…!!"
        k "{i}(Wow, there’s still so much!){/i}"

        hide taiga_1_10
        show taiga_1_11 with dissolve
        voice audio.taiga_vsxt1_line23
        t "Haaa… Hah…"
        k "{i}(Taiga’s coated in his juices… He must have been really turned on…){/i}"

        hide taiga_1_10_1
        show taiga_1_12 with dissolve
        voice audio.taiga_vsxt1_line24
        t "Hhh… Shit…"

        voice audio.taiga_vsxt1_line25
        t "You idiot… Look what you made me do…"

        voice audio.taiga_vsxt1_line26
        t "This is a fucking mess…"

    if persistent.animations == False:
        show sx taiga1_1 with dissolve
        voice audio.taiga_vsxt1_line1
        t "*huff* *huff*"

        voice audio.taiga_vsxt1_line2
        t "That was close…"
        k "{i}(What’s Taiga doing back there…?){/i}"

        show sx taiga1_2 with dissolve
        voice audio.taiga_vsxt1_line3
        t "Tch… This is so annoying…"

        voice audio.taiga_vsxt1_line4
        t "Why do I have this stupid boner out of nowhere?!"
        k "...!"

        voice audio.taiga_vsxt1_line5
        t "Good thing nobody’s awake yet… This wouldn’t have been a problem if we were back at camp… "

        voice audio.taiga_vsxt1_line6
        t "I'll look like a fucking idiot if I'm stuck with this…"
        k "{i}(Wait… Is he gonna-){/i}"

        show sx taiga1_3 with dissolve
        voice audio.taiga_vsxt1_line7
        t "Haa…."
        k "{i}(Wah…! Taiga really stripped!){/i}"
        k "{i}(I can’t believe I get another chance to see his dick like this…){/i}"

        $ shuffle_menu()
        $ working = False
        menu:
            k "{i}(I can’t believe I get another chance to see his dick like this…){/i}{fast}"
            "Yummy...":
                $ working = True
                $ score_taigabot +=1
                k "{i}(It looks so… yummy.){/i}"
            "He looks so sexy...":
                $ working = True
                $ score_taigatop +=1
                k "{i}(Seeing him exposed like this… He looks really sexy…){/i}"
            "I wonder what it feels like...":
                $ working = True
                $ score_taigabot += 2
                k "{i}(His dick is standing straight up and twitching… I wonder what it feels like…){/i}"
            "I want to see him cum...":
                $ working = True
                $ score_taigatop += 2
                k "{i}(He looks like he’s about to explode… I want to see him cum…){/i}"

        k "{i}(Gah! Why am I thinking like this again?! ){/i}"

        voice audio.taiga_vsxt1_line8
        t "This is all ‘your’ fault…!"

        voice audio.taiga_vsxt1_line9
        t "Why the hell were you so close to me last night?!"
        k "{i}(Huh? Is he talking about me…?){/i}"

        voice audio.taiga_vsxt1_line10
        t "And your stupid boner was right up against me... ugh!"
        k "{i}(Ack! He did notice! I'm screwed!){/i}"

        show sx taiga1_4 with dissolve
        voice audio.taiga_vsxt1_line11
        t "Shit… This thing just won’t go down… "

        voice audio.taiga_vsxt1_line12
        t "Better finish this quickly before someone else sees me here…"
        k "{i}(Oh no, I can’t let him catch me…!){/i}"

        show sx taiga1_5 with dissolve
        voice audio.taiga_vsxt1_line13
        t "Hahhh…"
        k "{i}(Wah! He’s really doing it…!){/i}"
        k "{i}(Who knows how mad he’ll be if he finds out I’m watching…){/i}"
        k "{i}(Should I really be spying on him like this..?!){/i}"

        voice audio.taiga_vsxt1_line14
        t "Ahh… Hah…."
        k "{i}(But… I can’t resist it…){/i}"
        k "{i}(Seeing Taiga touching himself like this is just so…. sexy.){/i}"

        show sx taiga1_6 with dissolve
        voice audio.taiga_vsxt1_line15
        t "Grrrhh…"
        k "{i}(He’s really going at it… I can see his arm moving faster…){/i}"

        voice audio.taiga_vsxt1_line16
        t "Rrghh… Grrh…"
        k "{i}(His moans are getting louder too… I can clearly hear him even from this far away…){/i}"
        k "{i}(He’s feeling so good he doesn’t even notice….){/i}"

        show sx taiga1_7 with dissolve
        voice audio.taiga_vsxt1_line17
        t "H-Hahhh… Fuck…."
        k "{i}(H-He’s leaking… He must be close…!){/i}"
        voice audio.taiga_vsxt1_line18
        t "Aaahhh… K-Keitaro… "
        k "{i}(Did he just call my name…?!){/i}"

        show sx taiga1_8 with dissolve
        voice audio.taiga_vsxt1_line19
        t "Ooohhh…!"

        show sx taiga1_9 with dissolve
        voice audio.taiga_vsxt1_line20
        t "Hah! Ahh…!"
        k "{i}(Wah… Taiga’s so hot…){/i}"

        show sx taiga1_10 with dissolve
        voice audio.taiga_vsxt1_line21
        t "Arghh… Hah…!"
        k "{i}(What? He’s still going…?!){/i}"

        show sx taiga1_11 with dissolve
        voice audio.taiga_vsxt1_line22
        t "GRAH…!!"
        k "{i}(Wow, there’s still so much!){/i}"

        show sx taiga1_12 with dissolve
        voice audio.taiga_vsxt1_line23
        t "Haaa… Hah…"
        k "{i}(Taiga’s coated in his juices… He must have been really turned on…){/i}"

        show sx taiga1_13 with dissolve
        voice audio.taiga_vsxt1_line24
        t "Hhh… Shit…"

        voice audio.taiga_vsxt1_line25
        t "You idiot… Look what you made me do…"

        voice audio.taiga_vsxt1_line26
        t "This is a fucking mess…"

    jump day16_taiga_afterfap
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
