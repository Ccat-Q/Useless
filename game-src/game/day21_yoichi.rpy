label day21_yoichi:
    $ day = timeline_day21
    $ day_num = "Day 21"
    $ time = timeline_timeday
    $ location = location_office
    scene bg_office_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music camping_time loop

    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    show goro_camp at p4_2
    show goro talking8 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    voice audio.goro_v_agree3b
    g "Alright, we have gathered here today to discuss the camp’s future!"
    g "We’re all aware of the camp’s current situation. We have to make some changes around here if we want to keep this place open, and we need to make them fast."

    show goro confused1 at p4_2
    voice audio.goro_v_thinking2a
    g "The main problem is with the camp’s finances. With no sponsors to back us up, we are barely holding this place together with the funds we have in reserve."

    show aiden talking2 at p4_4
    voice audio.aiden_v_idea1
    a "Can’t we cut down on the bills or something? Maybe we can save some money on water or power!"

    show yuri talking2 at p4_1
    voice audio.yuri_v_conjunction5b
    yu "We’ve already lowered the electricity usage to the bare minimum. The cabins not in use don’t even have any power or water going into them, and all of the scouts already know to conserve."

    show goro confused2 at p4_2
    voice audio.goro_v_thinking1a
    g "Cutting down on expenses won’t solve this situation. We’re bound to close down if we don’t get a new investor."

    show yoshinori talking6 at p4_3
    voice audio.yoshinori_v_agree1a
    yo "You’re right, sir. With minimal funds, we’ll be struggling with our monthly bills and we may not be able to provide a variety of activities for our campers in the future."

    show goro talking7 at p4_2
    voice audio.goro_v_agree5
    g "Precisely. If we settle for fewer, half-hearted activities, campers will only lose interest."

    show yuri thinking1 at p4_1
    voice audio.yuri_v_thinking2
    yu "And with less interest in the camp, we’d have fewer and fewer enrollees…"

    hide aiden_camp
    hide aiden talking2
    show aiden2_camp at p4_4
    show aiden2 sad4 at p4_4
    voice audio.aiden_v_sympathy1
    a "And with fewer enrollees… we won’t even have the budget to pay our bills… We’ll run out of funds eventually and…"

    show goro sad6 at p4_2
    voice audio.goro_v_agree6
    g "That’s right. We’ll be bankrupt."

    show aiden2 sad1 at p4_4
    voice audio.aiden_v_scared1
    a "Isn’t there anything we can do then? Don’t you have investor friends, Gramps?!"

    show yoshinori sad2 at p4_3
    voice audio.yoshinori_v_aiden2
    yo "Aiden, it doesn’t work like that… Investing in a place like Camp Buddy means a lot of money."

    show goro talking1 at p4_2
    voice audio.goro_v_conjunction3c
    g "In addition, persuading an investor might be out of the question right now, considering our reputation and the recent shutdown of our two other branches."

    show yoshinori confused2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "How about we focus instead on getting more recruits for the next summer while we look for probable investors? "
    yo "I’m sure if we gather enough enrollees, the funds will allow us to run the camp for another year. We can keep it running like that until we find an investor."

    show goro talking2 at p4_2
    voice audio.goro_v_agree2a
    g "That is the only option we have given the circumstances."
    g "But then again, based on this year’s statistics, the amount of enrollees has dropped significantly."

    show goro confused2 at p4_2
    voice audio.goro_v_thinking1b
    g "How can we possibly turn that around?"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_idea2
    yo "I have an idea, sir."
    yo "How about we overhaul the current camp setup?"

    voice audio.yoshinori_v_conjunction8e
    yo "We can improve our existing facilities and conceptualize new activities, and on top of that, we make a full-blown ad campaign to generate publicity for Camp Buddy!"

    show yuri confused2 at p4_1
    voice audio.yuri_v_question2
    yu "Isn’t that too risky, Yoshi..? Using the only funds we have left on something that might not work?"

    show goro talking2 at p4_2
    voice audio.goro_v_agree5
    g "That is true, dear. Although, I believe it’s a risk worth taking."

    hide aiden2_camp
    hide aiden2 sad1
    show aiden_camp at p4_4
    show aiden talking2 at p4_4
    voice audio.aiden_v_agree5d
    a "Yeah...! If we don’t take this chance, we’ll be forced to close down, anyway! So, why not go all out now?"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p4_3
    show yoshinori2 talking3 at p4_3
    voice audio.yoshinori_v_disagree2
    yo "We don’t have to use up all our reserved funds! I was going to suggest that we have some sort of fundraising campaign!"
    yo "We could get the community involved to help out the camp!"

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_2
    show goro2 talking2 at p4_2
    voice audio.goro_v_question1
    g "You can’t be serious, Yoshinori. Everyone in town has heard the rumors about the camp."

    show goro2 angry7 at p4_2
    voice audio.goro_v_cocky1
    g "They’ll laugh in our faces when we ask them for help, and I can’t blame them!"
    g "This was a bad idea… I shouldn’t have dragged you all into this as well."

    show yoshinori2 talking6 at p4_3
    voice audio.yoshinori_v_goro8
    yo "W-Wait, sir! You shouldn’t have to shoulder this burden alone!"
    yo "Everyone needs to do their part too! After all, we're a family here, remember?"

    hide yoshinori2_camp
    hide yoshinori2 talking6
    show yoshinori_camp at p4_3
    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_aimforbest1
    yo "We just need to do our best and get everyone to work as a team."

    hide goro2_camp
    hide goro2 angry7
    show goro_camp at p4_2
    show goro confused1 at p4_2
    voice audio.goro_v_confused2a
    g "Then tell me… Just how do you plan to carry out this fundraising campaign?"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_conjunction1
    yo "We can go door to door! Our scouts can participate in these activities as well! Together, we’ll get people to support the camp!"

    hide goro_camp
    hide goro confused1
    show goro2_camp at p4_2
    show goro2 surprised1 at p4_2
    voice audio.goro_v_insult1a
    g "Y-You’ve got to be kidding me! Can we really stoop so low?! It’s humiliating to go door to door and beg!"

    show yuri talking1 at p4_1
    voice audio.yuri_v_conjunction5a
    yu "Actually, Dad, it’s not that uncommon. There are quite a few organizations that go around town asking for help from the general public!"
    yu "And besides, it wouldn’t just be to earn donations – we could also spread information about the camp to the community to draw in more recruits!"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_agree4a
    yo "That’s right, Yuri! We can make some flyers like we used to do! If I remember correctly, most of our enrollees this year only joined the camp thanks to those old flyers!"

    show goro2 talking4 at p4_2
    voice audio.goro_v_confused3a
    g "But hiring someone to produce new flyers… that would be even more expensive! We’d just be sinking money into something without a guaranteed pay-off…"

    show yuri confident2 at p4_1
    voice audio.yuri_v_disagree1a
    yu "That’s not true, Dad! We have lots of campers here who are quite talented and would be more than happy to participate in making some posters!"
    yu "In fact, I believe Mr. Springfield and Mr. Fitzpatrick would both be excited to have an art project to work on!"

    show aiden talking1 at p4_4
    voice audio.aiden_v_idea1
    a "Oh, and I could make some baked goods to sell! Everybody loves a good cookie or cupcake~"

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at p4_4
    show aiden2 grin2 at p4_4
    voice audio.aiden_v_unsure3b
    a "What better way to wash out the bad taste of our old reputation than with sweets?"

    hide goro2_camp
    hide goro2 talking4
    show goro_camp at p4_2
    show goro talking8 at p4_2
    voice audio.goro_v_worry1a
    g "I’m still not sure…"
    g "These are time-consuming tasks, and I don’t know if I can organize them all alone…"

    hide aiden2_camp
    hide aiden2 grin2
    show aiden_camp at p4_4
    show aiden talking2 at p4_4
    voice audio.aiden_v_response2
    a "You’re not alone, Gramps! We’re your loyal scoutmasters, here to support you!"

    show yuri talking1 at p4_1
    voice audio.yuri_v_excited5
    yu "You can leave announcing the activities to me and Aiden, Dad! I’m sure they’ll all be thrilled to help!"
    yu "This is exciting! Come on, Aiden! Let’s go gather the scouts now!"

    show yuri_camp at right
    show yuri normal1 at right
    with move

    hide aiden_camp
    hide aiden talking2
    show aiden2_camp at p4_4
    show aiden2 surprised5 at p4_4
    voice audio.aiden_v_surprised4b
    a "W-Whoa!"

    hide yuri_camp
    hide yuri normal1
    hide aiden2_camp
    hide aiden2 surprised5
    with moveoutright

    show goro_camp at left2
    show goro sigh2 at left2
    show yoshinori_camp at right2
    show yoshinori talking1 at right2
    with move

    hide goro_camp
    hide goro sigh2
    show goro2_camp at left2
    show goro2 surprised4 at left2
    voice audio.goro_v_yuri7
    g "Y-Yuri-!"

    show yoshinori serious1 at right2
    yo "..."

    show goro2 angry7 at left2
    voice audio.goro_v_ignored1
    g "*ehem*"
    g "I’ll be focusing on scouting potential investors while you are all busy!"

    hide yoshinori_camp
    hide yoshinori serious1
    show yoshinori2_camp at right2
    show yoshinori2 excited1 at right2
    voice audio.yoshinori_v_compliment1b
    yo "That’s a great idea, sir! I can begin upgrading some of the camp’s facilities in the meantime! "
    yo "You can leave all the supervision work to me! You don’t have to worry about this at all, sir!"

    show goro2 talking2 at left2
    voice audio.goro_v_expectation3
    g "Alright, Yoshinori. I’m counting on you. You’re dismissed!"

    hide yoshinori2_camp
    hide yoshinori2 excited1
    show yoshinori_camp at right2
    show yoshinori talking1 at right2
    voice audio.yoshinori_v_agree5b2
    yo "Yes, sir!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show goro2_camp at center
    show goro2 smile1 at center
    with move

    voice audio.goro_v_impressed2a
    g "You’ve really grown to be such a dependable leader, Yoshinori."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music warm_touch loop
    play bgsound birds loop

    show aiden_camp at left2
    show aiden talking1 at left2
    show yuri_camp at right2
    show yuri normal1 at right2
    voice audio.aiden_v_goodmorning1a
    a "Rise and shine, sleepyheads! It’s time to get the day started!"

    show yuri talking1 at right2
    voice audio.yuri_v_agree1b
    yu "That’s right! We have a special activity planned for you all today!"

    show aiden_camp at left
    show aiden talking1 at left
    show yuri_camp at center
    show yuri talking1 at center
    with move

    show natsumi_sleep at right
    show natsumi talking2 at right
    with dissolve

    voice audio.natsumi_v_surprised1
    n "Oh! Good morning, Sir Aiden, Ms. Yuri!"
    n "I-I apologize, we must have overslept this morning!"

    show yuri talking1 at center
    voice audio.yuri_v_agree2a
    yu "That’s alright, Natsumi! Go and wake everyone up then gather them in the mess hall."
    yu "We’ll be on our way to go and wake the other scouts as well, so don’t take too long, okay?"

    show natsumi talking1 at right
    voice audio.natsumi_v_agree1a
    n "Yes, ma’am!"

    hide aiden_camp
    hide aiden talking1
    hide yuri_camp
    hide yuri talking1
    with dissolve

    show natsumi_sleep at p4_1
    show natsumi talking4 at p4_1
    with move

    n "Everyone, it’s time to wake up! The scoutmasters have an activity planned for us!"

    show keitaro_sleep at p4_3
    show keitaro sigh1 at p4_3
    show hiro2_sleep at p4_2
    show hiro2 tired1 at p4_2
    with dissolve

    voice audio.keitaro_v_mnn1b
    k "Mnn…"

    voice audio.hiro_v_yawn1d
    hi "*yawn* What kind of activity, Natsumi?"

    hide natsumi_sleep
    hide natsumi talking1
    show natsumi2_sleep at p4_1
    show natsumi2 thinking3 at p4_1
    voice audio.natsumi_v_unsure1
    n "Well… To be honest, I’m not sure. The scoutmasters didn’t say!"

    show hunter_sleep at p4_4
    show hunter talking3 at p4_4
    with dissolve

    voice audio.hunter_v_greeting2
    hu "Good morning, everyone…"

    hide hiro2_sleep
    hide hiro2 tired1
    show hiro_sleep at p4_2
    show hiro talking1 at p4_2
    voice audio.hiro_v_surprised1a
    hi "Oh hey, Hunter! You’re up early too!"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_laugh4
    k "Wow, Hiro! Aren't you surprised by Hunter anymore?"

    hide hiro_sleep
    hide hiro talking1
    show hiro2_sleep at p4_2
    show hiro2 talking3 at p4_2
    voice audio.hiro_v_conjunction2b
    hi "Well.. we’ve been together for a few weeks now! I already got used to it!"

    hide natsumi_sleep
    hide natsumi laugh1
    show natsumi2_sleep at p4_1
    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_conjunction1
    n "Anyway, we should get changed into our uniforms now!"

    show hunter confused3 at p4_4
    voice audio.hunter_v_thinking2
    hu "What about Yoichi? He’s still sleeping over there."

    show natsumi2 surprised1 at p4_1
    voice audio.natsumi_v_surprised2
    n "Oh, right… "

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_compassion10
    k "You guys can go ahead! I can wake Yoichi up!"

    show hiro2 playful2 at p4_2
    voice audio.hiro_v_laugh2
    hi "Good luck waking up Wolfboy. He’s dead to the world as far as I can tell. Might as well let the scoutmasters catch him snoozing the day away, hehe~ "

    show hunter worry2 at p4_4
    voice audio.hunter_v_doubt2
    hu "If that happens, Natsumi will be the one to get in trouble. He was the one ordered to wake us up."

    hide natsumi2_sleep
    hide natsumi2 surprised1
    show natsumi_sleep at p4_1
    show natsumi talking2 at p4_1
    voice audio.natsumi_v_agree3a
    n "Yeah, Hunter’s right… But then again, me waking Yoichi up takes a miracle every time! I’ll leave it up to you, Keitaro!"

    show keitaro smile1 at p4_3

    k "Sure thing!"

    show natsumi talking4 at p4_1

    n "Alright then! We’ll go ahead and change. Catch up to us later, alright Keitaro?"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_agree5a
    k "Okay!"

    hide natsumi_sleep
    hide natsumi talking4
    hide hiro2_sleep
    hide hiro2 playful2
    hide hunter_sleep
    hide hunter worry2
    with dissolve

    show keitaro_sleep at center
    show keitaro talking1 at center
    with move

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… Let’s see…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene cg yoichi32_1 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop
    play bgsound birds loop

    voice audio.yoichi_vsy8_line1
    yi "Hnghhhkkk…"
    k "{i}(Wait a minute…. This seems familiar…){/i}"
    k "{i}(I remember the last time I woke Yoichi up… I almost lost control…){/i}"
    k "{i}(This time I should-){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(This time I should-){fast}{/i}"
        "Yell at him.":
            $ working = True
            $ score_yoichi -= 2
            voice audio.keitaro_vsy8_line1a
            k "Hey! Yoichi! Wake up!!!"

            show cg yoichi32_2 with Dissolve(0.25)
            voice audio.yoichi_vsy8_line2
            yi "H-Huh…? What…?"

            voice audio.yoichi_vsy8_line3
            yi "Oh, what do you want, Keitaro…?"

            voice audio.keitaro_vsy8_line2
            k "W-Well, it’s time to wake up. We have an activity! The scoutmasters said it’s gonna be extra special."

            show cg yoichi32_3 with Dissolve(0.25)
            voice audio.yoichi_vsy8_line4
            yi "Psh, they always say that. It’s just their lame excuse to get us pumped up."

            voice audio.keitaro_vsy8_line3
            k "Come on, we’re all gonna go together! All our friends are ready!"

            voice audio.yoichi_vsy8_line5
            yi "Chill out... Come lie down next to me and sleep for five more minutes."

            voice audio.keitaro_vsy8_line4
            k "We don’t have much time… "

            voice audio.yoichi_vsy8_line6
            yi "*sigh* Fineeee…."

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            play sound clotheschanging
            $ renpy.pause (1.0, hard=True)

            scene bg_cabin_day with fade
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound birds loop

            show yoichi2_naked_hard at left2
            show yoichi2 tired1 at left2
            show keitaro_sleep_blush1 at right2
            show keitaro panic1 at right2
            voice audio.keitaro_vsy8_line5
            k "WAH! Y-Yoichi! You weren’t wearing anything?! "

            show yoichi2 annoyed1 at left2
            voice audio.yoichi_vsy8_line7
            yi "Duh! Didn’t you know that the less you wear when you sleep, the bigger your dick gets?"

            show yoichi2 playful1 at left2
            voice audio.yoichi_vsy8_line8
            yi "And besides, you've seen this like a million times already!"

            show keitaro panic2 at right2
            voice audio.keitaro_vsy8_line6
            k "P-Please put on some clothes now! What if the others see you? A-And the scoutmasters might come back inside…"

            show yoichi2 tired2 at left2
            voice audio.yoichi_vsy8_line9
            yi "...Ugh."

            show keitaro shy1 at right2
            voice audio.keitaro_vsy8_line7
            k "Here are your clothes. Please put them on immediate—"

            jump day21_aftersxyoichi
        "Wake him up casually.":
            $ working = True
            $ score_yoichi -= 1
            k "{i}(Hmm… I guess I shouldn’t disturb his privacy.){/i}"
            k "{i}(I should just wake him up casually.){/i}"
            voice audio.keitaro_vsy8_line1b
            k "Hey~ Yoichi~ Wake up~"

            show cg yoichi32_2 with Dissolve(0.25)
            voice audio.yoichi_vsy8_line2
            yi "H-Huh…? What…?"

            voice audio.yoichi_vsy8_line3
            yi "Oh, what do you want, Keitaro…?"

            voice audio.keitaro_vsy8_line2
            k "W-Well, it’s time to wake up. We have an activity! The scoutmasters said it’s gonna be extra special."

            show cg yoichi32_3 with Dissolve(0.25)
            voice audio.yoichi_vsy8_line4
            yi "Psh, they always say that. It’s just their lame excuse to get us pumped up."

            voice audio.keitaro_vsy8_line3
            k "Come on, we’re all gonna go together! All our friends are ready!"

            voice audio.yoichi_vsy8_line5
            yi "Chill out... Come lie down next to me and sleep for five more minutes."

            voice audio.keitaro_vsy8_line4
            k "We don’t have much time… "

            voice audio.yoichi_vsy8_line6
            yi "*sigh* Fineeee…."

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            play sound clotheschanging
            $ renpy.pause (1.0, hard=True)

            scene bg_cabin_day with fade
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound birds loop

            show yoichi2_naked_hard at left2
            show yoichi2 tired1 at left2
            show keitaro_sleep_blush1 at right2
            show keitaro panic1 at right2
            voice audio.keitaro_vsy8_line5
            k "WAH! Y-Yoichi! You weren’t wearing anything?! "

            show yoichi2 annoyed1 at left2
            voice audio.yoichi_vsy8_line7
            yi "Duh! Didn’t you know that the less you wear when you sleep, the bigger your dick gets?"

            show yoichi2 playful1 at left2
            voice audio.yoichi_vsy8_line8
            yi "And besides, you've seen this like a million times already!"

            show keitaro panic2 at right2
            voice audio.keitaro_vsy8_line6
            k "P-Please put on some clothes now! What if the others see you? A-And the scoutmasters might come back inside…"

            show yoichi2 tired2 at left2
            voice audio.yoichi_vsy8_line9
            yi "...Ugh."

            show keitaro shy1 at right2
            voice audio.keitaro_vsy8_line7
            k "Here are your clothes. Please put them on immediate—"

            jump day21_aftersxyoichi
        "Take away his blanket.":
            $ working = True
            $ score_yoichi += 1
            k "{i}(Well, I don’t think it would hurt to take off that blanket.){/i}"
            k "{i}(Besides, he usually likes being woken up like that.){/i}"
        "Peek-a-dick.":
            $ working = True
            $ score_yoichi += 2
            k "{i}(Well, since nobody’s around, I guess it wouldn’t hurt to take a peek.){/i}"
            k "{i}(His morning wood is pretty much awake down there anyway!){/i}"
    show cg yoichi32_4 with Dissolve(0.25)
    k "{i}(Good morning-wood...! Why isn’t he wearing anything?! I thought he’d be at least in his undies!){/i}"
    voice audio.keitaro_vsy8_line8
    k "*gulp*"
    k "{i}(It’s twitching too…! W-What should I do…?!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(It’s twitching too…! W-what should I do…?!){fast}{/i}"
        "Gonna go nuts!":
            $ working = True
            $ score_yoichi += 1
            voice audio.keitaro_vsy8_line9b
            k "I’m gonna go nuts!"
            k "*reaches*"
        "Pull the lever!":
            $ working = True
            $ score_yoichi += 1
            voice audio.keitaro_vsy8_line9a
            k "Time to pull the lever!"
            k "*reaches*"
        "Early day bee jay!":
            $ working = True
            $ score_yoichi += 2
            voice audio.keitaro_vsy8_line9c
            k "Time for an early day bee jay~!"
            k "*takes a step closer*"
        "Ready for the meat seat!":
            $ working = True
            $ score_yoichi += 2
            k "How can I turn down front-row tickets to that meat seat?!"
            k "*takes a step closer*"

    show cg yoichi32_5 with Dissolve(0.25)
    voice audio.yoichi_vsy8_line10
    yi "H-Huh…?"

    voice audio.keitaro_vsy8_line10
    k "Y-Yoichi! I was just-"

    show cg yoichi32_6 with Dissolve(0.25)
    voice audio.yoichi_vsy8_line11
    yi "Hehe… I see what’s going on here…"

    voice audio.keitaro_vsy8_line11
    k "I uhh…"

    show cg yoichi32_7 with Dissolve(0.25)
    voice audio.yoichi_vsy8_line12
    yi "Pouncing on me so early in the morning... You sure are a naughty boy, aren’t you?"

    voice audio.keitaro_vsy8_line12
    k "W-Well… I was really just trying to wake you up, Yoichi."

    show cg yoichi32_8 with Dissolve(0.25)
    voice audio.yoichi_vsy8_line13
    yi "Haha! You’re a bad liar, Keitaro. I know exactly what you want. It’s written all over your face!"

    voice audio.yoichi_vsy8_line14
    yi "I can’t let you have all the fun, though."

    show cg yoichi32_9 with Dissolve(0.25)
    voice audio.yoichi_vsy8_line15
    yi "Come over here~ I’m kinda horny too, let’s get a quickie in!"

    voice audio.keitaro_vsy8_line13
    k "U-Umm…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    jump day21_aftersxyoichi

