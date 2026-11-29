label day21_hunter:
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
    g "Alright, as discussed, we have gathered here today to discuss the camp’s future!"
    g "We’re all aware of the camp’s current situation. We have to make some changes around here if we want to keep this place open, and we need to make them fast."

    show goro confused1 at p4_2
    voice audio.goro_v_thinking2a
    g "The main problem lies with this camp’s financial standing. With no sponsors to back us up, we are barely holding this place together with the funds we have in reserve."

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
    yo "You’re right, sir. With minimal funds, not only will we be struggling with our monthly bills; we also may not be able to provide a variety of activities for our campers in the near future."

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
    g "In addition, persuading an investor might be nothing more than a pipe dream right now, considering our reputation and the recent shutdown of our two other branches."

    show yoshinori confused2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "How about we focus instead on getting more recruits for the next summer while we look for probable investors? "
    yo "I’m sure if we gather enough enrollees, the funds that will come with them should suffice to run the camp for a year. We can keep it running like that until we find an investor. "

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
    yu "Isn’t that too risky, Yoshi..? Using the only funds we have left on a gamble of faith?"

    show goro talking2 at p4_2
    voice audio.goro_v_agree5
    g "That is true, dear. Although, I believe it’s a risk worth taking."

    hide aiden2_camp
    hide aiden2 sad1
    show aiden_camp at p4_4
    show aiden talking2 at p4_4
    voice audio.aiden_v_happy2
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
    g "You can’t be serious, Yoshinori. Everyone in the neighboring areas has heard the negative rumors surrounding our camp."

    show goro2 angry7 at p4_2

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
    g "Y-You’ve got to be kidding me! Should we really stoop so low?! It’s humiliating to go door to door just to beg!"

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
    g "All of these are time-consuming tasks, and I don’t know if I can manage to organize them all alone…"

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
    play music outdoors loop
    play bgsound birds loop

    show hunter_sleep at center
    show hunter talking2 at center
    voice audio.hunter_v_keitaro2
    hu "Keitaro?"

    show hunter talking1 at center
    voice audio.hunter_v_keitaro4
    hu "Keitaro, wake up."

    show hunter_sleep at left2
    show hunter talking1 at left2
    with move

    show keitaro2_sleep at right2
    show keitaro2 tired3 at right2
    with dissolve

    voice audio.keitaro_v_mnn1a
    k "Nnn... What time is it…?"

    show hunter worry2 at left2
    voice audio.hunter_v_thinking1
    hu "It’s only seven in the morning… but it looks like we’re the only ones left here."

    hide keitaro2_sleep
    hide keitaro2 tired3
    show keitaro_sleep at right2
    show keitaro surprised1 at right2
    voice audio.keitaro_v_surprised7
    k "E-Eh? Really? Even Yoichi and Hiro?"

    show hunter talking1 at left2
    voice audio.hunter_v_agree4c2
    hu "Yes. I guess they got enough rest after sleeping since sunset yesterday and got up early."

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking1
    k "You think they’re already out to do an activity?"

    show hunter thinking2 at left2
    voice audio.hunter_v_thinking2
    hu "Hmm… I’m not really sure. Natsumi or the scoutmasters would’ve woken us up if there was an activity."
    hu "I think we should take a quick shower, then get into our uniforms, then find out what’s up."

    show keitaro talking2 at right2
    voice audio.keitaro_v_agree5a
    k "Alright, Hunter!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_bathroom_day with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro_sleep at left2
    show keitaro normal1 at left2
    show hunter_sleep at right2
    show hunter talking2 at right2
    voice audio.hunter_v_keitaro2
    hu "I’ll go use this cubicle, okay Keitaro?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_sure1
    k "Sure, Hunter…! "

    hide hunter_sleep
    hide hunter talking2
    with dissolve

    show keitaro_sleep at center
    show keitaro talking1 at center
    with move

    voice audio.keitaro_v_agree5a
    k "Alright, time to wash up…"

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro_naked at center
    show keitaro relief1 at center
    with dissolve

    play bgsound sfxloop_shower loop
    voice audio.keitaro_v_relief5a
    k "Fwahh, that feels nice..."

    show keitaro relief2 at center
    k "And it's so peaceful in here right now..."

    hide keitaro_naked
    hide keitaro relief1
    show keitaro2_naked at center
    show keitaro2 thinking1 at center
    k "Nobody else is around... It's just me and Hunter..."

    show keitaro2 thinking2 at center
    k "Me... and Hunter... taking a shower."

    hide keitaro2_naked
    hide keitaro2 thinking2
    show keitaro_naked_blush1 at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_aah2
    k "Ahhh... Why am I suddenly thinking about this?"
    k "What’s going on with me…? Why do I feel so weird so early in the morning…?"

    voice audio.hunter_v_keitaro1
    hu "Say, Keitaro? What do you think they’re doing out there this early?"

    show keitaro shy1 at center
    voice audio.keitaro_v_aah2
    k "A-Ah…! Umm… I’m not really sure, Hunter...!"

    voice audio.hunter_v_laugh1
    hu "Haha! Maybe we should just scrub up quick if we wanna find out, huh?"
    k "{i}(Ah! This is bad! I keep thinking dirty thoughts about Hunter…!){/i}"
    k "{i}(It’s been like, what… three days since I last saw Hunter naked and got to do things with him? Should I…?){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(It’s been like, what… three days since I last saw Hunter naked and got to do things with him? Should I…?){fast}{/i}"
        "Invite for a quickie.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_naked_blush1
            hide keitaro shy1
            show keitaro2_naked_blush1 at center
            show keitaro2 awkward2 at center
            voice audio.keitaro_v_hunter4
            k "H-Hey, Hunter, why don't you come over here for a minute, and we'll have some fun? "

            voice audio.hunter_v_confused1
            hu "Huh? "

            hide keitaro2_naked_blush1
            hide keitaro2 awkward2
            show keitaro_naked_blush1 at center
            show keitaro talking1 at center
            voice audio.keitaro_v_rush3b
            k "Come on. It's been a while, and I know you want to play a little too."

            voice audio.hunter_v_question3a
            hu "Y-You mean like… do ‘it’? Right now…?"

            hide keitaro_naked_blush1
            hide keitaro talking1
            show keitaro2_naked at center
            show keitaro2 talking1 at center
            voice audio.keitaro_v_agree2
            k "Y-Yeah…! H-Haha..! It’ll be quick, I promise!"

            voice audio.hunter_v_doubt2
            hu "Umm… As much as I want to… I think everyone might have already assembled outside, Keitaro… "

            show keitaro2 thinking1 at center
            voice audio.keitaro_v_oh4
            k "Oh…"

            jump day21_aftershowerhunter
        "Don't force it.":
            $ working = True
            hide keitaro_naked_blush1
            hide keitaro shy1
            show keitaro2_naked at center
            show keitaro2 worry1 at center
            k "{i}(No, I shouldn’t. I can’t just ask him to do that with me first thing in the morning.){/i}"
            k "{i}(I should just let it go this time. I’m sure I’ll get another chance later, anyway.){/i}"

            jump day21_aftershowerhunter
        "Save water. Shower together.":
            $ working = True
            hide keitaro_naked_blush1
            hide keitaro shy1
            show keitaro2_naked_blush1 at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_thinking3
            k "Umm… Hunter? It’s been a while since we last took a shower together…"

            show keitaro2 thinking3 at center
            voice audio.keitaro_v_perv1a
            k "I was wondering if you wanted to-"

            voice audio.hunter_v_doubt2
            hu "Umm… Aren’t we doing that right now?"

            show keitaro2 worry2 at center
            voice audio.keitaro_v_aah2
            k "A-Ah… I mean like… together in one cubicle… you know… to save water??"

            voice audio.hunter_v_surprised2
            hu "O-Oh…"

            hide keitaro2_naked_blush1
            hide keitaro2 worry2
            show keitaro_naked_blush1 at center
            show keitaro shy2 at center
            voice audio.keitaro_v_well2
            k "Only if you don’t mind, that is…!"

            voice audio.hunter_v_conjunction4b1
            hu "W-Well… I don’t mind, but-"

            show keitaro talking1 at center
            voice audio.keitaro_v_okay1
            k "Okay! I’ll be right there!"
        "Offer to wash Hunter's back.":
            $ working = True
            $ score_hunter += 1
            hide keitaro_naked_blush1
            hide keitaro shy1
            show keitaro2_naked_blush1 at center
            show keitaro2 thinking2 at center
            voice audio.keitaro_v_thinking3
            k "Umm… Hunter? It’s been a while since we last took a shower together…"

            show keitaro2 thinking3 at center
            voice audio.keitaro_v_perv1a
            k "I was wondering if it's okay... if I wash your back…?"

            voice audio.hunter_v_doubt2
            hu "Umm… Right now?"

            show keitaro2 thinking1 at center
            voice audio.keitaro_v_agree4a
            k "Y-Yeah… If you don’t mind."

            voice audio.hunter_v_conjunction4b1
            hu "W-Well… I don’t mind, but-"

            hide keitaro2_naked_blush1
            hide keitaro2 thinking1
            show keitaro_naked_blush1 at center
            show keitaro talking1 at center
            voice audio.keitaro_v_okay1
            k "Okay! I’ll be right there!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene cg hunter3v2_1 with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop
    play bgsound sfxloop_shower loop

    voice audio.hunter_vsu8_line1
    hu "O-Oh…! Keitaro!"
    k "...!"
    k "{i}(Seeing Hunter like this feels so familiar.. And for some reason, he looks so much sexier with his whole body lathered in soap...){/i}"
    k "{i}(I’m not sure if I’ll ever get used to seeing how smooth and pearly his skin is, especially when it’s so slippery like this…){/i}"

    voice audio.hunter_vsu8_line2
    hu "Something the matter, Keitaro? A-Aren’t you coming in?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "Something the matter, Keitaro? A-Aren’t you coming in?{fast}"
        "Here comes the train!":
            $ working = True
            $ score_hunter -= 1
            show cg hunter3v2_2 with Dissolve(0.25)
            voice audio.keitaro_vsu8_line1a1
            k "Are you ready for the train, Hunter? ‘Cuz here it comes!"

            voice audio.hunter_vsu8_line3a1
            hu "Umm… Keitaro, what are you doing?"

            voice audio.keitaro_vsu8_line1a2
            k "O-Oh, sorry, Hunter. I just thought that-"

            voice audio.keitaro_vsu8_line1a3
            k "N-Nevermind."

            voice audio.hunter_vsu8_line3a2
            hu "Anyway, I'm done now. I'll just rinse off, okay Keitaro?"

            voice audio.keitaro_vsu8_line1a4
            k "A-Ah… Sure, Hunter."
            k "{i}(Oh, no… I might have made things awkward between us…){/i}"
            k "{i}(Wait. Maybe I can still save this. Maybe I can--){/i}"

            voice audio.aiden_vsu8_line1
            mys_aiden "Yoo-hoo!"

            voice audio.hunter_vsu8_line4
            show cg hunter3v2_3 with Dissolve(0.25)
            hu "W-Who’s that…?!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_bathroom_day with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound sfxloop_shower loop

            show keitaro_naked at left2
            show keitaro surprised1 at left2
            show hunter_naked at right2
            show hunter surprised1 at right2
            voice audio.aiden_v_angry1
            a "Keitaro? Hunter? Are you two in there???"

            voice audio.hunter_v_surprised1
            hu "O-Oh…! It’s Sir Aiden…!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_yessir1a
            k "Yes, sir! We’re just taking a shower!"

            voice audio.aiden_v_agree7a
            a "Gotcha! You two might wanna hurry up a little, though. Everyone’s already gathered at the mess hall!"
            a "Just catch up as soon as you finish, alright?"

            show keitaro talking2 at left2
            voice audio.keitaro_v_yessir1b
            k "Y-Yes, sir…! We’ll be right there!"

            voice audio.aiden_v_goodbye1
            a "Seeya!"

            show hunter thinking2 at right2
            voice audio.hunter_v_thinking1
            hu "I guess we should finish up now."

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree5b
            k "Okay, Hunter…"
        "Oops! I dropped the soap!":
            $ working = True
            show cg hunter3v2_2 with Dissolve(0.25)
            voice audio.keitaro_vsu8_line1b1
            k "Oops! I dropped the soap! "

            voice audio.keitaro_vsu8_line1b2
            k "Let me just pick it up aaand... "

            show cg hunter3v2_4 with Dissolve(0.25)
            voice audio.hunter_vsu8_line3b1
            hu "A-Ah, Keitaro! Don’t put your face too close over there…!"

            voice audio.keitaro_vsu8_line1b3
            k "O-Oh… Umm…"

            voice audio.hunter_vsu8_line3a2
            hu "Anyway, I'm done now. I'll just rinse off, okay Keitaro?"

            voice audio.keitaro_vsu8_line1a4
            k "A-Ah… Sure, Hunter."
            k "{i}(Oh, no… I might have made things awkward between us…){/i}"
            k "{i}(Wait. Maybe I can still save this. Maybe I can--){/i}"

            voice audio.aiden_vsu8_line1
            mys_aiden "Yoo-hoo!"

            show cg hunter3v2_3 with Dissolve(0.25)
            voice audio.hunter_vsu8_line4
            hu "W-Who’s that…?!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_bathroom_day with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound sfxloop_shower loop

            show keitaro_naked at left2
            show keitaro surprised1 at left2
            show hunter_naked at right2
            show hunter surprised1 at right2
            voice audio.aiden_v_angry1
            a "Keitaro? Hunter? Are you two in there???"

            voice audio.hunter_v_surprised1
            hu "O-Oh…! It’s Sir Aiden…!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_yessir1a
            k "Yes, sir! We’re just taking a shower!"

            voice audio.aiden_v_agree7a
            a "Gotcha! You two might wanna hurry up a little, though. Everyone’s already gathered at the mess hall!"
            a "Just catch up as soon as you finish, alright?"

            show keitaro talking2 at left2
            voice audio.keitaro_v_yessir1b
            k "Y-Yes, sir…! We’ll be right there!"

            voice audio.aiden_v_goodbye1
            a "Seeya!"

            show hunter thinking2 at right2
            voice audio.hunter_v_thinking1
            hu "I guess we should finish up now."

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree5b
            k "Okay, Hunter…"
        "What what in the butt.":
            $ working = True
            $ score_hunter += 1
            voice audio.keitaro_vsu8_line1c1
            k "Ah…! W-What?"

            voice audio.keitaro_vsu8_line1c2
            k "Oh, right…! Here, Hunter. Why don’t you let me scrub those suds off? "

            show cg hunter3v2_5 with Dissolve(0.25)
            voice audio.hunter_vsu8_line3c1
            hu "Umm… Sure thing, Keitaro. "

            voice audio.keitaro_vsu8_line1c3
            k "I think you may have missed a spot right… here-"

            show cg hunter3v2_6 with Dissolve(0.25)
            voice audio.hunter_vsu8_line3c2
            hu "Wah, Keitaro…!"
            k "{i}(Ah, Hunter's butt feels so nice and plump in my hands. It’s been a while since I last touched it like this…){/i}"
            k "{i}(And the soap around his skin is making it so slippery and easier to massage him. I could just rub his butt like this all day!){/i}"

            show cg hunter3v2_7 with Dissolve(0.25)
            voice audio.hunter_vsu8_line3c3
            hu "K-Keitaro… If you keep doing that, I’ll-"
            k "{i}(I continued to grope Hunter's squishy cheeks, feeling them tremble slightly against my palms.){/i}"

            show cg hunter3v2_8 with Dissolve(0.25)
            voice audio.hunter_vsu8_line3c4
            hu "Mnn…"
            k "{i}(As I continued to squeeze Hunter harder and harder, I couldn't help but notice his dick was rising in front of him...){/i}"

            voice audio.keitaro_vsu8_line1c4
            k "Glad you’re liking it so far, Hunter… Want me to take it up a n-"

            show cg hunter3v2_9 with Dissolve(0.25)
            voice audio.aiden_vsu8_line1
            mys_aiden "Yoo-hoo!"
            voice audio.hunter_vsu8_line4
            hu "W-Who’s that…?!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_bathroom_day with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound sfxloop_shower loop

            show keitaro_naked_hard_blush1 at left2
            show keitaro surprised1 at left2
            show hunter_naked_hard_blush1 at right2
            show hunter surprised1 at right2
            voice audio.aiden_v_angry1
            a "Keitaro? Hunter? Are you two in there???"

            voice audio.hunter_v_surprised1
            hu "O-Oh…! It’s Sir Aiden…!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_yessir1a
            k "Yes, sir! We’re just taking a shower!"

            voice audio.aiden_v_agree7a
            a "Gotcha! You two might wanna hurry up a little, though. Everyone’s already gathered at the mess hall!"
            a "Just catch up as soon as you finish, alright?"

            show keitaro talking2 at left2
            voice audio.keitaro_v_yessir1b
            k "Y-Yes, sir…! We’ll be right there!"

            voice audio.aiden_v_goodbye1
            a "Seeya!"
            k "{i}(I guess this isn’t the time for Hunter and I to play with each other...){/i}"
            k "{i}(It's a shame. We were just getting started... but I guess it'll have to wait until everyone isn't waiting for us like this.){/i}"

            show keitaro compassion1 at left2
            voice audio.keitaro_v_well1
            k "Well, it was fun while it lasted. "

            show hunter sad1 at right2
            voice audio.hunter_v_thinking1
            hu "I guess we should rinse off for now, huh, Keitaro?"

            show keitaro compassion2 at left2
            show keitaro_sweat1 at left2
            voice audio.keitaro_v_agree5a
            k "R-Right…"
        "Butt scrub!":
            $ working = True
            $ score_hunter += 1
            voice audio.keitaro_vsu8_line1d1
            k "Oh, right…! Here, Hunter. Let me help you scrub your back now…!"

            show cg hunter3v2_10 with Dissolve(0.25)
            voice audio.hunter_vsu8_line3d1
            hu "A-Ah… Alright, Keitaro. "

            show cg hunter3v2_6 with Dissolve(0.25)
            voice audio.hunter_vsu8_line3c2
            hu "Wah, Keitaro…!"
            k "{i}(Ah, Hunter's butt feels so nice and plump in my hands. It’s been a while since I last touched it like this…){/i}"
            k "{i}(And the soap around his skin is making it so slippery and easier to massage him. I could just rub his butt like this all day!){/i}"

            show cg hunter3v2_7 with Dissolve(0.25)
            voice audio.hunter_vsu8_line3c3
            hu "K-Keitaro… If you keep doing that, I’ll-"
            k "{i}(I continued to grope Hunter's squishy cheeks, feeling them tremble slightly against my palms.){/i}"

            show cg hunter3v2_8 with Dissolve(0.25)
            voice audio.hunter_vsu8_line3c4
            hu "Mnn…"
            k "{i}(As I continued to squeeze Hunter harder and harder, I couldn't help but notice his dick was rising in front of him...){/i}"

            voice audio.keitaro_vsu8_line1c4
            k "Glad you’re liking it so far, Hunter… Want me to take it up a n-"

            show cg hunter3v2_9 with Dissolve(0.25)
            voice audio.aiden_vsu8_line1
            mys_aiden "Yoo-hoo!"

            voice audio.hunter_vsu8_line4
            hu "W-Who’s that…?!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_bathroom_day with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound sfxloop_shower loop

            show keitaro_naked_hard_blush1 at left2
            show keitaro surprised1 at left2
            show hunter_naked_hard_blush1 at right2
            show hunter surprised1 at right2
            voice audio.aiden_v_angry1
            a "Keitaro? Hunter? Are you two in there???"

            voice audio.hunter_v_surprised1
            hu "O-Oh…! It’s Sir Aiden…!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_yessir1a
            k "Yes, sir! We’re just taking a shower!"

            voice audio.aiden_v_agree7a
            a "Gotcha! You two might wanna hurry up a little, though. Everyone’s already gathered at the mess hall!"
            a "Just catch up as soon as you finish, alright?"

            show keitaro talking2 at left2
            voice audio.keitaro_v_yessir1b
            k "Y-Yes, sir…! We’ll be right there!"

            voice audio.aiden_v_goodbye1
            a "Seeya!"
            k "{i}(I guess this isn’t the time for Hunter and I to play with each other...){/i}"
            k "{i}(It's a shame. We were just getting started... but I guess it'll have to wait until everyone isn't waiting for us like this.){/i}"

            show keitaro compassion1 at left2
            voice audio.keitaro_v_well1
            k "Well, it was fun while it lasted. "

            show hunter sad1 at right2
            voice audio.hunter_v_thinking1
            hu "I guess we should rinse off for now, huh, Keitaro?"

            show keitaro compassion2 at left2
            show keitaro_sweat1 at left2
            voice audio.keitaro_v_agree5a
            k "R-Right…"
    jump day21_aftershowerhunter

