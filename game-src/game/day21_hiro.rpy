label day21_hiro:
    $ day = timeline_day21
    $ day_num = "Day 21"
    $ time = timeline_timeday
    $ location = location_cabin
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu
    voice audio.keitaro_v_yawn1c
    k "*yawn*"
    k "{i}I must have really been out of it… I barely remember a thing from yesterday…{/i}"
    k "{i}This is bad… My body’s still feeling a bit weak…{/i}"
    k "{i}I don’t think I’ll be able to do much today other than rest…{/i}"

    scene cg hiro7_1 with fade
    play bgsound birds loop
    play music autumn_racoon_slow loop
    k "{i}(Oh! H-Hiro! He’s sleeping right beside me…){/i}"
    k "{i}(He must have spent the whole night taking care of me…){/i}"

    show cg hiro7_2 with Dissolve(0.25)
    voice audio.hiro_vsh7_line1
    hi "Mmnn… K-Keitaro…? Oh, you're awake."
    voice audio.keitaro_vsh7_line1
    k "Oh..! Good morning, Hiro! "

    show cg hiro7_3 with Dissolve(0.25)
    voice audio.hiro_vsh7_line2
    hi "Your hand is so warm… Do you still have a fever?"
    voice audio.keitaro_vsh7_line2
    k "I think it’s just a little one...!"
    voice audio.keitaro_vsh7_line3
    k "Don’t worry, Hiro. I’m definitely feeling much better than last night!"

    show cg hiro7_4 with Dissolve(0.25)
    voice audio.hiro_vsh7_line3
    hi "I’m so *yawn* glad to hear that, Keitaro…"

    show cg hiro7_5 with Dissolve(0.25)
    voice audio.hiro_vsh7_line4
    hi "I was so worried about you last night, you know…"
    voice audio.hiro_vsh7_line5
    hi "You were mumbling and groaning in your sleep… I think you were having a fever dream."

    show cg hiro7_6 with Dissolve(0.25)
    voice audio.hiro_vsh7_line6
    hi "I had to make sure I was here to watch over you and change your towel out every ten minutes to make your fever go down."

    show cg hiro7_7 with Dissolve(0.25)
    k "{i}(I’ve never noticed how attentive and caring Hiro is to me. He does everything he can just to make me happy.){/i}"
    k "{i}(I’m really lucky to always have him by my side… I need to start showing him how much he means to me too!){/i}"
    voice audio.keitaro_vsh7_line4
    k "You must have not gotten any sleep last night, Hiro… Why don't you go and rest? I'll be fine here."

    show cg hiro7_8 with Dissolve(0.25)
    voice audio.hiro_vsh7_line7
    hi "Nah, I’m awake already!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 1.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 1.0)

    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop

    show keitaro_sleep at left2
    show keitaro talking1 at left2
    show hiro_sleep at right2
    show hiro normal1 at right2
    voice audio.keitaro_v_gratitude1
    k "Thank you so much for taking care of me, Hiro…"
    k "I feel so much better now, and it’s all thanks to you."

    show hiro confused1 at right2
    voice audio.hiro_v_thinking1
    hi "I should still check your temperature to make sure you’re okay…"
    hi "Here, let’s put this thermometer right over here…"

    show hiro_sleep at center
    show hiro confused1 at center
    with move

    hide hiro_sleep
    hide hiro confused1
    show hiro2_sleep at center
    show hiro2 talking3 at center
    voice audio.hiro_v_thinking3a
    hi "You know what, Keitaro? I’m actually kinda happy that I get to take care of you like this!"
    hi "It reminds me of how I used to take care of my mom back at home."

    show hiro2_sleep at right2
    show hiro2 talking3 at right2
    with move

    if nature_hiro == False:
        hide keitaro_sleep
        hide keitaro talking1
        show keitaro2_sleep at left2
        show keitaro2 thinking1 at left2
        voice audio.keitaro_v_thinking1
        k "Speaking of your mom, how is she doing?"

        show hiro2 sad4 at right2
        voice audio.hiro_v_relief3
        hi "She’s sick as always. But don’t worry! She manages her health very well."

        show keitaro2 worry1 at left2
        voice audio.keitaro_v_well1
        k "I can’t help but worry sometimes about her, knowing that she has a condition."

        show hiro2 confident2 at right2
        voice audio.hiro_v_relief2
        hi "I told you not to! She was strong enough to come with me on my way to Camp Buddy."
        hi "Too bad she couldn’t stay long enough to see you again…"

        show keitaro2 talking1 at left2
        voice audio.keitaro_v_thinking5a
        k "I just realized… If you’re here in Camp Buddy, then who is taking care of her?"

        show hiro2 talking1 at right2
        voice audio.hiro_v_conjunction2a
        hi "Well, my aunt’s a nurse, and she’ll be taking care of her for a while. "

        show keitaro2 thinking2 at left2
        voice audio.keitaro_v_oh1
        k "Oh, I see…"
        k "But wouldn’t it be better if you were the one with her?"

        show hiro2 sad2 at right2
        voice audio.hiro_v_thinking3a
        hi "Then that would mean we wouldn’t get to spend a nice vacation together."

        hide keitaro2_sleep
        hide keitaro2 thinking2
        show keitaro_sleep at left2
        show keitaro talking3 at left2
        voice audio.keitaro_v_but1
        k "But I can always come over to your place!"

        show hiro2 laugh2 at right2
        voice audio.hiro_v_laugh2
        hi "She was always so happy whenever you dropped by."
        hi "She always liked you, you know. "

        hide hiro2_sleep
        hide hiro2 laugh2
        show hiro_sleep at right2
        show hiro smile1 at right2
        voice audio.hiro_v_conjunction2d
        hi "And you were the only one that she let me play with!"
        hi "I was so sad when you stopped dropping by."

        voice audio.hiro_v_laugh2
        hi "That’s why I’m really happy now that I get to spend time with you here."

        hide keitaro_sleep
        hide keitaro talking3
        show keitaro2_sleep at left2
        show keitaro2 sad2 at left2
        voice audio.keitaro_v_apology2
        k "I’m sorry, Hiro… I wish I could somehow make up for it."

        hide hiro_sleep
        hide hiro smile1
        show hiro2_sleep at right2
        show hiro2 confused1 at right2
        voice audio.hiro_v_thinking3a
        hi "Hmmm… How about this?! "
        hi "Once we finish the summer camp, promise me you’ll spend time with me and my mom again like we used to!"

        hide keitaro2_sleep
        hide keitaro2 sad2
        show keitaro_sleep at left2
        show keitaro compassion1 at left2
        voice audio.keitaro_v_hiro7
        k "Oh… Hiro…"

        show keitaro talking1 at left2
        voice audio.keitaro_v_sure2
        k "Okay, I promise! "

        hide hiro2_sleep
        hide hiro2 confused1
        show hiro_sleep at right2
        show hiro grin1 at right2
        voice audio.hiro_v_laugh2
        hi "That’s a promise, alright?"

        show hiro talking2 at right2
        voice audio.hiro_v_celebrate1
        hi "Oh, boy! I’m sure Mom will be so happy to hear you say that!"
    if nature_hiro == True:
        show keitaro confused3 at left2
        voice audio.keitaro_v_oh3
        k "Oh, Hiro. Now that you’ve mentioned it, how is she by the way?"
        k "Have you heard any news about her?"

        show hiro2 talking1 at right2
        voice audio.hiro_v_conjunction2c
        hi "Well, I did call her in the scoutmaster’s office a few days ago…."
        hi "Apparently she hasn’t improved much since I left."

        hide keitaro_sleep
        hide keitaro confused3
        show keitaro2_sleep at left2
        show keitaro2 worry1 at left2
        voice audio.keitaro_v_worry2c
        k "Oh no… That’s terrible Hiro!"
        k "Do you need to leave and go see her?"

        show hiro2 talking2 at right2
        voice audio.hiro_v_disagree2
        hi "No, I’m sure it’s alright! I bet I know what would make her feel better!"
        hi "You should come and give her a call with me – she always asks about you, you know!"

        hide keitaro2_sleep
        hide keitaro2 worry1
        show keitaro_sleep at left2
        show keitaro talking1 at left2
        voice audio.keitaro_v_sure1
        k "Of course! I’ll be happy to, Hiro!"
        k "And after the summer camp, I’ll be sure to come by your place and visit her just like I promised you!"

        show hiro2 compassion3 at right2
        voice audio.hiro_v_sad1
        hi "Aww~ You still remember… Thanks, Keitaro! Mom will be really happy to see us together again!"

        show keitaro sad2 at left2
        voice audio.keitaro_v_conjunction2b
        k "Actually, I miss her too… I hope she feels better soon."

        hide hiro2_sleep
        hide hiro2 compassion3
        show hiro_sleep at right2
        show hiro laugh3 at right2
        voice audio.hiro_v_boastful3a
        hi "Says the one who’s too sick to get up from bed! Haha!"

    play sound thermometer
    show hiro surprised1 at right2
    voice audio.hiro_v_surprised1a
    hi "Oh! Looks like the thermometer's ready!"
    hi "Let’s see… 38.5 degrees. You still have a mild fever!"

    show hiro laugh1 at right2
    voice audio.hiro_v_laugh2
    hi "You just need to rest a little more, and you’ll be good as new!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_gratitude1
    k "Thanks, Hiro… You’re such a big help…"

    hide hiro_sleep
    hide hiro laugh1
    show hiro2_sleep at right2
    show hiro2 sigh2 at right2
    voice audio.hiro_v_sigh1
    hi "I just wish I could do more! If we could trade places and I could be the sick one, I’d do it in a heartbeat!"

    show keitaro angry4 at left2
    voice audio.keitaro_v_hiro4
    k "Don’t say that, Hiro! I don’t want to see you sick either!"

    hide hiro2_sleep
    hide hiro2 sigh2
    show hiro_sleep at right2
    show hiro confident2 at right2
    voice audio.hiro_v_boastful3a
    hi "I never get sick anyways!"

    show keitaro annoyed1 at left2
    voice audio.keitaro_v_doubt1
    k "I doubt you never get sick, Hiro."

    show hiro playful2 at right2
    voice audio.hiro_v_sarcastic3
    hi "Oh really? Then when was the last time you saw me get sick?"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_well1
    k "Well…"

    show hiro confident3 at right2
    voice audio.hiro_v_boastful1
    hi "See? You can’t remember! I’m invincible! Just like Super Jirou!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh6
    k "Haha. I hope that’s true, Hiro… "

    show hiro grin2 at right2
    voice audio.hiro_v_conjunction2c
    hi "Well, since I’m immune you don’t have to worry about me!"
    hi "Besides, I’ll make sure and take the disease from you just to prove it~"

    hide keitaro_sleep
    hide keitaro laugh1
    show keitaro2_sleep at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_v_confused2
    k "Huh? What are you talking about, Hiro?"

    show hiro_sleep at right3
    show hiro playful3 at right3
    show keitaro2_sleep at left3
    show keitaro2 confused1 at left3
    with move

    voice audio.hiro_v_scheming1
    hi "Hehe, just leave that to me! You’re still sick, so just lie back and let me do all the work!"

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at left3
    show keitaro pout1 at left3
    voice audio.keitaro_v_hiro8
    k "H-Hiro! What are you doing?! It’s so early in the morning..!"

    show hiro confident3 at right3
    voice audio.hiro_v_relief2
    hi "Don’t worry, Keitaro! I’m sure everyone’s still busy with the activity out there!"

    hide keitaro_sleep
    hide keitaro pout1
    show keitaro2_sleep at left3
    show keitaro2 worry3 at left3
    voice audio.keitaro_v_but1
    k "B-But… "

    show hiro playful3 at right3
    voice audio.hiro_v_letsdo3
    hi "Hehe~ Come on! Don’t you want to feel good?"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Hehe~ Come on! Don’t you want to feel good?{fast}"
        "Not now, Hiro.":
            $ working = True
            $ score_hiro -= 2
            show keitaro2 sad2 at left3
            voice audio.keitaro_v_thinking1
            k "N-Not now, Hiro…"

            hide hiro_sleep
            hide hiro playful3
            show hiro2_sleep at right3
            show hiro2 confused2 at right3
            voice audio.hiro_v_question3
            hi "Huh? Why? You afraid we’ll get caught or something?"

            voice audio.keitaro_v_agree4b
            k "Y-Yeah…"

            hide hiro2_sleep
            hide hiro2 confused2
            show hiro_sleep at right3
            show hiro relief3 at right3
            voice audio.hiro_v_relief2
            hi "I just told you, everyone is out doing an activity!"
            hi "They won’t be back for a while! So don’t worry about that!"
        "Just make sure nobody is around.":
            $ working = True
            show keitaro2 sigh1 at left3
            voice audio.keitaro_v_agree5a
            k "Okay… Let’s just make sure nobody is around…"

            show hiro relief3 at right3
            voice audio.hiro_v_question1
            hi "Huh? I just told you, everyone is out doing an activity!"
            hi "They won’t be back for a while! So don’t worry about that!"
        "I do really want to...":
            $ working = True
            $ score_hiro += 1
            hide keitaro2_sleep
            hide keitaro2 worry3
            show keitaro_sleep at left3
            show keitaro compassion1 at left3
            voice audio.keitaro_v_thinking3
            k "I-I do really want to… "
            k "I want to do it again with you… "

            show hiro talking2 at right3
            voice audio.hiro_v_surprised4b
            hi "Wah… Keitaro..!"
        "Actually, I can't stop thinking about it...":
            $ working = True
            $ score_hiro += 2
            hide keitaro2_sleep
            hide keitaro2 worry3
            show keitaro_sleep at left3
            show keitaro compassion3 at left3
            voice audio.keitaro_v_conjunction2b
            k "I haven’t been able to stop thinking about what we did back in the pit, and at the beach…"
            k "I want to do it again with you… "

            show hiro talking2 at right3
            voice audio.hiro_v_surprised4b
            hi "Wah… Keitaro..!"

    hide keitaro_sleep
    hide keitaro compassion1
    hide keitaro compassion3
    show keitaro2_sleep at left3
    show keitaro2 thinking3 at left3
    voice audio.keitaro_v_but1
    k "B-But then… I don’t think I’ll be able to move much in this shape…"

    show hiro confident2 at right3
    voice audio.hiro_v_relief3
    hi "You don’t have to. Just hold still, okay Keitaro?"
    hi "Hehe… Since you’re sick today, let me do all the work…"


    $ foreplay_bg = "cabin"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Hiro"
    $ label_afterforeplay = "afterforeplay_day21_hiro"
    $ foreplay_costume_char1 = "sleep"
    $ foreplay_costume_char2 = "sleep"
    jump foreplay

label afterforeplay_day21_hiro:

    hide screen foreplay_options
    hide screen text_screen
    scene cg black with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}(Hiro caressed my body, moving his hands all over any sensitive spot he could find, making my body tingle…){/i}"
    k "{i}(Soon, I felt a sudden push as Hiro lifted my body, preparing me for what would come next…){/i}"

    play music seagaze loop
    scene cg black
    jump day21_hiro_6

