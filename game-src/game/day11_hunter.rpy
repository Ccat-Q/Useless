label day11_hunter:
    show screen location
    show screen timeline
    show screen quick_menu
    scene cg black
    $ day = timeline_day11
    $ day_num = "Day 11"
    $ time = timeline_timeday
    $ location = location_cabin
    k "{i}Uhnnn… My head… It hurts so bad…{/i}"
    k "{i}And why is it so cold…?{/i}"

    voice audio.hunter_vsu3_line1
    hu "K-Keitaro? Keitaro!"
    k "{i}Huh…? Is that Hunter’s voice…? Ugh… I feel terrible…{/i}"

    voice audio.hunter_vsu3_line2
    hu "Keitaro… Are you okay…?"
    k "{i}He sounds so close…{/i}"
    k "{i}Am I dreaming…?{/i}"

    scene cg hunter5_1 with fade
    play bgsound birds loop
    play music fireside loop

    voice audio.keitaro_vsu3_line1
    k "H-Hunter…?"

    show cg hunter5_2 with Dissolve(0.25)
    voice audio.hunter_vsu3_line3
    hu "Oh, thank goodness you’re awake…"

    voice audio.keitaro_vsu3_line2
    k "Uhnnn… W-What’s going on…?"

    show cg hunter5_3 with Dissolve(0.25)
    voice audio.hunter_vsu3_line4
    hu "I’ve been trying to wake you up for a while now… "

    voice audio.hunter_vsu3_line5
    hu "You were tossing and turning and coughing… I was getting so worried…"

    voice audio.keitaro_vsu3_line3
    k "*cough* I-I don’t feel so good… "

    show cg hunter5_4 with Dissolve(0.25)
    voice audio.hunter_vsu3_line6
    hu "Oh no… You’re burning up…! You must’ve caught a fever when you jumped in the lake yesterday…"

    show cg hunter5_5 with Dissolve(0.25)
    voice audio.hunter_vsu3_line7
    hu "Hnnn… Why did you have to do that for my drawing?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "Hnnn… Why did you have to do that for my drawing?{fast}"
        "I didn't want to see you crying.":
            $ working = True
            $ score_hunter -= 1
            voice audio.keitaro_vsu3_line4a
            k "I didn’t want to see you crying…"
            hu "..."
        "That drawing meant a lot to you.":
            $ working = True
            $ score_hunter += 1
            voice audio.keitaro_vsu3_line4c
            k "I know how much that drawing meant to you…"

            voice audio.hunter_vsu3_line8c
            hu "Keitaro…"
        "I know how hard you worked on it.":
            $ working = True
            voice audio.keitaro_vsu3_line4b
            k "I know how hard you worked on it."
            hu "..."
        "That drawing meant a lot to me.":
            $ working = True
            $ score_hunter += 2
            voice audio.keitaro_vsu3_line4d
            k "That drawing meant a lot to me…"

            voice audio.hunter_vsu3_line8d
            hu "Keitaro…"
    show cg hunter5_6 with Dissolve(0.25)
    voice audio.keitaro_vsu3_line5
    k "*cough* *cough*"

    voice audio.hunter_vsu3_line9
    hu "P-Please hold on, Keitaro! I’ll go and get some help!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon_slow loop
    play bgsound birds loop

    show hunter_sleep at left
    show hunter worry1 at left
    show keitaro2_sleep at center
    show keitaro2 tired1 at center
    show aiden_camp at right
    show aiden thinking1 at right
    voice audio.aiden_v_conjunction2a
    a "Well, it looks like you’ve got a grade A fever, Keitaro!"
    a "You’re lucky we caught it as quick as we did, or it could have gotten much worse!"

    show hunter worry2 at left
    voice audio.hunter_v_soo1a3
    hu "S-So Keitaro really is sick?!"

    hide hunter_sleep
    hide hunter worry2
    show hunter2_sleep at left
    show hunter2 worry1 at left
    voice audio.hunter_v_panic1
    hu "Oh no…."

    show keitaro2 pain2 at center
    voice audio.keitaro_v_sick2a
    k "*cough* It’s okay, Hunter… It’s really *sniff* not that bad!"

    hide aiden_camp
    hide aiden thinking1
    show aiden2_camp at right
    show aiden2 talking2 at right
    voice audio.aiden_v_hey1
    a "No point in putting on the tough guy act now, Keitaro! It’ll only slow down your recovery!"
    a "What you need is a full day’s rest to have the fever go down. After that, you should start recovering pretty quick!"

    show keitaro2 worry1 at center
    voice audio.keitaro_v_but1
    k "B-But what about today’s activities?"

    show aiden2 angry1 at right
    voice audio.aiden_v_disagree2
    a "You can barely stand. There's no way you're doing anything physical today!"
    a "Besides, if you did go outside you might get everyone else sick too. We can’t have that, right?"

    show keitaro2 tired3 at center
    voice audio.keitaro_v_sniff1b
    k "Y-You’re *sniff* right, sir…"

    hide hunter2_sleep
    hide hunter2 worry1
    show hunter_sleep at left
    show hunter confused3 at left
    voice audio.hunter_v_aiden5
    hu "S-Sir Aiden… Is it alright if I stay here and take care of Keitaro today?"

    show keitaro2 sad2 at center
    voice audio.keitaro_v_hunter5
    k "H-Hunter, you don’t have to do that… You might catch my fever too…"

    show hunter angry1 at left
    voice audio.hunter_v_disagree3
    hu "N-No, I want to! It’s my fault you got sick in the first place…"

    hide aiden2_camp
    hide aiden2 angry1
    show aiden_camp at right
    show aiden thinking1 at right
    voice audio.aiden_v_conjunction2b
    a "Well, I don’t mind if you wanna stay with him, Hunter. He could probably do with somebody watching him to make sure he doesn’t push himself."
    a "You can also always come and get me if you need any help, of course!"

    show hunter talking2 at left
    voice audio.hunter_v_agree2b
    hu "O-Of course! What can I do to make him feel better?"

    show aiden talking4 at right
    voice audio.aiden_v_conjunction5c
    a "He mostly just needs rest, but you could help him out by making sure to give him his medicine every few hours! "
    a "It would also be a good idea to make sure he’s got something to eat whenever he’s hungry – I’ll be sure and prepare a special soup today for him!"

    show hunter smile1 at left
    voice audio.hunter_v_confident4
    hu "R-Right! I can do it, Sir Aiden! You can leave Keitaro in my care!"

    hide aiden_camp
    hide aiden talking4
    show aiden2_camp at right
    show aiden2 talking1 at right
    voice audio.aiden_v_goodbye1
    a "Alright, then I’ll head out and get to my chores for now – don’t hesitate to come get me if you need any help though, alright?"

    show hunter talking2 at left
    voice audio.hunter_v_yessir1b
    hu "Yes, sir!"

    hide aiden2_camp
    hide aiden2 talking1
    with dissolve

    show hunter_sleep at left2
    show hunter smile1 at left2
    show keitaro2_sleep at right2
    show keitaro2 compassion1 at right2
    with move

    voice audio.keitaro_v_gratitude3b
    k "*sniff* Thanks, Hunter… You really are a great friend…"

    show hunter sad1 at left2
    voice audio.hunter_v_doubt1
    hu "You shouldn’t be thanking me, Keitaro… You wouldn’t be sick if you didn’t jump into that lake in the first place…"

    hide keitaro2_sleep
    hide keitaro2 smile1
    show keitaro_sleep at right2
    show keitaro playful1 at right2
    voice audio.keitaro_v_conjunction2b
    k "I actually don't mind getting sick - now I get to have you all to myself!"

    show hunter sad2 at left2
    voice audio.hunter_v_keitaro4
    hu "Keitaro…"

    show keitaro amazed1 at right2
    voice audio.keitaro_v_impressed1
    k "Besides, that drawing you did was really amazing! Saving it was totally worth it!"
    k "I won’t ever get tired of telling you this - you really are talented, Hunter!"

    show hunter compassion2 at left2
    voice audio.hunter_v_gratitude4
    hu "T-Thank you, Keitaro… "
    hu "I want to make it up to you somehow… If you need anything just say the word."

    show hunter talking1 at left2
    voice audio.hunter_v_surprised2
    hu "Oh! How about some food or water? I can get some for you in the mess hall…!"

    show hunter thinking2 at left2
    voice audio.hunter_v_thinking1
    hu "Maybe warm chicken soup will help you recover…? Or maybe that'll only raise your temperature more…?"
    hu "I should just go and ask Sir Aiden about what food to—"

    show keitaro talking2 at right2
    voice audio.keitaro_v_hunter1
    k "H-Hunter, relax… I’ll be fine."

    show hunter sad2 at left2
    voice audio.hunter_v_conjunction4c3
    hu "W-Well… I can’t help but feel guilty. You got sick because of me…"
    hu "I just want to help you get better as soon as possible."

    show keitaro laugh2 at right2
    voice audio.keitaro_v_dontworry1
    k "It’s just a fever, really. You don’t have to worry that much. I’m not dying or anything, haha!"

    hide hunter_sleep
    hide hunter talking2
    show hunter2_sleep at left2
    show hunter2 compassion3 at left2
    voice audio.hunter_v_agree3d3
    hu "A-Alright… If you say so…"

    show keitaro compassion1 at right2
    voice audio.keitaro_v_hunter7
    k "I hope you don't take this the wrong way, but… I think you're pretty cute when you get all flustered like this, Hunter."
    k "I'm lucky to have such a cute nurse taking care of me."

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh2
    k "All you need is the costume and I think you’re good to go! Hahaha!"

    hide hunter2_sleep
    hide hunter2 compassion3
    show hunter_sleep_blush1 at left2
    show hunter surprised3 at left2
    voice audio.hunter_v_keitaro5a
    hu "A-Are you into that kind of stuff, Keitaro?"

    show keitaro surprised1 at right2
    voice audio.keitaro_v_disagree3a
    k "W-What?! N-No! I was only kidding, Hunter! H-Haha…!!"

    hide hunter_sleep_blush1
    hide hunter confused3
    show hunter2_sleep_blush1 at left2
    show hunter2 shy3 at left2
    voice audio.hunter_v_mnn1b1
    hu "Nnh… It’s embarrassing that I can’t tell when you’re joking or not."

    show keitaro worry1 at right2
    voice audio.keitaro_v_apology2
    k "O-Oh! Sorry…. I didn’t mean to embarrass you…"

    hide hunter2_sleep_blush1
    hide hunter2 shy3
    show hunter_sleep_blush1 at left2
    show hunter compassion3 at left2
    voice audio.hunter_v_disagree2
    hu "Ah, no…! I didn’t mean it that way."

    show hunter compassion5 at left2
    voice audio.hunter_v_laugh1
    hu "I'm actually happy to see that even though you're not feeling well, you're still doing your best to make me smile and take my worries away."
    hu "You don’t know how glad I am to be able to talk to you so openly like this again…"

    show keitaro compassion3 at right2
    voice audio.keitaro_v_agree2
    k "Me too, Hunter. I was worried I screwed up when you became so shy around me the past few days…"

    hide hunter_sleep_blush1
    hide hunter smile1
    show hunter2_sleep at left2
    show hunter2 shy4 at left2
    voice audio.hunter_v_err1b
    hu "O-Oh… Right… "

    show hunter2 thinking1 at left2
    voice audio.hunter_v_thinking4
    hu "About that… I…"

    show hunter2 shy1 at left2
    hu "I think I figured out now why I felt that way before…"

    show hunter2 talking3 at left2
    voice audio.hunter_v_conjunction4b2
    hu "It was because of the… "

    show hunter2 thinking1 at left2
    voice audio.hunter_v_doubt2
    hu "Umm… "
    hu "The thing… we did… back at the sportsfest…"

    show keitaro panic1 at right2
    voice audio.keitaro_v_aah2
    k "Ah...!"

    hide hunter2_sleep
    hide hunter2 thinking1
    show hunter_sleep at left2
    show hunter shy2 at left2
    voice audio.hunter_v_thinking1
    hu "Y-You’ve always told me that we were friends… But when you did that to me…"
    hu "I couldn’t help but think if friends normally do that…"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I couldn’t help but think if friends normally do that…{fast}"
        "I didn't think about what you might feel.":
            $ working = True
            $ score_hunter += 2
            hide keitaro_sleep
            hide keitaro panic1
            show keitaro2_sleep at right2
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_well2
            k "I…"

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_apology2
            k "I’m sorry, Hunter."

            hide keitaro2_sleep
            hide keitaro2 worry1
            show keitaro_sleep at right2
            show keitaro sad2 at right2
            k "I couldn’t think straight that time, and I… well…."

            show keitaro sad2 at right2
            voice audio.keitaro_v_hunter5
            k "I was just so attracted to you.... I wish I'd thought about how you'd feel before I did that to you..."
        "I wasn't able to resist.":
            $ working = True
            $ score_hunter += 1
            hide keitaro_sleep
            hide keitaro panic1
            show keitaro2_sleep at right2
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_well2
            k "I…"

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_apology2
            k "I’m sorry, Hunter."

            show keitaro2 sad2 at right2
            k "I shouldn’t have made you do that with me…"

            show keitaro2 shy1 at right2
            voice audio.keitaro_v_thinking5a
            k "It’s embarrassing to say, but I was just so attracted to you that I wasn't able to resist..."
        "I was being selfish.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_sleep
            hide keitaro panic1
            show keitaro2_sleep at right2
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_well2
            k "I…"

            show keitaro2 confused2 at right2
            voice audio.keitaro_v_thinking5a
            k "I was being selfish... I wanted you all to myself right then without even thinking..."
        "I thought it would be fun to play with you.":
            $ working = True
            $ score_hunter -= 2
            hide keitaro_sleep
            hide keitaro panic1
            show keitaro2_sleep at right2
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_well2
            k "I…"
            k "I just couldn’t think straight that time, and I… well…."

            show keitaro2 confused2 at right2
            voice audio.keitaro_v_thinking5a
            k "I thought it would be fun to play with you like that…"
    hide keitaro2_sleep
    hide keitaro2 confused2
    hide keitaro2 shy1
    show keitaro_sleep at right2
    show keitaro sad4 at right2
    voice audio.keitaro_v_agree4a
    k "And you’re right, Hunter… We were just friends, and I pushed things onto you too fast…"

    show hunter worry1 at left2
    voice audio.hunter_v_wantit5
    hu "N-No! It’s not like that at all…! I liked everything we did!"

    show keitaro surprised2 at right2
    k "...?!"

    show hunter shy5 at left2
    voice audio.hunter_v_dontmind4
    hu "I-I mean…! I-I actually don’t regret what we did at all…"
    hu "I was just… a bit new to that kind of stuff… That’s why I reacted the way I did…"

    show hunter sad6 at left2
    voice audio.hunter_v_doit4
    hu "I want you to know I wasn’t trying to avoid doing that with you again or anything…"

    show keitaro worry1 at right2
    voice audio.keitaro_v_apology2
    k "I’m sorry Hunter, but… what are you trying to say?"

    hide hunter_sleep
    hide hunter talking2
    show hunter2_sleep_blush1 at left2
    show hunter2 shy4 at left2
    voice audio.hunter_v_conjunction4b1
    hu "W-Well… I’ve been thinking about it for a while now and I can’t seem to get it off my mind…"

    show hunter2 talking3 at left2
    hu "I just can’t forget how good it felt when you did it with me…"

    show hunter2 shy2 at left2
    voice audio.hunter_v_doubt4
    hu "A-And… I… "

    show hunter2_sleep_blush1 at left3
    show hunter2 shy2 at left3
    show keitaro_sleep at right3
    show keitaro worry1 at right3
    with move

    hide hunter2_sleep_blush1
    hide hunter2 shy2
    show hunter2_sleep_blush2 at left3
    show hunter2 shy3 at left3
    hide keitaro_sleep
    hide keitaro worry1
    show keitaro_sleep_blush1 at right3
    show keitaro surprised2 at right3
    voice audio.hunter_v_wantit5
    hu "I was hoping… we could do it again…"

    voice audio.keitaro_v_doubt1
    k "R-Really? A-Are you sure about this…?"

    hide hunter2_sleep_blush2
    hide hunter2 shy3
    show hunter_sleep_blush2 at left3
    show hunter worry1 at left3
    voice audio.hunter_v_surprised3b2
    hu "A-Ah! I’m so sorry!! I must be confusing you right now..!!"

    show hunter shy2 at left3
    hu "I was so shy about it that I almost avoided you completely only for me to ask you to do it again…"

    voice audio.hunter_v_apology6c4
    hu "I’m sorry for being so weird… I’m really not used to stuff like this…"

    show keitaro compassion3 at right3
    voice audio.keitaro_v_hunter5
    k "Hunter, you’re not weird at all! "
    k "And to be honest, I kinda feel the same way too… I just wanted to be more careful with you."

    show hunter shy1 at left3
    voice audio.hunter_v_denial4
    hu "B-But it’s really okay with me… I promise not to overthink things this time…"

    show hunter sad2 at left3

    hu "I feel bad knowing that you didn’t get the chance to feel good too… So, maybe, you could let me…"

    show keitaro compassion1 at right3
    voice audio.keitaro_v_hunter5
    k "H-Hunter…"


    $ foreplay_bg = "cabin"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Hunter"
    $ label_afterforeplay = "afterforeplay_day11_hunter"
    $ foreplay_costume_char1 = "sleep"
    $ foreplay_costume_char2 = "sleep"
    jump foreplay

    label afterforeplay_day11_hunter:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu


        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        scene cg black with fade
        k "{i}I was so turned on with the way Hunter touched my body. He was just so cute to watch.{/i}"
        k "{i}Seeing him trying to take charge of things this time... I knew for sure now he wanted to do it with me as much as I did.{/i}"

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        scene cg black with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play music seagaze loop
        play bgsound birds loop

        jump day11_hunter_2

    label day11_aftersxhunter:

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        scene bg_cabin_day with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play music fireside loop
        play bgsound birds loop

        show hunter_sleep at left2
        show hunter relief1 at left2
        show hunter_sweat1 at left2
        show keitaro_sleep at right2
        show keitaro relief1 at right2
        voice audio.keitaro_v_relief4
        k "Wheww… That really hit the spot!"

        show keitaro smile1 at right2
        voice audio.keitaro_v_laugh4
        k "I feel so much better now!"

        if minigame_success == True:
            show hunter smile2 at left2
            voice audio.hunter_v_mnn1b1
            hu "I-I’m… g-glad you… l-liked it…"

            show keitaro confused3 at right2
            voice audio.keitaro_v_surprised6
            k "H-Huh? Is something wrong, Hunter?"

            show hunter shy3 at left2
            voice audio.hunter_v_disagree2
            hu "N-No… I-I’m alright… I just… can’t stand up straight yet…"

            show keitaro panic1 at right2
            voice audio.keitaro_v_surprised8
            k "A-Ack! Did I hurt you, Hunter?!"

            show hunter shy1 at left2
            voice audio.hunter_v_compassion1b
            hu "N-No, I’m okay… r-really…"

            show keitaro confused3 at right2
            voice audio.keitaro_v_unsure4a
            k "A-Are you sure…? I didn’t mean to…"
            k "I-I must have gotten caught up in the moment…"

            show keitaro sad1 at right2
            voice audio.keitaro_v_thinking5a
            k "P-Please let me try and- "

            hide keitaro_sleep
            hide keitaro sad1
            show keitaro2_sleep at right2
            show keitaro2 pain1 at right2
            voice audio.keitaro_v_sick2a
            k "*cough* *cough*"

            hide hunter_sweat1
            show hunter worry1 at left2
            voice audio.hunter_v_surprised3b1
            hu "A-Ah! You’re still sick!"

            voice audio.hunter_v_apology6c2
            hu "I’m sorry, Keitaro! I shouldn’t have-"

            hide keitaro2_sleep
            hide keitaro2 pain1
            show keitaro_sleep at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_compassion11
            k "N-No. *cough* It’s alright, Hunter… I’m the one who should be apologizing…"
            k "T-Though… I don’t think I can move much anymore…"

            show hunter talking1 at left2
            voice audio.hunter_v_compassion3a2
            hu "Don’t worry, I’ll clean you up!"
            hu "Let me get you a towel!"

            show keitaro thinking2 at right2
            voice audio.keitaro_v_hunter5
            k "W-Wait, Hunter. Don’t you need to take a little break too?"
            k "I-I mean… after what we just did… I’m sure you need to-"

            show hunter compassion2 at left2
            voice audio.hunter_v_compassion3b
            hu "A-Ah! Don’t worry about me, Keitaro! I’m fine!"
            hu "I’ll be right back!"

            show hunter_sleep at left
            show hunter compassion2 at left
            with move

            show hunter_sleep at p6_1
            show hunter compassion2 at p6_1
            with move

            hide hunter_sleep
            hide hunter compassion2
            with moveoutleft

            show keitaro worry2 at right2
            k "{i}(Even if he says that…){/i}"
            k "{i}(It looks like he has a little limp in his step. He was hurt, and I didn't even notice....){/i}"
        else:
            show hunter smile2 at left2
            voice audio.hunter_v_laugh2
            hu "I-I’m glad you liked it…"

            hide keitaro_sleep
            hide keitaro smile1
            show keitaro2_sleep at right2
            show keitaro2 pain1 at right2
            voice audio.keitaro_v_sick2a
            k "*cough* *cough*"

            show hunter worry1 at left2
            voice audio.hunter_v_surprised3b1
            hu "A-Ah! You’re still sick!"
            hu "I shouldn’t have pushed you… I’m sorry, Keitaro!"

            hide keitaro2_sleep
            hide keitaro2 pain1
            show keitaro_sleep at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_compassion11
            k "N-No. *cough* It’s alright, Hunter… I’m the one who should be apologizing…"
            k "T-Though… I don’t think I can move much anymore…"

            show hunter talking1 at left2
            voice audio.hunter_v_compassion3a2
            hu "Don’t worry, I’ll clean you up!"

            show hunter compassion2 at left2
            voice audio.hunter_v_thinking4
            hu "Let me get you a towel!"

            hide hunter_sleep
            hide hunter compassion2
            with moveoutleft

            show keitaro talking1 at right2
            voice audio.keitaro_v_amazed4
            k "I can’t believe Hunter really did it with me this time…"

            show keitaro compassion3 at right2
            voice audio.keitaro_v_laugh4
            k "Ahh… I can’t get over how cute his face was, doing that to me…"

        $ renpy.pause (2.0, hard=True)
        show hunter_camp at left2
        show hunter talking2 at left2
        with moveinleft

        voice audio.hunter_v_keitaro3
        hu "I’m back, Keitaro…! Here’s your towel."

        show keitaro awkward2 at right2
        voice audio.keitaro_v_hunter4b
        k "T-That was fast, Hunter…! And you’re in your uniform already..."

        show hunter talking2 at left2
        voice audio.hunter_v_conjunction4b1
        hu "W-Well, I thought I'd get you some food from the mess hall too... You must be so hungry after all… that…"

        show keitaro awkward1 at right2
        voice audio.keitaro_v_agree2
        k "Ah, r-right… I guess we both have to eat…"

        voice audio.hunter_v_conjunction2c
        hu "Actually, I do feel kind of full right now… But I have to get you something to eat so you can drink your medicine."

        show keitaro confused3 at right2
        voice audio.keitaro_v_surprised6
        k "How are you full, Hunter? You haven’t gotten any breakfa-"

        hide keitaro_sleep
        hide keitaro confused3
        show keitaro_sleep_blush1 at right2
        show keitaro talking2 at right2
        voice audio.keitaro_v_oh4
        k "O-Oh… N-Nevermind…"

        show hunter smile2 at left2
        voice audio.hunter_v_goodbye2
        hu "You just rest here, Keitaro. I’ll go and get some soup. We’ll have breakfast together!"

        hide keitaro_sleep_blush1
        hide keitaro talking2
        show keitaro_sleep at right2
        show keitaro compassion1 at right2
        voice audio.keitaro_v_gratitude3b
        k "O-Okay… Thank you, Hunter."

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        scene bg_messhall_day_crowd with fade
        $ location = location_messhall
        show screen location
        show screen timeline
        show screen quick_menu
        play music warm_touch loop
        play bgsound messhall loop

        show hunter_camp at center
        show hunter confused2 at center
        voice audio.hunter_v_thinking1
        hu "Hmmm… I know Sir Aiden said he’d make a special soup, but I don’t see any from the lunch counter…"

        show hiro_camp at p6_6
        show hiro normal1 at p6_6
        with dissolve

        show hunter surprised3 at center
        voice audio.hunter_v_surprised1
        hu "Oh, wait! Isn’t that Hiro?"
        hu "He usually works with Sir Aiden. Maybe he knows where I can get some soup."

        show hunter_camp at left2
        show hunter surprised3 at left2
        show hiro_camp at right2
        show hiro normal1 at right2
        with move

        voice audio.hunter_v_hiro3
        hu "A-Ah! Hiro?"

        show hiro talking2 at right2
        voice audio.hiro_v_greeting1
        hi "Oh hey, Hunter! What’s up, dude?"

        show hunter shy2 at left2
        voice audio.hunter_v_doubt2
        hu "U-Umm… Keitaro got sick this morning, and I was wondering if you-"

        show hiro surprised1 at right2
        voice audio.hiro_v_panic1
        hi "WHAT?! Keitaro is sick?! Why didn’t anyone tell me?!"

        show hiro shy3 at right2
        hi "That explains all that coughing I was hearing this morning…"
        hi "I was up early in the kitchen helping Bro-Aiden, so I didn’t even know…"

        hide hiro_camp
        hide hiro shy3
        show hiro2_camp at right2
        show hiro2 sigh1 at right2
        voice audio.hiro_v_sigh3b
        hi "*sigh*… Is he doing alright?"

        show hunter talking2 at left2
        voice audio.hunter_v_compassion1a
        hu "Keitaro is fine. He just needs time to recover."

        voice audio.hunter_v_conjunction2c
        hu "Actually, I got Sir Aiden’s permission to watch over Keitaro while he’s sick instead of doing activities today."

        hide hiro2_camp
        hide hiro2 sigh1
        show hiro_camp at right2
        show hiro talking1 at right2
        voice audio.hiro_v_surprised1a
        hi "Oh! I’m glad you’re there to make sure he’s okay!"
        hi "I was wondering why he wasn’t here this morning… I thought he just slept in like usual and skipped the activity."

        show hunter confused2 at left2
        voice audio.hunter_v_thinking2
        hu "Sir Aiden mentioned that he would make some special soup today for Keitaro. I was wondering where I could get some."

        show hiro surprised1 at right2
        voice audio.hiro_v_surprised1b
        hi "Oh, that must be what all of those ingredients are for!"
        hi "I don’t think Bro-Aiden's started cooking it yet, though… I think he's still busy with the laundry or something."

        show hiro confident3 at right2
        voice audio.hiro_v_dontworry
        hi "But don’t worry, Hunter! Pro-chef Hiro is here to save the day! "

        show hunter talking1 at left2
        voice audio.hunter_v_surprised1
        hu "O-Oh! That’s great, Hiro! I can help you out with cooking too, if you want…!"

        show hiro talking2 at right2
        voice audio.hiro_v_agree3a
        hi "Sure thing, Hunter! Have you cooked anything before?"

        show hunter talking2 at left2
        voice audio.hunter_v_conjunction4e
        hu "W-Well… I used to read some recipe books back then, but I’ve never really had the chance to do it hands on."
        hu "I guess this is the perfect chance to give it a try!"

        show hunter worry1 at left2
        voice audio.hunter_v_question1
        hu "O-Oh, but are you okay with me helping you out? I might just get in your way or something…"

        show hiro surprised3 at right2
        voice audio.hiro_v_panic1
        hi "W-What?! Of course not!"

        show hiro talking2 at right2
        voice audio.hiro_v_rush3
        hi "Come on and let’s get in the kitchen! I’ll show you how it’s done!"

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_kitchen_day with fade
        $ location = location_kitchen
        show screen location
        show screen timeline
        show screen quick_menu
        play music warm_touch loop

        show hunter_camp at left2
        show hunter normal1 at left2
        show hiro_camp at right2
        show hiro talking2 at right2
        voice audio.hiro_v_celebrate1
        hi "There we go! We’ll just wait for this to boil long enough for the chicken to cook. Then we’ll use the broth as our soup base!"

        show hunter talking2 at left2
        voice audio.hunter_v_isee1
        hu "Ah, I see…!"

        show hiro talking1 at right2
        voice audio.hiro_v_hunter3
        hi "While we wait for that, you can start by helping me cut the veggies, Hunter."

        show hunter talking1 at left2
        voice audio.hunter_v_agree2b
        hu "Oh sure, Hiro. What should I cut first?"

        show hiro confused1 at right2
        voice audio.hiro_v_thinking1
        hi "We’ll need carrots, celery, onion, and garlic! You can start with any of those."

        show hunter smile1 at left2
        voice audio.hunter_v_surprised1
        hu "Oh, okay! That’s a good idea, Hiro. Onions and garlic contain dozens of compounds that boost the immune system."

        hide hiro_camp
        hide hiro confused1
        show hiro2_camp at right2
        show hiro2 confused1 at right2
        voice audio.hiro_v_question1
        hi "Eh? I have no idea what you just said. I just know they taste good together since I’ve been doing it like this for years, haha!"
        hi "So, get those veggies ready! I’ll get back to you while I fix the broth!"

        show hunter_camp at p5_1
        show hunter smile1 at p5_1
        show hiro2_camp at p5_5
        show hiro2 confused1 at p5_5
        with move

        hide hunter_camp
        hide hunter smile1
        show hunter2_camp at p5_1
        show hunter2 thinking1 at p5_1
        voice audio.hunter_v_thinking1
        hu "Hmm…"

        play sound chopping
        hu "*chop* *chop*"

        show hunter2 smile3 at p5_1
        voice audio.hunter_v_mnn1b1
        hu "Nnn…"

        play sound chopping
        hu "*chop* *chop*"

        show hunter2 sad1 at p5_1
        voice audio.hunter_v_sniffcry1a
        hu "*sniff*"

        show hiro2_camp at p5_2
        show hiro2 talking1 at p5_2
        with move

        voice audio.hiro_v_compassion1a
        hi "How are the ingredients coming along, Hunter?"

        show hunter2 sad4 at p5_1
        hu "*crying*"

        hide hiro2_camp
        hide hiro2 talking1
        show hiro_camp at p5_2
        show hiro surprised1 at p5_2
        voice audio.hiro_v_hunter8
        hi "Ack! Hunter! I told you cut the onions, not put them in your eyes!"

        show hunter2 sad3 at p5_1
        voice audio.hunter_v_apology3
        hu "I-I couldn’t help it… I needed to focus and cut them symmetrically. "

        show hiro awkward2 at p5_2
        voice audio.hiro_v_conjunction2b
        hi "It really doesn’t matter if they’re all the same size, Hunter… Just as long as they’re not too big…"
        hi "Well, I guess it’s too late to say that now."

        hide hunter2_camp
        hide hunter2 sad3
        show hunter_camp at p5_1
        show hunter worry2 at p5_1
        voice audio.hunter_v_apology7c2
        hu "Ah! I’m so sorry, Hiro…!"

        show hiro talking2 at p5_2
        voice audio.hiro_v_compassion2
        hi "It’s fine! Thanks for chopping these ingredients perfectly, Hunter!"
        hi "Now that they’re all chopped up, go ahead and add both of those to the pot!"

        show hunter talking2 at p5_1
        voice audio.hunter_v_agree2b
        hu "O-Okay!"

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound simmer
        $ renpy.pause (1.0, hard=True)

        scene bg_kitchen_day with fade
        $ location = location_kitchen
        show screen location
        show screen timeline
        show screen quick_menu
        play music warm_touch loop
        play sound simmer

        show hunter_camp at left2
        show hunter normal1 at left2
        show hiro_camp at right2
        show hiro talking2 at right2
        voice audio.hiro_v_hunter3
        hi "It’s almost done, Hunter~! Why don’t you have a taste?"

        show hunter amazed1 at left2
        voice audio.hunter_v_hiro1
        hu "W-Wow, Hiro! This tastes so good!"

        show hiro confident2 at right2
        voice audio.hiro_v_agree2b
        hi "I know, right? I’ve put Keitaro’s favorite seasoning in there~! "

        show hunter confused3 at left2
        voice audio.hunter_v_confused3
        hu "How do you even know that, Hiro? "

        hide hiro_camp
        hide hiro confident2
        show hiro2_camp at right2
        show hiro2 relief3 at right2
        voice audio.hiro_v_conjunction2a
        hi "Well, Keitaro is my best friend! Of course, I know! I used to cook for him all the time back then~"

        hide hunter_camp
        hide hunter confused3
        show hunter2_camp at left2
        show hunter2 talking2 at left2
        voice audio.hunter_v_thinking4
        hu "Ah… I wish I knew as much about Keitaro as you do, Hiro…"

        show hiro2 playful1 at right2
        voice audio.hiro_v_scheming1
        hi "As much as I want to tell you everything about him, you’ve gotta earn that yourself~"

        show hunter2 confused1 at left2
        voice audio.hunter_v_confused1
        hu "H-How…?"

        hide hiro2_camp
        hide hiro2 playful1
        show hiro_camp at right2
        show hiro talking2 at right2
        voice audio.hiro_v_conjunction2c
        hi "Easy! Just keep sticking around him like what you’re doing now!"
        hi "I know you two have been hanging out together more than usual ever since we came here to camp."

        show hiro laugh1 at right2
        voice audio.hiro_v_laugh1
        hi "I can tell that you’re not trying to steal my best friend away or anything too~"
        hi "I’m just glad there’s another person that cares for Keitaro as much as I do! The more, the merrier, right?"

        hide hunter2_camp
        hide hunter2 confused1
        show hunter_camp at left2
        show hunter compassion2 at left2
        voice audio.hunter_v_agree1a
        hu "R-Right!"

        show hiro talking1 at right2
        voice audio.hiro_v_conjunction2
        hi "Anyway! I think this soup is basically done now!"
        hi "It just needs to cool a little, but it can do that on your way over to Keitaro."

        show hiro talking2 at right2
        voice audio.hiro_v_hunter3
        hi "Here, Hunter. I’ll get you something to carry it in."

        show hunter sad1 at left2
        voice audio.hunter_v_denial4
        hu "But… you made this, Hiro… Are you sure it’s okay with you that I’m the one giving it to him…?"

        hide hiro_camp
        hide hiro talking2
        show hiro2_camp at right2
        show hiro2 awkward3 at right2
        voice audio.hiro_v_question5
        hi "Eh? What are you saying, Hunter? Hahaha! We made that together!"
        hi "Besides, I still have to clean up here in the kitchen!"

        show hunter compassion3 at left2
        voice audio.hunter_v_gratitude2
        hu "R-Right… Thank you so much, Hiro. You really helped me out."

        hide hiro2_camp
        hide hiro2 awkward3
        show hiro_camp at right2
        show hiro smile1 at right2
        voice audio.hiro_v_laugh2
        hi "No problem! Just don’t kick me out of the credits when you feed that to him! "

        show hunter smile1 at left2
        voice audio.hunter_v_agree2b
        hu "O-Of course…!"

        show hiro talking1 at right2
        voice audio.hiro_v_goodbye1
        hi "Now, go before that soup gets cold!"

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_cabin_day with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play music fireside_fast loop
        play bgsound birds loop

        show hunter_camp at left2
        show hunter relief1 at left2
        voice audio.hunter_v_relief4a3
        hu "Phew… I made it back without spilling."
        hu "The soup is still good and hot too… I better wake Keitaro up."

        show hunter_camp at center
        show hunter worry1 at center
        with move

        voice audio.hunter_v_keitaro2
        hu "Keitaro…? I’m sorry to wake you…"

        show keitaro2_sleep at right2
        show keitaro2 tired2 at right2
        with dissolve

        voice audio.keitaro_v_hunter8
        k "Mmmnn… Hunter?"

        show hunter smile1 at center
        voice audio.hunter_v_greeting2
        hu "H-Hi, Keitaro. I brought you some fresh chicken soup!"

        show keitaro2 talking2 at right2
        voice audio.keitaro_v_amazed3
        k "A-Ah… That smells really good…"

        show hunter talking1 at center
        voice audio.hunter_v_surprised1
        hu "Here, let me help you get up."

        show keitaro2_sleep at right3
        show keitaro2 talking1 at right3
        with move

        voice audio.keitaro_v_gratitude3a
        k "T-Thanks, Hunter… But you don’t have to-"

        show hunter smile1 at center
        voice audio.hunter_v_compassion1b
        hu "It’s alright, now just open your mouth!"

        show keitaro2 relief4 at right3
        voice audio.keitaro_v_aah3
        k "Ahh."

        show hunter smile2 at center
        voice audio.hunter_v_question2
        hu "There you go. How is it?"

        hide keitaro2_sleep
        hide keitaro2 relief4
        show keitaro_sleep at right3
        show keitaro amazed1 at right3
        voice audio.keitaro_v_amazed1
        k "It’s really yummy… Did Sir Aiden make this? It tastes so familiar…"

        show hunter talking2 at center
        voice audio.hunter_v_conjunction2c
        hu "A-Actually, Hiro made it, and I helped."

        show keitaro talking2 at right3
        voice audio.keitaro_v_doubt2
        k "Oh, really? That was so nice of you two."

        hide hunter_camp
        hide hunter talking2
        show hunter2_camp at center
        show hunter2 compassion3 at center
        voice audio.hunter_v_conjunction4e
        hu "Well, it was mostly Hiro… "
        hu "He’s so talented in the kitchen. I’m sure I could learn all kinds of cooking techniques from him."

        show keitaro smile1 at right3
        voice audio.keitaro_v_laugh4
        k "You two make a really good team! This soup really is delicious!"

        hide hunter2_camp
        hide hunter2 compassion3
        show hunter_camp at center
        show hunter compassion2 at center
        voice audio.hunter_v_gratitude2
        hu "T-Thanks, Keitaro! I’m so glad you like it! You finished it up so fast!"

        show keitaro talking1 at right3
        voice audio.keitaro_v_agree1
        k "Ah, yeah… I guess I didn’t realize how hungry I was…"
        k "I feel asleep so fast after we finished well… you know… earlier!"

        if sx_hunter == True:
            show hunter talking2 at center
            voice audio.hunter_v_agree2a
            hu "R-Right…"

            hide keitaro_sleep
            hide keitaro talking1
            show keitaro2_sleep at right3
            show keitaro2 sad2 at right3
            voice audio.keitaro_v_apology2
            k "About that, Hunter… I’m really sorry for hurting you like that…"
            k "I should be more sensitive to how you feel when we have se-"

        show hunter surprised3 at center
        voice audio.hunter_v_compassion1b
        hu "Ahh! I-It really is okay!"
        hu "H-Here, keep eating your soup!"

        hide keitaro2_sleep
        hide keitaro2 sad2
        show keitaro_sleep at right3
        show keitaro surprised3 at right3
        voice audio.keitaro_v_hunter11
        k "H-Hunter, be careful you’ll-"

        play sound spillsoup
        show keitaro pain2 at right3
        voice audio.keitaro_v_pain3
        k "Oww! Hot, hot!" with vpunch

        show hunter surprised2 at center
        voice audio.hunter_v_panic3
        hu "O-Oh no!! Keitaro, I’m so sorry!!! I didn’t mean to spill it on you!!"

        show keitaro worry1 at right3
        voice audio.keitaro_v_compassion11
        k "T-That’s okay, Hunter… It was just an accident…"

        show hunter worry2 at center
        show hunter_sweat1 at center
        voice audio.hunter_v_keitaro7a
        hu "L-Let me help you – I’ll grab a new towel…!"

        hide hunter_camp
        hide hunter_sweat1
        hide hunter talking2
        with dissolve

        show keitaro_sleep at center
        show keitaro sad1 at center
        with move

        voice audio.keitaro_v_thinking4c
        k "I guess I embarrassed him by talking about what we did earlier again…"
        k "He must still be getting used to it."

        show keitaro shy2 at center
        voice audio.keitaro_v_aah2
        k "Ah, these clothes and sheets are covered in soup now…"

        $ shuffle_menu()
        $ working = False
        menu:
            k "Ah, these clothes and sheets are covered in soup now…{fast}"
            "Wait for Hunter.":
                $ working = True
                show keitaro thinking2 at center
                voice audio.keitaro_v_thinking4a
                k "I should probably wait for Hunter."

                show keitaro_sleep at right2
                show keitaro thinking2 at right2
                with move

                show hunter_camp at left2
                show hunter talking1 at left2
                with dissolve

                voice audio.hunter_v_keitaro1
                hu "I’m back, Keitaro! "

                show hunter worry1 at left2
                voice audio.hunter_v_apology6c4
                hu "I’m sorry, but I couldn’t find any new clothes for you to change into… "
                hu "It’s probably because today is laundry day… "

                show hunter shy3 at left2
                voice audio.hunter_v_doubt2
                hu "S-So… is it alright if I just take your clothes off?"
                hu "You d-don’t have to take it all off, though..!"

                show keitaro compassion3 at right2
                voice audio.keitaro_v_compassion10
                k "Ah, it’s okay, Hunter…! They were getting sticky anyways!"

                hide keitaro_sleep
                hide keitaro compassion3
                show keitaro_undie at right2
                show keitaro normal1 at right2
                with dissolve

                hide hunter_camp
                hide hunter shy3
                show hunter_camp_blush1 at left2
                show hunter shy3 at left2
                voice audio.hunter_v_mnn1b1
                hu "L-Let me take those clothes and the bed sheets to wash, Keitaro..!"

                show keitaro thinking2 at right2
                k "{i}(Hunter keeps glancing at my body… He must be having a hard time concentrating…){/i}"
            "Keep my clothes on.":
                $ working = True
                show keitaro thinking2 at center
                voice audio.keitaro_v_thinking4a
                k "I guess I should just keep my clothes on… I feel too weak to move around anyways…"

                show keitaro_sleep at right2
                show keitaro thinking2 at right2
                with move

                show hunter_camp at left2
                show hunter talking1 at left2
                with dissolve

                voice audio.hunter_v_keitaro1
                hu "I’m back, Keitaro! "

                show hunter worry1 at left2
                voice audio.hunter_v_apology6c4
                hu "I’m sorry, but I couldn’t find any new clothes for you to change into… "
                hu "It’s probably because today is laundry day… "

                show hunter shy3 at left2
                voice audio.hunter_v_doubt2
                hu "S-So… is it alright if I just take your clothes off?"
                hu "You d-don’t have to take it all off, though..!"

                show keitaro compassion3 at right2
                voice audio.keitaro_v_compassion10
                k "Ah, it’s okay, Hunter…! They were getting sticky anyways!"

                hide keitaro_sleep
                hide keitaro compassion3
                show keitaro_undie at right2
                show keitaro normal1 at right2
                with dissolve

                hide hunter_camp
                hide hunter shy3
                show hunter_camp_blush1 at left2
                show hunter shy3 at left2
                voice audio.hunter_v_mnn1b1
                hu "L-Let me take those clothes and the bed sheets to wash, Keitaro..!"

                show keitaro thinking2 at right2
                k "{i}(Hunter keeps glancing at my body… He must be having a hard time concentrating…){/i}"
            "Take off my shirt.":
                $ working = True
                $ score_hunter += 1
                show keitaro thinking2 at center
                voice audio.keitaro_v_thinking4a
                k "Better take my clothes off before it stains."

                hide keitaro_sleep
                hide keitaro thinking2
                show keitaro_undie at center
                show keitaro normal1 at center
                with dissolve

                show keitaro_undie at right2
                show keitaro normal1 at right2
                with move

                show hunter_camp at left2
                show hunter talking1 at left2
                with dissolve

                voice audio.hunter_v_keitaro1
                hu "Keitaro, I brought you a towel and-"

                hide hunter_camp
                hide hunter talking1
                show hunter_camp_blush1 at left2
                show hunter surprised2 at left2
                voice audio.hunter_v_surprised3b1
                hu "Wah!"
                hu "W-Why are you in your underwear?!"

                hide keitaro_undie
                hide keitaro normal1
                show keitaro2_undie at right2
                show keitaro2 worry1 at right2
                voice audio.keitaro_v_apology2
                k "S-Sorry… I know it’s embarrassing, but my clothes are soaked in soup…"

                show hunter worry2 at left2
                voice audio.hunter_v_disagree2
                hu "N-No! I-It’s okay… H-Here, let’s get these wet clothes and sheets off the bed. "

                hide keitaro2_undie
                hide keitaro2 worry1
                show keitaro_undie at right2
                show keitaro thinking2 at right2
                k "{i}(Hunter keeps glancing at my body… He must be having a hard time concentrating…){/i}"
            "Get naked.":
                $ working = True
                $ score_hunter += 1
                show keitaro thinking2 at center
                voice audio.keitaro_v_thinking4a
                k "Better take all my clothes off before they stain."

                hide keitaro_sleep
                hide keitaro thinking2
                show keitaro_naked at center
                show keitaro normal1 at center
                with dissolve

                show keitaro_naked at right2
                show keitaro normal1 at right2
                with move

                show hunter_camp at left2
                show hunter talking1 at left2
                with dissolve

                voice audio.hunter_v_keitaro1
                hu "Keitaro, I brought you a towel and-"

                hide hunter_camp
                hide hunter talking1
                show hunter_camp_blush2 at left2
                show hunter surprised2 at left2
                voice audio.hunter_v_surprised3b1
                hu "Wah!"
                hu "W-Why are you naked, Keitaro?!"

                hide keitaro_naked
                hide keitaro normal1
                show keitaro2_naked at right2
                show keitaro2 worry1 at right2
                voice audio.keitaro_v_apology2
                k "S-Sorry… I know it’s embarrassing, but my clothes are soaked in soup…"

                show hunter worry2 at left2
                voice audio.hunter_v_disagree2
                hu "N-No! I-It’s okay… H-Here, let’s get these wet clothes and sheets off the bed. "

                hide keitaro2_naked
                hide keitaro2 worry1
                show keitaro_naked at right2
                show keitaro thinking2 at right2
                k "{i}(Hunter keeps glancing at my body… He must be having a hard time concentrating…){/i}"

                show hunter talking2 at left2
                voice audio.hunter_v_keitaro2
                hu "H-Here’s a new pair of underwear too…"

                show keitaro talking2 at right2
                voice audio.keitaro_v_gratitude3a
                k "Thanks, Hunter!"

                hide keitaro_naked
                hide keitaro talking2
                show keitaro_undie at right2
                show keitaro normal1 at right2
                with dissolve

        hide hunter_camp_blush1
        hide hunter_camp_blush2
        hide hunter_camp
        hide hunter worry2
        hide hunter talking2
        show hunter2_camp_blush1 at left2
        show hunter2 sad2 at left2
        voice audio.hunter_v_apology6a4
        hu "I-I’m sorry again, Keitaro… You can use my blanket to cover up while I clean over here…"
        hu "Ahh… This is really embarrassing."

        show keitaro compassion3 at right2
        voice audio.keitaro_v_compassion10
        k "R-Relax, Hunter. I’m all good."

        hide keitaro_undie
        hide keitaro compassion3
        show keitaro_blanket at right2
        show keitaro relief1 at right2
        with dissolve

        voice audio.keitaro_v_relief4
        k "Whew… Good as new!"

        show keitaro pain1 at right2
        voice audio.keitaro_v_sick3a
        k "Achoo!" with vpunch

        show keitaro awkward1 at right2
        voice audio.keitaro_v_well2
        k "W-Well… Besides being sick."

        show hunter2 worry2 at left2
        voice audio.hunter_v_apology1
        hu "I-I’m really sorry, Keitaro… I didn’t mean to spill your lunch like that."

        show keitaro shy1 at right2
        voice audio.keitaro_v_hunter5
        k "Come on, Hunter. You already said sorry so many times. It’s fine."
        k "Besides, there’s still a lot of soup left."

        show keitaro talking1 at right2
        voice audio.keitaro_v_dontworry1
        k "And don't worry about feeding me. I'll eat while you take care of the sheets."

        hide hunter2_camp_blush1
        hide hunter2 worry2
        show hunter2_camp at left2
        show hunter2 talking2 at left2
        voice audio.hunter_v_itsokay1
        hu "A-Are you sure it's okay?"

        show keitaro talking1 at right2
        voice audio.keitaro_v_agree2
        k "Yup! Don’t worry about me."

        show hunter2 talking1 at left2
        voice audio.hunter_v_agree2b
        hu "O-Okay… I’ll get these all packed up and brought to the laundry room…"

        show hunter2_camp at center
        show hunter2 talking1 at center
        show keitaro_blanket at right
        show keitaro talking1 at right
        with move

        show natsumi_camp at left
        show natsumi surprised2 at left
        with dissolve

        voice audio.natsumi_v_surprised1
        n "Oh! There you are, you two! "

        hide hunter2_camp
        hide hunter2 talking1
        show hunter_camp at center
        show hunter surprised1 at center
        voice audio.hunter_v_natsumi3
        hu "A-Ah! Natsumi!"

        show keitaro talking1 at right
        voice audio.keitaro_v_greeting1
        k "Oh, hi *cough* Natsumi!"

        hide natsumi_camp
        hide natsumi surprised2
        show natsumi2_camp at left
        show natsumi2 compassion2 at left
        voice audio.natsumi_v_isee4
        n "So it’s just like Sir Aiden said… You really are sick, Keitaro! You look quite comfy in that blanket, though!"

        show keitaro smile1 at right
        voice audio.keitaro_v_sniff1b
        k "*sniff* Yeah, but it’s not so bad! Hunter has been doing a really good job of taking care of me."

        hide natsumi2_camp
        hide natsumi2 compassion2
        show natsumi_camp at left
        show natsumi talking4 at left
        voice audio.natsumi_v_surprised1
        n "Oh, that’s great to hear! Is there something I can do to help?"

        show hunter talking2 at center
        voice audio.hunter_v_conjunction2b
        hu "A-Actually, Natsumi… I was about to take these clothes and sheets to get them washed."

        show keitaro thinking2 at right
        voice audio.keitaro_v_thinking1
        k "We had an accident with some uhh… soup."

        show natsumi confused1 at left
        voice audio.natsumi_v_hunter2c
        n "Want me to help you out, Hunter? "

        show hunter compassion2 at center
        voice audio.hunter_v_agree5b
        hu "A-Ah…! Yes, please! T-Thank you, Natsumi!"

        show natsumi talking1 at left
        voice audio.natsumi_v_agree6a
        n "My pleasure!"
        n "Now, let’s go put all that in the laundry basket and get things out of the way."

        show hunter talking2 at center
        voice audio.hunter_v_keitaro2
        hu "I-In the meantime, Keitaro… you can sleep on my bed over there while we clean up your sheets."

        show keitaro talking1 at right
        voice audio.keitaro_v_agree5a
        k "Sure, Hunter. I’ll just finish the rest of the soup then I’ll rest a bit more."

        show hunter smile1 at center
        voice audio.hunter_v_goodbye2
        hu "We’ll see you soon, okay Keitaro?"

        voice audio.keitaro_v_gratitude3a
        k "Okay! Thank you, you two!"

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_bathroom_day with fade
        $ location = location_bathroom
        show screen location
        show screen timeline
        show screen quick_menu
        play music greatest_memories_casual loop
        play bgsound birds loop

        play sound tapwater
        show hunter_camp at left2
        show hunter normal1 at left2
        show natsumi_camp at right2
        show natsumi smile1 at right2
        voice audio.natsumi_v_laugh1
        n "It’s really good to see you and Keitaro talking again, Hunter."
        n "You two seem to be back to normal after what happened yesterday!"

        show hunter compassion2 at left2
        voice audio.hunter_v_agree5b
        hu "Y-Yes… It’s nice to be able to spend time with Keitaro again…"

        show hunter shy2 at left2
        hu "Though I can’t help but feel guilty for getting him sick…"

        show natsumi talking2 at right2
        voice audio.natsumi_v_unsure1
        n "It’s not your fault that your drawing fell into the lake!"

        show hunter shy3 at left2
        voice audio.hunter_v_mnn1b1
        hu "R-Right… Fell…"

        show natsumi talking1 at right2
        voice audio.natsumi_v_conjunction1
        n "Anyway, we should get these sheets and Keitaro’s clothes washed immediately."

        show natsumi talking3 at right2
        n "It’s very important to get any type of liquid, other than water of course, off the sheets before it dries, or it could stain the fabric permanently!"

        hide hunter_camp
        hide hunter shy3
        show hunter2_camp at left2
        show hunter2 thinking1 at left2
        voice audio.hunter_v_thinking1
        hu "A-Any liquid, huh…"

        show natsumi confused1 at right2
        voice audio.natsumi_v_compassion4
        n "…Erm, Hunter? Are you okay?"

        hide hunter2_camp
        hide hunter2 thinking1
        show hunter_camp at left2
        show hunter worry2 at left2
        voice audio.hunter_v_apology5
        hu "Y-Yes! Sorry! So what do we do?"

        show natsumi talking1 at right2
        voice audio.natsumi_v_unsure1d
        n "Well, we take these sheets and soak them in cold water, and while they’re soaking, we scrub them with soap to get the stains out!"
        n "Then we’ll run them through the washing machine to make sure they’re thoroughly clean!"

        show hunter smile1 at left2
        voice audio.hunter_v_agree2b
        hu "R-Right! You know a lot about this, Natsumi."

        show natsumi relief5 at right2
        voice audio.natsumi_v_unsure1
        n "I did earn my ‘Clothesline Badge’, after all!"
        n "I got it for helping Sir Aiden with the laundry around camp! "

        hide natsumi_camp
        hide natsumi relief5
        show natsumi2_camp at right2
        show natsumi2 thinking1 at right2
        voice audio.natsumi_v_conjunction4
        n "I don't know how, but almost every camper's bed sheets here are stained more often than I can expect."
        n "Would you believe me if I told you some of them have actually gotten so stained that their texture has gotten rather... crispy?"

        show hunter shy3 at left2
        hu "*gulp*"

        hide natsumi2_camp
        hide natsumi2 thinking1
        show natsumi_camp at right2
        show natsumi thinking3 at right2
        voice audio.natsumi_v_thinking3a
        n "And speaking of which… did you bring some milk or cream with you for the soup, Hunter?"

        show hunter confused3 at left2
        voice audio.hunter_v_confused3
        hu "H-Huh?"

        show natsumi confused2 at right2
        voice audio.natsumi_v_confused1a
        n "W-Wait… this can’t be cream! It’s all sticky!"

        hide hunter_camp
        hide hunter confused3
        show hunter_camp_blush2 at left2
        show hunter worry1 at left2
        hu "{i}(H-H-H-H-He touched it!!!!!!!!!!!){/i}"

        hide natsumi_camp
        hide natsumi confused2
        show natsumi2_camp at right2
        show natsumi2 talking3 at right2
        voice audio.natsumi_v_thinking2b
        n "*sniff* Smells funny too."

        show hunter pain1 at left2
        voice audio.hunter_v_natsumi3
        hu "N-N-Natsumi, please don’t…!"

        show natsumi2 thinking1 at right2
        voice audio.natsumi_v_thinking3b
        n "Hmm… Is this what I think it is…?"

        $ shuffle_menu()
        $ working = False
        menu:
            n "Hmm… Is this what I think it is…?{fast}"
            "They're blanket babies.":
                $ working = True
                $ score_hunter -= 1
                hu "{i}(Wahhh! I can’t tell Natsumi that!){/i}"

                show hunter worry1 at left2
                voice audio.hunter_v_panic7b
                hu "A-Ah! D-D-D-Don’t worry about that, Natsumi!!"

                show natsumi2 confused2 at right2
                voice audio.natsumi_v_hunter3a
                n "W-Why are you panicking, Hunter? It just looks like a lot of drool."

                hide natsumi2_camp
                hide natsumi2 confused2
                show natsumi_camp at right2
                show natsumi thinking1 at right2
                voice audio.natsumi_v_conjunction2
                n "I always find the same stuff on Yoichi’s sheets. I catch him sleeping with his mouth open… and lots of drool on his pillow. "

                show hunter talking1 at left2
                voice audio.hunter_v_agree1a
                hu "R-Right… I-It must be that…!"

                show natsumi thinking1 at right2
                voice audio.natsumi_v_thinking2a
                n "Although… it’s on Keitaro’s shorts too. You guys must sleep rather strangely. How did Keitaro get drool on his shorts?"
                n "Unless… this is something else… It’s much stickier than drool…"

                show hunter angry4 at left2
                voice audio.hunter_v_natsumi5
                hu "S-Stop touching it, Natsumi…!"

                show natsumi surprised2 at right2
                voice audio.natsumi_v_surprised4a
                n "AHA! I know what this is!"

                show hunter worry1 at left2
                voice audio.hunter_v_panic7c
                hu "W-Wah!"

                show natsumi grin1 at right2
                voice audio.natsumi_v_laugh1
                n "It’s SNOT, isn’t it?! Must have come from his runny nose! That makes more sense! "
            "It really is just the soup!":
                $ working = True
                show hunter worry2 at left2
                voice audio.hunter_v_doubt2
                hu "It really is just the soup, Natsumi! You don’t have to worry about it."
                hu "We must have used an ingredient that accidentally made it sticky."

                hide natsumi2_camp
                hide natsumi2 thinking1
                show natsumi_camp at right2
                show natsumi thinking1 at right2
                voice audio.natsumi_v_thinking3a
                n "I don’t think so, Hunter… It looks a lot like the stuff I find on Yoichi’s sheets all the time."

                voice audio.natsumi_v_doubt3
                n "Maybe it’s…"

                show hunter angry4 at left2
                voice audio.hunter_v_natsumi5
                hu "S-Stop touching it, Natsumi…!"

                show natsumi surprised2 at right2
                voice audio.natsumi_v_surprised4a
                n "AHA! I know what this is!"

                show hunter worry1 at left2
                voice audio.hunter_v_panic7c
                hu "W-Wah!"

                show natsumi grin1 at right2
                voice audio.natsumi_v_laugh1
                n "It’s SNOT, isn’t it?! Must have come from his runny nose! That makes more sense! "
            "It's drool!":
                $ working = True
                $ score_hunter += 1
                show hunter sad2 at left2
                voice audio.hunter_v_conjunction4e
                hu "I-It’s probably just drool, Natsumi. You know how much of a heavy sleeper Keitaro is."

                hide natsumi2_camp
                hide natsumi2 thinking1
                show natsumi_camp at right2
                show natsumi talking1 at right2
                voice audio.natsumi_v_agree3a
                n "Yeah, that makes sense! If he sleeps with his mouth open like Yoichi, I’m sure his drool would get all over his sheets and pillow!"

                show natsumi confused1 at right2
                voice audio.natsumi_v_conjunction4
                n "Although… it’s on Keitaro’s shorts too. You guys must sleep rather strangely. How did Keitaro get drool on his shorts?"
                n "Unless… this is something else… It’s much stickier than drool…"

                show hunter angry4 at left2
                voice audio.hunter_v_natsumi5
                hu "S-Stop touching it, Natsumi…!"

                show natsumi surprised2 at right2
                voice audio.natsumi_v_surprised4a
                n "AHA! I know what this is!"

                show hunter worry1 at left2
                voice audio.hunter_v_panic7c
                hu "W-Wah!"

                show natsumi grin1 at right2
                voice audio.natsumi_v_laugh1
                n "It’s SNOT, isn’t it?! Must have come from his runny nose! That makes more sense! "
            "It's snot!":
                $ working = True
                $ score_natsumi += 1
                show hunter surprised3 at left2
                voice audio.hunter_v_surprised2
                hu "I think it’s snot, Natsumi! Keitaro might have a runny nose. He is sick, after all."

                hide natsumi2_camp
                hide natsumi2 thinking1
                show natsumi_camp at right2
                show natsumi surprised2 at right2
                voice audio.natsumi_v_surprised1
                n "Oh, that makes sense! I’m sure eating the soup made his nose a little leakier as well."

                show natsumi thinking1 at right2
                voice audio.natsumi_v_thinking3a
                n "It does seem odd that the snot made it all the way down to Keitaro’s shorts, though…"

                show hunter worry1 at left2
                voice audio.hunter_v_panic7b
                hu "A-Ah… He must have just not noticed it dripping!"
                hu "H-He’s really out of it right now, after all…"

                show natsumi compassion1 at right2
                voice audio.natsumi_v_agree3a
                n "Yeah, that’s true! Poor Keitaro, he really must be feeling bad!"

        show hunter worry2 at left2
        hu "{i}(Natsumi, you’re gonna give me a heart attack…){/i}"

        show natsumi smile1 at right2
        voice audio.natsumi_v_here
        n "Make sure you give Keitaro some orange juice later to get rid of those sniffles, alright?"

        hide hunter_camp_blush2
        hide hunter worry2
        hide hunter worry1
        show hunter_camp at left2
        show hunter shy1 at left2
        show hunter_sweat1 at left2
        voice audio.hunter_v_agree2a
        hu "O-Okay…"

        show natsumi talking1 at right2
        voice audio.natsumi_v_conjunction1
        n "Anyway, let’s continue with the laundry shall we?"

        hide hunter_sweat1
        show hunter talking2 at left2
        voice audio.hunter_v_agree3f
        hu "Alright… I’ll soak these in cold water immediately."

        show natsumi talking1 at right2
        voice audio.natsumi_v_agree6a
        n "Okay! Let me just get some detergent over here to remove those stains."
        n "You can use that hose for the water."

        show hunter confused2 at left2
        voice audio.hunter_v_thinking4
        hu "Oh, alright… Hmm let’s see…"

        play sound valve
        show hunter worry1 at left2
        voice audio.hunter_v_surprised3g
        hu "W-Wah!!" with vpunch

        play sound splash
        hide natsumi_camp
        hide natsumi talking1
        show natsumi_camp_wet at right2
        show natsumi surprised1 at right2
        with flash

        hide hunter_camp
        hide hunter worry1
        show hunter2_camp at left2
        show hunter2 worry1 at left2
        voice audio.hunter_v_panic2
        hu "O-Oh no…"

        show natsumi surprised2 at right2
        voice audio.natsumi_v_surprised1
        n "Oops… Guess I was the one who got washed instead! Hahaha!"

        show hunter2 worry2 at left2
        voice audio.hunter_v_apology2
        hu "I-I’m so sorry, Natsumi! I didn’t mean to-"

        show natsumi laugh1 at right2
        voice audio.natsumi_v_laugh3
        n "Haha, it’s alright, Hunter. It’s just water, after all. I can dry up!"

        show natsumi compassion5 at right2
        n "But I suppose I do need to go and get changed now… "

        $ shuffle_menu()
        $ working = False
        menu:
            n "But I suppose I do need to go and get changed now… {fast}"
            "I'll dry you off!" if score_hunter >= 0:
                $ working = True
                $ score_hunter -= 1
                show hunter2 shy2 at left2
                voice audio.hunter_v_i1
                hu "If you want, I-I can help dry you off, Natsumi."

                show natsumi compassion3 at right2
                voice audio.natsumi_v_surprised1b
                n "O-Oh, I don’t think that’s necessary, Hunter."
                n "Besides, Keitaro needs those clean sheets as soon as possible. "

                hide hunter2_camp
                hide hunter2 thinking1
                show hunter_camp at left2
                show hunter surprised1 at left2
                voice audio.hunter_v_surprised2
                hu "O-Oh, that’s right! You can leave the rest to me."

                show natsumi sad2 at right2
                voice audio.natsumi_v_apology3
                n "I’m sorry I have to leave so soon, Hunter."
                n "Will you be alright finishing up the laundry on your own?"

                show hunter talking2 at left2
                voice audio.hunter_v_agree4b
                hu "I-I think so…"

                show natsumi talking1 at right2
                voice audio.natsumi_v_agree5a
                n "Alright! I’ll leave it to you then!"

                hide natsumi_camp_wet
                hide natsumi talking1
                with dissolve

                show hunter sigh1 at left2
                hu "{i}(I can’t believe Natsumi actually touched mine and Keitaro’s…. juices earlier…){/i}"
                hu "{i}(I guess I’ll have to be more careful about that next time.){/i}"
                hu "{i}(I can’t let that distract me! I have to get this done for Keitaro!){/i}"

                jump day11_hunteraftercheat
            "I'll find you some extra clothes!" if score_hunter >= 0:
                $ working = True
                $ score_hunter -= 1
                hide hunter2_camp
                hide hunter2 worry2
                show hunter_camp at left2
                show hunter talking2 at left2
                voice audio.hunter_v_natsumi2
                hu "Please let me get some extra clothes from the cabin for you."

                show natsumi compassion3 at right2
                voice audio.natsumi_v_surprised1b
                n "O-Oh, I don’t think that’s necessary, Hunter."
                n "Besides, Keitaro needs those clean sheets as soon as possible. "

                hide hunter2_camp
                hide hunter2 talking2
                show hunter_camp at left2
                show hunter surprised1 at left2
                voice audio.hunter_v_surprised2
                hu "O-Oh, that’s right! You can leave the rest to me."

                show natsumi sad2 at right2
                voice audio.natsumi_v_apology3
                n "I’m sorry I have to leave so soon, Hunter."
                n "Will you be alright finishing up the laundry on your own?"

                show hunter talking2 at left2
                voice audio.hunter_v_agree4b
                hu "I-I think so…"

                show natsumi talking1 at right2
                voice audio.natsumi_v_agree5a
                n "Alright! I’ll leave it to you then!"

                hide natsumi_camp_wet
                hide natsumi talking1
                with dissolve

                show hunter sigh1 at left2
                hu "{i}(I can’t believe Natsumi actually touched mine and Keitaro’s…. juices earlier…){/i}"
                hu "{i}(I guess I’ll have to be more careful about that next time.){/i}"
                hu "{i}(I can’t let that distract me! I have to get this done for Keitaro!){/i}"

                jump day11_hunteraftercheat
            "Yeah, you don't want to get sick too.":
                $ working = True
                hide hunter2_camp
                hide hunter2 worry2
                show hunter_camp at left2
                show hunter talking2 at left2
                voice audio.hunter_v_natsumi2
                hu "I think you’re right, Natsumi. You don’t want to catch a cold like Keitaro."

                show hunter thinking2 at left2
                voice audio.hunter_v_doubt1
                hu "You should get some extra clothes in the cabin quick. I can take care of the laundry for now."

                show natsumi sad2 at right2
                voice audio.natsumi_v_apology3
                n "I’m sorry I have to leave so soon, Hunter."
                n "Will you be alright finishing up the laundry on your own?"

                show hunter talking2 at left2
                voice audio.hunter_v_agree4b
                hu "I-I think so…"

                show natsumi talking1 at right2
                voice audio.natsumi_v_agree5a
                n "Alright! I’ll leave it to you then!"

                hide natsumi_camp_wet
                hide natsumi talking1
                with dissolve

                show hunter sigh1 at left2
                hu "{i}(I can’t believe Natsumi actually touched mine and Keitaro’s…. juices earlier…){/i}"
                hu "{i}(I guess I’ll have to be more careful about that next time.){/i}"
                hu "{i}(I can’t let that distract me! I have to get this done for Keitaro!){/i}"

                jump day11_hunteraftercheat
            "You can change while I do the laundry.":
                $ working = True
                $ score_hunter +=1
                hide hunter2_camp
                hide hunter2 worry2
                show hunter_camp at left2
                show hunter talking2 at left2
                voice audio.hunter_v_natsumi2
                hu "You can go change back in the cabin, Natsumi. And I can do the laundry!"

                show natsumi talking1 at right2
                voice audio.natsumi_v_gratitude2
                n "Why thank you, Hunter. I’m sure Keitaro will appreciate that!"

                show natsumi sad2 at right2
                voice audio.natsumi_v_apology3
                n "I’m sorry I have to leave so soon, Hunter."
                n "Will you be alright finishing up the laundry on your own?"

                show hunter talking2 at left2
                voice audio.hunter_v_agree4b
                hu "I-I think so…"

                show natsumi talking1 at right2
                voice audio.natsumi_v_agree5a
                n "Alright! I’ll leave it to you then!"

                hide natsumi_camp_wet
                hide natsumi talking1
                with dissolve

                show hunter sigh1 at left2
                hu "{i}(I can’t believe Natsumi actually touched mine and Keitaro’s…. juices earlier…){/i}"
                hu "{i}(I guess I’ll have to be more careful about that next time.){/i}"
                hu "{i}(I can’t let that distract me! I have to get this done for Keitaro!){/i}"

                jump day11_hunteraftercheat
            "You should take off your clothes!" if score_hunter < 0:
                $ working = True
                $ score_hunter -= 20
                hide hunter2_camp
                hide hunter2 worry2
                show hunter_camp at left2
                show hunter talking1 at left2
                voice audio.hunter_v_natsumi1
                hu "Y-You should take off your clothes…!"

                show hunter_camp at center
                show hunter worry1 at center
                with move

                show natsumi panic1 at right2
                voice audio.natsumi_v_wait4
                n "A-Ah! Hunter…! Wait!"

                hide natsumi_camp_wet
                hide natsumi panic1
                show natsumi_naked at right2
                show natsumi awkward1 at right2
                with dissolve

                show hunter smile1 at center
                show hunter_sweat1 at center
                voice audio.hunter_v_agree3d
                hu "T-There! "

                hide natsumi_naked
                hide natsumi awkward1
                show natsumi2_naked at right2
                show natsumi2 thinking1 at right2
                voice audio.natsumi_v_thinking2a
                n "Umm… Why did you strip me naked…?"

                show hunter_camp at left2
                show hunter shy3 at left2
                show hunter_sweat1 at left2
                with move

                voice audio.hunter_v_i1
                hu "I-I just thought that I might as well wash your clothes since you got wet and all…!"

                show natsumi2 compassion1 at right2
                voice audio.natsumi_v_unsure1b
                n "Then you should take your clothes off too, if you don’t wanna get soaked~"

                show hunter talking1 at left2
                voice audio.hunter_v_agree2a
                hu "A-Ah…! O-Of course…!"

                hide hunter_camp
                hide hunter talking1
                show hunter_naked at left2
                show hunter shy1 at left2
                with dissolve

                hide natsumi2_naked
                hide natsumi2 compassion1
                show natsumi_naked at right2
                show natsumi panic1 at right2
                voice audio.natsumi_v_panic2
                n "Wha- I didn’t expect you’d actually do it..! I was just kidding! "

                hide hunter_naked
                hide hunter shy1
                hide hunter_sweat1
                show hunter_naked_blush1 at left2
                show hunter confused2 at left2
                voice audio.hunter_v_confused2
                hu "H-Huh???"

                show natsumi laugh2 at right2
                voice audio.natsumi_v_laugh1
                n "Hahaha! It’s not like you at all to panic this much, Hunter!"

                hide hunter_naked_blush1
                hide hunter confused2
                show hunter2_naked_blush1 at left2
                show hunter2 sigh1 at left2
                voice audio.hunter_v_apology6d
                hu "*sigh* I’m sorry…"

                show natsumi thinking1 at right2
                voice audio.natsumi_v_thinking3a
                n "You’ve been acting a little weird since we started doing the laundry, actually."

                show natsumi confused2 at right2
                voice audio.natsumi_v_worry1c
                n "Did something happen earlier? Like with you and Keitaro…?"

                $ renpy.music.stop(channel='music', fadeout = 3.0)
                hide hunter2_naked_blush1
                hide hunter2 sigh1
                show hunter_naked_hard_blush2 at left2
                show hunter worry1 at left2
                show hunter_sweat1 at left2
                voice audio.hunter_v_panic7b
                hu "W-Wah! Me and Keitaro?! N-No…! We didn’t do anything…!" with vpunch

                show natsumi surprised1 at right2
                voice audio.natsumi_v_surprised1
                n "Oh! It got bigger! "

                show hunter worry1 at left2
                voice audio.hunter_v_apology6f
                hu "I-I’m sorry…! I-I just remembered what Keitaro did to me…! "

                show natsumi confused1 at right2
                voice audio.natsumi_v_question1
                n "Keitaro did what to you, Hunter…?"

                show hunter worry1 at left2
                voice audio.hunter_v_panic7b
                hu "I-It’s really nothing, Natsumi! L-Let’s keep doing the laundry…!"

                show natsumi thinking1 at right2
                voice audio.natsumi_v_compassion3
                n "Hmm… There’s something you’re not telling me. Maybe I should ask Keitaro-"

                show hunter worry1 at left2
                voice audio.hunter_v_disagree3
                hu "N-NO! Don’t…!!" with vpunch

                hide hunter_naked_hard_blush2
                hide hunter worry1
                show hunter2_naked_hard_blush2 at left2
                show hunter2 thinking1 at left2
                voice audio.hunter_v_doubt2
                hu "The truth is…"

                show hunter2 thinking2 at left2
                hu "I…"

                show hunter2 sigh2 at left2
                voice audio.hunter_v_sigh5c
                hu "I did ‘it’ with him this morning…"

                show natsumi confused2 at right2
                voice audio.natsumi_v_confused3e
                n "Huh? I don’t get it… Eat? As in like breakfast…? "

                show hunter2 talking2 at left2
                voice audio.hunter_v_disagree1
                hu "N-No… Natsumi… *sigh* How do I even say this…?"

                show natsumi compassion2 at right2
                voice audio.natsumi_v_compassion6a
                n "You don’t have to be shy, Hunter~! You can tell me exactly what it is!"

                show hunter2 thinking1 at left2
                voice audio.hunter_v_doubt2
                hu "Umm… Keitaro and I… did ‘touchy-naughty’ stuff together..."

                show natsumi surprised1 at right2
                voice audio.natsumi_v_surprised1d
                n "Ohhh! You guys had sex?!"

                hide hunter2_naked_hard_blush2
                hide hunter2 thinking1
                show hunter_naked_hard_blush2 at left2
                show hunter shy3 at left2
                voice audio.hunter_v_natsumi5
                hu "S-Shh, Natsumi…! Someone might hear that…!"

                hide natsumi_naked
                hide natsumi surprised1
                show natsumi2_naked_blush1 at right2
                show natsumi2 thinking1 at right2
                voice audio.natsumi_v_isee2
                n "So, that’s why the sheets were dirty! That makes a lot more sense now!"

                show natsumi2 laugh1 at right2
                voice audio.natsumi_v_laugh2
                n "Looking at your body, I’m not surprised Keitaro would want to do “it” with you, Hunter."

                hide natsumi2_naked_blush1
                hide natsumi2 thinking1
                show natsumi_naked_hard_blush1 at right2
                show natsumi thinking1 at right2
                voice audio.natsumi_v_conjunction2
                n "I’ve never really had sex with anyone before! Maybe we should do it too!"

                show hunter worry1 at left2
                voice audio.hunter_v_panic7c
                hu "Wah! Natsumi…! Y-You’ve gotten hard too…!"

                show natsumi confident1 at right2
                voice audio.natsumi_v_comeon1
                n "Let’s do it right now, since we’re already naked and all~"

                show hunter shy3 at left2
                voice audio.hunter_v_mnn1d
                hu "Nnn… I-I guess we could… I can’t just go outside with this sticking out, after all…"
                hu "Besides… I haven’t gotten off at all when Keitaro and I did it…"

                show natsumi laugh1 at right2
                voice audio.natsumi_v_laugh2
                n "Then we’ll get off together~!"

                show natsumi playful1 at right2
                voice audio.natsumi_v_promisegentle1
                n "And I think I know just how we should do it too~!"

                jump day11_huntercheat
            "Let me wash your clothes!" if score_hunter < 0:
                $ working = True
                $ score_hunter -= 20
                hide hunter2_camp
                hide hunter2 worry2
                show hunter_camp at left2
                show hunter talking1 at left2
                voice audio.hunter_v_natsumi1
                hu "Let me wash your clothes…!"

                show hunter_camp at center
                show hunter worry1 at center
                with move

                show natsumi panic1 at right2
                voice audio.natsumi_v_wait4
                n "A-Ah! Hunter…! Wait!"

                hide natsumi_camp_wet
                hide natsumi panic1
                show natsumi_naked at right2
                show natsumi awkward1 at right2
                with dissolve

                show hunter smile1 at center
                show hunter_sweat1 at center
                voice audio.hunter_v_agree3d
                hu "T-There! I can put this together with the laundry…!"

                show hunter_camp at left2
                show hunter thinking2 at left2
                show hunter_sweat1 at left2
                with move

                hide natsumi_naked
                hide natsumi awkward1
                show natsumi2_naked at right2
                show natsumi2 compassion1 at right2
                voice audio.natsumi_v_unsure1b
                n "Then you should take your clothes off too, if you don’t wanna get soaked~"

                show hunter talking1 at left2
                voice audio.hunter_v_agree2a
                hu "A-Ah…! O-Of course…!"

                hide hunter_camp
                hide hunter talking1
                show hunter_naked at left2
                show hunter shy1 at left2
                with dissolve

                hide natsumi2_naked
                hide natsumi2 compassion1
                show natsumi_naked at right2
                show natsumi panic1 at right2
                voice audio.natsumi_v_panic2
                n "Wha- I didn’t expect you’d actually do it..! I was just kidding! "

                hide hunter_naked
                hide hunter shy1
                hide hunter_sweat1
                show hunter_naked_blush1 at left2
                show hunter confused2 at left2
                voice audio.hunter_v_confused2
                hu "H-Huh???"

                show natsumi laugh2 at right2
                voice audio.natsumi_v_laugh1
                n "Hahaha! It’s not like you at all to panic this much, Hunter!"

                hide hunter_naked_blush1
                hide hunter confused2
                show hunter2_naked_blush1 at left2
                show hunter2 sigh1 at left2
                voice audio.hunter_v_apology6d
                hu "*sigh* I’m sorry…"

                show natsumi thinking1 at right2
                voice audio.natsumi_v_thinking3a
                n "You’ve been acting a little weird since we started doing the laundry, actually."

                show natsumi confused2 at right2
                voice audio.natsumi_v_worry1c
                n "Did something happen earlier? Like with you and Keitaro…?"

                $ renpy.music.stop(channel='music', fadeout = 3.0)
                hide hunter2_naked_blush1
                hide hunter2 sigh1
                show hunter_naked_hard_blush2 at left2
                show hunter worry1 at left2
                show hunter_sweat1 at left2
                voice audio.hunter_v_panic7b
                hu "W-Wah! Me and Keitaro?! N-No…! We didn’t do anything…!" with vpunch

                show natsumi surprised1 at right2
                voice audio.natsumi_v_surprised1
                n "Oh! It got bigger! "

                show hunter worry1 at left2
                voice audio.hunter_v_apology6f
                hu "I-I’m sorry…! I-I just remembered what Keitaro did to me…! "

                show natsumi confused1 at right2
                voice audio.natsumi_v_question1
                n "Keitaro did what to you, Hunter…?"

                show hunter worry1 at left2
                voice audio.hunter_v_panic7b
                hu "I-It’s really nothing, Natsumi! L-Let’s keep doing the laundry…!"

                show natsumi thinking1 at right2
                voice audio.natsumi_v_compassion3
                n "Hmm… There’s something you’re not telling me. Maybe I should ask Keitaro-"

                show hunter worry1 at left2
                voice audio.hunter_v_disagree3
                hu "N-NO! Don’t…!!" with vpunch

                hide hunter_naked_hard_blush2
                hide hunter worry1
                show hunter2_naked_hard_blush2 at left2
                show hunter2 thinking1 at left2
                voice audio.hunter_v_doubt2
                hu "The truth is…"

                show hunter2 thinking2 at left2
                hu "I…"

                show hunter2 sigh2 at left2
                voice audio.hunter_v_sigh5c
                hu "I did ‘it’ with him this morning…"

                show natsumi confused2 at right2
                voice audio.natsumi_v_confused3e
                n "Huh? I don’t get it… Eat? As in like breakfast…? "

                show hunter2 talking2 at left2
                voice audio.hunter_v_disagree1
                hu "N-No… Natsumi… *sigh* How do I even say this…?"

                show natsumi compassion2 at right2
                voice audio.natsumi_v_compassion6a
                n "You don’t have to be shy, Hunter~! You can tell me exactly what it is!"

                show hunter2 thinking1 at left2
                voice audio.hunter_v_doubt2
                hu "Umm… Keitaro and I… did ‘touchy-naughty’ stuff together..."

                show natsumi surprised1 at right2
                voice audio.natsumi_v_surprised1d
                n "Ohhh! You guys had sex?!"

                hide hunter2_naked_hard_blush2
                hide hunter2 thinking1
                show hunter_naked_hard_blush2 at left2
                show hunter shy3 at left2
                voice audio.hunter_v_natsumi5
                hu "S-Shh, Natsumi…! Someone might hear that…!"

                hide natsumi_naked
                hide natsumi surprised1
                show natsumi2_naked_blush1 at right2
                show natsumi2 thinking1 at right2
                voice audio.natsumi_v_isee2
                n "So, that’s why the sheets were dirty! That makes a lot more sense now!"

                show natsumi2 laugh1 at right2
                voice audio.natsumi_v_laugh2
                n "Looking at your body, I’m not surprised Keitaro would want to do “it” with you, Hunter."

                hide natsumi2_naked_blush1
                hide natsumi2 thinking1
                show natsumi_naked_hard_blush1 at right2
                show natsumi thinking1 at right2
                voice audio.natsumi_v_conjunction2
                n "I’ve never really had sex with anyone before! Maybe we should do it too!"

                show hunter worry1 at left2
                voice audio.hunter_v_panic7c
                hu "Wah! Natsumi…! Y-You’ve gotten hard too…!"

                show natsumi confident1 at right2
                voice audio.natsumi_v_comeon1
                n "Let’s do it right now, since we’re already naked and all~"

                show hunter shy3 at left2
                voice audio.hunter_v_mnn1d
                hu "Nnn… I-I guess we could… I can’t just go outside with this sticking out, after all…"
                hu "Besides… I haven’t gotten off at all when Keitaro and I did it…"

                show natsumi laugh1 at right2
                voice audio.natsumi_v_laugh2
                n "Then we’ll get off together~!"

                show natsumi playful1 at right2
                voice audio.natsumi_v_promisegentle1
                n "And I think I know just how we should do it too~!"

                jump day11_huntercheat

    label day11_huntercheat:
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

        scene sx crack_natsumixhunter_u1 with fade
        $ location = location_bathroom
        show screen location
        show screen timeline
        show screen quick_menu
        play music opposites_attract loop

        voice audio.hunter_vsxu0_line1
        hu "A-Are you sure you wanna do it this way, Natsumi?"

        voice audio.natsumi_vsxu0_line1
        n "Yeah~! Isn’t this exciting? We can both play with each other in this position~"

        voice audio.natsumi_vsxu0_line2
        n "And what’s nice is I get to get a good view of your cute butt and dick too!"

        voice audio.hunter_vsxu0_line2
        hu "A-Ahh… Well… yours is really big and long, Natsumi…"

        voice audio.natsumi_vsxu0_line3
        n "Why don’t you go first and show me how you did it with Keitaro?"

        voice audio.hunter_vsxu0_line3
        hu "Um... I... kinda put it in my mouth... Like this..."

        show sx crack_natsumixhunter_u2 with Dissolve(0.25)
        voice audio.hunter_vsxu0_line4
        hu "Mmm..."

        voice audio.natsumi_vsxu0_line4
        n "W-Wow…! That feels really good, Hunter…"

        show sx crack_natsumixhunter_u3 with Dissolve(0.25)
        voice audio.hunter_vsxu0_line5
        hu "Fwah…!"

        voice audio.natsumi_vsxu0_line5
        n "Why did you stop, Hunter…? "

        voice audio.hunter_vsxu0_line6
        hu "Y-You’re too big… It’s hitting my throat a little…."

        voice audio.natsumi_vsxu0_line6
        n "Ah… Let me try yours then…"

        show sx crack_natsumixhunter_u4 with Dissolve(0.25)
        voice audio.natsumi_vsxu0_line7
        n "Mmhhh…"

        voice audio.hunter_vsxu0_line7
        hu "Wahhh…"

        show sx crack_natsumixhunter_u5 with Dissolve(0.25)
        voice audio.natsumi_vsxu0_line8
        n "Haa… You taste really sweet, Hunter…"

        voice audio.hunter_vsxu0_line8
        hu "Natsumi… Y-Your tongue… I-It tickles…!"

        voice audio.natsumi_vsxu0_line9
        n "You can try that on mine too, if you’d like…"

        show sx crack_natsumixhunter_u6 with Dissolve(0.25)
        voice audio.hunter_vsxu0_line9
        hu "Annhh…."

        voice audio.natsumi_vsxu0_line10
        n "Hnnn… Mmmm… Yes, Hunter. Just like that. "

        voice audio.natsumi_vsxu0_line11
        n "Now, hold still while I put my fingers here…"

        show sx crack_natsumixhunter_u7 with Dissolve(0.25)
        voice audio.hunter_vsxu0_line10
        hu "M-Mngh…!"

        voice audio.natsumi_vsxu0_line11b1
        n "Hahhh… It’s really tight in here…."

        show sx crack_natsumixhunter_u8 with Dissolve(0.25)
        voice audio.natsumi_vsxu0_line12
        n "I’ll make sure you get off too, alright? Just keep up and enjoy it with me…"

        show sx crack_natsumixhunter_u9 with Dissolve(0.25)
        voice audio.natsumi_vsxu0_line13
        n "Mmmhh…"

        voice audio.hunter_vsxu0_line11
        hu "Hmmm…."

        show sx crack_natsumixhunter_u10 with Dissolve(0.25)
        voice audio.natsumi_vsxu0_line14
        n "Mmmmm… Ahmmm…. Nnn…"

        voice audio.hunter_vsxu0_line12
        hu "Ahm… Hnnn… Mmmmm…"

        show sx crack_natsumixhunter_u11 with Dissolve(0.25)
        voice audio.natsumi_vsxu0_line15
        n "Mmmmm! Mmm! Nnn!"

        voice audio.hunter_vsxu0_line13
        hu "Mmmm! Mmmmhh! Ahmmmm!"

        show sx crack_natsumixhunter_u12 with Dissolve(0.25)
        voice audio.hunter_vsxu0_line14
        hu "Annhh….! Hmmhhh!!"

        voice audio.natsumi_vsxu0_line16
        n "Haaa…!! I’m gonna-"

        show sx crack_natsumixhunter_u13 with Dissolve(0.25)
        voice audio.natsumi_vsxu0_line17
        n "*moans* "

        voice audio.hunter_vsxu0_line15
        hu "*moans* "

        show sx crack_natsumixhunter_u14 with Dissolve(0.25)

        voice audio.hunter_vsxu0_line16
        hu "*cough* *cough*"

        voice audio.natsumi_vsxu0_line18
        n "Hahhhh…."

        show sx crack_natsumixhunter_u15 with Dissolve(0.25)
        voice audio.natsumi_vsxu0_line19
        n "Haha, you finally got off, Hunter…"

        voice audio.hunter_vsxu0_line17
        hu "Y-Yeah… You came a lot too, Natsumi…"

        voice audio.natsumi_vsxu0_line20
        n "Looks like we need to get washed too after all this mess…"

        voice audio.hunter_vsxu0_line18
        hu "R-Right…"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        play bgsound sfxloop_shower
        $ renpy.pause (2.0, hard=True)
        $ renpy.music.stop(channel='bgsound', fadeout = 0.0)
        play sound clotheschanging
        $ renpy.pause (1.0, hard=True)

        scene bg_bathroom_day with fade
        $ location = location_bathroom
        show screen location
        show screen timeline
        show screen quick_menu
        play music greatest_memories_casual loop

        show hunter2_camp at left2
        show hunter2 thinking1 at left2
        show natsumi_camp at right2
        show natsumi talking1 at right2
        voice audio.natsumi_v_agree6a
        n "Alright~ Now we’re all clean and dressed up again~!"

        show hunter2 shy2 at left2
        voice audio.hunter_v_natsumi2
        hu "Umm… Natsumi…?"

        show natsumi talking2 at right2
        voice audio.natsumi_v_hunter2c
        n "Yes, Hunter?"

        show hunter2 shy5 at left2
        voice audio.hunter_v_doubt3
        hu "Please don’t tell Keitaro we did that together…"

        show natsumi smile1 at right2
        voice audio.natsumi_v_agree4a
        n "Sure thing, Hunter! I swear I won’t tell a soul~!"

        show hunter2 sigh1 at left2
        voice audio.hunter_v_relief4c3
        hu "Whew… I still can’t believe we went that far…"

        show natsumi laugh3 at right2
        voice audio.natsumi_v_unsure1d
        n "Well, at least you had fun, right? You look like you really needed it from nursing Keitaro the whole day!"

        show hunter2 shy1 at left2
        voice audio.hunter_v_agree4d2
        hu "I-I guess you can put it that way…"

        hide hunter2_camp
        hide hunter2 shy1
        show hunter_camp at left2
        show hunter talking1 at left2
        voice audio.hunter_v_conjunction1a2
        hu "Anyway, I think I should get this laundry done! You can go ahead and work on your other chores, Natsumi…!"

        show natsumi confused1 at right2
        voice audio.natsumi_v_question1
        n "Hmm? Are you sure you don’t need my help?"

        show hunter shy1 at left2
        voice audio.hunter_v_agree5a
        hu "I-I can do it…!"

        show natsumi talking1 at right2
        voice audio.natsumi_v_agree5a
        n "Alright! I’ll leave it to you then!"

        voice audio.natsumi_v_goodbye1
        n "Just call me back if you need help, okay?"

        voice audio.hunter_v_agree2b
        hu "Okay…!"

        jump day11_hunteraftercheat

    label day11_hunteraftercheat:
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)
        $ time_transition_day_to_sunset()

        scene bg_campsite_sunset with fade
        $ location = location_campsite
        show screen location
        show screen timeline
        show screen quick_menu
        play music time_to_get_some_rest loop

        show hunter_camp at center
        show hunter sigh1 at center
        voice audio.hunter_v_pant1b
        hu "*huff* *huff*"
        hu "I managed to get the laundry done and dried… "

        show hunter worry1 at center
        voice audio.hunter_v_panic1
        hu "Now, how am I gonna carry all of this back to the cabin?"
        hu "I didn’t know it was this heavy."

        show hunter thinking2 at center
        voice audio.hunter_v_thinking1
        hu "I wonder if Natsumi is around to help me out…"

        show hunter pain2 at center
        voice audio.hunter_v_mnn1c
        hu "Hngh… I shouldn’t count on them to do stuff for me all the time…"

        show hunter sigh1 at center
        voice audio.hunter_v_pant1d
        hu "*huff* *huff* I can do this! I just have to get this back to the cabin!"
        hu "Keitaro is waiting for me, so I have to-"

        play sound bagdrop
        show hunter pain2 at center
        voice audio.hunter_v_pain3
        hu "Oof!" with vpunch

        show hunter pain1 at center
        voice audio.hunter_v_pain7
        hu "Owww… That hurts… "
        hu "This is no good… I really need some help…"

        show hunter_camp at right2
        show hunter surprised1 at right2
        with move

        show yoichi_camp at left2
        show yoichi annoyed1 at left2
        with dissolve

        voice audio.yoichi_v_doubt1
        yi "What the hell are you doing, Twinkerbell?"

        show hunter talking1 at right2
        voice audio.hunter_v_yoichi3
        hu "O-Oh, Yoichi…!"

        show hunter talking2 at right2
        voice audio.hunter_v_conjunction4b
        hu "W-Well, I was just trying to get these inside the cabin… but they're way too heavy for me…"

        hide yoichi_camp
        hide yoichi annoyed1
        show yoichi2_camp at left2
        show yoichi2 annoyed2 at left2
        voice audio.yoichi_v_annoyed2
        yi "Tsk. It’s because you’re a walking stick! How many times do I have to tell you that you need to get buffer like me!"
        yi "Why are you doing the laundry anyway? "

        show hunter shy2 at right2
        voice audio.hunter_v_doubt1
        hu "U-Umm... I accidentally spilled soup on Keitaro’s sheets so I wanted to clean it up for him…"

        show yoichi2 talking1 at left2
        voice audio.yoichi_v_yeah2
        yi "Oh yeah. Heard that Frogboy was sick today."
        yi "You’re trying to take care of him, huh?"

        show hunter talking1 at right2
        voice audio.hunter_v_agree1b
        hu "Yeah, I kinda made some chicken soup with Hiro this morning to make him feel better."
        hu "And I had to make sure he drank his medicine on time."

        show hunter worry2 at right2
        voice audio.hunter_v_denial4
        hu "But it seems like I messed up when I was trying to feed him some soup. It spilled on his clothes and bed sheets…"

        show hunter worry1 at right2
        hu "And I had to wash them all up so that he could have fresh new sheets."

        show yoichi2 sigh1 at left2
        voice audio.yoichi_v_sigh2
        yi "*sigh* I guess I don’t have a choice."

        show yoichi2_camp at center
        show yoichi2 sigh1 at center
        with move

        yi "Here, give me those laundry baskets."

        show hunter confused3 at right2
        voice audio.hunter_v_confused3
        hu "W-What do you want with them?"

        hide yoichi2_camp
        hide yoichi2 sigh1
        show yoichi_camp at center
        show yoichi playful1 at center
        voice audio.yoichi_v_sarcastic2
        yi "I’m going to help you, duh!"
        yi "There’s no way a skinny little twerp like you can carry this all on your own!"

        show hunter compassion2 at right2
        voice audio.hunter_v_gratitude2
        hu "T-Thank you, Yoichi…"

        hide yoichi_camp
        hide yoichi playful1
        show yoichi2_camp at center
        show yoichi2 angry5 at center
        voice audio.yoichi_v_annoyed2
        yi "Tch. Don’t get the wrong idea! It's just distracting to see you struggling with this while I'm trying to play out here."

        show hunter compassion2 at right2
        voice audio.hunter_v_isee1
        hu "I-I see..."

        show yoichi2_camp at left2
        show yoichi2 annoyed1 at left2
        with move

        hide yoichi2_camp
        hide yoichi2 annoyed1
        show yoichi_camp at left2
        show yoichi talking1 at left2
        voice audio.yoichi_v_soo1d
        yi "So! Did you and Frogboy ever make up?"

        show hunter confused3 at right2
        voice audio.hunter_v_confused3
        hu "H-Huh? What do you mean?"

        show yoichi talking3 at left2
        voice audio.yoichi_v_conjunction1a1
        yi "Well, he was banging on about you two not talking yesterday."

        show hunter surprised2 at right2
        voice audio.hunter_v_really1
        hu "He was…?"

        show yoichi annoyed1 at left2
        voice audio.yoichi_v_rush4f1
        yi "I figured he was just being a baby, ‘cuz you’re not actually mad at him, right?"

        show hunter surprised2 at right2
        voice audio.hunter_v_surprised1
        hu "O-Oh! N-No… It was just a small misunderstanding… "

        show yoichi talking3 at left2
        voice audio.yoichi_v_agree8b1
        yi "Good – you shouldn’t make him worry like that."

        show yoichi nyeh1 at left2
        voice audio.yoichi_v_nyeh1a2
        yi "Mr. Perfect would say something like “we’re all friends here, so we need to look out for each other” kind of crap."
        yi "So… Yeah… Good luck trying to make sense outta that."

        show hunter compassion3 at right2
        voice audio.hunter_v_gratitude2
        hu "I understand, Yoichi... Thank you for helping me."

        hide yoichi_camp
        hide yoichi pout1
        show yoichi2_camp at left2
        show yoichi2 angry3 at left2
        voice audio.yoichi_v_whatever1
        yi "Whatever. Let’s just get this stuff into the cabin."
        yi "Frogboy is probably wondering where the hell you are."

        show hunter smile1 at right2
        voice audio.hunter_v_agree3a2
        hu "A-Alright...!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

        scene bg_cabin_sunset with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play music time_to_get_some_rest loop

        show yoichi2_camp at left
        show yoichi2 normal1 at left
        show hunter_camp at center
        show hunter normal1 at center
        show keitaro_sleep at right
        show keitaro surprised1 at right
        voice audio.keitaro_v_oh3
        k "Oh, you’re back, Hunter!"

        show keitaro talking1 at right
        voice audio.keitaro_v_greeting1
        k "And hello, Yoichi! Were you helping Hunter with the laundry?"

        show yoichi2 angry2 at left
        voice audio.yoichi_v_apology2
        yi "As if! I just passed by him struggling to get this stuff across the camp, so I told him he could use my muscles instead."

        show hunter smile2 at center
        voice audio.hunter_v_laugh1
        hu "Yoichi was a really big help…"

        show keitaro talking1 at right
        voice audio.keitaro_v_gratitude2
        k "Oh, that’s good to hear! Thank you, Yoichi."

        show yoichi2 pout1 at left
        voice audio.yoichi_v_whatever1
        yi "Hmph. Whatever!"

        show hunter surprised3 at center
        voice audio.hunter_v_keitaro2
        hu "Ah! Keitaro! I just realized – why are you out of bed?!"

        show keitaro talking2 at right
        voice audio.keitaro_v_well2
        k "Ah, well... I needed to use the bathroom, but when I stood up, I got light-headed…"
        k "And I kinda got stuck here…"

        show hunter_camp at right2
        show hunter worry1 at right2
        with move

        voice audio.hunter_v_panic1
        hu "O-Oh no, Keitaro…! Let me help you to the bathroom!"

        show hunter_camp at left2
        show hunter worry1 at left2
        show yoichi2_camp at right2
        show yoichi2 confident3 at right2
        with move

        voice audio.yoichi_v_compassion1a2
        yi "Save your breath, Twinkerbell. I can help Keitaro from here."

        show hunter worry2 at left2
        voice audio.hunter_v_denial2
        hu "B-But—"

        show keitaro talking1 at right
        voice audio.keitaro_v_agree2
        k "Yeah, Hunter. You’ve already done a lot today for me. Try to get some rest too."

        show hunter surprised1 at left2
        voice audio.hunter_v_surprised2
        hu "O-Oh…"

        show yoichi2 talking1 at right2
        voice audio.yoichi_v_rush4d
        yi "Come on, Frogboy. You’re coming with me."

        show keitaro panic2 at right
        voice audio.keitaro_v_yoichi6
        k "W-Wah, don’t be too rough, Yoichi…!"

        hide yoichi2_camp
        hide yoichi2 talking1
        hide keitaro_sleep
        hide keitaro panic2
        with moveoutright

        show hunter_camp at center
        show hunter amazed1 at center
        with move

        voice audio.hunter_v_amazed2
        hu "Wow, Yoichi carried Keitaro like he was nothing… I guess there was no way I could be that strong… "

        show hunter shy2 at center
        hu "I wish I could be as dependable as my friends… I wanna know that Keitaro can count on me too…"

        show hunter sigh1 at center
        voice audio.hunter_v_yawn1b
        hu "*yawn*"

        hide hunter_camp
        hide hunter sigh1
        show hunter2_camp at center
        show hunter2 sad5 at center
        voice audio.hunter_v_mnn1c
        hu "Hnnn... I think I really pushed myself today… I’m so tired… and the sun is still out…"
        hu "But I should at least get these new sheets on Keitaro’s bed…"

        show hunter2 tired1 at center
        voice audio.hunter_v_thinking1
        hu "Let me just… close my eyes… for a second…"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)
        $ time_transition_sunset_to_night()

        scene bg_cabin_night_lightson with fade
        $ location = location_cabin
        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound night loop

        show hiro_sleep at p4_1
        show hiro normal1 at p4_1
        show natsumi_sleep at p4_2
        show natsumi normal1 at p4_2
        show keitaro_sleep at p4_3
        show keitaro talking1 at p4_3
        show yoichi2_sleep at p4_4
        show yoichi2 normal2 at p4_4
        voice audio.keitaro_v_greeting1
        k "We’re back!"

        show yoichi2 confused2 at p4_4
        voice audio.yoichi_v_confused1
        yi "Huh? When did you two get here?"

        show hiro talking1 at p4_1
        voice audio.hiro_v_hey1
        hi "We should be asking you! We were wondering why Keitaro wasn’t in bed!"

        show keitaro panic1 at p4_3
        voice audio.keitaro_v_aah2
        k "Ah! Yoichi was just helping me to the bathroom…"

        hide keitaro_sleep
        hide keitaro panic1
        show keitaro2_sleep at p4_3
        show keitaro2 confused2 at p4_3
        voice audio.keitaro_v_thinking5b
        k "Where’s Hunter, though?"

        show natsumi angry2 at p4_2
        voice audio.natsumi_v_shh1a
        n "Ssshhh! He might wake up…!"

        show keitaro2 talking2 at p4_3
        voice audio.keitaro_v_surprised6
        k "Huh?"

        play music fireside loop
        show cg_fade at truecenter
        show fx_hunter4 at fx_pos with dissolve
        hu "Zzzzz…"

        voice audio.yoichi_v_hah1
        yi "And he’s knocked out."

        voice audio.hiro_v_thinking3a
        hi "I guess he was pretty tired from taking care of you, huh Keitaro? "

        voice audio.keitaro_v_agree4d
        k "Y-Yeah… "

        voice audio.natsumi_v_unsure1b
        n "Well, I’d be pretty tired too if I was in his shoes… cooking, laundry and nursing in one day would’ve been too much for anyone."

        $ shuffle_menu()
        $ working = False
        menu:
            n "Well, I’d be pretty tired too if I was in his shoes… cooking, laundry and nursing in one day would’ve been too much for anyone.{fast}"
            "He was doing all of that for me...":
                $ working = True
                $ score_hunter += 2
                voice audio.keitaro_v_sigh5
                k "To think that all day long Hunter was doing his best to help me recover…"

                voice audio.keitaro_v_thinking1
                k "I should really thank him when I get the chance…"
                k "Hunter has done so much for me today, that I haven’t had to do anything but rest."

                voice audio.hiro_v_keitaro9
                hi "That just means he really cares about you, Keitaro!"
            "I feel grateful...":
                $ working = True
                $ score_hunter += 1
                voice audio.keitaro_v_sigh5
                k "Hunter has done so much for me today, that I haven’t had to do anything but rest."
                k "I can’t help but feel grateful to him."

                voice audio.natsumi_v_aww1
                n "Aww~ That’s so sweet, Keitaro! I’m sure Hunter would love to hear that from you when he wakes up!"

                voice audio.keitaro_v_laugh4
                k "I’ll be sure to tell him…!"

                voice audio.natsumi_v_laugh1
                n "That’s the spirit, Keitaro!"
            "Poor Hunter...":
                $ working = True
                $ score_hunter -= 1
                voice audio.keitaro_v_hunter5
                k "Poor Hunter…"

                voice audio.natsumi_v_conjunction2a
                n "Hunter has been enthusiastic about it the whole day, so I'm pretty sure it was his pleasure to help you get better!"

                voice audio.yoichi_v_yeah1
                yi "Yeah! Twinkerbell would like it if you just appreciate what he did for you! No need to pity him!"

                voice audio.keitaro_v_okay1
                k "R-Right…"
            "I feel guilty for making him so exhausted...":
                $ working = True
                $ score_hunter -= 1
                voice audio.keitaro_v_thinking4c
                k "I feel guilty for making him this exhausted."

                voice audio.natsumi_v_unsure1
                n "Well, Hunter has been enthusiastic about it the whole day, so I'm pretty sure it was his pleasure to help you get better!"

                voice audio.yoichi_v_rush4c
                yi "Oh come on, Frogboy! Twinkerbell would get worried as hell if he heard you saying stuff like that!"

                voice audio.yoichi_v_annoyed2
                yi "Just appreciate what he did for you for god's sake!"

                voice audio.keitaro_v_okay1
                k "R-Right…"

        hide cg_fade
        hide fx_hunter4
        with dissolve

        hide hiro_sleep
        hide hiro talking1
        show hiro2_sleep at p4_1
        show hiro2 confused2 at p4_1
        show natsumi compassion2 at p4_2
        show keitaro2 compassion1 at p4_3
        voice audio.hiro_v_thinking3a
        hi "You know, guys… I never thought I’d get along so well with someone as quiet as Hunter."
        hi "When he helped me out in the kitchen earlier, I found out he’s actually a really cool guy!"

        hide hiro2_sleep
        hide hiro2 confused2
        show hiro_sleep at p4_1
        show hiro talking2 at p4_1
        voice audio.hiro_v_keitaro9
        hi "By the way, Keitaro! Did you like the soup we made?"

        hide keitaro2_sleep
        hide keitaro2 compassion1
        show keitaro_sleep at p4_3
        show keitaro talking1 at p4_3
        voice audio.keitaro_v_agree2
        k "Oh, yes! It was delicious! I had another bowl for dinner just a while ago."

        show hiro talking1 at p4_1
        voice audio.hiro_v_conjunction2c
        hi "Now don’t give me too much credit~ Hunter actually helped me out more than I expected."
        hi "He was super helpful!"

        show natsumi compassion1 at p4_2
        voice audio.natsumi_v_aww1
        n "Aww… And it looks like he managed to get all the laundry done by himself too!"

        show keitaro surprised1 at p4_3
        voice audio.keitaro_v_surprised8
        k "Eh? I thought you were helping him, Natsumi?"

        show natsumi talking2 at p4_2
        voice audio.natsumi_v_unsure2
        n "Well, I was. But then we kind of had an accident and I had to go get changed. So, I left Hunter in charge!"

        show hiro amazed1 at p4_1
        voice audio.hiro_v_amazed1
        hi "Whoa, I guess Hunter is a lot handier than we thought…"

        hide yoichi2_sleep
        hide yoichi2 confused2
        show yoichi_sleep at p4_4
        show yoichi talking3 at p4_4
        voice audio.yoichi_v_conjunction1a1
        yi "Well, I think he needs to get more muscles if he wants to be more helpful. I mean, come on. He couldn’t even lift a basket of clothes!"
        yi "He was dragging that laundry across camp like it weighed a thousand pounds!"

        show yoichi confident3 at p4_4
        voice audio.yoichi_v_hah1
        yi "It was an easy lift for me, of course!"

        show natsumi compassion5 at p4_2
        voice audio.natsumi_v_aww1
        n "Aww, Yoichi! You actually helped Hunter out?"

        show yoichi annoyed3 at p4_4
        voice audio.yoichi_v_annoyed2
        yi "I just happened to pass by is all."

        show hiro laugh2 at p4_1
        voice audio.hiro_v_laugh2
        hi "Ehehe… Well, I guess Wolfboy here isn’t that bad."

        hide yoichi_sleep
        hide yoichi talking3
        show yoichi2_sleep at p4_4
        show yoichi2 angry3 at p4_4
        voice audio.yoichi_v_whatever1
        yi "Whatever, Torch-head."

        show natsumi talking1 at p4_2
        voice audio.natsumi_v_conjunction1
        n "Either way, it looks like Hunter pushed himself so much today that he tuckered himself out."

        show keitaro smile1 at p4_3
        voice audio.keitaro_v_laugh4
        k "He looks peaceful at least… It’s nice seeing him like this."

        show yoichi2 playful3 at p4_4
        voice audio.yoichi_v_hah1
        yi "Hah! To think that he was ignoring you the other day, and now you’re back into getting mushy again?"

        show hiro talking1 at p4_1
        voice audio.hiro_v_rush3
        hi "Come on, Wolfboy! No need to bring that up now!"

        show natsumi talking1 at p4_2
        voice audio.natsumi_v_happy1
        n "Yeah! I’m glad everything’s fine with you and Hunter, Keitaro!"

        show keitaro relief3 at p4_3
        voice audio.keitaro_v_agree2
        k "I’m glad too…"

        show keitaro relief1 at p4_3
        k "{i}(Now that I think about it… I guess I can finally say that he’s no longer upset about what happened with us back at the sportsfest. Especially after what we did this morning…){/i}"
        k "{i}(I was just so worried that I’d messed up what we had as friends.){/i}"

        show keitaro relief3 at p4_3
        k "{i}(But thank goodness everything’s fine now.){/i}"
        k "{i}(In fact… I think I may have grown closer to Hunter than ever before.){/i}"

        show hiro confused1 at p4_1
        voice audio.hiro_v_keitaro8
        hi "Hey, Keitaro! Did you just space out on us?"

        show keitaro surprised1 at p4_3
        voice audio.keitaro_v_surprised8
        k "E-Eh?"

        show natsumi thinking1 at p4_2
        voice audio.natsumi_v_doubt4a
        n "Maybe you should go back and get some sleep too, huh?"

        show hiro talking3 at p4_1
        voice audio.hiro_v_agree4c
        hi "Yeah! You’re still sick. You gotta get more rest!"

        show keitaro confused3 at p4_3
        voice audio.keitaro_v_but1
        k "But I already slept most of the day…"

        hide yoichi2_sleep
        hide yoichi2 playful3
        show yoichi_sleep at p4_4
        show yoichi playful3 at p4_4
        voice audio.yoichi_v_hah2
        yi "Ha! That’s what you get for being sick! Now, stop being stubborn or else we'll all get sick 'cuz of you!"

        show hiro playful1 at p4_1
        voice audio.hiro_v_yoichi1
        hi "That’s rich coming from you, Wolfboy."

        show yoichi angry1 at p4_4
        voice audio.yoichi_v_rage3
        yi "Shut up, Torch-head."

        show natsumi compassion2 at p4_2
        voice audio.natsumi_v_dontworry1
        n "You don’t have to worry about resting, Keitaro! I’m sure we’ll have lots of fun tomorrow, after you’re all better!"

        show keitaro talking1 at p4_3
        voice audio.keitaro_v_agree5a
        k "Alright… I guess I’ll get a little more sleep then. Good night, everyone!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day15_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
