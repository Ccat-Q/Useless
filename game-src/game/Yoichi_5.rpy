image yoichi_5_1 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_1.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_2 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_2.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_3 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_3.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_3_1 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_3_idle.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_4 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_4.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_5 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_5.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_6 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_6.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_7 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_7.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_8 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_8.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_9 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_9.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_10 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_10.webm", channel='movie', size=(1920,1080), loop=False)
image yoichi_5_10_1 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_10_idle.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_11 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_11.webm", channel='movie', size=(1920,1080), loop=False)
image yoichi_5_11_1 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_11_idle.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_12 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_12.webm", channel='movie', size=(1920,1080), loop=True)
image yoichi_5_13 = Movie(play="images/Animated CGs/yoichi_5/Yoichi_5_13.webm", channel='movie', size=(1920,1080), loop=True)

label day17_yoichi_5:
    $ renpy.free_memory()
    $ persistent.sx_unlocked.append("Sexo en la cueva (Yoichi)")
    $ persistent.sx_unlocked.append("Sexo na Caverna (Yoichi)")
    $ persistent.sx_unlocked.append("Cave Sex (Yoichi)")
    if persistent.animations == True:
        show yoichi_5_1 with fade
        voice audio.keitaro_vsxy5_line1
        k "Yoichi...! What are you doing?!"

        voice audio.yoichi_vsxy5_line1
        yi "What does it look like…? I’m gonna fuck you like crazy..."

        show yoichi_5_2 with dissolve
        voice audio.yoichi_vsxy5_line2
        yi "Now stay still and let me do my thing..."

        voice audio.keitaro_vsxy5_line2
        k "W-Wait, Yoichi! W-We just finished, so let’s-"

        hide yoichi_5_1
        show yoichi_5_3
        $ renpy.pause(0.75, hard=True)
        hide yoichi_5_2
        show yoichi_5_3_1
        voice audio.yoichi_vsxy5_line3
        yi "Nghh…"

        voice audio.keitaro_vsxy5_line3
        k "Erghhh!!!"
        k "{i}(With one push, Yoichi put himself all the way inside of me…){/i}"
        if sx_yoichi4 == True:
            hide yoichi_5_3
            show yoichi_5_4 with dissolve
            voice audio.keitaro_vsxy5_line4a
            k "Haaa…!!"
            k "{i}(I clutched tightly onto Yoichi while my whole body trembled…){/i}"
            k "{i}(Somehow, it didn’t quite hurt as bad this time, though…){/i}"
            k "{i}(Instead, it felt much warmer and slipperier inside…){/i}"
        else:
            hide yoichi_5_3
            show yoichi_5_4 with dissolve
            voice audio.keitaro_vsxy5_line4b
            k "Aaahh!!!"
            k "{i}(I clutched tightly onto Yoichi while my whole body trembled…){/i}"
            k "{i}(His dick going in so suddenly hurt more than I expected… I’m not sure how I could continue taking him in like this.){/i}"

        voice audio.yoichi_vsxy5_line4
        yi "Hahhhhh… You’re so freaking tight, Keitaro…"

        voice audio.yoichi_vsxy5_line5
        yi "It feels so god damn good in here… "

        voice audio.yoichi_vsxy5_line6
        yi "You better relax, 'cause I’m about to really get going~"

        hide yoichi_5_3_1
        show yoichi_5_5 with dissolve
        if sx_yoichi4 == True:
            voice audio.yoichi_vsxy5_line7a1
            yi "Kkhh!!!"

            voice audio.keitaro_vsxy5_line5a
            k "Ahh, Yoichi…! It feels so good…"
            k "{i}(Yoichi’s dick pressed right against the same spot as last time, making me hard again from the pleasure.){/i}"
            k "{i}(I gripped onto him tighter, trying to keep myself together…){/i}"
        else:
            voice audio.yoichi_vsxy5_line7b1
            yi "Kkhh!!!"

            voice audio.keitaro_vsxy5_line5b
            k "Y-Yoichi…! S-Slow down..!!"
            k "{i}(Yoichi continued to thrust inside of me, but even if I was protesting, I felt my dick harden from all his humping.){/i}"
            k "{i}(I gripped onto him tighter, trying to keep myself together…){/i}"

        hide yoichi_5_4
        show yoichi_5_6 with dissolve
        if sx_yoichi4 == True:
            voice audio.yoichi_vsxy5_line7a2
            yi "Haahh!! Haahh!!"
            k "{i}(I could tell that Yoichi was completely lost in the feeling, like a wild animal in heat…){/i}"
            k "{i}(He needed his release, and I knew that he would keep going until we both came…){/i}"
        else:
            voice audio.yoichi_vsxy5_line7b2
            yi "Haahh!! Haahh!!"
            k "{i}(I could tell that Yoichi was completely lost in the feeling, like a wild animal in heat…){/i}"
            k "{i}(He needed his release, and I knew that he would keep going until we both came…){/i}"

        hide yoichi_5_5
        show yoichi_5_7 with dissolve
        voice audio.yoichi_vsxy5_line8
        yi "Nnngh…. Hhhhnnn…"
        k "{i}(Suddenly, something seemed to change in Yoichi’s thrusts… I wasn’t sure, but it seemed like he slowed down…){/i}"
        k "{i}(Yoichi seemed to be pushing with a lot more care, and I could feel him aiming more for my pleasure spots…){/i}"
        k "{i}(I felt myself weakening, as I fully gave into Yoichi’s now rhythmic humping…){/i}"

        hide yoichi_5_6
        show yoichi_5_8 with dissolve
        voice audio.yoichi_vsxy5_line9
        yi "Aaahh…."

        voice audio.keitaro_vsxy5_line6
        k "Haa!!"
        k "{i}(Yoichi’s tongue suddenly started to caress my ear, tickling it… Somehow, it added to the pleasure of his thrusts…){/i}"

        voice audio.yoichi_vsxy5_line10
        yi "K-Keitaro…"
        k "{i}(I could feel him beginning to leak inside of me, while my dick had started to drip precum as well…){/i}"

        hide yoichi_5_7
        show yoichi_5_9 with dissolve
        voice audio.yoichi_vsxy5_line11
        yi "*keeps licking*"
        k "{i}(I glanced back at Yoichi, and could see him still licking my ear… The look on his face was different, though…){/i}"
        k "{i}(It had more passion to it, and matched his strokes… He hugged me tighter, and I felt a sudden pressure in my dick about to release…){/i}"
        voice audio.keitaro_vsxy5_line7
        k "Y-Yoichi… I-I’m coming…!"

        hide yoichi_5_8
        show yoichi_5_10
        $ renpy.pause(0.8, hard=True)
        hide yoichi_5_9
        show yoichi_5_10_1
        voice audio.yoichi_vsxy5_line12
        yi "Krghh!!!"

        voice audio.keitaro_vsxy5_line8
        k "Aaahh!!"

        hide yoichi_5_10
        show yoichi_5_11
        $ renpy.pause(0.8, hard=True)
        hide yoichi_5_10_1
        show yoichi_5_11_1
        voice audio.yoichi_vsxy5_line13
        yi "Gaaah…!"

        voice audio.keitaro_vsxy5_line9
        k "Hahhh…"

        hide yoichi_5_11
        show yoichi_5_12 with dissolve
        voice audio.keitaro_vsxy5_line10
        k "Nghh… Yoichi…"
        k "{i}(After we both finished, I could feel Yoichi’s grip loosening, and I slid my arms down to keep my balance…){/i}"
        k "{i}(After coming twice, my dick had softened, and was now resting on Yoichi’s still-pulsing cock…){/i}"

        hide yoichi_5_11_1
        show yoichi_5_13 with dissolve
        voice audio.yoichi_vsxy5_line14
        yi "Hahh… Hahhh…"

        voice audio.keitaro_vsxy5_line11
        k "Yoichi…"


        yi "S-Shut it, Keitaro… "
    elif persistent.animations == False:
        scene sx yoichi5a_1 with fade
        voice audio.keitaro_vsxy5_line1
        k "Yoichi...! What are you doing?!"

        voice audio.yoichi_vsxy5_line1
        yi "What does it look like…? I’m gonna fuck you like crazy..."

        show sx yoichi5a_2 with Dissolve(0.25)
        voice audio.yoichi_vsxy5_line2
        yi "Now stay still and let me do my thing..."

        voice audio.keitaro_vsxy5_line2
        k "W-Wait, Yoichi! W-We just finished, so let’s-"

        show sx yoichi5a_3 with Dissolve(0.25)
        voice audio.yoichi_vsxy5_line3
        yi "Nghh…"

        voice audio.keitaro_vsxy5_line3
        k "Erghhh!!!"
        k "{i}(With one push, Yoichi put himself all the way inside of me…){/i}"
        if sx_yoichi4 == True:
            show sx yoichi5a_4 with Dissolve(0.25)
            voice audio.keitaro_vsxy5_line4a
            k "Haaa…!!"
            k "{i}(I clutched tightly onto Yoichi while my whole body trembled…){/i}"
            k "{i}(Somehow, it didn’t quite hurt as bad this time, though…){/i}"
            k "{i}(Instead, it felt much warmer and slipperier inside…){/i}"
        else:
            show sx yoichi5a_4 with Dissolve(0.25)
            voice audio.keitaro_vsxy5_line4b
            k "Aaahh!!!"
            k "{i}(I clutched tightly onto Yoichi while my whole body trembled…){/i}"
            k "{i}(His dick going in so suddenly hurt more than I expected… I’m not sure how I could continue taking him in like this.){/i}"

        voice audio.yoichi_vsxy5_line4
        yi "Hahhhhh… You’re so freaking tight, Keitaro…"

        voice audio.yoichi_vsxy5_line5
        yi "It feels so god damn good in here… "

        voice audio.yoichi_vsxy5_line6
        yi "You better relax, 'cause I’m about to really get going~"

        show sx yoichi5a_5 with Dissolve(0.25)
        if sx_yoichi4 == True:
            voice audio.yoichi_vsxy5_line7a1
            yi "Kkhh!!!"

            voice audio.keitaro_vsxy5_line5a
            k "Ahh, Yoichi…! It feels so good…"
            k "{i}(Yoichi’s dick pressed right against the same spot as last time, making me hard again from the pleasure.){/i}"
            k "{i}(I gripped onto him tighter, trying to keep myself together…){/i}"
        else:
            voice audio.yoichi_vsxy5_line7b1
            yi "Kkhh!!!"

            voice audio.keitaro_vsxy5_line5b
            k "Y-Yoichi…! S-Slow down..!!"
            k "{i}(Yoichi continued to thrust inside of me, but even if I was protesting, I felt my dick harden from all his humping.){/i}"
            k "{i}(I gripped onto him tighter, trying to keep myself together…){/i}"

        show sx yoichi5a_6 with Dissolve(0.25)
        if sx_yoichi4 == True:
            voice audio.yoichi_vsxy5_line7a2
            yi "Haahh!! Haahh!!"
            k "{i}(I could tell that Yoichi was completely lost in the feeling, like a wild animal in heat…){/i}"
            k "{i}(He needed his release, and I knew that he would keep going until we both came…){/i}"
        else:
            voice audio.yoichi_vsxy5_line7b2
            yi "Haahh!! Haahh!!"
            k "{i}(I could tell that Yoichi was completely lost in the feeling, like a wild animal in heat…){/i}"
            k "{i}(He needed his release, and I knew that he would keep going until we both came…){/i}"

        show sx yoichi5a_7 with Dissolve(0.25)
        voice audio.yoichi_vsxy5_line8
        yi "Nnngh…. Hhhhnnn…"
        k "{i}(Suddenly, something seemed to change in Yoichi’s thrusts… I wasn’t sure, but it seemed like he slowed down…){/i}"
        k "{i}(Yoichi seemed to be pushing with a lot more care, and I could feel him aiming more for my pleasure spots…){/i}"
        k "{i}(I felt myself weakening, as I fully gave into Yoichi’s now rhythmic humping…){/i}"

        show sx yoichi5a_8 with Dissolve(0.25)
        voice audio.yoichi_vsxy5_line9
        yi "Aaahh…."

        voice audio.keitaro_vsxy5_line6
        k "Haa!!"
        k "{i}(Yoichi’s tongue suddenly started to caress my ear, tickling it… Somehow, it added to the pleasure of his thrusts…){/i}"

        voice audio.yoichi_vsxy5_line10
        yi "K-Keitaro…"
        k "{i}(I could feel him beginning to leak inside of me, while my dick had started to drip precum as well…){/i}"

        show sx yoichi5a_9 with Dissolve(0.25)
        voice audio.yoichi_vsxy5_line11
        yi "*keeps licking*"
        k "{i}(I glanced back at Yoichi, and could see him still licking my ear… The look on his face was different, though…){/i}"
        k "{i}(It had more passion to it, and matched his strokes… He hugged me tighter, and I felt a sudden pressure in my dick about to release…){/i}"
        voice audio.keitaro_vsxy5_line7
        k "Y-Yoichi… I-I’m coming…!"

        show sx yoichi5a_10 with Dissolve(0.25)
        voice audio.yoichi_vsxy5_line12
        yi "Krghh!!!"

        voice audio.keitaro_vsxy5_line8
        k "Aaahh!!"

        show sx yoichi5a_11 with Dissolve(0.25)
        voice audio.yoichi_vsxy5_line13
        yi "Gaaah…!"

        voice audio.keitaro_vsxy5_line9
        k "Hahhh…"

        show sx yoichi5a_12 with Dissolve(0.25)
        voice audio.keitaro_vsxy5_line10
        k "Nghh… Yoichi…"
        k "{i}(After we both finished, I could feel Yoichi’s grip loosening, and I slid my arms down to keep my balance…){/i}"
        k "{i}(After coming twice, my dick had softened, and was now resting on Yoichi’s still-pulsing cock…){/i}"

        show sx yoichi5a_13 with Dissolve(0.25)
        voice audio.yoichi_vsxy5_line14
        yi "Hahh… Hahhh…"

        voice audio.keitaro_vsxy5_line11
        k "Yoichi…"


        yi "S-Shut it, Keitaro… "

    jump day17_aftersxyoichi

    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