label day21_hiroaftersx:

    scene cg black with fade
    k "{i}It feels so natural to be doing things like this with Hiro now.{/i}"
    k "{i}I’m so glad that I have Hiro with me.{/i}"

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
    play bgsound birds loop
    play music outdoors loop

    show hiro_sleep at right2
    show hiro talking2 at right2
    show keitaro_sleep at left2
    show keitaro normal1 at left2
    voice audio.hiro_v_agree3d
    hi "There we go! You should be able to keep resting now!"

    show keitaro smile2 at left2
    voice audio.keitaro_v_gratitude3a
    k "T-Thanks, Hiro…"

    show keitaro_sleep at p5_1
    show keitaro smile2 at p5_1
    show hiro_sleep at p5_2
    show hiro normal1 at p5_2
    with move

    show yoichi2_camp at p5_3
    show yoichi2 normal1 at p5_3
    show natsumi_camp at p5_4
    show natsumi talking1 at p5_4
    show hunter_camp at p5_5
    show hunter normal1 at p5_5
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Hey guys, we’re back! We ran back here as soon as the activity was finished!"

    show hunter talking1 at p5_5
    voice audio.hunter_v_conjunction1d2
    hu "Speaking of which, how are you feeling now, Keitaro? When we came over to visit you before the morning activity, you were still asleep."

    hide keitaro_sleep
    hide keitaro smile1
    show keitaro2_sleep at p5_1
    show keitaro2 thinking1 at p5_1
    voice audio.keitaro_v_thinking1
    k "U-Umm... I’m feeling a lot better now, thanks to Hiro."

    show yoichi2 thinking1 at p5_3
    voice audio.yoichi_v_conjunction1d
    yi "More importantly, have you and Torch-head finally made up? I’m sick of this drama already."

    show natsumi angry2 at p5_4
    voice audio.natsumi_v_yoichi2
    n "Yoichi, you shouldn’t be asking stuff like that...!"

    hide yoichi2_camp
    hide yoichi2 thinking1
    show yoichi_camp at p5_3
    show yoichi annoyed1 at p5_3
    voice audio.yoichi_v_ignored1
    yi "Oh don’t give me that, Mr. Perfect! You were the one who couldn’t sleep last night worrying about how you made these two fight!"

    hide hiro_sleep
    hide hiro normal1
    show hiro2_sleep at p5_2
    show hiro2 talking2 at p5_2
    voice audio.hiro_v_conjunction2a
    hi "Well, we’re okay now. I wouldn’t be taking care of Keitaro if we were still fighting."

    show natsumi relief4 at p5_4
    voice audio.natsumi_v_sigh3
    n "A-Ah… That’s a relief."

    show hiro2 confused1 at p5_2
    voice audio.hiro_v_thinking2c
    hi "Umm… Natsumi…?"

    show hunter normal1 at p5_5
    show natsumi talking2 at p5_4
    voice audio.natsumi_v_hiro3
    n "Y-Yes, Hiro..?"

    show hiro2 confused2 at p5_2
    voice audio.hiro_v_apology2
    hi "I’ve done a lot of thinking and… well, I realized I was really mean to you yesterday…"
    hi "I-I’m sorry for all those hurtful things I said to you… I didn’t mean them…"

    show natsumi compassion1 at p5_4
    voice audio.natsumi_v_hiro4
    n "Hiro…"
    n "It’s alright… I understand what you were going through… I knew you just needed some time and space to think!"

    show natsumi compassion2 at p5_4
    voice audio.natsumi_v_thinking3a
    n "Besides, we all have our own personal struggles to overcome!"
    n "And it’s great that you two made up! We were all so worried about you two!"

    show hunter smile1 at p5_5
    voice audio.hunter_v_agree1b
    hu "We’re just glad that everything’s fine now."

    show yoichi talking4 at p5_3
    voice audio.yoichi_v_agree9c
    yi "Yeah! Don’t ever fight again, you two! I don’t ever want to sleep over in another cabin ever again!"

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at p5_5
    show hunter2 talking1 at p5_5
    voice audio.hunter_v_thinking1
    hu "Now that everything is settled, how about we all have lunch together? Keitaro must be hungry!"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at p5_1
    show keitaro surprised1 at p5_1
    voice audio.keitaro_v_oh3
    k "I want to tag along too…!"

    show natsumi talking2 at p5_4
    voice audio.natsumi_v_unsure3
    n "You sure you can, Keitaro? You don’t have to force yourself. Your condition might get worse!"
    n "We can just get our lunch from the mess hall and have it here, if you want."

    show keitaro smile1 at p5_1
    voice audio.keitaro_v_agree4b
    k "Really, I can! Hiro took care of me so well, after all! "

    show hiro2 compassion2 at p5_2
    voice audio.hiro_v_sad1
    hi "Aww~ Keitaro! You’re too sweet!"

    show yoichi annoyed4 at p5_3
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh! Stop with the mushy stuff! You two are making me cringe!"

    hide hunter2_camp
    hide hunter2 talking1
    show hunter_camp at p5_5
    show hunter angry3 at p5_5
    voice audio.hunter_v_thinking1
    hu "Make up your mind, Yoichi. Didn’t you say you wanted them to go back to normal?"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p5_3
    show yoichi2 annoyed1 at p5_3
    voice audio.yoichi_v_confused1
    yi "Normal? Now they’re acting like lovebirds or something!"

    show hunter smile2 at p5_5
    voice audio.hunter_v_scheming2
    hu "Sounds like someone’s jealous."

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_3
    show yoichi angry1 at p5_3
    voice audio.yoichi_v_doubt3a1
    yi "What’s your beef with me, huh Twinkerbell?!"

    show natsumi laugh2 at p5_4
    voice audio.natsumi_v_laugh3
    n "Wow. Yoichi is getting roasted by Hunter? Haha! That’s new."

    show yoichi rage2 at p5_3
    voice audio.yoichi_v_rage4
    yi "Shut it, Mr. Perfect!"

    hide hiro2_sleep
    hide hiro2 compassion2
    show hiro_sleep at p5_2
    show hiro talking2 at p5_2
    voice audio.hiro_v_conjunction2
    hi "Anyway, guys! Let’s go get lunch already! Keitaro needs to take his medicine!"

    if cheat_hiro == True:
        show hunter talking2 at p5_5
        voice audio.hunter_v_keitaro2
        hu "Keitaro, that means we need to get you changed into your uniform. "

        show keitaro grin1 at p5_1
        voice audio.keitaro_v_agree1
        k "R-Right..!"

        show hunter talking1 at p5_5
        voice audio.hunter_v_natsumi2
        hu "Natsumi, can you help me walk Keitaro to the bathroom?"

        show natsumi talking1 at p5_4
        voice audio.natsumi_v_agree4a
        n "O-Of course! If you don’t mind that, Hiro!"

        show hiro talking1 at p5_2
        voice audio.hiro_v_agree3d
        hi "Sure, go ahead guys! I’ll get changed here! My uniform is just on my bed!"

        show hunter talking2 at p5_5
        voice audio.hunter_v_agree2b
        hu "We’ll be right back."

        hide hunter_camp
        hide hunter talking2
        hide natsumi_camp
        hide natsumi talking1
        hide keitaro_sleep
        hide keitaro grin1
        with dissolve

        show hiro_sleep at left2
        show hiro talking1 at left2
        show yoichi_camp at right2
        show yoichi normal2 at right2
        with move
        yi "..."

        hide hiro_sleep
        hide hiro talking1
        show hiro2_sleep at left2
        show hiro2 surprised2 at left2
        voice audio.hiro_v_question3
        hi "Huh? Why are you glaring at me like that, Wolfboy?"

        hide yoichi_camp
        hide yoichi normal1
        show yoichi2_camp at right2
        show yoichi2 annoyed1 at right2
        voice audio.yoichi_v_sarcastic2
        yi "What does it look like I’m doing? I’m waiting for you to get changed!"

        show hiro2 talking2 at left2
        voice audio.hiro_v_thinking1
        hi "You don’t have to wait for me. Why don’t you go ahead to the mess hall and save some seats for us?"

        hide yoichi2_camp
        hide yoichi2 annoyed1
        show yoichi_camp at right2
        show yoichi rage1 at right2
        voice audio.yoichi_v_rage3
        yi "Shut up! I’ll stay if I want to stay!"

        hide hiro2_sleep
        hide hiro2 talking2
        show hiro_sleep at left2
        show hiro surprised2 at left2
        hi "..."

        hide yoichi_camp
        hide yoichi rage1
        show yoichi2_camp at right2
        show yoichi2 talking3 at right2
        voice audio.yoichi_v_apology4
        yi "Hmph. So it looks like you and Frogboy really made up, huh?"

        hide hiro_sleep
        hide hiro surprised2
        show hiro2_sleep at left2
        show hiro2 talking4 at left2
        voice audio.hiro_v_agree4d
        hi "Y-Yeah… Sort of…"
        hi "There’s no point in fighting any more, especially since I was the one mostly at fault."

        show hiro2 confused1 at left2
        voice audio.hiro_v_thinking3a
        hi "I was giving Keitaro a hard time acting jealous like that, and that wasn’t fair."
        hi "I just need to do my best to stop being so selfish with him."

        show yoichi2 talking1 at right2
        voice audio.yoichi_v_doubt4a
        yi "I’m surprised – I thought you guys were done for."
        yi "Guess I was wrong…"

        show hiro2 relief1 at left2
        voice audio.hiro_v_nah2
        hi "Nah, I don’t think something like this would ruin our relationship!"
        hi "We’ve been together for so long, and we wouldn’t let a little fight stop us."
        yi "..."

        show hiro2 angry3 at left2
        voice audio.hiro_v_thinking3a
        hi "Wait a second… Did you want us to break up?!"

        show yoichi2 annoyed1 at right2
        voice audio.yoichi_v_sympathy4
        yi "O-Of course not! Why would I want you to break up?! You two aren’t even together in the first place!"
        yi "It would be stupid to have expected anything from it anyways…"

        show hiro2 confused1 at left2
        voice audio.hiro_v_wait1
        hi "W-Wait… Yoichi… Do you… like me?"

        show yoichi2 tired1 at right2
        voice audio.yoichi_v_annoyed5b2
        yi "Ugh. I guess you’re not as dense as that stupid Keitaro…"

        show hiro2 serious2 at left2
        voice audio.hiro_v_yoichi5
        hi "Y-Yoichi…"

        show yoichi2 angry1 at right2
        voice audio.yoichi_v_apology3
        yi "Don’t bother getting all mushy on me!"
        yi "You already made your decision, after all. And it’s not like I expected anything from the start, anyways."

        show yoichi2 thinking1 at right2
        voice audio.yoichi_v_thinking2
        yi "What happened between us doesn’t mean anything to me! So, don’t think that I’ll come crawling after you the way you did with Keitaro!"

        show yoichi2 angry2 at right2
        voice audio.yoichi_v_apology2
        yi "Hmph! I’m outta here! Just meet me and everyone at the mess hall fast or you’ll have to eat your lunch standing up!"

        hide yoichi2_camp
        hide yoichi2 angry2
        with dissolve

        show hiro2_sleep at center
        show hiro2 serious2 at center
        with move

        hide hiro2_sleep
        hide hiro2 serious2
        show hiro_sleep at center
        show hiro angry1 at center
        voice audio.hiro_v_wait1
        hi "H-hey! Come back here!"
        hi "Y-Yoichi…"

        show hiro_sleep at p4_1
        show hiro angry1 at p4_1
        with move

        show natsumi_camp at p4_3
        show natsumi normal2 at p4_3
        show keitaro_camp at p4_2
        show keitaro normal1 at p4_2
        show hunter_camp at p4_4
        show hunter smile2 at p4_4
        with dissolve

        voice audio.hunter_v_greeting2
        hu "We’re ready."

        hide keitaro_camp
        hide keitaro normal1
        show keitaro2_camp at p4_2
        show keitaro2 talking2 at p4_2
        voice audio.keitaro_v_oh4
        k "O-Oh. Where’s Yoichi?"

        hide hiro_sleep
        hide hiro angry1
        show hiro2_sleep at p4_1
        show hiro2 talking1 at p4_1
        voice audio.hiro_v_thinking1
        hi "Uh... He went ahead to the mess hall to save us some seats!"

        show natsumi surprised1 at p4_3
        voice audio.natsumi_v_rush2
        n "Oh! Let’s hurry up then!"
    if cheat_hiro == False:
        show hiro talking1 at p5_2
        voice audio.hiro_v_keitaro9
        hi "Keitaro, we need to get changed into our uniforms!"

        show keitaro talking1 at p5_1
        voice audio.keitaro_v_agree1
        k "R-Right..!"

        show natsumi talking2 at p5_4
        voice audio.natsumi_v_yoichi3
        n "Yoichi, why don’t you go ahead to the mess hall and save some seats for us?"

        hide yoichi_camp
        hide yoichi rage2
        show yoichi2_camp at p5_3
        show yoichi2 annoyed1 at p5_3
        voice audio.yoichi_v_agree6a
        yi "Fine! Don’t make me wait too long then!"

        hide yoichi2_camp
        hide yoichi2 annoyed1
        with dissolve

        show hiro talking2 at p5_2
        voice audio.hiro_v_rush3
        hi "Let’s get changed, okay Keitaro? We don’t want to keep them waiting!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound messhall loop
    play music warm_touch loop

    show natsumi_camp at p5_1
    show natsumi normal2 at p5_1
    show hunter_camp at p5_2
    show hunter smile2 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show hiro2_camp at p5_4
    show hiro2 normal2 at p5_4
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_rush3
    yi "It’s about time you all got here! Hurry up! I’m starving."

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh1
    n "Haha! Yoichi seems to be the one in a prickly mood today."

    show yoichi angry5 at p5_5
    voice audio.yoichi_v_rage3
    yi "Shut up."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree5a
    n "We’ll be getting some food now. Save these seats for us alright?"

    show keitaro smile1 at p5_3
    voice audio.keitaro_v_laugh4
    k "Okay, Natsumi!"

    hide natsumi_camp
    hide natsumi talking1
    hide hiro2_camp
    hide hiro2 normal2
    hide hunter_camp
    hide hunter smile2
    with dissolve

    show keitaro_camp at left2
    show keitaro smile1 at left2
    show yoichi_camp at right2
    show yoichi normal1 at right2
    with move

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)
    k "..."

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at right2
    show yoichi2 thinking1 at right2
    voice audio.yoichi_v_thinking1
    yi "You sure you’re feeling better already, Frogboy?"

    show keitaro talking1 at left2

    k "Yeah. Thanks for worrying about me, Yoichi."
    yi "..."

    show yoichi2 talking3 at right2
    voice audio.yoichi_v_sigh2
    yi "You’re pretty lucky, you know."

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_surprised3
    k "Eh?"

    show yoichi2 talking4 at right2
    voice audio.yoichi_v_conjunction1b
    yi "To have a special someone care for you like that."

    show keitaro2 confused1 at left2
    voice audio.keitaro_v_confused2
    k "W-What do you mean?"

    show yoichi2 talking1 at right2
    voice audio.yoichi_v_insult1
    yi "I’m talking about Torch-head!"

    show keitaro2 thinking3 at left2
    voice audio.keitaro_v_oh1
    k "Umm…"

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_rush4a
    yi "Oh, come on. Don’t play dumb."
    yi "You know how he feels about you. It’s not like he hides it or anything."

    show keitaro2 shy1 at left2
    k "..."

    show yoichi2 talking3 at right2
    voice audio.yoichi_v_conjunction1b
    yi "You should at least give him an answer."
    yi "Just because I’m curious, I want to ask you something."
    yi "What do you even feel about him?"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "What do you even feel about him?{fast}"
        "I like him just as much as he likes me.":
            $ working = True
            $ score_hiro += 2
            k "{i}(Hiro is someone who’s very special to me…!){/i}"
            k "{i}(H-He’s someone who I really like…){/i}"
            k "{i}(And during the past few weeks… my relationship with Hiro has been closer than ever!){/i}"
            k "{i}(If I’m already this certain of what I’m feeling for Hiro…){/i}"
            k "{i}(Then what’s stopping me from telling him…?){/i}"

            hide yoichi2_camp
            hide yoichi2 talking3
            show yoichi_camp at right2
            show yoichi annoyed5 at right2
            voice audio.yoichi_v_hey1
            yi "Hello?! Have you gone deaf or something??"

            hide keitaro2_camp
            hide keitaro2 shy1
            show keitaro_camp at left2
            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah! I’m sorry, Yoichi…"

            hide yoichi_camp
            hide yoichi annoyed5
            show yoichi2_camp at right2
            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_conjunction1d
            yi "So are you gonna answer my question or not?"

            hide keitaro_camp
            hide keitaro panic1
            show keitaro2_camp at left2
            show keitaro2 sad2 at left2
            voice audio.keitaro_v_well2
            k "Umm… Well…"

            hide keitaro2_camp
            hide keitaro2 sad2
            show keitaro_camp at left2
            show keitaro compassion3 at left2
            voice audio.keitaro_v_agree2
            k "I like him just as much as he likes me."

            show yoichi2 confused3 at right2
            voice audio.yoichi_v_annoyed2
            yi "Like his boyfriend then?"

            hide keitaro_camp
            hide keitaro compassion3
            show keitaro2_camp at left2
            show keitaro2 thinking3 at left2
            voice audio.keitaro_v_well1
            k "I…"
        "He's more than just a friend.":
            $ working = True
            $ score_hiro += 1
            k "{i}(Right now, I know that I see Hiro more than just a friend…){/i}"
            k "{i}(I mean… normal friends don't usually do the things we do, right…?){/i}"

            k "{i}(And during the past few weeks… my relationship with Hiro has been closer than ever!){/i}"
            k "{i}(If I’m already this certain of what I’m feeling for Hiro…){/i}"
            k "{i}(Then what’s stopping me from telling him…?){/i}"
            hide yoichi2_camp
            hide yoichi2 talking3
            show yoichi_camp at right2
            show yoichi annoyed5 at right2
            voice audio.yoichi_v_hey1
            yi "Hello?! Have you gone deaf or something??"

            hide keitaro2_camp
            hide keitaro2 shy1
            show keitaro_camp at left2
            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah! I’m sorry, Yoichi…"

            hide yoichi_camp
            hide yoichi annoyed5
            show yoichi2_camp at right2
            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_conjunction1d
            yi "So are you gonna answer my question or not?"

            hide keitaro_camp
            hide keitaro panic1
            show keitaro2_camp at left2
            show keitaro2 sad2 at left2
            voice audio.keitaro_v_well2
            k "Umm… Well…"

            hide keitaro2_camp
            hide keitaro2 sad2
            show keitaro_camp at left2
            show keitaro compassion3 at left2
            voice audio.keitaro_v_agree2
            k "He’s more than just a friend…"

            show yoichi2 thinking1 at right2
            voice audio.yoichi_v_thinking1
            yi "You mean, like a best friend then?"

            hide keitaro_camp
            hide keitaro compassion3
            show keitaro2_camp at left2
            show keitaro2 shy1 at left2
            voice audio.keitaro_v_scared1
            k "S-Something more than that definitely."

            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_conjunction1d
            yi "Just what do you mean, exactly?"

            show keitaro2 thinking3 at left2
            voice audio.keitaro_v_well1
            k "I-I…"
        "I don't know yet.":
            $ working = True
            k "{i}(Even now… I don’t know what this feeling I have for Hiro is…){/i}"
            k "{i}(Have my feelings for him gone deeper?){/i}"
            k "{i}(If so… then why can’t I bring myself to tell this to Hiro…?){/i}"
            k "{i}(Am I afraid of commitment…?){/i}"
            hide yoichi2_camp
            hide yoichi2 talking3
            show yoichi_camp at right2
            show yoichi annoyed5 at right2
            voice audio.yoichi_v_hey1
            yi "Hello?! Have you gone deaf or something??"

            hide keitaro2_camp
            hide keitaro2 shy1
            show keitaro_camp at left2
            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah! I’m sorry, Yoichi…"

            hide yoichi_camp
            hide yoichi annoyed5
            show yoichi2_camp at right2
            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_conjunction1d
            yi "So are you gonna answer my question or not?"

            hide keitaro_camp
            hide keitaro panic1
            show keitaro2_camp at left2
            show keitaro2 sad2 at left2
            voice audio.keitaro_v_well2
            k "Umm… Well…"

            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking2
            k "I don’t know how to answer that yet…"

            show yoichi2 annoyed2 at right2
            voice audio.yoichi_v_annoyed2
            yi "Tch. I knew it."
        "He's my best friend.":
            $ working = True
            $ score_hiro -= 1
            k "{i}(Hiro is… my best friend… Right…?){/i}"
            k "{i}(But why do I still have doubts?){/i}"
            k "{i}(Have my feelings for him gone deeper?){/i}"
            k "{i}(If so… then why can’t I bring myself to tell this to Hiro…?){/i}"
            k "{i}(Am I afraid of commitment…?){/i}"
            hide yoichi2_camp
            hide yoichi2 talking3
            show yoichi_camp at right2
            show yoichi annoyed5 at right2
            voice audio.yoichi_v_hey1
            yi "Hello?! Have you gone deaf or something??"

            hide keitaro2_camp
            hide keitaro2 shy1
            show keitaro_camp at left2
            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah! I’m sorry, Yoichi…"

            hide yoichi_camp
            hide yoichi annoyed5
            show yoichi2_camp at right2
            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_conjunction1d
            yi "So are you gonna answer my question or not?"

            hide keitaro_camp
            hide keitaro panic1
            show keitaro2_camp at left2
            show keitaro2 sad2 at left2
            voice audio.keitaro_v_well2
            k "Umm… Well…"

            show keitaro2 sad5 at left2
            voice audio.keitaro_v_well1
            k "He’s my best friend."

            show yoichi2 annoyed2 at right2
            voice audio.yoichi_v_question1a
            yi "You mean you like him ‘just’ as your best friend?"

            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking1
            k "I-I… maybe… something more than that…"

            show yoichi2 annoyed2 at right2
            voice audio.yoichi_v_annoyed2
            yi "Tch. I knew it."

    show yoichi2 sigh1 at right2
    voice audio.yoichi_v_sigh2
    yi "*sigh* I know this is coming out of nowhere, but I just wanted to remind you of something."
    yi "You better take good care of Hiro."

    hide keitaro2_camp
    hide keitaro2 thinking1
    hide keitaro2 thinking3
    show keitaro_camp at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_surprised6
    k "Huh…? Did you just call him Hiro?"

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_soo1c
    yi "S-So what if I did?! That’s his name, isn’t it?!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at left2
    show keitaro2 sad2 at left2
    voice audio.keitaro_v_well1
    k "W-Well, yes but…"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at right2
    show yoichi talking5 at right2
    voice audio.yoichi_v_sigh1
    yi "Look, ALL I’M SAYING is that stupid Torch-head chose you and he obviously cares a lot about you. Probably more than you realize!"
    yi "And he doesn’t know how to take care of himself so…"

    show yoichi annoyed2 at right2
    voice audio.yoichi_v_apology3
    yi "You better do everything you can for him and make him happy!"

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_thinking5a
    k "I-I don’t understand where all of this is coming from, Yoichi…"

    hide yoichi_camp
    hide yoichi annoyed2
    show yoichi2_camp at right2
    show yoichi2 annoyed4 at right2
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, how the hell does Torch-head keep up with that thick skull of yours?!"
    yi "I shouldn’t have brought this up in the first place!"

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_well2
    k "Well… I want you to know that I will always do my best to make Hiro happy! The same way he does for me!"
    k "I know how lucky I am to have someone like and care for me so much… And it’s true that I made some mistakes that hurt him."

    voice audio.keitaro_v_but1
    k "But I won’t let things stay like this. I have to give Hiro the care that he deserves as well!"

    show yoichi2 relief3 at right2
    voice audio.yoichi_v_hah1
    yi "Hah… I wasn’t expecting to hear that from you."
    yi "I guess I finally get it then. The reason that stupid Torch-head is head over heels for you."

    show keitaro serious1 at left2
    voice audio.keitaro_v_yoichi4
    k "Yoichi…"

    show yoichi2 annoyed4 at right2
    voice audio.yoichi_v_annoyed5a2
    yi "Ughh! Where are those three?! I’m already starving!"
    yi "Stay here. I’ll go check out what’s taking them so long."

    hide yoichi2_camp
    hide yoichi2 annoyed4
    with dissolve

    show keitaro_camp at center
    show keitaro serious1 at center
    with move

    k "{i}(This whole time I never noticed that Yoichi was watching over me and Hiro.){/i}"
    k "{i}(At first, I felt like he was being hostile by suddenly asking those questions.){/i}"
    k "{i}(But then I realized that he did that out of concern.){/i}"
    k "{i}(I guess he really is more mature than I thought.){/i}"

    show keitaro_camp at left2
    show keitaro serious1 at left2
    with move

    show aiden2_camp at right2
    show aiden2 talking2 at right2
    with dissolve

    voice audio.aiden_v_surprised2b
    a "Oh, there you are, buddy!"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_surprised8
    k "A-Ah! Sir Aiden!"

    show aiden2 talking1 at right2
    voice audio.aiden_v_conjunction1a
    a "I was looking for you back at the cabin! I didn’t expect to see you here up and well already!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_yessir1c
    k "Yes, sir! Hiro has been taking good care of me!"

    hide aiden2_camp
    hide aiden2 talking1
    show aiden_camp at right2
    show aiden grin1 at right2
    voice audio.aiden_v_relief1
    a "Aaah! That’s good to hear! Why isn’t he with you, though?"

    show aiden surprised5 at right2
    voice audio.aiden_v_worry1a
    a "Uh-oh! Don’t tell me you two are still fighting?!" with vpunch

    show keitaro talking2 at left2
    voice audio.keitaro_v_denial7c2
    k "N-No! He’s actually right over at the lunch counter with Natsumi and Hunter, getting some food."
    k "A-And… Hiro and I are okay now…"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "Although, can I ask how you knew we had a fight, sir?"

    hide aiden_camp
    hide aiden surprised5
    show aiden2_camp at right2
    show aiden2 talking4 at right2
    voice audio.aiden_v_conjunction2a
    a "Well… About that… I kinda came across Hiro yesterday while he was upset."
    a "Poor guy was so down in the dumps yesterday… He felt really unappreciated and ignored."

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at left2
    show keitaro2 confused2 at left2
    voice audio.keitaro_v_question3
    k "Hiro said that..?"

    show aiden2 talking2 at right2
    voice audio.aiden_v_agree5d
    a "Yeah! You and Natsumi actually cut us off mid-conversation, if you remember."

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_oh4
    k "O-Oh..!"

    show aiden2 smile1 at right2
    voice audio.aiden_v_conjunction2b
    a "But that’s over now, right? I’m glad to hear that you two have finally made up!"

    voice audio.aiden_v_scheming1
    a "All Hiro ever does is talk about you, you know! He’s obviously into you, buddy!"

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "I-I know I haven’t been the best at noticing Hiro’s feelings…"

    show keitaro2 compassion3 at left2
    k "But I’m really trying! And to be honest… I think I like Hiro as well…"

    show keitaro2 talking3 at left2
    voice audio.keitaro_v_conjunction2c
    k "A-Actually, sir… Yoichi was just here a while ago asking me the same thing…"

    show aiden2 thinking5 at right2
    voice audio.aiden_v_thinking1
    a "I get why he’d ask you that. It’s frustrating to see you two holding back your feelings for each other like this. "
    a "You should both just be honest with each other."

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_apology2
    k "I’m sorry, Sir Aiden… Even after everything I’ve gone through with Hiro… there’s something that I just can’t get off my mind…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    show aiden2 thinking3 at right2
    voice audio.aiden_v_keitaro2
    a "Then tell me, Keitaro. What’s holding you back from telling Hiro how you feel?"

    k "{i}The moment Sir Aiden asked that, it was as if he had faded off into the distance… {/i}"
    k "{i}And I just realized that…{/i}"
    k "{i}All this time, I haven’t told Hiro how I truly feel about him.{/i}"
    k "{i}There’s no doubt that I like him now more than ever. {/i}"
    k "{i}But why? What’s holding me back..?!{/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}But why? What’s holding me back..?!{fast}{/i}"
        "I don't want to hurt him.":
            $ working = True
            $ score_hiro -= 1
            show keitaro2 sad2 at left2
            show aiden2 thinking3 at right2
            play bgsound messhall
            play music warm_touch loop
            voice audio.keitaro_v_well2
            k "It’s unfair to tell him I like him without knowing the reason I do. I don’t want to hurt him…"

            show keitaro2 talking2 at left2
            voice audio.keitaro_v_thinking4b
            k "I don’t want to give him a rushed answer just because I have to…"
            k "He deserves to know the truth when I’m really ready!"
        "I'm afraid I'm not good enough.":
            $ working = True
            show keitaro2 sad2 at left2
            show aiden2 thinking3 at right2
            play bgsound messhall
            play music warm_touch loop
            voice audio.keitaro_v_well2
            k "I’m afraid I’m not good enough…"
            k "I’ve been together with Hiro for so long… And it’s only here in Camp Buddy that I’ve started to see him this way…"

            show keitaro2 talking2 at left2
            voice audio.keitaro_v_thinking4b
            k "I think it’s unfair to give him a rushed answer just because I have to…"
            k "He deserves to know the truth when I’m really ready!"
        "I'm not sure about my feelings yet.":
            $ working = True
            $ score_hiro += 1
            show keitaro2 thinking1 at left2
            show aiden2 thinking3 at right2
            play bgsound messhall
            play music warm_touch loop
            voice audio.keitaro_v_thinking4b
            k "I’m not sure about my feelings yet…"
            k "I’ve been together with Hiro for so long… And it’s only here in Camp Buddy that I’ve started to see him this way…"

            show keitaro2 thinking3 at left2
            voice audio.keitaro_v_well2
            k "This is all new to me… And I don’t want to rush and give him an answer just because I have to…"
        "I'm not ready yet.":
            $ working = True
            $ score_hiro += 2
            show keitaro2 talking2 at left2
            show aiden2 thinking3 at right2
            play bgsound messhall
            play music warm_touch loop
            voice audio.keitaro_v_well2
            k "I… I’m not ready yet…"
            k "I’ve been together with Hiro for so long… And it’s only here in Camp Buddy that I’ve started to see him this way…"

            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking4b
            k "I know that things will work out if I just tell Hiro how I feel…"
            k "But then, there’s always this part of me that holds on to the times we’ve shared together… "

            show keitaro2 sigh3 at left2
            voice audio.keitaro_v_sigh5
            k "To think that all this time, Hiro wanted something more and I didn’t see it until now."
            k "This is all so new to me… And I don’t want to rush and give him an answer just because I have to…"

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_unsure1
    k "I want to give it more time to really be sure about how I feel!"

    show aiden2_camp at center
    show aiden2 compassion2 at center
    with move

    voice audio.aiden_v_compassion1a
    a "*pats Keitaro’s shoulder*"

    voice audio.aiden_v_agree3o
    a "I understand, buddy."
    a "Somehow, I knew this was why. And I totally get it too!"

    show aiden2_camp at right2
    show aiden2 shy5 at right2
    with move

    voice audio.aiden_v_apology2
    a "I’m sorry for asking you that all of a sudden. I didn’t mean to stress you out, especially when you’re still sick."

    show keitaro2 talking3 at left2
    voice audio.keitaro_v_compassion9
    k "N-No, Sir Aiden..! It’s about time that I started to think about it…"

    show keitaro2 smile1 at left2
    voice audio.keitaro_v_conjunction2b
    k "Actually... I’m grateful that all of you want to see me and Hiro happy together…"
    k "The least I can do is to start figuring out my feelings as well and give Hiro the answer he deserves…"

    show keitaro2 compassion1 at left2
    voice audio.keitaro_v_well1
    k "…when the time comes."

    hide aiden2_camp
    hide aiden2 shy5
    show aiden_camp at right2
    show aiden grin2 at right2
    voice audio.aiden_v_impressed2
    a "That’s really good, Keitaro! I think a decision like that really shows how much you’re growing up!"

    show keitaro2_camp at p6_5
    show keitaro2 compassion1 at p6_5
    show aiden_camp at p6_6
    show aiden grin2 at p6_6
    with move

    show hiro_camp at p6_4
    show hiro talking2 at p6_4
    show natsumi_camp at p6_1
    show natsumi normal1 at p6_1
    show hunter_camp at p6_2
    show hunter normal1 at p6_2
    show yoichi2_camp at p6_3
    show yoichi2 normal2 at p6_3
    with dissolve

    voice audio.hiro_v_greeting1
    hi "We’re back!"

    show hunter laugh3 at p6_2
    voice audio.hunter_v_laugh2
    hu "We took a lot longer than we were supposed to. Hiro couldn’t pick from all the food up there."

    show natsumi laugh1 at p6_1
    voice audio.natsumi_v_laugh1
    n "Haha! It’s really nice to see Hiro back to his enthusiastic appetite~!"

    hide yoichi2_camp
    hide yoichi2 normal2
    show yoichi_camp at p6_3
    show yoichi angry1 at p6_3
    voice audio.yoichi_v_surprised2a
    yi "GAH! Enough with the talk already! I’m starving!"

    show aiden talking2 at p6_6
    voice audio.aiden_v_surprised1b
    a "Oh that’s right - you guys haven’t had your breakfasts yet! Time for me to go do the laundry before I get caught up in kitchen duty again!"

    hide keitaro2_camp
    hide keitaro2 compassion1
    show keitaro_camp at p6_5
    show keitaro talking1 at p6_5
    voice audio.keitaro_v_aiden1
    k "S-Sir Aiden..! Thank you so much again for earlier…"

    show aiden smile2 at p6_6
    voice audio.aiden_v_response2
    a "Don’t mention it, buddy!"

    voice audio.aiden_v_goodbye1
    a "Now if you boys don’t mind, your big bro will be off to do some work! Seeya!"

    hide aiden_camp
    hide aiden smile2
    with dissolve

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show yoichi_camp at p5_3
    show yoichi angry1 at p5_3
    show hiro_camp at p5_4
    show hiro talking1 at p5_4
    show keitaro_camp at p5_5
    show keitaro normal1 at p5_5
    with move

    voice audio.hiro_v_keitaro7
    hi "You had a chat with Bro-Aiden earlier, Keitaro?"

    show keitaro smile1 at p5_5
    voice audio.keitaro_v_agree1
    k "Yeah! Just a little!"

    show natsumi talking4 at p5_1
    voice audio.natsumi_v_comeon1
    n "Guys, our food is getting cold. Let’s start eating!"

    show hiro talking2 at p5_4
    voice audio.hiro_v_agree1
    hi "Oh, right! Keitaro, you need to eat a lot, okay?!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I can’t help but think about what Sir Aiden and Yoichi told me…{/i}"
    k "{i}But it’s a good thing they talked about that with me… I haven’t been very attentive to my relationship with Hiro ever since his confession…{/i}"
    k "{i}I just have to keep doing what I can for now. Rushing things won’t do us any good.{/i}"
    k "{i}I’m sure the perfect time will come when I’m really ready!{/i}"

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
    play music time_to_get_some_rest loop

    show keitaro_camp at p5_1
    show keitaro normal1 at p5_1
    show hiro_camp at p5_2
    show hiro relief4 at p5_2
    show hunter_camp at p5_3
    show hunter smile1 at p5_3
    show natsumi_camp at p5_4
    show natsumi normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    voice audio.hiro_v_relief4
    hi "*Buuuuurp* Fwaaaah! I’m so full!"
    hi "I don’t think I could eat anything else even if I tried!"

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_well1
    k "Well you do always eat more than you should, Hiro."

    show hiro sigh3 at p5_2
    voice audio.hiro_v_exhale1a
    hi "I can’t help it! You know how good Bro-Aiden’s cooking is!"

    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    with move

    show natsumi angry2 at p5_4
    voice audio.natsumi_v_yoichi2
    n "Yoichi! What do you think you’re doing?"

    show yoichi annoyed1 at p6_6
    voice audio.yoichi_v_confused1
    yi "What does it look like?! I’m gonna get some shut-eye! All that eating really made me sleepy."

    show natsumi_camp at p6_5
    show natsumi angry4 at p6_5
    with move

    voice audio.natsumi_v_disagree2
    n "You know you shouldn’t do that, Yoichi! You’ll get nightmares if you sleep right after you eat!"

    show yoichi angry6 at p6_6
    voice audio.yoichi_v_omg1
    yi "Oh my god. Please shut up! And don’t touch me!"

    play sound doorknock
    show hunter surprised1 at p5_3
    voice audio.hunter_v_surprised1
    hu "O-Oh..! Someone’s at the door."

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p5_1
    show keitaro2 thinking1 at p5_1
    voice audio.keitaro_v_thinking5a
    k "Hmm..? Who could that be?"

    hide hiro_camp
    hide hiro sigh3
    show hiro2_camp at p5_2
    show hiro2 talking1 at p5_2
    voice audio.hiro_v_thinking1
    hi "I’ll go check!"

    show hiro2_camp at p5_1
    show hiro2 talking1 at p5_1
    show keitaro2_camp at p5_2
    show keitaro2 thinking1 at p5_2
    with move

    play sound doorclose

    show hiro2_camp at p7_3c
    show hiro2 talking1 at p7_3c
    show keitaro2_camp at p7_4c
    show keitaro2 thinking1 at p7_4c
    show hunter_camp at p7_5c
    show hunter surprised1 at p7_5c
    show natsumi_camp at p7_6c
    show natsumi surprised1 at p7_6c
    show yoichi_camp at p7_7c
    show yoichi annoyed1 at p7_7c
    with move

    show lee_camp at p7_1c
    show lee normal2 at p7_1c
    show eduard_camp at p7_2c
    show eduard shy4 at p7_2c
    with dissolve

    voice audio.eduard_v_thinking2c
    e "Ummm… Hello."

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p7_3c
    show hiro surprised1 at p7_3c
    voice audio.hiro_v_question5
    hi "E-Eh? Eduard? Lee? What are you doing here?"

    show eduard confused2 at p7_2c
    voice audio.eduard_v_thinking1a
    e "Is Keitaro here? "

    show hiro angry3 at p7_3c
    voice audio.hiro_v_panic3
    hi "What do you want with Keitaro? Are you here to cause more trouble?"

    show eduard worry1 at p7_2c
    voice audio.eduard_v_omg2
    e "N-No, nothing like that! We heard that he was sick, so we wanted to pay him a visit and talk to him about something."

    show lee talking3 at p7_1c
    voice audio.lee_v_agree1c
    l "We assure you, our intentions are completely free of hostility!"
    l "If anything, we’re here to request a peace treaty with you people."

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p7_7c
    show yoichi2 annoyed3 at p7_7c
    voice audio.yoichi_v_apology3
    yi "I’m not buying it. They’re probably just stirring up trouble for Taiga again."

    show eduard worry2 at p7_2c
    voice audio.eduard_v_comeon
    e "Come on, guys! We helped you out in your little investigation!"

    hide hunter_camp
    hide hunter surprised1
    show hunter2_camp at p7_5c
    show hunter2 talking2 at p7_5c
    voice audio.hunter_v_suspicious2
    hu "Hmmm… They did tell us the truth the other day…"

    show hiro talking1 at p7_3c
    voice audio.hiro_v_thinking1
    hi "But Wolfboy is right! How can we be sure that you guys aren’t doing Taiga’s bidding as we speak?!"

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_question1
    e "Hello? How can we be scheming with Taiga if he locked us out of our cabin?"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p7_4c
    show keitaro talking2 at p7_4c
    voice audio.keitaro_v_confused2
    k "What…? Taiga locked you out of your cabin…? "

    show eduard angry4 at p7_2c
    voice audio.eduard_v_annoyed5b
    e "Ugh! Just let us in already so we can explain ourselves!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p7_4c
    show keitaro2 worry3 at p7_4c
    voice audio.keitaro_v_stopit1
    k "Please, guys. Let’s give them a chance to talk to us…."

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p7_3c
    show hiro2 talking1 at p7_3c
    voice audio.hiro_v_agree3a
    hi "Alright! But I’m watching them closely, okay?! Don’t you guys try anything fishy!"

    show lee talking2 at p7_1c
    voice audio.lee_v_gratitude2
    l "T-Thank you. We guarantee you our motives are benevolent."

    show lee_camp at p7_1d
    show lee talking2 at p7_1d
    show hiro2_camp at p7_3d
    show hiro2 talking1 at p7_3d
    show eduard_camp at p7_2d
    show eduard shy2 at p7_2d
    show keitaro2_camp at p7_4d
    show keitaro2 worry3 at p7_4d
    show hunter2_camp at p7_5d
    show hunter2 talking2 at p7_5d
    show natsumi_camp at p7_6d
    show natsumi normal1 at p7_6d
    show yoichi2_camp at p7_7d
    show yoichi2 annoyed1 at p7_7d
    with move

    show eduard_camp at p7_2d
    show eduard shy2 at p7_2d
    voice audio.eduard_v_conjunction2b
    e "So yeah~ You see… we’re actually here to ask you guys a favor…"

    show yoichi2 annoyed1 at p7_7d
    voice audio.yoichi_v_confused1
    yi "Huh? After all the trouble your sad excuse of a leader got us in, you’d dare to ask us a favor?"

    show eduard sad4 at p7_2d
    voice audio.eduard_v_agree2a
    e "I get that you’re all still mad about that… But we’re telling you, we’re just as disappointed..!"

    show lee sad3 at p7_1d
    voice audio.lee_v_thinking2b
    l "Taiga was distressed that we’ve spread information about Sir Goro’s photograph to all of you…"

    show eduard sad4 at p7_2d
    voice audio.eduard_v_annoyed6a
    e "He said that we helped you bust him for that camera issue thingy!"
    e "I mean, like, we didn’t sell him out!"

    show eduard sigh1 at p7_2d
    voice audio.eduard_v_sigh2
    e "We didn’t even know what he was doing in the first place! If we did, we’d even try and cover for him..!"
    e "When he found out about that… he locked us out of our cabin…"

    show eduard sad2 at p7_2d

    e "And now he’s saying we aren’t friends anymore…"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p7_3d
    show hiro angry1 at p7_3d
    voice audio.hiro_v_thinking3a
    hi "Why are you even friends with him in the first place? You guys deserve better!"

    show eduard sad4 at p7_2d
    voice audio.eduard_v_conjunction3a
    e "He wasn’t like this at all when we first met him…"

    show lee sad4 at p7_1d
    voice audio.lee_v_confident3b1
    l "Something about him has changed. He’s no longer the same Taiga that we’ve adored and respected..."
    l "It’s quite the complex narrative, really… It might take a while to properly explain."

    hide keitaro2_camp
    hide keitaro2 worry3
    show keitaro_camp at p7_4d
    show keitaro talking1 at p7_4d
    voice audio.keitaro_v_dontworry1
    k "Don’t worry. We’re here to listen!"

    show eduard compassion1 at p7_2d
    e "..."

    show lee compassion1 at p7_1d
    l "..."

    show eduard talking1 at p7_2d
    voice audio.eduard_v_conjunction1a
    e "Well, alright then! I guess I can tell you the fabulous story of how I came to grace this camp with my presence!"
    e "When I first started, I was in the same group of campers as Taiga and Lee, so like, obviously we had to stick together. Hashtag besties."

    show eduard confident2 at p7_2d
    voice audio.eduard_v_boastful1
    e "My entrance into camp was so fabulous! As I walked through the arch, everyone was like, in awe with my OOTD!"

    show yoichi2 angry5 at p7_7d
    voice audio.yoichi_v_doubt1
    yi "What the hell is an OOTD? "

    show eduard annoyed1 at p7_2d
    voice audio.eduard_v_response1
    e "Eew~! You people really don’t have any fashion sense at all! It means 'Outfit Of The Day,' doofus!"
    e "As I was saying! I pulled off my best look that day for my grand entrance! I even posted it on Instaglam!~ It got over 5 million likes!"

    show eduard laugh6 at p7_2d
    voice audio.eduard_v_laugh2
    e "I was beautiful! I was perfect! I looked like Lindsey Evangelista! I was a model!"

    show eduard playful5 at p7_2d

    e "And the paparazzi couldn’t stop taking pictures of me, since I was like, the most elegant being they had ever seen! They were all like: “Eduard Fitzpatrick, your smile is beautiful~”"

    show keitaro serious1 at p7_4d
    show hiro serious1 at p7_3d
    show natsumi serious1 at p7_6d
    all "..."

    show lee talking3 at p7_1d
    voice audio.lee_v_eduard13
    l "Eduard… that story is absolutely fabricated. You tripped into a mud puddle when you first entered the camp."
    l "In addition, it does not have any relevance to their current inquiry."

    show eduard angry6 at p7_2d
    voice audio.eduard_v_annoyed5b
    e "Ughhhh Leeeee! Puhhhlease! I was trying to have a moment here!"
    e "Besides, that’s like, how I choose to remember it after all."

    show lee talking2 at p7_1d
    voice audio.lee_v_sigh2
    l "Just explain the factual occurrences please."

    show eduard sigh1 at p7_2d
    voice audio.eduard_v_agree3a
    e "Fiiiiiiiiine…. But it’s like, not so fabulous at all. It’s actually like, a total let down."
    e "At first, everything was alright, but then like, I tried to make some new friends. Like any new camper would normally do!"

    show eduard sad2 at p7_2d
    voice audio.eduard_v_thinking2b
    e "So one time at lunch, I tried to sit with a group, but like, as I sat down they totally got up and left!"
    e "I thought they had maybe just finished eating, and didn’t think about it too much! But then while I was eating, someone threw yogurt in my hair!"

    show eduard sad4 at p7_2d
    voice audio.eduard_v_omg1
    e "They started calling me names like ‘McSissyPants’ and ‘PansyNancy’. I didn’t even know them! And more importantly, they didn’t even know me!"

    hide keitaro_camp
    hide keitaro serious1
    show keitaro2_camp at p7_4d
    show keitaro2 worry1 at p7_4d
    voice audio.keitaro_v_sympathy3
    k "That… sounds horrible…"

    show eduard sigh2 at p7_2d
    voice audio.eduard_v_sigh2
    e "*sigh* I know, right? How could they be so rude, to someone so fab-"

    show lee angry2 at p7_1d

    l "Ed! Please proceed to the point already!"

    show eduard angry4 at p7_2d
    voice audio.eduard_v_annoyed6a
    e "I am! I am! Sheesh! So yeah, one time the scoutmasters made us do an activity."
    e "It was a physical activity, and you know me, I’m really not that sporty… So I was at the bottom of the list."

    show eduard angry5 at p7_2d
    voice audio.eduard_v_hashtag1c
    e "Nobody wanted me on their team just because I couldn’t throw a stupid ball into a basket!"
    e "The campers started mocking me, saying stuff like, \"Go back to playing with your Varvie dolls,\" which really hurt my feelings!"

    show eduard sad2 at p7_2d
    voice audio.eduard_v_sad1
    e "Not that I hate playing with those, but they make it sound like it’s the wrong thing to like!"
    e "I thought it couldn’t get any worse, but then some of the boys dragged me into a hidden corner and started beating me up while calling me names! "

    show hiro talking1 at p7_3d
    voice audio.hiro_v_panic3
    hi "That really happened?! Why didn’t a scoutmaster stop them?"

    show eduard talking2 at p7_2d
    voice audio.eduard_v_conjunction1a
    e "There wasn’t anyone there at the time… And they said they’d make it worse if I called for help…"
    e "I was about to start crying when a miracle happened! My knight in shining armor, my hero – Taiga – arrived!"

    show eduard confident2 at p7_2d
    voice audio.eduard_v_agree2a
    e "He came in and beat the snot out of those bullies like it was nothing!"
    e "And I’ll never forget the words that he said: “How dare you bully someone just because of who they are?!”"

    show hunter2 talking3 at p7_5d
    voice audio.hunter_v_suspicious2
    hu "That doesn’t exactly sound like the Taiga we know…"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p7_3d
    show hiro2 confused1 at p7_3d
    hide eduard_camp
    hide eduard confident2
    show eduard_camp at p7_2d
    show eduard confident2 at p7_2d

    hi "Yeah… What the heck happened to him?!"

    show eduard confident1 at p7_2d
    voice audio.eduard_v_conjunction3b
    e "Actually… When Taiga joined, he wasn’t anything like he is now…"
    e "He was kind of like you, Keitaro."

    show keitaro2 confused3 at p7_4d
    voice audio.keitaro_v_surprised7
    k "Eh? He was like me…? What do you mean?"

    show eduard talking1 at p7_2d

    e "Well, he was just really friendly and kind… Even cheerful most of the time!"
    e "I thought Natsumi and Yoichi would have told you this! They used to be roommates, after all!"

    hide natsumi_camp
    hide natsumi serious1
    show natsumi2_camp at p7_6d
    show natsumi2 thinking1 at p7_6d
    voice audio.natsumi_v_thinking1
    n "We did tell them what we knew about Taiga… But to be honest, I didn’t get to know Taiga well enough to understand why he’d end up doing these things…"

    show natsumi2 talking2 at p7_6d
    n "Over the last few years, I’ve only been focusing on helping the scoutmasters however I could. I didn’t really make friends with the other campers till this year."

    show yoichi2 talking3 at p7_7d
    voice audio.yoichi_v_agree9a1
    yi "Yeah. It was pretty much like that for me too… except for the helping part."
    yi "It was only when Frogboy joined the camp that I started really getting to know people around me."

    show eduard relief3 at p7_2d
    voice audio.eduard_v_conjunction1c
    e "Well, you guys obviously missed out on a lot about Taiga. After he defended me from those bullies, Taiga became my hero."
    e "But that made him some enemies too… Which led to that dreadful event last year…"

    show keitaro2 sad2 at p7_4d
    voice audio.keitaro_v_well1
    k "Well… I’ve heard the story from Natsumi and Yoichi... "
    k "I remember Natsumi told us that Taiga was exposed as a cheater during last year’s event which ended up in a serious fistfight… "

    show natsumi2 confused2 at p7_6d
    voice audio.natsumi_v_confused2b
    n "I still don’t understand what Taiga’s motives were for doing that… It doesn’t make sense that he’d go that far just for our team to win that prize…"

    show yoichi2 talking1 at p7_7d
    voice audio.yoichi_v_thinking3
    yi "It makes sense now that Taiga had made some enemies even before that event."

    show keitaro2 confused1 at p7_4d
    k "I really want to know what happened from Taiga’s point of view."

    show keitaro2 thinking3 at p7_4d
    voice audio.keitaro_v_thinking2
    k "It’s not fair to just listen to what one side has to say."

    show eduard talking3 at p7_2d
    voice audio.eduard_v_conjunction1a
    e "Lee and I promised Taiga that we wouldn’t let anyone know about it…but I think it would help him if you guys did."
    e "He just wants to be understood and accepted after all…"

    show hiro2 confused2 at p7_3d
    voice audio.hiro_v_thinking3a
    hi "Is there something we still don’t know about Taiga?"

    show eduard talking2 at p7_2d
    voice audio.eduard_v_conjunction3a
    e "Well… Taiga was really just a victim. At least if we’re talking about what happened last year."

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p7_6d
    show natsumi confused3 at p7_6d
    voice audio.natsumi_v_confused1b
    n "How is that so...? All of the campers were convinced of Taiga’s mishaps back then…"

    show lee thinking2 at p7_1d
    voice audio.lee_v_conjunction2a
    l "Well… if you think about it, why did Scoutmaster Yoshi not take direct action to rebuke Taiga last year if he really was responsible for that scandal?"

    hide natsumi_camp
    hide natsumi confused3
    show natsumi2_camp at p7_6d
    show natsumi2 talking4 at p7_6d
    voice audio.natsumi_v_thinking1
    n "Now that you mention it… If Taiga really was the one making trouble in the camp, Scoutmaster Yoshi would’ve done something about him…"

    show eduard compassion2 at p7_2d
    voice audio.eduard_v_conjunction2c
    e "As I’ve said before, Taiga had made some enemies while defending Lee and I from our bullies…"
    e "And that brings us to the time of the first sports competition. Remember how the five of us were in a group, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at p7_6d
    show natsumi talking4 at p7_6d
    voice audio.natsumi_v_agree3a
    n "Yeah. We were teammates with Taiga, Yoichi, and Lee. Taiga wanted our team to win so much, but then we didn’t even get to compete because we won by default..."

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p7_7d
    show yoichi playful3 at p7_7d
    voice audio.yoichi_v_hah1
    yi "Heh. Then it turned out that the guy actually threatened and even beat up one of the members of the team we were up against. "

    show lee tired2 at p7_1d
    voice audio.lee_v_disagree3b
    l "That’s where everyone was wrong…"
    l "While it’s correct that Taiga did want to win the prize, he did not perpetrate the crimes he was accused of."

    show natsumi confused4 at p7_6d
    voice audio.natsumi_v_doubt1
    n "R-Really? But everyone was so sure it was Taiga…"

    show eduard angry3 at p7_2d
    voice audio.eduard_v_annoyed5a
    e "That’s just it! They were so mean! They convinced everyone that it was Taiga, when he didn’t do anything wrong!"
    e "Those jerks even beat up their own teammate, and made it look like Taiga was the one who did it by forcing that poor guy to lie!"

    show hiro2 confused1 at p7_3d
    voice audio.hiro_v_doubt4
    hi "Are you sure it really wasn’t Taiga? It seems like something he would do…"

    show eduard annoyed3 at p7_2d
    voice audio.eduard_v_annoyed5a
    e "Ugh, no way! He would never hurt someone who didn’t deserve it! Back then, at least he wouldn’t…"

    show lee angry2 at p7_1d
    voice audio.lee_v_conjunction1b
    l "Anyways! To continue our story, everyone assumed that Taiga had cheated to win, and his enemies used that as yet another excuse to physically assault Taiga."
    l "We tried to defend Taiga back then, but unfortunately, they overpowered us with their brute strength."

    hide hunter2_camp
    hide hunter2 talking3
    show hunter_camp at p7_5d
    show hunter surprised2 at p7_5d
    voice audio.hunter_v_question3b1
    hu "They attacked you both too?! That’s awful..!"

    show eduard sigh2 at p7_2d
    voice audio.eduard_v_agree6a
    e "I know, right?! And then Taiga - bless him - tried to fight back, but that just made it worse. He accidentally really hurt one of those jerks!"

    show eduard angry2 at p7_2d
    e "They deserved it, but it was too late for Taiga at that point. Sir Goro was there and, oh my god did he start flipping out!"

    show yoichi confused1 at p7_7d
    voice audio.yoichi_v_agree9c
    yi "Oh, yeah… I kinda remember the old man raging and yelling that day. It was way worse than he was at the beach, too."

    show lee talking3 at p7_1d
    voice audio.lee_v_agree1c
    l "Indeed. And to make matters worse, Sir Goro was hosting some visitors from the surrounding city, who were quick to spread the incident throughout the town."

    show eduard annoyed2 at p7_2d
    voice audio.eduard_v_sad3
    e "Before we knew it, people were leaving the camp left and right…"

    show eduard angry4 at p7_2d
    e "And then it seemed like the ones who were left blamed every bad thing that happened on Taiga! Like he was the one who messed everything up!"

    show lee sigh2 at p7_1d
    voice audio.lee_v_sigh2
    l "We would constantly discover Taiga bandaged up and beaten, his body covered in marks and wounds.... "

    show lee sad3 at p7_1d
    l "We were certain that those bullies were assaulting him clandestinely, but he refused to allow us to inform the scoutmasters..."

    hide hunter_camp
    hide hunter surprised2
    show hunter2_camp at p7_5d
    show hunter2 sad6 at p7_5d
    voice audio.hunter_v_sad3
    hu "Poor Taiga… I had no idea that had all happened…"

    show keitaro2 thinking2 at p7_4d
    voice audio.keitaro_v_sympathy2
    k "Did nobody do anything to help him…?"

    show lee tired4 at p7_1d
    voice audio.lee_v_sad3a1
    l "Unfortunately, these antagonists were quite clever. They were rarely present at the same time as the scoutmasters, and therefore were never caught."
    l "One time, finally, when we were attacked alongside Taiga, Scoutmaster Yoshinori was able to finally witness the assault."

    show lee talking3 at p7_1d
    voice audio.lee_v_thinking2
    l "He immediately evicted the perpetrators, and apologized to Taiga for believing him to have committed the prior crimes."

    hide hunter2_camp
    hide hunter2 sad6
    show hunter_camp at p7_5d
    show hunter surprised3 at p7_5d
    voice audio.hunter_v_surprised1
    hu "So that’s why Scoutmaster Yoshi is so lenient with Taiga… He knew the truth?"

    show eduard talking2 at p7_2d
    voice audio.eduard_v_agree2b
    e "Yeah! We were there when he encouraged Taiga to get up and move past his bullies. Scoutmaster Yoshi saw that Taiga sincerely wanted to be a better person…"

    show lee talking1 at p7_1d
    voice audio.lee_v_conjunction2c
    l "It seemed that Scoutmaster Yoshinori would not allow Taiga to continue staying in the camp and even forbade him from joining again at first."
    l "I suppose it was for his own good and in order to spare him from the threat of the aggressors."

    show eduard sigh1 at p7_2d
    voice audio.eduard_v_agree5b
    e "But Taiga begged Scoutmaster Yoshi for one more chance, begging to let him enlist again for the next summer…"

    show lee compassion1 at p7_1d
    voice audio.lee_v_compassion2b
    l "We promised to come with him and help however we could…"

    show eduard sigh2 at p7_2d
    voice audio.eduard_v_sigh2
    e "I thought this year would be different, and Taiga would get a fresh start, but things turned out so differently… "
    e "Taiga’s behavior started to change, and he became who he is now…"
    e "And now, seeing Taiga like this… We can't help but worry about him…"

    show eduard worry1 at p7_2d
    voice audio.eduard_v_scared5
    e "I’m afraid that now that he’s pushed even Lee and I away, he might do something stupid to hurt himself..!"
    e "No matter what we say, he just won’t listen to us."

    show eduard sad2 at p7_2d
    voice audio.eduard_v_request1a
    e "I know it's selfish to ask you for help, especially after all the harm Taiga has caused you and your friends... But we don't know who else to turn to…"
    e "We’re hoping that you can talk some sense into Taiga… "

    show lee sad2 at p7_1d
    voice audio.lee_v_thinking3a1
    l "We genuinely just want to get along with everyone else too… We’re tired of going along with Taiga’s whims. We don’t want him to destroy himself and let everyone hate him like this…"

    show eduard thinking1 at p7_2d
    voice audio.eduard_v_thinking2a
    e "He’s our dear friend, and I’m sure all of you can understand how it feels to see a friend struggling this hard…"

    show keitaro2 sad2 at p7_4d
    voice audio.keitaro_v_compassion7
    k "I understand... But as much as I want to help Taiga, I’m not sure if there’s anything I can do…"
    k "He hates me so much… I’m afraid he won’t listen, or worse, he’ll try and do something to hurt me too…"

    show eduard sigh1 at p7_2d
    voice audio.eduard_v_agree1d
    e "I can totally get that… After all the things he did and said to you, it’s only natural you’d feel that way after all…"

    show lee talking1 at p7_1d
    voice audio.lee_v_but1a2
    l "But when we were informed that Taiga’s expulsion was lifted due to your request, we knew you sought to aid Taiga as much as we do!"

    show keitaro2 thinking1 at p7_4d
    voice audio.keitaro_v_thinking4b
    k "If somebody had tried to understand Taiga after last year’s incident, he wouldn’t be the way he is now…"
    k "I think Taiga enrolled at Camp Buddy again for a reason… Maybe he wanted to redeem himself and hoped everyone would accept him… But he just doesn’t know how to make it happen…"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p7_4d
    show keitaro talking2 at p7_4d
    voice audio.keitaro_v_confident1
    k "But I can promise you that I will try to talk to him about all of this."

    show eduard compassion2 at p7_2d
    voice audio.eduard_v_gratitude4b
    e "T-Thank you, Keitaro! That means a lot to us...!"

    show lee shy2 at p7_1d
    voice audio.lee_v_apology3
    l "We were wrong from the start to have judged you so negatively!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p7_3d
    show hiro talking1 at p7_3d
    voice audio.hiro_v_conjunction2a
    hi "Keitaro isn’t in a position to help Taiga yet! He’s still recovering from his sickness!"

    show eduard relief4 at p7_2d
    voice audio.eduard_v_agree4b
    e "T-That’s okay. We can wait...! For now, we’ll be patient and let Taiga have time to think about what he’s done too..!"

    show keitaro compassion1 at p7_4d
    voice audio.keitaro_v_dontworry1
    k "I’m sure he’ll realize one day that all of us still care for him, despite everything he’s done!"

    show eduard compassion4 at p7_2d
    voice audio.eduard_v_celebrate6b
    e "How I wish that would happen!"

    show lee talking1 at p7_1d
    voice audio.lee_v_gratitude2
    l "Thank you for hearing our concerns, Keitaro. We'll vacate the premises so that you can revitalize yourself. We apologize for imposing on you!"

    show keitaro compassion3 at p7_4d
    voice audio.keitaro_v_compassion9
    k "It’s alright, Eduard, Lee. I’m glad that you both trusted us with this."

    show eduard compassion4 at p7_2d
    voice audio.eduard_v_gratitude4b
    e "Thank you again, Keitaro! Get well soon!"

    hide lee_camp
    hide lee talking1
    hide eduard_camp
    hide eduard compassion4
    with dissolve

    show hiro_camp at p5_1
    show hiro talking1 at p5_1
    show keitaro_camp at p5_2
    show keitaro compassion3 at p5_2
    show hunter_camp at p5_3
    show hunter surprised3 at p5_3
    show natsumi_camp at p5_4
    show natsumi confused4 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    with move


    hu "I can’t believe that just happened…"

    hide natsumi_camp
    hide natsumi confused4
    show natsumi2_camp at p5_4
    show natsumi2 surprised2 at p5_4
    voice audio.natsumi_v_agree8d
    n "Yeah...! To think that Eduard and Lee would approach us for help!"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_5
    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_insult4
    yi "Idiots. Why did they just realize all of this now when everything’s already messed up?"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_1
    show hiro2 awkward1 at p5_1
    voice audio.hiro_v_conjunction2a
    hi "I guess some things really are meant to happen before you realize what should be done, huh?"

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_question1d1
    yi "Whaaaaaat?! That mushy tone doesn’t fit you, Torch-head!"

    hide hiro2_camp
    hide hiro2 awkward1
    show hiro_camp at p5_1
    show hiro angry1 at p5_1
    voice audio.hiro_v_hey2
    hi "Hey! I’m not trying to be mushy or anything! All I’m saying is that this is what probably needed to happen for them to see that Keitaro really is the good guy here!"

    hide hunter_camp
    hide hunter surprised3
    show hunter2_camp at p5_3
    show hunter2 thinking2 at p5_3
    voice audio.hunter_v_suspicious3
    hu "But that still doesn’t change the fact that Taiga has caused so many problems for all of us; especially for you two."

    hide natsumi2_camp
    hide natsumi2 surprised2
    show natsumi_camp at p5_4
    show natsumi sad2 at p5_4
    voice audio.natsumi_v_compassion7a
    n "That’s over now, Hunter. No one is going to be kicked out of the camp! Besides, isn’t this what Keitaro wanted for all of us?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree3
    k "You’re right, Natsumi! We’re finally starting to really get along with everyone! All that’s left is Taiga!"

    show keitaro smile1 at p5_2
    k "I’ll do whatever I can to make things work so we can all have fun together for the rest of the summer!"

    show hiro angry1 at p5_1
    voice audio.hiro_v_keitaro12
    hi "Hey, Keitaro! You shouldn’t be thinking about this right now, you really need to get some rest! You might start feeling sick from all this stress again!"

    show keitaro panic2 at p5_2
    voice audio.keitaro_v_aah2
    k "A-Ah...! You’re right. I really want to recover from this fever! I feel guilty, having to be in bed all day long…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)
    $ time_transition_day_to_sunset()

    scene bg_office_sunset with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu

    show goro_camp at center
    show goro talking1 at center
    play sound doorknock
    $ renpy.pause (1.0, hard=True)
    voice audio.goro_v_comein1
    g "Come in."

    show goro_camp at right2
    show goro talking1 at right2
    with move

    show yoshinori_camp at left2
    show yoshinori talking1 at left2
    with dissolve

    voice audio.yoshinori_v_goro4
    yo "Excuse me, sir? Yuri told me to report to your office. "

    show goro talking2 at right2
    voice audio.goro_v_agree6
    g "Yes, I want to conduct a meeting with you all. Where are the others?"

    show yoshinori talking3 at left2
    voice audio.yoshinori_v_conjunction4a
    yo "They said that they'll catch up soon, sir. Yuri needed Aiden’s help with one of her collections."

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, is the meeting about the camp’s current bills? If so, I have them here. They just came in the mail today."

    show goro sigh2 at right2
    voice audio.goro_v_sigh3
    g "Great, another problem to deal with…"
    g "Let’s just wait for the other scoutmasters before we start the meeting."

    show yoshinori thinking1 at left2
    voice audio.yoshinori_v_goro1
    yo "Sir… I don’t mean to intrude but… is there something wrong? You seem like you’re upset. "
    yo "Are you still worried about what happened the past few days?"

    show goro talking7 at right2
    voice audio.goro_v_disagree2c
    g "No, this is about a separate matter."
    g "I’m just concerned with the state of the camp right now. If we don’t get more campers for the next summer season, this place is going to close."

    show yoshinori surprised1 at left2
    voice audio.yoshinori_v_surprised1b
    yo "Next summer season?! Does that mean-"

    show goro talking8 at right2
    voice audio.goro_v_agree6
    g "Yes, Yoshinori. I’ve decided to continue Camp Buddy for the foreseeable future. Therefore, this year will not be the last batch."

    hide yoshinori_camp
    hide yoshinori surprised1
    show yoshinori2_camp at left2
    show yoshinori2 excited1 at left2
    voice audio.yoshinori_v_goro9c2
    yo "S-Sir Goro!!!"

    show yoshinori2_camp at center
    show yoshinori2 smile1 at center
    with move
    yo "*hugs Goro tight*"

    hide goro_camp
    hide goro talking8
    show goro2_camp at right2
    show goro2 annoyed3 at right2
    voice audio.goro_v_calling4
    g "H-Hey…"

    hide yoshinori2_camp
    hide yoshinori2 smile1
    show yoshinori_camp at center
    show yoshinori compassion3 at center
    voice audio.yoshinori_v_gratitude3d
    yo "You don’t know how happy I am…!"

    show yuri_camp at p5_1
    show yuri normal1 at p5_1
    show aiden2_camp at p5_2
    show aiden2 normal1 at p5_2
    with dissolve

    voice audio.aiden_v_goro9
    a "Hey Gramps! We’re here for the meeti- "

    show aiden2 surprised2 at p5_2
    show yuri surprised1 at p5_1
    voice audio.aiden_v_woah1
    a "WHOA!" with vpunch

    voice audio.yuri_v_surprised1b
    yu "Oh my! Are we interrupting something?"

    show yoshinori surprised4 at center

    yo "Yuri! Aiden...!"

    show yoshinori_camp at left3
    show yoshinori surprised4 at left3
    with move

    hide yoshinori_camp
    hide yoshinori surprised4
    show yoshinori2_camp at left3
    show yoshinori2 excited1 at left3
    voice audio.yoshinori_v_excited2
    yo "You guys aren’t gonna believe this! Sir Goro said he’ll keep the camp open for as long as he can!"

    show yuri grin1 at p5_1
    voice audio.yuri_v_giggle2
    yu "So you told him already, huh Dad?"

    show yuri_camp at p4_1
    show yuri grin1 at p4_1
    show aiden2_camp at p4_2
    show aiden2 surprised2 at p4_2
    show yoshinori2_camp at p4_3
    show yoshinori2 excited1 at p4_3
    show goro2_camp at p4_4
    show goro2 annoyed3 at p4_4
    with move

    voice audio.yoshinori_v_yuri2
    yo "Yuri? You knew about this?"

    show yuri smile2 at p4_1
    voice audio.yuri_v_agree1a
    yu "Yes. Dad and I talked about it last night."

    hide yoshinori2_camp
    hide yoshinori2 excited1
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "What happened, sir? What made you change your mind?"

    show goro2 talking9 at p4_4
    voice audio.goro_v_conjunction4a
    g "I believe you can answer that yourself, Yoshinori."
    g "Your performance as a scoutmaster these past few weeks has been nothing less than exceptional. You have more than redeemed yourself."

    hide goro2_camp
    hide goro2 talking9
    show goro_camp at p4_4
    show goro talking3 at p4_4
    voice audio.goro_v_compliment4
    g "Not only have you actively guided the scouts and taught them valuable lessons of companionship, but you’ve also had the courage to stand up to me and prove just how deserving you are of your position."
    g "You’ve truly carried on the legacy, and I’m depending on you to pass it on for many generations to come."

    show yoshinori compassion1 at p4_3
    voice audio.yoshinori_v_goro9b
    yo "Sir Goro…"
    yo "*bows down*"

    hide yoshinori_camp
    hide yoshinori compassion1
    show yoshinori2_camp at p4_3
    show yoshinori2 compassion2 at p4_3
    voice audio.yoshinori_v_gratitude3d
    yo "Thank you so much!!!"

    hide aiden2_camp
    hide aiden2 surprised2
    show aiden_camp at p4_2
    show aiden laugh1 at p4_2
    voice audio.aiden_v_celebrate3a
    a "Congrats, Yoshi! Looks like all your hardwork finally paid off, huh?"

    hide yoshinori2_camp
    hide yoshinori2 compassion2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_gratitude2
    yo "It’s all thanks to you and Yuri too! It wouldn’t have been possible without your help!"

    show yuri compassion3 at p4_1
    voice audio.yuri_v_sad2c
    yu "Aww~ Don’t mention it, Yoshi. You know we’re always here for you~"

    hide goro_camp
    hide goro talking3
    show goro2_camp at p4_4
    show goro2 angry7 at p4_4
    voice audio.goro_v_ignored1
    g "Ehem…"

    hide aiden_camp
    hide aiden laugh1
    show aiden2_camp at p4_2
    show aiden2 talking1 at p4_2
    voice audio.aiden_v_goro15
    a "Sup, Gramps? Wanna join the group hug?"

    hide goro2_camp
    hide goro2 angry7
    show goro_camp at p4_4
    show goro talking2 at p4_4
    voice audio.goro_v_conjunction1b
    g "I’ve gathered you all here for more than just this good news."
    g "There’s something Yuri and I have not told you yet."

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_4
    show goro2 talking7 at p4_4
    voice audio.goro_v_conjunction1a
    g "After some consideration, I’ve decided to be upfront with you all. So listen up."
    g "This camp is in a dire financial situation. The fact of the matter is that we have lost too many scouts and our reputation has plummeted too far down for us to reasonably expect to get more."

    show yoshinori confused4 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "Is this because of the incident last year...?"

    hide goro2_camp
    hide goro2 talking7
    show goro_camp at p4_4
    show goro sigh2 at p4_4
    voice audio.goro_v_sigh3
    g "Believe it or not, that only played a small part in the current situation."
    g "As you may know, we have at least three branches of Camp Buddy including this one, with the other two managed by me and my business partners."

    hide goro_camp
    hide goro sigh2
    show goro2_camp at p4_4
    show goro2 talking4 at p4_4
    voice audio.goro_v_conjunction2a
    g "But those two other branches did not open for this year’s summer season."
    g "Our stockholders and sponsors have decided to end the contract, and any possibility of renewal."

    show yoshinori surprised3 at p4_3
    voice audio.yoshinori_v_confused1
    yo "W-What happened, sir?! I thought the other branches had been doing well all these years?!"

    show yuri talking2 at p4_1
    voice audio.yuri_v_conjunction5b
    yu "That’s not true, Yoshi… It’s the reason why Dad let me help you out here in the first place. It’s because the other branches have already closed down, including the one I used to work in."

    show aiden2 surprised2 at p4_2
    voice audio.aiden_v_surprised1b
    a "What? And all this time it sounded like this place was the worst-performing one… Just what the heck happened?!"

    hide goro2_camp
    hide goro2 talking4
    show goro_camp at p4_4
    show goro sigh1 at p4_4
    voice audio.goro_v_sigh3
    g "As shameful as it is to admit, it is due to my own mismanagement. I was not able to oversee these camps properly."
    g "It seems that my business partners did not share the same vision I had for Camp Buddy. And another part of the problem is that I wasn’t as enthusiastic as I used to be."

    show goro talking1 at p4_4
    voice audio.goro_v_thinking2b
    g "The lack of passion from the leaders and scoutmasters affected the camps' performances, delivering an underwhelming experience for the campers."
    g "And this chain of negligence continued until our campers lost their interest, resulting in fewer and fewer recruits as the years went by."

    show goro talking1 at p4_4
    voice audio.goro_v_conjunction3d
    g "Last year was the last batch for the two other branches. Continuing to host those camps was no longer feasible."
    g "The main reason we had so many visitors last year at the event that you organized was because I was trying to convince our sponsors to help us continue our cause."

    show yoshinori sad2 at p4_3
    voice audio.yoshinori_v_conjunction6a
    yo "I failed at that moment and disappointed everyone…"

    hide goro_camp
    hide goro talking1
    show goro2_camp at p4_4
    show goro2 talking8 at p4_4
    voice audio.goro_v_yoshinori5
    g "We’ve already talked about this, Yoshinori. You did the best you could, even without my guidance!"
    g "What happened last year is not just your shortcoming. It’s mine as well. All of us are responsible for it."

    show yuri sad2 at p4_1
    voice audio.yuri_v_agree2a
    yu "That’s true… When Dad told me he was about to close down this branch as well, I just couldn’t let it end like that..!"
    yu "I knew I had to convince him not to give up on this dream."

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at p4_3
    show yoshinori2 talking2 at p4_3
    voice audio.yoshinori_v_sir1a1
    yo "Camp Buddy isn’t just your own dream anymore, sir! It’s ours too!"

    hide aiden2_camp
    hide aiden2 surprised2
    show aiden_camp at p4_2
    show aiden talking1 at p4_2
    voice audio.aiden_v_agree5d
    a "Right! And this place isn’t just our dream… It’s our home too!"

    voice audio.yoshinori_v_agree1b
    yo "We’re a family here… Nothing can take away our home from us!"

    hide goro2_camp
    hide goro2 talking8
    show goro_camp at p4_4
    show goro normal1 at p4_4
    g "..."

    hide goro_camp
    hide goro normal1
    show goro2_camp at p4_4
    show goro2 relief2 at p4_4
    voice audio.goro_v_impressed1b
    g "I have no words to describe how proud I am of all of you."

    show yuri compassion2 at p4_1
    voice audio.yuri_v_goro4b
    yu "Dad…"

    show goro2 talking2 at p4_4
    voice audio.goro_v_agree3b
    g "Alright! Listen up!"
    g "I’ve already made up my mind to continue Camp Buddy, and I’ve gathered you here for that reason!"

    show goro2 confident2 at p4_4
    voice audio.goro_v_expectation3
    g "We’re going to do whatever it takes to keep our home and make this family as big as we can!"
    g "We’ll have a comprehensive meeting first thing in the morning! I need all of you to have a clear mindset to come up with fresh ideas and a solid plan to achieve our goal! "

    show goro2 talking2 at p4_4
    voice audio.goro_v_question4
    g "Is that clear, my scoutmasters?!"

    show yoshinori2 talking2 at p4_3
    show yuri talking4 at p4_1
    show aiden talking2 at p4_2
    all "Yes, sir!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music time_to_get_some_rest loop

    show keitaro_sleep at center
    show keitaro normal1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"
    k "{i}(It looks like we slept until the sun went down…){/i}"
    k "{i}(I’ve spent my whole day eating and sleeping…){/i}"
    k "{i}(Oh, it looks like Hiro fell asleep too…){/i}"
    k "{i}(I’m so glad we’re not fighting anymore… I was so worried about him…){/i}"
    k "{i}(Oh! Natsumi and Hunter are sleeping together too! I swear I saw Natsumi cuddling with Yoichi too before I shut my eyes…){/i}"
    k "{i}(Hmm... It looks like I don’t have a fever anymore either!){/i}"
    k "{i}(Maybe I shouldn’t let these last few hours of the day go to waste!){/i}"
    k "{i}(What should I do…?){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(What should I do…?){fast}{/i}"
        "Go back to sleep.":
            $ working = True
            $ score_hiro += 1
            show keitaro compassion2 at center
            voice audio.keitaro_v_aww2
            k "Aww~ Hiro just looks too comfortable next to me…"
            k "I guess having a lazy day every now and then isn’t so bad."

            hide keitaro_sleep
            hide keitaro compassion2
            show keitaro2_sleep at center
            show keitaro2 normal1 at center
            voice audio.keitaro_v_thinking3
            k "I should just stay with him and let him rest~"

            $ renpy.pause (1.0, hard=True)
            show keitaro2_sleep at right2
            show keitaro2 normal1 at right2
            with move

            show hiro2_sleep at left2
            show hiro2 tired1 at left2
            voice audio.hiro_v_yawn1d
            hi "*yawn* Mnnnn…."

            hide keitaro2_sleep
            hide keitaro2 normal1
            show keitaro_sleep at right2
            show keitaro laugh2 at right2
            voice audio.keitaro_v_laugh6
            k "Hehe! Hello there, sleepyhead!"

            show hiro2 confused2 at left2
            voice audio.hiro_v_keitaro7
            hi "Keitaro…? You’re still here with me?"

            show keitaro talking2 at right2
            voice audio.keitaro_v_agree4b
            k "Of course, Hiro! You know I wouldn’t leave without you!"

            show hiro2 compassion1 at left2
            voice audio.hiro_v_sad3
            hi "Aww, Keitaro… You’re so sweet."

            show keitaro laugh2 at right2
            voice audio.keitaro_v_laugh4
            k "And guess what, Hiro? I’m fully recovered now! Thank you so much for taking care of me!"

            hide hiro2_sleep
            hide hiro2 compassion1
            show hiro_sleep at left2
            show hiro smile2 at left2
            voice audio.hiro_v_celebrate1
            hi "Ah, I’m so glad to hear that~!"

            show hiro talking2 at left2
            voice audio.hiro_v_relief2
            hi "I knew you’d start feeling better with my help!"
            hi "I slept so well with you beside me too!"

            show hiro laugh2 at left2
            voice audio.hiro_v_laugh2
            hi "I didn’t have any nightmares even with a full tummy cause we’re together."
            hi "Yep! I actually had some dreams about you!"

            hide keitaro_sleep
            hide keitaro laugh2
            show keitaro2_sleep at right2
            show keitaro2 confused3 at right2
            voice audio.keitaro_v_doubt1
            k "Eh, really?! What kind of dreams?"

            hide hiro_sleep
            hide hiro laugh2
            show hiro2_sleep at left2
            show hiro2 talking1 at left2
            voice audio.hiro_v_conjunction2c
            hi "It was a dream with you, me and my mom."
            hi "She wasn’t sick anymore, and we were all together having fun…"

            hide hiro2_sleep
            hide hiro2 talking1
            show hiro_sleep at left2
            show hiro laugh1 at left2
            voice audio.hiro_v_laugh2
            hi "You and I were helping her bake a cake in the kitchen, and it smelled so good."
            hi "I was so happy to be with both of you."

            hide keitaro2_sleep
            hide keitaro2 confused3
            show keitaro_sleep at right2
            show keitaro sad4 at right2
            voice audio.keitaro_v_aww2
            k "Awww, Hiro… You must really miss your mom already."

            hide hiro_sleep
            hide hiro laugh1
            show hiro2_sleep at left2
            show hiro2 awkward1 at left2
            voice audio.hiro_v_thinking3a
            hi "I do… I really wanna see her again soon… But I also wanna stay here in camp with you!"
            hi "If I could have both of you around all the time, I wouldn’t need anyone else!"

            hide keitaro_sleep
            hide keitaro sad4
            show keitaro2_sleep at right2
            show keitaro2 talking2 at right2
            voice audio.keitaro_v_well1
            k "Well, don’t forget, Hiro. I promised you I’d come and visit your mom with you after Camp Buddy!"
            k "I won’t break that promise, no matter what!"

            show hiro2 talking1 at left2
            voice audio.hiro_v_gratitude2
            hi "Thank you, Keitaro… You’re the best. I know my mom would love to see you again."
            hi "I wonder what she’s doing right now…"

            show hiro2 sigh1 at left2
            voice audio.hiro_v_sigh1
            hi "I really hope she hasn’t gotten any worse since I last talked to her…"

            hide keitaro2_sleep
            hide keitaro2 talking2
            show keitaro_sleep at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_dontworry2
            k "D-Don’t worry, Hiro! I’m sure she’s doing fine!"

            show keitaro talking1 at right2
            voice audio.keitaro_v_cheerup1
            k "You should cheer up! I’m sure your mom wouldn’t want to see you looking sad, thinking about her!"

            hide hiro2_sleep
            hide hiro2 sigh1
            show hiro_sleep at left2
            show hiro talking2 at left2
            voice audio.hiro_v_agree1
            hi "You’re right, Keitaro. Mom just wants me to be as happy as I can with this summer vacation."

            show keitaro talking3 at right2
            voice audio.keitaro_v_well1
            k "Well, whenever I feel sad I always try to fill my mind with things that make me happy!"
            k "And just like that, the sadness goes away!"

            hide hiro_sleep
            hide hiro talking2
            show hiro2_sleep at left2
            show hiro2 confused2 at left2
            voice audio.hiro_v_thinking3a
            hi "Things that make me happy…?"

            show hiro2 talking2 at left2
            voice audio.hiro_v_conjunction2d
            hi "Well, you make me happy…"

            show keitaro compassion1 at right2
            voice audio.keitaro_v_aww2
            k "Aww…. Hiro…"

            hide hiro2_sleep
            hide hiro2 talking2
            show hiro_sleep at left2
            show hiro laugh1 at left2
            voice audio.hiro_v_laugh2
            hi "Hehe, it works! Now that I’m thinking about you, I’m all happy again!"
            hi "Thanks, Keitaro. You really are the best."

            show hiro_sleep at right2
            show hiro kiss1 at right2
            with move

            show hiro_sleep at left2
            show hiro kiss1 at left2
            with move

            hi "*kisses Keitaro on the cheek*"

            show hiro talking2 at left2
            voice audio.hiro_v_conjunction1
            hi "Anyways! I must have really been deep asleep – it looks dark outside!"

            show keitaro confused1 at right2
            voice audio.keitaro_v_agree4b
            k "Yeah, the day is pretty much gone. I doubt there are any activities going on now."

            hide hiro_sleep
            hide hiro talking2
            show hiro2_sleep at left2
            show hiro2 grin3 at left2
            voice audio.hiro_v_compassion2
            hi "That’s alright~ I’m just glad I got to spend my day with you!"

            show keitaro laugh2 at right2
            voice audio.keitaro_v_laugh4
            k "Me too, Hiro! I’m feeling much better!"
            k "Although, I am a little sticky feeling from sweating out that fever… I guess I could use a bath."

            hide hiro2_sleep
            hide hiro2 grin3
            show hiro_sleep at left2
            show hiro excited2 at left2
            voice audio.hiro_v_surprised1a
            hi "Oh, I’ll take one with you!"
            hi "I’ll never pass up an opportunity to see your sexy body!"

            show keitaro annoyed1 at right2
            voice audio.keitaro_v_hiro5
            k "H-Hiro! That’s embarrassing!"

            show hiro playful3 at left2
            voice audio.hiro_v_rush5
            hi "Hehe, come on. I’ll wash your back! We can play in the water just like we used to!"

            show keitaro panic2 at right2
            voice audio.keitaro_v_panic3
            k "Waaah!"

            hide hiro_sleep
            hide hiro playful3
            hide keitaro_sleep
            hide keitaro panic2
            with moveoutright

            scene cg black with fade
            k "{i}Hiro… I’m sorry you’re so worried about your mom.{/i}"
            k "{i}I’m glad I can at least make you happy when you’re not with her.{/i}"
            k "{i}I’ll do my best to keep that bright smile on your face whenever I’m with you!{/i}"
        "Get some fresh air." if sidequest_yuri == False:
            $ working = True
            $ sidequest_yuri = True
            hide keitaro_sleep
            hide keitaro normal1
            show keitaro2_sleep at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_thinking5a
            k "I guess it won’t hurt to get some fresh air…"
            k "I bet the dock looks really nice this time of night!"

            hide keitaro2_sleep
            hide keitaro2 thinking1
            show keitaro_sleep at center
            show keitaro smile2 at center
            voice audio.keitaro_v_laugh2
            k "I’ll go check it out!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_pier_night with fade
            $ location = location_pier
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound night loop
            show keitaro_sleep at center
            show keitaro amazed1 at center
            voice audio.keitaro_v_amazed2
            k "Oh wow, it’s so pretty here at night! The moon and stars are shining off the lake!"

            play sound grassrustle
            voice audio.yuri_v_laugh1c1
            yu "Hehehe….."

            hide keitaro_sleep
            hide keitaro amazed1
            show keitaro2_sleep at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_surprised6
            k "Huh? What was that?"
            k "..."

            show keitaro2 smile1 at center
            voice audio.keitaro_v_thinking5a
            k "I guess it was nothing…"

            play sound grassrustle
            voice audio.yuri_v_laugh2b1
            yu "...Their naked bodies thrust up against each other…"

            hide keitaro2_sleep
            hide keitaro2 smile1
            show keitaro_sleep at center
            show keitaro surprised1 at center
            voice audio.keitaro_v_surprised8
            k "T-There’s gotta be someone there!"

            show yuri2_camp at p8_1
            show yuri2 fangirl4 at p8_1
            with dissolve

            voice audio.yuri_v_kyaa3
            yu "Keitaro moans as he feels Hiro’s warm juices flow inside of him, but Hiro doesn’t slow his pace."

            show keitaro_sleep at left3
            show keitaro panic2 at left3
            with move

            voice audio.keitaro_v_panic1
            k "W-Wha?!"

            show yuri2 fangirl12 at p8_1
            voice audio.yuri_v_relief1a
            yu "Hiro pinches Keitaro’s nipples and licks his neck, having Keitaro shiver with pleasure…"

            show keitaro_sleep at left2
            show keitaro panic2 at left2
            with move

            k "{i}(What is Ms. Yuri saying?!){/i}"

            show yuri2 fangirl11 at p8_1
            voice audio.yuri_v_omg1d
            yu "Keitaro couldn’t stand it anymore, his body arching as he reached his climax!"
            yu "Hiro removed his dick from inside him, and proceeded to coat Keitaro with his hot cum!"

            show yuri2 fangirl10 at p8_1
            voice audio.yuri_v_kyaa2
            yu "Kyaaa~! It’s perfect! Their love is so pure, so innocent, so-"

            show keitaro_sleep at left
            show keitaro panic2 at left
            with move

            hide keitaro_sleep
            hide keitaro panic2
            show keitaro2_sleep at left
            show keitaro2 awkward1 at left
            k "..."

            hide yuri2_camp
            hide yuri2 fangirl10
            show yuri_camp at p8_1
            show yuri surprised2 at p8_1
            voice audio.yuri_v_surprised3c1
            yu "WAAAH! K-K-Keitaro!!! How long have you been there?!" with vpunch

            show yuri_camp at left2
            show yuri surprised2 at left2
            show keitaro2_sleep at right2
            show keitaro2 thinking1 at right2
            with move

            voice audio.keitaro_v_thinking1
            k "I… uh… well…"
            k "W-What are you doing, Ms. Yuri?"

            show yuri wink2 at left2
            voice audio.yuri_v_giggle1
            yu "Isn’t it obvious?! I'm writing some juicy fanfics!"
            yu "When I have spare time, I like to come to Buddy Lake and let my imagination run wild!"

            hide keitaro2_sleep
            hide keitaro2 thinking1
            show keitaro_sleep at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_well2
            k "W-Well, I guess this place is the perfect inspiration for romantic scenes..."

            show yuri fangirl2 at left2
            voice audio.yuri_v_surprised4c1
            yu "What? Romantic? I'm way past that! I'm all about that hardcore smut!"

            hide keitaro_sleep
            hide keitaro talking2
            show keitaro2_sleep at right2
            show keitaro2 awkward2 at right2
            voice audio.keitaro_v_aah2
            k "A-Ahh... Well... That's great, Ms. Yuri... I guess you should continue writing whatever makes you happy..."

            show yuri compassion1 at left2
            voice audio.yuri_v_sad2a
            yu "Aww, you're just the sweetest, aren't you?! I wish everyone was as open-minded as you, Keitaro!"

            show keitaro2 awkward1 at right2
            voice audio.keitaro_v_thinking3
            k "S-Soo... are you writing about us, Ms. Yuri?"

            show yuri talking1 at left2
            voice audio.yuri_v_agree1c
            yu "Of course! I write down anything that happens between my precious campers that inspires me the moment it comes to mind!"
            yu "This is also where Yoshi brings me when I freak out! It calms me down."

            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_thinking5b
            k "Does that mean you write about other campers too…?"

            show yuri talking2 at left2

            yu "Of course! I have pairings for almost every person in camp! "
            yu "Some of them are quite obvious, like Seto and Felix, and Natsumi and Hunter! "

            hide yuri_camp
            hide yuri talking2
            show yuri2_camp at left2
            show yuri2 fangirl2 at left2
            voice audio.yuri_v_giggle1
            yu "But of course there are the oddball pairs as well~ Can’t you just imagine Hunter and Felix getting together?! They’re both so fragile and delicate!"
            yu "Or even Yoichi and Hiro! Not that I’d want him to cheat on you, my OTP, but their wild natures tend to lead to such a rough-and-tumble kind of love-making!!"

            hide keitaro2_sleep
            hide keitaro2 thinking1
            show keitaro_sleep at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_isee1
            k "I-I see…"

            hide yuri2_camp
            hide yuri2 fangirl2
            show yuri_camp at left2
            show yuri confident2 at left2
            voice audio.yuri_v_btw3
            yu "Would you like to see some?! Here’s one called “Sex Contest” that features you and Yoichi! "

            show keitaro panic1 at right2
            voice audio.keitaro_v_question4
            k "M-Me and Yoichi?!"

            hide yuri_camp
            hide yuri confident2
            show yuri2_camp at left2
            show yuri2 fangirl1 at left2
            voice audio.yuri_v_wait1c
            yu "Ohhh, or this one! “Two Cooks” featuring Aiden and Hiro! Things could really get steamy in that kitchen of theirs~"

            show keitaro panic2 at right2
            voice audio.keitaro_v_panic3
            k "W-Wahhh….. H-Hiro and Sir Aiden too?!"
            k "D-Does anyone else know about these?"

            show yuri2 fangirl2 at left2
            voice audio.yuri_v_disagree5c2
            yu "Hahaha, no, of course not! They’re all locked safely away in my imagination and in this private notebook of mine!"
            yu "Although, I don’t need any of them anymore now that my real OTP is canon!"

            hide keitaro_sleep
            hide keitaro panic2
            show keitaro2_sleep at right2
            show keitaro2 confused3 at right2
            voice audio.keitaro_v_confused1
            k "W-What do you mean by that?"

            hide yuri2_camp
            hide yuri2 fangirl2
            show yuri_camp at left2
            show yuri compassion1 at left2
            voice audio.yuri_v_sad2b
            yu "Awww~ You’re so innocent! You really do pair so well with Hiro!"
            yu "And speaking of Hiro, where is he? I expected the two of you to be together!"

            hide keitaro2_sleep
            hide keitaro2 confused3
            show keitaro_sleep at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_oh4
            k "Oh, he’s sleeping back in the cabin. He and I took a nap earlier today, and I happened to wake up before him."

            hide yuri_camp
            hide yuri compassion1
            show yuri2_camp at left2
            show yuri2 fangirl6 at left2
            voice audio.yuri_v_crymoji1a5
            yu "Huhuhu, just the thought two of you cuddling together in a cabin is a sight too cute to bear!"
            yu "I’m surprised you left him! Are you two still fighting?!"

            voice audio.keitaro_v_disagree3c
            k "No, Ms. Yuri! Hiro and I have already made up! I’m just here to get some fresh air, is all."
            k "Although, how did you know we had a fight?"

            hide yuri2_camp
            hide yuri2 fangirl16
            show yuri_camp at left2
            show yuri grin2 at left2
            voice audio.yuri_v_laugh1a3
            yu "Hehe, it’s my job as your scoutmaster to know what the scouts are up to!"
            yu "I try to keep tabs on all of you, especially the cutest of couples~"

            show yuri fangirl7 at left2
            voice audio.yuri_v_giggle2
            yu "I admit I was worried my ship would sink between all the tension, but I’m sure you found another way to release it~"

            show keitaro normal2 at right2
            voice audio.keitaro_v_isee1
            k "I-I see…"

            show yuri talking1 at left2
            voice audio.yuri_v_conjunction3
            yu "Anyways, I had better head back to my cabin now! You know how Dad can be quite protective of me even if I’m a scoutmaster. Hihi!"

            show keitaro talking1 at right2
            voice audio.keitaro_v_goodbye3
            k "R-Right! I’ll see you later, Ms. Yuri!"

            show yuri talking1 at left2
            voice audio.yuri_v_goodbye1
            yu "Bye, Keitaro~ Thanks for our chat! And don’t stay out too late, okay?"

            hide yuri_camp
            hide yuri talking1
            with dissolve

            show keitaro_sleep at center
            show keitaro talking1 at center
            with move

            hide keitaro_sleep
            hide keitaro talking1
            show keitaro2_sleep at center
            show keitaro2 sigh1 at center
            voice audio.keitaro_v_sigh5
            k "*sigh* That was awkward…"

            scene cg black with fade
            k "{i}Although, I guess I’m glad Ms. Yuri has her own hobbies that she enjoys so much.{/i}"
            k "{i}I guess I should head back to the cabin too before Hiro wakes up. He’ll be looking for me for sure!{/i}"
        "Grab something to eat." if sidequest_aiden == False:
            $ working = True
            $ sidequest_aiden = True
            hide keitaro_sleep
            hide keitaro normal1
            show keitaro2_sleep at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_letssee1
            k "I’m a little hungry… I guess I can go grab a snack from the mess hall!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_messhall_night with fade
            $ location = location_messhall
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound night loop
            play music time_to_get_some_rest loop
            show keitaro2_sleep at center
            show keitaro2 thinking3 at center
            voice audio.keitaro_v_thinking5a
            k "Hmmm… There’s actually some leftover pizza here."
            k "Maybe I should grab some for Hiro!"

            hide keitaro2_sleep
            hide keitaro2 thinking3
            show keitaro_sleep at center
            show keitaro smile2 at center
            voice audio.keitaro_v_laugh4
            k "He’d probably like to wake up to the smell of food~"

            show keitaro_sleep at right2
            show keitaro smile2 at right2
            with move

            show aiden2_camp at left2
            show aiden2 talking2 at left2
            with dissolve

            voice audio.aiden_v_keitaro1
            a "Oh! Hey there, Keitaro! Grabbing a late night snack?"

            show keitaro talking1 at right2
            voice audio.keitaro_v_aiden1
            k "Sir Aiden! Hello!"
            k "Yes, I actually just woke up… I thought I could use something to eat."

            show aiden2 talking3 at left2
            voice audio.aiden_v_conjunction2b
            a "Well, enjoy! There’s not much left. That pizza has been selling like crazy today!"
            a "Guess everyone was hungry for pizza."

            show keitaro grin1 at right2
            voice audio.keitaro_v_gratitude1
            k "Thank you! I’ll get out of your way so you can get back to work."

            hide aiden2_camp
            hide aiden2 talking3
            show aiden_camp at left2
            show aiden talking1 at left2
            voice audio.aiden_v_conjunction5a
            a "Actually, believe it or not, I’m on break right now!"
            a "I managed to finish everything I had to do for the day, so I’m relaxing a bit before I close this place up."

            show aiden talking5 at left2
            voice audio.aiden_v_conjunction1a
            a "Anyways! I just so happened to be in your cabin earlier today, picking up the laundry while all of you were asleep."

            show keitaro talking2 at right2
            voice audio.keitaro_v_doubt1
            k "O-Oh, really?"

            show aiden surprised2 at left2
            voice audio.aiden_v_happy1
            a "Yeah! Then I went ahead to do the laundry and I found the strangest thing!"

            hide aiden_camp
            hide aiden surprised2
            show aiden2_camp at left2
            show aiden2 thinking4 at left2
            voice audio.aiden_v_thinking1
            a "There seemed to be all kinds of sticky juices on your sheets in particular… and a LOT of them, too!"

            show aiden2 thinking5 at left2
            voice audio.aiden_v_thinking1
            a "You wouldn’t happen to know where that came from, would you~?"

            hide keitaro_sleep
            hide keitaro talking2
            show keitaro_sleep_blush2 at right2
            show keitaro panic2 at right2
            voice audio.keitaro_v_aah2
            k "A-Ahh! N-No! Of course not! I-It must have been a mistake. I think I just spilled some food or-"

            show aiden2 playful4 at left2
            voice audio.aiden_v_scheming2
            a "Oh, I’d say something got spilled alright! Did you think your scoutmaster wouldn’t notice it when his campers are fooling around?"

            show keitaro panic1 at right2
            voice audio.keitaro_v_panic2
            k "W-Wahhhh!! I-I can explain, Sir Aiden!!"

            hide aiden2_camp
            hide aiden2 playful4
            show aiden_camp at left2
            show aiden laugh2 at left2
            voice audio.aiden_v_laugh2
            a "Hahaha! No need to explain! I’m actually relieved! "
            a "You and Hiro wouldn’t be doing things like that if you weren’t back to normal, after all~"

            show aiden thinking1 at left2
            voice audio.aiden_v_thinking1
            a "Though I can’t say I’d recommend doing that too often when you’re sick!"

            show keitaro shy4 at right2
            voice audio.keitaro_v_aah2
            k "Ahhh…. T-This is so embarrassing…"

            hide aiden_camp
            hide aiden thinking1
            show aiden2_camp at left2
            show aiden2 confused2 at left2
            voice audio.aiden_v_confused1a
            a "Eh? Why’s that, little dude? It’s only natural for you to be doing stuff like that with the one you love!"

            show aiden2 laugh2 at left2
            voice audio.aiden_v_laugh1
            a "If I'd known about this earlier, I wouldn’t have pressured you with all the serious stuff, hahaha!"

            hide keitaro_sleep_blush2
            hide keitaro shy4
            show keitaro2_sleep at right2
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_apology2
            k "I’m so sorry, sir…"

            show aiden2 thinking1 at left2
            voice audio.aiden_v_disagree2
            a "But if I were you, I’d make sure to be a little more subtle about it! No telling what Gramps would do if he found out. Or even worse, Yuri!"

            show keitaro2 confused3 at right2

            k "W-Wait… Come to think of it, shouldn’t you tell us not to be… you know…"

            show aiden2 surprised4 at left2
            voice audio.aiden_v_confused1a
            a "Eh? Why would I do that?"

            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_thinking4a
            k "Err, you’re our scoutmaster too…"

            hide aiden2_camp
            hide aiden2 surprised4
            show aiden_camp at left2
            show aiden laugh2 at left2
            voice audio.aiden_v_laugh2
            a "Oh! Right! Hahaha, I guess I’m still getting used to the job!"

            show aiden playful2 at left2
            voice audio.aiden_v_conjunction2b
            a "But it’s not like I don’t do this kind of stuff too, you see!"

            hide keitaro2_sleep
            hide keitaro2 thinking1
            show keitaro_sleep_blush1 at right2
            show keitaro panic1 at right2
            voice audio.keitaro_v_panic3
            k "Wah..! Sir Aiden..! W-Who are you doing it with..?!"

            show aiden playful4 at left2
            voice audio.aiden_v_scheming2
            a "That’s ‘top’ secret! Hehehe! "
            a "Let’s just keep this conversation between us!"

            show aiden laugh2 at left2
            voice audio.aiden_v_laugh2
            a "I’ll let you go back to your cabin before I spill my secret now! Haha!"

            hide keitaro_sleep_blush1
            hide keitaro panic1
            show keitaro_sleep at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_agree5a
            k "O-Okay, sir..."

            show aiden talking1 at left2
            voice audio.aiden_v_goodbye1
            a "See ya, Keitaro!"

            scene cg black with fade
            k "{i}That was so embarrassing… I can’t believe Sir Aiden found out about Hiro and I doing it…{/i}"
            k "{i}Ahhh! I’ll have to be extra careful next time…!{/i}"
            k "{i}Oh! Hiro’s pizza! I better bring it back to him before it gets cold!{/i}"
        "Use the bathroom." if sidequest_yoichi == False:
            $ working = True
            $ sidequest_yoichi = True
            hide keitaro_sleep
            hide keitaro normal1
            show keitaro2_sleep at center
            show keitaro2 tired3 at center
            voice audio.keitaro_v_mnn1a
            k "I’m so comfortable here… But I do kinda have to use the bathroom…"
            k "I guess I can get up and go – Hiro won’t even notice I’m gone!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_bathroom_night_lightson with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound night loop
            play music time_to_get_some_rest loop
            show keitaro_sleep at center
            show keitaro relief4 at center
            voice audio.keitaro_v_relief5a
            k "Ahhh, that feels much better…"
            k "Though I’m feeling kinda sweaty and sticky too…"

            hide keitaro_sleep
            hide keitaro relief4
            show keitaro2_sleep at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_thinking5a
            k "I guess I didn’t take a bath even after what I did with Hiro today… "
            k "But I might get sick if I do take a bath… I guess I’ll just wash my face."

            play sound tapwater
            hide keitaro2_sleep
            hide keitaro2 thinking1
            show keitaro_sleep at center
            show keitaro relief1 at center
            voice audio.keitaro_v_relief5a
            k "Fwaah! That should be good!"

            show keitaro_sleep at right2
            show keitaro relief1 at right2
            with move

            show yoichi_sleep at left2
            show yoichi playful3 at left2
            with dissolve

            voice audio.yoichi_v_hah1
            yi "Heh, sure you don’t want to wash off all that gunk from this morning?"

            show keitaro surprised3 at right2
            voice audio.keitaro_v_yoichi4
            k "Y-Yoichi! You startled me! "

            hide yoichi_sleep
            hide yoichi playful3
            show yoichi2_sleep at left2
            show yoichi2 talking5 at left2
            voice audio.yoichi_v_doubt1
            yi "What the hell? When have I startled anyone before? I’m not Twinkerbell!"
            yi "But I know I’m way more subtle than you, at least~"

            hide keitaro_sleep
            hide keitaro surprised3
            show keitaro2_sleep at right2
            show keitaro2 thinking2 at right2
            voice audio.keitaro_v_confused1
            k "W-What do you mean, Yoichi?"

            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_ignored1
            yi "Oh, come on! It’s so obvious that you and Torch-head have been fucking every chance you get!"

            hide keitaro2_sleep
            hide keitaro2 thinking2
            show keitaro_sleep_blush2 at right2
            show keitaro panic2 at right2
            voice audio.keitaro_v_panic1
            k "W-W-W-What are you talking about, Yoichi?! W-We wouldn’t do that-" with vpunch

            hide yoichi2_sleep
            hide yoichi2 annoyed1
            show yoichi_sleep at left2
            show yoichi laugh1 at left2
            voice audio.yoichi_v_happy3
            yi "HAHAHA! You should see your face right now! You’re so red you might as well be the new Torch-head!"

            show keitaro panic1 at right2
            voice audio.keitaro_v_aah2
            k "A-Ahh…"

            hide yoichi_sleep
            hide yoichi laugh1
            show yoichi2_sleep at left2
            show yoichi2 talking5 at left2
            voice audio.yoichi_v_rush4f1
            yi "So spill it! Who’s the one in charge of this relationship? It’s gotta be Torch-head, right? "

            hide keitaro_sleep_blush2
            hide keitaro panic1
            show keitaro2_sleep_blush2 at right2
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_thinking5a
            k "I-Is this really something we should be talking about…?"

            show yoichi2 confused3 at left2
            voice audio.yoichi_v_confused1
            yi "Why not? You’re too shy to share? "
            yi "You must be the bottom then! After all, I’m smelling him on you stronger than usual! Took a lot of his juices in, huh?"

            show keitaro2 confident1 at right2
            voice audio.keitaro_v_denial4
            k "N-No! I’m actually on top most of the time!"

            show keitaro2 awkward2 at right2
            k "{i}(AHHHH!!! WHY DID I TELL HIM THAT?!){/i}" with vpunch

            show yoichi2 talking2 at left2
            voice audio.yoichi_v_doubt4b
            yi "Oh, really?! Hahaha, I didn’t expect that at all! I would’ve thought for sure Torch-head was in charge!"
            yi "You probably don’t have any clue what you’re doing down there, though!"

            show keitaro2 talking3 at right2
            voice audio.keitaro_v_well2
            k "W-Well…"

            hide yoichi2_sleep
            hide yoichi2 talking2
            show yoichi_sleep at left2
            show yoichi talking3 at left2
            voice audio.yoichi_v_thinking2
            yi "Listen, let me tell you some tips on how to be a good top~ I have a bit of experience in the area, you know…"

            show keitaro2 awkward1 at right2
            voice audio.keitaro_v_surprised7
            k "E-Eh, Yoichi?! Y-you mean you’ve…?!"

            show yoichi annoyed1 at left2
            voice audio.yoichi_v_sarcastic3
            yi "Duh! Who hasn’t at our age?! I get horny all the time, you know!"
            yi "Seems like you and Torch-head do too, so I can’t help but teach you some things!"

            hide keitaro2_sleep_blush2
            hide keitaro2 awkward1
            show keitaro_sleep_blush2 at right2
            show keitaro panic2 at right2
            voice audio.keitaro_v_panic1
            k "Waahhhhh…"

            hide yoichi_sleep
            hide yoichi annoyed1
            show yoichi2_sleep at left2
            show yoichi2 talking4 at left2
            voice audio.yoichi_v_thinking1
            yi "So listen here, the first thing you gotta know is not to just dive straight in. You need to make sure he’s well lubed down there, or it’s gonna hurt."

            show keitaro confused2 at right2
            voice audio.keitaro_v_doubt2
            k "R-Really?! B-But Hiro never said-"

            show yoichi2 confident1 at left2
            voice audio.yoichi_v_hah1
            yi "Hah! Of course he didn’t. He was probably just too busy worrying about you!"

            hide keitaro_sleep_blush2
            hide keitaro confused2
            show keitaro2_sleep_blush1 at right2
            show keitaro2 thinking2 at right2
            k "{i}(Now that I think about it, Hiro did spend a lot of time getting me ready this morning…){/i}"

            hide yoichi2_sleep
            hide yoichi2 confident1
            show yoichi_sleep at left2
            show yoichi talking1 at left2
            voice audio.yoichi_v_soo1b
            yi "The next thing you wanna do is make sure you enter him nice and slowly! None of that 'real fast' or 'all at once' crap. That’ll make it rough for both of you!"
            yi "Take it slow, and I guarantee you he’ll be begging for more!"

            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_thinking5a
            k "Y-You talk like you have so much experience, Yoichi…"

            show yoichi talking4 at left2
            voice audio.yoichi_v_annoyed1
            yi "Don’t sound so surprised! Here, let me help some more! Take off your clothes, and I’ll point out some good spots to-"

            hide keitaro2_sleep_blush1
            hide keitaro2 thinking1
            show keitaro_sleep_blush2 at right2
            show keitaro panic1 at right2
            voice audio.keitaro_v_aah2
            k "A-Ah! That’s alright! I need to get back to Hiro, anyways!"

            show keitaro talking2 at right2
            voice audio.keitaro_v_goodbye2
            k "Bye, Yoichi! Thanks for the talk!"

            hide keitaro_sleep_blush2
            hide keitaro talking2
            with moveoutright

            scene cg black with fade
            k "{i}Whew… I’m glad I got out of there… {/i}"
            k "{i}That was so embarrassing… I can’t believe Yoichi was so open about all of that!{/i}"
            k "{i}But what he said… I wonder if it’s true.{/i}"
            k "{i}Maybe next time, I’ll get to try those things with Hiro…{/i}"
        "Walk around the camp." if sidequest_seto == False:
            $ working = True
            $ sidequest_seto = True
            hide keitaro_sleep
            hide keitaro normal1
            show keitaro2_sleep at center
            show keitaro2 sigh1 at center
            voice audio.keitaro_v_sigh5
            k "I can’t believe I stayed inside all day today…"
            k "I could really use a stretch, and it looks nice outside. A walk would probably do me some good!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_campsite_night_lightson with fade
            $ location = location_campsite
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound night loop
            play music time_to_get_some_rest loop
            show keitaro_sleep at center
            show keitaro relief1 at center
            voice audio.keitaro_v_relief5a
            k "Ahhh…. It’s so nice to be outside for a bit."

            show seto_sleep at p5_1
            show seto_headphone2 at p5_1
            show seto hum1 at p5_1
            with dissolve

            voice audio.seto_v_hum2
            s "*humming*"

            show keitaro surprised1 at center
            voice audio.keitaro_v_oh3
            k "Oh! There’s Seto! I haven’t seen him in a while."

            show keitaro talking2 at center
            voice audio.keitaro_v_seto3
            k "Seto!"

            show seto hum3 at p5_1
            voice audio.seto_v_hum3
            s "*humming*"

            hide keitaro_sleep
            hide keitaro talking2
            show keitaro2_sleep at center
            show keitaro2 awkward2 at center
            voice audio.keitaro_v_surprised7
            k "Err… Seto?"

            show seto hum2 at p5_1
            voice audio.seto_v_hum7
            s "*humming*"

            show keitaro2_sleep at right2
            show keitaro2 awkward2 at right2
            show seto_sleep at left2
            show seto_headphone2 at left2
            show seto hum2 at left2
            with move

            show keitaro2 confused2 at right2
            voice audio.keitaro_v_seto2
            k "Seto? Hello?"

            show seto panic2 at left2
            voice audio.seto_v_surprised6b
            s "Ah! Keitaro! You scared me!" with vpunch

            show keitaro2 sad5 at right2
            voice audio.keitaro_v_apology2
            k "S-Sorry! I called out a couple of times, but I guess you couldn’t hear me…"

            hide seto_headphone2
            show seto_headphone1 at left2
            with dissolve

            show seto talking2 at left2
            voice audio.seto_v_apology1a
            s "Oops, my bad! I was listening to my music."
            s "I figured it was late enough out that none of the scoutmasters would catch me with my BiPod out here."

            show seto talking1 at left2
            voice audio.seto_v_greeting2b
            s "What are you doing out here?"

            hide keitaro2_sleep
            hide keitaro2 sad5
            show keitaro_sleep at right2
            show keitaro talking3 at right2
            voice audio.keitaro_v_oh3
            k "Oh, I just wanted to get outside and walk a little since I was cooped up inside the cabin all day long."

            voice audio.seto_v_agree2c
            s "I get ya! It can get a little boring around here with no activities going on."
            s "It’s been pretty cool getting to hang out with everyone, though."

            show keitaro laugh2 at right2
            voice audio.keitaro_v_agree4b
            k "Yeah, it sure was!"

            show seto smile1 at left2
            voice audio.seto_v_conjunction1a
            s "B-By the way! Congrats on being proven innocent in that photograph fiasco!"
            s "I guess your friends’ efforts weren’t in vain after all!"

            show keitaro smile1 at right2
            voice audio.keitaro_v_aww1
            k "Yeah… I’m really thankful that they did all of that… "
            k "Hiro usually tends to do things without thinking at all."

            show seto compassion4 at left2
            voice audio.seto_v_compassion4c2
            s "Don’t worry, Keitaro. Hiro and I aren’t really different, personality wise!"

            show keitaro laugh1 at right2
            voice audio.keitaro_v_laugh4
            k "You guys do get along really well."

            show seto surprised4 at left2
            voice audio.seto_v_surprised3b
            s "Oh yeah, speaking of Hiro, where is he? It’s rare to see the two of you apart."

            show keitaro talking2 at right2
            voice audio.keitaro_v_oh3
            k "Oh, he’s asleep in the cabin. We took a nap after lunch today!"

            show seto thinking3 at left2
            voice audio.seto_v_thinking3a
            s "You know, this might sound awkward, but I can kinda get why Hiro is so obsessed with you!"
            s "You’re actually pretty cute. You kinda remind me of the main character of that game I was playing."

            hide keitaro_sleep
            hide keitaro talking2
            show keitaro_sleep_blush1 at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_oh4
            k "O-Oh..! T-Thanks, I guess…"
            k "Y-You’re actually pretty cute too!"

            show seto laugh2 at left2
            voice audio.seto_v_laugh1a
            s "Hahaha! For a second there, we sounded like we were flirting with each other. We don’t want Hiro hear something like that, do we?"

            show keitaro awkward2 at right2
            voice audio.keitaro_v_aah2
            k "A-Ah, right! "

            show seto thinking4 at left2
            voice audio.seto_v_thinking3f
            s "But that’s exactly why we should try and hang out some after this summer. I’ve got lots of games and stuff I could show you!"

            show seto excited2 at left2
            voice audio.seto_v_thinking2a
            s "Do you have a Tweiner or Fakebook account? We can keep in touch through those!"

            hide keitaro_sleep_blush1
            hide keitaro awkward1
            show keitaro_sleep at right2
            show keitaro confused1 at right2
            voice audio.keitaro_v_conjunction2c
            k "Actually, I don’t have accounts on either of those…"

            show seto surprised1 at left2
            voice audio.seto_v_doubt2b
            s "Really? How do you not have those?!"
            s "I thought everyone was on social media by now!"

            hide keitaro_sleep
            hide keitaro confused1
            show keitaro2_sleep at right2
            show keitaro2 playful1 at right2
            voice audio.keitaro_v_well2
            k "Well… I don’t really spend much time on a computer to be honest…"

            show seto sigh1 at left2
            voice audio.seto_v_sigh3
            s "*sigh* Man, you are hopeless… You have a cell phone at least, right?"

            hide keitaro2_sleep
            hide keitaro2 playful1
            show keitaro_sleep at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_agree2
            k "Oh, yes! I do have a phone! It can’t really do much, though…"

            show seto talking3 at left2
            voice audio.seto_v_conjunction3a
            s "Well, as long as it can make calls, it should be fine."
            s "Here, this is my number – give me a call sometime after camp, alright?"

            show seto laugh1 at left2
            voice audio.seto_v_laugh2d
            s "I might just crash at your place and make you some social media accounts."

            voice audio.keitaro_v_sure1
            k "Sure! I’d love to get together sometime!"
            k "Thanks, Seto."

            show seto talking5 at left2
            voice audio.seto_v_response2b
            s "No problem, dude. I’d better get back to my cabin or Felix will start freaking out."

            show seto talking3 at left2
            voice audio.seto_v_goodbye2c
            s "See you later, Keitaro."

            show keitaro talking2 at right2
            voice audio.keitaro_v_goodbye3
            k "Bye, Seto!"

            hide seto_sleep
            hide seto_headphone1
            hide seto talking3
            with dissolve

            scene cg black with fade
            k "{i}It was nice to get to talk to Seto like that… I think he and I can be friends even after camp!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day22_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