label day21_aftersxyoichi:
    show yoichi2_naked_hard at left
    show yoichi2 tired1 at left
    show keitaro_sleep_blush1 at center
    show keitaro panic1 at center
    with move

    show hiro_camp at right
    show hiro angry1 at right
    with dissolve

    voice audio.hiro_v_hey2
    hi "HEY!!!! Just what the hell do you think you’re doing, Wolfboy?!"

    show hiro angry3 at right
    voice audio.hiro_v_ugh2
    hi "I leave you guys for five minutes, and you’re already screwing around!"

    show yoichi2_naked_hard at p4_1
    show yoichi2 tired1 at p4_1
    show keitaro_sleep_blush1 at p4_2
    show keitaro panic1 at p4_2
    show hiro_camp at p4_3
    show hiro angry3 at p4_3
    with move

    show natsumi2_camp at p4_4
    show natsumi2 confused2 at p4_4
    with dissolve

    voice audio.natsumi_v_worry1c
    n "Hiro, what’s going o— OH MY GOD!"

    show natsumi2 angry1 at p4_4
    voice audio.natsumi_v_yoichi7
    n "YOICHI! PLEASE! How many times do I have to tell you not to sleep without any clothes?! "

    hide yoichi2_naked_hard
    hide yoichi2 tired1
    show yoichi_naked_hard at p4_1
    show yoichi annoyed1 at p4_1
    voice audio.yoichi_v_rush4c
    yi "Oh, come on. Don’t act all surprised! You’ve all seen this in the bathroom already!"

    hide natsumi2_camp
    hide natsumi2 angry1
    show natsumi_camp at p4_4
    show natsumi angry2 at p4_4
    voice audio.natsumi_v_disagree2
    n "I’m not surprised about that, Yoichi! What were you thinking, trying to violate Keitaro like that?!"

    show yoichi_naked_hard at p5_1
    show yoichi annoyed1 at p5_1
    show keitaro_sleep_blush1 at p5_2
    show keitaro panic1 at p5_2
    show hiro_camp at p5_3
    show hiro angry3 at p5_3
    show natsumi_camp at p5_4
    show natsumi angry2 at p5_4
    with move

    show hunter_camp at p5_5
    show hunter surprised1 at p5_5
    with dissolve

    voice audio.hunter_v_panic3
    hu "Oh, dear…"

    show natsumi_camp at p5_2
    show natsumi angry2 at p5_2
    show keitaro_sleep_blush1 at p5_3
    show keitaro panic1 at p5_3
    show hiro_camp at p5_4
    show hiro angry3 at p5_4
    with move

    voice audio.natsumi_v_rush2
    n "You need to get changed now. We have an activity, and you’re just fooling around!"

    show yoichi angry1 at p5_1
    voice audio.yoichi_v_hey2
    yi "H-Hey! Don’t touch me, Mr. Perfect!"

    hide yoichi_naked_hard
    hide yoichi angry1
    hide natsumi_camp
    hide natsumi angry2
    with moveoutleft

    show keitaro_sleep_blush1 at left
    show keitaro sigh1 at left
    show hiro_camp at center
    show hiro angry3 at center
    show hunter_camp at right
    show hunter sigh1 at right
    with move

    voice audio.hiro_v_hmph2
    hi "Hmph! You shouldn’t let Wolfboy convince you to do naughty things like that, Keitaro!"

    show keitaro shy2 at left
    voice audio.keitaro_v_hiro5
    k "I-It wasn’t like that, Hiro. I was only trying to wake him up…"

    hide hiro_camp
    hide hiro angry3
    show hiro2_camp at center
    show hiro2 annoyed3 at center
    voice audio.hiro_v_ugh2
    hi "From what I saw, you were trying to wake something else up! "

    show hiro2 sigh1 at center
    voice audio.hiro_v_sigh3a
    hi "*sigh* What happened to my best friend? Where’s the innocent Keitaro I used to know?"

    show hunter laugh2 at right
    voice audio.hunter_v_laugh2
    hu "Hehe. Noisy in the morning as usual."

    show hunter talking2 at right
    voice audio.hunter_v_rush2
    hu "I guess you should go and change too, Keitaro. We might be late for the assembly."

    show keitaro talking2 at left
    voice audio.keitaro_v_aah2
    k "A-Ah, you’re right, Hunter! I’ll get myself ready now!"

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
    play music camping_time loop

    show natsumi_camp at p5_1
    show natsumi talking4 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    voice audio.natsumi_v_rush2
    n "Come on! Hurry up and sit down, everyone! The scoutmasters are about to start!"
    n "I can’t believe we’re almost late!"

    hide natsumi_camp
    hide natsumi normal1
    hide hiro_camp
    hide hiro normal1
    hide keitaro_camp
    hide keitaro normal1
    hide hunter_camp
    hide hunter normal1
    hide yoichi2_camp
    hide yoichi2 normal1
    with dissolve

    show yuri_camp at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori talking3 at center
    show aiden_camp at right
    show aiden normal1 at right
    with dissolve

    voice audio.yoshinori_v_greeting2
    yo "Ahem. Attention, campers! We have an exciting activity for you today!"
    yo "This activity is especially for your fun and leisure, so I hope you all enjoy working with us today!"

    voice audio.yoichi_v_goodbye2
    yi "I’m out then! Later!"

    hide yoshinori_camp
    hide yoshinori talking3
    show yoshinori2_camp at center
    show yoshinori2 talking2 at center
    show yoshinori_sweat2 at center
    voice audio.yoshinori_v_yoichi2
    yo "W-Wait! Yoichi, y-you should help too!"

    show yuri sigh2 at left
    voice audio.yuri_v_sigh1
    yu "*sigh* Why don’t you just tell them the truth, Yoshi? Then I’m sure Mr. Yukimura’s attitude will change."

    hide yoshinori2_camp
    hide yoshinori2 talking2
    hide yoshinori_sweat2
    show yoshinori_camp at center
    show yoshinori sad2 at center
    voice audio.yoshinori_v_but2
    yo "But I don’t know if we should concern-"

    show aiden talking3 at right
    voice audio.aiden_v_hey1
    a "Hey, this morning weren’t you the one who said we shouldn’t hide things because we’re a family?"

    show yoshinori sigh2 at center
    voice audio.yoshinori_v_sigh1
    yo "*sigh* You’re right…"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_request2
    yo "Alright, campers! Listen up. We've gathered you here today because we need your help!"
    yo "Most of you aren't aware of it, and I didn't want to burden you with it... but..."

    show yoshinori sigh1 at center
    voice audio.yoshinori_v_sigh1
    yo "I regret to inform you all that Camp Buddy is in a tight situation... But after discussing it with your scoutmasters and our camp president, we've come up with a solution!"

    show yoshinori laugh1 at center
    voice audio.yoshinori_v_conjunction5a
    yo "We are all a big family here and every family should deal with their problems openly and together."
    yo "Thus we’ll be asking for all of your help to get the camp back on its feet!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_request2
    yo "We’ve decided to hold a fundraising activity and an advertisement campaign for all of you to participate in!"
    yo "We are doing this to promote the camp better and hopefully gather more recruits for next year!"

    show yoshinori talking3 at center

    yo "We’ll need all of you to participate in a variety of activities, ranging from making flyers and brochures, baking cookies, and going door to door around the local community. What do you all say?"

    hide yuri_camp
    hide yuri sigh2
    hide yoshinori_camp
    hide yoshinori talking3
    hide aiden_camp
    hide aiden talking3
    with dissolve

    show natsumi_camp at p5_1
    show natsumi grin1 at p5_1
    show hiro_camp at p5_2
    show hiro excited1 at p5_2
    show keitaro_camp at p5_3
    show keitaro excited1 at p5_3
    show hunter_camp at p5_4
    show hunter smile3 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.keitaro_v_happy2
    k "Guys! This is our chance to help the camp!"

    show natsumi excited1 at p5_1
    voice audio.natsumi_v_yeah1
    n "Y-You’re right, Keitaro! I’m so glad the scoutmasters are letting us work too!"
    n "We’ll get the chance to show the community all the excellent skills we’ve learned here while giving them the opportunity to give back at the same time!"

    show hunter excited1 at p5_4
    voice audio.hunter_v_compliment1c1
    hu "It sounds like something totally new to do as well… I’m sure this will be fun!"

    show hiro talking2 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Ohhh, maybe some new campers will see those flyers just like I did and decide to come!"

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh2
    k "Plus, it's a bunch of group activities! I can't wait to work on them with everyone!"

    hide natsumi_camp
    hide natsumi excited1
    hide hiro_camp
    hide hiro talking2
    hide keitaro_camp
    hide keitaro laugh2
    hide hunter_camp
    hide hunter excited1
    hide yoichi2_camp
    hide yoichi2 normal1
    with dissolve

    show yuri_camp at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori compassion3 at center
    show aiden_camp at right
    show aiden grin1 at right
    with dissolve

    voice audio.yoshinori_v_gratitude2
    yo "I am truly touched by all of your devotion to the camp, and your willingness to help us in our time of need!"
    yo "You’ve all grown to be such wonderful scouts, always smiling and working through difficult times!"

    show yoshinori laugh1 at center
    voice audio.yoshinori_v_laugh1
    yo "You must all think of Camp Buddy as a second home just like I have!"
    yo "Why, I remember when I was your ages-"

    show yuri thinking1 at left
    voice audio.yuri_v_yoshinori5
    yu "Yoshi? Maybe we should move on to the actual activities?"

    show yoshinori compassion3 at center
    voice audio.yoshinori_v_ignored1
    yo "Oh. Right!"

    show yoshinori talking1 at center
    voice audio.Yoshinori_v_conjunction1a
    yo "As I was saying earlier, there are a few different activities we will be performing to get ready for our fundraiser!"
    yo "I’ll be in charge of getting the word out to the public!"
    yo "We will be going door to door to promote Camp Buddy, handing out flyers to the community to better publicize our camp and gather potential enrollees for next year!"

    show yuri laugh2 at left
    voice audio.yuri_v_giggle2
    yu "I’ll be making the brochures with everyone who wants to be creative and help!"

    show aiden grin2 at right
    voice audio.aiden_v_atyourservice1
    a "And I’ll be hosting a little bake sale! Anyone with a keen cooking sense should come see me!"

    show yoshinori smile1 at center
    voice audio.yoshinori_v_thinking1
    yo "All of you are free to volunteer for any of the different programs you want to work with."

    voice audio.yoshinori_v_conjunction6a
    yo "Also, if you come up with an idea of your own that could help, don’t hesitate to speak to us! We’d love to hear them!"
    yo "Alright everyone, once you've decided which activity you want to do, please come to the appropriate scoutmaster to begin!"

    hide yoshinori_camp
    hide yoshinori smile1
    show yoshinori2_camp at center
    show yoshinori2 talking2 at center
    voice audio.yoshinori_v_goodbye3d
    yo "Dismissed!"

    hide yuri_camp
    hide yuri laugh2
    hide yoshinori2_camp
    hide yoshinori2 talking2
    hide aiden_camp
    hide aiden grin2
    with dissolve

    show natsumi2_camp at p5_1
    show natsumi2 normal1 at p5_1
    show hiro_camp at p5_2
    show hiro excited1 at p5_2
    show keitaro_camp at p5_3
    show keitaro excited2 at p5_3
    show hunter_camp at p5_4
    show hunter smile1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.keitaro_v_excited1
    k "This is exciting! There are so many different activities for us to try!!"
    k "What is everyone going to volunteer to work on?"

    show natsumi2 thinking2 at p5_1
    voice audio.natsumi_v_thinking3a
    n "I’m thinking of trying some of the advertising activities!"

    show hunter talking2 at p5_4
    voice audio.hunter_v_conjunction2a
    hu "Ms. Yuri mentioned something about art. I might volunteer for that…"

    show hiro laugh2 at p5_2
    voice audio.hiro_v_laugh2
    hi "I kinda got my eye on that bake sale, though!"

    show keitaro smile1 at p5_3
    voice audio.keitaro_v_laugh4
    k "I already knew that you were going for that one as soon as Sir Aiden said it."

    show hiro surprised1 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Oh, boy! This is gonna be so cool! I’ve never really sold anything I’ve cooked before~"

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p5_1
    show natsumi talking1 at p5_1
    voice audio.natsumi_v_impressed2
    n "Looks like Hiro can’t contain his excitement! I guess we’ll see each other again after we finish our activities for the day?"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree5a
    k "Sure thing, Natsumi! Good luck with your activities, everyone!"

    show natsumi smile1 at p5_1
    voice audio.natsumi_v_goodbye1
    n "We’ll be on our way then! Have fun, guys!"

    hide natsumi_camp
    hide natsumi smile1
    hide hiro_camp
    hide hiro laugh2
    hide hunter_camp
    hide hunter talking2
    with dissolve

    show keitaro_camp at left2
    show keitaro smile1 at left2
    show yoichi2_camp at right2
    show yoichi2 thinking2 at right2
    with move

    yi "..."

    hide keitaro_camp
    hide keitaro smile1
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_yoichi5
    k "How about you, Yoichi? Thought of an activity yet?"

    show yoichi2 angry3 at right2
    voice audio.yoichi_v_conjunction1e
    yi "Meh. None of those activities really sound that interesting."

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_thinking5a
    k "Hmm… Well, the scoutmasters said that we can do whatever we want to help…"

    show yoichi2 thinking2 at right2
    voice audio.yoichi_v_whatever1
    yi "Since I don’t know what to do, I’ll just help you with whatever you decide on. What did you wanna do anyway?"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "Since I don’t know what to do, I’ll just help you with whatever you decide on. What did you wanna do anyway?{fast}"
        "I don't mind anything as long as I'm with you.":
            $ working = True
            $ score_yoichi += 2
            hide keitaro2_camp
            hide keitaro2 talking2
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_compassion9
            k "I don’t mind any activity as long as I’m doing it with you!"

            show yoichi2 annoyed3 at right2
            voice audio.yoichi_v_annoyed2
            yi "Tch… There you go with your out-of-place, fluffy suck-ups again…"

            show keitaro laugh2 at left2
            voice audio.keitaro_v_well1
            k "Well, I’m just telling the truth! Haha!"
            k "Besides, I know you like it when I say stuff like that~"

            hide yoichi2_camp
            hide yoichi2 annoyed3
            show yoichi_camp_blush1 at right2
            show yoichi annoyed1 at right2
            voice audio.yoichi_v_disagree3
            yi "HELL NO!"

            show keitaro smile1 at left2
            voice audio.keitaro_v_laugh4
            k "Then why are you blushing? Hehe~"

            hide yoichi_camp_blush1
            hide yoichi annoyed1
            show yoichi_camp at right2
            show yoichi angry1 at right2
            voice audio.yoichi_v_rage3
            yi "S-Shut up…!"

            show keitaro_camp at left
            show keitaro smile1 at left
            show yoichi_camp at center
            show yoichi angry1 at center
            with move

            show yoshinori_camp at right
            show yoshinori talking1 at right
            with dissolve

            voice audio.yoshinori_v_campers1c
            yo "Hey there, boys! Planned anything for today’s activity yet?"
        "Let's continue where we left off earlier.":
            $ working = True
            $ score_yoichi += 2
            hide keitaro2_camp
            hide keitaro2 talking2
            show keitaro_camp at left2
            show keitaro playful1 at left2
            voice audio.keitaro_v_idea1
            k "Why don’t we finish what we started earlier?"

            show yoichi2 playful1 at right2
            voice audio.yoichi_v_hehe5
            yi "I’m all for it as long as you don’t mind everyone else watching us."

            show keitaro panic1 at left2
            voice audio.keitaro_v_surprised1
            k "W-Wah… That’s…"

            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_sarcastic1
            yi "That’s right; we’re surrounded by cockblockers here. I doubt we’ll get to have any legit ass-time without someone barging in. "

            show keitaro_camp at left
            show keitaro smile1 at left
            show yoichi2_camp at center
            show yoichi2 annoyed1 at center
            with move

            show yoshinori_camp at right
            show yoshinori talking1 at right
            with dissolve

            voice audio.yoshinori_v_campers1c
            yo "Hey there, boys! Planned anything for today’s activity yet?"

            show yoichi2 annoyed2 at center
            voice audio.yoichi_v_hah2
            yi "Heh… Told you so, Keitaro."
        "I haven't decided yet either.":
            $ working = True
            show keitaro2 awkward1 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm… Actually, I haven’t really decided yet either…"

            show keitaro2_camp at left
            show keitaro2 awkward1 at left
            show yoichi2_camp at center
            show yoichi2 thinking2 at center
            with move

            show yoshinori_camp at right
            show yoshinori talking1 at right
            with dissolve

            voice audio.yoshinori_v_campers1c
            yo "Hey there, boys! Planned anything for today’s activity yet?"
        "Let's just ditch this activity.":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro2_camp
            hide keitaro2 talking2
            show keitaro_camp at left2
            show keitaro playful1 at left2
            voice audio.keitaro_v_idea1
            k "Let’s just ditch this activity!"

            hide yoichi2_camp
            hide yoichi2 thinking2
            show yoichi_camp at right2
            show yoichi talking4 at right2
            voice audio.yoichi_v_conjunction1a1
            yi "Well…. I didn’t mean it like that! "

            show yoichi talking2 at right2
            voice audio.yoichi_v_unimpressed1
            yi "I’m sure you can just come up with something less boring! "

            show keitaro_camp at left
            show keitaro playful1 at left
            show yoichi_camp at center
            show yoichi talking2 at center
            with move

            show yoshinori_camp at right
            show yoshinori talking1 at right
            with dissolve

            voice audio.yoshinori_v_campers1c
            yo "Hey there, boys! Planned anything for today’s activity yet?"

    hide keitaro2_camp
    hide keitaro2 awkward3
    show keitaro_camp at left
    show keitaro talking2 at left
    voice audio.keitaro_v_yoshinori1
    k "A-Ah, Scoutmaster Yoshi…! We’re actually talking about that right now!"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_conjunction8a
    yo "Well, if you aren’t sure, how about you boys give me a hand going door-to-door?"

    voice audio.yoshinori_v_thinking1
    yo "None of the other scouts have approached me about that yet after all."

    hide yoichi_camp
    hide yoichi talking2
    hide yoichi angry1
    show yoichi2_camp at center
    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_sarcastic2
    yi "Duh! Why would anyone wanna go door to door, begging for money?! It’s dumb!"

    show yoshinori talking3 at right
    voice audio.yoshinori_v_yoichi1
    yo "Don’t say that, Yoichi! It’s not just asking for donations; it’s also promoting our beloved camp!"

    show yoichi2 annoyed2 at center
    voice audio.yoichi_v_annoyed2
    yi "Tch, it’s the same thing!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left
    show keitaro2 compassion3 at left
    voice audio.keitaro_v_well2
    k "W-Well, since Scoutmaster Yoshi is having trouble finding volunteers, why don’t we help him out, Yoichi?"

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at center
    show yoichi confused3 at center
    voice audio.yoichi_v_confused1
    yi "What?! Didn’t you listen to what I just said?"

    show keitaro2 talking2 at left
    voice audio.keitaro_v_well1
    k "Well, we can’t decide on what to do anyway, right?"

    show yoichi annoyed1 at center
    voice audio.yoichi_v_doubt4a
    yi "And you seriously wanna stoop to that level?!"

    voice audio.keitaro_v_rush3c
    k "Come on, Yoichi. I’m sure it won’t be that bad! I bet it’ll be a lot of fun! And besides, it’s good to try new things like you said~"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at center
    show yoichi2 annoyed3 at center
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh. Fine. I should’ve expected you’d manipulate me into doing something dumb again."

    show yoshinori talking1 at right
    voice audio.yoshinori_v_encourage1
    yo "That’s the spirit!"

    hide yoichi2_camp
    hide yoichi2 annoyed3
    show yoichi_camp at center
    show yoichi angry1 at center
    voice audio.yoichi_v_insult3
    yi "Don’t get so full of yourself, Sheriff Brokeback! I’m just doing this because Keitaro told me to."

    show yoshinori laugh2 at right
    voice audio.yoshinori_v_laugh1
    yo "Haha, well I guess I have Keitaro to thank for convincing you then!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at center
    show yoichi2 pout1 at center
    voice audio.yoichi_v_annoyed1
    yi "Tch. You’re both stupid. "

    hide yoshinori_camp
    hide yoshinori laugh2
    show yoshinori2_camp at right
    show yoshinori2 shy1 at right
    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at left
    show keitaro smile1 at left
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, since you two agreed to do this activity with me, let me just give you two a briefing about our door-to-door plans!"

    hide yoshinori2_camp
    hide yoshinori2 shy1
    show yoshinori_camp at right
    show yoshinori talking1 at right
    voice audio.yoshinori_v_confident1
    yo "I’ve made a report of how we’ll go about collecting the donations! Let’s go review it in the office!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_office_day with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show yoichi2_camp at left
    show yoichi2 tired1 at left
    show keitaro2_camp at center
    show keitaro2 normal1 at center
    show yoshinori_camp at right
    show yoshinori talking3 at right
    voice audio.yoshinori_v_whatmatters1
    yo "…It is our goal to ensure that our local summer program is utilized to its maximum potential!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_aimforbest2
    yo "We are aiming to increase our services and improve our amenities to pique the interests of people we’re able to reach!"
    yo "And with your support, we can afford to furnish our camp and make it into a welcoming place for all!"

    show keitaro_sweat2 at center
    show keitaro2 awkward1 at center
    k "..."

    show yoshinori talking2 at right
    voice audio.yoshinori_v_laugh2
    yo "That’s a simulation of the scripted recital we’ll present to our potential clients! Sounds great so far, right?"

    hide keitaro_sweat2
    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at center
    show keitaro panic2 at center
    voice audio.keitaro_v_aah2
    k "A-Ah… Yes, sir…"

    show yoshinori talking6 at right
    voice audio.yoshinori_v_conjunction3a
    yo "And with that goal in mind, we’ll tackle the information we gather from our superiors indicated in Article 1, Section 4, Clause 3."

    voice audio.yoshinori_v_panic1
    yo "Ahem… It is stated by the Federation of Unified Camping Boy Scouts or ‘FUCBoyS’ in short, that we follow certain guidelines for our intended excursion! "

    show yoshinori talking3 at right
    voice audio.yoshinori_v_conjunction6a
    yo "In simpler terms, we have been provided with guidelines and advice on how to execute our door-to-door advertisements properly."
    yo "There’s around thirty-five items on this list, and I shall explain each one briefly!"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_agree6a
    yo "Alright, item number one…"

    show keitaro_camp at left3
    show keitaro panic2 at left3
    with move

    hide keitaro_camp
    hide keitaro panic2
    show keitaro2_camp at left3
    show keitaro2 awkward2 at left3
    voice audio.keitaro_v_yoichi3
    k "Psst… H-Hey, Yoichi…"

    show yoichi2 angry1 at left
    voice audio.yoichi_v_what2
    yi "H-Huh…? W-What…?"

    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… Seriously? I’ve been sleeping for a good hour already, and this dork is still talking?"

    show keitaro2 awkward1 at left3
    voice audio.keitaro_v_agree2
    k "I... know… I don’t think we’ll get anything done at this rate… "

    show yoichi2 angry2 at left
    voice audio.yoichi_v_apology3
    yi "Hmph, I told you this is stupid. I already knew, from the moment he opened his mouth, that this was gonna take forever."

    show yoichi2 annoyed1 at left
    voice audio.yoichi_v_annoyed5b1
    yi "But nooo~ You told me to give him a chance."

    show keitaro2 angry1 at left3
    voice audio.keitaro_v_yoichi6
    k "Shh!! Quiet, Yoichi! Scoutmaster Yoshi might hear you…"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_agree6e
    yo "Alright! Moving on to item number two—"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at left
    show yoichi angry5 at left
    voice audio.yoichi_v_hey2
    yi "HEY, SHERIFF BROKEBACK!!!"

    show yoshinori confident1 at right
    voice audio.yoshinori_v_yoichi3
    yo "Oh, Yoichi? Do you have a question about the first item on the list from the FUCBoyS organization?"

    show yoichi angry1 at left
    voice audio.yoichi_v_lame2
    yi "I don’t give a shit about that list or your shitty hookup club! Let’s actually do something instead of just talking!"

    hide yoshinori_camp
    hide yoshinori confident1
    show yoshinori2_camp at right
    show yoshinori2 angry1 at right
    voice audio.yoshinori_v_panic2c
    yo "But briefing you is very important, Yoichi! You have to be equipped with this knowledge in order to properly convince people to help fund us!"

    show keitaro2_camp at center
    show keitaro2 awkward1 at center
    with move

    voice audio.keitaro_v_well2
    k "W-Well, sir… I think Yoichi has a point too… We really can’t afford to spend a lot of time on this…"
    k "I’m pretty sure we understand the situation of the camp and can come up with natural ways to persuade supporters!"

    hide yoshinori2_camp
    hide yoshinori2 angry1
    show yoshinori_camp at right
    show yoshinori thinking1 at right
    voice audio.yoshinori_v_thinking1
    yo "Hmm… I guess I agree with that…"

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at center
    show keitaro thinking2 at center
    voice audio.keitaro_v_unsure1
    k "M-Maybe you can brief us in a more summarized way…? Like giving us an idea of our priorities."

    show yoshinori talking3 at right
    voice audio.yoshinori_v_agree6d
    yo "Hmm… Alright... Umm…"

    show yoichi annoyed1 at left
    voice audio.yoichi_v_apology4
    yi "You have no clue what you’re doing, do you?"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_wait1
    yo "H-Hold on. My momentum just got cut off. I had this all planned out and—"

    show yoichi annoyed4 at left
    voice audio.yoichi_v_omg2
    yi "Oh, for god’s sake. Just tell us what we need to do!"

    voice audio.yoshinori_v_conjunction8a
    yo "W-Well, we aren’t just going door to door for donations. We need to be equipped with some materials that provide easily digestible information and some camp merchandise that reflects our productivity here."

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at left
    show yoichi2 annoyed1 at left
    voice audio.yoichi_v_annoyed5b1
    yi "Like those posters, ads, and cookies you mentioned this morning?"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at right
    show yoshinori2 excited1 at right
    voice audio.yoshinori_v_amazed3
    yo "Exactly, Yoichi! I’m impressed! You were actually listening to the briefing!"

    hide yoshinori2_camp
    hide yoshinori2 excited1
    show yoshinori_camp at right
    show yoshinori talking2 at right
    voice audio.yoshinori_v_thinking1
    yo "I will need you two to visit the other scoutmasters and scouts in their activities to gather as much information as we need! "

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at left
    show yoichi angry1 at left
    voice audio.yoichi_v_surprised2a
    yi "GAH! If you’d just said that in the first place, we wouldn’t have had to stand here and listen to your nonsense…"

    show keitaro talking1 at center
    voice audio.keitaro_v_yessir1b
    k "Yes, sir! You can count on us for that!"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at right
    show yoshinori2 talking1 at right
    voice audio.yoshinori_v_amazed2
    yo "Excellent! I’ll rely on you two, then!"

    show yoichi confused2 at left
    voice audio.yoichi_v_thinking1
    yi "And what are you gonna do while we’re at it?"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at right
    show yoshinori laugh2 at right
    voice audio.yoshinori_v_laugh1
    yo "Hehe, well I have an idea in mind already! I’ll get that ready and surprise you guys with it when you get back!"

    show yoichi annoyed3 at left
    voice audio.yoichi_v_annoyed2
    yi "Tch. You better not be slacking while we work our asses off! I’ll bail out if you do!"

    hide yoshinori_camp
    hide yoshinori laugh2
    show yoshinori2_camp at right
    show yoshinori2 talking1 at right
    voice audio.yoshinori_v_disagree1
    yo "Of course not! This activity was my idea after all, so it is my responsibility to make it successful!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at right
    show yoshinori talking3 at right
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, here's a sheet for you to fill out with all the info you'll gather!"

    show keitaro talking1 at center
    voice audio.keitaro_v_gratitude2
    k "Thank you, Scoutmaster Yoshi! I'll make sure to take as many notes as I can while we talk with everyone! "

    show keitaro excited2 at center
    voice audio.keitaro_v_excited2
    k "This is so exciting! Isn’t it, Yoichi?"

    hide yoichi_camp
    hide yoichi annoyed3
    show yoichi2_camp at left
    show yoichi2 angry1 at left
    voice audio.yoichi_v_confused1
    yi "How do you still think this is fun…? Let’s just go already before Sheriff starts blabbering again."

    show yoichi2_camp at p5_1
    show yoichi2 annoyed1 at p5_1
    show keitaro_camp at p4_2
    show keitaro excited2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking3 at p4_3
    with move

    voice audio.yoshinori_v_keitaro1
    yo "Oh, by the way, Keitaro. I wanted to ask you something before you go."

    hide keitaro_camp
    hide keitaro excited2
    show keitaro2_camp at p4_2
    show keitaro2 thinking3 at p4_2
    voice audio.keitaro_v_yoshinori3
    k "Oh, sure thing! What is it, sir? "

    show yoshinori talking5 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "Actually, this is unrelated to the activity today."
    yo "I just happened to be chatting with Yuri, and she mentioned that she gave you a journal, correct?"

    hide keitaro2_camp
    hide keitaro2 thinking3
    show keitaro_camp at p4_2
    show keitaro talking2 at p4_2
    voice audio.keitaro_v_yessir1a
    k "Oh yes, sir! I’ve been writing all of my different experiences from the camp in it! "
    k "I’m really loving being able to put stories down with the pictures I take!"

    show yoshinori amazed1 at p4_3
    voice audio.yoshinori_v_impressed4
    yo "That’s great! I wish I would have thought about that when I was a scout!"

    show yoshinori compassion1 at p4_3
    voice audio.yoshinori_v_apology1
    yo "I apologize if this is imposing on you, but do you mind if I could read your journal at some point?"
    yo "I’d love to see your thoughts on all of the camp’s activities so far, and maybe use them to make your next year even better! "

    show yoshinori compassion2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "I was thinking it could be useful as some sort of feedback on my performance as a scoutmaster! I really want to grow more as a leader!"

    show keitaro surprised1 at p4_2
    voice audio.keitaro_v_surprised7
    k "Eh?! You really wanna read my journal, Scoutmaster Yoshi?"

    show yoshinori grin1 at p4_3
    voice audio.yoshinori_v_agree4a
    yo "That's right! I’m sure it’ll be really helpful when planning for next year’s activities!"

    show keitaro excited1 at p4_2
    voice audio.keitaro_v_sure2
    k "I-I’d love to show you!! I’ve been recording everything, ever since the day I got the journal!"

    show keitaro talking3 at p4_2
    voice audio.keitaro_v_but2
    k "Although I haven’t been able to update it lately because of all that’s happened lately and me getting sick… "
    k "Is it alright if I add some new stories to it first before I let you borrow it?"

    hide yoshinori_camp
    hide yoshinori grin1
    show yoshinori2_camp at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_agree2a
    yo "Oh, certainly! I’d love to see an up-to-date version!"

    show yoshinori2 grin1 at p4_3
    voice audio.yoshinori_v_gratitude1
    yo "Thank you for being so willing to share, Keitaro!"

    show keitaro excited1 at p4_2
    voice audio.keitaro_v_excited3
    k "Of course, Scoutmaster Yoshi! I’m really excited for you to read it!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_1
    show yoichi confused3 at p5_1
    voice audio.yoichi_v_rush2
    yi "Are you guys gonna keep yapping over there or are we gonna start moving? Let’s get this over with!"

    hide yoshinori2_camp
    hide yoshinori2 grin1
    show yoshinori_camp at p4_3
    show yoshinori laugh1 at p4_3
    voice audio.yoshinori_v_laugh3
    yo "Haha, it looks like Yoichi has run out of patience – you guys had better go ahead."

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree5c
    k "Right! See you soon, sir!"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_happy4b2
    yo "Have fun and good luck with your activity!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu

    show taiga_camp at center
    show taiga surprised1 at center
    voice audio.taiga_v_rage3
    t "…Oh, crap. They’re coming...!"

    hide taiga_camp
    hide taiga surprised1
    with dissolve

    show yoichi_camp at left2
    show yoichi annoyed1 at left2
    show keitaro_camp at right2
    show keitaro confused3 at right2
    with dissolve

    voice audio.keitaro_v_thinking5a
    k "Who do you think we should ask first—"

    show yoichi sniff1 at left2
    voice audio.yoichi_v_sniff1
    yi "*sniff* *sniff*"

    hide keitaro_camp
    hide keitaro confused3
    show keitaro2_camp at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_surprised6
    k "W-What’s wrong? You smell something?"

    hide yoichi_camp
    hide yoichi sniff1
    show yoichi2_camp at left2
    show yoichi2 angry1 at left2
    voice audio.yoichi_v_rush2
    yi "I-It’s nothing… Let’s go."

    show keitaro2 talking2 at right2
    voice audio.keitaro_v_thinking5a
    k "Hmm… Maybe it’s just coming from the mess hall, Yoichi. We can go there first if you’re feeling hungry."

    show yoichi2 talking4 at left2
    voice audio.yoichi_v_disagree2
    yi "Nah, I’m good. "

    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_hah1
    yi "Besides, it looks like our first target is right over there, anyway. "

    show yoichi2_camp at p7_1d
    show yoichi2 annoyed1 at p7_1d
    show keitaro2_camp at p7_2d
    show keitaro2 talking2 at p7_2d
    with move

    show natsumi2_camp at p7_5d
    show natsumi2 serious1 at p7_5d
    show seto_camp at p7_6d
    show seto normal2 at p7_6d
    show lee_camp at p7_7d
    show lee angry1 at p7_7d
    with dissolve

    play music adventure loop
    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p7_2d
    show keitaro talking2 at p7_2d
    voice audio.keitaro_v_oh3
    k "Oh, right! Let’s go ask them first!"

    show lee angry3 at p7_7d
    voice audio.lee_v_cut1a4
    l "Cut!!!! "
    l "Natsumi! You are supposed to move precisely twenty centimeters with each step before you enter a scene!"

    show natsumi2 confused2 at p7_5d
    voice audio.natsumi_v_confused2b
    n "D-Does it really matter if I move exactly that much…?"

    show lee talking2 at p7_7d
    voice audio.lee_v_agree1c
    l "Of course, it does! Viewers will immediately notice the inconsistency and be perturbed by your errors!"
    l "We need to redo the shot!"

    show natsumi2 sigh2 at p7_5d
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    show keitaro talking1 at p7_2d
    voice audio.keitaro_v_natsumi1
    k "Hey, Natsumi! What are you guys up to?"

    show natsumi2_camp at p7_3d
    show natsumi2 talking1 at p7_3d
    with move

    voice audio.natsumi_v_greeting2
    n "Oh hello, you two! We’re actually working on our own advertisement for the campaign!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p7_1d
    show yoichi confused2 at p7_1d
    voice audio.yoichi_v_confused1
    yi "Like a commercial, huh?"

    voice audio.natsumi_v_agree3a
    n "That’s right! We’re going to make a video tour of the camp and then post it online."

    show yoichi annoyed1 at p7_1d
    voice audio.yoichi_v_lame2
    yi "LAME. Why did we even bother asking?"

    hide natsumi2_camp
    hide natsumi2 talking1
    show natsumi_camp at p7_3d
    show natsumi talking3 at p7_3d
    voice audio.natsumi_v_unsure2
    n "Well, Seto had the idea! He apparently knows quite a bit about computers and filmmaking…"

    show lee angry1 at p7_7d
    show seto surprised2 at p7_6d
    voice audio.seto_v_wait2a
    s "Wait! Why should I have to be in the video? I’m already gonna be the one who has to edit and upload it!"

    show lee talking2 at p7_7d
    voice audio.lee_v_confused3
    l "We need someone to play one of the trees in the background, remember?"

    show seto angry2 at p7_6d
    voice audio.seto_v_disagree4c
    s "No way! You are not going to make me a tree! That would look so lame, I’d lose a ton of followers for sure…!"

    show lee confident4 at p7_7d
    voice audio.lee_v_surprised1a
    l "Oh!"

    show keitaro surprised1 at p7_2d
    show lee_camp at p7_5d
    show lee confident4 at p7_5d
    with move

    l "Maybe now you don’t have to! We now have two new volunteers!"

    show lee talking2 at p7_5d

    l "Keitaro! Yoichi! You’ll both be excellent side characters in our performance!"
    l "Please, hurry and put on the tree costumes!"

    show yoichi angry1 at p7_1d
    voice audio.yoichi_v_angry1
    yi "Get your hands off me, Four-eyes! Can’t you see we’re busy too?!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p7_2d
    show keitaro2 awkward2 at p7_2d
    voice audio.keitaro_v_conjunction2a
    k "Err… Actually, Lee, we’re kind of busy with our own fundraising activity…"

    show lee thinking2 at p7_5d
    voice audio.lee_v_confused3
    l "Huh? What have you two decided to participate in?"

    voice audio.yoichi_v_apology5
    yi "It’s none of your business, you brainiac—"

    hide keitaro2_camp
    hide keitaro2 awkward2
    show keitaro_camp at p7_2d
    show keitaro talking2 at p7_2d
    voice audio.keitaro_v_well1
    k "Well, we’re getting information from everybody about Camp Buddy to help us when we go door to door asking for donations!"

    show lee laugh2 at p7_5d
    voice audio.lee_v_laugh1
    l "*chuckles*"

    show natsumi laugh1 at p7_3d
    voice audio.natsumi_v_laugh2
    n "Haha, and you’re calling our activity lame, Yoichi?"

    show yoichi rage1 at p7_1d
    voice audio.yoichi_v_rage2
    yi "Shut up!"

    show yoichi_camp at p5_1
    show yoichi rage1 at p5_1
    show keitaro_camp at p5_2
    show keitaro talking2 at p5_2
    show natsumi_camp at p5_3
    show natsumi laugh1 at p5_3
    show lee_camp at p5_4
    show lee laugh2 at p5_4
    show seto_camp at p5_5
    show seto talking3 at p5_5
    with move

    voice audio.seto_v_angry4b
    s "Hey, that actually sounds pretty fun! What kind of information do you need from us then?"

    show lee talking2 at p5_4
    voice audio.lee_v_doubt1
    l "Seriously? You think their activity is fun?"

    show seto talking3 at p5_5
    voice audio.seto_v_agree3b
    s "Of course! There are tons of websites where people receive donations, like Dickstarter and GoFuckMe!"

    voice audio.seto_v_laugh2a
    s "I’m telling you, people are always willing to donate if they like what you’re trying to promote. So, it’s really important to give a good first impression!"

    show keitaro amazed1 at p5_2
    voice audio.keitaro_v_amazed2
    k "You really know a lot about this, Seto!"

    show seto talking4 at p5_5
    voice audio.seto_v_agree3c
    s "Of course! That also gives me an idea – I can set us up a Buttreon page so people will be able to donate online too!"

    hide yoichi_camp
    hide yoichi rage1
    show yoichi2_camp at p5_1
    show yoichi2 annoyed1 at p5_1
    voice audio.yoichi_v_confused1
    yi "Am I seriously the only one who thinks that Tech-geek here is just talking about porn sites?"

    show natsumi angry1 at p5_3
    voice audio.natsumi_v_yoichi6
    n "Shush, Yoichi! We’re trying to be serious here."

    show keitaro amazed2 at p5_2
    voice audio.keitaro_v_amazed1
    k "Wow, Seto! It’d be awesome if you could do that!"

    show seto talking3 at p5_5
    voice audio.seto_v_conjunction3c
    s "Well, anything’s possible on the internet."

    show seto confident2 at p5_5
    voice audio.seto_v_confident1d
    s "I can have one set up in just a few hours as long as I have a computer and an internet connection."

    show natsumi amazed1 at p5_3
    voice audio.natsumi_v_encourage1
    n "That sounds great! There’s a computer in the office, and I’m sure the scoutmasters will let us use it!"

    show seto laugh2 at p5_5
    voice audio.seto_v_laugh2b
    s "Hehe~ Well, we’ll need a computer to edit the video anyway, so they can’t exactly say no! "

    show keitaro amazed2 at p5_2
    voice audio.keitaro_v_impressed1
    k "That’s really cool, Seto! We’ll let the scoutmasters know right away!"

    show seto talking4 at p5_5
    voice audio.seto_v_confident2c
    s "Glad I can help! I’ll give you guys the website address as soon as I set it up."

    show lee talking2 at p5_4
    voice audio.lee_v_angry3b
    l "Hey! You’re still required to finish this activity before you proceed with any other! You have already agreed to assist us!"

    show seto talking3 at p5_5
    voice audio.seto_v_agree4b
    s "R-Right. I guess I can do that after I finish up with this film…"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_compassion10
    k "It’s alright, Seto! Take your time! "

    show seto talking4 at p5_5
    voice audio.seto_v_agree3d
    s "Of course! I’ll make sure to add the website link at the end of the video we’re making too – that’ll help for sure!"

    show lee talking3 at p5_4

    l "Are you two finished with your discussion? We would like to proceed with our activity now!"

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_apology1
    k "Ah! Sure thing, guys! Sorry we interrupted you!"

    show keitaro smile2 at p5_2
    voice audio.keitaro_v_gratitude1
    k "Thank you again, everyone! Good luck with your activity!"

    show lee angry1 at p5_4
    voice audio.lee_v_rush1
    l "Move quickly, everyone! We are wasting daylight!"

    show lee angry2 at p5_4
    voice audio.lee_v_natsumi1
    l "Natsumi! Where’s that giant paper cat I asked you to make?! We need that done, pronto! Netizens love cat videos according to my research!"

    hide natsumi_camp
    hide natsumi amazed1
    show natsumi2_camp at p5_3
    show natsumi2 sigh1 at p5_3
    voice audio.natsumi_v_sigh3
    n "Ugh… This is so stressful…"

    hide natsumi2_camp
    hide natsumi2 sigh1
    hide lee_camp
    hide lee angry2
    hide seto_camp
    hide seto talking4
    with dissolve

    show keitaro_camp at right2
    show keitaro talking1 at right2
    show yoichi2_camp at left2
    show yoichi2 annoyed1 at left2
    with move

    voice audio.keitaro_v_well1
    k "Well, that went better than I expected! I bet Scoutmaster Yoshi will be excited to know that we’ll have an online donation pool!"

    voice audio.yoichi_v_annoyed2
    yi "Meh… I doubt we’ll earn much, anyway~ Unless those guys are seriously talking about porn."

    show keitaro talking2 at right2
    voice audio.keitaro_v_rush3b
    k "Come on, Yoichi. Don’t be like that! We’re just getting started!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush2
    k "Anyway, let’s try to look for the others and get info from them too!"

    show yoichi2 sigh1 at left2
    voice audio.yoichi_v_agree3b
    yi "*sigh* Fine."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_mess_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show keitaro_camp at left2
    show keitaro surprised3 at left2
    show yoichi_camp at right2
    show yoichi surprised1 at right2
    voice audio.keitaro_v_panic2
    k "Wah! What happened here?! Our cabin’s so messy… What’s with all these papers scattered on the floor?"

    show yoichi surprised1 at right2
    voice audio.yoichi_v_confused1
    yi "Huh. They’re all filled up with weird drawings..."

    voice audio.eduard_v_disagree1
    e "No, no, no! This one is too bland as well!"

    show keitaro confused2 at left2
    voice audio.keitaro_v_surprised7
    k "Eh? Is that Eduard? What is he doing in here?"

    show yoichi_camp at p6_1
    show yoichi surprised1 at p6_1
    show keitaro_camp at p6_2
    show keitaro confused2 at p6_2
    with move

    show eduard_camp at p6_5
    show eduard annoyed3 at p6_5
    show hunter2_camp at p6_6
    show hunter2 talking2 at p6_6
    with dissolve

    voice audio.hunter_v_thinking4
    hu "How about this one then? "

    show eduard annoyed1 at p6_5
    voice audio.eduard_v_annoyed5b
    e "Ugh! That has the same problem! It needs more pizzazz!"

    show hunter2 confused1 at p6_6
    voice audio.hunter_v_doubt2
    hu "Umm… What’s a pizzazz?"

    show eduard playful6 at p6_5
    voice audio.eduard_v_surprised2d
    e "Whattt? You don’t know about pizzazz? It’s sparkle! Flair! Capiche?"

    show hunter2 sigh2 at p6_6
    voice audio.hunter_v_sigh1
    hu "*sigh* Eduard, we’ve been through over twenty drafts and none of them have suited your tastes…"
    hu "Can’t you just pick one?"

    show eduard angry2 at p6_5
    voice audio.eduard_v_question3
    e "No way! It’s like, really important so we have to make sure we have the perfect design!"
    e "We can’t just half-ass it, or people will turn their noses at us!"

    show yoichi_camp at p4_1
    show yoichi annoyed1 at p4_1
    show keitaro_camp at p4_2
    show keitaro confused2 at p4_2
    show eduard_camp at p4_3
    show eduard angry2 at p4_3
    show hunter2_camp at p4_4
    show hunter2 sigh2 at p4_4
    with move

    hide keitaro_camp
    hide keitaro confused2
    show keitaro2_camp at p4_2
    show keitaro2 confused2 at p4_2
    voice audio.keitaro_v_thinking2
    k "Umm, hey guys! How’s it going?"

    show yoichi angry1 at p4_1
    voice audio.yoichi_v_doubt2
    yi "What the heck are you two doing?"

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_question1
    e "Hello??? Isn’t it obvious? We’re creating only the finest art! This will be the most fabulous poster the world has ever seen~"

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at p4_2
    show keitaro talking2 at p4_2
    voice audio.keitaro_v_oh1
    k "Oh, I remember Ms. Yuri mentioned poster-making! Are you guys in charge of designing it?"

    hide hunter2_camp
    hide hunter2 sigh2
    show hunter_camp at p4_4
    show hunter talking2 at p4_4
    voice audio.hunter_v_agree1b
    hu "Ah, yes… Ms. Yuri actually asked me to draft up a design, and Eduard volunteered to help."
    hu "He’s been… critiquing my designs."

    show eduard annoyed2 at p4_3
    voice audio.eduard_v_sarcastic2
    e "Well, duh! You needed the most aesthetically experienced person in the camp to make sure we create the most marvelous poster!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p4_2
    show keitaro2 confused1 at p4_2
    voice audio.keitaro_v_thinking2
    k "Hold on… Those drawings on the floor… you’re throwing all of those away?"

    show hunter sad1 at p4_4
    voice audio.hunter_v_conjunction4a1
    hu "W-Well, Eduard didn’t really like some of my sketches…"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p4_1
    show yoichi2 confident2 at p4_1
    voice audio.yoichi_v_confused1
    yi "Sketches, huh? Well, what do you know? I guess you’re not half bad, Twinkerbell. I didn’t know you could draw."

    hide keitaro2_camp
    hide keitaro2 confused1
    show keitaro_camp at p4_2
    show keitaro compassion1 at p4_2
    voice audio.keitaro_v_agree2
    k "Yeah, Hunter! These are amazing! It’s a shame you’re just gonna throw all these away…"

    show eduard talking1 at p4_3
    voice audio.eduard_v_agree1c
    e "He’s right. They are really good, but still not good enough! "
    e "We have yet to conceptualize something astonishing… I know it’s hard to understand, but like, you have to be creative and artistic to see the details like I can!"

    hide yoichi2_camp
    hide yoichi2 confident2
    show yoichi_camp at p4_1
    show yoichi panic1 at p4_1
    voice audio.yoichi_v_surprised2
    yi "Ghhh!! Let’s get out of here. Spaghetti-boy is getting on my nerves!"

    show eduard laugh1 at p4_3
    voice audio.eduard_v_laugh2
    e "Ohoho~ I just had a brilliant idea! Yoichi, Keitaro, what if you two posed for us?"

    hide keitaro_camp
    hide keitaro compassion1
    show keitaro2_camp at p4_2
    show keitaro2 awkward1 at p4_2
    voice audio.keitaro_v_thinking2
    k "Uhh… We’d love to help, but we’re actually working on our activity right now!"

    show eduard surprised2 at p4_3
    voice audio.eduard_v_surprised2d
    e "What?! Why not? You two are the perfect models! Especially Mr. MusclePants right there! Hoho! Rawr~"

    show yoichi_camp at p5_1
    show yoichi panic1 at p5_1
    with move

    voice audio.yoichi_v_surprised3
    yi "Kkh…! He’s like a smaller version of the crazy lady!"

    show hunter talking2 at p4_4
    voice audio.hunter_v_surprised1
    hu "Oh, what kind of activity are you two doing, Keitaro?"

    show keitaro2_camp at p4_3
    show keitaro2 awkward1 at p4_3
    show eduard_camp at p4_2
    show eduard surprised2 at p4_2
    with move

    hide keitaro2_camp
    hide keitaro2 awkward3
    show keitaro_camp at p4_3
    show keitaro talking1 at p4_3
    voice audio.keitaro_v_laugh4
    k "We’re helping Scoutmaster Yoshi with the door-to-door promotions!"

    voice audio.hunter_v_isee1
    hu "I see, so you guys are working on that."


    k "Yup! We’re actually going around the camp to collect some information about how to promote the camp."

    show hunter talking1 at p4_4
    voice audio.hunter_v_agree2d
    hu "Oh. Then please take these."

    show keitaro confused1 at p4_3
    voice audio.keitaro_v_surprised9
    k "E-Ehh, what are these?"

    show hunter talking1 at p4_4
    voice audio.hunter_v_laugh3
    hu "Shh… Keep it down. These are the sample posters I’ve been making behind the scenes... I haven’t shown them to Eduard because I know he’ll just throw them away. "
    hu "I think these look pretty neat, and I want you guys to ask Scoutmaster Yoshi for his approval on them!"

    hide keitaro_camp
    hide keitaro confused1
    show keitaro2_camp at p4_3
    show keitaro2 talking1 at p4_3
    voice audio.keitaro_v_agree5a
    k "O-Oh… A-Alright…"

    show eduard playful5 at p4_2
    voice audio.eduard_v_yoichi6
    e "So, Yoichi~! Remember that time back at the beach when you were offering me a taste of how big you are?"

    show yoichi panic2 at p5_1
    voice audio.yoichi_v_rage3
    yi "Shut up, Spaghetti-boy. I never said anything like that."

    show eduard playful6 at p4_2
    voice audio.eduard_v_laugh2
    e "So like, yeah~ I’m just saying that, now we’re really good friends, I think you can be my meatballs to my spaghetti~! That’s why you call me that, right~? "

    show yoichi_camp at p4_2
    show yoichi panic1 at p4_2
    show eduard_camp at p4_1
    show eduard surprised1 at p4_1
    with move

    voice audio.yoichi_v_keitaro1
    yi "KEITARO, we’re out of here. "

    show yoichi_camp at p4_1
    show yoichi panic1 at p4_1
    show keitaro2_camp at p4_2
    show keitaro2 talking1 at p4_2
    show eduard_camp at p4_3
    show eduard surprised1 at p4_3
    with move

    hide keitaro2_camp
    hide keitaro2 talking1
    show keitaro_camp at p4_2
    show keitaro panic1 at p4_2
    voice audio.keitaro_v_wait3
    k "A-Ah..! Yoichi, wait…!"

    hide keitaro_camp
    hide keitaro panic1
    hide yoichi_camp
    hide yoichi panic1
    with moveoutleft

    show eduard_camp at left2
    show eduard angry5 at left2
    show hunter_camp at right2
    show hunter surprised1 at right2
    with move

    voice audio.eduard_v_annoyed5a
    e "Ugh. How rude! He just cut me off like that."

    hide hunter_camp
    hide hunter surprised1
    show hunter2_camp at right2
    show hunter2 talking2 at right2
    voice audio.hunter_v_thinking1
    hu "I think they have still a lot of things to do, that’s why they’re rushing."

    show eduard annoyed3 at left2
    voice audio.eduard_v_thinking2a
    e "Um, less talking, more drawing please?!"

    show hunter2 sigh1 at right2
    voice audio.hunter_v_sigh1
    hu "*sigh*"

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

    show keitaro_camp at left2
    show keitaro confused3 at left2
    show yoichi2_camp at right2
    show yoichi2 shy1 at right2
    voice audio.yoichi_v_sigh2
    yi "*shivers* I’m glad we got out of there… "

    voice audio.keitaro_v_doubt2
    k "What’s wrong? Are you actually scared of Eduard?"

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_disagree1
    yi "That's not it...! I'm just not used to his weird, flirty vibe yet. That's all!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh2
    k "Hehe, even the mighty Yoichi is scared of some things! Who knew?"

    show yoichi2 angry1 at right2
    voice audio.yoichi_v_grr3
    yi "I told you, I’m not scared! He just gives me goosebumps!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh1
    k "Hahaha!"

    play sound stomachgrowl
    show yoichi2 worry1 at right2
    yi "..."

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh, it sounds like you’re hungry!"

    show yoichi2 talking1 at right2
    voice audio.yoichi_v_sarcastic1
    yi "Duh, we haven’t had any breakfast yet and the smell of food isn’t exactly helping."

    show keitaro talking1 at left2
    voice audio.keitaro_v_well2
    k "Well, since we’re here already, how about we take a break and get something to eat?"

    show yoichi2 talking2 at right2
    voice audio.yoichi_v_hah1
    yi "Sounds good to me. Dealing with all those weirdoes made me hungry, anyway."

    show keitaro talking2 at left2
    voice audio.keitaro_v_yoichi5
    k "What would you like to eat, Yoichi—"

    show hiro_camp at right2
    show hiro surprised1 at right2
    with moveinright

    show keitaro_camp at left
    show keitaro surprised1 at left
    show yoichi2_camp at center
    show yoichi2 pain1 at center
    show hiro_camp at right
    show hiro pain1 at right
    with vpunch

    play sound boxesdrop
    voice audio.hiro_v_pain4b
    hi "Oww!"

    hide yoichi2_camp
    hide yoichi2 pain1
    show yoichi_camp at center
    show yoichi angry1 at center
    voice audio.yoichi_v_hey2
    yi "HEY! Watch where you’re going, Torch-head!!"

    show hiro angry1 at right
    voice audio.hiro_v_angry3
    hi "You’re the one in the way! I couldn’t see you with all these boxes!"
    hi "Tsk. Now look at the mess you’ve made."

    show keitaro confused3 at left
    voice audio.keitaro_v_hiro9
    k "What is with the boxes, Hiro? "

    show hiro talking1 at right
    voice audio.hiro_v_surprised1a
    hi "Oh, they’re for packaging the cookies we’re gonna sell! "

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at center
    show yoichi2 playful3 at center
    voice audio.yoichi_v_annoyed2
    yi "A plain white box? That’s so boring, Torch-head. Even I can do better than that."

    show hiro annoyed2 at right
    voice audio.hiro_v_insult1
    hi "It’s not gonna be a white box forever, stupid! Ms. Yuri said she’s gonna get some stickers for us to put on them."

    show keitaro excited2 at left
    voice audio.keitaro_v_excited4a
    k "Oh, that sounds fun~"

    hide hiro_camp
    hide hiro annoyed2
    show hiro2_camp at right
    show hiro2 confused1 at right
    voice audio.hiro_v_thinking3a
    hi "What are you guys doing here, anyway?"

    show yoichi2 playful1 at center
    voice audio.yoichi_v_sarcastic2
    yi "DUH! We’re here to eat. What else would we be here for?"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at right
    show hiro angry1 at right
    voice audio.hiro_v_hmph2
    hi "I’m not talking to you, Wolfboy!"

    show keitaro talking3 at left
    voice audio.keitaro_v_well2
    k "W-Well, we were just taking a short break for a snack, Hiro!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at right
    show hiro2 talking3 at right
    voice audio.hiro_v_thinking3a
    hi "Hmm… Bro-Aiden is still busy with the cookies, so he won’t be able to cook anything up for you right now…"

    show hiro2 talking2 at right
    voice audio.hiro_v_compassion2
    hi "But don’t worry~ Since you guys are here, you can try the sample batch we made for the campers!"
    hi "Wanna be my taste testers?"

    hide yoichi2_camp
    hide yoichi2 playful1
    show yoichi_camp at center
    show yoichi talking2 at center
    voice audio.yoichi_v_agree6a
    yi "Sign me up!"

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh3
    k "Haha, Yoichi seems to be pretty excited about it."

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at right
    show hiro talking1 at right
    voice audio.hiro_v_conjunction2c
    hi "Well, they’re in the kitchen with Bro-Aiden~ Come on. Let’s go inside!"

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

    show yoichi_camp at p4_1
    show yoichi normal1 at p4_1
    show keitaro_camp at p4_2
    show keitaro normal1 at p4_2
    show hiro_camp at p4_3
    show hiro talking1 at p4_3
    show aiden_apron at p4_4
    show aiden normal1 at p4_4
    voice audio.hiro_v_aiden1
    hi "Hey Bro-Aiden! I got the boxes for you! "

    show aiden grin1 at p4_4
    voice audio.aiden_v_amazed2
    a "That’s great, Hiro! Just put it over there beside the—"

    show aiden talking2 at p4_4
    voice audio.aiden_v_surprised2b
    a "Oh! Well, lookie here! We have some visitors!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_greeting2
    k "Hello, Sir Aiden."

    show aiden talking1 at p4_4
    voice audio.aiden_v_greeting2
    a "What are you guys doing here?"

    show hiro talking2 at p4_3
    voice audio.hiro_v_laugh1
    hi "I ran into them outside, so I brought them here to try our sample cookies, bro! "

    show aiden grin1 at p4_4
    voice audio.aiden_v_hiro4
    a "That’s a great idea, little chef!"

    show aiden talking1 at p4_4
    voice audio.aiden_v_orderup2
    a "Here’s the first batch fresh from the oven!"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_oh3
    k "Ohhh! They’re so cute!"

    show hiro confident2 at p4_3
    voice audio.hiro_v_agree4c
    hi "Right? We made them into animal shapes based on everyone’s badges!"
    hi "Try one, and tell us what you think!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree5a
    k "Alright! I’ll try out the frog-shaped ones!"

    hide aiden_apron
    hide aiden talking1
    show aiden2_apron at p4_4
    show aiden2 talking2 at p4_4
    voice audio.aiden_v_surprised2a
    a "Oh, by the way, Hiro – I need your help with the recipe you gave me."

    show hiro talking2 at p4_3
    voice audio.hiro_v_agree3a
    hi "Sure thing, bro! What’s up?"

    show aiden2 thinking2 at p4_4
    voice audio.aiden_v_conjunction2a
    a "Well, I just noticed there aren’t really any instructions on what temperature to bake them at."

    show aiden2 thinking5 at p4_4
    voice audio.aiden_v_thinking1
    a "I tasted the first batch, and I think there’s some room for improvement."
    a "How cold was the butter you used for this first set? Room temperature or straight from the fridge?"

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p4_3
    show hiro2 talking1 at p4_3
    voice audio.hiro_v_surprised1a
    hi "Oh, I just got it straight from the fridge. Is that bad?"

    hide aiden2_apron
    hide aiden2 thinking5
    show aiden_apron at p4_4
    show aiden thinking1 at p4_4
    voice audio.aiden_v_conjunction2a
    a "Well, when sugar is mixed into room-temperature butter to make cookie dough, its jagged edges carve out tiny air pockets in the butter. "

    show aiden thinking1 at p4_4
    voice audio.aiden_v_thinking2
    a "Those air pockets allow the baking powder that's added to the mix later to expand and create a light texture."
    a "If the butter is too cold, the sugar can't create those pockets as easily, which can affect the fluffiness of the end result."

    show hiro2 sad1 at p4_3
    voice audio.hiro_v_surprised1b
    hi "Oh… I didn’t know that… "

    show aiden laugh2 at p4_4
    voice audio.aiden_v_laugh2
    a "Haha, it’s no problem, little dude! It’s a common mistake after all!"

    hide hiro2_camp
    hide hiro2 sad1
    show hiro_camp at p4_3
    show hiro talking2 at p4_3
    voice audio.hiro_v_agree4a
    hi "Alright! I’ll pay extra attention for the next batch!"

    voice audio.hiro_v_greeting1
    hi "So guys, how do you like the-"

    show yoichi pout1 at p4_1
    voice audio.yoichi_v_eating1d
    yi "*munch* *munch* Oh."

    show hiro angry1 at p4_3
    voice audio.hiro_v_yoichi6
    hi "Yoichi! You frikkin’ ate them all?! Those were supposed to be samples for everyone, you hog!"

    show yoichi annoyed1 at p4_1
    voice audio.yoichi_v_hah1
    yi "Oh come on. You said help ourselves, so I did."
    yi "It’s not that big of a deal… Besides, I guess these cookies are pretty good. "

    voice audio.hiro_v_panic3
    hi "You ate the whole tray and all you can say is that they’re “pretty good?” You’re the worst!"

    show yoichi angry1 at p4_1
    voice audio.yoichi_v_hey1
    yi "Stop being so noisy, Torch-head! You can just bake some more anyways!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_3
    show hiro2 annoyed2 at p4_3
    voice audio.hiro_v_agree3h
    hi "Sure thing. Let me just use my magic wand and the cookies will magically appear!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p4_1
    show yoichi2 angry3 at p4_1
    voice audio.yoichi_v_confident5c1
    yi "See? It doesn’t sound so hard!"

    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at p4_3
    show hiro angry3 at p4_3
    voice audio.hiro_v_ugh2
    hi "Idiot! Do you even know how baking works?! "

    show yoichi2 annoyed4 at p4_1
    voice audio.yoichi_v_whatever3
    yi "Don’t know, don’t care! Call me if you have more cookies!"
    yi "Oh yeah, and make more of those s’mores wolf cookies, will you?"

    show keitaro worry3 at p4_2
    voice audio.keitaro_v_apology2
    k "I-I’m sorry, Hiro. I tried to stop him, but he just snatched the whole tray away and wiped it clean before I knew it…"

    show aiden laugh1 at p4_4
    voice audio.aiden_v_laugh2
    a "Haha! It’s alright, boys! That was just a sample, after all! We need to improve the recipe anyway! I’m just glad they were tasty!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree3
    k "They really were, sir!"

    show aiden talking1 at p4_4

    a "I’m surprised, though. I didn’t know Yoichi had a sweet tooth!"

    show hiro angry3 at p4_3
    voice audio.hiro_v_annoyed2
    hi "Ugh. This is so annoying. I should’ve just let Keitaro taste them instead."

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at p4_1
    show yoichi annoyed1 at p4_1
    voice audio.yoichi_v_rage3
    yi "Shut up, Torch-head! Just be happy that I complimented your cookies."

    show hiro angry2 at p4_3
    voice audio.hiro_v_insult2
    hi "I told you it’s not easy! At least, help us make a replacement batch!"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p4_1
    show yoichi2 angry2 at p4_1
    voice audio.yoichi_v_disagree3
    yi "Can’t. We’re busy."

    show hiro angry4 at p4_3
    voice audio.hiro_v_angry3
    hi "Grr…"

    hide aiden_apron
    hide aiden talking1
    show aiden2_apron at p4_4
    show aiden2 talking2 at p4_4
    voice audio.aiden_v_surprised2b
    a "Oh, yeah. Speaking of which, what are you guys doing for the fundraiser?"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_well1
    k "Well, we decided to help Scoutmaster Yoshi with the door-to-door promotions. We’ve been going around camp getting some information from everyone about how we should advertise! "

    show aiden2 amazed1 at p4_4
    voice audio.aiden_v_amazed2
    a "Oh, that sounds interesting! Yoshi was pretty bummed that nobody wanted to volunteer for that! You guys are really nice to offer him some help."

    show yoichi2 angry2 at p4_1
    voice audio.yoichi_v_apology5
    yi "Hmph, he forced us to help! No one wants go out there and ask people for money like some beggar!"

    show aiden2 talking2 at p4_4
    voice audio.aiden_v_idea2
    a "Well, it doesn’t have to be like that! I actually have an idea for you guys!"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_oh4
    k "Oh, what is it, sir?"

    show aiden2 thinking3 at p4_4
    voice audio.aiden_v_thinking1
    a "Hiro and I were thinking about how we could sell all these cookies, actually… Originally, we just planned to set up a booth right in front of Camp Buddy’s entrance…"

    show aiden2 confident2 at p4_4
    voice audio.aiden_v_scheming2
    a "But since you guys are going door to door anyway, why not sell some cookies while you’re at it? "
    a "That way you’ll have a product to sell! Then it’ll be less embarrassing for Yoichi to ask for money~"

    show hiro excited2 at p4_3
    voice audio.hiro_v_surprised1a
    hi "Ohhh!! That’s a good idea, bro! Then we’d have two places for people to buy our cookies too! We’ll sell way more that way!"

    show aiden2 thinking3 at p4_4
    voice audio.aiden_v_conjunction2b
    a "But that’s only if these guys agree. I mean, going around town is already tedious enough. With the cookies, we’ll just be giving them extra work."

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_aiden2
    k "I think it’s alright, Sir Aiden! We’ll have to ask Scoutmaster Yoshi first, but let us know the details just in case!"

    hide aiden2_apron
    hide aiden2 thinking3
    show aiden_apron at p4_4
    show aiden talking1 at p4_4
    voice audio.aiden_v_agree3d
    a "Alright! Each cookie should be about two bucks! And you can sell them the whole box for ten bucks if they want~"

    show aiden talking3 at p4_4
    voice audio.aiden_v_thinking2
    a "The box contains assorted cookies, so if they want just one flavor they’ll have to buy it in individual pieces."

    voice audio.keitaro_v_agree5a
    k "Alright! That sounds reasonable! We’ll go report that to Scoutmaster Yoshi right away!"

    show aiden grin1 at p4_4
    voice audio.aiden_v_amazed1
    a "Awesome! Be sure to let us know what he says, alright? "

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_goodbye3
    k "Alright! See you guys later! "
    k "Oh, and thanks for letting us taste the cookies! They were delicious!"

    hide yoichi2_camp
    hide yoichi2 angry2
    show yoichi_camp at p4_1
    show yoichi talking4 at p4_1

    yi "Yeah, let me know if you have more to try!"

    show hiro angry6 at p4_3
    voice audio.hiro_v_hmph2
    hi "As if!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_goodbye2
    k "See you guys later!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show yoichi2_camp at left
    show yoichi2 normal1 at left
    show keitaro_camp at center
    show keitaro normal1 at center
    show yoshinori_camp at right
    show yoshinori talking1 at right
    voice audio.yoshinori_v_surprised4a
    yo "Ahh, there you guys are! How’s the information gathering coming along?"

    show keitaro talking2 at center
    voice audio.keitaro_v_yoshinori1
    k "Hello, Scoutmaster Yoshi! It’s going well! We got a bunch of information about how to advertise the camp!"

    show keitaro talking1 at center
    voice audio.keitaro_v_yoichi5
    k "Yoichi, why don’t you tell him about it?"

    show yoichi2 talking1 at left
    voice audio.yoichi_v_what3
    yi "What? Why me? You were the one taking down notes!"

    show yoshinori thinking1 at right
    voice audio.yoshinori_v_thinking1
    yo "I think Keitaro here just wanted you to actively participate too, Yoichi."

    show yoichi2 sigh1 at left
    voice audio.yoichi_v_sigh1
    yi "*sigh* Fine. Here’s what happened..."

    $ shuffle_menu()
    $ working = False
    menu:
        yi "*sigh* Fine. Here’s what happened...{fast}"
        "I saved you a cookie.":
            $ working = True
            $ score_yoichi += 1
            show yoichi2 talking1 at left
            voice audio.yoichi_v_hah1
            yi "So, we went to get some info about the website and got some art stuff too."
            yi "After that, we passed by the mess hall where Buttcheeks and Torch-head gave us cookies."

            show yoichi2 talking2 at left
            voice audio.yoichi_v_hah2
            yi "And you’re in luck today, ‘cuz I saved you a piece!"

            show yoichi2_camp at right
            show yoichi2 talking2 at right
            with move

            show yoichi2_camp at left
            show yoichi2 confident3 at left
            with move


            yi "Here!"

            show yoshinori surprised2 at right
            yo "...!"

            show keitaro amazed2 at center
            voice audio.keitaro_v_amazed2
            k "Whoa, Yoichi! I thought you ate them all?!"

            show yoshinori compassion1 at right
            voice audio.yoshinori_v_yoichi4
            yo "I’m really touched by this, Yoi-"

            show yoichi2 angry1 at left
            voice audio.yoichi_v_argh2
            yi "GAAAH! Shut up! Are you gonna eat it or not?! "

            show yoshinori laugh1 at right
            voice audio.yoshinori_v_laugh3
            yo "Hahaha… "
        "My butt almost got groped.":
            $ working = True
            show yoichi2 talking1 at left
            voice audio.yoichi_v_hah1
            yi "After we visited Mr. Perfect, Four-eyes and Tech-geek, we met up with Twinkerbell and Spaghetti-boy."

            show yoshinori confused3 at right
            voice audio.yoshinori_v_thinking1
            yo "I’m not sure who has which nickname…"

            show yoichi2 angry3 at left
            voice audio.yoichi_v_apology5
            yi "I’m not done talking! "

            show yoichi2 talking5 at left

            yi "So, yeah. We got some art stuff and that stupid Spaghetti-boy almost groped my butt!"

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at center
            show keitaro2 awkward1 at center
            k "..."
        "We'll launch a Camp Buddy pornsite.":
            $ working = True
            show yoichi2 talking1 at left
            voice audio.yoichi_v_thinking1
            yi "We met up with Mr. Perfect, Four-eyes and Tech-geek who told us about making a pornsite and other technology mumbo-jumbo. "
            yi "After that, we got some art stuff and some cookies from the other guys."

            show yoshinori confused3 at right
            voice audio.yoshinori_v_thinking1
            yo "U-Umm… I’m not sure I caught all of that correctly. Did you say something about an adult website?"

            show yoichi2 confused3 at left
            voice audio.yoichi_v_what3
            yi "What?! You complain all the time about me not listening but you’re even worse!"

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at center
            show keitaro2 sigh4 at center
            k "..."
        "We found your life savings.":
            $ working = True
            $ score_yoichi -= 1
            show yoichi2 playful1 at left

            yi "I just thought, why should we even bother ourselves with fundraising when we can just look for money instead?"

            show keitaro angry1 at center
            voice audio.keitaro_v_yoichi6
            k "T-That’s not true, Yoichi…! "

            voice audio.yoichi_v_soo1b
            yi "So, we went to search your room and found that little box you keep under your bed… Is that really all the money you have?"

            show yoshinori surprised1 at right

            yo "A-Ah! Did you look through my life savings…?!"

            show keitaro awkward1 at center

            k "S-Scoutmaster Yoshi, please don’t believe Yoichi! He’s just joking as always…!"

            show yoichi2 annoyed1 at left

            yi "Duh. Of course I am. "

    hide keitaro2_camp
    hide keitaro2 sigh4
    hide keitaro2 awkward1
    show keitaro_camp at center
    show keitaro talking1 at center
    voice audio.keitaro_v_conjunction1a
    k "Anyway, sir! I filled out the sheet you gave me before. It should have all the information we need..!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_agree2a
    yo "Ah, yes! This is perfect! Thank you so much for both of your hard work. "

    show yoshinori talking3 at right
    voice audio.yoshinori_v_thinking1
    yo "Judging by this report, you both gathered quite a bit of info! I’ll review it and make sure to include everything in our activity in the morning."

    show yoshinori talking1 at right
    voice audio.yoshinori_v_conjunction6a
    yo "In the meantime, why don’t you two take the rest of the day off? I’ll take things from here for today! "

    hide yoichi2_camp
    hide yoichi2 annoyed1
    hide yoichi2 confused3
    hide yoichi2 talking5
    hide yoichi2 angry1
    show yoichi_camp at left
    show yoichi relief4 at left
    voice audio.yoichi_v_relief3
    yi "Finally! I was getting bored of this!"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_goodbye3a
    yo "You’re both dismissed! I’ll see you both in the office tomorrow for the continuation of our activity! "

    hide yoshinori_camp
    hide yoshinori talking2
    with dissolve

    show yoichi_camp at left2
    show yoichi talking1 at left2
    show keitaro_camp at right2
    show keitaro normal1 at right2
    with move

    voice audio.yoichi_v_agree8b1
    yi "Alright! Now that that’s taken care of, what do you wanna do now?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "Well, I was thinking of finishing my journal now since Scoutmaster Yoshi wanted to take a peek at it!"

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at left2
    show yoichi2 confused3 at left2
    voice audio.yoichi_v_confused1
    yi "Huh? That sounds boring."

    show keitaro worry1 at right2
    voice audio.keitaro_v_yoichi6
    k "Don’t be like that, Yoichi! It’s really fun to go back and read all the stuff that’s happened!"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking5a
    k "Besides, it’s really nice to have all the memories I’ve spent with you in one place~"

    show yoichi2 talking4 at left2
    voice audio.yoichi_v_conjunction1a1
    yi "Well, if you put it that way…"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh4
    k "Hehe~ Maybe you should start writing your own journal too, Yoichi~"

    show yoichi2 angry3 at left2
    voice audio.yoichi_v_disagree1
    yi "No way! The world will end before you get me to write anything."
    yi "But I know how much you like it, so I won’t stop you."

    show keitaro compassion3 at right2
    voice audio.keitaro_v_aww2
    k "Aww, you’re really sweet, Yoichi."

    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_annoyed2
    yi "S-Stop getting all mushy on me."

    show yoichi2_camp at p5_4
    show yoichi2 annoyed1 at p5_4
    show keitaro_camp at p5_5
    show keitaro compassion3 at p5_5
    with move

    show taiga2_camp at p5_1
    show taiga2 angry1 at p5_1
    with dissolve

    show keitaro surprised1 at p5_5
    voice audio.keitaro_v_surprised5
    k "H-Hmm…? Is that Taiga?"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_4
    show yoichi angry1 at p5_4
    voice audio.yoichi_v_doubt2
    yi "Why the hell did that runt come out of our cabin?"

    show taiga2 worry1 at p5_1
    t "...!"

    show keitaro worry3 at p5_5
    voice audio.keitaro_v_yoichi5
    k "Y-Yoichi… I-Is that my…"

    hide taiga2_camp
    hide taiga2 worry1
    with dissolve

    show yoichi angry5 at p5_4
    voice audio.yoichi_v_grr2
    yi "Grrr! Not on my watch!!!"

    hide yoichi_camp
    hide yoichi angry5
    with moveoutleft

    show keitaro talking2 at p5_5
    voice audio.keitaro_v_yoichi7
    k "Y-Yoichi, wait…!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show keitaro_camp at left
    show keitaro panic1 at left
    show yoichi_camp at center
    show yoichi angry6 at center
    show taiga_camp at right
    show taiga angry1 at right
    voice audio.yoichi_vsy9_line1
    yi "Come back here, you little runt! What the hell were you doing in our-"

    voice audio.keitaro_vsy9_line1
    k "W-Wait a second… Yoichi, he’s-"

    scene cg journalburn_1 with Dissolve(0.25)
    voice audio.keitaro_vsh8_line2
    k "M-My journal!"

    show cg journalburn_2 with Dissolve(0.25)
    voice audio.taiga_vsh8_line1
    t "S-Stay back! One step closer, and I’ll burn it!"

    voice audio.keitaro_vsh8_line3
    k "Taiga, no!"

    voice audio.yoichi_vsy9_line2
    yi "You little fuck! Give that back or I’ll-"

    voice audio.taiga_vsh8_line2
    t "I said, stay back! Or you can say goodbye to this stupid journal forever!"

    voice audio.keitaro_vsh8_line4
    k "T-Taiga, please don’t do this…! C-Can’t we just talk it out? We’re friends, remember?"

    show cg journalburn_3 with Dissolve(0.25)
    voice audio.taiga_vsh8_line3
    t "Fuck you! You’re not my friend! Nobody here gives a shit about me anyway!"

    voice audio.taiga_vsh8_line4
    t "Even those two so-called friends of mine abandoned me and chose you! I should have never trusted any of you!"

    voice audio.keitaro_vsh8_line5
    k "Taiga… You’re the one who shut them out. You shut all of us out! P-Please, just put that down and let’s talk about this-"

    voice audio.taiga_vsh8_line5
    t "I said shut up! I’ve read everything in this stupid journal! Just how pretentious can you get?!"

    voice audio.taiga_vsh8_line6
    t "After everything I’ve done, all you’ve written is a bunch of bullshit about how I’m so confused and misunderstood?!"

    voice audio.taiga_vsh8_line7
    t "Why? So that the scoutmaster will see that you're such a kind-hearted person?!"

    voice audio.taiga_vsh8_line8
    t "You think you can impress everyone with these delusional stories you wrote, huh?! "

    voice audio.taiga_vsh8_line9
    t "Well, guess what? I'm not falling for it! "

    voice audio.taiga_vsh8_line10
    t "You're so desperate to make this place into a shitty fairy-tale fantasy that you’ll do whatever it takes, huh?!"

    voice audio.keitaro_vsh8_line6
    k "But isn't that what you want too?! That's why you came back here in the first place, isn't it?! The truth is you want to be here just as much as I do! "

    show cg journalburn_4 with Dissolve(0.25)
    voice audio.taiga_vsh8_line11
    t "What kind of bullshit are you saying?! I don't give a damn about this stupid camp!"

    voice audio.taiga_vsh8_line12
    t "It’s a good thing this place is going down! It’s about time everyone here got what they deserved!"

    voice audio.taiga_vsh8_line13
    t "Making posters? A bake sale? Soliciting the town? How pathetic is everyone here?!"

    voice audio.taiga_vsh8_line14
    t "I hope this fucking campaign fails!"

    voice audio.taiga_vsh8_line15
    t "Let this be a lesson to you, Keitaro! No matter what you do, you can’t change everyone!"

    show cg journalburn_5 with Dissolve(0.25)
    play sound flame
    voice audio.keitaro_vsh8_line7
    k "NOOO!!! MY JOURNAL!!!!" with vpunch

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show keitaro_camp at p4_1
    show keitaro panic1 at p4_1
    show yoichi_camp at p4_2
    show yoichi angry5 at p4_2
    show taiga2_camp at p4_4
    show taiga2 angry1 at p4_4

    voice audio.yoichi_vsy9_line3
    yi "GRRRAH!!!! NOW YOU’VE DONE IT!"

    show yoichi_camp at p4_3
    show yoichi angry5 at p4_3
    with move

    play sound fallingbody
    voice audio.taiga_vsh8_line16
    t "*grunts* L-Let… go of me!" with vpunch

    show yoichi angry1 at p4_3
    voice audio.yoichi_vsy9_line4
    yi "What the fuck is wrong with you, asshole?!"

    show yoichi angry2 at p4_3
    voice audio.yoichi_vsy9_line5
    yi "You’ve been testing me for the last few weeks, but this is the last straw!!"

    show yoichi angry5 at p4_3
    voice audio.yoichi_vsy9_line6
    yi "All Keitaro has ever done is try and be nice to you, and this is how you treat him?!"

    voice audio.yoichi_vsy9_line7
    yi "Don’t think you can get away from me this time!!"

    show keitaro angry1 at p4_1
    voice audio.keitaro_vsy9_line2
    k "Yoichi! Stop!"

    show yoichi angry4 at p4_3
    voice audio.yoichi_vsy9_line8
    yi "I’m gonna pound this fucker’s face until nobody can recognize him!"

    show keitaro sad1 at p4_1
    voice audio.keitaro_vsy9_line3
    k "N-No, Yoichi…! Please don’t…!"

    show keitaro sad2 at p4_1
    voice audio.keitaro_vsh8_line10
    k "Just look at him… He’s not even fighting back…"

    voice audio.keitaro_vsy9_line4
    k "L-Let’s just leave, Yoichi…"

    hide taiga2_camp
    hide taiga2 angry1
    show taiga_camp at p4_4
    show taiga angry2 at p4_4
    voice audio.taiga_vsh8_line17
    t "Y-You’re pitying me still?! Why?!"

    show taiga angry1 at p4_4
    voice audio.taiga_vsh8_line18
    t "Why won't you just beat me up?! That's what you want to do, right?!"

    hide taiga_camp
    hide taiga angry1
    show taiga2_camp at p4_4
    show taiga2 angry8 at p4_4
    voice audio.taiga_vsh8_line19
    t "Just… do something…"

    show yoichi_camp at p4_2
    show yoichi angry1 at p4_2
    with move

    voice audio.yoichi_vsy9_line9
    yi "Look at you. You’re so pathetic. "

    voice audio.yoichi_vsy9_line10
    yi "Keitaro’s right. I shouldn’t waste my energy on trash like you. "

    show yoichi angry3 at p4_2
    voice audio.yoichi_vsy9_line11
    yi "You don't deserve to be pitied. Everything bad that’s happened to you is nothing compared to what you've done to Keitaro."

    show yoichi annoyed1 at p4_2
    voice audio.yoichi_vsy9_line12
    yi "Tch. We're done here."

    show taiga2 angry6 at p4_4
    t "..."

    show keitaro sad1 at p4_1
    voice audio.keitaro_vsy9_line5
    k "Come on, Yoichi. Let’s go…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide keitaro_camp
    hide keitaro sad1
    hide yoichi_camp
    hide yoichi annoyed1
    with dissolve

    show taiga2_camp at center
    show taiga2 angry1 at center
    with move

    play music spring_bunny_slow loop
    hide taiga2_camp
    hide taiga2 angry1
    show taiga3_camp at center
    show taiga angry5 at center
    voice audio.taiga_vs24b_line1
    t "Graaahhhh!!!!" with vpunch
    voice audio.taiga_vs24b_line2
    t "Dammit! I fucking hate everyone here!"

    show taiga3_camp at right
    show taiga angry5 at right
    with move

    show lee_camp at left
    show lee sad1 at left
    show eduard_camp at center
    show eduard sad1 at center
    with dissolve

    voice audio.eduard_vs24b_line1
    e "Taiga…"

    show taiga confused3 at right
    voice audio.taiga_vs24b_line3
    t "Huh?"

    show eduard sad2 at center
    voice audio.eduard_vs24b_line2
    e "We saw what happened… "

    show lee sigh2 at left
    voice audio.lee_vs24b_line1
    l "Your behavior was truly disgraceful, Taiga."

    show taiga annoyed4 at right
    voice audio.taiga_vs24b_line4
    t "What do you care…? You traitors…"

    show eduard sad2 at center
    voice audio.eduard_vs24b_line3
    e "Taiga… Please don’t push us away, especially after everything we’ve been through together."

    show lee talking2 at left
    voice audio.lee_vs24b_line2
    l "We have been your faithful allies from the beginning. "

    show taiga angry2 at right
    voice audio.taiga_vs24b_line5
    t "Shut up! I don’t need to hear your shitty opinions!"
    voice audio.taiga_vs24b_line6
    t "Just go hang out with your new so-called ‘friend.’ See if I care!"

    show eduard sigh2 at center
    voice audio.eduard_vs24b_line4
    e "Taiga, you ARE our friend! Do you really think we’d be standing here if we didn’t care about you?"

    show taiga angry4 at right
    t "..."

    show eduard sad2 at center
    voice audio.eduard_vs24b_line5
    e "The reason why Lee and I came back to this camp was for YOU, even though it was a nightmare for us."
    voice audio.eduard_vs24b_line6
    e "That’s how much we care about you…."

    show lee talking3 at left
    voice audio.lee_vs24b_line3
    l "Eduard is correct. We only wanted to continue to engage in activities with you, our friend…"

    show taiga annoyed3 at right
    voice audio.taiga_vs24b_line7
    t "Tch. Now you two are starting to sound like that idiot!"

    show eduard angry2 at center
    voice audio.eduard_vs24b_line7
    e "Can you just please give yourself a moment to think and see who the real idiot is?!"
    voice audio.eduard_vs24b_line8
    e "Keitaro isn’t really the person you think he is…!"

    show eduard angry5 at center
    voice audio.eduard_vs24b_line9
    e "He’s kind and compassionate… He’s completely different from who you said he was!"

    show lee angry2 at left
    voice audio.lee_vs24b_line4
    l "It’s true… Your judgment on Keitaro was incorrect. There is no reason to continue hostilities."

    hide taiga3_camp
    hide taiga annoyed3
    show taiga_camp at right
    show taiga annoyed2 at right
    voice audio.taiga_vs24b_line8
    t "You guys are beyond help. You’re already brainwashed by that little runt!"
    voice audio.taiga_vs24b_line9
    t "I’ve wasted my time being friends with you! I shouldn’t have wasted my time on you both—"

    hide taiga_camp
    hide taiga annoyed2
    show taiga2_camp at right
    show taiga2 shy1 at right

    play sound slap
    show cg_fade at truecenter
    show fx6_slap at fx_pos with dissolve
    voice audio.taiga_vs24b_line10
    t "...!" with vpunch

    voice audio.eduard_vs24b_line10b
    e "Not… another… word…"

    hide cg_fade
    hide fx6_slap
    with dissolve

    voice audio.eduard_vs24b_line10
    e "I really liked you, Taiga… More than you could have realized!"

    show eduard sigh3 at center
    voice audio.eduard_vs24b_line11
    e "To me, you were more than just a friend, especially after you saved me from those bullies!"
    voice audio.eduard_vs24b_line12
    e "But now, look at you… You’ve become just as horrible as the ones who’ve hurt you last year! I’d even say you’re worse!"

    show eduard sad4 at center
    voice audio.eduard_vs24b_line13
    e "You need to think about all the mistakes you’ve made at camp so far, instead of blaming it all on everyone else."
    voice audio.eduard_vs24b_line14
    e "Maybe then you could realize why everyone loves Keitaro and not you."

    show taiga2 sad1 at right
    t "..."

    show eduard angry5 at center
    voice audio.eduard_vs24b_line15
    e "Pick yourself up, Taiga. I know you’re better than this."
    voice audio.eduard_vs24b_line16
    e "There are people who love you, even if you don’t realize it."

    show taiga2 sad4 at right
    t "..."

    $ renpy.pause (2.0, hard=True)
    show taiga2 shy8 at right
    voice audio.taiga_vs24b_line11
    t "Kkh!"

    hide taiga2_camp
    hide taiga2 shy8
    with dissolve

    show lee_camp at left2
    show lee sigh2 at left2
    show eduard_camp at right2
    show eduard angry5 at right2
    with move

    voice audio.lee_vs24b_line5
    l "He didn’t seem to be responding positively to us, Eduard…"

    show eduard sad2 at right2
    voice audio.eduard_vs24b_line17
    e "I know… But I can only hope we knocked some sense into him at least…"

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
    play music winter_wolf_slow loop

    show natsumi2_camp at p5_1
    show natsumi2 sad1 at p5_1
    show hiro2_camp at p5_5
    show hiro2 sad1 at p5_5
    show keitaro2_camp at p5_3
    show keitaro2 sad3 at p5_3
    show hunter2_camp at p5_4
    show hunter2 sad1 at p5_4
    show yoichi2_camp at p5_2
    show yoichi2 sad2 at p5_2
    k "..."

    voice audio.yoichi_v_keitaro14
    yi "Keitaro…"

    show cg_fade at truecenter
    show fx_burntjournal at fx_pos with Dissolve(0.25)

    voice audio.hiro_v_hmph2
    hi "Sheesh… There’s no way we can fix this. Just look how burnt it is."

    voice audio.yoichi_v_rage3
    yi "Shut up, Torch-head! You’re not making it any better."

    voice audio.hunter_v_conjunction4b1
    hu "Well… some of the pictures are still intact at least…"

    voice audio.natsumi_v_sigh2
    n "I can’t believe Taiga actually burned your journal, Keitaro… That’s terrible."

    voice audio.hunter_v_thinking1
    hu "I guess it’s because we let our guard down since he’d been quiet the last few days."

    voice audio.yoichi_v_annoyed1
    yi "Tch. I knew that runt wouldn’t give up so easily!"

    voice audio.hiro_v_angry3
    hi "Why didn’t you kick some sense into him, Wolfboy?"

    voice audio.yoichi_v_confused1
    yi "You think I just sat there and let it happen?! I was about to smash his skull in, but it’s a good thing Keitaro stopped me…!"

    hide cg_fade
    hide fx_burntjournal
    with dissolve

    hide natsumi2_camp
    hide natsumi2 sad1
    show natsumi_camp at p5_1
    show natsumi worry3 at p5_1
    voice audio.natsumi_v_sigh2
    n "I’m surprised, Yoichi… I would have expected you to beat Taiga up for sure… Even I would’ve lost control in a situation like that…"

    hide natsumi_camp
    hide natsumi worry3
    show natsumi2_camp at p5_1
    show natsumi2 thinking3 at p5_1
    voice audio.natsumi_v_thinking3a
    n "But I have to say, his bullying has really gotten out of hand… Shouldn’t we tell the scoutmasters about this?"

    show keitaro2 sad4 at p5_3
    voice audio.keitaro_v_compassion9
    k "It’s alright, Natsumi… We really shouldn’t involve the scoutmasters…"

    hide hunter2_camp
    hide hunter2 sad1
    show hunter_camp at p5_4
    show hunter talking2 at p5_4
    voice audio.hunter_v_agree1b
    hu "I agree… We just finished proving Keitaro’s innocence… Another issue might make Sir Goro reconsider the expulsion…"

    show hiro2 angry3 at p5_5
    voice audio.hiro_v_annoyed2
    hi "So, we’re just gonna keep letting that prick have his way?!"

    show keitaro2 sad6 at p5_3
    voice audio.keitaro_v_thinking4b
    k "Please don’t get me wrong, guys… I’m really angry and upset about what Taiga did…"
    k "Even I have my own limits as well…"

    show hunter talking2 at p5_4
    voice audio.hunter_v_agree4a2
    hu "Yeah… That journal really meant a lot to you, Keitaro…"

    show keitaro2 sigh2 at p5_3
    voice audio.keitaro_v_sigh5
    k "*sigh* I think I need some time alone to think about this. I’m gonna go outside and get some fresh air."

    hide keitaro2_camp
    hide keitaro2 sigh2
    with dissolve

    show natsumi2_camp at p4_1
    show natsumi2 thinking3 at p4_1
    show hiro2_camp at p4_4
    show hiro2 sad2 at p4_4
    show hunter_camp at p4_3
    show hunter sad1 at p4_3
    show yoichi2_camp at p4_2
    show yoichi2 annoyed2 at p4_2
    with move

    hide natsumi2_camp
    hide natsumi2 thinking3
    show natsumi_camp at p4_1
    show natsumi sad5 at p4_1
    voice audio.natsumi_v_sigh3
    n "I… I’ve never seen Keitaro so disappointed…"

    hide hunter_camp
    hide hunter sad1
    show hunter2_camp at p4_3
    show hunter2 confused3 at p4_3
    voice audio.hunter_v_thinking1
    hu "M-Maybe we should go after him…?"

    show yoichi2 talking3 at p4_2
    voice audio.yoichi_v_compassion1a1
    yi "Let him be… If he wanted some company, he would have stayed here."
    yi "Let’s give Keitaro some time to think for himself."

    hide natsumi_camp
    hide natsumi sad5
    show natsumi2_camp at p4_1
    show natsumi2 talking3 at p4_1
    voice audio.natsumi_v_agree3a
    n "O-Oh… You’re probably right, Yoichi…"

    show hunter2 worry1 at p4_3
    voice audio.hunter_v_denial2
    hu "It’s so rare to see him down like that… I really hope he’ll be alright…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene cg resolution1 with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    k "{i}(I can't believe I'm back here, after what just happened, but… the sound of the crickets and frogs really help calm me down…){/i}"
    k "{i}(I can’t believe all of my precious memories are gone… just like that.){/i}"
    k "{i}(And here I thought… I would have something to look back to…){/i}"
    k "{i}(What if I forget about this place…? The people I met here… and maybe even all the good times I’ve spent with everyone…){/i}"
    k "{i}(…){/i}"
    k "{i}(I’m letting myself drown in my own thoughts… I just wanna yell and scream…){/i}"

    scene bg_pier_night with fade
    show keitaro2_camp at center
    show keitaro2 sad1 at center
    k "..."

    show keitaro2_camp at right2
    show keitaro2 sad1 at right2
    with move

    show taiga2_camp at left2
    show taiga2 shy1 at left2
    with dissolve

    voice audio.taiga_vs25_line1
    t "K-Keitaro…!?"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at right2
    show keitaro surprised1 at right2
    k "...!"

    show taiga2 shy4 at left2
    voice audio.tk_vs25_line21
    kta "What are you doing here?!"

    voice audio.tk_vs25_line32
    kta "I’m just getting some fresh air!"

    show keitaro surprised2 at right2
    voice audio.keitaro_vs25_line3
    k "A-Ah...!"

    show taiga2 sad1 at left2
    t "..."

    show keitaro sad1 at right2
    voice audio.keitaro_vs25_line4
    k "I’ll just head back to my cabin…"

    show taiga2 shy2 at left2
    voice audio.taiga_vs25_line4
    t "W-Wait!"

    show taiga2 shy1 at left2
    voice audio.taiga_vs25_line5
    t "I… um…"

    show taiga2 shy2 at left2
    voice audio.taiga_vs25_line6
    t "W-Will you stay for a minute…?"

    show keitaro sad2 at right2
    k "..."

    show taiga2 shy3 at left2
    voice audio.taiga_vs25_line7
    t "P-Please…?"

    play music greatest_memories_sad loop
    scene cg resolution2 with fade
    k "..."
    voice audio.taiga_vs25_line8
    t "You must really hate me now, huh…?"
    voice audio.taiga_vs25_line9
    t "After everything I’ve done to you…"

    show cg resolution3 with Dissolve(0.25)
    voice audio.keitaro_vs25_line5
    k "Umm… Well…"
    voice audio.keitaro_vs25_line6
    k "I hate to say it, but… yeah, I am really upset…"
    voice audio.keitaro_vs25_line7
    k "I can’t pretend to know what you’re going through because… maybe I really was wrong the whole time…"
    voice audio.keitaro_vs25_line8
    k "I tried so hard to change you… But maybe that was just a waste of time… "
    voice audio.keitaro_vs25_line9
    k "But… I really want to understand why you had to burn my journal… Especially when you knew how important it was to me."
    voice audio.keitaro_vs25_line10
    k "Do you really hate me that much…? "
    t "..."

    show cg resolution4 with Dissolve(0.25)
    voice audio.keitaro_vs25_line11
    k "*sigh*"
    voice audio.keitaro_vs25_line12
    k "I still forgive you for what you did… We all have our own monsters inside us, anyways…"
    t "..."

    show cg resolution5 with Dissolve(0.25)
    voice audio.taiga_vs25_line10
    t "Why, Keitaro…? Why would you still forgive me? Why can’t you hate me? "
    voice audio.taiga_vs25_line11
    t "Any sane person would’ve despised me by now…"

    show cg resolution6 with Dissolve(0.25)
    voice audio.taiga_vs25_line12
    t "Like everyone else did back then…"

    show cg resolution7 with Dissolve(0.25)
    voice audio.keitaro_vs25_line13
    k "I guess… everybody has a reason for the things they do… "
    voice audio.keitaro_vs25_line14
    k "I try to think about what I would do if I were in your shoes, and if I would act the same way…"
    voice audio.keitaro_vs25_line15
    k "I just really want to understand people more, so that I can see the way they see…"
    voice audio.keitaro_vs25_line16
    k "You might think that I’m just pretending to be nice… but… who would I be fooling? We’re the only ones here…"

    show cg resolution8 with Dissolve(0.25)
    voice audio.taiga_vs25_line13
    t "No… I already know that you’re not trying to pretend anymore… Even back then…"
    voice audio.taiga_vs25_line14
    t "And I’ve been thinking about all the things you told me before… "
    voice audio.taiga_vs25_line15
    t "If… If I was in your shoes… I would be furious. I don’t think I’d ever forgive you if you’d done what I’ve done… "
    voice audio.taiga_vs25_line16
    t "Eduard was right… I’m no better than the people who made me like this…"

    show cg resolution9 with Dissolve(0.25)
    voice audio.keitaro_vs25_line17
    k "T-Taiga…"
    voice audio.keitaro_vs25_line18
    k "Can you tell me what happened to you...?"
    voice audio.keitaro_vs25_line19
    k "M-Maybe if you told me the truth, I could really help you..."

    show cg resolution10 with Dissolve(0.25)
    t "..."
    voice audio.taiga_vs25_line17
    t "When I first joined Camp Buddy last year… I was so happy… "
    voice audio.taiga_vs25_line18
    t "I met a lot of new people… I learned a lot of cool things and I got to have fun with everyone…"
    voice audio.taiga_vs25_line19
    t "But then… everything just… fell apart…"
    voice audio.taiga_vs25_line20
    t "I was blamed for something I didn’t do… "
    voice audio.taiga_vs25_line21
    t "I had to defend myself and the friends who tried to protect me, but then everyone saw it so differently…"

    show cg resolution11 with Dissolve(0.25)
    voice audio.taiga_vs25_line22
    t "I didn’t want to hurt anyone… Everyone was so convinced I was the bad guy… And everyone hated me…"
    voice audio.taiga_vs25_line23
    t "That’s why I tried so hard to prove to everyone I wasn’t like that…"
    voice audio.taiga_vs25_line24
    t "But… all my efforts weren’t enough… It just got worse every day…!"
    voice audio.taiga_vs25_line25
    t "When I was about to give up… Scoutmaster Yoshi and the friends I had left raised me up… That’s when I realized that I want to be here more than anything else…"
    voice audio.taiga_vs25_line26
    t "I begged Scoutmaster Yoshi to let me join again this year, hoping things would turn out differently for me this time. "

    show cg resolution12 with Dissolve(0.25)
    voice audio.taiga_vs25_line27
    t "It’s just so unfair… The only thing I wanted was acceptance… I worked so hard to earn it and it all just went down the drain…"
    voice audio.taiga_vs25_line27b
    t "But it was so easy for you… Everyone already loved and accepted you in just one day… I was so jealous!"
    voice audio.taiga_vs25_line28
    t "But then… I slowly started to realize why…"
    voice audio.taiga_vs25_line29
    t "I couldn’t forget all those things you did for me…"
    voice audio.taiga_vs25_line30
    t "Just like how you saw through me during the sportsfest when we were competing against each other… Or when you stopped Sir Goro from expelling me…"
    voice audio.taiga_vs25_line31
    t "Today, I did the worst thing I could possibly do to you… and you still defended me, even though I didn’t deserve it…"
    voice audio.taiga_vs25_line32
    t "And now you’re here beside me, choosing to listen to me, and forgiving me even before I can explain myself…"
    voice audio.taiga_vs25_line33
    t "You’ve always been optimistic about everyone here at camp. You’ve given me more chances than anyone else to be your friend…"
    voice audio.taiga_vs25_line34
    t "I wanted to be like you so bad that I couldn’t see past my own anger…"
    voice audio.taiga_vs25_line35
    t "I kept blaming everyone for my own mistakes… I was so stupid…"

    show cg resolution13 with Dissolve(0.25)
    t "..."
    voice audio.taiga_vs25_line36
    t "*sniff*"
    voice audio.keitaro_vs25_line20
    k "Taiga…"
    voice audio.taiga_vs25_line37
    t "I… I’m really sorry, Keitaro…"

    show cg resolution14 with Dissolve(0.25)
    voice audio.taiga_vs25_line38
    t "I’m sorry I tried to make your stay here a living hell…"

    show cg resolution15 with Dissolve(0.25)
    voice audio.keitaro_vs25_line21
    k "It’s alright, Taiga… I still forgive you. There’s no reason to hate you, even now. It wouldn’t do either of us any good…"
    voice audio.taiga_vs25_line39
    t "N-Nobody’s ever talked to me like this before…"
    voice audio.taiga_vs25_line40
    t "I-I don’t deserve your friendship, not after everything… but… I… I’m more than willing to be your friend…"
    voice audio.taiga_vs25_line41
    t "I’m just so sorry for everything, Keitaro…"
    voice audio.keitaro_vs25_line22
    k "It’s alright… You don’t have to say you’re sorry, Taiga…"
    voice audio.taiga_vs25_line42
    t "*cries*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}But you don’t know how happy I am that you did.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    show keitaro_camp at p5_1
    show keitaro talking1 at p5_1
    show hiro2_camp at p5_3
    show hiro2 normal2 at p5_3
    show hunter2_camp at p5_2
    show hunter2 normal2 at p5_2
    show yoichi2_camp at p5_4
    show yoichi2 normal2 at p5_4
    show natsumi2_camp at p5_5
    show natsumi2 serious1 at p5_5
    voice audio.keitaro_v_greeting1
    k "Hi, everyone… I’m back."

    show hunter2_camp at p5_1
    show hunter2 normal2 at p5_1
    show hiro2_camp at p5_2
    show hiro2 normal2 at p5_2
    show keitaro_camp at p5_3
    show keitaro talking1 at p5_3
    with move

    show yoichi2 talking3 at p5_4
    voice audio.yoichi_v_keitaro10
    yi "Feelin’ any better?"

    voice audio.keitaro_v_agree6b
    k "Yes…"

    hide natsumi2_camp
    hide natsumi2 serious1
    show natsumi_camp at p5_5
    show natsumi sigh1 at p5_5
    voice audio.natsumi_v_sigh3
    n "We were worried that you might have wanted some company…"

    hide hiro2_camp
    hide hiro2 normal2
    show hiro_camp at p5_2
    show hiro annoyed1 at p5_2

    hi "But stupid Wolfboy told us you needed some space!"

    show yoichi2 angry1 at p5_4
    voice audio.yoichi_v_annoyed5a1
    yi "You guys really don’t know when to shut your mouths, do you?"

    show keitaro surprised1 at p5_3
    voice audio.keitaro_v_response4
    k "Please don’t worry, I’m fine… Thank you, guys."

    hide natsumi_camp
    hide natsumi sigh1
    show natsumi2_camp at p5_5
    show natsumi2 confused1 at p5_5
    voice audio.natsumi_v_unsure3
    n "Are you sure, Keitaro?"

    hide hiro_camp
    hide hiro annoyed1
    show hiro2_camp at p5_2
    show hiro2 sad1 at p5_2
    voice audio.hiro_v_sympathy1
    hi "If you need somebody to vent to, you can always talk to us!"

    show keitaro compassion1 at p5_3
    voice audio.keitaro_v_agree5a
    k "Yup! I’m really alright – today was just tiring, with so many things happening."
    k "It really sucks that my journal was burnt up like that but… there’s nothing we can do about it now! "

    show keitaro compassion2 at p5_3
    voice audio.keitaro_v_conjunction2b
    k "Actually, we have plenty of time left at the camp for me take new pictures and start all over again!"

    hide hunter2_camp
    hide hunter2 normal2
    show hunter_camp at p5_1
    show hunter shy1 at p5_1
    voice audio.hunter_v_amazed1
    hu "It’s amazing how you’re still so optimistic about all this, Keitaro…"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at p5_5
    show natsumi laugh3 at p5_5
    voice audio.natsumi_v_laugh2
    n "Looks like Keitaro always keeps the third Buddy Law: “A buddy always shows a bright smile on his face!” on his mind!"

    show yoichi2 annoyed3 at p5_4
    voice audio.yoichi_v_annoyed5a1
    yi "Seriously, Mr. Perfect?"

    show yoichi2 talking4 at p5_4
    voice audio.yoichi_v_annoyed2
    yi "Anyway! If Keitaro says he’s fine, then he’s fine! After all he’s been through, this is nothing to him! Isn’t that right, Keitaro?"

    show keitaro compassion2 at p5_3
    voice audio.keitaro_v_gratitude3b
    k "R-Right…! T-Thank you, everyone… *sniff*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Everyone was really worried about me…{/i}"
    k "{i}They really do try so hard to make me feel better whenever I’m down… I don’t know what I would do without them…{/i}"
    k "{i}This must be the warmth Taiga was yearning for… {/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day22_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
