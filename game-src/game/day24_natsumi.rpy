label day24_natsumi:
    $ day = timeline_day24
    $ day_num = "Day 24"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show natsumi_sleep at center
    show natsumi sigh1 at center
    voice audio.natsumi_v_sigh1
    n "*yawn* Looks like everyone’s already out for their activity…"

    hide natsumi_sleep
    hide natsumi sigh1
    show natsumi2_sleep at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking2a
    n "Speaking of which, yesterday was really rough… I really hope I can step up for the activity today."

    show natsumi2 sigh1 at center
    voice audio.natsumi_v_sigh3
    n "*sigh* I knew my brother coming here would be exactly like this…"
    n "But I just have to remember what Keitaro told me. He doesn’t mean any harm. He’s just here to help."

    voice audio.keitaro_v_sick1a
    k "*cough* *cough*"

    show natsumi2 surprised1 at center
    voice audio.natsumi_v_confused3a
    n "H-Huh…? That sounds like Keitaro…"

    show natsumi2_sleep at right3
    show natsumi2 confused1 at right3
    with move

    show keitaro2_sleep_blush1 at right
    show keitaro2 tired1 at right
    with dissolve

    voice audio.keitaro_v_exhale1b
    k "Haah…. Haah….."

    show natsumi2 confused2 at right3
    voice audio.natsumi_v_keitaroalright1
    n "K-Keitaro…? Are you alright…?"

    show natsumi2_sleep at right2
    show natsumi2 confused2 at right2
    with move

    hide natsumi2_sleep
    hide natsumi2 confused2
    show natsumi_sleep at right2
    show natsumi panic2 at right2
    voice audio.natsumi_v_worry4b
    n "Oh, no! Y-You’re burning up!!!"

    voice audio.natsumi_v_wait4
    n "P-Please wait here. I’ll be right back!"
    n "I’m gonna go get some help!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music fireside loop

    show aiden_camp at left
    show aiden thinking1 at left
    show keitaro2_sleep_blush1 at center
    show keitaro2 tired1 at center
    show natsumi2_sleep at right
    show natsumi2 worry1 at right
    voice audio.aiden_v_thinking1
    a "Hmm… Looks like Keitaro suddenly got a fever…"

    show natsumi2 shy2 at right
    voice audio.natsumi_v_thinking2a
    n "Is Keitaro going to be alright?"

    show aiden thinking1 at left
    voice audio.aiden_v_conjunction2a
    a "He should be fine as long as he just gets a lot of rest and drinks plenty of water."

    show natsumi2 tired2 at right
    voice audio.natsumi_v_sigh2
    n "This is my fault… I must have overworked him during the activity yesterday…"

    show aiden confused1 at left
    voice audio.aiden_v_natsumi6
    a "What exactly happened, Natsumi? "

    show natsumi2 sad4 at right
    voice audio.natsumi_v_unsure1c
    n "Well… he was already feeling exhausted from all the physical shots we had to film…"
    n "Not to mention, he took over a lot of tasks just to let me get some rest…"

    show natsumi2 sad6 at right
    voice audio.natsumi_v_conjunction6
    n "And by the end of the day, he came back completely soaked from trying to secure our equipment from the rain…"

    show aiden sad1 at left
    voice audio.aiden_v_sad1
    a "Ah, there we have it, then. The perfect recipe for catching a cold."

    show aiden talking4 at left
    voice audio.aiden_v_conjunction1a
    a "Anyway, it seems like Keitaro’s gonna need a ton of rest to recover."
    a "By the looks of things, he can’t be moving around too much today. He needs someone to watch over him while he’s in this shape."

    hide natsumi2_sleep
    hide natsumi2 sad6
    show natsumi_sleep at right
    show natsumi serious1 at right
    voice audio.natsumi_v_i2
    n "I-I’ll take care of him, Sir Aiden…!"

    hide natsumi_sleep
    hide natsumi serious1
    show natsumi2_sleep at right
    show natsumi2 talking2 at right
    voice audio.natsumi_v_but4
    n "B-But can you tell my brother and my groupmates we won’t be able to join in the activity for today…?"

    show aiden talking1 at left
    voice audio.aiden_v_response2
    a "Oh, sure! No problem! I’m sure they’ll understand."
    a "And if your big brother’s helping you guys film, I bet they can pretty much continue, anyway!"

    show natsumi2 awkward1 at right
    voice audio.natsumi_v_agree8c
    n "R-Right…"

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at left
    show aiden2 thinking2 at left
    voice audio.aiden_v_thinking3d
    a "You know, it’s only been a day since your bro officially joined as a volunteer and I gotta say, he’s been a great help around so far!"

    show aiden2 laugh1 at left
    voice audio.aiden_v_laugh2
    a "For once, I don’t have to do so many chores by myself! Now I know where you got those helpful vibes from, Natsumi! Haha!"

    show natsumi2 surprised1 at right
    voice audio.natsumi_v_surprised4b
    n "Ah…"

    hide aiden2_camp
    hide aiden2 laugh1
    show aiden_camp at left
    show aiden talking1 at left
    voice audio.aiden_v_conjunction1b
    a "Anyway, make sure Keitaro drinks this medicine when he wakes up. "
    a "I’ve prepared a basin of water for him right over here. Just change the towel on his forehead with a cool, wet one every five to ten minutes to lower his temp."

    show aiden talking4 at left
    voice audio.aiden_v_agree3f
    a "I’ll leave him in your hands, but call me quick if he looks like he’s getting worse. Alright, Natsumi? "

    show natsumi2 compassion3 at right
    voice audio.natsumi_v_gratitude3
    n "Thanks, Sir Aiden…"

    hide aiden_camp
    hide aiden talking4
    with dissolve

    show keitaro2_sleep_blush1 at left3
    show keitaro2 tired1 at left3
    show natsumi2_sleep at right3
    show natsumi2 sigh1 at right3
    with move

    voice audio.natsumi_v_sigh2
    n "*sigh* Poor Keitaro…"

    show keitaro2 tired3 at left3
    voice audio.keitaro_v_thinking4b
    k "H-Hnn… "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg natsumi8_1 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_sad loop
    voice audio.keitaro_vsn9_line1
    k "N-Natsumi…?"

    voice audio.natsumi_vsn9_line1
    n "Keitaro! Y-You’re awake..!"

    voice audio.natsumi_vsn9_line2
    n "How are you feeling?"

    show cg natsumi8_2 with Dissolve(0.25)
    voice audio.keitaro_vsn9_line2
    k "R-Really hot…"

    voice audio.natsumi_vsn9_line3
    n "Here, let me change that towel on your forehead… It’ll help you feel better."

    voice audio.natsumi_vsn9_line4
    n "And you should drink this medicine too…!"

    voice audio.keitaro_vsn9_line3
    k "T-Thanks, Natsumi… "

    show cg natsumi8_3 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line5
    n "I’m really sorry, Keitaro. It’s my fault you got sick in the first place…"

    voice audio.keitaro_vsn9_line4
    k "Don’t blame yourself, Natsumi. I was the one who acted carelessly yesterday…"

    voice audio.natsumi_vsn9_line6
    n "But you were only trying to help me by taking some of the work my brother gave me."

    voice audio.natsumi_vsn9_line7
    n "If only I didn’t crack under the pressure… you wouldn’t have had to cover up for me…"

    $ shuffle_menu()
    $ working = False
    menu:
        n "If only I didn’t crack under the pressure… you wouldn’t have had to cover up for me…{fast}"
        "You were so stressed out.":

            show cg natsumi8_2 with Dissolve(0.25)
            $ working = True
            $ score_natsumi -= 1
            voice audio.keitaro_vsn9_line5a1
            k "But you were so stressed, Natsumi. I had to do something…"

            voice audio.natsumi_vsn9_line8
            n "Yeah… Naoto was pushing me way too hard…"
        "It was hard being in your shoes.":

            show cg natsumi8_2 with Dissolve(0.25)
            $ working = True
            voice audio.keitaro_vsn9_line5b1
            k "But I understand, Natsumi…"

            voice audio.keitaro_vsn9_line5b2
            k "I’d also be frustrated if I was in your shoes…"
        "Naoto couldn't see how tired you were.":

            show cg natsumi8_2 with Dissolve(0.25)
            $ working = True
            $ score_natsumi += 1
            voice audio.keitaro_vsn9_line5b1
            k "But I understand, Natsumi…"

            voice audio.keitaro_vsn9_line5c2
            k "You were already exhausted and stressed out, but Naoto couldn’t see that at all."
        "Naoto was pushing you way too hard.":

            show cg natsumi8_2 with Dissolve(0.25)
            $ working = True
            $ score_natsumi += 2
            voice audio.keitaro_vsn9_line5b1
            k "But I understand, Natsumi…"

            voice audio.keitaro_vsn9_line5d2
            k "The only reason you were overexerting yourself was because Naoto was pushing you way too hard…"

    voice audio.keitaro_vsn9_line6
    k "I know your brother was just trying to help our activity along and give you feedback so you could improve… "

    voice audio.keitaro_vsn9_line7
    k "But I’ve noticed that how much harder he is on you than everyone else."

    show cg natsumi8_4 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line9
    n "Oh… So, you noticed too, huh…?"

    voice audio.keitaro_vsn9_line8
    k "Yeah… I hate to say it, but seeing how he treated you yesterday in front of everyone… it was like he was trying to put you in your place."

    voice audio.keitaro_vsn9_line9
    k "I guess growing up hasn’t been easy between you two, huh?"

    show cg natsumi8_5 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line10
    n "Y-Yeah, but it wasn't always like that."

    show cg natsumi8_6 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line11
    n "Ever since we were young, I’ve always looked up to Naoto. He was my role model in everything."

    voice audio.natsumi_vsn9_line12
    n "After all, Naoto has always been the best no matter what he took on."

    show cg natsumi8_7 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line13
    n "He was the top in all his classes, made a lot of friends because of his great personality, and became someone people could really count on."

    voice audio.natsumi_vsn9_line14
    n "Because of all that, he became everyone’s favorite."

    show cg natsumi8_8 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line15
    n "Eventually though, I started to realize that everyone's expectations on Naoto were placed on me as well. "

    show cg natsumi8_9 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line16
    n "The people around us, including my friends and family, all started to assume I was going to be on the same level as my brother. "

    voice audio.natsumi_vsn9_line17
    n "It came to the point that even I compared myself with him, and it only made me lose confidence. "

    voice audio.keitaro_vsn9_line10
    k "So, that’s why whenever you talked about Naoto, you had nothing but great things to tell about him…"

    voice audio.natsumi_vsn9_line18
    n "And they’re all true…"

    show cg natsumi8_10 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line19
    n "In fact… I also wanted to achieve great things just like him… "

    voice audio.natsumi_vsn9_line20
    n "It’s why I really like it here in Camp Buddy. Everyone acknowledges my efforts, and no one compares me to Naoto anymore…"

    show cg natsumi8_11 with Dissolve(0.25)
    voice audio.keitaro_vsn9_line11
    k "Now, it all makes sense. That's why you were so cautious and worried when your brother got here… "

    voice audio.keitaro_vsn9_line12
    k "At first, I thought that you were just afraid of him taking over everything… But it was a lot more than that…"

    show cg natsumi8_12 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line21
    n "Y-Yeah… And now that he’s here… I'm afraid that things will just go back to how they were."

    voice audio.keitaro_vsn9_line13
    k "Maybe you should talk to him about this. That way he’d know how you feel and be careful around you…"

    voice audio.natsumi_vsn9_line22
    n "I don’t know if I can, Keitaro. I'm not sure he’d understand."

    voice audio.natsumi_vsn9_line23
    n "I don’t want to call him out for the problems I have about myself…"

    voice audio.keitaro_vsn9_line14
    k "Natsumi…"

    show cg natsumi8_13 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line24
    n "Ah! I’m really sorry I made you listen to all of that…!"

    voice audio.natsumi_vsn9_line25
    n "I didn’t mean to stress you out! You should be recovering instead!"

    show cg natsumi8_14 with Dissolve(0.25)
    voice audio.keitaro_vsn9_line15
    k "No, it’s alright, Natsumi…! You’ve been keeping these feelings to yourself for too long."

    voice audio.keitaro_vsn9_line16
    k "I’m glad you trust me enough to let me hear all of it."

    show cg natsumi8_15 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line26
    n "Aww, Keitaro…"

    show cg natsumi8_16 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line27
    n "You’re always so sweet that sometimes I wonder if you’re too good for me."

    voice audio.keitaro_vsn9_line17
    k "Ack… I should be saying that to you, you know!"

    show cg natsumi8_17 with Dissolve(0.25)
    voice audio.natsumi_vsn9_line28
    n "Thank you again for listening to me. It feels great to finally get that off my chest."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music fireside loop

    show keitaro2_sleep_blush1 at left2
    show keitaro2 tired3 at left2
    show keitaro_sweat2 at left2
    show natsumi_sleep at right2
    show natsumi surprised1 at right2
    voice audio.keitaro_v_sick2a
    k "*cough* *cough*"

    show natsumi panic1 at right2
    voice audio.natsumi_v_keitaro9a
    n "Ah, Keitaro…!"

    show natsumi_sleep at center
    show natsumi talking4 at center
    with move

    hide natsumi_sleep
    hide natsumi talking4
    show natsumi2_sleep at center
    show natsumi2 shy3 at center
    voice audio.natsumi_v_worry4b
    n "Oh, no. You’re all covered in sweat… "
    n "Your fever might get worse if you stay damp like this."

    show natsumi2_sleep at left3
    show natsumi2 sad1 at left3
    with move

    voice audio.natsumi_v_here
    n "Here, let me just scrub you a bit and clean up all that sweat. "

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_gratitude3b
    k "Ah… T-Thank you."

    hide natsumi2_sleep
    hide natsumi2 sad1
    show natsumi_sleep at left3
    show natsumi compassion1 at left3
    voice audio.natsumi_v_keitaro2
    n "You know, Keitaro? Taking care of you like this, it feels so fulfilling…"
    n "It’s only been a few weeks since we met, but I’ve gotten so much closer to you than everyone else."

    show natsumi compassion2 at left3

    n "And I'm always happy whenever we get to spend time alone like this together."

    show keitaro2 compassion3 at left2
    voice audio.keitaro_v_natsumi4
    k "I could say the same thing, Natsumi. Whenever we're together like this, I always enjoy myself too."

    show natsumi relief1 at left3
    voice audio.natsumi_v_laugh4d
    n "Hehe, you know, I never thought a cute guy like you would enjoy having someone like me around."

    show keitaro2 compassion1 at left2
    voice audio.keitaro_v_well1
    k "Why not, Natsumi? I think you're really cool and dependable... not to mention, really handsome too."

    show natsumi laugh3 at left3
    voice audio.natsumi_v_laugh2
    n "Haha, there you go again with those compliments~! Are you sure that’s not just your fever talking?"

    hide keitaro2_sleep
    hide keitaro_sweat2
    hide keitaro2 compassion1
    show keitaro_sleep_blush1 at left2
    show keitaro_sweat1 at left2
    show keitaro pout1 at left2
    voice audio.keitaro_v_hmph1
    k "Hmph. You know I’m just telling the truth."

    show natsumi talking1 at left3
    voice audio.natsumi_v_conjunction1
    n "Anyway! I just finished scrubbing your back! Can you raise your arms up so I can wipe your pits a little too?"

    hide keitaro_sleep_blush1
    hide keitaro pout1
    hide keitaro_sweat1
    show keitaro2_sleep_blush1 at left2
    show keitaro2 awkward2 at left2
    show keitaro_sweat2 at left2
    voice audio.keitaro_v_agree5c
    k "A-Alright…"

    show keitaro2 laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Nnn! That t-tickles…!"

    show natsumi talking4 at left3
    voice audio.natsumi_v_surprised1
    n "Oh! Your thighs are all sweaty too! Mind if I rub you down there too?"

    hide keitaro2_sleep_blush1
    hide keitaro2 laugh1
    hide keitaro_sweat2
    show keitaro_sleep_blush1 at left2
    show keitaro panic1 at left2
    show keitaro_sweat1 at left2
    voice audio.keitaro_v_surprised1b
    k "Wah… Natsumi…!"

    hide natsumi_sleep
    hide natsumi talking4
    show natsumi_sleep_blush1 at left3
    show natsumi compassion4 at left3
    voice audio.natsumi_v_surprised1b
    n "Oh! Looks like something else is asking for a rubdown too."

    hide keitaro_sleep_blush1
    hide keitaro_sweat1
    hide keitaro panic1
    show keitaro2_sleep_blush1 at left2
    show keitaro_sweat2 at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_mnn1b
    k "Nnn… I can’t help it, Natsumi! You were rubbing me all over…"

    show natsumi compassion3 at left3
    voice audio.natsumi_v_iguess
    n "Haha, well, I figured that."

    show natsumi playful1 at left3
    voice audio.natsumi_v_lovetodo1
    n "How about I do something to relax you a little more? It's the least I could do…"


    $ foreplay_bg = "cabin"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Natsumi"
    $ label_afterforeplay = "afterforeplay_day24_natsumi"
    $ foreplay_costume_char1 = "sleep"
    $ foreplay_costume_char2 = "sleep"
    jump foreplay

    label afterforeplay_day24_natsumi:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        scene cg black with fade
        k "{i}Natsumi continued to grope me and touch me all over my body. I was so weak and turned on, that I couldn’t resist losing myself to him…{/i}"
        k "{i}I watched as Natsumi slid down my body, putting his head near my crotch. And I realized I was gonna be in for a treat…{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene cg black with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play music seagaze loop

        jump day24_natsumi_8

    label day24_aftersxnatsumi:

        scene cg black with fade
        k "{i}Natsumi gently stripped me down, rubbing my exhausted body with a wet cloth to clean off all the cum…{/i}"
        k "{i}After he had cleaned me up, I collapsed back into the bed. Natsumi wrapped me up in blankets, making sure I was warm and relaxed…{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
        play music greatest_memories_casual loop

        show keitaro_blanket_blush1 at left2
        show keitaro sigh4 at left2
        show keitaro_sweat1 at left2
        show natsumi_sleep at right2
        show natsumi talking1 at right2
        voice audio.natsumi_v_therewego1
        n "There you go, all tucked in and comfy~!"

        voice audio.keitaro_v_mnn1b
        k "Nnn…"

        show natsumi compassion1 at right2
        voice audio.natsumi_v_aww1
        n "Aww… You must be feeling worn-out from what we just did… "

        show keitaro compassion1 at left2
        show keitaro_sweat1 at left2
        voice audio.keitaro_v_conjunction2c
        k "No, Natsumi… I’m actually a lot more relaxed. All I wanna do is just sleep now…"

        show natsumi smile1 at right2
        voice audio.natsumi_v_happy1
        n "Ah! I’m glad to hear that. Please go ahead and rest up, Keitaro! You need lots of it!"

        show keitaro confused1 at left2
        voice audio.keitaro_v_thinking1
        k "What about today’s filming, though…? We were so close to getting it done…"

        show natsumi talking1 at right2
        voice audio.natsumi_v_dontworry1
        n "Oh, you don’t have to worry about that. Everyone already knows you’re not feeling well and that I’m taking care of you."

        show keitaro sad2 at left2
        show keitaro_sweat1 at left2
        voice audio.keitaro_v_aww1
        k "Now I feel guilty that you’re here with me instead of helping them out..."

        show natsumi talking3 at right2
        voice audio.natsumi_v_conjunction8c
        n "Think of it this way. The faster you recover, the sooner we can get back to work! "

        show keitaro laugh1 at left2
        show keitaro_sweat1 at left2
        voice audio.keitaro_v_laugh2
        k "Haha, it’s funny you’re the one telling me to relax and not think about work now."

        show natsumi talking1 at right2
        voice audio.natsumi_v_unsure1d
        n "Well, you’re the one who taught me that! Making you feel better is my top priority!"
        n "In the meantime, I’ll get some more medicine and food from Sir Aiden for you once you wake up."

        show keitaro talking1 at left2
        voice audio.keitaro_v_agree5c
        k "Alright, Natsumi. I’ll get plenty of rest."

        show natsumi_sleep at center
        show natsumi grin1 at center
        with move

        voice audio.natsumi_v_relief1
        n "Let me take things from here, alright?"

        show keitaro compassion1 at left2
        voice audio.keitaro_v_gratitude1
        k "Thank you so much, Natsumi…"

        show natsumi compassion1 at center
        voice audio.natsumi_v_keitaro1b
        n "Sleep tight, Keitaro. Get well soon."

        hide keitaro_blanket_blush1
        hide keitaro compassion1
        hide keitaro_sweat1
        with dissolve

        show natsumi thinking1 at center
        n "{i}(Alright… It’s still rather early. I think it would be a good idea to try and help out again with the activity while Keitaro’s resting.){/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_messhall_day with fade
        $ location = location_messhall
        show screen location
        show screen timeline
        show screen quick_menu
        play music warm_touch loop

        show naoto_camp at p4_1
        show naoto normal1 at p4_1
        show seto_camp at p4_2
        show seto normal1 at p4_2
        show lee_camp at p4_3
        show lee normal1 at p4_3
        show natsumi_camp at p9_9
        show natsumi talking1 at p9_9
        voice audio.natsumi_v_guys1a
        n "Hey, guys…!"

        show natsumi_camp at p4_4
        show natsumi normal1 at p4_4
        with move

        show naoto shy2 at p4_1
        voice audio.naoto_v_natsumi3
        na "Oh, Natsumi! Aiden told us everything!"

        show naoto shy1 at p4_1
        voice audio.naoto_v_thinking1a
        na "How’s Keitaro feeling? Is he getting a lot of bed rest?"

        show natsumi talking1 at p4_4
        voice audio.natsumi_v_agree3a
        n "Ah, yes, Naoto. He is."

        show lee sad2 at p4_3
        voice audio.lee_v_natsumi1
        l "I’m sorry to hear of Keitaro’s sudden affliction, Natsumi! "

        show naoto sigh2 at p4_1
        voice audio.naoto_v_sigh1b
        na "*sigh* I feel sorry for the guy. He was working so hard yesterday…"
        na "Hope he starts to feel better soon…"

        show naoto talking2 at p4_1
        voice audio.naoto_v_conjunction3a
        na "Anyway, did you come here to get Keitaro a meal?"

        show natsumi surprised1 at p4_4
        voice audio.natsumi_v_conjunction2
        n "Ah, he already had one. I actually came here to help out with our activity!"

        show naoto talking1 at p4_1
        voice audio.naoto_v_confident1b2
        na "Oh, you don’t have to bother, li’l bro! The three of us can handle it! It’s only a couple of scenes left, anyway."

        show seto talking2 at p4_2
        voice audio.seto_v_agree3d
        s "Yeah, Natsumi. You can just help Keitaro get better for now…"

        show natsumi talking1 at p4_4
        voice audio.natsumi_v_dontworry1
        n "Don’t worry, guys. Keitaro’s actually already recovering quick on his own. He already drank his medicine and is sleeping right now."
        n "While he’s sleeping, I do plan to help you guys with the last parts of the tour."

        show naoto confused2 at p4_1
        voice audio.naoto_v_question1a
        na "Eh? Are you sure about that?"

        show natsumi serious1 at p4_4
        voice audio.natsumi_v_iguaranteeit2
        n "I insist! I’ve already taken care of Keitaro enough this morning. And I’d gladly do his work for today, so that he doesn’t have to worry about a thing. "

        show seto smile2 at p4_2
        voice audio.seto_v_laugh2d
        s "Aww, that’s so thoughtful of you, Natsumi! "

        show lee talking2 at p4_3
        voice audio.lee_v_agree1c
        l "Indeed! What a chivalrous companion you are to Keitaro. "

        show natsumi confident1 at p4_4
        voice audio.natsumi_v_confident1
        n "And I promise, I’ll do much better than yesterday too, guys! Count on it!"

        show naoto talking1 at p4_1
        voice audio.naoto_v_agree1c3
        na "Alright then! Let’s start and get this whole thing wrapped up by the end of today."

        show natsumi talking1 at p4_4
        voice audio.natsumi_v_agree6a
        n "Okay, where do we start? "

        show naoto talking2 at p4_1
        voice audio.naoto_v_conjunction2a
        na "Before you got here, we were actually discussing and laying out the portions of the film we didn’t get to finish yesterday."

        show naoto talking1 at p4_1
        na "To give you a recap, we’ve got plenty of footage from the last two days. And Seto’s already compiled all the usable takes for the tour."
        na "Earlier this morning, we were able to film some background shots to feature the amenities of the camp. All you have to do is record a voice-over for it as our lead actor."

        show naoto thinking1 at p4_1
        voice audio.naoto_v_but1c
        na "But we can set that for later and make use of the rest of daytime to do some photography."

        show natsumi confused1 at p4_4
        voice audio.natsumi_v_question1
        n "Oh? We’re doing photography?"

        show lee talking1 at p4_3
        voice audio.lee_v_conjunction2c
        l "I believe this is for the Health segment, based on our storyboard. We will be highlighting the nutrition the camp serves on a daily basis."

        show seto talking2 at p4_2
        voice audio.seto_v_agree3d
        s "Oh, yeah! We actually asked Sir Aiden to prepare some food to be featured in our video!"

        show naoto talking1 at p4_1
        voice audio.naoto_v_conjunction1a
        na "I originally planned to have a portion where we could use Keitaro’s talents on this one, but since he’s sick today, we’ll have to do it ourselves!"
        na "It’s a good thing I took a few photography classes before. I’ll be able to handle this no problem!"

        show naoto talking1 at p4_1
        voice audio.naoto_v_rush1a
        na "Now, let’s head into the kitchen!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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

        show lee_camp at p4_1
        show lee normal1 at p4_1
        show naoto_camp at p4_2
        show naoto talking1 at p4_2
        show natsumi_camp at p4_3
        show natsumi normal1 at p4_3
        show seto_camp at p4_4
        show seto normal1 at p4_4
        voice audio.naoto_v_agree1d
        na "Alright! Aiden told me we’d find the food he prepared right on the counter there."

        show seto talking2 at p4_4
        voice audio.seto_v_surprised3b
        s "Ooh! Found it! It’s gotta be these fancy-looking ones, right Naoto?"

        show lee talking3 at p4_1
        voice audio.lee_v_impressed1
        l "Those particular dishes don’t look like they’ll need much further editing, though. They look outstanding!"

        show naoto talking1 at p4_2
        voice audio.naoto_v_agree1c1
        na "Okay then! Time to take a couple of shots!"
        na "We just need the right composition and…"

        play sound camerashot
        show naoto thinking1 at p4_2
        voice audio.naoto_v_thinking1b
        na "How’s this?" with flash

        hide natsumi_camp
        hide natsumi normal1
        show natsumi2_camp at p4_3
        show natsumi2 thinking1 at p4_3
        voice audio.natsumi_v_thinking2a
        n "Hmm… It looks a little bit complicated…"

        show naoto confused2 at p4_2
        voice audio.naoto_v_question1b
        na "Complicated? What do you mean? It showcases all of the rules of photography perfectly~ "
        na "I think you just forgot them, Natsumi. Well, to remind you of the guidelines a little, you have to consider—"

        show natsumi2 thinking2 at p4_3
        voice audio.natsumi_v_thinking3a
        n "Rule of thirds, balancing, symmetry, background, and depth. I know, Naoto."

        hide natsumi2_camp
        hide natsumi2 thinking2
        show natsumi_camp at p4_3
        show natsumi thinking2 at p4_3
        voice audio.natsumi_v_but4
        n "But trust me. I think there’s a better way we can do this. "

        show lee thinking2 at p4_1
        voice audio.lee_v_thinking2b
        l "Hmm… I understand what Natsumi is attempting to convey…"

        show seto talking2 at p4_4
        voice audio.seto_v_agree3c
        s "Yeah, I think the picture right now sorta looks like a painting. Maybe we should take it the way they kinda do in food blogs."

        show naoto thinking1 at p4_2
        voice audio.naoto_v_conjunction1a
        na "Well, I suppose some of the aspects of the photo could use a little work."

        show natsumi talking1 at p4_3

        n "Can I give it a try, Naoto?"

        show naoto confused2 at p4_2
        voice audio.naoto_v_question2b
        na "What? Are you sure? I’ve never seen you hold a camera before."

        show natsumi talking1 at p4_3
        voice audio.natsumi_v_dontworry1
        n "Don’t worry. I’ve had a little experience with photography before."

        show seto laugh1 at p4_4
        voice audio.seto_v_laugh1c
        s "Haha, Keitaro probably taught you a thing or two, am I right?"

        show natsumi talking1 at p4_3
        voice audio.natsumi_v_agree3a
        n "Yeah, Seto. He gave me a really important tip in taking pictures."

        show naoto talking1 at p4_2
        voice audio.naoto_v_agree1a
        na "Alright! Give it a shot. And we’ll compare."

        show natsumi talking1 at p4_3
        voice audio.natsumi_v_agree6a
        n "Okay."

        show natsumi_camp at p4_2
        show natsumi talking1 at p4_2
        show naoto_camp at p4_3
        show naoto normal1 at p4_3
        with move

        hide natsumi_camp
        hide natsumi talking1
        show natsumi2_camp at p4_2
        show natsumi2 thinking1 at p4_2
        voice audio.natsumi_v_thinking3a
        n "It’s just like someone told me, you don’t need to follow all the rules all the time. "
        n "You don’t need fancy angles… Use just the right amount of light."

        show natsumi2 smile1 at p4_2
        n "Everything would be a lot easier if you just… have fun with it!"
        n "When you have fun doing something, things will just come naturally."

        play sound camerashot
        hide natsumi2_camp
        hide natsumi2 smile1
        show natsumi_camp at p4_2
        show natsumi laugh3 at p4_2
        voice audio.natsumi_v_therewego1
        n "And there~" with flash

        show seto talking2 at p4_4
        voice audio.seto_v_surprised3b
        s "Ooh! Can we see?"

        show lee surprised1 at p4_1
        voice audio.lee_v_amazed2
        l "Oh! This looks phenomenal! "

        show seto talking3 at p4_4
        voice audio.seto_v_natsumi2
        s "Natsumi, this take is so legit! It’s like one of those photos you see in a magazine. "

        show naoto talking1 at p4_3
        voice audio.naoto_v_lilbro1
        na "Good job, li’l bro! When you said you’d do better today, you weren’t kidding! Hahaha!"
        na "Looks like you know your way around a camera after all! "

        show naoto laugh1 at p4_3
        voice audio.naoto_v_laugh1c
        na "Guess you got lucky having a photographer for a close friend."

        show natsumi talking2 at p4_2
        voice audio.natsumi_v_thinking2a
        n "Is it alright if you guys let me take the rest of the pictures?"

        hide natsumi_camp
        hide natsumi talking2
        show natsumi2_camp at p4_2
        show natsumi2 talking1 at p4_2
        voice audio.natsumi_v_idea1
        n "I just had an idea too…! We could take photos of a few locations we filmed before or even some of the other campers doing everyday stuff."
        n "I think we could use these pictures to update the ones on the camp’s website, maybe even put them on promotional banners on the internet!"

        show lee thinking1 at p4_1
        voice audio.lee_v_thinking2b
        l "Hmm… That’s not in the storyboard at all, but I would actually agree to having more than just the video as the sole output of our activity!"

        show seto talking1 at p4_4
        voice audio.seto_v_agree1a
        s "Yup! I think that’s a great idea too! The more materials we have, the better we can promote the camp!"

        hide natsumi2_camp
        hide natsumi2 talking1
        show natsumi_camp at p4_2
        show natsumi confused1 at p4_2
        voice audio.natsumi_v_conjunction8c
        n "What do you say, Naoto?"

        show naoto talking1 at p4_3
        voice audio.naoto_v_agree3a
        na "I don’t see why not! "
        na "That means we have to finish this up quickly, so we can take all of these other pictures then~!"

        show natsumi talking1 at p4_2
        voice audio.natsumi_v_agree5a
        n "Alright! Thanks for using my idea!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        n "{i}We spent the entire afternoon taking pictures of everything we thought would be useful for the campaign.{/i}"
        n "{i}And as soon as we got enough photos, we worked straight away with all the voice-overs I had to record for the remaining scenes we had filmed.{/i}"
        n "{i}By the end of the day, we finished everything on the storyboard and had more than enough in stock to proceed to the next step of our activity.{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ time_transition_day_to_sunset()

        scene bg_campsite_sunset with fade
        $ location = location_campsite
        show screen location
        show screen timeline
        show screen quick_menu
        play music time_to_get_some_rest loop

        show seto_camp at p4_1
        show seto normal1 at p4_1
        show naoto_camp at p4_2
        show naoto talking1 at p4_2
        show natsumi_camp at p4_3
        show natsumi normal1 at p4_3
        show lee_camp at p4_4
        show lee normal1 at p4_4
        voice audio.naoto_v_agree1c2
        na "Okay, that’s a wrap! Thanks for hard work today, guys~"

        show lee excited1 at p4_4
        voice audio.lee_v_excited1
        l "At last, we’ve finally completed all the filming and photoshoots! All that’s left on my part is to pre-write up the promotions for each image to be posted on social media."

        show seto laugh1 at p4_1
        voice audio.seto_v_agree4c
        s "I can finally start with the editing too! If I push it tonight, I can probably finish by tomorrow! "

        show naoto grin1 at p4_2
        voice audio.naoto_v_exited1a2
        na "Awesome! Meanwhile, Natsumi and I will just pack up the equipment over here."

        show seto talking2 at p4_1
        voice audio.seto_v_confident3c
        s "Alright! I’ll show you guys the finished product first thing tomorrow once I’m through with it."

        show naoto talking1 at p4_2
        voice audio.naoto_v_agree1c2
        na "Sure thing~ We’re excited to see it!"

        show lee talking1 at p4_4
        voice audio.lee_v_goodbye1
        l "Good night, you two!"

        hide lee_camp
        hide lee talking1
        hide seto_camp
        hide seto talking2
        with dissolve

        show naoto_camp at left2
        show naoto playful1 at left2
        show natsumi_camp at right2
        show natsumi surprised1 at right2
        with move

        voice audio.naoto_v_natsumi9
        na "Okay, what’s with all the showing off today, li’l bro?"

        hide natsumi_camp
        hide natsumi surprised1
        show natsumi2_camp at right2
        show natsumi2 confused1 at right2
        voice audio.natsumi_v_question1
        n "S-Showing off…? "

        show naoto talking2 at left2
        voice audio.naoto_v_conjunction1a
        na "Well, yesterday you were all rusty and edgy but now you’re totally impressing everyone!"
        na "You know, for the few days I've been here, I’ve noticed how your friends and even the scoutmasters talk about you being a good leader and a model scout!"

        show naoto smile1 at left2
        voice audio.naoto_v_laugh2c
        na "Now, I kinda get why you go here every summer! It's like you're a completely different person here with everyone looking up to you like that!"
        na "Kinda reminds me of when we were kids. You always had your eyes on the prize."

        show naoto talking1 at left2
        voice audio.naoto_v_conjunction1a
        na "At least, that’s what I realized today when I saw you take over. You were giving it your all to show everyone how much you could do, am I right?"

        show natsumi2 surprised3 at right2
        voice audio.natsumi_v_denial2
        n "I-It’s not like that, Naoto… "
        n "The reason I pushed myself to work hard today is not just because I wanted to help the camp. But it’s also because of Keitaro…"

        show natsumi2 sigh2 at right2
        voice audio.natsumi_v_sigh2
        n "He got sick because he took over most of the work I was supposed to do yesterday... The least I could do is make up for it."

        show naoto confused2 at left2
        voice audio.naoto_v_question1d
        na "Huh, this Keitaro guy really interests me now."
        na "I’ve never seen you care about someone so much like that before. Especially since you just met him this summer."

        show naoto thinking3 at left2
        voice audio.naoto_v_thinking1c
        na "Or maybe… you’re close to him for some other reason?"

        show natsumi2 confused2 at right2
        voice audio.natsumi_v_confused3a
        n "Huh…?"

        show naoto playful2 at left2
        voice audio.naoto_v_rush1d
        na "Oh, come on, Natsumi! I’m your brother! I can see through you easy!"
        na "Keitaro’s talented, hardworking, and loved by everyone else!"

        show naoto smile1 at left2

        na "Must be nice that he’s your friend instead of your rival, huh?"

        $ shuffle_menu()
        $ working = False
        menu:
            na "Must be nice that he’s your friend instead of your rival, huh?{fast}"
            "You don't have the right to say that.":
                $ working = True
                $ score_natsumi -= 1
                show natsumi2 angry1 at right2
                show naoto surprised1 at left2
                voice audio.natsumi_v_annoyed4c
                n "You don't have the right to say those things, Naoto. "

                show naoto surprised2 at left2
                voice audio.naoto_v_surprised3a
                na "Whoa there! Calm down, li’l bro! I didn’t mean anything bad by it…"

                hide natsumi2_camp
                hide natsumi2 annoyed2
                hide natsumi2 angry1
                show natsumi_camp at right2
                show natsumi annoyed1 at right2
                voice audio.natsumi_v_naoto4b
                n "Now, if you don’t mind, I have to go get Keitaro some dinner and his medicine."
            "You don't know what you're talking about.":
                $ working = True
                $ score_natsumi -= 1
                show natsumi2 angry1 at right2
                show naoto surprised1 at left2
                voice audio.natsumi_v_annoyed4c
                n "You don’t know what you’re talking about, Naoto. "

                show naoto surprised2 at left2
                voice audio.naoto_v_surprised3a
                na "Whoa there! Calm down, li’l bro! I didn’t mean anything bad by it…"

                hide natsumi2_camp
                hide natsumi2 annoyed2
                hide natsumi2 angry1
                show natsumi_camp at right2
                show natsumi annoyed1 at right2
                voice audio.natsumi_v_naoto4b
                n "Now, if you don’t mind, I have to go get Keitaro some dinner and his medicine."
            "I never saw Keitaro that way.":
                $ working = True
                $ score_natsumi += 1
                hide natsumi2_camp
                hide natsumi2 confused2
                show natsumi_camp at right2
                show natsumi talking3 at right2
                show naoto surprised1 at left2

                n "I never saw Keitaro that way, Naoto."
                n "It’s up to you if you want to think of it as something else. "

                hide natsumi_camp
                hide natsumi talking3
                show natsumi2_camp at right2
                show natsumi2 annoyed2 at right2
                n "I don’t need to prove anything to you."

                show naoto sad1 at left2
                voice audio.naoto_v_apology1b
                na "Ah, I’m sorry, li’l bro! I didn’t mean anything bad by it…"

                hide natsumi2_camp
                hide natsumi2 annoyed2
                hide natsumi2 angry1
                show natsumi_camp at right2
                show natsumi thinking1 at right2
                voice audio.natsumi_v_thinking3a
                n "Now, if you don’t mind, I have to go get Keitaro some dinner and his medicine."
            "Keitaro is more than just a friend.":
                $ working = True
                $ score_natsumi += 2
                hide natsumi2_camp
                hide natsumi2 confused2
                show natsumi_camp at right2
                show natsumi talking3 at right2
                show naoto surprised1 at left2

                n "Keitaro is more than just a friend to me, Naoto."
                n "It’s up to you if you want to think of it as something else. "

                hide natsumi_camp
                hide natsumi talking3
                show natsumi2_camp at right2
                show natsumi2 annoyed2 at right2
                n "I don’t need to prove anything to you."

                show naoto sad1 at left2
                voice audio.naoto_v_apology1b
                na "Ah, I’m sorry, li’l bro! I didn’t mean anything bad by it…"

                hide natsumi2_camp
                hide natsumi2 annoyed2
                hide natsumi2 angry1
                show natsumi_camp at right2
                show natsumi thinking1 at right2
                voice audio.natsumi_v_thinking3a
                n "Now, if you don’t mind, I have to go get Keitaro some dinner and his medicine."

        show naoto surprised1 at left2
        voice audio.naoto_v_agree2a
        na "O-Of course…! I’ll take care of the equipment!"

        show natsumi thinking3 at right2

        n "Thanks. I’ll see you tomorrow."

        hide natsumi_camp
        hide natsumi thinking3
        with dissolve

        show naoto sigh1 at left2
        voice audio.naoto_v_sigh1a
        na "Guess I was wrong this time… You’ve really changed, huh Natsumi?"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        scene cg black with fade
        $ time_transition_sunset_to_night()

        scene bg_cabin_night_lightson with fade
        $ location = location_cabin
        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound night loop
        play music autumn_racoon_slow loop

        play sound thermometer
        show keitaro_sleep at left2
        show keitaro normal1 at left2
        show natsumi_camp at right2
        show natsumi talking1 at right2
        voice audio.natsumi_v_happy2b
        n "Ah, 37.7. Your fever has gone down by a lot! That’s good news. "

        show keitaro laugh1 at left2
        voice audio.keitaro_v_laugh2
        k "Haha, it’s because you were taking care of me so well, Natsumi."

        show natsumi smile1 at right2
        voice audio.natsumi_v_happy1
        n "I'm glad you did your part and rested for the whole day, Keitaro."

        show keitaro confused1 at left2
        voice audio.keitaro_v_thinking2
        k "I’m kinda curious. What did you do while I was asleep, though? "

        hide natsumi_camp
        hide natsumi smile1
        show natsumi2_camp at right2
        show natsumi2 thinking2 at right2
        voice audio.natsumi_v_unsure1
        n "Well, I knew how guilty you felt for not being able to help in the activity today, so I made sure to lend a hand and make sure everything was finished today."

        hide natsumi2_camp
        hide natsumi2 thinking2
        show natsumi_camp at right2
        show natsumi talking1 at right2
        voice audio.natsumi_v_conjunction8c
        n "And we did! So, there's nothing for you to worry about now!"

        show keitaro compassion1 at left2
        voice audio.keitaro_v_gratitude2
        k "Aww, thank you, Natsumi! It was actually the first thing I thought about when I woke up, but I’m so glad you took care of it."

        show keitaro confused1 at left2
        k "But… did it go well, though? I mean you did work with your brother again, and I know how hard he can be on you."

        show natsumi grin1 at right2
        voice audio.natsumi_v_laugh4a
        n "I just had to remind myself that we’re all working hard towards the same goal, a successful campaign for the camp! "
        n "And I thought that if we finished before you woke up, I’d have some great news to tell you! That really motivated me a lot!"

        show natsumi laugh1 at right2
        voice audio.natsumi_v_laugh2
        n "I even showed Naoto everything you taught me when we were beetle-hunting back when we earned the photography badge!"

        show keitaro laugh1 at left2
        voice audio.keitaro_v_laugh1
        k "Haha, guess the tides have turned a little, huh? I’m so glad how things are turning out for you, Natsumi."
        k "I had nothing to worry about after all."

        hide keitaro_sleep
        hide keitaro laugh1
        show keitaro2_sleep at left2
        show keitaro2 worry1 at left2
        voice audio.keitaro_v_aah2
        k "Ah, but there is something I wanted to apologize for."

        hide natsumi_camp
        hide natsumi laugh1
        show natsumi2_camp at right2
        show natsumi2 confused2 at right2
        voice audio.natsumi_v_confused3a
        n "E-Eh? What’s that, Keitaro?"

        show keitaro2 thinking1 at left2
        voice audio.keitaro_v_well1
        k "Well, it’s about our conversation this morning. I know I shouldn’t be meddling too much with you and your brother."

        hide natsumi2_camp
        hide natsumi2 confused2
        show natsumi_camp at right2
        show natsumi compassion2 at right2
        voice audio.natsumi_v_itsalright1
        n "Oh, please Keitaro! It’s totally alright! "
        n "I was really relieved I was able to tell you all of that. I didn’t even know how I was gonna face my brother this morning before then."
        n "Our talk really helped me push through and realize I need to step up more."

        hide natsumi_camp
        hide natsumi compassion2
        show natsumi_camp_blush1 at right2
        show natsumi smile2 at right2
        voice audio.natsumi_v_keitaro5
        n "Keitaro, you've always been there for me, even when you're sick. And I just want you to know I appreciate it!"

        show keitaro2 compassion1 at left2
        voice audio.keitaro_v_aww1
        k "Aww, Natsumi…"

        hide natsumi_camp_blush1
        hide natsumi smile2
        show natsumi_camp at right2
        show natsumi talking1 at right2
        voice audio.natsumi_v_compassion7a
        n "Now, you better finish this soup so you can take your medicine."

        show natsumi_camp at center
        show natsumi laugh1 at center
        with move

        voice audio.natsumi_v_here
        n "Here, say, “Ahh~”"

        show keitaro2_sleep at p5_4
        show keitaro2 worry1 at p5_4
        show natsumi_camp at p5_5
        show natsumi surprised1 at p5_5
        show yoichi_camp at p5_1
        show yoichi normal1 at p5_1
        show hunter2_camp at p5_2
        show hunter2 normal1 at p5_2
        show hiro_camp at p5_3
        show hiro panic1 at p5_3
        voice audio.hiro_v_keitaro13
        hi "KEITARO! WE HEARD YOU WERE SICK!" with vpunch

        show hunter2 worry1 at p5_2
        voice audio.hunter_v_doubt2
        hu "We just found out from Sir Aiden when we got some dinner at the mess hall…! "

        show yoichi angry3 at p5_1
        voice audio.yoichi_v_natsumi4
        yi "What did you do to him this time, Mr. Perfect?!"

        hide keitaro2_sleep
        hide keitaro2 worry1
        show keitaro_sleep at p5_4
        show keitaro worry1 at p5_4
        voice audio.keitaro_v_yoichi5
        k "W-Wait…! Don’t blame Natsumi, Yoichi! He’s actually been taking care of me all day."
        k "And it’s my fault for getting sick, I let myself overwork and got caught up in the rain yesterday."

        show hunter2 surprised1 at p5_2
        voice audio.hunter_v_surprised1
        hu "Oh, I figured it was because of that…"
        hu "You were already sneezing by the time we all changed yesterday… "

        show natsumi compassion3 at p5_5
        voice audio.natsumi_v_dontworry1
        n "Don’t worry, guys. His fever is actually almost gone, anyway. After a goodnight’s rest, he should be good as new!"

        hide hiro_camp
        hide hiro panic1
        show hiro2_camp at p5_3
        show hiro2 relief3 at p5_3
        voice audio.hiro_v_relief5
        hi "Whew… I was worried there for a second…"

        show keitaro talking1 at p5_4
        voice audio.keitaro_v_gratitude2
        k "Thank you again, Natsumi. I wouldn’t have gotten better this fast without you."

        hide hiro2_camp
        hide hiro2 relief3
        show hiro_camp at p5_3
        show hiro talking2 at p5_3
        voice audio.hiro_v_gratitude1
        hi "Yeah, thanks, Natsumi! I knew Keitaro could count on you."

        show yoichi annoyed6 at p5_1
        voice audio.yoichi_v_agree3b
        yi "Hmph! Fine! I guess that makes you and Frogboy even for leaving him out in the rain yesterday! "

        show hiro talking1 at p5_3
        voice audio.hiro_v_conjunction2c
        hi "Well, now that I know Keitaro’s starting to feel better, I guess I’m gonna go and take a bath…"

        show hiro playful2 at p5_3
        voice audio.hiro_v_boastful3b
        hi "Better join in, Wolfboy! You already reek! "

        show yoichi angry3 at p5_1
        voice audio.yoichi_v_whatever3
        yi "Whatever, Torch-head. I’m coming ‘cuz I want to, not ‘cuz you told me."

        hide hiro_camp
        hide hiro playful2
        hide yoichi_camp
        hide yoichi angry3
        with dissolve

        hide hunter2_camp
        hide hunter2 surprised1
        show hunter_camp at p5_2
        show hunter worry1 at p5_2
        voice audio.hunter_v_wait3
        hu "Ah… I’m coming too, you guys!"

        hide hunter_camp
        hide hunter worry1
        with dissolve

        show keitaro_sleep at left2
        show keitaro laugh1 at left2
        show natsumi_camp at right2
        show natsumi normal1 at right2
        with move

        voice audio.keitaro_v_laugh2
        k "Haha. Those guys really know how to make an entrance, don’t they?"

        show natsumi talking1 at right2
        voice audio.natsumi_v_yeah1
        n "Yeah, but I really like it when we get together like this during the evenings."

        show keitaro talking1 at left2
        voice audio.keitaro_v_natsumi2
        k "You can join them if you want, Natsumi. It’d probably be best if I got some rest again right now. I am starting to feel a little light-headed…"
        k "But tomorrow I’ll be able to help for sure!"

        show natsumi relief1 at right2
        voice audio.natsumi_v_unsure1d
        n "Well, I guess it won’t hurt to take a quick shower before getting comfy. I’m still in my uniform after all! Haha!"
        n "I guess it’s goodnight if you’re going back to sleep now."

        show keitaro compassion1 at left2
        voice audio.keitaro_v_agree5a
        k "Alright, Natsumi! Goodnight!"

        show natsumi compassion1 at right2
        voice audio.natsumi_v_greeting4a
        n "Goodnight, Keitaro! Rest well!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day25_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
