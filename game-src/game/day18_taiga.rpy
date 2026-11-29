label day18_taiga:
    $ day = timeline_day18
    $ location = location_waterfall
    $ time = timeline_timeday
    scene bg_waterfall_base_day_tent with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound sfxloop_waterfallbase loop
    play bgsound2 birds loop

    show aiden_camp at center
    show aiden normal1 at center
    a "*whistling*"

    show aiden_camp at left2
    show aiden normal1 at left2
    with move

    show yoshinori_camp at right2
    show yoshinori thinking1 at right2
    with dissolve

    yo "..."

    show aiden talking1 at left2
    voice audio.aiden_v_greeting2
    a "Morning, Yoshi! I just got started cooking breakfast - how are you feeling today?"

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_aiden5
    yo "Ah, Aiden… I couldn’t sleep much…"

    show aiden worry1 at left2
    voice audio.aiden_v_worry3b
    a "Yikes… You’re still thinking about yesterday, aren’t you?"

    show yoshinori sad5 at right2
    voice audio.yoshinori_v_sad1
    yo "Y-Yeah… It makes me feel like I’m not doing a good job as a scoutmaster…"

    show aiden confused2 at left2
    voice audio.aiden_v_surprised1a
    a "What? Of course you are! "

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_worry1b
    yo "Are you sure…? I feel like I’m failing with my responsibilities, especially with Taiga…"
    yo "He still has the same hatred from last year…"

    show aiden talking4 at left2
    voice audio.aiden_v_rush4c
    a "Come on, Yoshi! He can’t let go of the past unless you do too, so you gotta stop thinking like that!"
    a "What matters is what you do right now to recover from it."

    show aiden talking3 at left2
    voice audio.aiden_v_compassion2b
    a "And besides, I know you’re trying your hardest for the scouts and doing what you think is best. "

    show aiden talking1 at left2
    voice audio.aiden_v_encourage3
    a "You’ll figure out what to do to help Taiga, I’m sure of it!"

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_doubt2
    yo "You really think so?"

    show aiden talking2 at left2
    voice audio.aiden_v_agree5d
    a "Yeah, just stay open-minded and everything will turn out fine!"

    show yoshinori sad1 at right2
    yo "..."

    show aiden talking1 at left2
    voice audio.aiden_v_yoshinori2
    a "Why don’t you just concentrate on today’s hike for now? "

    show aiden talking3 at left2
    voice audio.aiden_v_thinking3a
    a "If you’re still feeling conflicted later, maybe you can ask Gramps for some advice! He'd probably know how to help you!"

    show yoshinori sigh1 at right2
    voice audio.yoshinori_v_sigh1
    yo "*sigh* You’re right… Maybe I should bring this up with him after all..."

    show aiden compassion2 at left2
    voice audio.aiden_v_compassion3a
    a "You need to stop trying to carry everything on your back! We’re a family here, remember? We help each other out."

    show yoshinori compassion1 at right2
    voice audio.yoshinori_v_laugh1
    yo "Haha… Keitaro said that to me before too."

    show aiden laugh1 at left2
    voice audio.aiden_v_laugh1
    a "Hehe, he sure is something special, huh? I admire how the little dude sticks with Taiga, despite everything!"

    show aiden talking1 at left2
    voice audio.aiden_v_conjunction5a
    a "He actually reminds me of how you were back then: always looking for the best in everyone!"

    show yoshinori compassion3 at right2
    voice audio.yoshinori_v_compassion4a
    yo "Oh Aiden, stop it. "

    show aiden laugh2 at left2
    voice audio.aiden_v_laugh2
    a "Hahaha!"

    play sound phonebutton
    show yoshinori talking2 at right2
    voice audio.yoshinori_v_surprised4a
    yo "Oh, it’s already 6:00 AM. I should go wake up all of the scouts. We still have a long hike back to Camp Buddy."

    show aiden talking1 at left2
    voice audio.aiden_v_agree3e
    a "Right, you go do that. I’ll pack our tents up."

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_gratitude3a
    yo "Thank you for listening to me, Aiden."

    show aiden talking2 at left2
    voice audio.aiden_v_response2
    a "No problem! "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_day with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show taiga3_sleep at center
    show taiga sad1 at center
    t "..."

    show taiga3_sleep at right2
    show taiga sad1 at right2
    with move

    show keitaro_sleep at left2
    show keitaro talking2 at left2
    with dissolve

    voice audio.keitaro_v_taiga1
    k "Oh, Taiga… You’re awake already!"

    show taiga talking2 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah, so are you. Shouldn’t you still be passed out?"
    t "You usually sleep for another hour or so."

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Hehe, well, I guess I knew that you were already up."

    show taiga thinking1 at right2
    voice audio.taiga2_v_response3b
    t "Ah, right… "

    show keitaro_sleep at center
    show keitaro talking1 at center
    with move

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at center
    show keitaro2 worry1 at center
    voice audio.keitaro_v_taiga6
    k "Y-You look a little bothered… Are you okay?"

    hide taiga3_sleep
    hide taiga thinking1
    show taiga2_sleep at right2
    show taiga2 talking1 at right2
    voice audio.taiga_v_agree5b
    t "Yeah, I’m fine… There’s just a lot going on in my head right now…"

    show keitaro2 confused1 at center
    voice audio.keitaro_v_surprised7
    k "L-Like what?"

    show taiga2 thinking1 at right2
    voice audio.taiga2_v_thinking1d
    t "Just the stuff that we talked about last night…"

    show taiga2 sigh1 at right2
    voice audio.taiga_v_sigh1
    t "*sigh* I was up all night trying to look back at my actions."
    t "I feel like I owe you, everyone, and Scoutmaster Yoshi an apology…"

    $ shuffle_menu()
    $ working = False
    menu:
        t "I feel like I owe you, everyone, and Scoutmaster Yoshi an apology…{fast}"
        "Like I said, I've got your back.":
            $ working = True
            $ score_taigatop += 1
            hide keitaro2_sleep
            hide keitaro2 confused1
            show keitaro_sleep at center
            show keitaro compassion1 at center
            voice audio.keitaro_v_taiga6
            k "Like I said last night… I’ve got your back, Taiga."

            hide taiga2_sleep
            hide taiga2 sigh1
            show taiga3_sleep at right2
            show taiga sad2 at right2
            voice audio.taiga_v_i1
            t "I know, but… I need to show everyone that I’ve changed on my own too. "

            show taiga worry3 at right2
            voice audio.taiga_v_conjunction4a1
            t "Don’t get me wrong, I appreciate your offer, but I don’t wanna get you in the middle of the mess I made."

            show keitaro talking2 at center
            voice audio.keitaro_v_oh4
            k "O-Oh! I completely understand, Taiga…!"

            show taiga worry1 at right2
            voice audio.taiga2_v_conjunction3c
            t "But, I have to admit, I don’t even know where to start…"
        "I'll help you out if you're having trouble with anyone.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop +=1
            hide keitaro2_sleep
            hide keitaro2 confused1
            show keitaro_sleep at center
            show keitaro compassion1 at center
            voice audio.keitaro_v_taiga6
            k "I’ll help you out if you’re having trouble with anyone."

            hide taiga2_sleep
            hide taiga2 sigh1
            show taiga3_sleep at right2
            show taiga worry1 at right2
            voice audio.taiga2_v_gratitude1a2
            t "Thanks, Keitaro, but… I need to show everyone that I’ve changed on my own too. "

            show taiga worry3 at right2
            voice audio.taiga_v_conjunction4a1
            t "Don’t get me wrong, I appreciate your offer, but I don’t wanna get you in the middle of the mess I made."

            show keitaro talking2 at center
            voice audio.keitaro_v_oh4
            k "O-Oh! I completely understand, Taiga…!"

            show taiga worry1 at right2
            voice audio.taiga2_v_conjunction3c
            t "But, I have to admit, I don’t even know where to start…"
        "There's no problem between us anymore.":
            $ working = True
            $ score_taigabot += 1
            hide keitaro2_sleep
            hide keitaro2 confused1
            show keitaro_sleep at center
            show keitaro compassion1 at center
            voice audio.keitaro_v_well2
            k "W-Well, there’s no problem between us anymore…"

            hide taiga2_sleep
            hide taiga2 sigh1
            show taiga3_sleep at right2
            show taiga worry1 at right2
            voice audio.taiga_v_i1
            t "It’s not that… I don’t know if I can face everyone else the same way…"

            show keitaro confused3 at center
            voice audio.keitaro_v_surprised6
            k "Why not? "
        "I know you can do it, Taiga.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            hide keitaro2_sleep
            hide keitaro2 confused1
            show keitaro_sleep at center
            show keitaro compassion3 at center
            voice audio.keitaro_v_taiga6
            k "You already showed me you changed, so I know you can do it for everyone else, Taiga…"

            hide taiga2_sleep
            hide taiga2 sigh1
            show taiga3_sleep at right2
            show taiga worry1 at right2
            voice audio.taiga2_v_agree3d
            t "Yeah, but I don’t know if I can face everyone else the same way…"

            show keitaro confused3 at center
            voice audio.keitaro_v_surprised6
            k "Why not? "

    hide taiga3_sleep
    hide taiga worry1
    show taiga2_sleep at right2
    show taiga2 sad2 at right2
    voice audio.taiga2_v_annoyed1b
    t "After the sportsfest, the bet, and all the bullying… I’m not sure they’ll believe me…"
    t "I wouldn’t believe me either."

    hide taiga2_sleep
    hide taiga2 sad2
    show taiga3_sleep at right2
    show taiga sigh1 at right2
    voice audio.taiga_v_sigh1
    t "I’ve been going over what I wanna say to them in my head and it just keeps making me cringe… "

    show keitaro compassion3 at center
    voice audio.keitaro_v_worry3b
    k "Relax Taiga, you don’t have to make up to everyone immediately… This kind of thing takes time."

    hide taiga3_sleep
    hide taiga sigh1
    show taiga2_sleep at right2
    show taiga2 worry1 at right2
    voice audio.taiga2_v_thinking1f
    t "*sigh* You’re right… "

    play sound doublewhistle
    show keitaro_sleep at p4_3
    show keitaro surprised1 at p4_3
    show taiga2_sleep at p4_4
    show taiga2 normal2 at p4_4
    with move

    show lee_sleep at p4_1
    show lee tired1 at p4_1
    show eduard_sleep at p4_2
    show eduard annoyed1 at p4_2
    with dissolve

    voice audio.eduard_v_annoyed5b
    e "Ugh, you’ve gotta be freaking kidding me! That’s two days in a row they’ve messed with my beauty sleep!"

    show lee tired3 at p4_1
    voice audio.lee_v_agree1a
    l "Indeed… My circadian rhythm was perfect prior to this trip, but these irregular schedules have thrown it completely out of sync…"

    hide taiga2_sleep
    hide taiga2 normal2
    show taiga3_sleep at p4_4
    show taiga talking2 at p4_4
    voice audio.taiga2_v_guys2c
    t "It’s probably time to head back to camp. Come on, I’ll help you guys get ready."

    show eduard laugh1 at p4_2
    voice audio.eduard_v_celebrate10a
    e "Oh sure, Taiga~ That would be lovel-"

    show eduard surprised1 at p4_2
    voice audio.eduard_v_surprised2b
    e "Wait w-whaaattt…?"

    show lee talking2 at p4_1
    voice audio.lee_v_taiga2
    l "Have you received a higher-than-average amount of sleep, Taiga? This behavior is quite unexpected!"

    show lee_sleep at p5_2
    show lee normal1 at p5_2
    show eduard_sleep at p5_3
    show eduard normal1 at p5_3
    show keitaro_sleep at p5_4
    show keitaro normal1 at p5_4
    show taiga3_sleep at p5_5
    show taiga awkward4 at p5_5
    with move

    show yoshinori_camp at p5_1
    show yoshinori talking1 at p5_1
    with dissolve

    voice audio.yoshinori_v_campers1b
    yo "Campers! It’s time to— Oh… You’re already awake."

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_yessir1a
    k "Ah, yes, sir! We heard the whistle."

    hide taiga3_sleep
    hide taiga awkward4
    show taiga2_sleep at p5_5
    show taiga2 shy5 at p5_5
    t "..."

    show yoshinori awkward1 at p5_1
    yo "..."

    show yoshinori awkward3 at p5_1
    voice audio.yoshinori_v_ignored1
    yo "Ehem… We’ll be hiking back to Camp Buddy soon, and Aiden has prepared breakfast. Please get ready while I wake up the other scouts."

    show keitaro talking2 at p5_4
    voice audio.keitaro_v_yessir1b
    k "Y-Yes, sir!"

    hide yoshinori_camp
    hide yoshinori awkward3
    with dissolve

    show lee_sleep at p4_1
    show lee thinking1 at p4_1
    show eduard_sleep at p4_2
    show eduard normal1 at p4_2
    show keitaro_sleep at p4_3
    show keitaro normal2 at p4_3
    show taiga2_sleep at p4_4
    show taiga2 shy5 at p4_4
    with move

    voice audio.lee_v_thinking2b
    l "I-I suppose we should begin packing our belongings, then?"

    show eduard talking2 at p4_2
    voice audio.eduard_v_agree5a
    e "Uhh… yeah, sure… "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}After we got dressed, we noticed everyone taking down tents and decided to get started on ours as well…{/i}"
    k "{i}Eventually, after cleaning up the campsite and having a quick breakfast, we were ready to march out.{/i}"
    k "{i}I’ll always remember this place, and the time I spent here with Taiga…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound trekking
    $ renpy.pause (2.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop
    play bgsound birds loop

    show eduard_camp at p5_1
    show eduard talking4 at p5_1
    show lee_camp at p5_2
    show lee normal1 at p5_2
    show keitaro_camp at p5_4
    show keitaro normal1 at p5_4
    show taiga3_camp at p5_5
    show taiga normal1 at p5_5
    voice audio.eduard_v_lee2
    e "Psst. Lee! "

    show lee thinking1 at p5_2
    voice audio.lee_v_confused4
    l "H-Huh?"

    show eduard thinking1 at p5_1
    voice audio.eduard_v_thinking2a
    e "D-Did you notice something different about Taiga today?"

    show lee thinking1 at p5_2
    voice audio.lee_v_thinking2b
    l "Something different? Not that I’ve observed."

    show eduard talking3 at p5_1
    voice audio.eduard_v_conjunction1c
    e "I don’t know… He kinda feels fluffy today for some reason…"

    show lee talking2 at p5_2
    voice audio.lee_v_disagree4a2
    l "I did not ascertain any significant change of hair growth for Taiga today, unfortunately…"

    show eduard annoyed1 at p5_1
    voice audio.eduard_v_insult2c
    e "No, you idiot! I mean fluffy as in like… warm and a little tender…"

    show lee thinking1 at p5_2
    voice audio.lee_v_question1
    l "Again, I don’t understand your use of adjectives to describe the change that you see from Taiga… He is not a section of meat to be tenderized."

    show eduard angry5 at p5_1
    voice audio.eduard_v_annoyed5a
    e "Ugh… You're hopeless… I mean Taiga is a little nicer today!"

    show lee talking1 at p5_2
    voice audio.lee_v_agree4b1
    l "Oh! Why didn’t you say so from the start? Of course I noticed his rather exuberant mood today! "

    show eduard talking4 at p5_1
    voice audio.eduard_v_agree6a
    e "Yeah, I know right? He’s not cranky like he usually is in the mornings."
    e "He helped us pack our stuff, he’s smiling often, and he even complimented my makeup today, which, by the way, he never does… "

    show lee thinking1 at p5_2
    voice audio.lee_v_thinking2a
    l "Hmm… now that you’ve pointed it out… he did listen to me talking about theoretical physics this morning without his usual \"Shut up, Lee\" line."

    show eduard confused3 at p5_1
    voice audio.eduard_v_lee6
    e "What do you think happened yesterday when we left him with Keitaro?"
    e "They seem a little chummier lately… like… they’re actual friends or something."

    show lee talking2 at p5_2
    voice audio.lee_v_conjunction2b
    l "I do think that Keitaro has provided some kind of influence on Taiga’s attitude lately…"
    l "But my presumptions will not confirm anything. Maybe it’s best if you ask them directly?"

    show eduard surprised1 at p5_1
    voice audio.eduard_v_surprised2c
    e "W-What? We both know what happens when we ask Taiga something like that."
    e "And besides, I’m just assuming… Maybe it’s just my imagination and all."

    show taiga thinking2 at p5_5
    voice audio.taiga2_v_thinking2c
    t "Hmm…"

    show keitaro confused2 at p5_4
    k "...?"

    show lee talking3 at p5_2
    voice audio.lee_v_conjunction3d1
    l "Well, we won’t gain any insight if we just stay put and are satisfied with baseless conclusions."
    l "Taiga has never allowed us into his personal and deepest thoughts and-"

    show eduard_camp at p4_1
    show eduard surprised1 at p4_1
    show lee_camp at p4_2
    show lee surprised1 at p4_2
    show keitaro_camp at p4_3
    show keitaro confused2 at p4_3
    show taiga3_camp at p4_4
    show taiga annoyed1 at p4_4
    with move

    t "*unimpressed look*"

    show taiga annoyed4 at p4_4
    voice audio.taiga_v_edlee3
    t "You two realize I’m three feet away from you and can hear you talking about me, right?"

    show eduard laugh1 at p4_1
    voice audio.eduard_v_laugh2
    e "A-Ahehe, w-well—"

    show lee talking2 at p4_2
    voice audio.lee_v_conjunction2a
    l "Eduard here wishes to know why your attitude has drastically changed from, and I quote, ferocious to \"fluffy, warm and tender.\""

    show eduard angry2 at p4_1
    voice audio.eduard_v_lee7
    e "L-Lee!!"

    show taiga shy4 at p4_4
    voice audio.taiga2_v_conjunction3a
    t "Well… "
    t "I-I know this is weird to hear, especially coming from me, but… I’m gonna try my best not to be mean like before…"

    show eduard talking1 at p4_1
    voice audio.eduard_v_lee4
    e "See? I told you, Lee, it’s probably just my imagina—"

    show eduard surprised3 at p4_1
    voice audio.eduard_v_surprised2e
    e "SAY WHAT?!" with vpunch

    show taiga shy2 at p4_4
    voice audio.taiga2_v_conjunction1c
    t "L-Let’s just say Keitaro helped me realize a lot of things…"

    show eduard angry2 at p4_1
    voice audio.eduard_v_keitaro2
    e "Keitaro, a little word."

    show keitaro panic1 at p4_3
    voice audio.keitaro_v_aah2
    k "A-Ah…!"

    show eduard_camp at p4_2
    show eduard angry2 at p4_2
    show lee_camp at p4_1
    show lee surprised1 at p4_1
    with move

    show lee_camp at p5_1
    show lee surprised1 at p5_1
    show eduard_camp at p5_2
    show eduard angry5 at p5_2
    show keitaro_camp at p5_3
    show keitaro panic1 at p5_3
    show taiga3_camp at p5_5
    show taiga surprised1 at p5_5
    with move

    voice audio.eduard_v_greeting2
    e "Okay, I don’t know what kind of magical fruit, spell, or potion you gave to Taiga, but I am 100 percent sure this is not the same Taiga that we know and love."

    show keitaro panic2 at p5_3
    voice audio.keitaro_v_question4
    k "W-What are you talking about? This is the same Taiga…"

    show eduard confused3 at p5_2
    voice audio.eduard_v_doubt3
    e "I cannot BELIEVE that he’s gone full circle in one night! That is just impossible!"

    show lee talking2 at p5_1
    voice audio.lee_v_idea2
    l "Unless Keitaro has disposed of the old Taiga and replaced him with an exact doppelganger that he has conjured with his evil frog magic while we were sleeping! "

    show eduard annoyed1 at p5_2
    voice audio.eduard_v_doubt1
    e "REALLY?!"

    show lee_camp at p4_1
    show lee surprised1 at p4_1
    show eduard_camp at p4_2
    show eduard surprised1 at p4_2
    show taiga3_camp at p4_3
    show taiga confused3 at p4_3
    show keitaro_camp at p4_4
    show keitaro awkward1 at p4_4
    with move

    voice audio.taiga_v_edlee3
    t "Oh come on, you two, you guys are always so extra."
    t "Is it really that shocking for me to be nice…? "

    show eduard talking4 at p4_2
    voice audio.eduard_v_conjunction1b
    e "W-Well, no… This reminds me of how you were when we first met… Which feels like forever ago."

    show lee thinking1 at p4_1
    voice audio.lee_v_thinking3a2
    l "I think the more shocking part was for you to be nice to Keitaro, Taiga."

    hide taiga3_camp
    hide taiga confused3
    show taiga2_camp at p4_3
    show taiga2 sigh1 at p4_3
    voice audio.taiga_v_meh5
    t "I’ve just gotten tired okay? And besides… what reasons do I have to hate Keitaro anyway?"

    show eduard thinking1 at p4_2
    e "..."

    show eduard talking2 at p4_2
    voice audio.eduard_v_keitaro6
    e "I swear, it seems like you've really brainwashed Taiga, Keitaro!"

    show lee talking3 at p4_1
    voice audio.lee_v_agree1c
    l "I agree… There is still the possibility that the Taiga we are currently speaking to is a clone, after all."

    show taiga2 worry1 at p4_3
    voice audio.taiga2_v_rush1a
    t "Don’t be silly, you two… "

    $ shuffle_menu()
    $ working = False
    menu:
        t "Don’t be silly, you two… {fast}"
        "We didn't do anything!":
            $ working = True
            $ score_taigabot += 1
            show keitaro talking1 at p4_4
            show keitaro_sweat1 at p4_4
            voice audio.keitaro_v_agree2
            k "Y-Yeah, we didn’t do anything, guys!"

            hide keitaro_camp
            hide keitaro talking1
            show keitaro_sweat1
            show keitaro2_camp at p4_4
            show keitaro2 laugh2 at p4_4
            voice audio.keitaro_v_laugh6
            k "I-It just happened, ahehehe…"

            hide taiga2_camp
            hide taiga2 worry1
            show taiga3_camp at p4_3
            show taiga sigh1 at p4_3
            voice audio.taiga_v_sigh1
            t "*sigh* Now you’re making it sound suspicious…"
        "Taiga's always been a nice guy!":
            $ working = True
            $ score_taigatop +=1
            show keitaro worry1 at p4_4
            voice audio.keitaro_v_guys1d
            k "Come on guys, we all know Taiga’s a nice guy!"

            show taiga2 sigh1 at p4_3
            voice audio.taiga_v_sigh1
            t "*sigh* Don’t start with that cheesy crap again, Keitaro…"
        "It's the magic of the waterfalls.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro talking2 at p4_4
            voice audio.keitaro_v_unsure3
            k "Maybe it was the magic of the waterfalls!"

            show eduard surprised1 at p4_2
            voice audio.eduard_v_surprised2d
            e "Whaaaat? Is that where you two ran off to yesterday?"

            hide taiga2_camp
            hide taiga2 worry1
            show taiga3_camp at p4_3
            show taiga talking4 at p4_3
            voice audio.taiga2_v_agree3b
            t "Yeah, Keitaro and I went swimming last night."

            show lee surprised1 at p4_1
            voice audio.lee_v_surprised1c
            l "*gasp* And we weren’t invited?!"

            show taiga laugh1 at p4_3
            voice audio.taiga2_v_laugh2c
            t "Hehe, trust me, you two didn’t wanna be there."

            hide keitaro_camp
            hide keitaro talking2
            show keitaro_camp_blush1 at p4_4
            show keitaro worry3 at p4_4
            voice audio.keitaro_v_taiga5
            k "T-Taiga!"
        "It's because of last night.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop +=1
            show keitaro talking2 at p4_4
            voice audio.keitaro_v_unsure2
            k "Maybe it’s because of last night when we-"

            hide taiga2_camp
            hide taiga2 worry1
            show taiga3_camp_blush1 at p4_3
            show taiga talking1 at p4_3
            voice audio.taiga2_v_keitaro5b
            t "H-Hey, Keitaro!"

            show eduard confused3 at p4_2
            voice audio.eduard_v_confused4a
            e "Huh? Did you two go swimming or something?"

            hide taiga3_camp_blush1
            hide taiga talking1
            show taiga3_camp at p4_3
            show taiga_sweat1 at p4_3
            show taiga talking4 at p4_3
            voice audio.taiga_v_agree3b
            t "Y-Yeah, swimming! Nothing else!"

            show keitaro playful1 at p4_4
            voice audio.keitaro_v_laugh4
            k "Hehe, just a quick dip into-"

            hide taiga_sweat1
            hide taiga3_camp
            hide taiga talking4
            show taiga_camp at p4_3
            show taiga shy3 at p4_3
            voice audio.taiga2_v_panic1a
            t "GAH! Stop it already!"

    hide keitaro2_camp
    hide keitaro2 laugh2
    hide keitaro_camp_blush1
    hide keitaro worry3
    show keitaro_camp at p4_4
    show keitaro normal1 at p4_4
    hide taiga2_camp
    hide taiga2 sigh1
    hide taiga_camp
    hide taiga shy3
    show taiga3_camp at p4_3
    show taiga normal1 at p4_3
    show lee normal1 at p4_1
    show eduard normal1 at p4_2

    show seto_camp at p10_9
    show seto talking3 at p10_9
    show felix_camp at p10_10
    show felix normal1 at p10_10
    with dissolve

    voice audio.seto_v_keitaro3
    s "Hey Keitaro!"

    show eduard_camp at p6_2
    show eduard normal1 at p6_2
    show lee_camp at p6_1
    show lee normal1 at p6_1
    show taiga3_camp at p6_3
    show taiga normal1 at p6_3
    show keitaro_camp at p6_4
    show keitaro talking1 at p6_4
    show seto_camp at p6_5
    show seto normal1 at p6_5
    show felix_camp at p6_6
    show felix normal1 at p6_6
    with move

    voice audio.keitaro_v_greeting2
    k "Oh, hey there, Seto and Felix! What are you guys up to?"

    show seto talking4 at p6_5
    voice audio.seto_v_conjunction3c
    s "Haha well, we just wanted to check up on you. You know, since you’ve broken your camera and all."

    show keitaro worry1 at p6_4
    voice audio.keitaro_v_oh3
    k "O-Oh… Looks like word has gotten around, huh?"

    show eduard annoyed1 at p6_2
    show lee angry1 at p6_1
    show felix talking2 at p6_6
    voice audio.felix_v_agree1a
    f "Yeah. If I were you, Keitaro, I would sue Taiga for it and make him pay for the damage."

    show seto laugh2 at p6_5
    voice audio.seto_v_laugh1c
    s "Haha, I don’t think it works that way, Felix. "

    show seto talking4 at p6_5
    s "But that must’ve sucked big time, trust me. I know how it feels to have your favorite gadget all broken up."

    show keitaro talking1 at p6_4
    show keitaro_sweat1 at p6_4
    voice audio.keitaro_v_compassion9
    k "W-Well, it’s totally fine, Sir Aiden said he might be able to fix it when we get back to the camp anyway."
    k "And besides, it’s not Taiga’s fault… It was just a little accident. It’s not a big deal, really."

    show taiga sad1 at p6_3
    show eduard angry1 at p6_2
    show seto talking6 at p6_5
    voice audio.seto_v_sad2c
    s "Up to you dude. I’m just saying that Taiga is bad news. Everybody knows that already."

    show felix talking6 at p6_6
    voice audio.felix_v_agree1d
    f "I agree, you should really stop hanging out with people who influence you negatively, Keitaro."

    show taiga3_camp at p6_2
    show taiga normal1 at p6_2
    show keitaro_camp at p6_3
    show keitaro surprised1 at p6_3
    hide keitaro_sweat1
    show eduard_camp at p6_4
    show eduard angry1 at p6_4
    with move

    voice audio.eduard_v_question2
    e "Ummm… excuse me?! We’re right here! How dare you talk badly about Taiga out in the open like that! "
    e "Didn’t you hear that Keitaro say it was just an accident?"

    show seto annoyed2 at p6_5
    voice audio.seto_v_angry4b
    s "Hey, don’t blame me, that’s what everyone is talking about. "

    show seto talking4 at p6_5
    voice audio.seto_v_conjunction1c
    s "Anyway, we didn’t come here to fight with you guys. We’re just here to catch up with Keitaro."
    s "Come on, Felix."

    show felix talking3 at p6_6
    voice audio.felix_v_goodbye1c
    f "See you later, Keitaro."

    hide seto_camp
    hide seto talking4
    hide felix_camp
    hide felix talking3
    with dissolve

    show lee_camp at p4_1
    show lee angry1 at p4_1
    show taiga3_camp at p4_2
    show taiga normal1 at p4_2
    show keitaro_camp at p4_3
    show keitaro worry1 at p4_3
    show eduard_camp at p4_4
    show eduard angry2 at p4_4
    with move

    voice audio.eduard_v_annoyed5a
    e "Eugh! The nerve!"

    show taiga talking2 at p4_2
    voice audio.taiga2_v_compassion3c
    t "Give it a rest, Eduard. "

    show eduard angry5 at p4_4
    voice audio.eduard_v_panic1
    e "B-But they shouldn’t be going around spreading lies like that! "

    show taiga worry1 at p4_2
    voice audio.taiga2_v_conjunction3a
    t "Well, they’re not completely wrong… It was mostly my fault the camera fell anyway…"
    t "Plus, I kinda bullied them when they first got here, so it’s no wonder they don’t like me. "

    show lee talking3 at p4_1
    voice audio.lee_v_confused3
    l "The incident with Keitaro’s camera they were referring to was true?"

    show keitaro panic1 at p4_3
    voice audio.keitaro_v_aah2
    k "A-Ah, it wasn’t a big deal, guys! My camera fell from the top of the falls, but it was just an accident!"

    show keitaro awkward2 at p4_3
    voice audio.keitaro_v_conjunction2b
    k "Taiga was able to get it back for me, and Sir Aiden says he’ll be able to fix it too!"

    show lee panic2 at p4_1
    voice audio.lee_v_surprised4b
    l "What, did I hear that correctly? Taiga retrieved it for you? I am shocked at this discovery!"

    show eduard worry2 at p4_4
    voice audio.eduard_v_omg1
    e "Gee… I’m having a hard time processing all of this… "

    show taiga talking1 at p4_2
    voice audio.taiga_v_conjunction1b
    t "Like I said, I don’t want to cause any more trouble than I already have."
    t "Come on, let’s just keep hiking. I wanna get back to camp and take a shower. "

    hide keitaro_camp
    hide keitaro awkward2
    hide taiga3_camp
    hide taiga talking1
    with dissolve

    show lee_camp at left2
    show lee surprised1 at left2
    show eduard_camp at right2
    show eduard worry1 at right2
    with move

    voice audio.eduard_v_sigh2
    e "This is just way too sudden, Lee! I mean, don’t get me wrong, I’m super happy we finally have a friendly Taiga again, but like, it’s so out of nowhere!"

    show lee talking1 at left2
    voice audio.lee_v_thinking2a
    l "Hmm… I suppose we were incorrect in our assumptions that Taiga was getting along less with Keitaro than before."
    l "The two of them have been spending a great deal of time together. And admittedly, even I have begun to enjoy Keitaro’s companionship."

    show eduard sad4 at right2
    voice audio.eduard_v_thinking2b
    e "I guess when you put it that way… I’m not as grossed out by Keitaro as I used to be either. "

    show lee talking2 at left2
    voice audio.lee_v_conjunction2b
    l "Either way, this change is purely for our benefit. I would much prefer to enjoy my time here with Taiga as opposed to planning complex revenge schemes."

    show eduard compassion2 at right2
    voice audio.eduard_v_sigh2
    e "*sigh* That’s true.…"

    show eduard annoyed1 at right2
    voice audio.eduard_v_annoyed5b
    e "Eugh… I can’t wait to go back to Camp Buddy to just process all of this."

    scene cg black with fade
    k "{i}We covered the rest of the hike back without incident, eventually arriving back at the camp entrance arch…{/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound birds loop

    show aiden_camp at p4_1
    show aiden normal1 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori thinking1 at p4_2
    show goro2_camp at p4_3
    show goro2 talking3 at p4_3
    show yuri_camp_cap at p4_4
    show yuri normal1 at p4_4
    voice audio.goro_v_greeting5
    g "Welcome back to Camp Buddy, scouts! I hope you all enjoyed this vacation!"

    show yoshinori surprised4 at p4_2
    show goro2 talking6 at p4_3
    voice audio.goro_v_impressed3b
    g "I am extremely proud of all of you for your good behavior. There were no major rule incidents during the entire trip, and everyone managed to get along well."
    g "In addition, both the beach and the falls were left in pristine condition, as I ordered. You have all done a great job and can take the rest of the day off to rest!"

    hide goro2_camp
    hide goro2 talking6
    show goro_camp at p4_3
    show goro talking3 at p4_3
    voice audio.goro_v_yoshinori2
    g "Yoshinori?"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_goro1
    yo "A-Ah, yes sir?"

    show goro confused2 at p4_3
    voice audio.goro_v_thinking2a
    g "Would you like to say anything?"

    show yoshinori awkward1 at p4_2
    voice audio.yoshinori_v_panic2c
    yo "Ah, no sir!"

    show goro talking3 at p4_3
    voice audio.goro_v_goodbye1a
    g "Okay, then you’re all dismissed! We’ll see you tomorrow for another activity! Thank you again, and I am proud of you for not causing a fuss."

    show goro talking2 at p4_3
    voice audio.goro_v_agree3a
    g "…Alright. Now, scoutmasters, I need to speak with you all for a trip debriefing. Let’s head back to my office."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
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

    show yuri_camp_cap at p4_1
    show yuri normal1 at p4_1
    show goro_camp at p4_2
    show goro talking3 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori thinking1 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    voice audio.goro_v_conjunction1c
    g "…For the next item… Yuri, the itinerary you created for the trip worked perfectly. There was never a concern that we would run out of time for an activity or be late to a destination."

    show yuri talking1 at p4_1
    voice audio.yuri_v_gratitude1
    yu "Hehe, thank you, Dad~"

    show goro talking2 at p4_2
    voice audio.goro_v_impressed3a
    g "Meanwhile, I am impressed with how well you managed to keep the scouts fed and the beach clean, Aiden. You performed above expectations."

    show aiden compassion2 at p4_4
    voice audio.aiden_v_touch1a
    a "Aww, thanks, Gramps! I could get used to compliments like that from you!"

    show goro annoyed2 at p4_2
    voice audio.goro_v_annoyed2a
    g "Will you stop calling me that godforsaken nickname?! I’m still plenty youthful, you know!"

    show goro talking7 at p4_2
    voice audio.goro_v_ignored1
    g "*ahem* And finally, Yoshinori, I’m pleased with the way you supervised the scouts. Outside of our one discussion, it seems that everyone got along fine."

    show aiden confused1 at p4_4
    show yoshinori awkward1 at p4_3
    yo "..."

    show goro talking2 at p4_2
    voice audio.goro_v_conjunction1a
    g "Anyway, while I’ve dismissed the scouts for the day, there are still duties to be performed and work to be done around here."
    g "You all know your daily responsibilities. See to it they are completed while the scouts rest! Is that understood?"

    show yuri laugh1 at p4_1
    voice audio.yuri_v_response4b
    yu "You can count on me, Dad!"

    show aiden talking1 at p4_4
    voice audio.aiden_v_agree1a
    a "Yep! I’ll cook them up something special for today, now that I have a kitchen again!"

    show goro talking3 at p4_2
    voice audio.goro_v_goodbye1a
    g "Then that should be all for today. Go ahead and proceed with your normal routines."
    g "Just drop by if you have any further inquiries. You are all dismissed."

    show yuri talking1 at p4_1
    voice audio.yuri_v_gratitude4b1
    yu "Thanks, Dad!"

    show aiden talking1 at p4_4
    voice audio.aiden_v_goodbye1
    a "See ya later, Gramps!"

    hide yuri_camp_cap
    hide yuri talking1
    hide aiden_camp
    hide aiden talking1
    with dissolve

    show goro_camp at left2
    show goro sigh1 at left2
    show yoshinori_camp at right2
    show yoshinori thinking1 at right2
    with move

    voice audio.goro_v_sigh3
    g "*sigh* That Aiden…"

    show goro talking8 at left2
    voice audio.goro_v_yoshinori7
    g "Yoshinori, before you leave, a word? If I may? "

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_agree5a
    yo "Oh, yes, sir?"

    show goro confused2 at left2
    voice audio.goro_v_thinking2a
    g "You still seem just as dazed as you were at the beach. "
    g "I can’t ignore when one of my scoutmasters is feeling distressed. Tell me what’s on your mind. "

    show yoshinori talking5 at right2
    voice audio.yoshinori_v_conjunction8d
    yo "A-Ah… There’s just been a lot going on in my head recently, sir."

    show goro confused1 at left2
    voice audio.goro_v_thinking1a
    g "Does it have something to do with that camera incident involving Mr. Nagame and Mr. Akatora?"

    show yoshinori surprised1 at right2
    voice audio.yoshinori_v_surprised1a
    yo "W-What?! You knew about that?!"

    show goro talking2 at left2
    voice audio.goro_v_conjunction4a
    g "Rumors spread quickly around the camp, Yoshinori. I overheard some of the scouts discussing it this morning."
    g "And Aiden warned me about it as well."

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_apology1
    yo "I see… I apologize for not reporting it to you immediately… I thought I could resolve the problem without telling you."
    yo "Everything was going so well the past few weeks, and I didn’t want to let you down."

    show goro sigh1 at left2
    voice audio.goro_v_sigh3
    g "*sigh* You still haven’t changed from before. You know all too well that you shouldn’t be burdening yourself with things you can’t handle on your own."

    show goro talking1 at left2
    voice audio.goro_v_conjunction1b
    g "Anyway, I promised Aiden and Yuri to handle this calmly, unlike before."
    g "But you should be aware of the risk that was involved in that scenario. Luckily, nobody got hurt seriously, so we can just let bygones be bygones."

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_agree5d
    yo "Y-Yes, sir."

    show goro talking2 at left2
    voice audio.goro_v_conjunction2a
    g "But I am more concerned about your relationship with your scouts… specifically Mr. Akatora."
    g "I thought things were going smoothly with him? How did the situation get this carried away?"

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_doubt1
    yo "I’m really doing my best, but Taiga just isn’t willing to listen to me."
    yo "I don’t know what else to do… I’ve tried to guide him over and over again, but every time I do, he just does the opposite."

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_sad1
    yo "It’s like whatever I say goes in one ear and out the other…!"

    show goro talking8 at left2
    voice audio.goro_v_thinking2a
    g "Hmm… Here’s a word of advice, Yoshinori. Take it from someone who has gone through the same thing and handled different kinds of scouts in the past."
    g "Ask yourself… Don’t you think that having such a stigma of him is what makes him feel isolated from everyone else?"

    show goro talking2 at left2
    voice audio.goro_v_conjunction4a
    g "Try to put yourself in his shoes and view the world from his eyes, because that’s the only way you’ll know where his emotions and actions are coming from."
    g "Mr. Akatora has always been a troubled scout, struggling to get along with others."

    show goro talking2 at left2
    voice audio.goro_v_conjunction3b
    g "He misbehaves because his peers have decided that he is nothing more than a bully, and his counselors believe that he is difficult to handle, instead of trying to see past his problems."

    show yoshinori talking5 at right2
    voice audio.yoshinori_v_goro6
    yo "I… never really thought of it that way…"

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_question2
    yo "B-But… what else can I do? He keeps pushing me away when I try to help him…"

    show goro talking2 at left2
    voice audio.goro_v_question2
    g "Then maybe he doesn’t need any help."

    show yoshinori surprised4 at right2
    yo "...!"

    show goro confused1 at left2
    voice audio.goro_v_thinking2a
    g "I was cautious of Mr. Akatora after the incident with Mr. Nagame at the sportsfest, but to my surprise, he has slowly but surely been improving… Well, until yesterday…"
    g "What caused such hostility between the two of you?"

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_conjunction8a
    yo "Well... It came to my attention that his relationship with Keitaro was headed in an unhealthy direction ever since the sportsfest..."
    yo "Having observed Taiga's oppressive behavior and Keitaro's submissive personality, I didn't want to see such a negative cycle continue... "

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_conjunction4a
    yo "I attempted to correct Taiga's behavior by presenting him opportunities to bond with Keitaro the right way."

    show goro confused2 at left2
    voice audio.goro_v_confused3b
    g "And therefore, you made assumptions about the two scouts, leading yourself to believe that their relationship was bad."

    show yoshinori thinking1 at right2
    yo "..."

    show goro sigh1 at left2
    voice audio.goro_v_sigh3
    g "*sigh* I can't blame you, even I made that mistake the first time I met them when I came back this term."
    g "The only reason I'd think Mr. Akatora would push you away is because you might be forcing him to conform to your standards and turn him into what you perceive as the ideal scout."

    show yoshinori surprised4 at right2
    yo "...!"

    show goro talking1 at left2
    voice audio.goro_v_suspicious1
    g "I don't mean to be harsh or judgmental about the way you handle your scouts, but from how you were the past few days, it’s obvious you needed some advice."

    show goro confused1 at left2

    g "Although, I should have stepped in and helped long before now instead of just observing. "

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_gratitude2
    yo "N-No, sir! I really do appreciate your advice! "

    show goro talking2 at left2
    voice audio.goro_v_thinking1a
    g "In any case, I know your intentions are good… But I want you and Mr. Akatora to resolve your issues with each other. "
    g "The two of you need to come to an understanding, and as his scoutmaster and an authority figure, you are expected to be more patient and understanding with him."

    show goro confused1 at left2
    voice audio.goro_v_question4
    g "Is that clear?"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_agree5b1
    yo "Y-Yes, sir!"

    show goro talking3 at left2
    voice audio.goro_v_happy1a
    g "Good. "

    show yoshinori talking5 at right2
    voice audio.yoshinori_v_apology1
    yo "I apologize for not trusting you on this matter sooner, sir… As the camp president, you had every right to know about important things like this…"
    yo "More importantly, I should’ve known that you’d understand my shortcomings and could give me the guidance I needed…."

    show goro compassion1 at left2
    voice audio.goro_v_yoshinori6
    g "You don’t need to do everything alone, Yoshinori. I’m here to help you."

    show yoshinori_camp at center
    show yoshinori smile1 at center
    with move

    show goro surprised1 at left2
    yo "*hugs Goro*"

    show yoshinori_camp at right2
    show yoshinori talking1 at right2
    with move

    voice audio.yoshinori_v_gratitude3a
    yo "Thank you, sir! "

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show goro compassion1 at left2
    g "..."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_taiga_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop

    show eduard_camp at p4_1
    show eduard confused1 at p4_1
    show lee_camp at p4_2
    show lee thinking1 at p4_2
    show keitaro_camp at p4_3
    show keitaro relief4 at p4_3
    show taiga3_camp at p4_4
    show taiga normal1 at p4_4
    voice audio.keitaro_v_relief4
    k "Whew… That should be the last of the stuff to unpack!"

    show taiga talking5 at p4_4
    voice audio.taiga2_v_gratitude2a1
    t "Thanks for helping me out, Keitaro. I appreciate it."

    show lee worry1 at p4_2
    voice audio.lee_v_ugh1a1
    l "Meanwhile, I am currently exhibiting the first symptoms of starvation. My stomach is experiencing some contractions…"

    show eduard annoyed1 at p4_1
    voice audio.eduard_v_question1
    e "Or you can just say you’re hungry, Lee. Like any normal person would."

    show lee talking2 at p4_2
    voice audio.lee_v_conjunction2c
    l "You should know that my sesquipedalian loquaciousness gets progressively worse by the minute the longer I stay hungry."

    show eduard angry2 at p4_1
    voice audio.eduard_v_lee4
    e "What-EVER, Lee! "

    show eduard thinking1 at p4_1
    voice audio.eduard_v_thinking1a
    e "But now that you mention it, me too. We started hiking so quickly today that I didn’t even finish my breakfast."
    e "Not only that, I’ve been missing out on my essential beauty foods the entire time we were away from camp!"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_conjunction2a
    k "Oh, I was actually about to bring all our dirty laundry out. If you guys want, I can get us all some snacks on my way back! "

    show eduard laugh4 at p4_1
    voice audio.eduard_v_celebrate10c
    e "That’s perfect, brunette~! One avocado smoothie for me please! "

    show lee talking1 at p4_2
    voice audio.lee_v_thinking3a1
    l "I will take my usual request. Fiber bars.... with walnuts!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_agree5a
    k "Okay! What about you, Taiga?"

    show taiga talking2 at p4_4
    voice audio.taiga2_v_surprised1c
    t "Oh, I’ll come with you. You won’t be able to carry all that back here on your own."

    $ shuffle_menu()
    $ working = False
    menu:
        t "Oh, I’ll come with you. You won’t be able to carry all that back here on your own.{fast}"
        "Why don't you catch up with Eduard and Lee?":
            $ working = True
            $ score_taigabot += 1
            show keitaro talking2 at p4_3
            voice audio.keitaro_v_compassion9
            k "It’s alright! You can stay here and catch up with Eduard and Lee!"
        "You don't have to!":
            $ working = True
            $ score_taigatop +=1
            show keitaro talking2 at p4_3
            voice audio.keitaro_v_taiga1
            k "You don’t have to! I’ll be quick!"
        "You can stay and rest!":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro smile2 at p4_3
            voice audio.keitaro_v_laugh4
            k "No, it’s alright, Taiga! I appreciate it, but you guys can stay and rest here."
        "I can handle it!":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro smile2 at p4_3
            voice audio.keitaro_v_laugh4
            k "I can handle it, don’t worry! I’ll make sure to pick you up a couple burgers too, hehe~"

    show taiga talking5 at p4_4
    voice audio.taiga2_v_agree1b
    t "Alright. "

    hide keitaro_camp
    hide keitaro smile2
    hide keitaro talking2
    with dissolve

    show eduard_camp at left
    show eduard confused3 at left
    show taiga3_camp at center
    show taiga awkward4 at center
    show lee_camp at right
    show lee normal2 at right
    with move

    voice audio.eduard_v_taiga7
    e "Okay, Mr. 'I’ve turned over a new leaf,' tell us exactly what’s going on here? "

    show taiga confused1 at center
    voice audio.taiga_v_confused3b
    t "W-What? You guys are still going on about that?"

    show eduard talking1 at left
    voice audio.eduard_v_sarcastic1
    e "Well, of course! Now that Keitaro isn’t here, what’s the tea, Christine?!"

    show taiga talking2 at center
    voice audio.taiga_v_question1b
    t "There’s no ‘tea,’ Eduard. I already told you both everything."

    show lee tired1 at right
    voice audio.lee_v_thinking2b
    l "I have to say my curiosity has peaked too. Your explanation to this sudden change of heart wasn’t thoroughly explored before. "

    hide taiga3_camp
    hide taiga talking2
    show taiga_camp at center
    show taiga confused1 at center
    voice audio.taiga2_v_confused1a
    t "A-Aren’t you two supposed to be doing something else right now?"

    show lee talking2 at right
    voice audio.lee_v_disagree4a1
    l "There are no planned activities today as far as I know, so we most definitely have time to hear your story out, Taiga."

    show taiga talking1 at center
    voice audio.taiga2_v_guys2b
    t "G-Give me a break, would you?! You guys are making this more of a big deal than it is."

    show eduard talking2 at left
    voice audio.eduard_v_conjunction1c
    e "Well, it is a big deal, Taiga! It’s about time you share stuff like this with us, you know. We’re your friends, right?"

    show taiga awkward1 at center
    t "...!"

    hide taiga_camp
    hide taiga awkward1
    show taiga3_camp at center
    show taiga talking2 at center
    voice audio.taiga2_v_annoyed1a
    t "You two aren’t gonna stop bugging me about this, are you?"

    show eduard talking4 at left
    voice audio.eduard_v_conjunction1b
    e "Weeelllllllll… That depends if you reeeaaallly reeeally don’t want to…"

    show lee talking3 at right
    voice audio.lee_v_thinking2a
    l "As much as we’re inclined to avoid aggravating you with our meddling, we equally desire to earn your credence with such matters."

    hide taiga3_camp
    hide taiga talking2
    show taiga2_camp at center
    show taiga2 sigh1 at center
    voice audio.taiga_v_sigh1
    t "*sigh*"

    hide taiga2_camp
    hide taiga2 sigh1
    show taiga3_camp at center
    show taiga talking2 at center
    voice audio.taiga_v_agree3a
    t "Okay, fine! "
    $ renpy.pause (1.0, hard=True)

    show taiga shy1 at center
    voice audio.taiga_v_conjunction4a1
    t "…I was wrong, okay? "

    show eduard confused1 at left
    voice audio.eduard_v_confused4c
    e "About what?"

    hide taiga3_camp
    hide taiga shy1
    show taiga2_camp at center
    show taiga2 worry1 at center
    voice audio.taiga2_v_thinking1c
    t "A-About Keitaro… He’s not the villain I made him out to be…"

    show eduard talking2 at left
    voice audio.eduard_v_agree5a
    e "Uh-huh…"

    show lee talking3 at right
    voice audio.lee_v_doubt2
    l "And what exactly made you think that and change your perspective overnight? "

    show taiga2 shy8 at center
    voice audio.taiga2_v_rush1a
    t "Look! It didn’t happen overnight, okay? I-It’s just… A lot has happened over the last few days, and well… "

    show taiga2 shy7 at center
    t "I realized that he’s not been faking it this whole time, and that he really is just interested in being my friend…"

    show taiga2 shy6 at center
    voice audio.taiga2_v_conjunction4c
    t "Meanwhile, I’ve been a jerk and treated everyone, including you two, like crap just because I was insecure… "

    show taiga2 worry1 at center
    show eduard surprised1 at left
    show lee surprised1 at right
    voice audio.taiga2_v_apology1c
    t "So, I wanna say sorry… to both of you…"

    show eduard worry2 at left
    voice audio.eduard_v_taiga2
    e "T-Taiga… Are you serious right now?"

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at center
    show taiga talking1 at center
    voice audio.taiga2_v_agree3e
    t "Y-Yeah… Why would I joke about this?!"
    t "You two have to admit, I wasn't really being a good friend, making you guys fall into my bad habits."

    hide taiga3_camp
    hide taiga talking1
    show taiga2_camp at center
    show taiga2 angry5 at center
    voice audio.taiga2_v_annoyed1c
    t "What's worse is that because of it, we almost became the bullies we got away from last year…"
    t "My attitude was so bad that I ended up arguing with Scoutmaster Yoshi and breaking Keitaro's camera like you guys heard a while ago…"

    hide taiga2_camp
    hide taiga2 angry5
    show taiga3_camp at center
    show taiga worry3 at center
    voice audio.taiga_v_i3
    t "If Keitaro hadn’t talked to me last night, I would have never realized how wrong I was."
    t "So, yeah… I have to make it up somehow…"

    show lee compassion2 at right
    voice audio.lee_v_taiga2
    l "I-It's been so long since we've heard you utter such words, Taiga... This is exactly the knight in shining armor I admired from the start!"

    show eduard compassion4 at left
    voice audio.eduard_v_celebrate10c
    e "More like my prince charming~! We always knew this side of you was still in there, that's why we stuck around~!"

    hide taiga3_camp
    hide taiga talking3
    show taiga2_camp at center
    show taiga2 shy3 at center
    voice audio.taiga2_v_guys2a
    t "C-Come on guys, don’t make this any more awkward than it already is…"

    show eduard_camp at left2
    show eduard compassion2 at left2
    with move

    voice audio.eduard_v_compassion1c
    e "Awww, I’ve missed this Taiga so much!"

    hide taiga2_camp
    hide taiga2 shy3
    show taiga_camp at center
    show taiga surprised1 at center
    voice audio.taiga_v_eduard29
    t "G-Gah! Eduard! Get off of me!!"

    show eduard laugh3 at left2
    voice audio.eduard_v_celebrate6b
    e "No way! I’ve not been able to give you a hug in like, forever!"

    show lee talking1 at right
    voice audio.lee_v_taigaisthebest2
    l "Let me in too!"

    show lee_camp at right2
    show lee normal1 at right2
    with move

    hide taiga_camp
    hide taiga surprised1
    show taiga3_camp_blush1 at center
    show taiga talking1 at center
    voice audio.taiga2_v_guys1b
    t "G-Guys…!"

    show keitaro_camp at p6_6
    show keitaro talking1 at p6_6
    with dissolve

    voice audio.keitaro_v_greeting4a
    k "Hey guys, I’m ba-"

    show keitaro surprised1 at p6_6
    voice audio.keitaro_v_oh3
    k "Oh!"

    show taiga surprised1 at center
    voice audio.taiga2_v_keitaro5a
    t "GAH! This isn’t what it looks like, Keitaro!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}It seems like Eduard and Lee were thrilled to have Taiga being nice to them, even though they couldn’t believe it at first. {/i}"
    k "{i}We spent the rest of the afternoon chatting and eating our snacks… This must have been how it was when they were together last year.{/i}"
    k "{i}Eventually, we all got tired and decided to take a nap till dinnertime.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_day_to_sunset()

    scene bg_cabin_taiga_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show taiga3_sleep at center
    show taiga compassion3 at center
    voice audio.taiga2_v_relief2c
    t "*yawn* That was nice… I can’t believe I slept ‘til sundown…"
    t "It looks like the others are still asleep too… "

    show taiga relief2 at center
    t "It feels so nice to relax like this… I can’t believe I missed out on all the good stuff just 'cause I was stubborn. "
    t "Keitaro’s right, after all, it’s not too late to make things right…"

    show taiga talking3 at center
    voice audio.taiga_v_conjunction3b
    t "If I could convince him, maybe everyone else will listen to me too...!"
    t "But… there’s Yoshinori. After yesterday, I can’t imagine how upset I made him, calling him a terrible scoutmaster like that…"

    hide taiga3_sleep
    hide taiga talking3
    show taiga2_sleep at center
    show taiga2 sigh1 at center
    voice audio.taiga_v_sigh1
    t "*sigh* I don’t usually overthink stuff like this…"

    show taiga2 thinking1 at center
    t "..."
    t "Maybe I should take a walk outside and get some air… That might clear my head a bit."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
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

    show yoshinori_camp at left2
    show yoshinori talking2 at left2
    show aiden_camp at right2
    show aiden normal1 at right2
    voice audio.yoshinori_v_aiden1
    yo "I think that’s the last of the weeds, Aiden! Thanks for helping me pick them!"

    show aiden talking1 at right2
    voice audio.aiden_v_agree2a
    a "Sure thing, Yoshi~ Man, we were only gone for a few days and there were already so many! "
    a "Maybe I need to convince Gramps to invest in some weed killer… Or better yet, a lawnmower!"

    show yoshinori laugh2 at left2
    voice audio.yoshinori_v_laugh1
    yo "Haha, I doubt we have the budget for that. We’re barely keeping this place alive with our current bills."

    show aiden thinking1 at right2
    voice audio.aiden_v_thinking1
    a "Hmmm… that’s true… Maybe I can try and come up with something! You know I can be very handy~ "
    a "And if we need more money, you could just cut my pay!"

    show yoshinori talking5 at left2
    voice audio.yoshinori_v_aiden5
    yo "Aiden, you’re already earning the bare minimum with us… I don’t even know how you’re able to save up for your degree…"

    show aiden laugh2 at right2
    voice audio.aiden_v_laugh2
    a "That’s simple. I don’t!"

    show yoshinori sigh1 at left2
    voice audio.yoshinori_v_sigh1
    yo "*sigh* I should really talk to Sir Goro about your compensation."

    show aiden talking4 at right2
    voice audio.aiden_v_disagree3c
    a "Nah, you don’t have to! You know I’m good as long as I get to work here with you guys! "

    show aiden talking2 at right2
    voice audio.aiden_v_surprised2b
    a "Oh, that reminds me, have you talked with Gramps yet? You know… about the stuff with Taiga?"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_agree2b
    yo "Yeah… This morning, after the meeting. It looks like you and Yuri told him about it."

    show aiden talking5 at right2
    voice audio.aiden_v_oops1b
    a "Whoops~ Sorry, couldn’t help it. After seeing you so down in the dumps, we knew we had to do something."

    show yoshinori talking3 at left2
    voice audio.yoshinori_v_conjunction4a
    yo "Don’t worry, it was the right thing to do. Sir Goro gave me some valuable advice… It helped to remind me why I respect him so much…"

    show aiden talking4 at right2
    voice audio.aiden_v_agree1a
    a "He is our president, after all. He has the most experience here! Well, also because he’s old."

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_aiden4
    yo "A-Aiden…!"

    show aiden confused1 at right2
    voice audio.aiden_v_thinking1
    a "So, what did he say?"

    show yoshinori talking6 at left2
    voice audio.yoshinori_v_conjunction8a
    yo "Ah… He helped me see that I had been handling Taiga the wrong way, and that I need to resolve with him properly."
    yo "I’m still trying to figure out the best way to approach him, though…"

    show aiden annoyed3 at right2
    voice audio.aiden_v_yoshinori9
    a "There you go again, overthinking stuff."
    a "Why don’t you casually approach him and ask for a minute? You’re his scoutmaster, after all."

    show aiden talking5 at right2
    voice audio.aiden_v_rush2
    a "Even better, I say you go to his cabin now and do just that! After all, we just finished up here, and I have to go start cooking dinner anyway~"

    show yoshinori sad1 at left2
    voice audio.yoshinori_v_agree6a
    yo "You’re right, Aiden. The longer I keep waiting, the more it’ll be a burden for everyone…!"
    yo "Taiga deserves to have a great time here at camp, and I’ll do whatever it takes to make sure I don’t get in his way!"

    show aiden talking1 at right2
    voice audio.aiden_v_agree3c
    a "That’s the Yoshi I know~! Lemme know how it goes, alright?"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_gratitude3a
    yo "Sure thing, Aiden! Thank you!"

    hide aiden_camp
    hide aiden talking1
    with dissolve

    show yoshinori_camp at p5_2
    show yoshinori normal1 at p5_2
    with move

    show taiga3_sleep at p5_1
    show taiga awkward4 at p5_1
    with dissolve

    show yoshinori surprised1 at p5_2
    voice audio.yoshinori_v_taiga2
    yo "T-Taiga!"

    show taiga surprised3 at p5_1
    t "...!"

    show taiga surprised2 at p5_1
    voice audio.taiga2_v_surprised2c
    t "A-Ah…"

    show taiga3_sleep at left2
    show taiga awkward1 at left2
    show yoshinori_camp at right2
    show yoshinori confused1 at right2
    with move

    voice audio.yoshinori_v_thinking1
    yo "I was about to go to your cabin to talk to you. Do you have a minute?"

    hide taiga3_sleep
    hide taiga awkward1
    show taiga2_sleep at left2
    show taiga2 talking2 at left2
    voice audio.taiga2_v_agree3d
    t "Y-Yeah… I wanted to talk to you too, actually…"

    show yoshinori surprised2 at right2
    voice audio.yoshinori_v_confused4a
    yo "Y-You do?"
    yo "…Why don’t we go somewhere private then? "

    show taiga2 talking2 at left2
    voice audio.taiga_v_agree2b
    t "S-Sure…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campfence_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music summer_beetle_slow loop

    show taiga2_sleep at left2
    show taiga2 sad1 at left2
    show yoshinori_camp at right2
    show yoshinori thinking1 at right2
    t "..."
    yo "..."

    show taiga2 talking1 at left2
    show yoshinori talking2 at right2
    voice audio.yoshinori_v_request1
    voice audio.taiga_v_i1
    tyo "L-Listen, I-"

    show taiga2 worry3 at left2
    show yoshinori surprised2 at right2
    tyo "...!"

    show taiga2 sad2 at left2
    voice audio.taiga2_v_agree1c
    t "Y-You can go first if you want…"

    show yoshinori talking5 at right2
    voice audio.yoshinori_v_disagree2
    yo "N-No, go ahead! It’s alright! "

    show taiga2 worry1 at left2
    voice audio.taiga2_v_apology1a
    t "A-Alright… W-Well… I’m sorry for what I did back at the falls… I was wrong."
    t "You had every right to be mad at me, especially for breaking the rules… And I shouldn’t have disrespected you in front of Keitaro and Hunter like that either…"

    show taiga2 sad3 at left2
    voice audio.taiga2_v_conjunction3a
    t "I know you were only trying to help me… And I just kept pushing you away…"

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_taiga3
    yo "O-Oh… I didn’t expect this, Taiga… "
    yo "I… I was kind of going to say the same thing…"

    show yoshinori shy3 at right2
    voice audio.yoshinori_v_conjunction8d
    yo "I want you to know that it’s not all your fault… I’m also to blame for persistently pushing you to your limit…"
    yo "As your scoutmaster, I should’ve been more aware of how my scouts are feeling and how to help them get through difficult times…"

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_conjunction6a
    yo "Unfortunately, I let myself get carried away, and tried to force you and Keitaro to get along, while being too blind to see that you were both learning to work together on your own…"
    yo "I know that I should have trusted you more, Taiga, and instead I let you down again."

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_conjunction3a
    yo "Most importantly, I never should’ve brought up something from the past, when I knew you were trying to move on from it."
    yo "I’m not asking you to forgive me, but I just wanted you to know that I regret my actions and am ready to give you the space you need. "

    show yoshinori compassion1 at right2
    voice audio.yoshinori_v_compassion1a
    yo "…I will also be here to support you along the way, not only as your scoutmaster, but also as your friend…"

    show taiga2 sad1 at left2
    t "..."

    show taiga2 sad2 at left2
    voice audio.taiga_v_apology2b
    t "I’m the one who should be saying sorry for being so stubborn… You gave me a second chance to be back here, and I’ve been wasting it since camp started…"
    t "I shouldn’t have let what happened last year consume me…"

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_taiga3
    yo "Taiga…"
    yo "I need to know if you still feel the same as you did when you asked me back then…"

    show yoshinori confused2 at right2
    voice audio.yoshinori_v_thinking1
    yo "Do you still want to be here at Camp Buddy? "

    hide taiga2_sleep
    hide taiga2 sad2
    show taiga3_sleep at left2
    show taiga talking1 at left2
    voice audio.taiga2_v_agree4a
    t "I-I still do…!"
    t "I-It’s just, when I met Keitaro, I let my bitterness and jealousy take over…"

    show taiga sigh2 at left2
    voice audio.taiga_v_sigh1
    t "I saw him making all these friends and getting praised by the scoutmasters, and I convinced myself that he was just some jerk out to take what I came back here for."
    t "It turns out that it was me who was just trying for attention, while Keitaro was the one who just wanted to be friends…"

    hide taiga3_sleep
    hide taiga sigh2
    show taiga2_sleep at left2
    show taiga2 talking2 at left2
    voice audio.taiga2_v_conjunction1c
    t "After being with him, I realized that’s what I wanted all along—just to be friends with everyone, and for them to accept me for who I am…"
    t "But with how I’ve acted so far with everyone, I don’t know if that’s still possible."

    show yoshinori angry6 at right2
    voice audio.yoshinori_v_agree2b
    yo "You know it is, Taiga…! We both know how Keitaro never gave up on you, and that goes for the rest of us, too…!"
    yo "You won’t be alone at Camp Buddy, and I’ll make sure that you can finally feel like you belong here! "

    show taiga2 shy3 at left2
    voice audio.taiga_v_gratitude2a
    t "T-Thank you, but… that’s not your responsibility anymore… I have to do my part too."
    t "I’m really grateful for everything you’ve done for me, but I have to convince everyone else here that I’ve changed for the better too."

    show taiga2 compassion2 at left2
    voice audio.taiga_v_conjunction4a2
    t "Just knowing that you forgave me and are still looking out for me already means a lot."

    show yoshinori compassion3 at right2
    voice audio.yoshinori_v_taiga4
    yo "Taiga…"
    yo "You don’t know how proud I am to be hearing all of this from you…"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_relief2
    yo "I’m so glad you’re back here this term. "

    show taiga2 compassion4 at left2
    voice audio.taiga_v_gratitude2a
    t "Thank you again… Scoutmaster Yoshi… for everything."

    show yoshinori laugh2 at right2
    voice audio.yoshinori_v_laugh1
    yo "Hahaha… You’re very welcome, Taiga. It’s my pleasure to guide you and learn from you."

    show yoshinori grin1 at right2
    yo "Now come on, let’s get you back to your friends. It’s getting late, and I’m sure they’re wondering where you are!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ time_transition_sunset_to_night()
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_taiga_night lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music time_to_get_some_rest loop

    show keitaro_sleep at left2
    show keitaro talking1 at left2
    show taiga3_sleep at right2
    show taiga normal1 at right2
    voice audio.keitaro_v_taiga1
    k "Oh, there you are, Taiga! I just woke up and saw you were gone… I was about to come look for you."

    show taiga talking3 at right2
    voice audio.taiga_v_apology2b
    t "Sorry, you were still sleeping, and I didn’t want to wake you."

    show keitaro smile1 at left2
    voice audio.keitaro_v_compassion9
    k "It’s alright! Where did you go anyway?"

    hide taiga3_sleep
    hide taiga talking3
    show taiga2_sleep at right2
    show taiga2 talking2 at right2
    voice audio.taiga_v_conjunction2a
    t "W-Well… I actually went to go and talk to Scoutmaster Yoshi…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh! H-How did it go?"

    show taiga2 compassion2 at right2
    voice audio.taiga2_v_compassion2c
    t "It… went well, actually. He was on his way to talk to me too when I ran into him."
    t "I apologized for everything I’ve said and done, and he did the same… We both talked about why I’m back here…"

    hide taiga2_sleep
    hide taiga2 compassion2
    show taiga3_sleep at right2
    show taiga talking5 at right2
    voice audio.taiga2_v_conjunction1a
    t "I’m really glad to know he didn’t give up on me either. "

    show keitaro amazed1 at left2
    voice audio.keitaro_v_impressed1
    k "That’s great! See, you really are making up with everyone! First Eduard and Lee, and then Scoutmaster Yoshi!"

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "I’m sure my friends will feel the same way too!"

    hide taiga3_sleep
    hide taiga talking5
    show taiga2_sleep at right2
    show taiga2 talking6 at right2
    voice audio.taiga_v_gratitude2a
    t "Thanks, Keitaro. I hope so."

    show keitaro talking1 at left2
    voice audio.keitaro_v_conjunction1b
    k "Anyway, I’m a little bit sticky from the nap and was about to take a bath. Want to join me?"

    show taiga2 talking5 at right2
    voice audio.taiga2_v_agree1b
    t "Sure, that sounds nice."

    show keitaro smile1 at left2
    voice audio.keitaro_v_rush1
    k "Alright! Let’s go! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I’m so glad that Taiga went and made up with Scoutmaster Yoshi. I knew the two of them would be able to come to an understanding together…{/i}"
    k "{i}He and I are finally friends too… With how well things are going so far... I just know it can only get better!{/i}"

    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day19_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
