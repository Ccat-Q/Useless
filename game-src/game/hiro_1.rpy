image hiro_1_1 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_1.webm", channel='movie', loop=True, size=(1920, 1080))
image hiro_1_2 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_2.webm", channel='movie', loop=True, size=(1920, 1080))
image hiro_1_3 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_3.webm", channel='movie', loop=True, size=(1920, 1080))
image hiro_1_4 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_4.webm", channel='movie', loop=True, size=(1920, 1080))
image hiro_1_5 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_5.webm", channel='movie', loop=True, size=(1920, 1080))
image hiro_1_6 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_6.webm", channel='movie', loop=True, size=(1920, 1080))
image hiro_1_7 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_7.webm", channel='movie', loop=False, size=(1920, 1080))
image hiro_1_7_1 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_7_idle.webm", channel='movie', loop=True, size=(1920, 1080))
image hiro_1_8 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_8.webm", channel='movie', loop=True, size=(1920, 1080))
image hiro_1_9 = Movie(play="images/Animated CGs/hiro_1/Hiro_1_9.webm", channel='movie', loop=True, size=(1920, 1080))

label day8_hiro_1:
    play music seagaze loop
    $ renpy.free_memory()
    $ persistent.sx_unlocked.append("Mamada olímpica (Hiro)")
    $ persistent.sx_unlocked.append("Boquete no Festival Esportivo (Hiro)")
    $ persistent.sx_unlocked.append("Sportsfest Blowjob (Hiro)")
    if persistent.animations == True:
        show hiro_1_1 with fade
        k "{i}(One of Hiro's hands was wrapped around my dick, while his other was gently stroking his own....){/i}"
        k "{i}(I could feel mine twitching inside of his palm... his hands were so warm...){/i}"
        voice audio.hiro_vsxh1_line1
        hi "Aah... I finally get to see this up close..."
        k "{i}(This was the first time I had ever seen Hiro so close to me like this...){/i}"
        k "{i}(As he licked his lips, I couldn't help but want whatever was coming next...){/i}"

        show hiro_1_2 with dissolve
        voice audio.hiro_vsxh1_line2
        hi "You've really grown up huh, Keitaro?"
        k "{i}(Hiro's voice was shaky, yet confident... I felt his warm breath on my dick as he spoke...){/i}"
        voice audio.keitaro_vsxh1_line1
        k "Y...You've grown a lot too, Hiro..."
        voice audio.hiro_vsxh1_line3
        hi "Hehe, it looks just like I remember~ Only a lot bigger now, of course!"

        hide hiro_1_1
        show hiro_1_3 with dissolve
        voice audio.hiro_vsxh1_line4
        hi "And it kinda looks tasty too..."
        k "{i}(This is the first time I've ever heard Hiro say things like this!){/i}"
        k "{i}(What's going on?! Is this really happening?!){/i}"
        voice audio.hiro_vsxh1_line5
        hi "Hehe, you're twitching, Keitaro."
        voice audio.hiro_vsxh1_line6
        hi "Looks like you want something...."
        $ working = False
        $ shuffle_menu()
        menu:
            hi "Looks like you want something....{fast}"
            "It's not like that!":
                $ working = True
                $ score_hiro -= 1
                voice audio.keitaro_vsxh1_line2a
                k "It’s not like that…!"
            "What do you mean?":
                $ working = True
                voice audio.keitaro_vsxh1_line2b
                k "What do you mean…?"
            "Hiro…":
                $ working = True
                $ score_hiro += 1
                voice audio.keitaro_vsxh1_line2c
                k "Hiro…"
            "Please, do it…":
                $ working = True
                $ score_hiro += 2
                voice audio.keitaro_vsxh1_line2d
                k "Please do it, Hiro…"

        hide hiro_1_2
        show hiro_1_4 with dissolve
        voice audio.hiro_vsxh1_line7
        hi "Haa..."
        voice audio.keitaro_vsxh1_line3
        k "Aaah...!"
        k "{i}(I felt my whole body shudder with the sensation as Hiro began licking my dick...){/i}"
        voice audio.hiro_vsxh1_line8
        hi "Hah... You taste so good, Keitaro..."
        k "{i}(Should we be really doing this…? I mean… we’re just friends, right?){/i}"
        k "{i}(But I don’t know why I can’t move a muscle… It’s like my body is letting Hiro do this to me...){/i}"

        hide hiro_1_3
        show hiro_1_5 with dissolve
        k "{i}(Hiro continued to roll his tongue over the tip of my dick, making me gasp with pleasure...){/i}"
        voice audio.keitaro_vsxh1_line4
        k "Nnhh... Hhh...."
        k "{i}(I looked down lower and noticed that Hiro had begun pulling on his dick as well... He was feeling as good as I was...){/i}"
        k "{i}(Seeing Hiro like this, I felt a pressure building up inside me...){/i}"

        hide hiro_1_4
        show hiro_1_6 with dissolve
        voice audio.hiro_vsxh1_line9
        hi "Haha... You're already leaking, Keitaro..."
        voice audio.keitaro_vsxh1_line5
        k "Y-You too..."
        k "{i}(Between Hiro's licks and his moans, I couldn't handle it anymore... I felt like I was about to burst...){/i}"
        voice audio.keitaro_vsxh1_line6
        k "I... I'm coming..."
        voice audio.hiro_vsxh1_line10
        hi "M-Me too..!"

        hide hiro_1_5
        show hiro_1_7
        $ renpy.pause (0.5, hard=True)
        hide hiro_1_6
        show hiro_1_7_1
        voice audio.keitaro_vsxh1_line7
        k "Nghh..!"
        voice audio.hiro_vsxh1_line11
        hi "Ahh!"

        hide hiro_1_7
        show hiro_1_8 with dissolve
        voice audio.hiro_vsxh1_line12
        hi "Ha..."
        k "{i}(Hiro's eyes squinted open after we both finally finished cumming... I just noticed how much of my cum was on his face, slowly dripping down across his cheek and mouth...){/i}"
        k "{i}(Staring at Hiro's dick, I noticed he had cum as well... His cum was spread all over the ground below him, and some had even landed on my shoes...){/i}"

        hide hiro_1_7_1
        show hiro_1_9 with dissolve
        voice audio.hiro_vsxh1_line13
        hi "So yummy~"
        voice audio.keitaro_vsxh1_line8
        k "Hiro.."
    elif persistent.animations == False:
        scene sx hiro1_1 with fade
        k "{i}(One of Hiro's hands was wrapped around my dick, while his other was gently stroking his own....){/i}"
        k "{i}(I could feel mine twitching inside of his palm... his hands were so warm...){/i}"
        voice audio.hiro_vsxh1_line1
        hi "Aah... I finally get to see this up close..."
        k "{i}(This was the first time I had ever seen Hiro so close to me like this...){/i}"
        k "{i}(As he licked his lips, I couldn't help but want whatever was coming next...){/i}"

        show sx hiro1_2 with Dissolve(0.25)
        voice audio.hiro_vsxh1_line2
        hi "You've really grown up huh, Keitaro?"
        k "{i}(Hiro's voice was shaky, yet confident... I felt his warm breath on my dick as he spoke...){/i}"
        voice audio.keitaro_vsxh1_line1
        k "Y...You've grown a lot too, Hiro..."
        voice audio.hiro_vsxh1_line3
        hi "Hehe, it looks just like I remember~ Only a lot bigger now, of course!"

        show sx hiro1_3 with Dissolve(0.25)
        voice audio.hiro_vsxh1_line4
        hi "And it kinda looks tasty too..."
        k "{i}(This is the first time I've ever heard Hiro say things like this!){/i}"
        k "{i}(What's going on?! Is this really happening?!){/i}"
        voice audio.hiro_vsxh1_line5
        hi "Hehe, you're twitching, Keitaro."
        voice audio.hiro_vsxh1_line6
        hi "Looks like you want something...."
        $ working = False
        $ shuffle_menu()
        menu:
            hi "Looks like you want something....{fast}"
            "It's not like that!":
                $ working = True
                $ score_hiro -= 1
                voice audio.keitaro_vsxh1_line2a
                k "It’s not like that…!"
            "What do you mean?":
                $ working = True
                voice audio.keitaro_vsxh1_line2b
                k "What do you mean…?"
            "Hiro…":
                $ working = True
                $ score_hiro += 1
                voice audio.keitaro_vsxh1_line2c
                k "Hiro…"
            "Please, do it…":
                $ working = True
                $ score_hiro += 2
                voice audio.keitaro_vsxh1_line2d
                k "Please do it, Hiro…"

        show sx hiro1_4 with Dissolve(0.25)
        voice audio.hiro_vsxh1_line7
        hi "Haa..."
        voice audio.keitaro_vsxh1_line3
        k "Aaah...!"
        k "{i}(I felt my whole body shudder with the sensation as Hiro began licking my dick...){/i}"
        voice audio.hiro_vsxh1_line8
        hi "Hah... You taste so good, Keitaro..."
        k "{i}(Should we be really doing this…? I mean… we’re just friends, right?){/i}"
        k "{i}(But I don’t know why I can’t move a muscle… It’s like my body is letting Hiro do this to me...){/i}"

        show sx hiro1_5 with Dissolve(0.25)
        k "{i}(Hiro continued to roll his tongue over the tip of my dick, making me gasp with pleasure...){/i}"
        voice audio.keitaro_vsxh1_line4
        k "Nnhh... Hhh...."
        k "{i}(I looked down lower and noticed that Hiro had begun pulling on his dick as well... He was feeling as good as I was...){/i}"
        k "{i}(Seeing Hiro like this, I felt a pressure building up inside me...){/i}"

        show sx hiro1_6 with Dissolve(0.25)
        voice audio.hiro_vsxh1_line9
        hi "Haha… You're already leaking, Keitaro…"
        voice audio.keitaro_vsxh1_line5
        k "Y-You too..."
        k "{i}(Between Hiro's licks and his moans, I couldn't handle it anymore... I felt like I was about to burst...){/i}"
        voice audio.keitaro_vsxh1_line6
        k "I... I'm coming..."
        voice audio.hiro_vsxh1_line10
        hi "M-Me too..!"

        show sx hiro1_7 with Dissolve(0.25)
        voice audio.keitaro_vsxh1_line7
        k "Nghh..!"
        voice audio.hiro_vsxh1_line11
        hi "Ahh!"
        voice audio.hiro_vsxh1_line12
        hi "Ha..."
        k "{i}(Hiro's eyes squinted open after we both finally finished cumming... I just noticed how much of my cum was on his face, slowly dripping down across his cheek and mouth...){/i}"
        k "{i}(Staring at Hiro's dick, I noticed he had cum as well... His cum was spread all over the ground below him, and some had even landed on my shoes...){/i}"

        show sx hiro1_8 with Dissolve(0.25)
        voice audio.hiro_vsxh1_line13
        hi "So yummy~"
        voice audio.keitaro_vsxh1_line8
        k "Hiro.."

    jump day8_hiro_aftersx
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
