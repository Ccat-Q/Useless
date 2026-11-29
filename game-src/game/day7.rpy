label day7:
    $ day = timeline_day07
    $ day_num = "Day 7"
    $ time = timeline_timeday
    $ location = location_cabin

    scene bg_cabin_day_rain with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound drizzle loop

    show keitaro_sleep at center
    show keitaro sigh2 at center
    voice audio.keitaro_v_sigh4
    k "*yawn*"

    hide keitaro_sleep
    hide keitaro sigh2
    show keitaro2_sleep at center
    show keitaro2 confused1 at center
    voice audio.keitaro_v_doubt2
    k "Wow… It’s drizzling outside… And the power is still out too…"

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at center
    show keitaro panic1 at center
    voice audio.keitaro_v_surprised5
    k "Oh no! It’s already eleven in the morning?!"
    k "It’s really late! How come no one woke me up?!"

    hide keitaro_sleep
    hide keitaro panic1
    show keitaro2_sleep at center
    show keitaro2 confused1 at center
    k "..."

    voice audio.keitaro_v_thinking5a
    k "Where is everybody anyway? I hope they didn’t start an activity without me…"

    show keitaro2 thinking1 at center
    k "I guess they're not here this morning... I should-"

    $ shuffle_menu()
    $ working = False
    menu:
        k "I guess they're not here this morning... I should-"
        "Get breakfast.":
            $ working = True
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_unsure1
            k "Maybe they're all at the mess hall, getting breakfast?"
            k "I guess I'll just go and check-"

            jump day7_hi
        "Take a shower.":
            $ working = True
            hide keitaro2_sleep
            hide keitaro2 thinking1
            show keitaro_sleep at center
            show keitaro grin1 at center
            voice audio.keitaro_v_thinking1
            k "Guess I'd better wash up now if I wanna catch up with everyone."

            jump day7_hu
        "Go back to bed.":
            $ working = True
            show keitaro2 confused2 at center
            voice audio.keitaro_v_thinking4b
            k "I’m still feeling kinda sleepy…"
            k "Maybe I should go back to bed."

            jump day7_yi
        "Do some chores.":
            $ working = True
            hide keitaro2_sleep
            hide keitaro2 thinking1
            show keitaro_sleep at center
            show keitaro normal1 at center
            voice audio.keitaro_v_thinking1
            k "I guess I should try and be productive today... Maybe I'll do some chores?"
            k "I should get ready first, though. Better go and get changed!"

            jump day7_n

label day7_hi:
    show keitaro2_sleep at right2
    show keitaro2 thinking1 at right2
    with move

    show hiro_camp at left2
    show hiro surprised1 at left2
    show hiro_sweat1 at left2
    voice audio.hiro_v_greeting1
    hi "Hey there, sleepy-head!"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at right2
    show keitaro surprised2 at right2
    voice audio.keitaro_v_hiro2
    k "Oh! H-Hiro! There you are!"

    hide hiro_camp
    hide hiro surprised1
    hide hiro_sweat1
    show hiro2_camp at left2
    show hiro2 sigh3 at left2
    show hiro_sweat2 at left2
    voice audio.hiro_v_sigh1
    hi "*pant* *pant*"

    hide keitaro_sleep
    hide keitaro surprised2
    show keitaro2_sleep at right2
    show keitaro2 confused2 at right2
    voice audio.keitaro_v_compassion4
    k "What happened to you? You look exhausted."

    voice audio.hiro_v_well2
    hi "I ran back here from the mess hall. The power is still out so it’s really hot and humid in there…"

    hide keitaro2_sleep
    hide keitaro2 confused2
    show keitaro_sleep at right2
    show keitaro surprised3 at right2
    voice audio.keitaro_v_surprised4
    k "What?! Were you guys having an activity there?! Why didn’t you wake me up? "

    show hiro2 awkward3 at left2
    voice audio.hiro_v_denial1
    hi "It’s nothing like that, silly!"
    hi "I woke up super early. Like 5:00 AM early!"

    show hiro2 talking1 at left2
    voice audio.hiro_v_relief2
    hi "And there weren’t any orders from the scoutmasters until now."

    voice audio.hiro_v_laugh2
    hi "So I figured I'd let you have more sleep time since we stayed up so late last night."
    hi "Since it’s still raining outside and the power’s still out, I think we have the day off again. "

    hide keitaro_sleep
    hide keitaro surprised3
    show keitaro2_sleep at right2
    show keitaro2 compassion1 at right2
    voice audio.keitaro_v_relief3
    k "Oh… That’s good… Where is everybody else, though?"

    show hiro2 talking2 at left2
    voice audio.hiro_v_well1
    hi "Well, Yoichi is sleeping like a log there… Natsumi is outside…"
    hi "I don’t know about Hunter. He usually wanders off to who knows where."

    hide keitaro2_sleep
    hide keitaro2 compassion1
    show keitaro_sleep at right2
    show keitaro compassion1 at right2
    voice audio.keitaro_v_isee1
    k "I see… I really thought you guys started an activity without me…"

    hide hiro2_camp
    hide hiro2 talking2
    hide hiro_sweat2
    show hiro_camp at left2
    show hiro talking2 at left2
    show hiro_sweat1 at left2
    voice audio.hiro_v_relief1
    hi "Oh! You know that I would never leave you behind!"

    hide hiro_camp
    hide hiro talking2
    hide hiro_sweat1
    show hiro2_camp at left2
    show hiro2 tired1 at left2
    show hiro_sweat2 at left2
    voice audio.hiro_v_conjunction2
    hi "Anyway, it’s really hot! I hope you don’t mind if I take my clothes off."

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Anyway, it’s really hot! I hope you don’t mind if I take my clothes off."
        "Let me do it for you.":
            $ working = True
            $ score_hiro += 2
            show keitaro smile1 at right2
            voice audio.keitaro_v_ofcourse1
            k "Oh. Sure, Hiro! I don’t mind at all."

            show keitaro talking1 at right2
            voice audio.keitaro_v_well2
            k "In fact... if you'd like, I can do it for you~!"

            show keitaro_sleep at center
            show keitaro laugh2 at center
            with move

            hide hiro2_camp
            hide hiro2 tired1
            hide hiro_sweat2
            show hiro2_undie_blush1 at left2
            show hiro2 surprised1 at left2
            show hiro_sweat2 at left2
            with dissolve

            voice audio.keitaro_v_laugh4
            k "Hehe~! There we go!"

            show keitaro_sleep at right2
            show keitaro laugh2 at right2
            with move

            show hiro2 talking2 at left2
            voice audio.hiro_v_gratitude2
            hi "Whew! Thanks! Lemme just settle down here. I could really use the cooldown."
        "Let me get you some new clothes.":

            $ working = True
            $ score_hiro += 1
            show keitaro compassion1 at right2
            voice audio.keitaro_v_encourage2
            k "Wait. I’ll get you some new clothes to change into."

            show hiro2 compassion2 at left2
            voice audio.hiro_v_sad3
            hi "Aww, Keitaro~ That’s so sweet."

            show keitaro talking2 at right2
            voice audio.keitaro_v_compassion9
            k "It’s no problem! Let me just get it from your closet!"

            show keitaro_sleep at p5_5
            show keitaro talking1 at p5_5
            with move

            k "{i}Looks like Hiro really worked hard this morning. This is the least I can do for him as a friend…{/i}"

            show keitaro_sleep at right2
            show keitaro surprised2 at right2
            with move

            hide hiro2_camp
            hide hiro2 compassion2
            hide hiro_sweat2
            show hiro2_undie at left2
            show hiro2 relief1 at left2
            with dissolve

            voice audio.keitaro_v_panic3
            k "I’m back with some fresh clothes and wha--?"
        "Get a towel to cover yourself first!":

            $ working = True
            show keitaro panic1 at right2
            voice audio.keitaro_v_hey1
            k "Get a towel to cover yourself up first!"

            show hiro2 confused1 at left2
            voice audio.hiro_v_panic3
            hi "What? You want me to find a towel and cover myself in this heat?"
            k "Well… at least while you’re changing clothes…"

            show hiro2 sigh1 at left2

            hi "Fine. If that’s what you really want, I’ll just get changed in the bathroom or something…"

            hide hiro2_camp
            hide hiro2 sigh1
            hide hiro_sweat2
            with dissolve

            show keitaro_sleep at center
            show keitaro panic1 at center
            with move

            jump day7_hi2
        "The bathroom is right over there.":

            $ working = True
            $ score_hiro -= 1
            show keitaro panic1 at right2
            voice audio.keitaro_v_question6
            k "What..? The bathroom is right there, Hiro… Why would you want to take off your clothes here?"

            show hiro2 tired2 at left2
            voice audio.hiro_v_sad3
            hi "Aww… Come on. It’s way too hot to move around already…"

            show hiro2 sigh1 at left2

            hi "But... fine. I get what you're saying. I can move to the bathroom if you really want..."

            hide hiro2_camp
            hide hiro2 sigh1
            hide hiro_sweat2
            with dissolve

            show keitaro_sleep at center
            show keitaro panic1 at center
            with move

            jump day7_hi2


    hide screen location
    hide screen timeline
    hide screen quick_menu
    play sound clotheschanging
    scene cg black with fade

    $ renpy.pause (1.0, hard=True)

    scene cg hiro3_1 with fade
    play music opposites_attract loop
    $ time = timeline_timeday
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu

    voice audio.hiro_vs18_line2
    hi "Man, this power outage is a real bummer. The rain outside is only making it more humid!"

    voice audio.keitaro_vs18_line1
    k "W-What happened to you? Why are you so sweaty and out of breath?"

    show cg hiro3_2 with Dissolve(0.25)
    voice audio.hiro_vs18_line3
    hi "Remember that I promised Sir Aiden I’d help him with kitchen work?"

    voice audio.keitaro_vs18_line2
    k "You woke up so early just to help him out?"

    show cg hiro3_3 with Dissolve(0.25)
    voice audio.hiro_vs18_line4
    hi "Yeah! I didn’t expect it to be so tiresome!"

    voice audio.hiro_vs18_line5
    hi "We had to use firewood instead of the electric stove."

    show cg hiro3_4 with Dissolve(0.25)
    voice audio.hiro_vs18_line6
    hi "I’ve been in front of the brick oven for way too long and dang, it was really hot!"

    voice audio.hiro_vs18_line7
    hi "And I can’t turn on the fans or air-conditioning to cool down."

    voice audio.keitaro_vs18_line3
    k "{i}(Did he really have to strip in front of me?!){/i}"

    voice audio.keitaro_vs18_line4
    k "{i}(As much as I want to listen to what Hiro is saying… I really can’t concentrate!){/i}"

    voice audio.keitaro_vs18_line5
    k "{i}(I can’t take my eyes off of his body right now… I can see his sweat slowly dripping all over him.){/i}"

    voice audio.keitaro_vs18_line6
    k "{i}(I never thought that seeing him this way would be so… sexy…){/i}"

    voice audio.keitaro_vs18_line7
    k "{i}(Wahh!! What am I thinking?! He’s my best friend!){/i}"

    voice audio.keitaro_vs18_line8
    k "{i}(Okay… Calm down, Keitaro. Don’t be awkward!){/i}"

    show cg hiro3_5 with Dissolve(0.25)
    voice audio.hiro_vs18_line8
    hi "Hey!"

    voice audio.hiro_vs18_line9
    hi "Keitaro! Are you even listening?!"

    voice audio.hiro_vs18_line10
    hi "Are you okay? Your face is all red."
    $ shuffle_menu()
    $ working = False
    menu:
        hi "Are you okay? Your face is all red.{fast}"
        "Go put some clothes on!":
            $ score_hiro -= 1
            $ working = True
            voice audio.keitaro_vs18_linea1
            k "Go put some clothes on!"
            voice audio.keitaro_vs18_linea2
            k "What if someone sees you like that?!"
            voice audio.keitaro_vs18_linea3
            k "They might get the wrong idea."

            show cg hiro3_6 with Dissolve(0.25)
            voice audio.hiro_vs18_linea1
            hi "Aww… are you really bothered that much?"

            show cg hiro3_4 with Dissolve(0.25)
            voice audio.hiro_vs18_linea2
            hi "*sigh* I’ll just put some clothes on."

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            scene cg black with fade

            $ renpy.pause (1.0, hard=True)

            scene bg_cabin_day_rain with fade
            play music warm_touch loop
            play bgsound drizzle loop
            $ time = timeline_timeday
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu

            jump day7_hi2
        "It's just it's really hot!":
            $ score_hiro += 1
            $ working = True
            voice audio.keitaro_vs18_linec1
            k "What? Oh! It’s just it's really hot… here! Like you said!"

            show cg hiro3_7 with Dissolve(0.25)
            voice audio.hiro_vs18_linec1
            hi "Yeah, they really should do something about the electricity here."

            voice audio.keitaro_vs18_linec2
            k "H-How about you go and take a bath? That should keep you cool!"

            voice audio.hiro_vs18_linec2
            hi "How about ‘we’ take a bath? Just the two of us~!"

            voice audio.hiro_vs18_linec3
            hi "You did say you were feeling ‘hot’, after all~!"

            voice audio.keitaro_vs18_linec3
            k "H-Hiro! What are you saying?! "

            show cg hiro3_11 with Dissolve(0.25)
            voice audio.hiro_vs18_lined5
            hi "Hahaha! I’m just messing with you, Keitaro!"

            voice audio.hiro_vs18_linec4
            hi "I'm still a bit too hot for a bath right now, so I'll just put some clothes on~"
        "I'm just distracted.":
            $ working = True
            voice audio.keitaro_vs18_lineb1
            k "I-I’m alright… I’m just kinda distracted…"
            voice audio.keitaro_vs18_lineb2
            k "T-That you are wearing just your underwear on so casually…"

            show cg hiro3_6 with Dissolve(0.25)
            voice audio.hiro_vs18_linea1
            hi "Aww… are you really bothered that much?"

            show cg hiro3_4 with Dissolve(0.25)
            voice audio.hiro_vs18_linea2
            hi "*sigh* I’ll just put some clothes on."

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            scene cg black with fade

            $ renpy.pause (1.0, hard=True)

            scene bg_cabin_day_rain with fade
            play music warm_touch loop
            play bgsound drizzle loop
            $ time = timeline_timeday
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu

            jump day7_hi2
        "Let's take a bath!":
            $ score_hiro += 2
            $ working = True
            voice audio.keitaro_vs18_lined1
            k "L-Let’s take a bath! I mean! You! You should take a bath!"

            voice audio.keitaro_vs18_lined2
            k "{i}(Wah! Why did I say that?! That’s going to make this situation more awkward...!){/i}"

            show cg hiro3_8 with Dissolve(0.25)
            voice audio.hiro_vs18_lined1
            hi "Is that why you’ve been staring at my body all this time?"

            voice audio.keitaro_vs18_lined3
            k "I... I’m not!"

            show cg hiro3_9 with Dissolve(0.25)
            voice audio.hiro_vs18_lined2
            hi "You think I’m sexy~"

            show cg hiro3_10 with Dissolve(0.25)
            voice audio.hiro_vs18_lined3
            hi "I didn’t know you were this naughty!"

            voice audio.hiro_vs18_lined4
            hi "I have to admit, I could use a perverted Keitaro around here!"

            voice audio.keitaro_vs18_lined4
            k "H-Hiro! What are you saying?! I... I’m not perverted...!"

            voice audio.hiro_vs18_lined6
            hi "Hehe, why don't you come with me for that bath, Keitaro~?"

            voice audio.hiro_vs18_lined7
            hi "I'd love a chance to grope that cute butt of yours!"

            voice audio.keitaro_vs18_linec3
            k "H-Hiro! W-what are you saying?!"

            show cg hiro3_11 with Dissolve(0.25)
            voice audio.hiro_vs18_lined5
            hi "Hahaha! I’m just messing with you, Keitaro!"

            voice audio.hiro_vs18_linec4
            hi "I'm still a bit too hot for a bath right now, so I'll just put some clothes on~"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    play sound clotheschanging
    scene cg black with fade

    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day_rain with fade
    play music warm_touch loop
    play bgsound drizzle loop
    $ time = timeline_timeday
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu

    show hiro2_sleep at left2
    show hiro2 tired1 at left2
    show keitaro_sleep at right2
    show keitaro normal1 at right2
    voice audio.hiro_v_sigh1
    hi "*yawn* Working in the kitchen from 5:00AM is really tiring…"
    hi "I’m just going to take a quick nap, alright?"

    show keitaro compassion1 at right2
    voice audio.keitaro_v_compassion1
    k "Oh. Okay, Hiro! I’ll get dressed and fill in for you while you rest."

    show hiro2 tired3 at left2
    voice audio.hiro_v_gratitude1
    hi "Thanks, Keitaro. "

    hide hiro2_sleep
    hide hiro2 tired3
    with dissolve

    show keitaro_sleep at center
    show keitaro compassion1 at center
    with move

    hide keitaro_sleep
    hide keitaro compassion1
    show keitaro2_sleep at center
    show keitaro2 compassion2 at center
    voice audio.keitaro_v_aww1
    k "Aww… he fell asleep on the spot. I guess he really was worn out."
    k "I think he might have pushed himself too far today."

    hide keitaro2_sleep
    hide keitaro2 compassion2
    show keitaro2_sleep_blush1 at center
    show keitaro2 compassion1 at center
    voice audio.keitaro_v_conjunction2c
    k "He’s actually… pretty cute… when he’s sleeping like that."

    hide keitaro2_sleep_blush1
    hide keitaro2 compassion1
    show keitaro_sleep_blush1 at center
    show keitaro pain3 at center
    voice audio.keitaro_v_panic2
    k "GAH!! Why am I having these weird thoughts?!"
    k "What is wrong with me today?!"

    show keitaro pain2 at center
    voice audio.keitaro_v_worry2b
    k "I'm not supposed to be thinking this way - especially about my best friend."

    hide keitaro_sleep_blush1
    hide keitaro pain2
    show keitaro2_sleep at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_worry1b
    k "*sigh* Focus, Keitaro. "

    show keitaro2 sigh2 at center
    voice audio.keitaro_v_thinking4a
    k "M-Maybe some breakfast will help clear my mind."
    k "I guess I'll get dressed and head over to the mess hall."

    hide keitaro2_sleep
    hide keitaro2 sigh2
    show keitaro_sleep at center
    show keitaro serious1 at center
    voice audio.keitaro_v_conjunction1c
    k "Hiro mentioned that the scoutmasters didn’t have any orders for us today… "

    show keitaro confused2 at center
    voice audio.keitaro_v_thinking4a
    k "That must mean that everyone else is busy with their own things…"

    show keitaro relief1 at center
    voice audio.keitaro_v_relief4
    k "Guess I didn’t have to worry about anything after all."
    k "Maybe I should be getting busy myself…"

    jump day7_afterfs