label day21_aftershowerhunter:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_day with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop

    show hunter_camp at p5_1
    show hunter normal1 at p5_1
    show keitaro_camp at p5_2
    show keitaro talking1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal2 at p5_3
    show hiro_camp at p5_4
    show hiro normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    voice audio.keitaro_v_greeting1
    k "Hey, guys! We’re here!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_greeting3b
    n "Good morning, Keitaro, Hunter! "

    show hunter smile2 at p5_1
    voice audio.hunter_v_laugh2
    hu "Did we miss anything?"

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_denial2
    n "Not at all! We’re still waiting for the other campers! This assembly is a lot earlier than usual, anyways."

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh. I can’t believe we woke up early for this."

    show natsumi amazed1 at p5_3
    voice audio.natsumi_v_impressed2
    n "I’m impressed you and Hiro were able to get up at this hour, though~! Good for you two!"

    show hiro pout3 at p5_4
    voice audio.hiro_v_hmph2
    hi "Hmph! It’s only because stupid Wolfboy here slept on my bed last night and kept kicking me in the face!"

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hiro8
    yi "Stop complaining, Torch-head! You kept hugging my leg like a monkey on a tree!"

    voice audio.yoshinori_v_greeting1
    yo "Attention!"

    show natsumi surprised1 at p5_3
    voice audio.natsumi_v_surprised1
    n "Oh! Looks like the scoutmasters are about to announce!"

    hide hunter_camp
    hide hunter smile2
    hide keitaro_camp
    hide keitaro talking1
    hide natsumi_camp
    hide natsumi surprised1
    hide hiro_camp
    hide hiro pout3
    hide yoichi_camp
    hide yoichi playful1
    with dissolve

    show yuri_camp at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori talking2 at center
    show aiden_camp at right
    show aiden normal1 at right
    with dissolve

    voice audio.yoshinori_v_campers1a
    yo "Alright, campers! Listen up. We've gathered you all here today because my fellow scoutmasters and I have decided we need your help! "
    yo "Most of you aren't aware of it, and I didn't want to burden you with it... but..."

    show yoshinori sigh1 at center
    voice audio.yoshinori_v_sigh1
    yo "I regret to inform you all that Camp Buddy is in a tight situation... But after discussing it with your scoutmasters and our camp president, we've come up with a solution!"

    show yoshinori laugh1 at center
    voice audio.yoshinori_v_conjunction5a
    yo "We are all a big family here and every family should deal with their problems openly and together."
    yo "Thus, we’ll be asking for all of your help to get the camp back on its feet!"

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

    show natsumi_camp at p5_3
    show natsumi grin1 at p5_3
    show hiro_camp at p5_4
    show hiro excited1 at p5_4
    show keitaro_camp at p5_2
    show keitaro excited1 at p5_2
    show hunter_camp at p5_1
    show hunter smile3 at p5_1
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.keitaro_v_happy2
    k "Guys! This is our chance to help the camp!"

    show natsumi excited1 at p5_3
    voice audio.natsumi_v_yeah1
    n "Y-You’re right, Keitaro! I’m so glad the scoutmasters are letting us work too!"
    n "We’ll get the chance to show the community all the excellent skills we’ve learned here while giving them the opportunity to give back at the same time!"

    show hunter excited1 at p5_1
    voice audio.hunter_v_compliment1c1
    hu "It sounds like something totally new to do as well… I’m sure this will be fun!"

    show hiro talking2 at p5_4
    voice audio.hiro_v_surprised1a
    hi "Ohhh, maybe some new campers will see those flyers just like I did and decide to come!"

    show keitaro laugh2 at p5_2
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
    yo "I’ll be in charge of getting the word out to the public."
    yo "We will go door to door to promote Camp Buddy, handing out flyers to the community to publicize our camp and possibly gather potential enrollees for next year!"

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

    show natsumi2_camp at p5_3
    show natsumi2 normal1 at p5_3
    show hiro_camp at p5_4
    show hiro excited1 at p5_4
    show keitaro_camp at p5_2
    show keitaro excited2 at p5_2
    show hunter_camp at p5_1
    show hunter smile1 at p5_1
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    with dissolve

    voice audio.keitaro_v_excited1
    k "This is exciting! There are so many different activities for us to try!!"
    k "What is everyone going to volunteer to work on?"

    show natsumi2 thinking2 at p5_3
    voice audio.natsumi_v_thinking3a
    n "I’m thinking of trying some of the advertising activities!"

    show hunter talking2 at p5_1
    voice audio.hunter_v_conjunction2a
    hu "Ms. Yuri mentioned something about art. I might volunteer for that…"

    show hiro laugh2 at p5_4
    voice audio.hiro_v_laugh2
    hi "I kinda got my eye on that bake sale, though!"

    show keitaro smile1 at p5_2
    voice audio.keitaro_v_laugh4
    k "I already knew that you were going for that one as soon as Sir Aiden said it."

    show hiro surprised1 at p5_4
    voice audio.hiro_v_surprised1a
    hi "Oh, boy! This is gonna be so cool! I’ve never really sold anything I’ve cooked before~"

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p5_3
    show natsumi talking2 at p5_3
    voice audio.natsumi_v_yoichi4
    n "Are you gonna tag along with Hiro today too, Yoichi?"

    show yoichi angry3 at p5_5
    voice audio.yoichi_v_disagree3
    yi "Nah. I’ll go find something else to do. Away from Torch-head."

    show hiro laugh1 at p5_4
    voice audio.hiro_v_laugh1
    hi "Hehe, don’t come running back to me when you get bored, Wolfboy!"

    show natsumi laugh1 at p5_3
    voice audio.natsumi_v_laugh1
    n "I suppose Hunter and Keitaro here already have something planned for the activity as well! "
    n "I guess we’ll all see each other again once we finish our activities for the day, then?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_sure1
    k "Sure thing, Natsumi! Good luck with your activities, everyone! "

    show natsumi smile1 at p5_3
    voice audio.natsumi_v_goodbye1
    n "We’ll be on our way then! Have fun, guys!"

    hide natsumi_camp
    hide natsumi smile1
    hide hiro_camp
    hide hiro laugh1
    hide yoichi_camp
    hide yoichi angry3
    with dissolve

    show hunter_camp at left2
    show hunter smile1 at left2
    show keitaro_camp at right2
    show keitaro talking1 at right2
    with move

    voice audio.keitaro_v_hunter10
    k "So, Hunter~ You said you were going to help with something related to art, right?"

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at left2
    show hunter2 thinking2 at left2
    voice audio.hunter_v_thinking1
    hu "Hmm… Yeah. Ms. Yuri mentioned something about making brochures. That seems like something I could help with!"

    hide hunter2_camp
    hide hunter2 thinking2
    show hunter_camp at left2
    show hunter talking2 at left2
    voice audio.hunter_v_keitaro2
    hu "How about you, Keitaro?"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at right2
    show keitaro2 talking2 at right2
    voice audio.keitaro_v_well1
    k "Well… I’m not really sure… If you don't mind, I could tag along for the brochure making."
    k "I do know a little about what makes a good picture, though! "

    show hunter surprised1 at left2
    voice audio.hunter_v_surprised1
    hu "Oh! That does sound cool! I’d be happy to do the activity with you~"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_rush1
    k "Let’s go then! I’m sure Ms. Yuri’s just waiting for us at the scoutmaster’s office~ "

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
    play bgsound birds loop

    show yuri_camp at left
    show yuri talking4 at left
    show hunter_camp at center
    show hunter normal1 at center
    show keitaro_camp at right
    show keitaro normal1 at right
    voice audio.yuri_v_greeting1
    yu "Oh! Hello there, you two~"

    show hunter smile1 at center
    voice audio.hunter_v_yuri2
    hu "Good morning, Ms. Yuri! We’re here to help out with the brochures!"

    show yuri laugh1 at left
    voice audio.yuri_v_giggle1
    yu "Hihi, I was actually expecting you, Mr. Springfield."
    yu "And I’m so glad you’ve brought in Mr. Nagame as well! We really could use all the help we can get!"

    show hunter talking2 at center
    voice audio.hunter_v_doubt1
    hu "What can we do to help out, Ms. Yuri? "

    show yuri talking2 at left
    voice audio.yuri_v_conjunction5a
    yu "Well, Hunter… I’m planning on quite a lot of things to make use of my scouts’ creative talents! "
    yu "We’ll be reworking our old brochures, and making posters for Scoutmaster Yoshinori to hand out and paste as they go out into town."

    show yuri thinking1 at left
    voice audio.yuri_v_thinking1
    yu "The problem is I don’t have any real experience in coming up with eye-catching advertising material."
    yu "So, I’ll be in charge of printing them as well as mass production after the design is completed!"

    show yuri talking1 at left
    voice audio.yuri_v_conjunction4
    yu "For now, I’ll just be guiding you guys on how the poster should look. Is that fine? "

    show hunter talking1 at center
    voice audio.hunter_v_surprised1
    hu "O-Oh, yes! I’d be honored to help make the official Camp Buddy poster! "

    show keitaro amazed1 at right
    voice audio.keitaro_v_amazed2
    k "Wow, Hunter! Your first step to showing everyone how good you are at art! Just imagine – your work is actually gonna be printed and copied for everyone to see! "
    k "And it’ll help Camp Buddy out so much too! "

    show hunter excited1 at center
    voice audio.hunter_v_agree4c3
    hu "Yeah, I’m getting really excited about it! I already have a lot of ideas in mind!"

    show yuri talking2 at left
    voice audio.yuri_v_conjunction5b
    yu "Well, I just love the enthusiasm, Hunter! But how about we settle with creating the brochures for today? "
    yu "We can develop the posters right after we finish that~"

    show hunter smile1 at center
    voice audio.hunter_v_agree2b
    hu "Okay, Ms. Yuri!"
    hu "Can I know what you had in mind for it before I start with the drafts, Ms. Yuri? "

    show yuri talking3 at left
    voice audio.yuri_v_agree2a
    yu "Ahh, yes! I’ve already written what needs to be included here. But I’ll leave the layout of everything up to you, Hunter!"
    yu "And of course, we’ll also be providing all the materials you need to start! Here you boys go!"

    show yuri laugh2 at left
    voice audio.yuri_v_giggle1
    yu "I’m sure you boys will also want to do this in the privacy of your cabin, so why don’t you go ahead there, and we’ll check on your progress later. "

    show hunter smile1 at center
    voice audio.hunter_v_gratitude2
    hu "Thank you, Ms. Yuri. We’ll get started on it right away! "

    show hunter talking1 at center
    voice audio.hunter_v_keitaro1
    hu "Come on, Keitaro!"

    show yuri talking2 at left
    voice audio.yuri_v_wait2
    yu "W-Wait, Hunter. We still have to—"

    hide hunter_camp
    hide hunter talking1
    hide keitaro_camp
    hide keitaro amazed1
    with moveoutright

    show yuri surprised1 at left
    yu "--wait for other possible helpers…"

    show yuri_camp at center
    show yuri compassion1 at center
    with move

    yu "..."

    show yuri smile2 at center
    voice audio.yuri_v_giggle1
    yu "Hunter really has grown so much ever since we started this term."
    yu "I’m so glad he’s finally opening himself up to everything he can do! I guess I should consider myself lucky I’m able to watch and help him grow!"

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
    play music greatest_memories_casual loop
    play bgsound birds loop

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show hunter2_camp at right2
    show hunter2 talking1 at right2
    voice audio.hunter_v_agree2c
    hu "Okay… How about… this one?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_amazed2
    k "That looks good too, Hunter! I think Ms. Yuri would approve any of these drafts!"

    show hunter2 thinking1 at right2
    voice audio.hunter_v_thinking1
    hu "Hmm… I’m not sure about the color of this last one, though… "
    hu "It might not be the best choice for an invitational brochure."

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at right2
    show hunter thinking2 at right2
    voice audio.hunter_v_doubt2
    hu "I’ll go try it with a different theme!"

    show keitaro laugh3 at left2
    voice audio.keitaro_v_laugh1
    k "Haha! Looks like you’re really enjoying yourself, Hunter! "

    show hunter surprised1 at right2
    voice audio.hunter_v_surprised1
    hu "O-Oh haha, yes, Keitaro! It’s been a while since I last colored in my drawings. "
    hu "I’ve really just been sketching in black and white ever since I joined the camp."

    show hunter smile1 at right2
    voice audio.hunter_v_conjunction1c2
    hu "But anyway! I wanna try this color next! And probably add just a few more details too!"

    show keitaro smile1 at left2
    k "{i}(It’s really interesting how Hunter almost becomes a different person whenever he’s working with art.){/i}"

    show keitaro smile2 at left2
    k "{i}(I can tell just how happy his art makes him whenever he lets himself get lost in it…){/i}"

    show keitaro talking1 at left2
    voice audio.keitaro_v_hunter1
    k "Say, Hunter. I’ve been thinking about what you told me yesterday…"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking1
    k "I know you probably haven’t considered this, but…"

    show keitaro compassion1 at left2
    k "I could honestly see you attending an art school after the summer!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "I mean… with your passion and skill, I know you’d be successful if you really choose to pursue it!"

    show hunter confused1 at right2
    voice audio.hunter_v_really1
    hu "You really think so, Keitaro…?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "I know so!"

    hide hunter_camp
    hide hunter confused1
    show hunter2_camp at right2
    show hunter2 talking2 at right2
    voice audio.hunter_v_denial4
    hu "But… what about my parents…? I… I’m really just not sure they’d like that idea."

    $ shuffle_menu()
    $ working = False
    menu:
        hu "But… what about my parents…? I… I’m really just not sure they’d like that idea.{fast}"
        "But isn't this what makes you really happy?":
            $ working = True
            $ score_hunter += 2
            show keitaro talking2 at left2
            voice audio.keitaro_v_hunter10
            k "But isn't this what makes you really happy?"

            show keitaro smile1 at left2

            k "I’m sure your parents will support you if they see how much you love art!"
        "Have you tried convincing them?":
            $ working = True
            $ score_hunter += 1
            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking1
            k "Have you at least tried convincing them that art is probably what will make you really happy…?"
        "Your parents aren't the most supportive people, huh?":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at left2
            show keitaro2 sigh2 at left2
            voice audio.keitaro_v_sigh5
            k "*sigh* I wish your parents were more supportive…"

            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_denial5
            k "I mean… they should know by now that art is something that’ll make you really happy."
        "Your parents are so closed-minded.":
            $ working = True
            $ score_hunter -= 2
            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at left2
            show keitaro2 sigh2 at left2
            voice audio.keitaro_v_sigh5
            k "*sigh* Your parents are so closed-minded…"

            show hunter2 sad1 at right2
            hu "..."

            show keitaro2 talking2 at left2
            voice audio.keitaro_v_denial5
            k "They should know by now that art is something that’ll make you really happy."
    show hunter2 talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Well, my parents know how much I love my hobbies… And even they think that I’m good at it…"
    hu "Though knowing just how much they’ve set up for me, it’s never really crossed my mind that I could actually be doing art in the future…"

    hide keitaro_camp
    hide keitaro thinking2
    hide keitaro smile1
    show keitaro2_camp at left2
    show keitaro2 talking2 at left2
    voice audio.keitaro_v_but1
    k "But I think it’s still worth a shot to try and convince them."

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at right2
    show hunter confused1 at right2
    voice audio.hunter_v_confused1
    hu "Do you really believe I can even change my parents’ minds? Where would I even start?"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at left2
    show keitaro talking3 at left2
    voice audio.keitaro_v_unsure2
    k "Maybe you could show them just how much your art has improved with the fundraising campaign!"
    k "Since we’re making official posters and brochures that’ll be mass-produced for the public, I think it’s the perfect time to show them that art is a successful path for you to follow! "

    show keitaro_camp at left
    show keitaro normal1 at left
    show hunter_camp at center
    show hunter normal1 at center
    with move

    show yuri_camp at right
    show yuri talking1 at right
    with dissolve

    voice audio.yuri_v_goro11a
    yu "Hey, boys! How are the drafts coming along?"

    show hunter talking1 at center
    voice audio.hunter_v_yuri1
    hu "Oh, Ms. Yuri…! I was able to make a few sample brochure designs! I made around… four, I think?"

    show yuri surprised1 at right
    voice audio.yuri_v_question2
    yu "What? Already?! I haven’t been gone for thirty minutes and you two have already made that many?!"

    show hunter talking2 at center
    voice audio.hunter_v_well1
    hu "W-Well, we wanted to know your opinion on them first. That way we’d know what to change, lose, or keep, right Keitaro?"

    show keitaro talking1 at left
    voice audio.keitaro_v_agree2
    k "Yup! Hunter here was actually the one who drafted them all. I just gave him some suggestions here and there. "

    show yuri surprised1 at right
    voice audio.yuri_v_surprised2a
    yu "Wow… You’re really stepping up your game, Hunter. The future I’m seeing for you as an artist is only growing brighter and brighter!"
    yu "These look so beautiful! I might need some time to decide which one of these will go on our official brochure!"

    show keitaro_camp at left2
    show keitaro excited1 at left2
    with move

    voice audio.keitaro_v_oh3
    k "O-Oh, Hunter! Maybe we can ask advice from Ms. Yuri… about what we were talking about?"

    show hunter surprised2 at center
    voice audio.hunter_v_question3b1
    hu "W-What…? "

    show keitaro thinking2 at left2
    voice audio.keitaro_v_well2
    k "You know… you possibly going to an art school?"

    show hunter surprised3 at center
    voice audio.hunter_v_surprised2
    hu "O-Oh… I’m kind of embarrassed to tell Ms. Yuri about that, Keitaro…"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_thinking1
    k "Who knows? She might actually be able to help us find a way to convince your parents! She’s our camp counselor, after all! "
    k "And besides, you’ve only heard my opinion. The more people you hear this from, the better!"

    show hunter talking2 at center
    voice audio.hunter_v_agree4d1
    hu "Yeah… I guess so…"

    show keitaro grin1 at left2
    voice audio.keitaro_v_compassion10
    k "Don’t worry, Hunter! I’ll be with you every step of the way!"

    show keitaro normal1 at left2
    k "*holds Hunter’s hand*"

    hide yuri_camp
    hide yuri amazed1
    show yuri2_camp at right
    show yuri2 fangirl9 at right
    voice audio.yuri_v_kyaa1
    yu "KYAAAAA!!!"
    yu "I can’t believe you two have developed your relationship so much that you can flirt with each other like this while someone is watching! "

    show keitaro panic2 at left2
    voice audio.keitaro_v_denial1
    k "N-No, we’re not flirting with each other, Ms. Yuri! W-We’re just—"

    show yuri2 fangirl13 at right
    voice audio.yuri_v_laugh2a2
    yu "Ohohoho~ Don’t mind me here~ Just keep doing what you’re doing while I fade into the background~"
    yu "I can’t believe this scene is unfolding right before my eyes!!"

    show hunter worry2 at center
    voice audio.hunter_v_yuri3
    hu "M-Ms. Yuri… S-Shouldn’t we be focusing on the brochure…?"

    show yuri2_camp at right2
    show yuri2 fangirl15 at right2
    voice audio.yuri_v_toocute1
    yu "FORGET THE DAMN ACTIVITY AND JUST GET ON WITH IT!" with vpunch

    show keitaro_camp at p4_1
    show keitaro worry1 at p4_1
    show hunter_camp at p4_2
    show hunter worry2 at p4_2
    show yuri2_camp at p4_3
    show yuri2 fangirl15 at p4_3
    with move

    show yoshinori_camp at p4_4
    show yoshinori sigh2 at p4_4
    with dissolve

    voice audio.yoshinori_v_sigh1
    yo "*sigh* I knew it…"

    show keitaro panic2 at p4_1
    voice audio.keitaro_v_yoshinori1
    k "S-Scoutmaster Yoshi! "

    show yoshinori angry2 at p4_4
    voice audio.yoshinori_v_yuri3
    yo "Yuri, I can hear your voice from the office! Please, keep it down. Sir Goro might think something serious is going on! "

    hide yuri2_camp
    hide yuri2 fangirl15
    show yuri_camp at p4_3
    show yuri angry2 at p4_3
    voice audio.yuri_v_hmph1a
    yu "Hmph! Cockblock!"

    show yoshinori annoyed3 at p4_4
    voice audio.yoshinori_v_panic1
    yo "Ahem! Aren’t you supposed to be handling the creative department?"

    show yuri talking3 at p4_3
    voice audio.yuri_v_agree2a
    yu "I am! Just look – Mr. Springfield and Mr. Nagame here already have the design layout for our campaign brochure!"

    hide yoshinori_camp
    hide yoshinori annoyed3
    show yoshinori2_camp at p4_4
    show yoshinori2 talking1 at p4_4
    voice audio.yoshinori_v_amazed3
    yo "W-Wow, that fast? That’s amazing! "

    voice audio.yoshinori_v_amazed1
    yo "Good job, you two!"

    show yuri angry5 at p4_3
    voice audio.yuri_v_hmph1b
    yu "See~ I’m doing my job nicely!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p4_4
    show yoshinori sigh1 at p4_4
    voice audio.yoshinori_v_yuri4
    yo "I’m talking to the scouts, Yuri."

    show hunter talking2 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "Well, we were actually asking Ms. Yuri about her preferred layout. "

    hide keitaro_camp
    hide keitaro panic2
    show keitaro2_camp at p4_1
    show keitaro2 talking2 at p4_1
    voice audio.keitaro_v_agree2
    k "Yeah… We were waiting for her feedback, but we think… something might have distracted her a little. "

    show yoshinori awkward3 at p4_4
    voice audio.yoshinori_v_yuri2
    yo "Yuri…"

    show yuri sigh1 at p4_3
    voice audio.yuri_v_sigh1
    yu "Fine, fine, I’m sorry. All I really have to say is that…"

    show yuri talking1 at p4_3
    voice audio.yuri_v_amazed1
    yu "Every one of these designs look great to me, boys~"
    yu "The only thing we’ll need to see now is if the data I’ve collected is enough to fit your layout, Hunter."

    show hunter confused1 at p4_2
    voice audio.hunter_v_thinking2
    hu "Oh, how do we do that, Ms. Yuri?"

    show yuri thinking1 at p4_3
    voice audio.yuri_v_thinking1
    yu "We’ll move to the computer and convert everything there digitally."

    show hunter amazed1 at p4_2
    voice audio.hunter_v_amazed1
    hu "OH, WOW! That’s so cool, Ms. Yuri! I’ve only seen digital conversion in the books I read but I’ve never done it myself before!"

    show yuri talking1 at p4_3
    voice audio.yuri_v_rush2a
    yu "Let’s head to the office, shall we?"

    show hunter laugh1 at p4_2
    voice audio.hunter_v_agree3b1
    hu "Yes, ma’am!"

    show yoshinori surprised1 at p4_4
    voice audio.yoshinori_v_surprised4a
    yo "O-Oh! Hold on a moment, Keitaro. May I have a word with you before you leave?"
    yo "You two can go ahead."

    show yuri talking1 at p4_3
    voice audio.yuri_v_conjunction2
    yu "Okay, I still have to set up the computer, anyway~ Catch up quick, alright?"

    show yoshinori smile1 at p4_4
    voice audio.yoshinori_v_agree2b
    yo "Don’t worry. This will only take a minute."

    hide hunter_camp
    hide hunter laugh1
    hide yuri_camp
    hide yuri talking1
    with dissolve

    show keitaro2_camp at p4_2
    show keitaro2 thinking3 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    with move

    voice audio.keitaro_v_yoshinori3
    k "What can I help you with, sir?"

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
    k "Although, is it alright if I add my latest entries first?"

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

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, I won’t keep you any longer! You should go catch up with Yuri and Hunter~"

    show keitaro smile1 at p4_2
    voice audio.keitaro_v_agree5a
    k "Right! Thanks again, Scoutmaster Yoshi!"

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
    play music fireside_fast loop
    play bgsound birds loop

    show yuri_camp at left2
    show yuri thinking1 at left2
    show hunter_camp at right2
    show hunter smile1 at right2
    voice audio.yuri_v_thinking1
    yu "Hmm~ This old thing takes a lot of time to start up."

    show hunter laugh1 at right2
    voice audio.hunter_v_laugh2
    hu "I’m really excited to get started on digital art, Ms. Yuri!"
    hu "Although… I don’t really have any experience at all in creating art on a computer yet."

    show yuri laugh1 at left2
    voice audio.yuri_v_giggle1
    yu "Haha, that’s alright, Hunter! With your draft, we have a great guide!"
    yu "And don’t worry! Your scoutmaster knows her way around a computer as well!"

    show hunter surprised1 at right2
    voice audio.hunter_v_surprised1
    hu "Oh, that’s so cool, Ms. Yuri! Where did you learn how to do it? "

    show yuri talking2 at left2
    voice audio.yuri_v_conjunction5a
    yu "W-Well, I kinda went to a school for it before…"
    yu "I asked my dad to enroll me in an academy that specialized in multimedia arts when I was younger."

    show yuri talking5 at left2
    voice audio.yuri_v_conjunction6c2
    yu "I had, and do still have, a lot of ideas in my mind. I kinda wanted to try publishing my own story with my art."
    yu "But, I’m really just a writer, not an artist. Drawing has always been out of my league."

    show yuri talking3 at left2

    yu "So, I dropped out eventually…"
    yu "But I did learn a few cool tricks using art software!"

    show hunter smile1 at right2
    voice audio.hunter_v_amazed3
    hu "Oh… That sounds cool…"

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at right2
    show hunter2 thinking1 at right2
    voice audio.hunter_v_doubt2
    hu "Umm… Ms. Yuri…?"
    hu "I kind of wanted to ask you something…"

    show yuri confused3 at left2
    voice audio.yuri_v_question4
    yu "Oh, what is it, dear?"

    show hunter2 talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "I was wondering... do you think I could ever qualify for a legitimate art school one day? "

    show yuri surprised2 at left2
    voice audio.yuri_v_question1
    yu "What?! Have you even seen your skill? I think you’re more than qualified, Hunter!"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at right2
    show hunter thinking2 at right2
    voice audio.hunter_v_thinking1
    hu "Hmm… You really think I’d be successful pursuing art as a career?"

    show yuri talking3 at left2
    voice audio.yuri_v_agree1a
    yu "Of course, dear! What makes you think you can’t? I mean, I see you’re very passionate about it, and don’t even get me started on how much you actually excel in it."

    hide hunter_camp
    hide hunter thinking2
    show hunter2_camp at right2
    show hunter2 talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Well… It’s just… my parents…"
    hu "I don’t think they’d ever approve of it…"

    show yuri sad3 at left2
    voice audio.yuri_v_sad2a
    yu "Ohhh… I see where you’re coming from, Hunter. "

    show hunter2 talking1 at right2
    voice audio.hunter_v_confused1
    hu "Y-You do…?"

    show yuri talking2 at left2
    voice audio.yuri_v_conjunction6c1
    yu "Yes. Take it from someone who’s been in that particular field before: there are more than enough people on the planet who are in the same situation your parents are scared of for you."
    yu "Art as a career is pretty much a blur in the eyes of some people, especially in the older generations."

    show yuri talking3 at left2
    voice audio.yuri_v_conjunction5b
    yu "They aren’t completely at fault, though. In reality, there have only ever been a few out of so many who made a name for themselves in art."
    yu "Believe it or not, my mom wasn’t the most eager parent when I aspired for this kind of career at a young age…"

    show yuri talking1 at left2
    voice audio.yuri_v_but1c
    yu "But please understand where your parents are coming from. They’re just worried about their son."

    hide hunter2_camp
    hide hunter2 talking1
    show hunter_camp at right2
    show hunter talking2 at right2
    voice audio.hunter_v_compassion2a
    hu "Y-Yeah. I understand, Ms. Yuri. "

    show yuri smile2 at left2
    voice audio.yuri_v_giggle1
    yu "I’m sure that if you show them how passionate and determined you are for the path you want to take, you’ll definitely earn their support!"

    show yuri talking1 at left2
    voice audio.yuri_v_conjunction5a
    yu "I bet they’re going to be so proud to see how much you’ve grown in this passion – this love - of yours during your time here in Camp Buddy!"
    yu "And when they do, there won’t be any reason for them to deny you art school in the future~!"

    show hunter talking3 at right2
    voice audio.hunter_v_isee1
    hu "I see… "

    show yuri talking2 at left2
    voice audio.yuri_v_compassion3a
    yu "Don’t fret, Hunter, dear. With your skill and drive, I know you’ll become successful someday! You’re a smart boy, and you’re old enough to make decisions for yourself."
    yu "Well, like they say, do what you love, and you’ll never work a day in your life!"

    show hunter compassion1 at right2
    voice audio.hunter_v_agree1a
    hu "I guess you’re right, Ms. Yuri! I’ll never stop chasing after something I know I can do great things at! "

    show yuri talking1 at left2
    voice audio.yuri_v_encourage1
    yu "That’s the spirit!~ "

    show yuri surprised1 at left2
    voice audio.yuri_v_surprised1a
    yu "Oh, by the way, if it’ll make you feel better, I know the person who owns an art school. "
    yu "I heard they’re looking for new students after summer."

    show yuri thinking1 at left2
    voice audio.yuri_v_thinking1
    yu "If you’re interested, I could pull up the details for you."

    show hunter excited1 at right2
    voice audio.hunter_v_really1
    hu "R-Really, Ms. Yuri?! I’d love to join!" with vpunch

    hide hunter_camp
    hide hunter excited1
    show hunter2_camp at right2
    show hunter2 worry2 at right2
    voice audio.hunter_v_denial4
    hu "B-But I should really ask permission from my parents first…"

    show yuri talking1 at left2
    voice audio.yuri_v_agree2a
    yu "Of course! "
    yu "Now, let’s finish this first and then show them what you can do! This is gonna be the first thing on your professional portfolio, after all! "

    hide hunter2_camp
    hide hunter2 worry2
    show hunter_camp at right2
    show hunter smile1 at right2
    voice audio.hunter_v_agree3a1
    hu "Yes, ma’am!"

    show yuri_camp at left
    show yuri normal1 at left
    show hunter_camp at center
    show hunter smile1 at center
    with move

    show keitaro2_camp at right
    show keitaro2 worry1 at right
    with dissolve

    voice audio.keitaro_v_apology1
    k "A-Ah… Sorry I’m late, guys."

    voice audio.hunter_v_compassion1b
    hu "Oh, it’s alright, Keitaro! What did Scoutmaster Yoshi ask you?"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at right
    show keitaro talking2 at right
    voice audio.keitaro_v_oh4
    k "Ah, he was just interested in reviewing the journal Ms. Yuri gave me, Hunter. Nothing too serious."

    show hunter talking2 at center
    voice audio.hunter_v_isee1
    hu "Oh, I see~"

    show keitaro talking1 at right
    voice audio.keitaro_v_conjunction1a
    k "Anyway, is there anything I can help with? "

    show yuri talking4 at left
    voice audio.yuri_v_conjunction5a
    yu "Well, while I was talking with Hunter here, I was able to recreate his brochure design digitally~!"

    show hunter amazed1 at center
    voice audio.hunter_v_amazed2
    hu "It looks really cool, Ms. Yuri!"

    show yuri smile1 at left
    voice audio.yuri_v_giggle1
    yu "That is your design after all! I only converted it digitally~"

    show yuri talking1 at left
    voice audio.yuri_v_conjunction1
    yu "Anyway, Keitaro! Maybe you can help by operating the printer? The paper and materials are all over there~ We’ll be ready to print some samples in a few minutes."

    show keitaro talking1 at right
    voice audio.keitaro_v_agree5a
    k "Oh, okay, Ms. Yuri!"

    show keitaro_camp at p9_9
    show keitaro talking1 at p9_9
    with move

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p9_9
    show keitaro2 thinking1 at p9_9
    voice audio.keitaro_v_thinking1
    k "Hmm…"

    play sound printer1
    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p9_9
    show keitaro confused1 at p9_9
    k "..."

    play sound printer1
    show keitaro panic1 at p9_9
    voice audio.keitaro_v_surprised1b
    k "W-Wah!"

    show yuri worry1 at left
    voice audio.yuri_v_worry1
    yu "Is there something wrong?"

    show keitaro worry2 at p9_9
    voice audio.keitaro_v_thinking2
    k "U-Uhh… I… don’t know! I just tried turning it on, Ms. Yuri…"

    show yuri sad3 at left
    voice audio.yuri_v_ohdear1
    yu "Uh-oh… It looks like it’s busted…"

    hide keitaro_camp
    hide keitaro worry2
    show keitaro2_camp at p9_9
    show keitaro2 worry1 at p9_9
    voice audio.keitaro_v_surprised1
    k "O-Oh no! Did I break it, Ms. Yuri?"

    show yuri sad1 at left
    voice audio.yuri_v_thinking1
    yu "Ah, no, Keitaro… I don’t think that’s the case… "
    yu "This printer hasn’t been used in such a long time, after all. I guess it’s only natural for it to break down like this."

    show keitaro2 worry2 at p9_9
    voice audio.keitaro_v_apology2
    k "Ah… I’m really sorry, Ms. Yuri."

    show yuri worry2 at left
    voice audio.yuri_v_keitaro6
    yu "A-Ah, no, Keitaro! I told you, it’s not your fault! I don’t even know what I’m talking about, really~"

    show hunter worry2 at center
    voice audio.hunter_v_yuri3
    hu "What should we do, Ms. Yuri…?"

    hide keitaro2_camp
    hide keitaro2 worry2
    show keitaro_camp at p9_9
    show keitaro confused1 at p9_9
    voice audio.keitaro_v_unsure3
    k "Maybe we can have someone repair it…? "

    show yuri talking2 at left
    voice audio.yuri_v_conjunction5a
    yu "That’s the only thing I can think of… I don’t think my dad has the budget for a new printer."
    yu "Maybe we can go ask Aiden to come and take a look at it. He’s pretty much the handyman around here."

    show keitaro surprised1 at p9_9
    voice audio.keitaro_v_oh3
    k "Oh! I’ll go and fetch him, Ms. Yuri! I kinda want to make up for not being here while you guys worked on the brochure."

    show hunter smile1 at center
    voice audio.hunter_v_keitaro1
    hu "I’ll come with you, Keitaro!"

    show yuri talking1 at left
    voice audio.yuri_v_goodbye2b
    yu "Of course you will, sweetie~ Now, you two go ahead. I’ll be waiting right here~!"

    show keitaro talking2 at p9_9
    voice audio.keitaro_v_yesmaam1a
    k "Yes, Ms. Yuri! We’ll be right back~"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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

    show keitaro_camp at left2
    show keitaro talking1 at left2
    show hunter_camp at right2
    show hunter normal1 at right2
    voice audio.keitaro_v_agree5a
    k "Okay! Sir Aiden should be here somewhere…"

    show hunter talking2 at right2
    voice audio.hunter_v_well1
    hu "He said he was in charge of the bake sale… so he’s probably in the kitchen cooking some sweets."

    show keitaro surprised1 at left2
    voice audio.keitaro_v_surprised10
    k "That explains why it smells so good here! I’m getting hungry just from the smell. "

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "Maybe we can grab a snack along the way~"

    show hunter smile1 at right2
    voice audio.hunter_v_compliment2b1
    hu "That sounds good, Keitaro. Let’s head over to the kitchen! "

    show hiro_camp at right2
    show hiro normal1 at right2
    with moveinright

    show keitaro_camp at left
    show keitaro surprised1 at left
    show hunter_camp at center
    show hunter surprised1 at center
    show hiro_camp at right
    show hiro pain1 at right

    voice audio.hiro_v_pain1
    play sound boxesdrop
    hi "Oww!" with vpunch

    voice audio.hunter_v_surprised1
    hu "O-Oh! I’m sorry! A-Are you okay, Hiro…?"

    hide hiro_camp
    hide hiro pain1
    show hiro2_camp at right
    show hiro2 worry1 at right
    voice audio.hiro_v_apology1
    hi "Y-Yeah… Sorry. I wasn’t watching where I was going."

    show keitaro confused3 at left
    voice audio.keitaro_v_hiro9
    k "What’s with the boxes, Hiro? "

    hide hiro2_camp
    hide hiro2 worry1
    show hiro_camp at right
    show hiro talking1 at right
    voice audio.hiro_v_surprised1a
    hi "Oh, they’re for packaging the cookies we’re gonna sell! "

    show keitaro panic1 at left
    voice audio.keitaro_v_agree4b
    k "Ah, right! "

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at right
    show hiro2 confused2 at right
    voice audio.hiro_v_thinking3a
    hi "What are you guys doing here, anyway?"

    show keitaro talking2 at left
    voice audio.keitaro_v_oh4
    k "Oh, we were looking for Sir Aiden… The printer broke in the office, and we wanted to ask him if he could help us fix it."

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at right
    show hiro talking1 at right
    voice audio.hiro_v_surprised1b
    hi "Oh, right! Hunter went to help Ms. Yuri with the art stuff… but I didn’t know you volunteered there too, Keitaro."

    show hiro confused2 at right
    voice audio.hiro_v_thinking3a
    hi "Hmm… but since you love to write and take pictures, I guess it does suit you way better, after all! "

    show hiro talking2 at right
    voice audio.hiro_v_conjunction2
    hi "Anyway! Since you guys are here, you can try the sample batch we made for everyone!"
    hi "You can take some on the way out too."

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Wow, that’s exactly the kind of snack I’ve been craving!"

    show hunter laugh2 at center
    voice audio.hunter_v_laugh2
    hu "I guess it would be really nice to try some~"

    show hiro talking2 at right
    voice audio.hiro_v_rush3
    hi "Well, they’re in the kitchen with Bro-Aiden~ Come on. Let’s go inside!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_kitchen_day with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show hunter_camp at p5_1
    show hunter normal1 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal1 at p5_2
    show hiro_camp at p5_3
    show hiro talking1 at p5_3
    show aiden_camp at p5_5
    show aiden normal1 at p5_5
    voice audio.hiro_v_aiden4
    hi "Hey Bro-Aiden! I got the boxes for you! "

    show aiden grin1 at p5_5
    voice audio.aiden_v_amazed2
    a "That’s great, Hiro! Just put it over there beside the—"

    show aiden talking2 at p5_5
    voice audio.aiden_v_surprised2b
    a "Oh! Well, lookie here! We have some visitors!"

    show hunter_camp at p4_1
    show hunter normal1 at p4_1
    show keitaro_camp at p4_2
    show keitaro talking1 at p4_2
    show hiro_camp at p4_3
    show hiro normal1 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    with move

    voice audio.keitaro_v_greeting2
    k "Hello, Sir Aiden."

    show aiden talking1 at p4_4
    voice audio.aiden_v_greeting2
    a "What are you guys doing here?"

    show hiro talking1 at p4_3
    voice audio.hiro_v_conjunction2a
    hi "Oh, Keitaro and Hunter were gonna ask you if you could repair something, bro! "

    show aiden thinking1 at p4_4
    voice audio.aiden_v_thinking1
    a "Hmm…? What seems to be the problem?"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_well1
    k "Oh, well… it’s the printer in the office."
    k "When I tried turning it on earlier, it broke down all of a sudden… "

    show hunter confused2 at p4_1
    voice audio.hunter_v_thinking1
    hu "We were wondering if we could ask you to help us fix it, Sir Aiden. If anyone knows how to fix something like this, it’s you. "

    show aiden talking5 at p4_4
    voice audio.aiden_v_conjunction2b
    a "Hmm… It’s true I know some basic electrical work… you know, some beginner’s wiring, control, lighting systems…"
    a "But… computers aren’t something really I’m familiar with yet…"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p4_3
    show hiro2 laugh1 at p4_3
    voice audio.hiro_v_laugh2
    hi "Haha, Bro-Aiden is an all-around guy, but he’s not a miracle worker, guys!"

    hide aiden_camp
    hide aiden talking5
    show aiden2_camp at p4_4
    show aiden2 playful4 at p4_4
    voice audio.aiden_v_scheming2
    a "Except in the kitchen, though~"

    hide hiro2_camp
    hide hiro2 laugh1
    show hiro_camp at p4_3
    show hiro laugh2 at p4_3
    voice audio.hiro_v_laugh1
    hi "Haha! You can say that again! "

    show keitaro compassion3 at p4_2
    voice audio.keitaro_v_oh4
    k "O-Oh, we see. Thanks for your time, Sir Aiden. "

    hide aiden2_camp
    hide aiden2 playful4
    show aiden_camp at p4_4
    show aiden worry1 at p4_4
    voice audio.aiden_v_apology2
    a "Sorry if I can’t help you boys much with it. Maybe you can go ask Yoshi about it. If you’re talking about the computer in the office, he was the one who bought it. "
    a "Maybe he has some manual on how to fix it or something."

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_gratitude3a
    k "Oh, thanks, Sir Aiden! We’ll make sure to go and ask Scoutmaster Yoshi next!"

    show hiro talking2 at p4_3
    voice audio.hiro_v_hey2
    hi "Hey, before you leave! Don’t forget to taste the sample cookies we made! We’re calling them Buddy Cookies!~ "

    show aiden talking1 at p4_4
    voice audio.aiden_v_orderup2
    a "Here’s the first batch fresh from the oven!"

    show hunter surprised2 at p4_1
    voice audio.hunter_v_surprised1
    hu "Oh! They’re so cute!"

    show hiro confident2 at p4_3
    voice audio.hiro_v_agree2f
    hi "Right? We made them into animal shapes based on everyone’s badges!"
    hi "Try one, and tell us what you think!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree5d
    k "Alright! I’ll try out the frog-shaped ones!"

    show hunter laugh1 at p4_1
    voice audio.hunter_v_laugh2
    hu "And I’ll taste the bunny-shaped ones!"

    show keitaro relief3 at p4_2
    k "*munch munch*"

    show hunter relief3 at p4_1
    hu "*munch munch*"

    show keitaro amazed2 at p4_2
    voice audio.keitaro_v_amazed1
    k "These are delicious..!!"

    show hunter amazed1 at p4_1
    voice audio.hunter_v_agree4e3
    hu "Y-Yeah…! I’ve never tasted anything like this before!"

    show keitaro relief3 at p4_2
    k "*munch munch*"

    show hunter relief3 at p4_1
    hu "*munch munch*"

    show hiro talking1 at p4_3
    voice audio.hiro_v_wait1
    hi "Aww~ Glad you like them… but slow down! You guys are gonna choke if you eat that fast! "

    show aiden surprised1 at p4_4
    voice audio.aiden_v_amazed3a
    a "Whoa, looks like you two were starving!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_well1
    k "If the frog and bunny ones are this good, I bet the others are just as tasty too!"

    show hiro angry1 at p4_3
    voice audio.hiro_v_hey3
    hi "H-Hey, don’t eat them all! We still have to give some to the other campers to taste test!"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p4_2
    show keitaro2 laugh1 at p4_2
    voice audio.keitaro_v_laugh2
    k "Hehe sorry, Hiro! We couldn’t help it! "

    show aiden laugh1 at p4_4
    voice audio.aiden_v_laugh2
    a "Haha! It’s alright, Hiro! That was just a sample, after all! We need to improve the recipe anyway! I’m just glad they were tasty!"
    a "Seems like we’re on the right track, though!"

    show hunter laugh1 at p4_1
    voice audio.hunter_v_confident1
    hu "I’m sure you guys will be sold out in no time! If I were a customer, I would definitely buy a lot of these from you guys! "

    show aiden talking1 at p4_4
    voice audio.aiden_v_conjunction2a
    a "Well, if you guys like it so much… why not take the whole box? "

    hide keitaro2_camp
    hide keitaro2 laugh1
    show keitaro_camp at p4_2
    show keitaro surprised1 at p4_2
    voice audio.keitaro_v_aah2
    k "W-Wha…! Are you serious, Sir Aiden?!"

    show aiden talking4 at p4_4
    voice audio.aiden_v_agree1a
    a "Yup! Like I said, these are basically rejects, anyway."

    show hunter amazed1 at p4_1
    voice audio.hunter_v_amazed2
    hu "I can’t believe you can call cookies that taste this good ‘rejects!’"

    show aiden laugh2 at p4_4
    voice audio.aiden_v_laugh1
    a "Hahaha, well… some people out there might think otherwise the second they look at them. So, we need to get busy baking more."
    a "I’m sure you guys have your hands full in the art department too, don’t you? "

    show keitaro panic1 at p4_2
    voice audio.keitaro_v_aah2
    k "A-Ah, right! Sorry we got distracted! "

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_gratitude2
    k "But thanks again for the cookies, guys!"

    show hiro smile1 at p4_3
    voice audio.hiro_v_goodbye1
    hi "Alright! See you guys later! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop
    play bgsound birds loop

    show hunter_camp at left2
    show hunter smile2 at left2
    show keitaro_camp at right2
    show keitaro normal1 at right2
    voice audio.hunter_v_laugh2
    hu "Hiro and Sir Aiden really know how to cook! "

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree2
    k "Yeah, those cookies really hit the spot! "

    show keitaro talking2 at right2
    voice audio.keitaro_v_conjunction1a
    k "Anyway, should we go look for Scoutmaster Yoshi now? Maybe he can help us with the printer."

    show hunter_camp at p6_1
    show hunter smile1 at p6_1
    show keitaro_camp at p6_2
    show keitaro normal1 at p6_2
    with move

    show yoichi_camp at p6_5
    show yoichi angry1 at p6_5
    show yoshinori_camp at p6_6
    show yoshinori normal1 at p6_6
    with dissolve

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at p6_1
    show hunter2 surprised1 at p6_1
    voice audio.hunter_v_surprised1
    hu "Isn’t that him with Yoichi, Keitaro?"

    show keitaro talking2 at p6_2
    voice audio.keitaro_v_agree4b
    k "O-Oh, you’re right… "

    show hunter2 confused1 at p6_1
    voice audio.hunter_v_confused1
    hu "Yoichi looks pretty aggravated… I wonder what they’re up to…?"

    show yoichi angry4 at p6_5
    voice audio.yoichi_v_hey2
    yi "I said give me all of your money, old hag!"

    show yoshinori angry4 at p6_6
    voice audio.yoshinori_v_yoichi5
    yo "That won’t do, Yoichi! You need to be more polite if you want people to help you!"
    yo "We’ll be talking to strangers, so you have to give them a good impression from the start!"

    show yoichi angry5 at p6_5
    voice audio.yoichi_v_surprised2a
    yi "This is stupid! Why do I have to be polite?! Can’t I just take the donations by force?!"

    show yoshinori annoyed2 at p6_6
    voice audio.yoshinori_v_surprised3a
    yo "Then that would be robbing, Yoichi. You can’t steal from people."

    show yoshinori talking2 at p6_6

    yo "Come on. Let’s try again."

    show hunter2_camp at p4_1
    show hunter2 normal1 at p4_1
    show keitaro_camp at p4_2
    show keitaro talking2 at p4_2
    show yoichi_camp at p4_3
    show yoichi angry1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori surprised1 at p4_4
    with move

    voice audio.keitaro_v_greeting2
    k "Hello, Scoutmaster Yoshi, Yoichi! What are you guys doing?"

    hide hunter2_camp
    hide hunter2 normal1
    show hunter_camp at p4_1
    show hunter confused2 at p4_1
    voice audio.hunter_v_thinking1
    hu "Is Yoichi in trouble again…?"

    show yoichi confused3 at p4_3
    voice audio.yoichi_v_confused1
    yi "Why do you always think I’ve gotten myself into trouble, Twinkerbell?!"
    yi "I’m just practicing how to greet people who might donate to the camp! Duh!"

    show hunter talking1 at p4_1
    voice audio.hunter_v_surprised2
    hu "Oh…"

    show yoshinori laugh2 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "Yoichi really is doing his best, though! He just has to adjust his attitude slightly and he’ll be a great help!"
    yo "Okay, Yoichi! I want you to try saying this line: “Good morning, sir/ma’am! We’re from the adventure summer camp, Camp Buddy!”"

    hide yoichi_camp
    hide yoichi confused3
    show yoichi2_camp at p4_3
    show yoichi2 playful1 at p4_3
    voice audio.yoichi_v_hah2
    yi "“Good morning, idiots! We’re from a dying camp with a huge financial debt! Camp Shitty!”"

    hide yoshinori_camp
    hide yoshinori laugh2
    show yoshinori2_camp at p4_4
    show yoshinori2 angry2 at p4_4
    voice audio.yoshinori_v_yoichi6
    yo "Yoichi! Mind your language! Profanity won’t do! "

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_yoshinori1
    k "Scoutmaster Yoshi, is Yoichi really the person best suited for this job…?"

    hide yoichi2_camp
    hide yoichi2 playful1
    show yoichi_camp at p4_3
    show yoichi angry1 at p4_3
    voice audio.yoichi_v_hey2
    yi "H-Hey! Are you saying I ain’t good enough?!"

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at p4_4
    show yoshinori sigh2 at p4_4
    voice audio.yoshinori_v_sigh2
    yo "*sigh*"

    show yoshinori sad1 at p4_4
    voice audio.yoshinori_v_agree6a
    yo "Okay, let’s just move back to something easier… You can leave the talking to me… All you have to do is look presentable, so that grumpy face won’t do!"
    yo "Now, now, Yoichi! Remember Buddy Law number three?"

    show yoichi playful3 at p4_3
    voice audio.yoichi_v_what1
    yi "What? “A buddy always flashes a bright dick on someone’s face?”"

    show yoshinori sigh1 at p4_4
    voice audio.yoshinori_v_sigh1
    yo "*sigh* This is going to be a long day…"

    show yoshinori confused1 at p4_4
    voice audio.yoshinori_v_conjunction7c
    yo "By the way, what brings you two here? Aren’t you two supposed to be handling the brochures with Yuri?"

    show hunter smile1 at p4_1
    voice audio.hunter_v_yessir1b2
    hu "Oh, yes we are, Scoutmaster Yoshi… but we actually came here looking for you."

    show yoshinori confused3 at p4_4
    voice audio.yoshinori_v_isee1
    yo "A-Ah, I see. Is there something you two need me for?"

    show hunter talking1 at p4_1
    voice audio.hunter_v_conjunction4d1
    hu "Sir Aiden mentioned that the printer in the office is yours...? "

    hide yoshinori_camp
    hide yoshinori surprised1
    show yoshinori2_camp at p4_4
    show yoshinori2 talking1 at p4_4
    voice audio.yoshinori_v_agree3a
    yo "Yes! The printer and the computer! Haha! I still remember how much of my earnings I had to save to buy them! It took me quite the long time!"
    yo "But for the sake of my campers’ adventures in learning, I never gave up!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p4_4
    show yoshinori talking3 at p4_4
    voice audio.yoshinori_v_conjunction4a
    yo "In this day and age, most knowledge one could wish for is easily retrieved with the press of a button on a computer! "
    yo "Back in my day, we had to walk all the way to the library! And knowledge was earned by those who worked hard to learn! "

    show yoshinori confident1 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "Don’t even get me started on how I first learned the—"

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_omg2
    yi "Oh, for god’s sake, would you shut up and just get this over with?! "

    show yoshinori angry1 at p4_4
    voice audio.yoshinori_v_yoichi5
    yo "Yoichi, what did I tell you about keeping your patience?"

    show yoshinori annoyed3 at p4_4
    voice audio.yoshinori_v_ignored1
    yo "A-Anyways... What was your concern again, Hunter?"

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p4_1
    show hunter2 worry1 at p4_1
    voice audio.hunter_v_err1a
    hu "A-Ahh, well, we have run into a bit of trouble…"
    hu "It seems like the printer has stopped working and we wanted to ask if you knew how to fix it."

    show yoshinori surprised3 at p4_4
    voice audio.yoshinori_v_surprised4a
    yo "Oh, that is quite the dilemma… "

    show yoshinori talking3 at p4_4
    voice audio.yoshinori_v_conjunction2c
    yo "Well, I knew this day would happen sooner or later. That computer was a second-hand model I bought back then… "
    yo "With its lack of use over the years, I guess it has become a bit ru—"

    show yoichi rage2 at p4_3
    voice audio.yoichi_v_argh2
    yi "DO YOU KNOW HOW TO FIX IT OR NOT?!" with vpunch

    show yoshinori sad1 at p4_4
    voice audio.yoshinori_v_apology1
    yo "I’m sorry, but… I’ve barely ever used it since buying it from the store."

    hide yoichi_camp
    hide yoichi rage1
    show yoichi2_camp at p4_3
    show yoichi2 annoyed2 at p4_3
    voice audio.yoichi_v_annoyed5a1
    yi "Is… this guy for real?!"

    show yoshinori laugh2 at p4_4
    voice audio.yoshinori_v_laugh2
    yo "Haha! I guess I just found out for myself how hard it was to understand all this tech you guys are into nowadays~ "
    yo "I guess I’m just not as ‘hip’ as you newer generations might say~"

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p4_3
    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_goro1a
    yi "Who the hell even uses the word ‘hip?!’ You sound like that old geezer!"

    show yoshinori laugh1 at p4_4
    voice audio.Yoshinori_v_conjunction1b
    yo "You know… ‘hip!’ The fad of the times. Or as you newer generations call it, trendy~"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p4_3
    show yoichi2 sigh1 at p4_3
    voice audio.yoichi_v_sigh1
    yi "*sigh*"

    hide hunter2_camp
    hide hunter2 worry1
    show hunter_camp at p4_1
    show hunter confused3 at p4_1
    voice audio.hunter_v_conjunction1c
    hu "A-Anyway, we were wondering… Scoutmaster Yoshi, do you have some kind of manual that we can use to help us fix the printer…?"

    show yoshinori confused2 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "I’m not sure if I do… The manual may have been in the box when it was thrown out as well. "

    hide hunter_camp
    hide hunter confused3
    show hunter2_camp at p4_1
    show hunter2 talking2 at p4_1
    voice audio.hunter_v_isee1
    hu "I see…"

    show yoshinori confused3 at p4_4
    voice audio.yoshinori_v_conjunction8a
    yo "Have you tried asking Aiden?"

    show keitaro worry1 at p4_2
    voice audio.keitaro_v_agree4d
    k "Yeah, we did, Scoutmaster Yoshi. But Sir Aiden told us he doesn’t know all that much about computers either…"

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_agree2b
    yo "I figured… Just like me, he isn’t really the techy kind."

    show yoshinori sad2 at p4_4
    voice audio.yoshinori_v_apology1
    yo "I’m sorry you two, but I don’t think there’s anything else I can do to help with your concern today… "

    show yoshinori talking1 at p4_4
    yo "But I can call a technician as soon as I get the chance tomorrow! I just have to finish training Yoichi here for now. "

    hide yoichi2_camp
    hide yoichi2 sigh1
    show yoichi_camp at p4_3
    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_rush4b
    yi "Finally! Come on! Let’s get this over with already, Sheriff Brokeback!"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_ignored1
    yo "R-Right… okay. I suppose we’ll continue our rehearsal now, you two… "
    yo "We’ll see you scouts another time!"

    hide yoshinori_camp
    hide yoshinori talking1
    hide yoichi_camp
    hide yoichi annoyed1
    with dissolve

    show hunter2_camp at left2
    show hunter2 talking2 at left2
    show keitaro_camp at right2
    show keitaro thinking2 at right2
    with move

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at left2
    show hunter worry1 at left2
    voice audio.hunter_v_scared4
    hu "Now, what do we do…? I don’t think there’s anyone else here in the camp who might know how to fix that printer..."
    hu "I don’t think we should come back to Ms. Yuri empty-handed either…"

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking1
    k "Maybe we should go ask our friends…? I bet there’s at least one person who knows something about computers…"

    show hunter confused1 at left2
    voice audio.hunter_v_agree4a1
    hu "Y-Yeah… but who?"

    show hunter_camp at p7_1d
    show hunter confused1 at p7_1d
    show keitaro2_camp at p7_2d
    show keitaro2 thinking1 at p7_2d
    with move

    show natsumi2_camp at p7_5d
    show natsumi2 serious1 at p7_5d
    show seto_camp at p7_6d
    show seto normal2 at p7_6d
    show lee_camp at p7_7d
    show lee angry3 at p7_7d
    with dissolve

    show lee angry3 at p7_7d
    voice audio.lee_v_cut1a1
    l "Cut!!!! "
    l "Natsumi! You are supposed to move precisely twenty centimeters with each step before you enter a scene!"

    show natsumi2 confused2 at p7_5d
    voice audio.natsumi_v_confused2b
    n "D-Does it really matter if I move exactly that much…?"

    show lee talking2 at p7_7d
    voice audio.lee_v_agree1c
    l "Of course, it does! Viewers will immediately notice the inconsistency and be perturbed by your errors!"
    l "We need to redo the shot!"

    show natsumi2 sigh1 at p7_5d
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p7_2d
    show keitaro talking2 at p7_2d
    voice audio.keitaro_v_oh3
    k "O-Oh! Seto, Natsumi and Lee! "
    k "They’re probably the smartest guys here in camp! Why didn’t we think of asking them before?"

    show hunter smile1 at p7_1d
    voice audio.hunter_v_agree1c
    hu "Oh, right… Let’s go ask them!"

    show keitaro talking1 at p7_2d
    voice audio.keitaro_v_natsumi1
    k "Hey, Natsumi! What are you guys up to?"

    show natsumi2_camp at p7_3d
    show natsumi2 talking1 at p7_3d
    with move

    voice audio.natsumi_v_greeting2
    n "Oh hello, you two! We’re actually working on our own advertisement for the campaign!"

    show hunter surprised1 at p7_1d
    voice audio.hunter_v_surprised2
    hu "Oh, you mean like a commercial?"

    voice audio.natsumi_v_agree3a
    n "That’s right! We’re going to make a video tour of the camp and then post it online."

    show hunter amazed1 at p7_1d
    voice audio.hunter_v_compliment1a1
    hu "That sounds really creative!"

    show natsumi2 confused1 at p7_3d
    voice audio.natsumi_v_conjunction1
    n "A-Anyway, you guys needed something from us…?"

    voice audio.keitaro_v_well1
    k "Well, we were thinking if you could—"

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

    show lee excited1 at p7_7d
    voice audio.lee_v_surprised1a
    l "Oh!"

    show keitaro surprised1 at p7_2d
    show lee_camp at p7_5d
    show lee excited1 at p7_5d
    with move

    voice audio.lee_v_giggle2
    l "Maybe now you don’t have to! We have two new volunteers!"

    show lee talking2 at p7_5d
    voice audio.lee_v_agree4b2
    l "Keitaro! Hunter! You’ll both be excellent side characters in our performance!"
    l "Please, hurry and put on the tree costumes!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p7_2d
    show keitaro2 confused3 at p7_2d
    voice audio.keitaro_v_question3
    k "W-What…?"

    show hunter shy2 at p7_1d
    voice audio.hunter_v_err1b
    hu "Err… We're not here for that, Lee... "
    hu "We were wondering if you guys could help us instead?"

    hide natsumi2_camp
    hide natsumi2 worry1
    show natsumi_camp at p7_3d
    show natsumi talking2 at p7_3d
    voice audio.natsumi_v_confused3e
    n "Huh, what’s the matter, guys?"

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at p7_2d
    show keitaro awkward1 at p7_2d
    voice audio.keitaro_v_thinking3
    k "We were gonna ask if you guys knew anything about computers…? The printer in the office kinda broke, and none of us knows how to fix it. "

    show hunter_camp at p5_1
    show hunter shy2 at p5_1
    show keitaro_camp at p5_2
    show keitaro awkward1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal1 at p5_3
    show lee_camp at p5_4
    show lee normal1 at p5_4
    show seto_camp at p5_5
    show seto talking2 at p5_5
    with move

    voice audio.seto_v_surprised3d
    s "Oh, I do know a little something about computers~ I did build my own PC back at home~ Can you tell me what you last did to the prin—"

    show lee laugh1 at p5_4
    voice audio.lee_v_scheming2
    l "You’ve come to the right place! I’ve been studying computer technology and computer information technology for two years!"
    l "I guess you could say I have a fair share of knowledge in that specific field!"

    show lee talking1 at p5_4
    voice audio.lee_v_worry2c
    l "So? Let’s begin to do some basic troubleshooting! What seems to be the problem?"

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_well2
    k "W-Well… I really just turned on the power after not using it for a long time."

    show seto surprised1 at p5_5
    voice audio.seto_v_surprised3e
    s "Oh! Have you tried turning it on and off ag—"

    show lee confident3 at p5_4
    voice audio.lee_v_idea1
    l "Ah~ That’s child’s play! Your printer merely had a little electrical power surge caused by sudden use after a long time of atrophy!"
    l "Deactivate the printer to reset the internal power module, plug another appliance into the wall outlet to test the power, and then reconnect the printer."

    show lee confident1 at p5_4
    voice audio.lee_v_conjunction2b
    l "If the problem persists, disconnect the power cord from the rear of the printer. Disengage the power cord from the wall outlet, power strip, or surge protector."

    show keitaro thinking2 at p5_2
    voice audio.keitaro_v_thinking1
    k "U-Umm… the what…?"

    show lee tired2 at p5_4
    voice audio.lee_v_ugh1a3
    l "Ugh~ Hopeless! "
    l "Lead me to the source of your problem, and I will assist you in fixing it!"

    show natsumi confused1 at p5_3
    voice audio.natsumi_v_lee1
    n "B-But, Lee! Aren’t we supposed to finish our taping today?"

    show lee talking3 at p5_4
    voice audio.lee_v_conjunction2a
    l "It can wait! Ugh~ Being so capable and talented in all manner of fields is very strenuous!"

    show lee smile1 at p5_4
    voice audio.lee_v_laugh3
    l "I will lend my knowledge for a while! In the meantime, the thespian group shall engage in reinvigorating themselves in preparation for the succeeding sessions!"
    l "Or as you Neanderthals would call it, ‘taking a break.’"

    hide lee_camp
    hide lee smile1
    with dissolve

    show hunter_camp at p4_1
    show hunter normal1 at p4_1
    show keitaro_camp at p4_2
    show keitaro normal1 at p4_2
    show natsumi_camp at p4_3
    show natsumi normal2 at p4_3
    show seto_camp at p4_4
    show seto sigh1 at p4_4
    with move

    voice audio.seto_v_sigh3
    s "You know, he could’ve just said to unplug and plug it back in again… "

    show natsumi sigh1 at p4_3
    voice audio.natsumi_v_sigh3
    n "*sigh* You know Lee. Being extra is kind of his thing…"

    show keitaro laugh1 at p4_2
    voice audio.keitaro_v_laugh1
    k "Haha, I guess we’ll just let him fix this problem himself. "

    show hunter laugh1 at p4_1
    voice audio.hunter_v_laugh1
    hu "He seems to be enjoying it though."

    show seto compassion1 at p4_4
    voice audio.seto_v_agree2c
    s "You’re right."

    show lee_camp at p9_9
    show lee angry1 at p9_9
    with dissolve

    voice audio.lee_v_angry3b
    l "Hello? Are you going to lead me to the problem or not?! You’re lucky tech supports have a copious amount of patience with their customers!"

    show hunter talking1 at p4_1
    voice audio.hunter_v_agree2d
    hu "R-Right! We’ll be right there! "

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_goodbye1
    k "Bye, guys!"

    show seto laugh2 at p4_4
    voice audio.seto_v_goodbye2a
    s "Haha, good luck! I hope you fix your printer!"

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
    play music fireside_fast loop
    play bgsound birds loop

    show keitaro_camp at left
    show keitaro normal1 at left
    show hunter_camp at center
    show hunter normal1 at center
    show lee_camp at right
    show lee confident4 at right
    voice audio.lee_v_confident4a3
    l "There we go! All fixed! "

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Oh wow! That’s really cool! It’s working fine again~ "

    show hunter talking1 at center
    voice audio.hunter_v_gratitude4
    hu "Yeah, thank you so much for fixing the printer, Lee! "

    show lee talking1 at right
    voice audio.lee_v_response3c3
    l "Heh! I am very well pleased to be of service! If you have any other technical difficulties, do not hesitate to inquire from my vast knowledge!"

    show keitaro talking1 at left
    voice audio.keitaro_v_okay1
    k "O-Okay!"

    show keitaro_camp at p5_1
    show keitaro talking1 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show lee_camp at p5_3
    show lee normal1 at p5_3
    with move

    show yuri_camp at p5_4
    show yuri talking1 at p5_4
    show eduard_camp at p5_5
    show eduard normal1 at p5_5
    with dissolve

    voice audio.yuri_v_greeting1
    yu "Hey, guys~ I see you got the printer running again! "

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_oh3
    k "Oh! Yeah, Lee helped us fix it! Here’s a sample we tried to print, Mr. Yuri! "

    show yuri smile1 at p5_4
    voice audio.yuri_v_surprised2a
    yu "Wahh~ It’s so pretty! The quality’s amazing!"
    yu "Phew, thank you so much, Lee~ We really thought we’d have to send it to a repair shop!"

    show yuri talking1 at p5_4
    voice audio.yuri_v_agree3b1
    yu "And just in time! I’ve got some new papers here~ Luckily, Eduard was there to help me out along the way~"

    show eduard talking1 at p5_5
    voice audio.eduard_v_rush5b
    e "It’s like, no big deal~ I’ve been jumping to help out as much as I can on this fundraising gig everyone’s doing."
    e "If you guys want, I can help out printing these whatchamacallits~"

    show yuri compassion1 at p5_4
    voice audio.yuri_v_compassion1a
    yu "That’s really sweet, Eduard! Sure! You can help us out!"

    show lee relief2 at p5_3
    voice audio.lee_v_conjunction2b
    l "Well, in any case, I will be heading back to direct my thespian team! "
    l "Good luck with all on your end! If you encounter any more technical difficulties, don’t hesitate to inform me, alright?"

    hide lee_camp
    hide lee relief2
    with dissolve

    show keitaro_camp at p4_1
    show keitaro normal1 at p4_1
    show hunter_camp at p4_2
    show hunter normal1 at p4_2
    show yuri_camp at p4_3
    show yuri talking1 at p4_3
    show eduard_camp at p4_4
    show eduard normal1 at p4_4
    with move

    voice audio.yuri_v_agree3b1
    yu "Alright! Now that everything’s fixed and prepared, let’s get to printing, shall we?"

    show hunter smile1 at p4_2
    voice audio.hunter_v_agree2b
    hu "Okay!"

    show yuri talking3 at p4_3
    voice audio.yuri_v_goro9b
    yu "While you boys take care of the printing, I’ll go and show this sample print to my dad and Yoshi! "

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_agree5a
    k "Alright, Ms. Yuri!"

    show yuri talking1 at p4_3
    voice audio.yuri_v_goodbye1
    yu "I’ll be right back!"

    hide yuri_camp
    hide yuri talking1
    with dissolve

    show keitaro_camp at left
    show keitaro talking2 at left
    show hunter_camp at center
    show hunter smile1 at center
    show eduard_camp at right
    show eduard normal1 at right
    with move

    voice audio.keitaro_v_rush2
    k "Alright! We should start printing! This is really going to take a lot of our time!"

    show hunter smile2 at center
    voice audio.hunter_v_laugh2
    hu "It’s a good thing Lee was able to fix the printer, or else we would’ve gotten stuck."

    show eduard compassion2 at right
    voice audio.eduard_v_conjunction2b
    e "I can’t believe how different Lee is now. It’s the first time I’ve ever seen him offering to help you guys out ."
    e "Back then, I don’t think he’d even spare the time to talk to you guys about any problem that didn’t involve him… "

    show keitaro compassion3 at left
    voice audio.keitaro_v_well1
    k "Well, you’ve actually changed as well, Eduard. You’ve become so much more approachable! "

    show hunter smile1 at center
    voice audio.hunter_v_agree1c
    hu "I agree! You seem a lot friendlier to the people around you now. "

    show eduard sad1 at right
    voice audio.eduard_v_conjunction1c
    e "Well, I guess after Taiga pushed us away, we didn’t really have any other choice but to start making new friends…"

    show eduard compassion2 at right
    e "And really, you guys are pretty cool anyway! So different from the bullies that we used to deal with before!"

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at center
    show hunter2 talking2 at center
    voice audio.hunter_v_conjunction4b2
    hu "Well, I can’t blame you guys… you both did go through a lot…"

    show eduard shy1 at right
    voice audio.eduard_v_thinking1c
    e "Lee was the one who had it worse back then…"

    show eduard compassion1 at right
    e "He’s been a friend of mine for a long time… So, I’m really happy he’s been fitting in so well recently."

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at center
    show hunter confused1 at center
    voice audio.hunter_v_soo1c
    hu "So, Taiga was really just holding you guys back?"

    show eduard sad4 at right
    voice audio.eduard_v_conjunction1c
    e "W-Well, I wouldn’t say I’ve given up on Taiga… I just want him to snap out of it and accept that this time it’s different."

    show keitaro shy1 at left
    voice audio.keitaro_v_conjunction2a
    k "I-I haven’t really talked to him since you asked me for that favor… I don’t think I’ve seen him around either… so I haven't really had the chance to do so…"

    show eduard compassion1 at right
    voice audio.eduard_v_agree4c
    e "It’s totes fine, Keitaro! Talk to him when you get the chance! I’m only asking a favor from you after all."

    show eduard talking1 at right
    voice audio.eduard_v_conjunction2c
    e "Anyway! Enough with all the talk! Let’s get to printing!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound printer2
    $ renpy.pause (2.0, hard=True)
    $ time_transition_day_to_sunset()

    scene bg_office_sunset with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show keitaro_camp at p4_1
    show keitaro normal1 at p4_1
    show hunter_camp at p4_2
    show hunter normal2 at p4_2
    show eduard_camp at p4_3
    show eduard normal1 at p4_3
    show yuri_camp at p4_4
    show yuri grin1 at p4_4
    voice audio.yuri_v_impressed3c
    yu "Okay! Great work, team! We managed to finish all of our goals for today!"

    show eduard sigh1 at p4_3
    voice audio.eduard_v_annoyed5a
    e "Ugh! I’m so beat! Who knew all this printing and assembling and folding and stuff would be so tiring!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_well2
    k "Well, at least we finished everything! I actually feel really fulfilled!"

    show hunter smile1 at p4_2
    voice audio.hunter_v_agree4c1
    hu "Yeah, me too!"

    show yuri talking2 at p4_4
    voice audio.yuri_v_conjunction5a
    yu "You guys can call it a day! Since we’re finally done, we can start designing the poster tomorrow~"

    show eduard talking1 at p4_3
    voice audio.eduard_v_agree3a
    e "Don’t mind if I do~ I still have my nightly beauty routine to do~!"

    show eduard laugh1 at p4_3
    voice audio.eduard_v_goodbye1c
    e "Tootle-loo~"

    hide eduard_camp
    hide eduard laugh1
    with dissolve

    show yuri talking1 at p4_4
    voice audio.yuri_v_goodbye2b
    yu "I’ll take care of things in here, boys! Just have your break!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_rush2
    k "Okay, Ms. Yuri~ Let’s go, Hunter!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show hunter_camp at left2
    show hunter relief2 at left2
    show keitaro_camp at right2
    show keitaro normal1 at right2
    voice audio.hunter_v_relief4a1
    hu "Fwah~ Now that everything’s done, what do you wanna do now, Keitaro?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "Well, I was thinking of finishing my journal now since Scoutmaster Yoshi wanted to take a peek at it!"

    show hunter excited1 at left2
    voice audio.hunter_v_surprised2
    hu "Oh, that sounds fun! Maybe I should help you and scribble again on some of the pages~"

    show keitaro talking1 at right2
    voice audio.keitaro_v_okay1
    k "Okay, Hunter!~ Let’s go grab my—"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    show hunter_camp at p5_4
    show hunter surprised1 at p5_4
    show keitaro_camp at p5_5
    show keitaro surprised1 at p5_5
    with move

    show taiga3_camp at p5_1
    show taiga normal2 at p5_1
    with dissolve

    t "..."

    show keitaro confused3 at p5_5
    voice audio.keitaro_v_question3
    k "Hmm…? Is that Taiga? "

    voice audio.hunter_v_surprised1
    hu "And look…! Isn’t that your journal…!?"

    show taiga surprised4 at p5_1
    t "!!!"

    hide taiga3_camp
    hide taiga surprised4
    with dissolve

    show keitaro surprised2 at p5_5
    voice audio.keitaro_v_taiga9
    k "H-Hey, Taiga! Wait up!"

    hide keitaro_camp
    hide keitaro surprised2
    with dissolve

    show hunter worry1 at p5_4
    voice audio.hunter_v_keitaro7a
    hu "K-Keitaro! Wait!"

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

    show hunter_camp at p5_1
    show hunter worry1 at p5_1
    show keitaro_camp at p5_2
    show keitaro panic2 at p5_2
    show taiga_camp at p5_5
    show taiga angry1 at p5_5
    voice audio.hunter_vsu9_line1
    hu "K-Keitaro! Slow down!"

    voice audio.hunter_vsu9_line2
    hu "*gasp*"

    scene cg journalburn_1 with Dissolve(0.25)
    voice audio.keitaro_vsh8_line2
    k "M-My journal!"

    show cg journalburn_2 with Dissolve(0.25)
    voice audio.taiga_vsh8_line1
    t "S-Stay back! One step closer, and I’ll burn it!"

    voice audio.keitaro_vsh8_line3
    k "Taiga, no!"

    voice audio.hunter_vsu9_line3
    hu "T-Taiga…! Please give that back…!"

    voice audio.taiga_vsh8_line2
    t "I said, stay back! Or you can say goodbye to this stupid journal forever!"

    voice audio.keitaro_vsh8_line4
    k "T-Taiga, please don’t do this…! C-Can’t we just talk it out? We’re friends, remember? "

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

    show keitaro_camp at left
    show keitaro sad1 at left
    show hunter_camp at center
    show hunter sad2 at center
    show taiga3_camp at right
    show taiga sad1 at right
    voice audio.hunter_vsu9_line4
    hu "T-Taiga! H-How could you..."

    hide taiga3_camp
    hide taiga sad1
    show taiga_camp at right
    show taiga angry2 at right
    voice audio.taiga_vsu9_line1
    t "Shut the fuck up. He brought this on himself! You-"

    show hunter angry4 at center
    voice audio.hunter_vsu9_line5
    hu "NO! You shut up, Taiga!"

    hide taiga_camp
    hide taiga angry2
    show taiga3_camp at right
    show taiga awkward3 at right
    t "…!"

    show hunter angry1 at center
    voice audio.hunter_vsu9_line6
    hu "That journal meant the world to Keitaro, and you destroyed it because of your petty jealousy!"

    show hunter angry4 at center
    voice audio.hunter_vsu9_line7
    hu "I can’t believe you’d stoop this low!! I’m going to tell the scoutmaster!"

    hide keitaro_camp
    hide keitaro sad1
    show keitaro2_camp at left
    show keitaro2 sad2 at left
    voice audio.keitaro_vsu9_line1
    k "No, Hunter! Wait…"

    show hunter worry1 at center
    voice audio.hunter_vsu9_line8
    hu "W-What…? B-But, Keitaro he just…"

    show keitaro2 sad1 at left
    voice audio.keitaro_vsu9_line2
    k "I-I know, Hunter…"

    show keitaro2 sad2 at left
    voice audio.keitaro_vsu9_line3
    k "But just look at him… Taiga’s already this desperate…"

    voice audio.keitaro_vsu9_line4
    k "Let’s just leave, Hunter…"

    hide taiga3_camp
    hide taiga awkward3
    show taiga_camp at right
    show taiga angry2 at right
    voice audio.taiga_vsh8_line17
    t "Y-You’re pitying me still?! Why?!"

    show taiga annoyed3 at right
    voice audio.taiga_vsh8_line18
    t "Why won't you just beat me up?! That's what you want to do, right?!"

    hide taiga_camp
    hide taiga annoyed3
    show taiga2_camp at right
    show taiga2 angry8 at right
    voice audio.taiga_vsh8_line19
    t "Just… do something…"

    show hunter angry1 at center
    voice audio.hunter_vsu9_line9
    hu "No, Taiga. Keitaro’s right. There’s no point."

    voice audio.hunter_vsu9_line10
    hu "You’re not even worth our time anymore…"

    show hunter angry3 at center
    voice audio.hunter_vsu9_line11
    hu "All you do is blame others for the bad things that happen to you. Just look where it’s gotten you."

    voice audio.hunter_vsu9_line12
    hu "You’re standing here, alone, hated by everyone at the camp, and you did it to yourself."

    show hunter angry2 at center
    voice audio.hunter_vsu9_line13
    hu "I know what it feels like to be alone, Taiga. I used to think that nobody deserved to suffer like that. But maybe you do."

    show taiga2 angry6 at right
    t "..."

    show hunter angry2 at center
    voice audio.hunter_vsu9_line14
    hu "Come on, Keitaro. Let’s go."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide hunter_camp
    hide hunter angry2
    hide keitaro2_camp
    hide keitaro2 sad1
    with dissolve

    show taiga2_camp at center
    show taiga2 angry6 at center
    with move

    play music spring_bunny_slow loop
    hide taiga2_camp
    hide taiga2 angry6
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
    show cg_fade at truecenter
    play sound slap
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

    show hunter_camp at p5_1
    show hunter sad1 at p5_1
    show keitaro_camp at p5_2
    show keitaro sad3 at p5_2
    show natsumi_camp at p5_3
    show natsumi sad1 at p5_3
    show yoichi2_camp at p5_4
    show yoichi2 annoyed1 at p5_4
    show hiro_camp at p5_5
    show hiro sad1 at p5_5
    k "..."

    show hunter worry2 at p5_1
    voice audio.hunter_v_keitaro4
    hu "Keitaro…"

    show yoichi2 angry5 at p5_4
    voice audio.yoichi_v_annoyed5a2
    yi "Sheesh… There’s no way we can fix this. Just look how burnt it is."

    show cg_fade at truecenter
    show fx_burntjournal at fx_pos with Dissolve(0.25)

    voice audio.hunter_v_conjunction4b
    hu "Well… some of the pictures are still intact at least…"

    voice audio.natsumi_v_sigh2
    n "I can’t believe Taiga actually burned your journal, Keitaro… That’s terrible."

    voice audio.hiro_v_angry3
    hi "This time he’s really gone too far! We really need to go and kick his ass!"

    voice audio.yoichi_v_agree7a
    yi "Yeah! I’m with you, Torch-head! If we just let this go, who knows what else he’ll try and do?!"

    voice audio.hunter_v_worry4c4
    hu "I don’t think that’s the solution, guys… And I know that’s definitely not what Keitaro wants…"

    voice audio.hunter_v_conjunction2c
    hu "To be honest, the first thing I wanted to do was call the scoutmasters, but Keitaro stopped me…"

    voice audio.keitaro_v_sigh5
    k "*sigh*"

    voice audio.keitaro_v_guys1c
    k "I really don’t think hurting Taiga or getting him kicked out of camp will do us any good now…"

    voice audio.keitaro_v_well2
    k "If you guys had seen the way he looked, you’d understand…"

    hide cg_fade
    hide fx_burntjournal
    with dissolve

    hide hiro_camp
    hide hiro sad1
    show hiro2_camp at p5_5
    show hiro2 angry1 at p5_5
    voice audio.hiro_v_keitaro12
    hi "Keitaro, you’re seriously still going to forgive Taiga after this?!"

    hide yoichi2_camp
    hide yoichi2 angyr2
    show yoichi_camp at p5_4
    show yoichi angry1 at p5_4
    voice audio.yoichi_v_agree9a1
    yi "Yeah, come on, Frogboy! You gotta stand up for yourself this time!"

    show natsumi sigh1 at p5_3
    voice audio.natsumi_v_sigh3
    n "Although I don’t think we should use violence, I do agree something has to be done… We can’t let this kind of behavior to keep happening."

    hide keitaro_camp
    hide keitaro sad1
    show keitaro2_camp at p5_2
    show keitaro2 sad2 at p5_2
    voice audio.keitaro_v_guys1c
    k "Please don’t get me wrong, guys… I’m really angry and upset about what Taiga did…"

    show hiro2 worry1 at p5_5
    voice audio.hiro_v_agree4a
    hi "Yeah… That journal really meant a lot to you, Keitaro…"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_4
    show yoichi2 annoyed2 at p5_4
    voice audio.yoichi_v_annoyed1
    yi "Tch… Even I get how much it sucks to lose something that important…"

    show keitaro2 sigh2 at p5_2
    voice audio.keitaro_v_sigh5
    k "*sigh*"

    show keitaro2 sad2 at p5_2
    voice audio.keitaro_v_guys1c
    k "I think I need some time alone to think about this. I’m gonna go outside and get some fresh air."

    hide keitaro2_camp
    hide keitaro2 sad2
    with dissolve

    show hunter_camp at p4_1
    show hunter sad1 at p4_1
    show natsumi_camp at p4_2
    show natsumi sad1 at p4_2
    show yoichi2_camp at p4_3
    show yoichi2 annoyed1 at p4_3
    show hiro2_camp at p4_4
    show hiro2 sad1 at p4_4
    with move

    hide natsumi_camp
    hide natsumi sad1
    show natsumi2_camp at p4_2
    show natsumi2 sad2 at p4_2
    voice audio.natsumi_v_worry4c
    n "Keitaro is really disappointed… Should we go after him?"

    hide hunter_camp
    hide hunter sad1
    show hunter2_camp at p4_1
    show hunter2 talking2 at p4_1
    voice audio.hunter_v_disagree1
    hu "I-I don’t think we should. Keitaro needs some time to himself right now."

    show hiro2 confused3 at p4_4
    voice audio.hiro_v_doubt1
    hi "Are you sure, Hunter? He seems really upset…"

    show yoichi2 angry2 at p4_3
    voice audio.yoichi_v_apology2
    yi "I bet if you chased after him, you could get him to stop moping and make him feel better like last time."

    show hunter2 sigh2 at p4_1
    voice audio.hunter_v_sigh5a
    hu "I don’t think so, Yoichi... Keitaro did say he needed to some time alone to think. And we should all respect that."

    hide hunter2_camp
    hide hunter2 sigh2
    show hunter_camp at p4_1
    show hunter talking3 at p4_1
    voice audio.hunter_v_conjunction4c
    hu "All we can do now is be there for Keitaro when he’s ready to talk to us…"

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

    show hunter2_camp at p5_2
    show hunter2 normal2 at p5_2
    show hiro2_camp at p5_1
    show hiro2 normal2 at p5_1
    show keitaro_camp at p5_3
    show keitaro talking1 at p5_3
    with move

    hide hunter2_camp
    hide hunter2 normal1
    show hunter_camp at p5_2
    show hunter talking2 at p5_2
    voice audio.hunter_v_greeting1
    hu "Welcome back, Keitaro…"

    show hiro2 confused1 at p5_1
    voice audio.hiro_v_thinking2a
    hi "I really wanted to go after you, but Hunter stopped me… He said you needed to sort it out yourself…"

    show natsumi2 talking2 at p5_5
    voice audio.natsumi_v_unsure2
    n "I know Hunter was probably right, but I couldn’t help but worry the whole time you’ve been gone…"

    show yoichi2 thinking1 at p5_4
    voice audio.yoichi_v_thinking1
    yi "You haven’t been crying, have you?"

    show hunter shy2 at p5_2
    voice audio.hunter_v_err1a3
    hu "G-Guys… Keitaro just got back. Let's all give him a little space…"

    show hunter shy1 at p5_2
    hu "I’m sure he just needed some time to calm down… Right, Keitaro?"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p5_3
    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_response4
    k "Yeah, I’m fine… Thank you, guys."

    show natsumi2 confused1 at p5_5
    voice audio.natsumi_v_unsure3
    n "Are you sure, Keitaro?"

    show hiro2 sad1 at p5_1
    voice audio.hiro_v_sympathy1
    hi "If you ever need to rant about something, you can always talk to us!"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p5_3
    show keitaro compassion1 at p5_3
    voice audio.keitaro_v_agree4b
    k "Yup! I’m alright – today was just tiring, and so many things happened."
    k "It really sucks that my journal was burnt up like that but… there’s nothing we can do about it now!"

    show keitaro compassion2 at p5_3
    voice audio.keitaro_v_conjunction2b
    k "Besides, we have plenty of time left at the camp for me to take new pictures and start a new journal again!"

    show hunter shy1 at p5_2
    voice audio.hunter_v_amazed1
    hu "It’s amazing how you’re still so optimistic about all this, Keitaro…"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at p5_5
    show natsumi laugh3 at p5_5
    voice audio.natsumi_v_laugh2
    n "Looks like Keitaro always remembers to keep the third Buddy Law: “A buddy always shows a bright smile on his face!”"

    show yoichi2 annoyed3 at p5_4
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh. Don’t even get that started, Mr. Perfect."

    show hunter smile2 at p5_2
    voice audio.hunter_v_laugh2
    hu "I’m glad to see you’re okay, Keitaro. After all you’ve been through, I just knew you’d get through this…"

    show keitaro compassion2 at p5_3
    voice audio.keitaro_v_gratitude3b
    k "T-Thank you, everyone… *sniff*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Everyone was really worried about me…{/i}"
    k "{i}They really do try so hard to make me feel better whenever I’m down… I don’t know what I would do without them…{/i}"
    k "{i}Is this the warmth Taiga was yearning for so long…?{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day22_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