label day7_hi2:
    hide keitaro_sleep
    hide keitaro panic1
    show keitaro2_sleep at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* Well, that answers where Hiro was today. But I don't see anyone else here in the cabin..."
    k "Maybe they all already went over to the mess hall to get something to eat?"

    hide keitaro2_sleep
    hide keitaro2 sigh2
    show keitaro_sleep at center
    show keitaro normal1 at center
    voice audio.keitaro_v_thinking4a
    k "Might as well stick to my original plan - I'll just have to get dressed and go get some breakfast myself!"

    show keitaro serious1 at center
    voice audio.keitaro_v_conjunction1c
    k "Hiro mentioned that the scoutmasters didn’t have any orders for us today… "

    show keitaro confused2 at center
    voice audio.keitaro_v_thinking4a
    k "That must mean that everyone else is busy with their own things…"

    show keitaro relief1 at center
    voice audio.keitaro_v_relief4
    k "Guess I didn’t have to worry about anything after all."
    k "Maybe I should be getting busy myself…"

    jump day7_afterfs

label day7_hu:
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade

    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom_rain_lightson with fade
    play music warm_touch loop
    play bgsound drizzle loop
    $ time = timeline_timeday
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro2_sleep at center
    show keitaro2 awkward1 at center
    voice audio.keitaro_v_letssee1
    k "Let’s see, where did I put my—"

    show keitaro2_sleep at left2
    show keitaro2 awkward1 at left2
    with move

    show hunter_sleep at right2
    show hunter talking2 at right2
    with dissolve

    voice audio.hunter_v_greeting2
    hu "Hey there, Keitaro."

    hide keitaro2_sleep
    hide keitaro2 awkward1
    show keitaro_sleep at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_vs19_line1
    k "Oh! H-Hunter?! I didn’t realize you were here!"

    show hunter smile2 at right2
    voice audio.hunter_v_laugh1
    hu "I was just about to get changed…"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I was just about to get changed…{fast}"
        "Guess I'm not the only late sleeper here.":
            $ working = True
            $ score_hunter -= 1
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "I see you’re still in your pyjamas, Hunter! "
            k "I guess you slept in just as much as I did!"

            show hunter thinking2 at right2
            voice audio.hunter_v_doubt4
            hu "U-Umm…"

            show hunter talking2 at right2
            voice audio.hunter_v_agree1a
            hu "Y-Yeah, Keitaro. I suppose you’re right…"

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh10
            k "Haha... I’ll just come back when you’re done then."

            hide keitaro_sleep
            hide keitaro laugh1
            with dissolve

            show hunter_sleep at center
            show hunter talking2 at center
            with move

            hide hunter_sleep
            hide hunter talking2
            show hunter2_sleep at center
            show hunter2 thinking2 at center
            hu "..."

            jump day7_hu2
        "Let me just get out of your way then.":
            $ working = True
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh! Let me just get out of your way then…!"

            show hunter surprised1 at right2
            voice audio.hunter_v_keitaro1
            hu "Ah, Keitaro…! I-"

            show keitaro talking1 at left2
            voice audio.keitaro_v_goodbye2
            k "See you later, Hunter~!"

            hide keitaro_sleep
            hide keitaro talking1
            with dissolve

            show hunter_sleep at center
            show hunter surprised1 at center
            with move

            hide hunter_sleep
            hide hunter surprised1
            show hunter2_sleep at center
            show hunter2 thinking2 at center
            hu "..."

            jump day7_hu2
        "Let's get changed together.":
            $ working = True
            $ score_hunter += 1
            show keitaro talking1 at left2
            voice audio.keitaro_v_oh3
            k "Oh, me too! Let's get changed together!"

            show hunter confused3 at right2
            voice audio.hunter_v_really1
            hu "R-Really…? I thought you'd be embarrassed..."

            show keitaro talking2 at left2
            voice audio.keitaro_v_disagree3b
            k "Not at all! I can use that cubicle over there, after all!"

            show hunter shy2 at right2
            voice audio.hunter_v_conjunction4a1
            hu "W-Well, it's fine if you wanna get changed out here too…"
            hu "I don't want your c-clothes getting wet inside the cubicle... "

            show keitaro talking2 at left2
            voice audio.keitaro_vs19_line3
            k "Oh... Alright…"
        "I was looking for you.":
            $ working = True
            $ score_hunter += 2
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh, me too! In fact, I was looking for you!"

            show hunter talking2 at right2
            voice audio.hunter_v_really1
            hu "Really…? Me…?"

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree2
            k "Yeah! I woke up and I couldn’t find anyone in the cabin. So, I thought maybe I should take a shower first. Then I could start looking for you guys."
            k "Who knows? We might have an activity today! And there's no way I'm going without a friend."

            show hunter talking1 at right2
            voice audio.hunter_v_agree4a
            hu "R-Right…"

            show keitaro talking2 at left2
            voice audio.keitaro_v_rush2
            k "Let's get changed, shall we? I'll use that cubicle over there."

            show hunter surprised2 at right2
            voice audio.hunter_vs19_line2
            hu "W-Wait! Don’t leave...!"

            show hunter shy2 at right2
            voice audio.hunter_vs19_line3
            hu "I-I mean—"

            show hunter worry1 at right2
            voice audio.hunter_vs19_line4
            hu "It’s okay! You can change your clothes here as well... I don’t mind."

            voice audio.keitaro_vs19_line3
            k "Oh... Alright…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    scene cg hunter3_1 with fade
    $ time = timeline_timeday
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    show cg hunter3_1 with Dissolve(0.25)
    play music opposites_attract loop
    voice audio.hunter_vs19_line5
    hu "You woke up pretty late today, Keitaro."

    voice audio.keitaro_vs19_line4
    k "Y-Yeah… Hahaha…"

    voice audio.keitaro_vs19_line5
    k "{i}(Hunter is really changing his clothes in front of me...!){/i}"
    voice audio.keitaro_vs19_line6
    k "{i}(I know he is a shy guy… but he’s not embarrassed at all to get naked in front of everyone, like yesterday in the showers…){/i}"
    voice audio.keitaro_vs19_line7
    k "{i}(I never realized how cute Hunter really is… Seeing his pale and smooth skin…){/i}"
    voice audio.keitaro_vs19_line8
    k "{i}(Kinda makes me want to grope his…){/i}"

    show cg hunter3_5 with Dissolve(0.25)
    voice audio.hunter_vs19_line6
    hu "Keitaro…?"

    voice audio.keitaro_vs19_line9
    k "S-Sorry!"

    voice audio.hunter_vs19_line7
    hu "It’s unusual to see you spacing out… What were you thinking about?"
    $ shuffle_menu()
    $ working = False
    menu:
        hu "It’s unusual to see you spacing out… What were you thinking about?{fast}"
        "Your bouncy booty...":
            $ score_hunter -= 1
            $ working = True
            voice audio.keitaro_vs19_line10b1
            k "{i}(No, Keitaro! Don’t say that!){/i}"

            voice audio.keitaro_vs19_line10b2
            k "{i}(It almost slipped from my mouth...!){/i}"

            voice audio.keitaro_vs19_line10a2
            k "I-It’s nothing! You don’t have to worry about it."

            show cg hunter3_1 with Dissolve(0.25)
            voice audio.hunter_vs19_line8a1
            hu "Oh. Okay then, if you say so."

            voice audio.keitaro_vs19_line10a3
            k "{i}(Oh, thank goodness, he fell for it…){/i}"
        "How cute you are.":
            $ score_hunter += 2
            $ working = True
            voice audio.keitaro_vs19_line10d1
            k "To be really honest… I was thinking about how cute you are."

            voice audio.keitaro_vs19_line10d2
            k "{i}(GAH! I really said it! I hope Hunter won’t find this weird!){/i}"

            show cg hunter3_6 with Dissolve(0.25)
            voice audio.hunter_vs19_line8d1
            hu "Oh.. Umm…"

            voice audio.hunter_vs19_line8d2
            hu "I don’t know what to say…"

            show cg hunter3_7 with Dissolve(0.25)
            voice audio.hunter_vs19_line8d3
            hu "I…"

            show cg hunter3_8 with Dissolve(0.25)
            voice audio.hunter_vs19_line8d4
            hu "I think you are cute too!"

            voice audio.keitaro_vs19_line10d3
            k "E-Eh?!"

            show cg hunter3_6 with Dissolve(0.25)
            voice audio.hunter_vs19_line8d5
            hu "I uh…"

            show cg hunter3_7
            voice audio.keitaro_vs19_line10d4
            k "{i}(Oh shoot… Now everything’s completely awkward!){/i}"

            voice audio.keitaro_vs19_line10d5
            k "{i}(I’ve got to change the topic..!){/i}"
        "DAT ASS.":
            $ score_hunter -= 2
            $ working = True

            voice audio.keitaro_vs19_line10a2a
            k "T-THAT ASS…!!!"

            show cg hunter3_2 with Dissolve(0.25)
            voice audio.hunter_vs19_line1a1
            hu "W-What? K-Keitaro!"

            voice audio.hunter_vs19_line1a2
            hu "I didn’t know you were that vulgar…"

            voice audio.keitaro_vs19_line2a2
            k "{i}(Why did that come out of my mouth?!){/i}"
        "What to do for today...":

            $ working = True
            voice audio.keitaro_vs19_line10c1
            k "I was thinking of something productive to do for the day!"

            show cg hunter3_9 with Dissolve(0.25)
            voice audio.hunter_vs19_line8c1
            hu "Oh… Alright."

            voice audio.keitaro_vs19_line10c2
            k "..."

            voice audio.hunter_vs19_line8c2
            hu "Are you sure? You seem to be nervous about something?"

            voice audio.keitaro_vs19_line10c3
            k "W-What? Of course not!"

            show cg hunter3_1 with Dissolve(0.25)
            voice audio.hunter_vs19_line8a1
            hu "Oh. Okay then, if you say so."

            voice audio.keitaro_vs19_line10a3
            k "{i}(Oh, thank goodness, he fell for it…){/i}"

    show cg hunter3_10 with Dissolve(0.25)
    voice audio.keitaro_vs19_line11
    k "Ah, Hunter! Let’s get finished changing, shall we?"

    voice audio.hunter_vs19_line9
    hu "O-Okay..."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    play music warm_touch
    scene bathroom_rain with fade
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show hunter_camp at right2
    show hunter smile1 at right2
    voice audio.hunter_v_keitaro2
    hu "I’m done changing."
    hu "I’ll go ahead if you don’t mind. There’s a book from the scoutmaster’s office I wanted to borrow."

    show hunter smile2 at right2
    voice audio.hunter_v_goodbye2
    hu "Let’s talk again soon, Keitaro."

    show keitaro smile1 at left2
    voice audio.keitaro_v_sure1
    k "Sure!"

    hide hunter_camp
    hide hunter smile2
    with dissolve

    show keitaro_camp at center
    show keitaro smile1 at center
    with move

    hide keitaro_camp
    hide keitaro smile1
    show keitaro2_camp at center
    show keitaro2 sigh3 at center
    voice audio.keitaro_v_sigh1
    k "*sigh*"
    k "That was really embarrassing... I just stood there watching him get dressed…"

    show keitaro2 talking3 at center
    voice audio.keitaro_v_well1
    k "I have to admit though, Hunter's butt was so... plump. It made me really want to-"

    hide keitaro2_camp
    hide keitaro2 talking3
    show keitaro_camp_blush1 at center
    show keitaro pain3 at center
    voice audio.keitaro_v_panic2
    k "GAH!! Why am I having these weird thoughts?!" with vpunch
    k "What is wrong with me today?!"

    show keitaro pain2 at center
    voice audio.keitaro_v_worry2b
    k "I'm not supposed to be thinking this way about my friend."

    hide keitaro_camp_blush1
    hide keitaro pain2
    show keitaro2_camp at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_worry1b
    k "*sigh* Focus, Keitaro. "

    show keitaro2 confused2 at center
    voice audio.keitaro_v_unsure1
    k "M-Maybe some breakfast will help clear my mind."
    k "I guess I'll head over to the mess hall."

    jump day7_afterfs

label day7_hu2:
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    play music warm_touch
    scene cabin_day_rain with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound drizzle loop

    show keitaro2_camp at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* Well, that answers where Hunter was today. But I don't see anyone else here in the cabin..."

    show keitaro2 thinking1
    k "Maybe they all already went over to the mess hall to get something to eat?"
    k "I'll probably just skip taking a shower, get dressed, and get some breakfast myself."

    jump day7_afterfs

label day7_yi:
    voice audio.yoichi_v_snore1
    yi "ZzzzZZzz… zZZzz…."

    hide keitaro2_sleep
    hide keitaro2 confused2
    show keitaro_sleep at center
    show keitaro talking2 at center
    voice audio.keitaro_v_oh3
    k "O-Oh! I think Yoichi might still be asleep over there. Should I…?"

    $ shuffle_menu()
    $ working = False
    menu:
        k "O-Oh! I think Yoichi might still be asleep over there. Should I…?"
        "Avoid making noise.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro normal1 at center
            voice audio.keitaro_v_letssee1
            k "I’ve gotta be careful not to wake Yoichi up."

            show keitaro thinking2 at center
            voice audio.keitaro_v_thinking4a
            k "I don’t know what he’ll do to me if I get him up to such a cranky state."

            show keitaro talking1 at center
            k "I'll just leave him alone and go get ready myself!"

            jump day7_yi2
        "Let him get some more sleep.":
            $ working = True
            show keitaro normal1 at center
            voice audio.keitaro_v_unsure3
            k "I should probably let Yoichi get some more sleep..."
            k "Yoichi always likes to sleep in, after all."

            show keitaro talking1 at center
            k "I'll just leave him alone and go get ready myself!"

            jump day7_yi2
        "Wake him up.":
            $ working = True
            $ score_yoichi += 1
            show keitaro talking2 at center
            voice audio.keitaro_v_yoichi3
            k "Yoichi…. Yoichi? Please wake up."

            show keitaro confused2 at center
            voice audio.keitaro_v_sigh5
            k "*sigh* He's really not budging... Maybe I should try taking off this blanket."
        "Poke him.":
            $ working = True
            $ score_yoichi += 2
            show keitaro playful1 at center
            voice audio.keitaro_v_laugh4
            k "*poke* *poke*" with hpunch

            voice audio.yoichi_v_snore2
            yi "Hmmmfrghh…"

            show keitaro compassion3 at center
            voice audio.keitaro_v_aww1
            k "Aww, he's still not budging... Guess I'll have to poke under the blanket too~"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    play sound clotheschanging
    scene cg black with fade

    play music opposites_attract loop
    scene cg yoichi3_1
    show screen location
    show screen timeline
    show screen quick_menu
    voice audio.keitaro_vs17_line1
    k "Y-Yoichi…!"

    voice audio.keitaro_vs17_line2
    k "{i}(H-He's sleeping with only his underwear on…){/i}"

    show cg yoichi3_2 with Dissolve(0.25)
    voice audio.yoichi_vs17_line1
    yi "S-Stupid… Keitaro…"

    voice audio.keitaro_vs17_line3
    k "{i}(Did I just hear him say my name..?){/i}"

    voice audio.yoichi_vs17_line2
    yi "Mnnh…"

    show cg yoichi3_4 with Dissolve(0.25)
    voice audio.yoichi_vs17_line3
    yi "S-Stupid Torch-head… Keitaro is mine…"

    voice audio.keitaro_vs17_line4
    k "{i}(Is he dreaming about me?){/i}"

    show cg yoichi3_3 with Dissolve(0.25)
    yi "Zzz..."

    voice audio.keitaro_vs17_line5
    k "{i}(Though I can’t help but look at him…){/i}"

    voice audio.keitaro_vs17_line6
    k "{i}(…down there.){/i}"
    voice audio.keitaro_vs17_line7
    k "{i}(It’s r-really big…){/i}"
    voice audio.keitaro_vs17_line8
    k "{i}(Oh my god! What am I thinking?!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Oh my god! What am I thinking?!){/i}{fast}"
        "I should put the blanket back on.":
            $ score_yoichi -= 1
            $ working = True

            voice audio.keitaro_vs17_linea1
            k "{i}(I shouldn’t be taking advantage of him like this!){/i}"
            voice audio.keitaro_vs17_linea2
            k "{i}(I should just put the blanket back on!){/i}"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            scene cg black with fade

            $ renpy.pause (1.0, hard=True)

            scene bg_cabin_day_rain with fade
            play music warm_touch loop
            play bgsound drizzle loop
            $ time = timeline_timeday
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu

            jump day7_yi2
        "I want to touch it.":
            $ score_yoichi += 2
            $ working = True
            voice audio.keitaro_vs17_lined1
            k "{i}(But it’s really huge… it makes me want to touch it…){/i}"
            voice audio.keitaro_vs17_lined2
            k "{i}(Yoichi has such a big and well-toned body...){/i}"
            voice audio.keitaro_vs17_lined3
            k "{i}(Maybe that’s why his… thing is so big too.){/i}"
            voice audio.keitaro_vs17_lined4
            k "{i}(I really want to get my hands inside those boxers.){/i}"

            show cg yoichi3_6 with Dissolve(0.25)
            voice audio.yoichi_vs17_linec1
            yi "Mnnn... Keitaro…"

            voice audio.keitaro_vs17_linec6
            k "A-Ah! Y-Yoichi! You’re awake!"

            show cg yoichi3_5 with Dissolve(0.25)
            voice audio.yoichi_vs17_lined1
            yi "Trying to sneak up on me to get some morning action, are you?"

            voice audio.keitaro_vs17_lined5
            k "W-What..?! N-No…! I was just-"

            voice audio.yoichi_vs17_lined2
            yi "Oh yeah? Then why the hell are you staring at my junk like that?"

            voice audio.yoichi_vs17_lined3
            yi "Come and lay down here, and I’ll let you touch it."

            voice audio.keitaro_vs17_lined6
            k "I-I told you, Yoichi…! I wasn’t trying to-"

            show cg yoichi3_6 with Dissolve(0.25)
            voice audio.yoichi_vs17_lined4
            yi "Eh. Fine… I'll go back to sleep then if you don't wanna mess around."

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            scene cg black with fade

            $ renpy.pause (1.0, hard=True)

            scene bg_cabin_day_rain with fade
            play music warm_touch loop
            play bgsound drizzle loop
            $ time = timeline_timeday
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu

            show keitaro_sleep at center
            show keitaro sigh3 at center
            voice audio.keitaro_v_thinking4a
            k "*sigh* Yoichi really does like to tease me..."

            show keitaro normal1 at center
            voice audio.keitaro_v_well2
            k "I-I have to admit, I kinda did want to get into bed with him, though..."

            hide keitaro_sleep
            hide keitaro normal1
            show keitaro_sleep_blush1 at center
            show keitaro pain3 at center
            voice audio.keitaro_v_panic2
            k "GAH!! Why am I having these weird thoughts?!" with vpunch
            k "What is wrong with me today?!"

            show keitaro pain2 at center
            voice audio.keitaro_v_worry2b
            k "I'm not supposed to be thinking this way about my friend."

            hide keitaro_sleep_blush1
            hide keitaro pain2
            show keitaro2_sleep at center
            show keitaro2 sigh2 at center
            voice audio.keitaro_v_worry1b
            k "*sigh* Focus, Keitaro. "

            show keitaro2 confused2 at center
            voice audio.keitaro_v_unsure1
            k "M-Maybe some breakfast will help clear my mind."
            k "I guess I'll get dressed and head over to the mess hall."

            jump day7_afterfs
        "Don't look, Keitaro!":
            $ working = True
            voice audio.keitaro_vs17_lineb1
            k "{i}(N-No, Keitaro! Don’t look!!){i}"
            voice audio.keitaro_vs17_lineb2
            k "{i}(I shouldn’t be taking advantage of him like this!){/i}"
            voice audio.keitaro_vs17_lineb3
            k "{i}(I should put the blanket back on..!){/i}"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            scene cg black with fade

            $ renpy.pause (1.0, hard=True)

            scene bg_cabin_day_rain with fade
            play music warm_touch loop
            play bgsound drizzle loop
            $ time = timeline_timeday
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu

            jump day7_yi2
        "It's kind of juicy.":
            $ score_yoichi += 1
            $ working = True
            voice audio.keitaro_vs17_linec1
            k "{i}(It’s kind of… juicy…){i}"
            voice audio.keitaro_vs17_linec2
            k "{i}(W-What?!! Why would it be juicy?!){/i}"
            voice audio.keitaro_vs17_linec3
            k "{i}(N-No, Keitaro! Snap out of it!!!){/i}"
            voice audio.keitaro_vs17_linec5
            k "{i}(I should stop this!!){/i}"

            voice audio.yoichi_vs17_linec1
            yi "Mnnn... Keitaro…"

            voice audio.keitaro_vs17_linec6
            k "A-Ah! Y-Yoichi! You’re awake!"

            voice audio.yoichi_vs17_linec2
            yi "What do you mean, Keitaro…? I’ve been awake for the…hrrrrgm—whole time…"

            voice audio.yoichi_vs17_linec3
            yi "Now get back into bed with me, and we can…keep..."

            voice audio.yoichi_v_snore2
            yi "Hmmmfrghh…"

            voice audio.keitaro_vs17_linec7
            k "Phew… It looks like he was just sleep talking… "

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            scene cg black with fade

            $ renpy.pause (1.0, hard=True)

            scene bg_cabin_day_rain with fade
            play music warm_touch loop
            play bgsound drizzle loop
            $ time = timeline_timeday
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu

            show keitaro_sleep at center
            show keitaro thinking2 at center
            voice audio.keitaro_v_thinking4a
            k "I-I wonder what I was doing in Yoichi's dream, anyway..."

            show keitaro normal1 at center
            voice audio.keitaro_v_well2
            k "I-I have to admit, I kinda did want to get into bed with him, though..."

            hide keitaro_sleep
            hide keitaro normal1
            show keitaro_sleep_blush1 at center
            show keitaro pain3 at center
            voice audio.keitaro_v_panic2
            k "GAH!! Why am I having these weird thoughts?!" with vpunch
            k "What is wrong with me today?!"

            show keitaro pain2 at center
            voice audio.keitaro_v_worry2b
            k "I'm not supposed to be thinking this way about my friend."

            hide keitaro_sleep_blush1
            hide keitaro pain2
            show keitaro2_sleep at center
            show keitaro2 sigh2 at center
            voice audio.keitaro_v_worry1b
            k "*sigh* Focus, Keitaro. "

            show keitaro2 confused2 at center
            voice audio.keitaro_v_unsure1
            k "M-Maybe some breakfast will help clear my mind."
            k "I guess I'll get dressed and head over to the mess hall."

            jump day7_afterfs
label day7_yi2:
    show keitaro_sleep at center
    show keitaro sigh3 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* Well, that answers where Yoichi is today. But I don't see anyone else here in the cabin..."
    k "Maybe they all already went over to the mess hall to get something to eat?"

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking4a
    k "I guess there's no point in lazing around anymore. I'll just have to get dressed and find out for myself."

    jump day7_afterfs

label day7_n:
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    play music warm_touch
    scene bathroom_rain with fade
    show screen location
    show screen timeline
    show screen quick_menu
    $ location = location_bathroom
    play music warm_touch loop
    play bgsound drizzle loop

    show keitaro2_sleep at center
    show keitaro2 awkward1 at center
    voice audio.keitaro_v_letssee1
    k "Let’s see, where did I put my uniform—"

    show keitaro2_sleep at right2
    show keitaro2 awkward1 at right2
    with move

    show natsumi_camp_wet at left2
    show natsumi surprised1 at left2
    with dissolve

    voice audio.natsumi_v_surprised1
    n "Oh! Keitaro! I didn’t know you were in here!"

    hide keitaro2_sleep
    hide keitaro2 awkward1
    show keitaro_sleep at right2
    show keitaro panic1 at right2
    voice audio.keitaro_v_panic3
    k "N-Natsumi! You’re soaking wet! What happened to you?"

    show natsumi talking1 at left2
    voice audio.natsumi_v_conjunction2
    n "I just went outside to help with Sir Aiden’s gardening!"

    show natsumi talking2 at left2

    n "I had to transfer some of the sensitive plants because they were absorbing too much water from all the rain yesterday. "
    n "Especially those plants Hiro planted the other day."

    hide natsumi_camp_wet
    hide natsumi talking2
    show natsumi2_camp_wet at left2
    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_thinking1
    n "He’d be really disappointed to see those drowning in all that rainwater."

    $ shuffle_menu()
    $ working = False
    menu:
        n "He’d be really disappointed to see those drowning in all that rainwater."
        "You shouldn't have done that.":
            $ score_natsumi -= 1
            $ working = True
            hide keitaro_sleep
            hide keitaro panic1
            show keitaro2_sleep at right2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_sympathy1
            k "You really didn’t have to do all of that, Natsumi."
            k "You could’ve caught a cold working under the rain."

            hide natsumi2_camp_wet
            hide natsumi2 thinking1
            show natsumi_camp_wet at left2
            show natsumi relief1 at left2
            voice audio.natsumi_v_confident1
            n "Don’t worry about me, Keitaro! I can handle myself!"
            n "It’s my duty to keep everything in order."

            show keitaro2 worry2 at right2
            voice audio.keitaro_v_well2
            k "S-Still… here. Please take this towel..."
            k "You should probably change in one of the cubicles, Natsumi. Don't want you getting sick from any of the winds blowing in from outside."

            show natsumi compassion2 at left2
            voice audio.natsumi_v_agree3a
            n "Aww~ Sure, Keitaro."

            hide natsumi_camp_wet
            hide natsumi compassion2
            with dissolve

            show keitaro2_sleep at center
            show keitaro2 worry2 at center
            with move

            hide keitaro2_sleep
            hide keitaro2 worry2
            show keitaro_sleep at center
            show keitaro sigh3 at center
            voice audio.keitaro_v_sigh5
            k "*sigh* Well, that answers where Natsumi is today."
            k "And based on what he told me earlier, I guess there won't be any activities or chores to do today."

            show keitaro confused2 at center

            k "Guess I’ll just have to get dressed and head over to mess hall to get some breakfast instead."

            jump day7_afterfs
        "That's really responsible of you.":
            $ score_natsumi += 1
            $ working = True
            show keitaro smile2 at right2
            voice audio.keitaro_v_impressed1
            k "That’s really responsible of you, Natsumi."

            hide natsumi2_camp_wet
            hide natsumi2 thinking1
            show natsumi_camp_wet at left2
            show natsumi smile1 at left2
            voice audio.natsumi_v_gratitude2
            n "Why thank you, Keitaro!"

            show natsumi talking1 at left2
            n "It’s my duty to keep everything in order!"

            hide keitaro_sleep
            hide keitaro smile2
            show keitaro2_sleep at right2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_conjunction1c
            k "Anyway, you should change into something dry right away."
            k "You’ll catch a cold at this rate."

            show natsumi compassion2 at left2
            voice audio.natsumi_v_agree3a
            n "Yeah, I should get changed."
        "What if you caught a cold?":
            $ score_natsumi += 2
            $ working = True
            hide keitaro_sleep
            hide keitaro panic1
            show keitaro2_sleep at right2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_but1
            k "I’m just worried that you might’ve caught a cold from doing all that work under the rain…"

            hide natsumi2_camp_wet
            hide natsumi2 thinking1
            show natsumi_camp_wet at left2
            show natsumi compassion1 at left2
            voice audio.natsumi_v_aww1
            n "Aww... Keitaro is worried about me."
            n "That’s really sweet of you!"

            show natsumi confident1 at left2
            voice audio.natsumi_v_confident1
            n "But you don’t have to worry about me. I’m actually stronger than I look."
            n "It’s my duty to keep everything in order!"

            show keitaro2 compassion1 at right2
            voice audio.keitaro_v_well2
            k "Well… You should at least change into something dry..."

            show natsumi compassion2 at left2
            voice audio.natsumi_v_agree3a
            n "Yeah, I should get changed."
        "That was reckless.":
            $ score_natsumi -= 1
            $ working = True

            hide natsumi2_camp_wet
            hide natsumi2 thinking1
            show natsumi_camp_wet at left2
            show natsumi awkward1 at left2
            show keitaro angry2 at right2
            voice audio.keitaro_v_angry1
            k "That was reckless, Natsumi."
            k "You might’ve gone and caught a cold working under the rain."

            show natsumi relief1 at left2
            voice audio.natsumi_v_confident1
            n "Don’t worry about me, Keitaro! I can handle myself!"

            hide keitaro_sleep
            hide keitaro angry2
            show keitaro2_sleep at right2
            show keitaro2 worry2 at right2
            voice audio.keitaro_v_well2
            k "S-Still… here. Please take this towel..."
            k "You should probably change in one of the cubicles, Natsumi. Don't want you getting sick from any of the winds blowing in from outside."

            show natsumi compassion2 at left2
            voice audio.natsumi_v_agree3a
            n "Aww~ Sure, Keitaro."

            hide natsumi_camp_wet
            hide natsumi compassion2
            with dissolve

            show keitaro2_sleep at center
            show keitaro2 worry2 at center
            with move

            hide keitaro2_sleep
            hide keitaro2 worry2
            show keitaro_sleep at center
            show keitaro sigh3 at center
            voice audio.keitaro_v_sigh5
            k "*sigh* Well, that answers where Natsumi is today. "
            k "And based on what he told me earlier, I guess there won't be any activities or chores to do today."

            show keitaro confused2 at center

            k "Guess I’ll just have to get dressed and head over to mess hall to get some breakfast instead."

            jump day7_afterfs

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    scene cg natsumi3_1 with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop
    voice audio.keitaro_vs20_line1
    k "!!!"

    show cg natsumi3_2 with Dissolve(0.25)
    voice audio.natsumi_vs20_line1
    n "I hope you don’t mind if I change here, Keitaro. I don’t really like changing inside the cubicles, it’s really cramped in there."
    voice audio.keitaro_vs20_line2
    k "I-It’s okay, Natsumi..."

    show cg natsumi3_2 with Dissolve(0.25)
    voice audio.natsumi_vs20_line2
    n "I was going to ask you to help me out this morning…"

    show cg natsumi3_4 with Dissolve(0.25)
    voice audio.natsumi_vs20_line3
    n "But… you looked so adorable when I saw you sleeping so peacefully."

    voice audio.natsumi_vs20_line4
    n "So, I didn’t bother to wake you up."

    voice audio.natsumi_vs20_line5
    n "And if I did, you could’ve gotten soaked in the rain too."

    show cg natsumi3_2 with Dissolve(0.25)
    voice audio.natsumi_vs20_line6
    n "I could never forgive myself if you caught a cold…"

    show cg natsumi3_5 with Dissolve(0.25)
    voice audio.keitaro_vs20_line6
    k "{i}(I can’t concentrate on what Natsumi is saying… I’m just helplessly staring at his body…){/i}"
    voice audio.keitaro_vs20_line7
    k "{i}(The fact that he’s soaking wet emphasizes every muscle on his body…){/i}"
    voice audio.keitaro_vs20_line8
    k "{i}(And… that wet underwear… I can see the outline of his---){/i}"
    voice audio.keitaro_vs20_line9
    k "{i}(GAH!!! This is so frustrating!) {/i}"

    show cg natsumi3_6 with Dissolve(0.25)
    voice audio.natsumi_vs20_line7
    n "Keitaro? Are you alright? Y-You don’t look so good."

    voice audio.natsumi_vs20_line8
    n "Is something bothering you?"
    $ shuffle_menu()
    $ working = False
    menu:
        n "Is something bothering you?{fast}"
        "You're so tall and skinny.":
            $ score_natsumi -= 2
            $ working = True
            voice audio.keitaro_vs20_line10a1
            k "I-It’s nothing important, Natsumi. "

            show cg natsumi3_7 with Dissolve(0.25)
            voice audio.natsumi_vs20_line9a1
            n "Are you sure? You really look frustrated."

            voice audio.keitaro_vs20_line10a2
            k "I… Uhh… I just noticed that you have a defined body."

            voice audio.natsumi_vs20_line9a2
            n "Really, Keitaro?"

            voice audio.keitaro_vs20_line10a3
            k "Yeah. You're so tall and so slender. Just like a tree!"

            voice audio.natsumi_vs20_line9a3
            n "A-Ah. I see… Well, I guessed as much."

            voice audio.natsumi_vs20_line9a4
            n "Let me get finished changing right away!"
        "I wish I had muscles too.":
            $ score_natsumi += 1
            $ working = True
            voice audio.keitaro_vs20_line10c1
            k "I was just thinking about how I wish I had a body like yours."

            show cg natsumi3_7 with Dissolve(0.25)
            voice audio.natsumi_vs20_line9c1
            n "Oh really? I thought my body looks weird."

            show cg natsumi3_8 with Dissolve(0.25)
            voice audio.natsumi_vs20_line9c2
            n "I’m kinda tall compared to the others. I feel like I’m stretched or something. Haha!"

            voice audio.keitaro_vs20_line10c2
            k "I don’t think it’s like that at all...!"

            voice audio.keitaro_vs20_line10c3
            k "I think you have a well-defined body."

            show cg natsumi3_9 with Dissolve(0.25)
            voice audio.natsumi_vs20_line10
            n "Hmm… I probably got a bit of muscle because I swam a lot in the ocean with my siblings every summer."

            voice audio.natsumi_vs20_line11
            n "I bet you’ll change your mind once you meet my big brother!"

            voice audio.natsumi_vs20_line12
            n "He’s more brawny and well-built than I am! "

            voice audio.keitaro_vs20_line11
            k "N-no way! I’m very sure you’re sexier than him, Natsumi!"

            show cg natsumi3_8 with Dissolve(0.25)
            voice audio.natsumi_vs20_line13
            n "Hahaha! You really do know your way with words, Keitaro."

            show cg natsumi3_10 with Dissolve(0.25)
            voice audio.natsumi_vs20_line14
            n "Thanks for making my day."
        "Schlong...":
            $ score_natsumi -= 1
            $ working = True
            voice audio.keitaro_vs20_line10b1
            k "*whisper* S-Schlong…"

            voice audio.natsumi_vs20_line9b2
            n "Hmm? Did you say something, Keitaro?"

            voice audio.keitaro_vs20_line10b2
            k "O-oh! It’s nothing important, Natsumi…!"

            show cg natsumi3_7 with Dissolve(0.25)
            voice audio.natsumi_vs20_line9a1
            n "Are you sure? You really look frustrated."

            voice audio.keitaro_vs20_line10b3
            k "I… Uhh… It’s just…. I can see your… umm… down there…"

            voice audio.natsumi_vs20_line9b3
            n "Oh, right! I'm so sorry about that. I forgot how shy you were when it comes to stuff like this."

            voice audio.natsumi_vs20_line9a4
            n "Let me get finished changing right away!"
        "You have a nice body.":
            $ score_natsumi += 2
            $ working = True
            voice audio.keitaro_vs20_line10d1
            k "I just can’t help but notice that you have a really nice body..."

            show cg natsumi3_8 with Dissolve(0.25)
            voice audio.natsumi_vs20_line9d1
            n "Hahaha! Thanks, Keitaro!"

            show cg natsumi3_4 with Dissolve(0.25)
            voice audio.natsumi_vs20_line9d2
            n "Nobody has ever said that to me before… "

            voice audio.natsumi_vs20_line9d3
            n "I really appreciate your compliment, Keitaro."

            voice audio.natsumi_vs20_line9d4
            n "I’ve always thought my body looked skinnier because of my height."

            voice audio.keitaro_vs20_line10c2
            k "I don’t think it’s like that at all...!"

            voice audio.keitaro_vs20_line10d3
            k "I think you're really sexy!"

            show cg natsumi3_9 with Dissolve(0.25)
            voice audio.natsumi_vs20_line10
            n "Hmm… I probably got a bit of muscle because I swam a lot in the ocean with my siblings every summer."

            voice audio.natsumi_vs20_line11
            n "I bet you’ll change your mind once you meet my big brother!"

            voice audio.natsumi_vs20_line12
            n "He’s more brawny and well-built than I am! "

            voice audio.keitaro_vs20_line11
            k "N-no way! I’m very sure you’re sexier than him, Natsumi!"

            show cg natsumi3_8 with Dissolve(0.25)
            voice audio.natsumi_vs20_line13
            n "Hahaha! You really do know your way with words, Keitaro."

            show cg natsumi3_10 with Dissolve(0.25)
            voice audio.natsumi_vs20_line14
            n "Thanks for making my day."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_bathroom_rain with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch
    show keitaro_sleep at right2
    show keitaro awkward1 at right2
    show natsumi_camp at left2
    show natsumi normal1 at left2
    voice audio.natsumi_v_reportingforduty1
    n "Ah! There we go!"
    n "Now that I’m all geared up again, I have to go and do some more errands today."

    show natsumi laugh1 at left2
    n "But don’t worry, I won’t let myself get soaked in the rain this time."

    show keitaro talking2 at right2
    voice audio.keitaro_v_thinking3
    k "Do you need any help? I don’t have any plans for today."

    show natsumi talking1 at left2
    voice audio.natsumi_v_relief1
    n "Ah, it’s alright! The remaining tasks are really easy so I can handle most of them myself."
    n "Just enjoy the rest of this day, Keitaro."

    voice audio.keitaro_v_oh3
    k "Oh! Okay, Natsumi. Don’t push yourself too hard okay?"

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh1
    n "Haha! Don’t worry, I won’t!"
    n "You’re a really nice person, Keitaro! Thanks for the talk."

    hide natsumi_camp
    hide natsumi laugh1
    with dissolve

    show keitaro_sleep at center
    show keitaro talking2 at center
    with move

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at center
    show keitaro2 sigh3 at center

    voice audio.keitaro_v_sigh1
    k "*sigh* That was really embarrassing... I just stood there watching him get changed…"
    k "I hope he didn’t notice how I kept looking at him down there…."

    hide keitaro2_sleep
    hide keitaro2 sigh3
    show keitaro_sleep at center
    show keitaro normal1 at center

    k "He's so 'gifted'... Makes me wonder how much longer it can get when it's h-"

    hide keitaro_sleep
    hide keitaro normal1
    show keitaro_sleep_blush1 at center
    show keitaro pain3 at center
    voice audio.keitaro_v_panic2
    k "GAH!! Why am I having these weird thoughts?!" with vpunch
    k "What is wrong with me today?!"

    show keitaro pain2 at center
    voice audio.keitaro_v_worry2b
    k "I'm not supposed to be thinking this way about my friend."

    hide keitaro_sleep_blush1
    hide keitaro pain2
    show keitaro2_sleep at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_worry1b
    k "*sigh* Focus, Keitaro. "

    show keitaro2 confused2 at center
    voice audio.keitaro_v_unsure1
    k "M-Maybe some breakfast will help clear my mind."
    k "I guess I'll get dressed and head over to the mess hall."

    jump day7_afterfs

label day7_afterfs:
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade

    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_rain_crowd with fade
    play music warm_touch loop
    play bgsound messhall loop
    play bgsound2 drizzle loop
    $ time = timeline_timeday
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro_camp at center
    show keitaro confused1 at center
    voice audio.keitaro_v_letssee1
    k "Looks like the others aren’t here either. Guess I’ll be having breakfast by myself today."
    k "Let’s see… What should I get…?"

    show keitaro_camp at p7_2a
    show keitaro confused1 at p7_2a
    with move

    show eduard_camp at p6_5
    show eduard sad2 at p6_5
    show lee_camp at p6_6
    show lee sigh3 at p6_6
    with dissolve

    voice audio.eduard_v_scared1
    e "Oh dear… what’s taking him so long...?"

    voice audio.lee_v_idea2
    l "If I remember correctly, I saw him completely preoccupied with some sort of book."
    e "We can’t go out here without him! What if someone suddenly attacks us?!"

    show eduard sigh1 at p6_5
    voice audio.eduard_v_disagree1
    e "There is no way my hair is getting ruined today. "

    show lee talking2 at p6_6
    l "We’ve been instructed to patiently wait here for him."

    show lee talking3 at p6_6
    voice audio.lee_v_thinking1
    l "Based on my estimate, he will arrive here in thirteen minutes!"

    hide keitaro_camp
    hide keitaro confused1
    show keitaro2_camp at p7_2a
    show keitaro2 confused2 at p7_2a
    voice audio.keitaro_v_surprised6
    k "{i}(Eduard and Lee? They look troubled.){/i}"
    k "{i}(Should I go ask them what’s wrong?){/i}"
    k "{i}(Maybe they need some help.){/i}"

    show keitaro2_camp at left
    show keitaro2 confused2 at left
    show eduard_camp at center
    show eduard sigh1 at center
    show lee_camp at right
    show lee talking3 at right
    with MoveTransition(0.3)

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at left
    show keitaro laugh2 at left
    voice audio.keitaro_v_greeting2
    k "Hello, Eduard. Hello, Lee."

    show eduard sad4 at center
    voice audio.eduard_v_angry2
    e "Oh…. It’s him!"

    show lee worry2 at right
    voice audio.lee_v_eduard5
    l "E-Eduard...! What do we do…?"

    show eduard confused2 at center
    voice audio.eduard_v_question3
    e "Why are you asking me?! You’re the smart one!"

    show lee angry3 at right
    voice audio.lee_v_annoyed1
    l "Get away from us, you… You… Brown…haired…p-person!"

    show eduard angry5 at center
    voice audio.eduard_v_response1
    e "Lee, that’s totally not an insult! Ugh."

    show eduard annoyed1 at center
    voice audio.eduard_v_greeting1
    e "And you! What do you want from us? If you’re here to cause trouble, I will scream!"

    hide keitaro_camp
    hide keitaro laugh2
    show keitaro2_camp at left
    show keitaro2 sad2 at left
    voice audio.keitaro_v_well1
    k "W-Well… I noticed that you two looked troubled… so I just wanted to ask if you two need any help?"

    show eduard pain1 at center
    voice audio.eduard_v_annoyed1
    e "Yuck! No way! We don’t need any help from you."

    voice audio.keitaro_v_oh2
    k "Oh… Okay… I was just concerned. You two looked quite worried over something…"

    show eduard confused1 at center
    voice audio.eduard_v_confused1
    e "Ugh. What are you talking about? We’re doing perfectly fine here."

    show lee tired1 at right
    voice audio.lee_v_surprised2a
    l "Yeah! It’s not like we were worried that Taiga is not here yet! "
    l "And we’re definitely not curious about that written log he’s hiding from us!"

    show eduard angry4 at center
    show lee panic1 at right
    voice audio.eduard_v_omg1
    e "Lee! You gave it away!"

    show keitaro2 confused3 at left
    voice audio.keitaro_v_surprised6
    k "Writing log? You mean… like a journal?"

    show eduard annoyed3 at center
    voice audio.eduard_v_doubt2
    e "Is that what it’s called? What’s up with that book anyway? He never tells us anything about it."

    show lee normal2 at right
    voice audio.lee_v_idea2
    l "He seems to be protective of it as well."
    l "Remember that one time we accidentally grabbed that book and put it on the bookshelf?"

    show eduard sigh1 at center
    voice audio.eduard_v_sad3
    e "Yeah… He thought we were stealing it and started throwing the other books at our heads!"

    show keitaro2 worry2 at left
    voice audio.keitaro_v_sympathy4
    k "That sounds harsh… He should learn how to control his temper."

    voice audio.eduard_v_agree1a
    e "Taiga does have some anger issues… "

    show eduard annoyed1 at center
    voice audio.eduard_v_disagree3
    e "B-But that’s none of your business! You don’t know Taiga like we do…"

    hide keitaro2_camp
    hide keitaro2 worry2
    show keitaro_camp at left
    show keitaro_sweat1 at left
    show keitaro compassion1 at left
    voice audio.keitaro_v_conjunction2c
    k "That’s why I’d like to know more about you three."
    k "I honestly want to be friends with all of you."

    show eduard angry6 at center
    voice audio.eduard_v_question1
    e "Hmph! Taiga is the only true friend we have!"

    show lee angry2 at right
    voice audio.lee_v_suspicious1
    l "Maybe Keitaro just wants to gather some information about us… Just to strike when we least expect!"

    show keitaro surprised2 at left
    hide keitaro_sweat1
    voice audio.keitaro_v_denial1
    k "N-No! I swear! I really just want to get along with you three…"

    show eduard angry4 at center
    voice audio.eduard_v_suspicious2
    e "That is obviously a lie."

    show eduard sad4 at center
    e "Everyone here in camp hates us. Almost as if we like, did something wrong to them."

    show eduard angry4 at center
    voice audio.eduard_v_doubt1
    e "What makes you any different?"

    show lee angry1 at right
    voice audio.lee_v_impatient1
    l "Taiga told us that you’re just pretending to be nice just to be liked by everyone! How sycophantic!"

    show lee angry2 at right
    voice audio.lee_v_confident1
    l "There’s no one else we can trust but Taiga!"

    hide keitaro_camp
    hide keitaro surprised2
    show keitaro2_camp at left
    show keitaro2 sad2 at left
    voice audio.keitaro_v_doubt1
    k "You both look up to Taiga so much…"

    show eduard confident1 at center
    voice audio.eduard_v_impressed1
    e "Of course! We have plenty of reasons to admire him!"
    e "Personally, I like how strong and manly he is!"

    show eduard sad4 at center
    voice audio.eduard_v_sad3
    e "During my first days here in Camp Buddy, I was getting picked on just because I liked pretty things."
    e "I don’t know why but everyone was so annoyed by the way I walk and talk."
    e "I mean, what’s wrong with being so fabulous!?"

    show eduard laugh1 at center
    voice audio.eduard_v_laugh2
    e "That was when he came to my rescue and beat up the guys who were bullying me!"

    show eduard smile3 at center
    e "Talk about 'Prince Charming,' right?"

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left
    show keitaro surprised1 at left
    voice audio.keitaro_v_doubt1
    k "Taiga did that…?"

    show eduard sad1 at center
    show lee tired2 at right
    voice audio.lee_v_unimpressed1
    l "I too was being mocked by the other campers."
    l "Apparently, they don’t appreciate my polymath-level intellect."

    voice audio.lee_v_insult1a
    l "They couldn’t accept how I was able to logically overthrow their opinions and arguments."
    l "One time, Taiga overheard them saying horrible things about me so he threatened those imbeciles."

    show lee confident3 at right
    show eduard normal1 at center
    voice audio.lee_v_celebrate2
    l "Thanks to Taiga, no one ever dared to mock me again."

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at left
    show keitaro2 sad2 at left
    voice audio.keitaro_v_sad1
    k "I feel bad that you two had to experience that kind of treatment…"

    show eduard angry4 at center
    voice audio.eduard_v_annoyed6a
    e "That’s why we don’t get how everything comes so easy to you! Everyone has loved you from the first day! It’s so unfair!"

    show lee angry3 at right
    voice audio.lee_v_taigaisthebest1
    l "We’ll never abandon Taiga. He’s the only one who accepted us!"

    show keitaro2 compassion1 at left
    voice audio.keitaro_v_conjunction1a
    k "Look, maybe we just got off on the wrong foot... "
    k "I really want to get along with you two! Just like Taiga!"
    k "Why don’t we introduce ourselves properly this time?"

    show keitaro2 compassion2 at left
    k "It wouldn’t hurt to try, right?"

    show eduard annoyed2 at center
    show lee angry1 at right
    e "..."
    l "..."

    show eduard angry6 at center
    voice audio.eduard_v_sigh5
    e "Ugh… Fine! Let’s just get this over with."

    show eduard relief3 at center
    voice audio.eduard_v_celebrate7a
    e "My fabulous name is Eduard Fitzpatrick. Sounds fancy, right?!"

    show eduard confident3 at center
    voice audio.eduard_v_boastful1
    e "I’m the most fab, most stylish and most sophisticated scout around here!"

    show eduard annoyed2 at center
    e "There! Happy now?"

    hide keitaro2_camp
    hide keitaro2 compassion2
    show keitaro_camp at left
    show keitaro smile1 at left
    voice audio.keitaro_v_agree2
    k "Yes, I am!"
    k "How about you, Lee?"

    show lee awkward2 at right
    voice audio.lee_v_surprised2a
    l "Uhh… My full name is Leonard Kurosawa."
    l "I despise my full name, so just call me Lee."

    show lee confident1 at right
    voice audio.lee_v_boastful1
    l "More importantly, my IQ is rated at a staggering 133! Only 2 percent of the world's population is gifted with such a high quotient."

    hide keitaro_camp
    hide keitaro smile1
    show keitaro2_camp at left
    show keitaro2 compassion1 at left
    show keitaro_sweat2 at left
    show eduard talking2 at center
    show lee normal2 at right
    voice audio.keitaro_v_laugh7
    k "That wasn’t too hard, right?"
    k "I think you two are really interesting! "
    k "I’d love to know more about you two! Like how you both got into Camp Buddy!"

    show eduard laugh3 at center
    voice audio.eduard_v_agree2b
    e "Oh! I wanna go first! I had such a dramatic entrance! First I—"

    show keitaro2_camp at p4_1
    show keitaro_sweat2 at p4_1
    show keitaro2 compassion1 at p4_1
    show eduard_camp at p4_2
    show eduard laugh3 at p4_2
    show lee_camp at p4_3
    show lee normal2 at p4_3
    with move

    play music foolish_trio
    show taiga_camp at p4_4
    show taiga angry2 at p4_4
    voice audio.taiga_v_wtf4
    t "What the fuck is going on here?!" with vpunch

    show eduard surprised3 at p4_2
    show lee panic1 at p4_3
    hide keitaro2_camp
    hide keitaro2 compassion1
    hide keitaro_sweat2
    show keitaro_camp at p4_1
    show keitaro panic1 at p4_1
    voice audio.eduard_v_surprised1a
    e "Taiga…!"

    voice audio.lee_v_surprised1c
    l "W-We were just waiting for you!"

    voice audio.taiga_v_surprised2b
    t "With this LOSER??!"
    t "I was gone for ONE minute and you’re already hanging out with our worst enemy?!"

    voice audio.eduard_v_denial3
    e "I swear we weren’t hanging out with him!"

    show taiga annoyed3 at p4_4
    voice audio.taiga_v_unsure1
    t "Oh yeah?! What about that introduction I just heard?!"

    show taiga angry3 at p4_4
    t "You traitors!"

    show lee worry2 at p4_3
    show eduard sad2 at p4_2
    voice audio.lee_v_sad1
    l "Taiga, no… We’re on your side…"

    voice audio.taiga_v_sarcastic1
    t "On my side?! Yeah, right! I bet you two were about to tell him about my secret!"

    voice audio.lee_v_denial1
    l "I promise we didn’t tell him anything!"

    voice audio.eduard_v_disagree1
    e "A-And we don’t know anything about your secret, Taiga!"

    show taiga annoyed2 at p4_4
    voice audio.taiga_v_disagree1
    t "Shut up! After all I’ve done for you two, this is all I get in return?! Betrayal?"

    hide keitaro_camp
    hide keitaro panic1
    show keitaro2_camp at p4_1
    show keitaro2 worry2 at p4_1
    voice audio.keitaro_v_worry2a
    k "{i}(This is getting bad… I should say something…){/i}"
    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(This is getting bad… I should say something…){/i}{fast}"
        "Stop making this a big deal!":
            $ working = True
            hide keitaro2_camp
            hide keitaro2 worry2
            show keitaro_camp at p4_1
            show keitaro angry1 at p4_1
            voice audio.keitaro_v_hey2
            k "Would you stop making such a big deal out of this?!"
            k "They didn’t do anything wrong. They’re just trying to talk with me casually!"
        "They're your friends!":
            $ working = True
            hide keitaro2_camp
            hide keitaro2 worry2
            show keitaro_camp at p4_1
            show keitaro angry1 at p4_1
            voice audio.keitaro_v_hey2
            k "How could you say that to your friends?!"
            k "They didn’t do anything wrong. They’re just trying to talk with me casually…"
        "You should treat them better!":
            $ working = True
            hide keitaro2_camp
            hide keitaro2 worry2
            show keitaro_camp at p4_1
            show keitaro angry1 at p4_1
            voice audio.keitaro_v_hey2
            k "Why are you like this to them? You should treat your friends better!"
            k "A-And you don’t have to be angry with them! I was the one who started the conversation!"
        "We're all friends here!":
            $ working = True
            $ score_taiga += 5
            hide keitaro2_camp
            hide keitaro2 worry2
            show keitaro_camp at p4_1
            show keitaro sad2 at p4_1
            voice audio.keitaro_v_taiga1
            k "Taiga… We’re all friends here!"
            k "I was really just hoping we could all get along…"

            show taiga angry2 at p4_4
            voice audio.taiga_v_insult3g
            t "You already have your friends, so don’t take mine! You greedy little shit!"
            t "You’ll just stab us in the back like everyone else! I have to protect them from people like you!"

            voice audio.keitaro_v_but1
            k "B-But Taiga! I’m not like that—"
    show taiga angry2 at p4_4
    voice audio.taiga_v_disagree3
    t "Enough! I don’t want to hear anything from you!"

    show taiga annoyed1 at p4_4
    t "And as for you two!"

    voice audio.taiga_v_insult1c
    t "If you two want to stay, then stay! Just make sure you don’t ever show your faces around me again!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide taiga_camp
    hide taiga annoyed1
    with dissolve

    show keitaro_camp at left
    show keitaro sad2 at left
    show eduard_camp at center
    show eduard sad2 at center
    show lee_camp at right
    show lee worry2 at right
    with MoveTransition(0.3)

    show eduard angry2 at center
    voice audio.eduard_v_apology1
    e "This is your fault, Keitaro! This was your plan all along!"

    show lee angry2 at right
    voice audio.lee_v_annoyed1
    l "He must have been tracking my estimate for how long it would take Taiga to arrive so we’d be caught like this!"

    show eduard angry4 at center
    voice audio.eduard_v_rage2
    e "How malicious! Taiga was right about you! You really are a backstabber!"

    voice audio.lee_v_rush1
    l "We should go, Eduard… Before Taiga gets angrier at us..."

    hide eduard_camp
    hide eduard angry4
    hide lee_camp
    hide lee worry2
    with dissolve

    show keitaro_camp at center
    show keitaro sad2 at center
    with move

    hide keitaro_camp
    hide keitaro sad2
    show keitaro2_camp at center
    show keitaro2 sad1 at center
    k "..."

    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    k "{i}I’ve begun to understand why Eduard and Lee looked up to Taiga so much…{/i}"
    k "{i}I know it’s hard to believe he did all of that…{/i}"
    k "{i}But a part of me has always felt that kindness in Taiga.{/i}"
    k "{i}However, I couldn’t deny the fact that Eduard and Lee seemed to be just as eager as I was to be friends.{/i}"
    k "{i}I’m sure Taiga feels the same way… {/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_day_to_sunset()

    scene bg_cabin_sunset with fade
    $ time = timeline_timeday
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show keitaro_sleep at center
    show keitaro sigh2 at center
    voice audio.keitaro_v_sigh5
    k "In the end, I guess everyone had their own thing to do."
    k "Yoichi disappeared to who knows where. Hiro had a nice, long nap..."

    show keitaro sad4 at center
    voice audio.keitaro_v_thinking4b
    k "Natsumi set off to do more chores. Hunter went to read more of his books…"
    k "And I…"

    show keitaro sigh1 at center
    voice audio.keitaro_v_sigh2
    k "*sigh*"

    hide keitaro_sleep
    hide keitaro sigh1
    show keitaro2_sleep at center
    show keitaro2 normal2 at center
    voice audio.keitaro_v_well1
    k "Well… The power’s still out… At least the rain stopped, though."
    k "I feel bad. I literally haven’t done anything productive today."

    hide keitaro2_sleep
    hide keitaro2 normal2
    show keitaro_sleep at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_surprised11
    k "Oh, wait! My journal!"
    k "Why didn’t I think of this earlier?"

    show keitaro normal1 at center
    k "I guess I should start writing while there’s still daylight."


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day7_afterjournal"
    $ journal_day = 2
    jump journal_start

    label day7_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ time_transition_sunset_to_night()

        scene bg_cabin_night_lightsoff with fade
        $ time = timeline_timenight
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound night loop
        play music time_to_get_some_rest
        show keitaro_sleep at center
        show keitaro smile1 at center
        voice audio.keitaro_v_relief2
        k "Phew! Done!"
        k "Good thing I was able to finish writing before the sun completely set."

        show keitaro_sleep at right2
        show keitaro smile1 at right2
        with move

        show hiro_sleep at left2
        show hiro normal1 at left2
        with dissolve

        voice audio.hiro_v_keitaro1
        hi "Heya, Keitaro!"

        show keitaro surprised1 at right2
        voice audio.keitaro_v_hiro2
        k "Oh, Hiro! You’re awake!"

        hide hiro_sleep
        hide hiro normal1
        show hiro2_sleep at left2
        show hiro2 playful1 at left2
        voice audio.hiro_v_laugh2
        hi "Yeah! Hahaha! I know I slept for SO long. But I feel really well-rested too!"

        show hiro2 confused1 at left2
        hi "Still no power, huh? That’s a bummer. "

        show hiro2 sigh2 at left2
        voice audio.hiro_v_conjunction2c
        hi "Well, I guess I’ll just go get something to eat from the mess hall! "

        hide hiro2_sleep
        hide hiro2 sigh2
        show hiro_sleep at left2
        show hiro hungry1 at left2
        voice audio.hiro_v_hungry2
        hi "You won’t believe how hungry I am right now! I haven’t had my lunch yet!"

        show hiro talking2 at left2
        voice audio.hiro_v_goodbye1
        hi "See you there! I’ll be waiting!"

        hide hiro_sleep
        hide hiro talking2
        with moveoutleft

        show keitaro_sleep at center
        show keitaro compassion1 at center
        with move

        voice audio.keitaro_v_laugh7
        k "There he goes running off again… Where does he get his energy?"
        k "I guess I’ll go get changed and head over to the mess hall too. It’s dinner time anyway."

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        scene cg black with fade
        play sound clotheschanging
        $ renpy.pause (2.0, hard=True)


        scene bg_campsite_night_lightsoff with fade
        $ time = timeline_timenight
        $ location = location_campsite
        show screen location
        show screen timeline
        show screen quick_menu

        play bgsound night loop

        show keitaro_camp at center
        show keitaro normal2 at center
        voice audio.keitaro_v_amazed3
        k "Wow… It’s so quiet and peaceful out here…"
        k "The night sky is so clear… I can see so many stars!"

        show keitaro_camp at p7_1a
        show keitaro normal2 at p7_1a
        with move

        show yoshinori_camp2 at p7_7a
        show yoshinori thinking1 at p7_7a
        with dissolve

        show keitaro talking2 at p7_1a
        voice audio.keitaro_v_oh4
        k "Oh! Is that Scoutmaster Yoshi?"
        k "I haven’t seen him all day… I guess it wouldn’t hurt to ask how he is doing…"

        show keitaro_camp at left2
        show keitaro normal1 at left2
        show yoshinori_camp2 at right2
        show yoshinori thinking1 at right2
        with move

        voice audio.keitaro_v_yoshinori1
        k "Good evening, Scoutmaster Yoshi."

        show yoshinori surprised2 at right2
        voice audio.yoshinori_v_keitaro2
        yo "Oh, Keitaro?"

        show yoshinori compassion1 at right2
        yo "You must be concerned with the power outage."

        show yoshinori smile1 at right2
        voice audio.yoshinori_v_conjunction4a
        yo "Power should be back first thing in the morning. I had Aiden work it out for us!"

        hide keitaro_camp
        hide keitaro normal1
        show keitaro2_camp at left2
        show keitaro2 compassion1 at left2
        voice audio.keitaro_v_well1
        k "Well… I actually just wanted to check up on you, sir."

        show yoshinori talking1 at right2
        voice audio.yoshinori_v_gratitude2
        yo "Oh… I appreciate your sincerity, Keitaro. I’m doing fine."

        show yoshinori talking4 at right2
        yo "..."

        show keitaro2 worry2 at left2
        voice audio.keitaro_v_thinking1
        k "You seem to be troubled, sir."

        show yoshinori surprised1 at right2
        voice audio.yoshinori_v_surprised1b
        yo "Troubled? Me?! Nonsense! Everything is going a-okay! You don’t have to worry about anything!"

        show yoshinori thinking1 at right2
        k "{i}(Scoutmaster Yoshi is obviously troubled… I wonder if it’s about what I overheard the other day with Sir Goro…){/i}"
        k "{i}(Maybe this is the perfect time to ask him about it…){/i}"

        show keitaro2 worry2 at left2
        voice audio.keitaro_v_thinking2
        k "Umm… Scoutmaster Yoshi… I want to ask you something."

        show yoshinori surprised2 at right2
        voice audio.yoshinori_v_thinking1
        yo "Yes, Keitaro? What is it?"

        voice audio.keitaro_v_aah3
        k "I didn’t mean to snoop or anything but…"
        k "I’ve overheard your conversation with Sir Goro a few days ago…"

        voice audio.yoshinori_v_surprised4a
        yo "Oh… You did…?"

        show keitaro2 worry1 at left2
        voice audio.keitaro_v_apology2
        k "I’m sorry, sir! I know it’s bad to eavesdrop… I didn’t mean to—"

        show yoshinori normal1 at right2
        voice audio.yoshinori_v_relief2
        yo "It’s alright, Keitaro. Thank you for your honesty."
        yo "Rest assured it’s not something you should be worried about."

        voice audio.yoshinori_v_conjunction5a
        yo "However, I think it’s better if you hear it directly from me."

        hide yoshinori_camp2
        hide yoshinori normal1
        show yoshinori2_camp2 at right2
        show yoshinori2 talking2 at right2
        voice audio.yoshinori_v_keitaro6
        yo "Come, sit here with me…"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene cg yoshinori1_1 with fade
        $ time = timeline_timenight
        $ location = location_campsite
        show screen location
        show screen timeline
        show screen quick_menu
        play music winter_wolf_slow loop

        voice audio.yoshinori_vs21_line1
        yo "The camp president, Mr. Goro is just concerned about the bad reputation that the camp already has."

        show cg yoshinori1_2 with Dissolve(0.25)
        voice audio.keitaro_vs21_line1
        k "Bad reputation? Did something happen before, Scoutmaster Yoshi?"

        show cg yoshinori1_3 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line2
        yo "I’m glad you’re taking interest in the history of our camp, Keitaro... But… It is not the most flattering story in my case..."

        voice audio.yoshinori_vs21_line3
        yo "Well… I guess it’s about time I should tell you all about it. "

        show cg yoshinori1_4 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line4
        yo "*sigh* I wasn’t… entirely lucky during my first few years as a scoutmaster."

        voice audio.yoshinori_vs21_line5
        yo "More so, I should say that I wasn’t able to do my best in terms of handling my subordinates…"

        show cg yoshinori1_5 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line6
        yo "An unfortunate event took place last year in this camp… It wasn’t my best performance as a scoutmaster…"

        voice audio.yoshinori_vs21_line7
        yo "I’m talking about destruction of property, vandalism, and violence…"

        show cg yoshinori1_6 with Dissolve(0.25)
        voice audio.keitaro_vs21_line2
        k "That sounds very serious…"
        voice audio.keitaro_vs21_line3
        k "How did it end up like that? Especially in a place like this?"

        show cg yoshinori1_7 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line8
        yo "Well… Let’s just say that the campers last year had a hard time getting along with each other."

        voice audio.yoshinori_vs21_line9
        yo "They were always fighting, making trouble and they heeded no authority… "

        voice audio.yoshinori_vs21_line10
        yo "I wanted to try to make them all get along with each other…"

        show cg yoshinori1_8 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line11
        yo "So, I've organized a huge team building activity for them…"

        voice audio.yoshinori_vs21_line12
        yo "I thought a friendly competition would get them to interact with one another nicely."

        show cg yoshinori1_9 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line13
        yo "Turns out it was the opposite of what I expected…"

        voice audio.yoshinori_vs21_line14
        yo "The winning team refused to share their prize to each member… While the losing team did not exhibit any sportsmanship…"

        voice audio.yoshinori_vs21_line15
        yo "They ended up seriously hurting each other…"

        voice audio.keitaro_vs21_line4
        k "That’s terrible…"

        show cg yoshinori1_5 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line16
        yo "It didn’t stop there. It had gotten worse with each passing day."

        voice audio.yoshinori_vs21_line17
        yo "Everyone just started hating and blaming each other."

        voice audio.yoshinori_vs21_line18
        yo "No one took the activities seriously and instead spent their time on delinquency."

        show cg yoshinori1_10 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line19
        yo "I only have myself to blame… I’m the leader. I should have been more responsible."

        voice audio.yoshinori_vs21_line20
        yo "Even with all those years of my experience, I was not able to execute my tasks properly."

        show cg yoshinori1_11 with Dissolve(0.25)
        voice audio.keitaro_vs21_line5
        k "B-But... Everything’s alright now, isn’t it? I’ve heard from Scoutmaster Yuri!"

        show cg yoshinori1_12 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line21
        yo "I’m sorry, Keitaro. But it’s not."

        show cg yoshinori1_13 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line22
        yo "The effects of last year’s incident were so big that… negative rumors about the camp have spread all throughout the city."

        voice audio.yoshinori_vs21_line23
        yo "I ruined the good name of Camp Buddy…"

        show cg yoshinori1_8 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line24
        yo "Most of the campers were either injured or bullied, forcing them to be sent back home… "

        voice audio.yoshinori_vs21_line25
        yo "All of the staff and other scoutmasters resigned too because of that fiasco."

        show cg yoshinori1_14 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line26
        yo "*sigh* You must be wondering why I’m not fired yet."

        voice audio.keitaro_vs21_line6
        k "..."

        show cg yoshinori1_15 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line27
        yo "It’s all thanks to Yuri. She’s a very close friend of mine."

        voice audio.yoshinori_vs21_line28
        yo "She was kind enough to ask her dad to give me this one last chance to run the camp."

        show cg yoshinori1_16 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line29
        yo "Sir Goro agreed on the condition that Yuri would accompany me to complete the program for the last batch this summer."

        show cg yoshinori1_10 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line30
        yo "After that… Camp Buddy will be closed for good."

        show cg yoshinori1_17 with Dissolve(0.25)
        voice audio.keitaro_vs21_line7
        k "Closed…?!"

        show cg yoshinori1_18 with Dissolve(0.25)
        voice audio.keitaro_vs21_line8
        k "Is there anything we can do to stop it?"

        show cg yoshinori1_5 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line31
        yo "Well… there is something… "

        show cg yoshinori1_6 with Dissolve(0.25)
        voice audio.keitaro_vs21_line9
        k "What is it, sir?"

        show cg yoshinori1_5 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line32
        yo "If only I could prove to him that I can do better as a scoutmaster, maybe Sir Goro would reconsider closing the camp."

        show cg yoshinori1_19 with Dissolve(0.25)
        voice audio.keitaro_vs21_line10
        k "We can do that! Just tell us what we have to do!"

        show cg yoshinori1_5 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line33
        yo "But… it’s very irresponsible of me to burden you and everyone with this matter. This duty is mine alone to carry!"

        show cg yoshinori1_20 with Dissolve(0.25)
        voice audio.keitaro_vs21_line11
        k "Don’t say that, Scoutmaster Yoshi!"

        voice audio.keitaro_vs21_line12
        k "Everyone needs to do their part too! After all, we’re a family here, right?"

        voice audio.keitaro_vs21_line13
        k "I will do my best and get everyone to work as a team!"

        show cg yoshinori1_9 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line34
        yo "Oh, Keitaro… I wish it was really that easy…"

        voice audio.yoshinori_vs21_line35
        yo "Scouts today are just not as interested as they used to anymore…"

        show cg yoshinori1_21 with Dissolve(0.25)
        voice audio.keitaro_vs21_line14
        k "Don’t worry, sir! We’ll think of something! I’m sure of it!"

        show cg yoshinori1_22 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line36
        yo "Hehe… You’re one optimistic boy, Keitaro…"

        voice audio.yoshinori_vs21_line37
        yo "This camp could really use a person like you."

        voice audio.yoshinori_vs21_line38
        yo "Even with just a week of your stay here, you have made a lot of progress with the people around you."

        show cg yoshinori1_23 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line39
        yo "Your unwavering determination to create special bonds is what this place needs."

        show cg yoshinori1_24 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line40
        yo "You remind me a lot of how I used to be."

        voice audio.keitaro_vs21_line15
        k "Scoutmaster Yoshi…"

        show cg yoshinori1_9 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line41
        yo "But… I really am on a stump lately… I don’t know what I should do… "

        voice audio.yoshinori_vs21_line42
        yo "I’m feeling anxious about Sir Goro staying here to observe my progress. One small mistake from me could be the end of this camp…"

        show cg yoshinori1_5 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line43
        yo "I need to do something to make him think that this camp is really worth continuing."

        show cg yoshinori1_7 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line44
        yo "I’m really embarrassed to ask you this but… Do you have any ideas, Keitaro?"

        voice audio.keitaro_vs21_line16
        k "Umm…"

        show cg yoshinori1_2 with Dissolve(0.25)
        voice audio.keitaro_vs21_line17
        k "How about we take advantage of the fact that Sir Goro is here?"

        show cg yoshinori1_21 with Dissolve(0.25)
        voice audio.keitaro_vs21_line18
        k "M-Maybe you can still make use of the obstacle course you prepared for us...!"

        voice audio.keitaro_vs21_line19
        k "Let’s have a teambuilding activity again! A friendly competition!"

        show cg yoshinori1_25 with Dissolve(0.25)
        voice audio.keitaro_vs21_line20
        k "I’m sure if Sir Goro sees us work together, he might reconsider about closing the camp, right?"

        show cg yoshinori1_26 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line45
        yo "You mean… Do what I did back then? Isn’t that kind of… risky?"

        voice audio.yoshinori_vs21_line46
        yo "And what if the other campers don’t participate…?"

        show cg yoshinori1_27 with Dissolve(0.25)
        voice audio.keitaro_vs21_line21
        k "You told me the main reason why that incident happened was because everyone had no teamwork or sportsmanship at all."

        voice audio.keitaro_vs21_line22
        k "Do you see that kind of relationship among us too?"

        show cg yoshinori1_28 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line47
        yo "W-Well… No, I don’t."

        voice audio.yoshinori_vs21_line48
        yo "B-But… It’s not just about that… I don’t know if I’m able to do my part so far."

        voice audio.keitaro_vs21_line23
        k "I know I haven’t been here long enough to say this but…"

        $ renpy.music.stop(channel='music', fadeout = 2.0)

        show cg yoshinori1_29 with Dissolve(0.25)
        voice audio.keitaro_vs21_line24
        k "Thanks to Camp Buddy…"
        $ shuffle_menu()
        $ working = False
        menu:
            k "Thanks to Camp Buddy…{fast}"
            "I enjoyed memorable experiences!":
                show cg yoshinori1_21 with Dissolve(0.25)
                $ working = True
                play music fireside loop
                $ score_hiro += 1
                voice audio.keitaro_vs21_line25a
                k "I enjoyed unforgettable moments and experiences with my friends!"
            "I met new people and made plenty of friends!":
                show cg yoshinori1_21 with Dissolve(0.25)
                $ working = True
                play music fireside loop
                $ score_hunter += 1
                voice audio.keitaro_vs21_line25b
                k "I was able to meet new people and even become friends with them!"
            "I learned to understand other people better!":
                show cg yoshinori1_21 with Dissolve(0.25)
                $ working = True
                play music fireside loop
                $ score_yoichi += 1
                voice audio.keitaro_vs21_line25c
                k "I learned to understand other people despite our differences from one another!"
            "I am becoming a better person each day!":
                show cg yoshinori1_21 with Dissolve(0.25)
                $ working = True
                play music fireside loop
                $ score_natsumi += 1
                voice audio.keitaro_vs21_line25d
                k "I’m becoming a better person with each passing day!"
        show cg yoshinori1_25 with Dissolve(0.25)
        voice audio.keitaro_vs21_line26
        k "I owe it to the activities that you and Scoutmaster Yuri gave us!"

        voice audio.keitaro_vs21_line27
        k "We’ve definitely gotten closer to each other! I’m sure everyone feels the same!"

        voice audio.yoshinori_vs21_line49
        yo "Really…?"

        show cg yoshinori1_21 with Dissolve(0.25)
        voice audio.keitaro_vs21_line28
        k "We’re very lucky to have a scoutmaster like you, sir! Please don’t ever doubt yourself because you’re the person we look up to here!"

        voice audio.keitaro_vs21_line29
        k "Your actions as a leader will reflect on how your followers will act."

        show cg yoshinori1_29 with Dissolve(0.25)
        voice audio.keitaro_vs21_line30
        k "If you’re sad, everyone will feel the same."

        show cg yoshinori1_25 with Dissolve(0.25)
        voice audio.keitaro_vs21_line31
        k "A buddy always shows a bright smile on his face!"

        show cg yoshinori1_30 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line50
        yo "Hahaha! That’s the buddy law number three!"

        show cg yoshinori1_31 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line51
        yo "You’re right, Keitaro! I cannot just sulk here and hope everything to go well."

        show cg yoshinori1_32 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line52
        yo "All of you are counting on me to have a great and memorable summer in this camp!"

        show cg yoshinori1_33 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line53
        yo "I will give my best no matter what happens from now on!"

        show cg yoshinori1_34 with Dissolve(0.25)
        voice audio.yoshinori_vs21_line54
        yo "Yuri was right about you. You really are something!"

        scene bg_campsite_night_lightsoff with fade
        show keitaro_camp at left
        show keitaro normal1 at left
        show yoshinori_camp2 at right
        show yoshinori normal1 at right

        $ renpy.pause (1.0, hard=True)

        show hunter_camp at center
        show hunter talking2 at center
        with dissolve
        voice audio.hunter_v_keitaro2
        hu "Keitaro? Everyone’s looking for you in the mess ha—"

        hide hunter_camp
        hide hunter talking2
        show hunter2_camp at center
        show hunter2 surprised1 at center
        voice audio.hunter_v_yoshinori4
        hu "Oh, Scoutmaster Yoshi…"
        hu "I’m sorry… Did I interrupt something?"

        show yoshinori smile1 at right
        voice audio.yoshinori_v_hunter1
        yo "Not at all, Hunter! "
        yo "Please go ahead and have your dinner, Keitaro. Your friends are waiting!"

        show keitaro smile1 at left
        voice audio.keitaro_v_goodbye3
        k "Yes, Scoutmaster Yoshi! See you again!"

        hide keitaro_camp
        hide keitaro smile1
        hide hunter2_camp
        hide hunter2 surprised1
        with dissolve

        show yoshinori compassion2 at right
        yo "..."

        show yuri_camp at left
        show yuri smile1 at left
        with dissolve

        voice audio.yuri_v_amazed1
        yu "Very good, Yoshi! I’m impressed!"

        show yoshinori surprised3 at right
        voice audio.yoshinori_v_yuri2
        yo "Y-Yuri! H-How long have you been there?"

        show yuri compassion2 at left
        voice audio.yuri_v_suspicious1
        yu "Long enough to make me and Aiden worry where you went."
        yu "Though, I’ve never seen you talk to your scouts like that."

        show yoshinori sigh2 at right
        voice audio.yoshinori_v_sigh2
        yo "I guess I just haven’t been able to vent all my frustrations lately… "

        show yoshinori sad3 at right
        yo "I was reminded why I wanted this job in the first place. I guess I have Keitaro to thank for that."

        show yoshinori compassion1 at right
        voice audio.yoshinori_v_countonme1
        yo "His presence enough reaffirms why I should get back up on my feet."

        show yuri grin2 at left
        voice audio.yuri_v_giggle1
        yu "It’s quite ironic, don’t you think? A camp counselor receiving counsel from a camper."

        show yoshinori shy2 at right
        voice audio.yoshinori_v_suspicious2
        yo "Come on… Don’t tease me like that…"

        show yuri compassion3 at left
        voice audio.yuri_v_unimpressed1
        yu "I just think that’s one thing you haven’t had in your years as a scoutmaster."
        yu "A personal communication to the people you lead. "

        voice audio.yuri_v_celebrate1
        yu "I’m so proud of you for opening up to Keitaro like that."

        voice audio.yoshinori_v_gratitude1
        yo "Thanks, Yuri…"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()


        jump day8
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
