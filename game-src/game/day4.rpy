label day4:
    $ day = timeline_day04
    $ day_num = "Day 4"
    $ time = timeline_timeday
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    scene cg sleep1 with fade
    play bgsound birds loop
    voice audio.keitaro_v_mnn1a
    k "Hnn..."

    show cg sleep2 with Dissolve(0.25)
    voice audio.keitaro_v_surprised9
    k "Eh...?"

    show cg sleep3 with Dissolve(0.25)
    voice audio.keitaro_v_question7
    k "W-What?"

    show cg sleep4 with Dissolve(0.25)
    voice audio.keitaro_v_panic2
    k "W-Wahhh!!"

    show cg sleep5 with Dissolve(0.25)
    voice audio.keitaro_v_yoichi8
    k "Y-Yoichi..."

    voice audio.yoichi_v_sleeptalk1
    yi "Hnrrmm… S-Stupid Keitaro…"

    show cg sleep6 with Dissolve(0.25)
    voice audio.keitaro_v_sigh5
    k "E-Everyone’s still fast asleep…"

    show cg sleep7 with Dissolve(0.25)
    voice audio.keitaro_v_grr1
    k "Nnn! I can’t get up!"

    show cg sleep8 with Dissolve(0.25)
    voice audio.keitaro_v_thinking3
    k "Umm… Is anyone awake yet?"

    show cg sleep9 with Dissolve(0.25)
    voice audio.hiro_v_keitaro11
    hi "You go away… K-Keitaro’s mine…"

    show cg sleep10 with Dissolve(0.25)
    voice audio.keitaro_v_aww1
    k "Aww… Hiro is still dreaming."

    show cg sleep11 with Dissolve(0.25)
    k "While Natsumi’s peacefully sleeping over there…"

    show cg sleep12 with Dissolve(0.25)
    k "A-And Hunter is suddenly clinging onto me…"

    show cg sleep13 with Dissolve(0.25)
    voice audio.keitaro_v_suspicious1
    k "How did their sleeping positions end up like this?"

    show cg sleep14 with Dissolve(0.25)
    voice audio.keitaro_v_mnn1b
    k "Hnnn..! I… I can’t move!"

    show cg sleep15 with Dissolve(0.25)
    voice audio.keitaro_v_aww2
    k "*sob*"

    play sound doublewhistle
    show cg sleep16 with Dissolve(0.25)
    k "...!"

    scene bg_tent_day with fade
    play music outdoors loop
    show yoshinori_camp at center
    show yoshinori normal1 at center
    voice audio.yoshinori_v_greeting1
    yo "Scouts! It’s time to wake up!"

    show yoshinori_camp at left
    show yoshinori normal1 at left
    with move

    show keitaro_sleep at right
    show keitaro sigh1 at right
    with dissolve

    hide yoshinori_camp
    hide yoshinori normal1
    show yoshinori2_camp at left
    show yoshinori2 talking2 at left
    voice audio.yoshinori_v_rush2
    yo "I want you all to be ready in fifteen minutes!"
    yo "I’ll be waiting for everyone outside. So get moving!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    with dissolve

    show keitaro worry1 at right
    voice audio.keitaro_v_hiro4
    k "H-Hiro! Wake up!"

    show hiro2_sleep at left
    show hiro2 tired2 at left
    with dissolve

    voice audio.hiro_v_angry1
    hi "Hnggg…"
    hi "Mann... What’s with all the noise?"

    show natsumi_sleep at center
    show natsumi normal1 at center
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Scoutmaster Yoshi said it’s time to get up."

    show hiro2 tired1 at left
    voice audio.hiro_v_sad2
    hi "But it’s still so early… five more minutes please…"
    hi "It’s so comfortable here."

    show natsumi angry5 at center
    voice audio.natsumi_v_rush1
    n "Come on now, a scout always wakes up early!"

    voice audio.hiro_v_thatsucks1
    hi "Hnnnn… Fineeeee…"

    show hiro2 hungry1 at left
    voice audio.hiro_v_hungry1
    hi "I’m kinda hungry anyway."

    show hiro2_sleep at p4_1
    show hiro2 hungry1 at p4_1
    show natsumi_sleep at p4_2
    show natsumi angry5 at p4_2
    show keitaro_sleep at p4_3
    show keitaro worry1 at p4_3
    with move

    show hunter2_sleep at p4_4
    show hunter2 tired2 at p4_4
    with dissolve

    voice audio.hunter_v_sigh2
    hu "*yawn*"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_hunter1
    n "Good morning, Hunter!"

    show hunter2 tired1 at p4_4
    hu "..."

    hide keitaro_sleep
    hide keitaro worry1
    show keitaro2_sleep at p4_3
    show keitaro2 compassion1 at p4_3
    voice audio.keitaro_v_unsure2
    k "I think he’s only half-awake."

    show hiro2 awkward3 at p4_1
    voice audio.hiro_v_hungry1
    hi "I’ll go look for food outside."
    hi "Wanna come with me, Hunter?"

    voice audio.hunter_v_sigh4
    hu "S-Sure…"

    hide hiro2_sleep
    hide hiro2 awkward3
    hide hunter2_sleep
    hide hunter2 tired1
    with dissolve

    show keitaro2_sleep at right2
    show keitaro2 confused2 at right2
    show natsumi_sleep at left2
    show natsumi talking1 at left2
    with move

    voice audio.keitaro_v_thinking1
    k "How about Yoichi?"

    show natsumi surprised2 at left2
    voice audio.natsumi_v_surprised1
    n "Oh, right!"

    show natsumi talking2 at left2
    voice audio.natsumi_v_yoichi3
    n "Yoichi! It’s time to wake up!"

    voice audio.yoichi_v_grr3
    yi "...Grr!"

    show natsumi angry5 at left2
    voice audio.natsumi_v_rage2
    n "If you don’t get up, I’m going to call the scoutmasters!"

    voice audio.yoichi_v_denial5
    yi "Stop bugging me! I’m trying to get some sleep!"

    show natsumi angry2 at left2
    voice audio.natsumi_v_yoichi7
    n "Yoichi!!"

    hide natsumi_sleep
    hide natsumi angry2
    show natsumi2_sleep at left2
    show natsumi2 tired2 at left2
    voice audio.natsumi_v_sigh1
    n "Man… It's so hard to wake you up..."

    show natsumi2 sad2 at left2
    voice audio.natsumi_v_request3
    n "Keitaro, could you give me a hand?"

    show keitaro2 confused1 at right2
    voice audio.keitaro_v_okay1
    k "Uh… okay."

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at right2
    show keitaro confused2 at right2
    voice audio.keitaro_v_yoichi5
    k "Uhh… Yoichi…?"

    show natsumi2_sleep at left
    show natsumi2 surprised1 at left
    show keitaro_sleep at center
    show keitaro confused2 at center
    with move

    show yoichi_sleep at right
    show yoichi tired1 at right
    with dissolve

    voice audio.yoichi_v_annoyed1
    yi "Alright! Fine! I’m up!"

    show yoichi tired3 at right
    voice audio.yoichi_v_ignored1
    yi "Geez, you two really know how to ruin a morning."

    hide yoichi_sleep
    hide yoichi tired3
    with dissolve

    show natsumi2_sleep at left2
    show natsumi2 surprised3 at left2
    show keitaro_sleep at right2
    show keitaro confused2 at right2
    with move

    voice audio.natsumi_v_impressed2
    n "Wow. That was fast!"

    show natsumi2 talking2 at left2
    n "I think that’s the shortest time it's ever taken to get him up."

    show natsumi2 laugh3 at left2
    voice audio.natsumi_v_laugh2
    n "Maybe you should be in charge of waking him up next time. Haha!"

    show natsumi2 talking1 at left2
    voice audio.natsumi_v_rush3
    n "We should be heading out now, though. Scoutmaster Yoshi woke us up earlier than usual… I wonder if everything is alright."

    show keitaro talking2 at right2
    voice audio.keitaro_v_agree2
    k "Ahh, right!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (2.0, hard=True)
    scene bg_fields_day_tent_campfire with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound crowd loop

    show natsumi2_sleep at p5_1
    show natsumi2 confused3 at p5_1
    show keitaro_sleep at p5_2
    show keitaro confused2 at p5_2
    show hunter_sleep at p5_3
    show hunter talking2 at p5_3
    show hiro2_sleep at p5_4
    show hiro2 worry1 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 tired1 at p5_5
    voice audio.hiro_v_hey1
    hi "Hey, Natsumi! Why is everyone preparing to leave already?"
    voice audio.hunter_v_doubt1
    hu "It seems that everyone else has packed their things sooner…"
    voice audio.natsumi_v_worry1c
    n "Huh? What’s going on? If I remember our schedule correctly, we should have another activity this morning."
    play music foolish_trio loop

    show natsumi2_sleep at p8_1
    show natsumi2 confused3 at p8_1
    show keitaro_sleep at p8_2
    show keitaro sad1 at p8_2
    show hunter_sleep at p8_3
    show hunter worry2 at p8_3
    show hiro2_sleep at p8_4
    show hiro2 worry1 at p8_4
    show yoichi2_sleep at p8_5
    show yoichi2 tired1 at p8_5
    with move

    show lee_camp at p8_6
    show lee normal1 at p8_6
    show eduard_camp at p8_8
    show eduard normal1 at p8_8
    show taiga_camp at p8_7
    show taiga talking4 at p8_7
    with dissolve

    voice audio.taiga_v_insult1c
    t "Hah! These fools don’t even know what’s going on!"
    t "That’s what you get for waking up so late!"

    show eduard confident2 at p8_8
    voice audio.eduard_v_response1
    e "Look at them, and their bed hair. Eww!"

    show lee confident1 at p8_6
    voice audio.lee_v_scheming1
    l "A pity. We’ve awakened from our slumber way before any of you!"

    show eduard relief1 at p8_8
    voice audio.eduard_v_boastful1
    e "Not to mention we’re already dressed up! Look how prim and proper we are!"

    show lee confident2 at p8_6
    voice audio.lee_v_celebrate1
    l "They’re obviously not nearly as punctual as us, Taiga."

    show taiga playful2 at p8_7
    voice audio.taiga_v_unimpressed1a
    t "Even you, Natsumi? What’s going on with you? I thought you were the best scout around!"

    show natsumi2 sad6 at p8_1
    voice audio.natsumi_v_disagree1
    n "N-No... That’s not…"

    show lee talking3 at p8_6
    voice audio.lee_v_insult2a
    l "Keitaro’s incompetence is certainly contagious!"

    hide hiro2_sleep
    hide hiro2 worry1
    show hiro_sleep at p8_4
    show hiro angry5 at p8_4
    voice audio.hiro_v_hey2
    hi "Hey! Who said you could talk to Keitaro like that?"
    hi "Wolfboy, say something!"

    show hiro panic1 at p8_4
    voice audio.yoichi_v_snore1
    yi "Zzz..."

    hide taiga_camp
    hide taiga playful2
    show taiga2_camp at p8_7
    show taiga2 laugh2 at p8_7
    show hiro angry3 at p8_4
    voice audio.taiga_v_laugh3a
    t "Hahaha! You people are hopeless!"

    hide taiga2_camp
    hide taiga2 laugh2
    show taiga_camp at p8_7
    show taiga confused3 at p8_7
    t "If I were you, I’d be rushing to pack up, unless you wanna be the only ones left behind!"

    show natsumi2 shy2 at p8_1
    voice audio.natsumi_v_confused2b
    n "I don’t understand… If our schedule was correct we should only be leaving three hours from now…"
    n "Did one of the scoutmasters change the schedule?"

    show taiga confident1 at p8_7
    voice audio.taiga_v_celebrate1a
    t "We’re always one step ahead of everyone here! Don’t forget that!"

    show lee talking1 at p8_6
    voice audio.lee_v_taigaisthebest1
    l "Thanks to Taiga, we acquired some reliable information last night!"

    show eduard laugh4 at p8_8
    voice audio.eduard_v_itmustbesad2
    e "Good luck on our walk back to Camp Buddy in your pajamas!"

    show taiga playful1 at p8_7
    voice audio.taiga_v_goodbye1a
    t "Hear it from the scoutmaster yourselves, losers!"

    show taiga normal1 at p8_7
    voice audio.taiga_v_edlee1
    t "Come on, Eduard, Lee."

    hide eduard_camp
    hide lee_camp
    hide taiga_camp
    hide taiga normal1
    hide eduard laugh4
    hide lee talking1
    with dissolve

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    show natsumi2_sleep at p5_1
    show natsumi2 shy2 at p5_1
    show keitaro_sleep at p5_2
    show keitaro sad1 at p5_2
    show hunter_sleep at p5_3
    show hunter worry2 at p5_3
    show hiro_sleep at p5_4
    show hiro angry3 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 tired1 at p5_5
    with move

    voice audio.hiro_v_angry2
    hi "Grr!! I really hate those three! " with vpunch

    play music warm_touch loop
    hi "I swear I’m this close to beating them up!"

    hide keitaro_sleep
    hide keitaro sad1
    show keitaro2_sleep at p5_2
    show keitaro2 worry1 at p5_2
    voice audio.keitaro_v_hiro5
    k "H-Hiro..!"

    voice audio.natsumi_v_worry2b
    n "We shouldn’t involve ourselves in a fight."

    show hiro pout1 at p5_4
    voice audio.hiro_v_natsumi1
    hi "You’re big enough, Natsumi. Plus, we outnumber them! I’m sure we could totally kick their butts!"

    voice audio.natsumi_v_sad2
    n "Violence never solves anything."
    n "Would you fight them, and, in the process, stoop down to their level as well?"

    show hiro angry1 at p5_4
    voice audio.hiro_v_rush4
    hi "Hey, Wolfboy! Would you get up already?! We can’t let them get away with this!"

    voice audio.yoichi_v_snore2
    yi "Zzzz..."

    hide hiro_sleep
    hide hiro angry1
    show hiro2_sleep at p5_4
    show hiro2 sigh1 at p5_4
    voice audio.hiro_v_sigh1
    hi "*sigh*"

    show keitaro2 compassion1 at p5_2
    voice audio.keitaro_v_compassion11
    k "It’s alright, Hiro. Let’s not waste our time on getting angry at them…"

    show hiro2 sigh3 at p5_4
    voice audio.hiro_v_sad2
    hi "You know I can’t say no to you, Keitaro."

    show hiro2 awkward3 at p5_4
    voice audio.hiro_v_apology2
    hi "Fine, I’ll let this one slide…"

    show keitaro2 confused2 at p5_2
    voice audio.keitaro_v_but1
    k "But are we really heading back to camp already?"
    k "I really thought we’d spend a lot more time outdoors."

    show natsumi2 thinking1 at p5_1
    voice audio.natsumi_v_doubt3
    n "I’m not entirely sure. I guess we can ask the scoutmaster once he’s in a position to say."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_fields_day_tent_campfire with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    show yoshinori_camp at center
    show yoshinori talking2 at center
    voice audio.yoshinori_v_greeting1
    yo "Attention, everyone! There has been a change in plans."

    show yoshinori talking6 at center
    voice audio.yoshinori_v_request1
    yo "Our trailblazing and scouting activities have been cancelled for today."

    show yoshinori talking2 at center
    yo "For those who have not changed into their trekking gear and packed up their things, please do so immediately."

    voice audio.yoshinori_v_goodbye1
    yo "We will be heading back to Camp Buddy, shortly."

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at center
    show yoshinori2 talking6 at center
    yo "I’m sorry everyone, but this is an urgent matter. I hope you all understand."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide yoshinori2_camp
    hide yoshinori2 talking6
    with dissolve

    show natsumi2_sleep at p5_1
    show natsumi2 sad1 at p5_1
    show keitaro2_sleep at p5_2
    show keitaro2 shy1 at p5_2
    show hunter2_sleep at p5_3
    show hunter2 normal1 at p5_3
    show hiro2_sleep at p5_4
    show hiro2 sad1 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 tired1 at p5_5
    with dissolve

    voice audio.hunter_v_isee1
    hu "So, it was true. We are going back to the camp."

    voice audio.natsumi_v_confused1a
    n "This is quite strange. They don’t usually cancel big activities like this unless there’s bad weather."

    show natsumi2 sigh1 at p5_1
    voice audio.natsumi_v_sigh2
    n "But, I guess orders are orders…"

    show hunter2 thinking1 at p5_3
    voice audio.hunter_v_thinking3
    hu "It puzzles me why Taiga and the others knew about it before you, Natsumi."

    hide hiro2_sleep
    hide hiro2 sad1
    show hiro_sleep at p5_4
    show hiro confused1 at p5_4
    voice audio.hiro_v_thinking1
    hi "Yeah! You are like Scoutmaster Yoshi’s right-hand guy."

    show natsumi2 worry3 at p5_1
    voice audio.natsumi_v_scared1
    n "I really don’t know… I’m sorry… "

    hide keitaro2_sleep
    hide keitaro2 shy1
    show keitaro_sleep at p5_2
    show keitaro sigh1 at p5_2
    voice audio.keitaro_v_sigh5
    k "I guess that doesn’t matter for now."

    show keitaro talking2 at p5_2
    k "Let’s get changed so we can catch up with everyone."

    hide natsumi2_sleep
    hide natsumi2 worry3
    show natsumi_sleep at p5_1
    show natsumi compassion1 at p5_1
    voice audio.natsumi_v_agree3a
    n "R-Right! We don’t want to get left behind!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    k "{i}After we got dressed, we marched our way back to the camp.{/i}"
    k "{i}As we were marching back, I couldn’t help but notice the troubled look on Scoutmaster Yoshi's face.{/i}"
    k "{i}Was there something serious going on?{/i}"
    k "{i}Well… maybe I shouldn’t stick my nose in it too much. {/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show natsumi_camp at left
    show natsumi normal1 at left
    show keitaro_camp_camera at center
    show keitaro normal1 at center
    show hiro2_camp at right
    show hiro2 relief1 at right
    voice audio.hiro_v_sigh1
    hi "Ah! It’s kinda nice to be back."

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at center
    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sad1
    k "I really wanted to explore more, though."

    show natsumi compassion1 at left
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, Keitaro. I’m sure we’ll have another activity to make up for it soon."

    hide hiro2_camp
    hide hiro2 relief1
    show hiro_camp at right
    show hiro grin2 at right
    voice audio.hiro_v_laugh2
    hi "Look at the bright side! The mess hall is just over there! We can eat as much as we want!"

    show hiro hungry1 at right
    voice audio.hiro_v_hungry2
    hi "You won’t believe how hungry I am from all that walking! "

    show keitaro2 confused2 at center
    voice audio.keitaro_v_surprised6
    k "H-Hold on… Who’s that?"

    hide natsumi_camp
    hide natsumi compassion1
    hide keitaro2_camp_camera
    hide keitaro2 confused2
    hide hiro_camp
    hide hiro hungry1
    with dissolve

    show goro2_casual at center
    show goro2 normal1 at center
    with dissolve

    voice audio.goro_v_rush1b
    mys_goro "Where have you all been?"

    show yoshinori_camp at left
    show yoshinori surprised3 at left
    show yuri_camp_cap at right
    show yuri surprised1 at right
    with dissolve

    voice audio.yoshinori_v_goro2
    yo "Sir Goro, I-I… You’re here already!"

    hide goro2_casual
    hide goro2 normal1
    show goro_casual at center
    show goro angry1 at center
    voice audio.goro_v_thinking1b
    g "I knew it. You left camp grounds again without my permission."


    g "What kind of a scoutmaster are you?"

    hide yoshinori_camp
    hide yoshinori surprised3
    show yoshinori2_camp at left
    show yoshinori2 sad2 at left
    voice audio.yoshinori_v_goro7
    yo "S-Sir Goro, I can explain!"

    show goro angry9 at center
    voice audio.goro_v_insult3a
    g "Haven’t you learned your lesson already?"

    show yuri worry2 at right
    voice audio.yuri_v_goro1b
    yu "Dad. Please. Not in front of the campers."

    show goro angry2 at center
    voice audio.goro_v_rush2a
    g "In my office. Now, Yoshinori!"

    show yoshinori2 worry1 at left
    voice audio.yoshinori_v_isee1
    yo "R-Right…"

    hide goro_casual
    hide goro angry2
    hide yoshinori2_camp
    hide yoshinori2 worry1
    with dissolve

    show yuri_camp_cap at center
    show yuri surprised2 at center
    with move

    voice audio.yuri_v_goodbye2a
    yu "Ah, everyone! Please return to your cabins and get some rest!"

    show yuri worry4 at center
    yu "You must be tired from all that walking!"

    show yuri surprised2 at center
    voice audio.yuri_v_goodbye1
    yu "You may all have the rest of the day to yourselves! So try and make it a productive one, okay?"

    hide yuri_camp_cap
    hide yuri surprised2
    with dissolve

    show natsumi_camp at center
    show natsumi talking2 at center
    with dissolve

    voice audio.natsumi_v_agree5a
    n "Alright! Everyone heard that, right?"

    voice audio.natsumi_v_rush1
    n "Let’s move! Let’s move!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade


    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    show natsumi2_camp at p4_1
    show natsumi2 sad3 at p4_1
    show keitaro2_camp_camera at p4_2
    show keitaro2 worry1 at p4_2
    show hunter2_camp at p4_3
    show hunter2 sad1 at p4_3
    show hiro2_camp at p4_4
    show hiro2 sad1 at p4_4
    voice audio.keitaro_v_thinking1
    k "Is everything alright, Natsumi?"

    show hiro2 worry1 at p4_4
    voice audio.hiro_v_worry1
    hi "Yeah… What was with that scary old guy?"

    show hunter2 confused1 at p4_3
    voice audio.hunter_v_doubt2
    hu "Who is that man, Natsumi?"

    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_conjunction2
    n "That is Mr. Goro Nomoru. He’s Scoutmaster Yuri’s father as well as the founder of Camp Buddy."

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    show keitaro_camp_camera at p4_2
    show keitaro surprised1 at p4_2
    voice audio.keitaro_v_surprised11
    k "Oh! He’s the guy who started Camp Buddy?"

    show hiro2 worry1 at p4_4
    voice audio.hiro_v_conjunction2a
    hi "He doesn’t give me the same friendly vibes as Ms. Yuri, though. He seems really scary!"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p4_1
    show natsumi talking1 at p4_1
    voice audio.natsumi_v_conjunction3a
    n "He comes here occasionally to check on things… And of course to visit his daughter too."

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at p4_2
    show keitaro2 confused2 at p4_2
    voice audio.keitaro_v_isee1
    k "Oh… I see. Why was he scolding Scoutmaster Yoshi then?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_1
    show natsumi2 worry2 at p4_1
    voice audio.natsumi_v_apology2
    n "I’m sorry, Keitaro… But that is beyond my knowledge."
    n "What I do know is that Sir Goro doesn’t have the best impression of Scoutmaster Yoshi."

    show natsumi2 sigh1 at p4_1
    voice audio.natsumi_v_sigh1
    n "I suppose you could say Sir Goro doesn’t like how Scoutmaster Yoshi runs this place."

    show keitaro2 worry1 at p4_2
    voice audio.keitaro_v_but2
    k "I don’t get it… Scoutmaster Yoshi is such a nice person."
    k "And I don’t think he did anything wrong…"

    show hunter2 compassion1 at p4_3
    voice audio.hunter_v_scared1
    hu "Are we going to be in trouble too? Is there something we should do?"

    show natsumi2 worry2 at p4_1
    voice audio.natsumi_v_disagree3a
    n "No, Hunter. This is a private matter for the scoutmasters."

    show natsumi_sweat2 at p4_1
    show natsumi2 compassion5 at p4_1
    voice audio.natsumi_v_dontworry1
    n "None of you have to worry about this."
    $ shuffle_menu()
    $ working = False
    menu:
        n "None of you have to worry about this.{fast}"
        "Yeah, let’s not make such a big deal of it.":
            $ score_yoichi +=1
            $ working = True
            show keitaro2 compassion1 at p4_2
            show natsumi2 worry2 at p4_1
            voice audio.keitaro_v_unsure1
            k "I guess it’s not our problem to worry about."

            hide keitaro2_camp_camera
            hide keitaro2 compassion1
            hide keitaro_sweat2
            show keitaro_camp_camera at p4_2
            show keitaro smile1 at p4_2
            voice audio.keitaro_v_compassion9
            k "Let’s not make such a big deal of it!"
        "I hope everything's alright.":
            $ score_natsumi += 1
            $ working = True
            show keitaro2 sigh1 at p4_2
            show natsumi2 worry2 at p4_1
            voice audio.keitaro_v_sigh2
            k "I just hope everything will be alright…"
        "Seems like you're hiding something from us.":
            $ score_hiro += 1
            $ working = True
            show keitaro2 confused1 at p4_2
            show natsumi2 worry2 at p4_1
            voice audio.keitaro_v_thinking1
            k "Is there something we should know about?"

            show hiro2 angry1 at p4_4
            voice audio.hiro_v_agree1
            hi "Yeah! I really feel like there’s something you’re not telling us, Natsumi!"

            show natsumi2 sad6 at p4_1
            hide natsumi_sweat2
            voice audio.natsumi_v_denial1
            n "O-Of course not… I’m just as clueless as you guys…"
        "Are you sure? It seems kinda serious…":
            $ score_hunter +=1
            $ working = True
            show keitaro2 confused1 at p4_2
            show natsumi2 worry2 at p4_1
            voice audio.keitaro_v_unsure4a
            k "Are you sure? It seems kinda serious…"

            show hunter2 sad2 at p4_3
            voice audio.hunter_v_sad3
            hu "I feel the same way… like something is slowly going wrong…"
    hide keitaro_camp_camera
    hide keitaro smile1
    show keitaro2_camp_camera at p4_2
    show keitaro2 confused1 at p4_2
    show natsumi2 compassion5 at p4_1
    show natsumi_sweat2 at p4_1
    voice audio.natsumi_v_worry2b
    n "I’m sure it’s nothing, guys. Let’s just focus on what we should do today."

    show hiro2 serious1 at p4_4
    voice audio.hiro_v_suspicious1
    hi "Wait a minute… It’s weirdly quiet today."

    show hiro2 confused1 at p4_4
    hi "Where the hell is Wolfboy?"

    show hunter2 normal2 at p4_3
    voice audio.hunter_v_doubt3
    hu "H-He’s asleep over there…"

    show yoichi_sleep at center
    show yoichi sleep1 at center
    with dissolve

    voice audio.yoichi_v_snore1
    yi "Zzzz…zzzZZ…"

    hide yoichi_sleep
    hide yoichi sleep1
    with dissolve

    show natsumi2 confused1 at p4_1
    hide natsumi_sweat2
    voice audio.natsumi_v_question1
    n "Hmm? Since when did he get changed?"

    voice audio.hiro_v_conjunction2
    hi "All this talk is making me hungry."
    hi "We’re allowed to go to the mess hall. Right, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at p4_1
    show natsumi normal1 at p4_1
    voice audio.natsumi_v_agree4a
    n "Yeah. It’s open most of the time."
    n "I’m sure Sir Aiden’s already prepared something delicious for you there."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_4
    show hiro talking2 at p4_4
    voice audio.hiro_v_hey2
    hi "Hey, let’s go eat for real! You guys coming?"

    show hunter2 shy2 at p4_3
    voice audio.hunter_v_pain2
    hu "I’ll pass… My legs are too tired... I’ll just stay here and rest."

    hide hunter2_camp
    hide hunter2 shy2
    with dissolve

    show natsumi_camp at left
    show natsumi normal1 at left
    show keitaro2_camp_camera at center
    show keitaro2 confused1 at center
    show hiro_camp at right
    show hiro talking2 at right
    with move

    voice audio.hiro_v_natsumi1
    hi "How about you, Natsumi?"

    show natsumi shy2 at left
    voice audio.natsumi_v_surprised1
    n "Oh! I’m sorry, but I have some chores to finish first!"

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at right
    show hiro2 worry1 at right
    voice audio.hiro_v_panic2
    hi "What?! But it’s our free day."

    show keitaro2 compassion1 at center
    voice audio.keitaro_v_worry3a
    k "Yeah, Natsumi. You should relax for now!"

    show natsumi confused2 at left
    voice audio.natsumi_v_but1
    n "Scoutmaster Yuri told us to try and be productive, remember?"

    show natsumi relief1 at left
    voice audio.natsumi_v_dontworry1
    n "Don’t worry; I’ll relax as soon as my chores are all finished."

    show hiro2 annoyed2 at right
    voice audio.hiro_v_nah2
    hi "Oh well, suit yourselves. Me and Keitaro are going ahead!"

    hide keitaro2_camp_camera
    hide keitaro2 compassion1
    show keitaro_camp_camera at center
    show keitaro surprised3 at center
    voice audio.keitaro_v_hiro4
    k "W-Wait, Hiro..!"

    hide hiro2_camp
    hide hiro2 annoyed2
    hide keitaro_camp_camera
    hide keitaro surprised3
    with moveoutright

    show natsumi_camp at center
    show natsumi sigh1 at center
    with move

    voice audio.natsumi_v_relief2
    n "Phew… That was a close one…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ time = timeline_timeday
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    show hiro_camp at right2
    show hiro craving2 at right2
    show keitaro_camp_camera at left2
    show keitaro compassion1 at left2
    voice audio.hiro_v_mmm4
    hi "Mmm~! I can smell the mess hall from here!"

    show hiro cheer1 at right2
    voice audio.hiro_v_laugh1
    hi "Last one there is a rotten egg! Hahaha!"

    hide hiro_camp
    hide hiro cheer1
    with moveoutright

    show keitaro_camp_camera at center
    show keitaro surprised3 at center
    with move

    voice audio.keitaro_v_wait3
    k "H-Hey, Hiro! Wait up!"

    hide keitaro_camp_camera
    hide keitaro surprised3
    show keitaro2_camp_camera at center
    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh5
    k "Ah... Even after all that hiking, he’s energetic as-"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    voice audio.goro_vs10_line1
    mys_goro "How many times do I have to tell you- you're just wasting your time!" with vpunch

    play music where_am_i loop

    show keitaro2 confused2 at center
    voice audio.keitaro_vs10_line1
    k "Eh? Where’s that coming from?"

    voice audio.yoshinori_vs10_line1
    mys_yoshi "I know I’m wrong. But I just wanted to show the new recruits a good impression."

    show keitaro2 confused1 at center
    voice audio.keitaro_vs10_line2
    k "That sounds like…"

    scene cg eavesdrop1 with fade
    voice audio.goro_vs10_line2
    g "Enough! You had your chance!"

    show cg eavesdrop2 with Dissolve(0.25)
    voice audio.goro_vs10_line3
    g "If it wasn't for Yuri backing you up, I would have already gotten rid of you a long time ago."

    voice audio.goro_vs10_line4
    g "And then I find out you went outside with the campers yesterday- without any proper permission from me?"

    show cg eavesdrop3 with Dissolve(0.25)
    voice audio.yoshinori_vs10_line2
    yo "B-But…"

    show cg eavesdrop4 with Dissolve(0.25)
    voice audio.goro_vs10_line5
    g "You're always \"but this\" and \"but that!\""

    voice audio.goro_vs10_line6
    g "You told me Springfield’s batch was going to be the last one and yet you bring in two more?!"

    show cg eavesdrop5 with Dissolve(0.25)
    voice audio.goro_vs10_line7
    g "Are you out of your mind?!"

    show cg eavesdrop6 with Dissolve(0.25)
    voice audio.yoshinori_vs10_line3
    yo "But they’re good boys! They won’t be anything like the previous ones! I swear!"

    show cg eavesdrop7 with Dissolve(0.25)
    voice audio.yoshinori_vs10_line4
    yo "If you could just give me one last chance. Please. They are really different this time!"

    show cg eavesdrop8 with Dissolve(0.25)
    voice audio.goro_vs10_line8
    g "I don’t know if I can trust you again, Yoshinori."

    voice audio.goro_vs10_line9
    g "You’ve always neglected everything I ordered you to do."

    voice audio.goro_vs10_line10
    g "Don’t you realize how much trouble you’ve caused with last year’s incident?"

    show cg eavesdrop9 with Dissolve(0.25)
    voice audio.goro_vs10_line12
    g "It was such an embarrassment. "

    voice audio.goro_vs10_line13
    g "And based on your recent actions, it seems to me that you want to screw things up all over again!"

    show cg eavesdrop3 with Dissolve(0.25)
    voice audio.yoshinori_vs10_line5
    yo "But… I promised to keep them, sir…"

    play sound deskpunch
    show cg eavesdrop10
    voice audio.goro_vs10_line14
    g "You still won’t listen to me?!" with vpunch

    show cg eavesdrop11 with Dissolve(0.25)
    voice audio.yoshinori_vs10_line6
    yo "But, sir! Please let me have another chance. I want to make up for my shortcomings as a scoutmaster."

    show cg eavesdrop12 with Dissolve(0.25)
    voice audio.goro_vs10_line11
    g "I’ve already given you this last chance. But if you’re not going to listen to me, I’ll be forced to close this camp down for good!"

    show cg eavesdrop13 with Dissolve(0.25)
    voice audio.keitaro_vs10_line3
    k "{i}(This is getting bad…){/i}"

    voice audio.keitaro_vs10_line4
    k "{i}(I shouldn’t stay here anymore…){/i}"

    show cg eavesdrop14 with Dissolve(0.25)
    voice audio.hiro_vs10_line1
    hi "There you are, Keitaro!"

    show cg eavesdrop15 with Dissolve(0.25)
    voice audio.keitaro_vs10_line5
    k "{i}(Oh no!){/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ time = timeline_timeday
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    show hiro_camp at left2
    show hiro angry1 at left2
    show keitaro_camp_camera at right2
    show keitaro panic2 at right2
    voice audio.hiro_v_keitaro12
    hi "Hey, Keitaro! What are you doing there?"

    voice audio.keitaro_v_hiro7
    k "Shhhh! Hiro, be quiet!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at left2
    show hiro2 confused2 at left2
    voice audio.hiro_v_worry1
    hi "Eh? What’s going on?"

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at left2
    show hiro pout2 at left2
    voice audio.hiro_v_hmph2
    hi "I was waiting for you at the mess hall for a while. You totally ditched me!"

    hide keitaro_camp_camera
    hide keitaro panic2
    show keitaro2_camp_camera at right2
    show keitaro2 compassion2 at right2
    show keitaro_sweat2 at right2
    voice audio.keitaro_v_well2
    k "I was just about to follow you."

    hide hiro_camp
    hide hiro pout2
    show hiro2_camp at left2
    show hiro2 annoyed2 at left2
    voice audio.hiro_v_suspicious1
    hi "Behind the scoutmaster’s cabin? The mess hall is in the other direction, you know."

    show keitaro2 thinking2 at right2
    voice audio.keitaro_v_conjunction2c
    k "Y-Yeah… I was… exploring?"

    voice audio.hiro_v_sarcastic1
    hi "Oh, really? "

    show hiro2 serious1 at left2
    hi "Hmm..."

    voice audio.keitaro_v_thinking2
    k "Umm…"

    show hiro2 annoyed1 at left2
    voice audio.hiro_v_hmph1
    hi "You’re a really bad liar, Keitaro."

    show hiro2 annoyed2 at left2
    voice audio.hiro_v_boastful2
    hi "I’ve known you for so long! I’d know if you’re lying to me."

    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at left2
    show hiro angry1 at left2
    voice audio.hiro_v_rush2
    hi "Come on. Tell me what you’re REALLY doing here."

    show hiro_camp at left
    show hiro angry1 at left
    show keitaro2_camp_camera at right
    show keitaro2 thinking2 at right
    hide keitaro_sweat2
    with move

    show yuri_camp_cap at center
    show yuri surprised1 at center
    with dissolve

    hide keitaro2_camp_camera
    hide keitaro2 thinking2
    show keitaro_camp_camera at right
    show keitaro surprised2 at right
    voice audio.yuri_v_surprised1b
    yu "Oooh! What do we have here?!"

    voice audio.keitaro_v_yuri5
    k "Scoutmaster Yuri!"

    show yuri confused2 at center
    voice audio.yuri_v_suspicious2
    yu "Suspicious behavior…"
    yu "Hiding in an unusual spot?"

    show keitaro panic2 at right
    voice audio.keitaro_v_aah2
    k "I-I can explain! I-I was—"

    play music autumn_racoon loop
    show keitaro panic1 at right
    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at left
    show hiro2 surprised2 at left
    hide yuri_camp_cap
    hide yuri confused2
    show yuri2_camp_cap at center
    show yuri2 fangirl1 at center
    voice audio.yuri_v_ishipyou2
    yu "You two must be on a SECRET DATE!" with vpunch

    voice audio.hiro_v_question3
    hi "Eh?"

    voice audio.keitaro_v_denial1
    k "No, no, Ms. Yuri. That’s not what this is!"

    hide yuri2_camp_cap
    hide yuir2 fangirl1
    show yuri_camp_cap at center
    show yuri laugh1 at center
    voice audio.yuri_v_giggle1
    yu "Hihi! I’m just kidding!"

    show yuri confused1 at center
    voice audio.yuri_v_conjunction3
    yu "Soooo… What brings you two here then?"

    hide keitaro_camp_camera
    hide keitaro panic1
    show keitaro2_camp_camera at right
    show keitaro_sweat2 at right
    show keitaro2 sad6 at right
    voice audio.keitaro_v_aah3
    k "We were just uh…"

    hide hiro2_camp
    hide hiro2 surprised2
    show hiro_camp at left
    show hiro laugh1 at left
    voice audio.hiro_v_conjunction2d
    hi "Keitaro was just taking pictures of all the pretty flowers in the area, Ms. Yuri!"
    hi "R-Right, Keitaro?"

    show keitaro2 shy1 at right
    voice audio.keitaro_v_thinking1
    k "Ummm…"

    show hiro_sweat1 at left
    show hiro angry2 at left
    voice audio.hiro_v_keitaro12
    hi "*whispers* Keitaro! Help me out here! I’m trying to cover for you…!"

    show yuri confident1 at center
    voice audio.yuri_v_ohdear1
    yu "Partners in crime, I see."
    k "*gulp*"

    show yuri thinking1 at center
    voice audio.yuri_v_conjunction5a
    yu "Well, I guess I should just leave such private matters between friends. "

    hide yuri_camp_cap
    hide yuri thinking1
    show yuri_camp_cap_blush1 at center
    show yuri playful1 at center
    voice audio.yuri_v_fanfic2
    yu "But if you two need a little privacy to have fun? I do know a place~"

    hide hiro_camp
    hide hiro_sweat1
    hide hiro angry2
    show hiro_camp_blush2 at left
    show hiro_sweat1 at left
    show hiro pain3 at left
    voice audio.hiro_v_panic3
    hi "M-Ms. Yuri!!!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide yuri_camp_blush1
    hide yuri playful2
    show yuri_camp_cap at center
    show yuri confident1 at center
    voice audio.yuri_v_hereyougo1
    yu "But, in any case, I was looking for you, Keitaro. I wanted you to have this."

    show cg_fade
    show fx_journal at fx_pos with dissolve
    play music camping_time loop

    voice audio.yuri_vs11a_line1
    yu "It’s your very own journal! You can write anything you want here."

    voice audio.hiro_vs11a_line1
    hi "Isn’t it a lot easier if you just give us our phones back?"

    voice audio.yuri_vs11a_line2
    yu "But you won’t be able to cherish it as much if you don’t write it with your own hands."

    voice audio.yuri_vs11a_line3
    yu "Just like how Keitaro’s camera prints out captured moments instantly."

    voice audio.yuri_vs11a_line4
    yu "It feels more sentimental that way!"

    voice audio.yuri_vs11a_line5
    yu "I’ve been observing you for the past days and I always see you use your camera to take pictures of anything that interest you."

    voice audio.yuri_vs11a_line6
    yu "You seem to be the kind of person who cherishes wonderful memories. "

    voice audio.yuri_vs11a_line7
    yu "So I figured it’s a good idea to give you this journal! "

    voice audio.keitaro_vs11a_line1
    k "W...Wow…"

    voice audio.yuri_vs11a_line8
    yu "You can attach your photos here whenever you write an entry too."

    voice audio.yuri_vs11a_line9
    yu "Getting your feelings written down on paper feels much better than keeping them to yourself. Isn’t that right?"

    voice audio.keitaro_vs11a_line2
    k "Yes! I agree, Ms. Yuri!"

    hide cg_fade
    hide fx_journal
    with dissolve

    hide hiro_camp_blush2
    hide hiro_sweat1
    hide hiro pain3
    hide keitaro2_camp_camera
    hide keitaro_sweat2
    hide keitaro2 shy1
    show hiro_camp at left
    show hiro smile1 at left
    show yuri_camp_cap at center
    show yuri normal1 at center
    show keitaro_camp_camera at right
    show keitaro talking1 at right
    voice audio.keitaro_v_gratitude1
    k "Thank you so much, Ms. Yuri! I promise I’ll write down the whole story of my summer in camp here!"

    show keitaro excited1 at right
    voice audio.keitaro_v_oh3
    k "Oh! I can start with the day we joined!"

    show keitaro laugh1 at right
    voice audio.keitaro_v_laugh7
    k "It’s going to be my “Personal Camp Buddy Journal!”"

    show yuri laugh1 at center
    voice audio.yuri_v_giggle2
    yu "I’m glad you like it! "

    voice audio.yuri_v_goodbye2b
    yu "Now, you two run along! Make your day productive!"

    show hiro grin1 at left
    voice audio.hiro_v_agree2d
    hi "We will, Ms. Yuri!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (2.0, hard=True)


    scene bg_messhall_day_crowd with fade
    $ time = timeline_timeday
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound messhall loop
    play music summer_beetle loop

    show aiden_camp2 at left
    show aiden normal1 at left
    show hiro_camp at center
    show hiro normal1 at center
    show keitaro_camp_camera at right
    show keitaro normal1 at right
    voice audio.aiden_vs11b_line1
    a "Hey there!"

    show hiro talking2 at center
    voice audio.hiro_vs11b_line1
    hi "Ooh! It’s Bro-Aiden!"

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at center
    show hiro2 laugh3 at center
    voice audio.hiro_vs11b_line2
    hi "You’re not butt-naked today?"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at right
    show keitaro2 confused1 at right
    voice audio.keitaro_vs11b_line1
    k "B-Bro…?"

    show aiden grin1 at left
    voice audio.aiden_vs11b_line2
    a "Heh, I just finished cooking everything!"

    show hiro2 playful2 at center
    voice audio.hiro_vs11b_line3
    hi "You really look like a scoutmaster when you have some clothes on!"

    show aiden laugh1 at left
    voice audio.aiden_vs11b_line3
    a "Hahaha! I know, right?!"

    hide aiden_camp2
    hide aiden laugh1
    show aiden2_camp2 at left
    show aiden2 excited1 at left
    voice audio.aiden_vs11b_line4
    a "Ooooh… Since you’re here, you should get some lunch!"

    hide hiro2_camp
    hide hiro2 playful3
    show hiro_camp at center
    show hiro craving1 at center
    voice audio.hiro_vs11b_line4
    hi "I’m starving! What did you make today?"

    hide aiden2_camp2
    hide aiden2 excited1
    show aiden_camp2 at left
    show aiden tasty1 at left
    voice audio.aiden_vs11b_line5
    a "You boys are gonna love today’s menu! It’s fried chicken!"

    voice audio.aiden_vs11b_line6
    a "You guys better hurry while there’s still some left."

    show hiro cheer1 at center
    voice audio.hiro_vs11b_line5
    hi "Alright! I’ll go fall in line now, Keitaro!"

    hide hiro_camp
    hide hiro cheer1
    with dissolve

    show aiden_camp2 at left2
    show aiden tasty1 at left2
    show keitaro2_camp_camera at right2
    show keitaro2 confused1 at right2
    with move

    show aiden talking3 at left2
    voice audio.aiden_vs11b_line7
    a "'Y'know, your friend's really energetic, Keitaro."

    show keitaro_sweat2 at right2
    show keitaro2 compassion2 at right2
    voice audio.keitaro_vs11b_line2
    k "No one can stop him when it comes to food."

    show aiden compassion1 at left2
    voice audio.aiden_vs11b_line8
    a "'Y'know, it feels good to see all those campers enjoying what I made."

    show keitaro2 worry1 at right2
    voice audio.keitaro_vs11b_line3
    k "Aren’t you getting tired, Sir Aiden?"

    hide aiden_camp2
    hide aiden compassion1
    show aiden2_camp2 at left2
    show aiden2 sigh1 at left2
    voice audio.aiden_vs11b_line9
    a "*sigh*"

    voice audio.aiden_vs11b_line10
    a "Actually, it’s super exhausting!"

    show aiden2 sigh2 at left2
    voice audio.aiden_vs11b_line11
    a "I have to do laundry after this, you know."

    show aiden2 tired3 at left2
    voice audio.aiden_vs11b_line12
    a "And I’ve gotta wash every bed sheet from all the cabins… Thank goodness, this place has washing machines."

    hide keitaro2_camp_camera
    hide keitaro_sweat2
    hide keitaro2 worry1
    show keitaro_camp_camera at right2
    show keitaro panic1 at right2
    voice audio.keitaro_vs11b_line4
    k "You do the laundry too?!"

    show aiden2 sigh4 at left2
    voice audio.aiden_vs11b_line13
    a "Yeah…"

    show keitaro laugh2 at right2
    voice audio.keitaro_vs11b_line5
    k "Wow, you must really love Camp Buddy, Sir Aiden!"

    show aiden2 thinking2 at left2
    voice audio.aiden_vs11b_line14
    a "Well… yeah, I guess I’ve grown to love this place as well."

    hide keitaro_camp_camera
    hide keitaro laugh2
    show keitaro2_camp_camera at right2
    show keitaro2 confused2 at right2
    voice audio.keitaro_vs11b_line6
    k "W-What do you mean?"

    show aiden2 thinking3 at left2
    voice audio.aiden_vs11b_line15
    a "Well, the reason I’m here is because I need that extra income for my studies."

    hide aiden2_camp2
    hide aiden2 thinking3
    show aiden_camp2 at left2
    show aiden confident2 at left2
    voice audio.aiden_vs11b_line16
    a "They pay me very well to do all of these chores! The more I do, the higher Yoshi pays me."

    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at right2
    show keitaro amazed1 at right2
    voice audio.keitaro_vs11b_line7
    k "Wow! You’re working so hard so that you can study?"

    hide aiden_camp2
    hide aiden confident2
    show aiden2_camp2 at left2
    show aiden_sweat2 at left2
    show aiden2 sad5 at left2
    voice audio.aiden_vs11b_line17
    a "It’s kind of ironic, isn’t it? I am working on a job to get a job."

    hide aiden_sweat2
    show aiden2 surprised4 at left2
    show keitaro excited1 at right2
    voice audio.keitaro_vs11b_line8
    k "N-No, Sir Aiden! I think it’s a really inspiring story."

    hide aiden2_camp2
    hide aiden2 surprised4
    show aiden_camp2 at left2
    show aiden confident1 at left2
    voice audio.aiden_vs11b_line18
    a "Ohh! I’m an inspiration now, eh?"

    show keitaro laugh1 at right2
    voice audio.keitaro_vs11b_line9
    k "Yeah, you’re really amazing, Sir Aiden!"

    show aiden laugh3 at left2
    voice audio.aiden_vs11b_line19
    a "Oh, you’re too kind! You know what? I never get that much appreciation here. You really made my day!"

    hide aiden_camp2
    hide aiden laugh3
    show aiden2_camp2 at left2
    show aiden2 surprised3 at left2
    voice audio.aiden_vs11b_line20
    a "Whoops! I think I have to go now! I have to do the laundry!"

    hide aiden2_camp2
    hide aiden2 surprised3
    show aiden_camp2 at left2
    show aiden laugh1 at left2
    voice audio.aiden_vs11b_line21
    a "Talk to you again, Keitaro!"

    voice audio.keitaro_vs11b_line10
    k "Oh. Alright, Sir Aiden!"

    hide aiden_camp2
    hide aiden laugh1
    with dissolve

    show keitaro_camp_camera at center
    show keitaro normal1 at center
    with move

    voice audio.keitaro_v_thinking4a
    k "Hiro’s still falling in line for our lunch. I should get a seat for us two."

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at center
    show keitaro2 thinking3 at center
    k "Hmm… Almost all the tables are occupied again…"

    voice audio.keitaro_v_letssee1
    k "Let’s see…"

    show keitaro2_camp_camera at p6_1
    show keitaro2 thinking3 at p6_1
    with move

    show seto_camp at p6_5
    show seto_headphone1 at p6_5
    show seto normal1 at p6_5
    show felix_camp at p6_6
    show felix normal1 at p6_6
    with dissolve

    hide keitaro2_camp_camera
    hide keitaro2 thinking3
    show keitaro_camp_camera at p6_1
    show keitaro surprised1 at p6_1
    voice audio.keitaro_v_oh8
    k "Oh! It’s Seto and Felix…! Maybe I should try asking if I could share tables with them."

    show keitaro_camp_camera at left
    show keitaro awkward1 at left
    show seto_camp at center
    show seto_headphone1 at center
    show seto normal1 at center
    show felix_camp at right
    show felix normal1 at right
    with move

    voice audio.keitaro_v_greeting1
    k "Umm… H-Hello."

    show seto surprised3 at center
    show felix surprised6 at right
    f "...!"

    show seto surprised2 at center
    voice audio.seto_v_surprised3d
    s "Oh! I remember you! You’re the guy from yesterday, right?!"

    show seto thinking3 at center
    voice audio.seto_v_thinking2a
    s "What was his name again, Felix?"

    show felix talking5 at right
    voice audio.felix_v_keitaro1
    f "Keitaro."

    show seto laugh1 at center
    voice audio.seto_v_laugh1d
    s "Ah, right! Right!"

    show seto talking1 at center
    voice audio.seto_v_keitaro2
    s "What’s up, Keitaro? You need anything?"

    hide keitaro_camp_camera
    hide keitaro awkward1
    show keitaro2_camp_camera at left
    show keitaro2 compassion1 at left
    voice audio.keitaro_v_well1
    k "O-Oh… Well, I was wondering if my friend and I could sit here with you guys."

    show felix talking2 at right
    voice audio.felix_v_agree3a
    f "Sure. We still have some space left."

    hide keitaro2_camp_camera
    hide keitaro2 compassion1
    show keitaro_camp_camera at left
    show keitaro laugh1 at left
    voice audio.keitaro_v_gratitude1
    k "Ah! Thank you!"

    show seto thinking1 at center
    voice audio.seto_v_thinking3a
    s "Say, why do you always bring a camera with you? Are you a professional photographer or something?"

    show keitaro laugh2 at left
    voice audio.keitaro_v_oh3
    k "Oh! N-Nothing like that! I just love taking pictures of things, it’s kinda my hobby."

    show seto confused2 at center
    voice audio.seto_v_doubt1c
    s "How did you sneak that into camp?"

    hide keitaro_camp_camera
    hide keitaro laugh2
    show keitaro2_camp_camera at left
    show keitaro2 confused1 at left
    voice audio.keitaro_v_conjunction2b
    k "You mean this camera? I didn’t sneak it in. The scoutmasters let me keep it."

    show seto confused6 at center
    voice audio.seto_v_doubt2d
    s "Eh? I didn't think ANY electronic devices were allowed here."

    show seto angry5 at center
    voice audio.seto_v_angry1c
    s "They confiscated my phone the moment they gave me the welcome tour."

    show seto annoyed3 at center
    voice audio.seto_v_annoyed1a
    s "Talk about ‘welcome’."

    show felix sad4 at right
    voice audio.felix_v_conjunction2b
    f "They didn’t let me bring in my laptop either."

    show keitaro2 confused2 at left
    voice audio.keitaro_v_unsure3
    k "If I remember correctly, it’s just devices that you can play games on or use internet with that aren’t allowed."

    show seto angry5 at center
    voice audio.seto_v_bored2
    s "There’s no internet connection in this camp anyway. I tried logging in from my PnesP, but it was no good."

    show felix pain1 at right
    voice audio.felix_v_seto1
    f "Seto… You snuck in a gaming console…?"

    show seto laugh1 at center
    voice audio.seto_v_laugh2a
    s "Hehe!"

    show felix talking2 at right
    voice audio.felix_v_sigh1
    f "So that’s why you’re always using your headphones."

    show seto thinking4 at center
    voice audio.seto_v_conjunction2c
    s "It can’t be helped, you see! I need music to enjoy this place."

    show keitaro2_camp_camera at p4_2
    show keitaro2 confused2 at p4_2
    show seto_camp at p4_3
    show seto thinking4 at p4_3
    show seto_headphone1 at p4_3
    show felix_camp at p4_4
    show felix talking2 at p4_4
    with move

    show hiro2_camp at p4_1
    show hiro2 confused1 at p4_1
    with dissolve

    voice audio.hiro_v_question1
    hi "H-Huh? New friends, Keitaro?"

    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at p4_2
    show keitaro surprised1 at p4_2
    voice audio.keitaro_v_oh8
    k "Oh! Yeah, you guys haven’t met."

    show keitaro laugh1 at p4_2
    k "This is Hiro! He’s the one I was talking about before."

    show seto thinking4 at p4_3
    voice audio.seto_v_greeting3c
    s "Oh! Hi, Hiro! I’m Seto!"

    show felix shy1 at p4_4
    voice audio.felix_v_greeting2a
    f "H…Hello… I’m Felix…"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_1
    show hiro grin1 at p4_1
    voice audio.hiro_v_laugh2
    hi "Nice to meetcha!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_conjunction2a
    k "I actually met them by accident yesterday when I got lost in the forest."

    show hiro cheer1 at p4_1
    voice audio.hiro_v_surprised1a
    hi "Ooooh… I see. It’s great to meet new friends!"

    show hiro laugh1 at p4_1
    voice audio.hiro_v_hungry3
    hi "Let’s start eating then! That long line made me twice as hungry!"

    show hiro excited1 at p4_1
    voice audio.hiro_v_conjunction4
    hi "I’m really impressed by how Bro-Aiden handles all these tasks."

    show felix thinking1 at p4_4
    voice audio.felix_v_thinking1c
    f "Hmm… Maybe this place needs to have more maids or butlers."

    hide hiro_camp
    hide hiro excited1
    show hiro2_camp at p4_1
    show hiro2 confused1 at p4_1
    voice audio.hiro_v_question2
    hi "Huh? Butlers? You mean those helpers that rich people have?"

    show felix shy5 at p4_4
    voice audio.felix_v_thinking2a
    f "Umm…"

    show keitaro_sweat1 at p4_2
    show keitaro compassion3 at p4_2
    voice audio.keitaro_v_well2
    k "I think Felix might have meant to say that this place needs more people to serve food, like waiters!"

    show hiro2 annoyed2 at p4_1
    voice audio.hiro_v_surprised1a
    hi "Oh, that sounds fancy. But this is just a mess hall. "
    hi "It’s usually self-service here."

    show felix worry1 at p4_4
    voice audio.felix_v_oh3
    f "Oh..."

    hide keitaro_sweat1
    hide keitaro compassion3
    hide keitaro_camp_camera
    show keitaro2_camp_camera at p4_2
    show keitaro2 laugh2 at p4_2
    show keitaro_sweat2 at p4_2
    voice audio.keitaro_v_conjunction1b
    k "A-Anyway, why did you two enroll to Camp Buddy?"

    show seto thinking2 at p4_3
    voice audio.seto_v_thinking3b
    s "No special reason. My big brother signed me up here. "

    show seto confused6 at p4_3
    voice audio.seto_v_thinking1b
    s "It’s probably part of his grand scheme to get the computer all to himself for the entire summer vacation."

    show seto sigh1 at p4_3
    voice audio.seto_v_sigh4
    s "He’s pretty good at persuading my parents."

    show keitaro2 compassion1 at p4_2
    voice audio.keitaro_v_isee1
    k "Oh, I see… How about you, Felix?"

    show felix confused1 at p4_4
    voice audio.felix_v_conjunction2c
    f "Well, my dad asked me to try going to a summer camp. "

    show felix relief3 at p4_4
    f "He told me I need to go outdoors for at least one summer vacation."

    show felix shy2 at p4_4
    voice audio.felix_v_unsure1
    f "It’s all so new to me. I never really go outside of the estate."

    show hiro2 confused1 at p4_1
    voice audio.hiro_v_question3
    hi "What? Don’t you go to school?"

    show felix sad4 at p4_4
    voice audio.felix_v_denial2a
    f "I... I don’t… I have private teachers coming to my house…"

    show hiro2 annoyed2 at p4_1
    voice audio.hiro_v_unimpressed2
    hi "Seriously?"

    show felix confused2 at p4_4
    voice audio.felix_v_question1
    f "Huh? Isn’t it normal to have them?"

    show hiro2 confused1 at p4_1
    voice audio.hiro_v_nah2
    hi "No, it isn’t! Are you some kind of rich boy?"

    show seto surprised5 at p4_3
    voice audio.seto_v_conjunction1c
    s "Ah! Looks like Felix and I are done with our meals! "

    show seto laugh1 at p4_3
    s "We’ll be heading back to our cabins now."

    show felix worry1 at p4_4
    voice audio.felix_v_seto1
    f "Do we really have to go now, Seto? We just started talking…"

    show seto annoyed2 at p4_3
    voice audio.seto_v_scheming2
    s "*whisper* Ssh, Felix. I wanna play with my PnesP…"

    show seto laugh1 at p4_3
    voice audio.seto_v_goodbye2a
    s "So! Talk to you guys later!"

    hide keitaro2_camp_camera
    hide keitaro2 compassion1
    show keitaro_camp_camera at p4_2
    show keitaro smile1 at p4_2
    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at p4_1
    show hiro normal1 at p4_1
    voice audio.keitaro_v_gratitude1
    k "Oh, right! Thanks for chatting with us!"

    show felix compassion1 at p4_4
    voice audio.felix_v_goodbye1b
    f "B-Bye...!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide felix_camp
    hide felix compassion1
    hide seto_camp
    hide seto_headphone1
    hide seto laugh1
    with dissolve

    scene cg black with fade
    k "{i}And so, me and Hiro finished our lunch and headed straight back to our cabins.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.pause (1.0, hard=True)
    $ time_transition_day_to_sunset()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_sunset with fade
    $ time = timeline_timeday
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show keitaro_sleep at left2
    show keitaro normal1 at left2
    show hiro2_sleep at right2
    show hiro2 relief3 at right2
    voice audio.hiro_v_sigh1
    hi "Fwah! I’m glad today is a rest day!"
    hi "Nothing beats a nice chill session after a yummy lunch!"

    show keitaro confused2 at left2
    voice audio.keitaro_v_suspicious2
    k "I still wonder how you avoid gaining any weight from how much you eat, Hiro."

    show hiro2 laugh1 at right2
    voice audio.hiro_v_laugh1
    hi "Beats me too! Hahaha! "

    show keitaro surprised2 at left2
    voice audio.keitaro_v_surprised11
    k "Oh! I just remembered! "
    k "I think I should start writing in the journal Ms. Yuri gave me while we still have free time."

    show hiro2 awkward3 at right2
    voice audio.hiro_v_agree2f
    hi "Yeah, you were talking nonstop about it when we were eating before."

    show keitaro_sleep at left
    show keitaro surprised2 at left
    show hiro2_sleep at right
    show hiro2 awkward3 at right
    with move

    show yoichi_sleep at center
    show yoichi normal1 at center
    with dissolve

    voice audio.yoichi_v_greeting1
    yi "Hey, newbloods. What are you guys up to?"

    show hiro2 serious3 at right
    voice audio.hiro_v_ugh1
    hi "Oh, great. You’re awake."

    show keitaro talking1 at left
    voice audio.keitaro_v_yoichi1
    k "Hi, Yoichi! Ms. Yuri gave me a journal."

    hide yoichi_sleep
    hide yoichi normal1
    show yoichi2_sleep at center
    show yoichi2 confused3 at center
    voice audio.yoichi_v_unsure1
    yi "She gave you a notebook? Wow… that’s so exciting…"

    show hiro2 annoyed2 at right
    voice audio.hiro_v_unimpressed2
    hi "Are you being sarcastic?"

    show yoichi2 angry3 at center
    voice audio.yoichi_v_lame2
    yi "I’m not much of a read-and-write guy. It’s boring and a waste of time."

    show keitaro laugh1 at left
    voice audio.keitaro_v_excited2
    k "Writing can be a lot of fun too, Yoichi! Think about all the stuff you can put in this journal!"
    k "Ms. Yuri even told me that I can put all the pictures I’ve been taking!"

    show yoichi2 playful3 at center
    voice audio.yoichi_v_hehe5
    yi "The only time I ever used a pen was the time I drew a mustache on Mr. Perfect while he was asleep."

    show yoichi2 confused2 at center
    voice audio.yoichi_v_apology1
    yi "What would you write in there anyway? Don’t tell me you write stories like that crazy lady too."

    hide keitaro_sleep
    hide keitaro laugh1
    show keitaro2_sleep at left
    show keitaro2 thinking3 at left
    voice audio.keitaro_v_well1
    k "Well… I plan to just write the things I’ve experienced so far here in Camp Buddy."

    hide yoichi2_sleep
    hide yoichi2 confused2
    show yoichi_sleep at center
    show yoichi surprised1 at center
    voice audio.yoichi_v_confused1
    yi "S-So… That means I’m there too? "

    hide keitaro2_sleep
    hide keitaro2 thinking3
    show keitaro_sleep at left
    show keitaro grin1 at left
    voice audio.keitaro_v_agree2
    k "Of course, Yoichi! "

    hide yoichi_sleep
    hide yoichi surprised1
    show yoichi2_sleep_blush2 at center
    show yoichi2 shy3 at center
    voice audio.yoichi_v_unimpressed5
    yi "Y-You better not stick in that derpy picture of me!"

    hide hiro2_sleep
    hide hiro2 annoyed2
    show hiro_sleep at right
    show hiro playful2 at right
    voice audio.hiro_v_yoichi1
    hi "Good idea, Wolfboy! Keitaro, why don’t you put that picture on the first entry?"

    hide yoichi2_sleep_blush2
    hide yoichi2 shy3
    show yoichi_sleep at center
    show yoichi angry4 at center
    voice audio.yoichi_v_grr1
    yi "Grrr!!! Torch-head!"

    show keitaro_sleep at p5_3
    show keitaro normal1 at p5_3
    show yoichi_sleep at p5_4
    show yoichi normal1 at p5_4
    show hiro_sleep at p5_5
    show hiro playful1 at p5_5
    with move

    show natsumi_sleep at p5_1
    show natsumi talking1 at p5_1
    show hunter_sleep at p5_2
    show hunter normal1 at p5_2
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Hey there! Looks like you guys are keeping busy!"

    show hiro talking1 at p5_5
    voice audio.hiro_v_natsumi1
    hi "Ah, Natsumi! Ms. Yuri gave Keitaro a journal."

    hide natsumi_sleep
    hide natsumi talking1
    show natsumi2_sleep at p5_1
    show natsumi2 surprised2 at p5_1
    voice audio.natsumi_v_surprised1
    n "A journal? Hunter has something like that too!"

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p5_2
    show hunter2 shy2 at p5_2
    voice audio.hunter_v_conjunction2c
    hu "I don’t have a journal, Natsumi. I think you were talking about the story books that I often read."

    hide natsumi2_sleep
    hide natsumi2 surprised2
    show natsumi_sleep at p5_1
    show natsumi laugh3 at p5_1
    voice audio.natsumi_v_happy2a
    n "Journals are great, Keitaro! They’re an ideal medium you can use to vent out your emotions, whether you are sad, angry, or happy."

    show hunter2 surprised1 at p5_2
    voice audio.hunter_v_surprised2
    hu "That sounds useful… Maybe I should get one too…"

    hide natsumi_sleep
    hide natsumi laugh3
    show natsumi2_sleep at p5_1
    show natsumi2 confused1 at p5_1
    voice audio.natsumi_v_question1
    n "What are you going to write in there, Keitaro?"

    hide keitaro_sleep
    hide keitaro normal1
    show keitaro2_sleep at p5_3
    show keitaro_sweat2 at p5_3
    show keitaro2 confused2 at p5_3
    voice audio.keitaro_v_well1
    k "Well, I’m not entirely sure; could you guys help me out?"
    k "Maybe I should write about…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Maybe I should write about…{fast}"
        "How great Camp Buddy is!":
            $ score_natsumi += 1
            $ working = True
            hide natsumi2_sleep
            hide natsumi2 confused1
            show natsumi_sleep at p5_1
            show natsumi talking1 at p5_1
            voice audio.natsumi_v_idea1
            n "I think you can start off by writing how great Camp Buddy is!"

            hide yoichi_sleep
            hide yoichi normal
            show yoichi2_sleep at p5_4
            show yoichi2 confused1 at p5_4
            voice audio.yoichi_v_unsure3
            yi "Are you serious?! What part of this camp is great?"

            show natsumi talking4 at p5_1
            voice audio.natsumi_v_yoichi2
            n "Oh, Yoichi! There are a lot of great things in this camp if you give it a chance!"

            hide keitaro2_sleep
            hide keitaro2 confused2
            hide keitaro_sweat1
            show keitaro_sleep at p5_3
            show keitaro talking1 at p5_3
            voice audio.keitaro_v_agree3
            k "Natsumi is right, Yoichi! I'm sure there’ll be plenty of great things I can write about Camp Buddy on my first journal entry!"
        "The good times I spent with my friends!":
            $ score_hiro += 1
            $ working = True
            show hiro talking2 at p5_5
            voice audio.hiro_v_idea3
            hi "Oh! Write about every good memory you’ve had so far with me!"

            show hiro talking1 at p5_5
            voice audio.hiro_v_laugh2
            hi "I’m sure it’ll be super easy to fill up the pages if I’m who you write about!"

            hide keitaro2_sleep
            hide keitaro2 confused2
            hide keitaro_sweat1
            show keitaro_sleep at p5_3
            show keitaro talking1 at p5_3
            voice audio.keitaro_v_compliment2a
            k "I was thinking the same thing, Hiro! I can write about the good times I spend with my friends!"
        "My first encounter with my new friends!":
            $ score_hunter += 1
            $ working = True
            show hunter2 talking2 at p5_2
            voice audio.hunter_v_keitaro1
            hu "Keitaro, I suggest you to start by making a summary of your first day."

            show hunter2 smile2 at p5_2
            voice audio.hunter_v_confident4
            hu "I think it would be really interesting if you wrote about how you met us as well as your first impressions of us all."

            hide keitaro2_sleep
            hide keitaro2 confused2
            hide keitaro_sweat1
            show keitaro_sleep at p5_3
            show keitaro grin1 at p5_3
            voice audio.keitaro_v_compliment2a
            k "I was thinking the same thing, Hunter! I want to write about my first encounters with everyone here in Camp Buddy!"
        "Anything that comes into my head!":
            $ score_yoichi += 1
            $ working = True
            show yoichi talking2 at p5_4
            voice audio.yoichi_v_happy1
            yi "Haha! You should write about the time I was being super awesome!"

            show yoichi confident2 at p5_4
            yi "Which is like, all the time!"

            show yoichi confident3 at p5_4
            voice audio.yoichi_v_confident4
            yi "I’m sure you don’t have nearly enough pages for all that!"

            hide keitaro2_sleep
            hide keitaro2 confused2
            hide keitaro_sweat1
            show keitaro_sleep at p5_3
            show keitaro grin1 at p5_3
            voice audio.keitaro_v_agree3
            k "Good idea, Yoichi! I’ll just write anything that comes into my head!"
    show keitaro normal1 at p5_3
    hide natsumi2_sleep
    hide natsumi2 confused1
    show natsumi_sleep at p5_1
    show natsumi talking1 at p5_1
    hide hunter2_sleep
    hide hunter2 smile2
    hide hunter2 surprised3
    show hunter_sleep at p5_2
    show hunter normal1 at p5_2
    hide yoichi2_sleep
    hide yoichi2 confused1
    show yoichi_sleep at p5_4
    show yoichi normal1 at p5_4
    show hiro normal1 at p5_5
    voice audio.natsumi_v_rush3
    n "Now that Keitaro has decided, I think we should all give him some private time to work on it!"

    show natsumi compassion1 at p5_1
    n "We’re probably distracting you already, Keitaro."

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_disagree3a
    k "No, no! You guys really helped me figure out where and what to begin writing!"

    show natsumi relief1 at p5_1
    voice audio.natsumi_v_response2
    n "Alright, Keitaro! I was about to patrol the campgrounds soon anyway!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_goodbye1
    n "If you guys need me, just look for me outside!"

    hide natsumi_sleep
    hide natsumi talking1
    with dissolve

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p5_2
    show hunter2 smile1 at p5_2
    voice audio.hunter_v_goodbye1
    hu "I’ll leave you for now as well, Keitaro. I wanted to finish the book I started reading."

    hide hunter2_sleep
    hide hunter2 smile1
    with dissolve

    hide yoichi_sleep
    hide yoichi normal1
    show yoichi2_sleep at p5_4
    show yoichi2 confused2 at p5_4
    voice audio.yoichi_v_thinking2
    yi "I guess there’s nothing more to do here, huh?"

    hide yoichi2_sleep
    hide yoichi2 confused2
    show yoichi_sleep at p5_4
    show yoichi grin2 at p5_4
    voice audio.yoichi_v_goodbye1
    yi "Imma go outside and find something fun to do!"

    hide yoichi_sleep
    hide yoichi grin2
    with dissolve

    show keitaro_sleep at left2
    show keitaro laugh2 at left2
    show hiro_sleep at right2
    show hiro normal1 at right2
    with move

    hide keitaro_sleep
    hide keitaro laugh2
    show keitaro2_sleep at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_v_aww1
    k "Aww… Everyone really left…"

    show hiro laugh1 at right2
    voice audio.hiro_v_laugh2
    hi "Haha! I think they all just wanted you to focus on writing in your journal!"

    hide hiro_sleep
    hide hiro laugh1
    show hiro2_sleep at right2
    show hiro2 compassion2 at right2
    voice audio.hiro_v_conjunction1
    hi "Speaking of which, I have to go too. I need to take a shower. I’m feeling kind of itchy from our hike."

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at left2
    show keitaro grin2 at left2
    voice audio.keitaro_v_agree5e
    k "Alright then! I really should start writing!"

    hide hiro2_sleep
    hide hiro2 compassion2
    show hiro_sleep at right2
    show hiro grin1 at right2
    voice audio.hiro_v_goodbye1
    hi "Okay then, Keitaro! Have fun!"

    hide hiro_sleep
    hide hiro grin1
    with dissolve

    show keitaro_sleep at center
    show keitaro grin2 at center
    with move

    hide keitaro_sleep
    hide keitaro grin2
    show keitaro2_sleep at center
    show keitaro2 confused1 at center
    voice audio.keitaro_v_letssee1
    k "Hmm… Let’s see…"

    scene cg keitaro1_11 with fade
    voice audio.keitaro_v_okay1
    k "Okay…"

    $ persistent.sx_unlocked.append("Journal Writing")

    show cg keitaro1_10 with Dissolve(0.25)
    voice audio.keitaro_v_thinking1
    k "How do I start this…? I guess something like…"
    k "“Journal Entry No.1:”"


    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ preferences.afm_enable = False
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day4_afterjournal"
    $ journal_day = 0
    jump journal_start

    label day4_afterjournal:
        scene cg black with fade
        scene cg keitaro1_8 with fade
        show screen location
        show screen timeline
        show screen quick_menu
        voice audio.keitaro_v_relief2
        k "Whew! I think I’m done for today!"

        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)
        $ time_transition_sunset_to_night()
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_cabin_night_lightson with fade
        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play music time_to_get_some_rest loop
        play bgsound night loop
        show keitaro2_sleep at center
        show keitaro2 shy1 at center
        voice audio.keitaro_v_surprised3
        k "Eh?! It’s evening already! I completely lost track of time."

        show keitaro2_sleep at right2
        show keitaro2 shy1 at right2
        with move

        show hiro_sleep at left2
        show hiro talking2 at left2
        with dissolve

        voice audio.hiro_v_keitaro7
        hi "Hey, Keitaro! Are you done?"

        show keitaro2 laugh1 at right2
        voice audio.keitaro_v_agree2
        k "Yeah!"

        hide hiro_sleep
        hide hiro talking2
        show hiro2_sleep at left2
        show hiro2 confused3 at left2
        voice audio.hiro_v_conjunction2b
        hi "I kinda went outside to get some snacks since I was getting a bit bored waiting for you. "

        hide keitaro2_sleep
        hide keitaro2 laugh1
        show keitaro_sleep at right2
        show keitaro surprised2 at right2
        voice audio.keitaro_v_apology2
        k "Ah..! You were waiting for me? I-I’m sorry about that, Hiro!"

        show hiro2 sigh1 at left2
        voice audio.hiro_v_sigh1
        hi "I tried talking to you, but you were so focused with what you were doing, I figured you couldn’t hear me."

        hide keitaro_sleep
        hide keitaro surprised2
        show keitaro2_sleep at right2
        show keitaro2 worry2 at right2
        voice audio.keitaro_v_doubt2
        k "Ah, really? Oh my..."

        hide hiro2_sleep
        hide hiro2 sigh1
        show hiro_sleep at left2
        show hiro laugh1 at left2
        voice audio.hiro_v_laugh1
        hi "Haha! That’s okay, Keitaro. At least you’re out of it now!"

        show keitaro2_sleep at center
        show keitaro2 worry2 at center
        show hiro_sleep at left
        show hiro laugh1 at left
        with move

        show natsumi_sleep2 at right
        show natsumi surprised2 at right
        with dissolve

        voice audio.natsumi_v_greeting1
        n "Were you able to finish writing, Keitaro? You really took your time there."

        hide keitaro2_sleep
        hide keitaro2 worry2
        show keitaro_sleep at center
        show keitaro talking1 at center
        voice audio.keitaro_v_agree1
        k "Yeah."

        show keitaro surprised2 at center
        voice audio.keitaro_v_oh3
        k "Oh! What are you wearing, Natsumi?"

        hide natsumi_sleep2
        hide natsumi surprised2
        show natsumi2_sleep2 at right
        show natsumi2 talking1 at right
        voice audio.natsumi_v_surprised1
        n "Oh, this? It’s my badge sash! I was showing it to Hiro a while ago."

        show hiro confused1 at left
        voice audio.hiro_v_unimpressed2
        hi "You’ve only noticed it just now, Keitaro? He wears it the whole time we’re in our uniforms!"

        hide keitaro_sleep
        hide keitaro surprised2
        show keitaro2_sleep at center
        show keitaro_sweat2 at center
        show keitaro2 laugh2 at center
        voice audio.keitaro_v_aah3
        k "A-Ahh…"

        hide keitaro2_sleep
        hide keitaro_sweat2
        hide keitaro2 laugh2
        show keitaro_sleep at center
        show keitaro surprised1 at center
        show hiro amazed1 at left
        voice audio.hiro_v_conjunction1
        hi "By the way, Keitaro! You won’t believe how many badges he has!"
        hi "He has like more than a hundred!"

        hide natsumi2_sleep2
        hide natsumi2 talking1
        show natsumi_sleep2 at right
        show natsumi confident1 at right
        voice audio.natsumi_v_isntitgreat1
        n "One hundred and forty-five to be precise!"

        show natsumi grin3 at right
        n "I’m five badges away from completing the collection book."
        $ shuffle_menu()
        $ working = False
        menu:
            n "I’m five badges away from completing the collection book.{fast}"
            "What are they for?":
                $ score_natsumi -= 1
                $ working = True
                hide keitaro_sleep
                hide keitaro surprised1
                show keitaro2_sleep at center
                show keitaro2 confused2 at center
                voice audio.keitaro_v_isee1
                k "Oh. I see. Are they worth anything?"

                show natsumi awkward2 at right
                voice audio.natsumi_v_unsure1
                n "They’re not exactly useful."

                show natsumi laugh1 at right
                voice audio.natsumi_v_but5
                n "But, having something like an award to look at for your hard work is really fulfilling."
            "Are we required to collect them too?":
                $ working = True
                hide keitaro_sleep
                hide keitaro surprised1
                show keitaro2_sleep at center
                show keitaro2 confused2 at center
                voice audio.keitaro_v_conjunction1c
                k "Are we required to collect them too?"

                show natsumi awkward2 at right
                voice audio.natsumi_v_unsure1
                n "We’re not necessarily required to collect badges."

                show natsumi relief1 at right
                voice audio.natsumi_v_but5
                n "But where’s the fun in that?"
            "Wow, that's a lot!":
                $ score_natsumi += 1
                $ working = True
                show keitaro excited1 at center
                voice audio.keitaro_v_amazed1
                k "Wow! That’s a lot, Natsumi!"

                show natsumi compassion5 at right
                voice audio.natsumi_v_but5
                n "Yeah, they don’t fit on my sash anymore… I need to find a bigger sash for any new badges."
            "You must've worked so hard for it!":
                $ score_natsumi += 2
                $ working = True
                show keitaro amazed2 at center
                voice audio.keitaro_v_amazed2
                k "Wow! You must’ve worked hard to earn that many!"

                show natsumi laugh3 at right
                voice audio.natsumi_v_agree4a
                n "Yes, I did!"
                n "I’ve been working hard to collect these ever since I joined Camp Buddy!"
        hide keitaro2_sleep
        hide keitaro2 confused2
        show keitaro_sleep at center
        show keitaro confused2 at center
        show hiro normal1 at left
        voice audio.keitaro_v_thinking1
        k "How did you get these badges? "

        show natsumi talking1 at right
        voice audio.natsumi_v_conjunction2
        n "Most of the time during our activities, the scoutmasters observe everything we do!"
        n "If we do good deeds or perform certain tasks, they reward our achievements with these badges!"

        show natsumi laugh3 at right
        voice audio.natsumi_v_excited1
        n "That’s why I really love collecting these! They’re proof of my achievements here in Camp Buddy!"

        show keitaro excited1 at center
        voice audio.keitaro_v_impressed1
        k "That’s really cool, Natsumi!"

        hide natsumi_sleep2
        hide natsumi laugh3
        show natsumi2_sleep2 at right
        show natsumi2 compassion2 at right
        voice audio.natsumi_v_doubt1
        n "You think so, Keitaro?"

        show keitaro grin1 at center
        voice audio.keitaro_v_agree2
        k "Yeah! Scoutmaster Yoshi must be so proud of you!"

        hide hiro_sleep
        hide hiro normal1
        show hiro2_sleep at left
        show hiro2 relief1 at left
        voice audio.hiro_v_sigh1
        hi "No wonder he always leaves you in charge."

        show natsumi2 relief1 at right
        voice audio.natsumi_v_unsure2
        n "To be honest, collecting these badges really is just optional."

        hide natsumi2_sleep2
        hide natsumi2 relief1
        show natsumi_sleep2 at right
        show natsumi talking1 at right
        voice audio.natsumi_v_but1
        n "But I do remember Scoutmaster Yoshi encouraging everyone to collect badges for our moral development."

        hide natsumi_sleep2
        hide natsumi talking1
        show natsumi2_sleep2 at right
        show natsumi2 sigh3 at right
        show natsumi_sweat2 at right
        voice audio.natsumi_v_sigh2
        n "Sadly, no one takes badge collection too seriously around here."

        show hiro2 confused2 at left
        voice audio.hiro_v_question2
        hi "Are you the only one who has badges in this camp?"

        hide natsumi_sweat2
        show natsumi2 surprised2 at right
        voice audio.natsumi_v_surprised1
        n "Oh no, of course not! I believe Hunter and the other campers have some badges too!"

        show natsumi2 thinking2 at right
        voice audio.natsumi_v_thinking1
        n "If I remember correctly, Hunter has already acquired two of his own badges."
        n "I think they were the ‘Bookworm Badge’ and ‘Well-Behaved Badge.’"

        hide keitaro_sleep
        hide keitaro excited1
        show keitaro2_sleep at center
        show keitaro2 compassion2 at center
        voice audio.keitaro_v_unsure5a
        k "That does sound like Hunter."

        show hiro2 confused1 at left
        voice audio.hiro_v_sooo2
        hi "Then that means you have those badges too, Natsumi?"

        hide natsumi2_sleep2
        hide natsumi2 thinking2
        show natsumi_sleep2 at right
        show natsumi grin1 at right
        voice audio.natsumi_v_agree3a
        n "Yes! You don’t have to do the specific task for the badge all the time! As long as you meet the required criteria, they’ll award you with one!"

        hide keitaro2_sleep
        hide keitaro2 compassion2
        show keitaro_sleep at center
        show keitaro laugh1 at center
        voice audio.keitaro_v_excited4a
        k "I think I’ll collect badges as well! It sounds fun!"

        $ renpy.music.stop(channel='music', fadeout = 2.0)
        show hiro2_sleep at p4_1
        show hiro2 confused1 at p4_1
        show keitaro_sleep at p4_2
        show keitaro awkward1 at p4_2
        show natsumi_sleep2 at p4_3
        show natsumi surprised1 at p4_3
        with move

        show yoichi_sleep at p4_4
        show yoichi confused1 at p4_4
        with dissolve

        voice audio.yoichi_v_unsure4
        yi "What’s so good about it? It’s just a piece of worthless cloth stitched to our shirts."

        play music summer_beetle_slow loop
        show hiro2 annoyed3 at p4_1
        voice audio.hiro_v_question2
        hi "Huh?? What’s your problem now, Wolfboy?"

        hide yoichi_sleep
        hide yoichi confused1
        show yoichi2_sleep at p4_4
        show yoichi2 annoyed1 at p4_4
        voice audio.yoichi_v_unimpressed3
        yi "I’m just telling the truth. Those weird scoutmasters won’t give us any rewards we can actually use."

        hide natsumi_sleep2
        hide natsumi surprised1
        show natsumi2_sleep2 at p4_3
        show natsumi2 shy1 at p4_3
        voice audio.natsumi_v_comeon1
        n "Don’t be so negative, Yoichi! Think of it as a trophy you earned with your hard work!"
        n "Isn’t it fulfilling to see all your achievements?"

        show yoichi2 angry2 at p4_4
        voice audio.yoichi_v_annoyed4
        yi "Tch! It’s a waste of time, if you ask me."

        show natsumi2 shy3 at p4_3
        voice audio.natsumi_v_request1
        n "And you know how tight the budget in this camp is… Scoutmaster Yoshi made these badges himself!"

        hide natsumi2_sleep2
        hide natsumi2 shy3
        show natsumi_sleep2 at p4_3
        show natsumi angry5 at p4_3
        n "It’s really nice of him to do that, you know!"

        show natsumi angry1 at p4_3
        show yoichi2 tired1 at p4_4
        voice audio.yoichi_v_apology3
        yi "Hmph. I don’t care."

        show yoichi2 annoyed4 at p4_4
        yi "Don’t even bother collecting those badges, Keitaro."

        hide yoichi2_sleep
        hide yoichi2 tired1
        show yoichi_sleep at p4_4
        show yoichi angry1 at p4_4
        voice audio.yoichi_v_lame2
        yi "It’s just a pathetic way of making us feel better!"

        show natsumi angry4 at p4_3
        voice audio.natsumi_v_yoichi6
        n "Yoichi! You should at least be grateful that Scoutmaster Yoshi is doing his best to give us awards for the things we put effort into."

        show hiro2 annoyed4 at p4_1
        voice audio.hiro_v_sarcastic2
        hi "Aren’t you just making excuses for your laziness, Wolfboy?"

        show yoichi angry4 at p4_4
        voice audio.yoichi_v_rage1
        yi "Shut up, Torch-head! He should give you the “most annoying” badge."

        hide keitaro_sleep
        hide keitaro awkward1
        show keitaro2_sleep at p4_2
        show keitaro2 shy1 at p4_2
        show keitaro_sweat2 at p4_2
        k "{i}(Oh, no. They’re arguing again… I should say something…){/i}"

        $ shuffle_menu()
        $ working = True
        menu:
            k "{i}(Oh, no. They’re arguing again… I should say something…){/i}{fast}"
            "You should try collecting badges too, Yoichi.":
                $ score_yoichi -= 1
                show keitaro2 worry1 at p4_2
                hide keitaro_sweat2
                voice audio.keitaro_v_unsure2
                k "Maybe you should try collecting badges too, Yoichi?"

                show yoichi angry1 at p4_4
                voice audio.yoichi_v_unimpressed4
                yi "How many times do I have to say, it’s pointless?"

                hide yoichi_sleep
                hide yoichi angry1
                show yoichi2_sleep at p4_4
                show yoichi2 tired3 at p4_4
                voice audio.yoichi_v_whatever3
                yi "Ugh. There’s no use explaining myself to you guys."
            "I think badges would look good on you, Yoichi.":
                hide keitaro2_sleep
                hide keitaro_sweat2
                hide keitaro2 shy1
                show keitaro_sleep at p4_2
                show keitaro laugh1 at p4_2
                voice audio.keitaro_v_conjunction2b
                k "I think badges would look good on you, Yoichi."

                hide natsumi_sleep2
                hide natsumi angry1
                show natsumi2_sleep2 at p4_3
                show natsumi2 compassion1 at p4_3
                voice audio.natsumi_v_aww1
                n "See, even Keitaro thinks so!"

                hide natsumi2_sleep2
                hide natsumi2 compassion1
                show natsumi_sleep2 at p4_3
                show natsumi laugh3 at p4_3
                n "Keitaro here is such a ball of sunshine!"

                show natsumi talking3 at p4_3
                voice audio.natsumi_v_yoichi2
                n "You should learn a thing or two from him, Yoichi."

                hide yoichi_sleep
                hide yoichi angry1
                show yoichi2_sleep at p4_4
                show yoichi2 annoyed2 at p4_4
                voice audio.yoichi_v_whatever2
                yi "Whatever. I’m just telling you those stupid badges are pointless."

                show yoichi2 tired3 at p4_4
                yi "You sissies go do whatever you want."
            "Yoichi doesn't need it. It's just optional anyway.":
                $ score_yoichi += 1
                $ working = True
                show keitaro2 worry1 at p4_2
                voice audio.keitaro_v_unsure2
                k "Maybe we shouldn’t force him to collect badges…"

                voice audio.keitaro_v_denial5
                k "I mean… It’s only optional, right? Like Natsumi said earlier."

                show yoichi angry1 at p4_4
                voice audio.yoichi_v_celebrate2
                yi "Yeah! It’s just some lame activity the scoutmasters stirred up to get us to do their bidding!"

                hide natsumi_sleep2
                hide natsumi angry1
                show natsumi2_sleep2 at p4_3
                show natsumi2 talking3 at p4_3
                voice audio.natsumi_v_denial1
                n "The scoutmasters are teaching us values that we can carry with us when we grow up, Yoichi."

                hide yoichi_sleep
                hide yoichi angry1
                show yoichi2_sleep at p4_4
                show yoichi2 tired3 at p4_4
                voice audio.yoichi_v_whatever3
                yi "Whatever. You sissies go do whatever you want."
            "The scoutmaster needs to pay attention to Yoichi's effort as well.":
                $ score_yoichi += 1
                $ working = True
                hide keitaro2_sleep
                hide keitaro2 shy1
                hide keitaro_sweat2
                show keitaro_sleep at p4_2
                show keitaro angry1 at p4_2
                voice audio.keitaro_v_yoichi1
                k "I’m sure Yoichi is doing his best to be a good scout."

                hide keitaro_sleep
                hide keitaro angry1
                show keitaro2_sleep at p4_2
                show keitaro2 worry1 at p4_2
                voice audio.keitaro_v_unsure2
                k "Maybe our scoutmasters are having a hard time seeing that."

                hide keitaro2_sleep
                hide keitaro2 worry1
                show keitaro_sleep at p4_2
                show keitaro angry1 at p4_2
                voice audio.keitaro_v_idea1
                k "But I know Yoichi can be a good guy too!"

                show yoichi panic1 at p4_4
                voice audio.yoichi_v_doubt1
                yi "What the…"

                hide yoichi_sleep
                hide yoichi panic1
                show yoichi_sleep_blush1 at p4_4
                show yoichi panic1 at p4_4
                voice audio.yoichi_v_whatusay1
                yi "W-What are you saying?! I-I don’t need you to pity me!"

                hide yoichi_sleep_blush1
                hide yoichi panic1
                show yoichi_sleep_blush2 at p4_4
                show yoichi pain1 at p4_4
                voice audio.yoichi_v_insult2
                yi "S-Stupid!"
        hide yoichi_sleep_blush2
        hide yoichi pain1
        hide yoichi2_sleep
        hide yoichi2 tired3
        hide yoichi2
        with dissolve

        show hiro2_sleep at left
        show hiro2 angry3 at left
        show keitaro_sleep at center
        show keitaro angry1 at center
        show natsumi_sleep2 at right
        show natsumi talking3 at right
        with move

        hide natsumi_sleep2
        hide natsumi talking3
        show natsumi2_sleep2 at right
        show natsumi2 shy2 at right
        hide keitaro_sleep
        hide keitaro angry1
        show keitaro2_sleep at center
        show keitaro2 worry1 at center

        voice audio.hiro_v_annoyed2
        hi "Ugh! He always barges in our conversations then storms off like that."

        show natsumi_sweat2 at right
        voice audio.natsumi_v_hiro4
        n "You don’t need to take Yoichi’s words so seriously, Hiro."

        show keitaro2 worry1 at center
        voice audio.keitaro_v_well1
        k "I think Yoichi actually enjoys our company… but he may just be having a hard time fitting in."

        hide natsumi_sweat2
        show natsumi2 compassion2 at right
        voice audio.natsumi_v_confident1
        n "Don’t worry about it Keitaro, I’ll go talk to him."

        hide natsumi2_sleep2
        hide natsumi2 compassion2
        with dissolve

        show keitaro2_sleep at right2
        show keitaro2 worry1 at right2
        show hiro2_sleep at left2
        show hiro2 angry3 at left2
        with move

        hide keitaro2_sleep
        hide keitaro2 worry1
        show keitaro_sleep at right2
        show keitaro sigh1 at right2
        voice audio.keitaro_v_sad2
        k "I’d thought you and Yoichi were getting along now…"

        show hiro2 sigh3 at left2
        voice audio.hiro_v_sigh1
        hi "*sigh* I don’t know. He just really grinds my gears sometimes."

        show hiro2 pout3 at left2
        voice audio.hiro_v_hmph1
        hi "But I don’t hate him! He’s just annoying."

        hide keitaro_sleep
        hide keitaro sigh1
        show keitaro2_sleep at right2
        show keitaro2 shy1 at right2
        voice audio.keitaro_v_unsure1
        k "Maybe Yoichi just has trouble expressing himself properly."

        show hiro2 sigh2 at left2
        voice audio.hiro_v_conjunction2b
        hi "Well… I do too… In a way…"

        show keitaro2 confused1 at right2
        voice audio.keitaro_v_question6
        k "W-What?"

        show hiro2 awkward3 at left2
        voice audio.hiro_v_goodbye1
        hi "Ah! Don’t mind that! I need to go to the toilet! Bye!"

        hide hiro2_sleep
        hide hiro2 awkward3
        with dissolve

        show keitaro2_sleep at center
        show keitaro2 awkward1 at center
        with move

        voice audio.keitaro_v_suspicious2
        k "That was weird… Is he hiding something from me?"

        show keitaro2_sleep at right2
        show keitaro2 awkward1 at right2
        with move

        show hunter_sleep at left2
        show hunter normal2 at left2
        with dissolve

        voice audio.hunter_v_greeting1
        hu "Hello."

        hide keitaro2_sleep
        hide keitaro2 awkward1
        show keitaro_sleep at right2
        show keitaro surprised2 at right2
        voice audio.keitaro_v_surprised11
        k "Whoa! You surprised me, Hunter!"

        hide hunter_sleep
        hide hunter normal2
        show hunter2_sleep at left2
        show hunter2 shy4 at left2
        voice audio.hunter_v_apology5
        hu "I’m sorry… I couldn’t help but listen to your conversation a while ago."

        hide keitaro_sleep
        hide keitaro surprised2
        show keitaro2_sleep at right2
        show keitaro2 shy1 at right2
        voice audio.keitaro_v_doubt1
        k "Oh, you were listening? W-Wait… When did you get here, anyway?"

        voice audio.hunter_v_doubt2
        hu "I was here the whole time… like always…"

        show hunter2 shy3 at left2
        voice audio.hunter_v_question2
        hu "A-Anyway, I wanted to talk to you… I mean, if you’re not too busy…"

        $ shuffle_menu()
        $ working = False
        menu:
            hu "A-Anyway, I wanted to talk to you… I mean, if you’re not too busy…{fast}"
            "I’m busy.":
                $ score_hunter -= 1
                $ working = True
                hide keitaro2_sleep
                hide keitaro2 shy1
                show keitaro_sleep at right2
                show keitaro angry2 at right2
                voice audio.keitaro_v_disagree1
                k "No! I’m busy!"

                show hunter2 sad1 at left2
                voice audio.hunter_v_agree2a
                hu "O... Okay. Maybe we can talk tomorrow, then?"

                hide hunter2_sleep
                hide hunter2 sad1
                show hunter_sleep at left2
                show hunter surprised1 at left2
                show keitaro compassion2 at right2
                voice audio.keitaro_v_laugh7
                k "Haha! I’m just kidding, Hunter!"

                show keitaro compassion3 at right2
                voice audio.keitaro_v_worry3a
                k "You’re so tense! You should learn to relax a bit."
            "Aren't we talking already?":
                $ working = True
                hide keitaro2_sleep
                hide keitaro2 shy1
                show keitaro_sleep at right2
                show keitaro serious1 at right2
                voice audio.keitaro_v_well1
                k "We are already talking."

                hide hunter2_sleep
                hide hunter2 shy3
                show hunter_sleep at left2
                show hunter surprised1 at left2
                voice audio.hunter_v_apology5
                hu "Oh... right! I’m sorry!"

                show keitaro laugh2 at right2
                voice audio.keitaro_v_laugh7
                k "Haha! I’m just kidding, Hunter!"

                show keitaro compassion3 at right2
                voice audio.keitaro_v_worry3a
                k "You’re so tense! You should learn to relax a bit."
            "Aww... Aren't you cute?":
                $ score_hunter += 1
                $ working = True
                $ working = True
                hide keitaro2_sleep
                hide keitaro2 shy1
                show keitaro_sleep at right2
                show keitaro compassion1 at right2
                voice audio.keitaro_v_aww1
                k "Aww… Aren’t you cute!"

                hide hunter2_sleep
                hide hunter2 shy3
                show hunter_sleep at left2
                show hunter shy1 at left2
                voice audio.hunter_v_confused1
                hu "H-Huh?"

                show keitaro laugh1 at right2
                voice audio.keitaro_v_laugh6
                k "I just find it so cute that you still feel shy when talking to me!"

                show hunter shy5 at left2
                voice audio.hunter_v_apology5
                hu "I’m sorry if that’s weird to you..."

                hide keitaro_sleep
                hide keitaro laugh1
                show keitaro2_sleep at right2
                show keitaro2 awkward2 at right2
                voice audio.keitaro_v_denial4
                k "No, Hunter! It was a compliment!"
            "I've been longing to talk with you too!":
                $ score_hunter += 2
                $ working = True
                hide keitaro2_sleep
                hide keitaro2 shy1
                show keitaro_sleep at right2
                show keitaro surprised1 at right2
                voice audio.keitaro_v_oh3
                k "Oh! Just in time! I’ve been wanting to talk with you as well!"

                hide hunter2_sleep
                hide hunter2 shy3
                show hunter_sleep_blush1 at left2
                show hunter surprised1 at left2
                voice audio.hunter_v_excited2
                hu "R-Really?"

                show keitaro grin2 at right2
                voice audio.keitaro_v_agree2
                k "Yep! We really haven’t had the chance to talk much lately."
                k "I’m kind of surprised that you were the one who approached me!"

                hide hunter_sleep_blush1
                hide hunter surprised1
                show hunter2_sleep_blush1 at left2
                show hunter2 compassion2 at left2
                voice audio.hunter_v_dontmind5
                hu "I… find it really comfortable talking with you, Keitaro."
        hide hunter2_sleep_blush1
        hide hunter2 compassion2
        hide hunter_sleep
        hide hunter shy5
        hide hunter surprised1
        show hunter2_sleep at left2
        show hunter2 shy4 at left2
        voice audio.hunter_v_unsure5
        hu "It’s just that sometimes, I really do just have a hard time conveying what I want to say into words…"

        show hunter2 sigh3 at left2
        voice audio.hunter_v_sad3
        hu "Whenever I talk… things just start to get awkward…"

        hide keitaro2_sleep
        hide keitaro2 awkward2
        show keitaro_sleep at right2
        show keitaro talking1 at right2
        voice audio.keitaro_v_dontworry1
        k "There’s nothing to worry about! I’m your friend! You can just be yourself with me!"

        show keitaro grin1 at right2
        voice audio.keitaro_v_conjunction2b
        k "To be honest, I never thought that you were awkward, Hunter!"

        show hunter2 shy4 at left2
        voice audio.hunter_v_conjunction2b
        hu "I actually wanted to join the conversation about badges earlier…"

        voice audio.hunter_v_denial5
        hu "But I was too caught up in thinking about how I should join in… and then everyone just started shouting at each other…"

        show keitaro compassion1 at right2
        voice audio.keitaro_v_letssee1
        k "How about you try to take a deep breath and relax whenever you’re feeling anxious?"

        hide hunter2_sleep
        hide hunter2 shy4
        show hunter_sleep at left2
        show hunter talking3 at left2
        voice audio.hunter_v_sigh2
        hu "*inhales heavily*"

        show keitaro smile1 at right2
        voice audio.keitaro_v_compliment1
        k "Yep! That’s good!"

        show hunter sigh1 at left2
        voice audio.hunter_v_sigh4
        hu "Whew…"

        show keitaro talking1 at right2
        voice audio.keitaro_v_hunter3
        k "So? What did you want to talk about, Hunter?"

        show hunter shy1 at left2
        voice audio.hunter_v_conjunction4a1
        hu "The thing is… I wanted to show you something, and I was hoping you would tell me what you thought of it."

        show keitaro laugh1 at right2
        voice audio.keitaro_v_sure1
        k "Oh. Sure thing, Hunter! What is it?"

        show hunter smile3 at left2
        voice audio.hunter_v_i1
        hu "Well, I’ve been drawi—"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        show yoichi_sleep at p4_1
        show yoichi excited1 at p4_1
        with moveinright

        show keitaro_sleep at p4_3
        show keitaro surprised2 at p4_3
        show hunter_sleep at p4_2
        show hunter surprised4 at p4_2
        with move

        play music winter_wolf loop
        voice audio.yoichi_v_happy6
        yi "Hahaha! Catch me if you can, slowpoke!" with vpunch

        show keitaro_sleep at p4_4
        show keitaro surprised2 at p4_4
        show hunter_sleep at p4_3
        show hunter surprised4 at p4_3
        with move

        show natsumi_sleep_blush1 at p4_2
        show natsumi_sweat1 at p4_2
        show natsumi panic2 at p4_2
        with moveinright

        voice audio.natsumi_v_yoichi7
        n "Y-Yoichi! G-Give that back!"

        show yoichi playful1 at p4_1
        voice audio.yoichi_v_agree2a
        yi "Okay! Here you go!"

        hide natsumi_sleep_blush1
        hide natsumi_sweat1
        hide natsumi panic2
        show natsumi_sleep at p4_2
        show natsumi_sweat1 at p4_2
        show natsumi compassion1 at p4_2
        voice audio.natsumi_v_gratitudecut1
        n "Thank y---"

        show yoichi_sleep at p4_4
        show yoichi grin2 at p4_4
        with MoveTransition(0.1)

        show natsumi_sleep at p4_1
        show natsumi_sweat1 at p4_1
        show natsumi compassion1 at p4_1
        show hunter_sleep at p4_2
        show hunter surprised4 at p4_2
        show keitaro_sleep at p4_3
        show keitaro surprised2 at p4_3
        with move

        hide natsumi_sleep
        hide natsumi_sweat1
        hide natsumi compassion1
        show natsumi2_sleep at p4_1
        show natsumi2 awkward2 at p4_1
        show natsumi_sweat2 at p4_1
        voice audio.yoichi_v_hah1
        yi "SIKE!"

        show yoichi laugh2 at p4_4
        voice audio.yoichi_v_happy4
        yi "HAHAHA!"

        show keitaro panic1 at p4_3
        voice audio.keitaro_v_natsumi5
        k "N-Natsumi, what’s going on?!"

        hide natsumi2_sleep
        hide natsumi2 awkward2
        hide natsumi_sweat2
        show natsumi2_sleep_blush1 at p4_1
        show natsumi2 tired1 at p4_1
        show natsumi_sweat2 at p4_1
        voice audio.natsumi_v_sigh4
        n "Oh. I-It’s really embarrassing, Keitaro…"
        n "I-I was trying to hold him back… But when I dragged him…"

        voice audio.natsumi_v_panic2
        n "He just suddenly ran into the bathroom then started scattering all the laundry…"

        hide keitaro_sleep
        hide keitaro panic1
        show keitaro2_sleep at p4_3
        show keitaro2 shy1 at p4_3
        voice audio.keitaro_v_thinking1
        k "Y-You’re not making any sense, Natsumi…"

        show hunter shy2 at p4_2
        voice audio.hunter_v_doubt2
        hu "Yoichi is holding Natsumi’s underwear."

        show yoichi playful1 at p4_4
        voice audio.yoichi_v_impatient2
        yi "What’s wrong, Natsumi? Out of breath already?"

        show yoichi excited1 at p4_4
        voice audio.yoichi_v_hey1
        yi "Hey guys, look at his undies!"

        show yoichi playful1 at p4_4
        voice audio.yoichi_v_hehe6
        yi "Isn’t this something preschoolers would wear? It even has little stars on it! "

        show yoichi relief1 at p4_4
        voice audio.yoichi_v_happy5
        yi "HAHAHAHAHA!" with vpunch

        hide natsumi2_sleep_blush1
        hide natsumi2 tired1
        hide natsumi_sweat2
        show natsumi_sleep_blush2 at p4_1
        show natsumi_sweat1 at p4_1
        show natsumi angry4 at p4_1
        voice audio.natsumi_v_angry2b
        n "Wow! Real mature, Yoichi!"

        show natsumi worry1 at p4_1
        voice audio.natsumi_v_comeon3
        n "Give it back! Come on!!"

        show natsumi_sleep_blush2 at p5_2
        show natsumi_sweat1 at p5_2
        show natsumi worry1 at p5_2
        show hunter_sleep at p5_3
        show hunter shy2 at p5_3
        show keitaro2_sleep at p5_4
        show keitaro2 shy1 at p5_4
        show yoichi_sleep at p5_5
        show yoichi relief1 at p5_5
        with move

        show hiro_undie at p5_1
        show hiro panic1 at p5_1
        with dissolve

        voice audio.hiro_v_hey2
        hi "H-HEY! WHO TOOK MY CLOTHES?!" with vpunch

        show yoichi laugh2 at p5_5
        voice audio.yoichi_v_happy2
        yi "Gahahaha!"

        hide yoichi_sleep
        hide yoichi laugh2
        show yoichi2_sleep at p5_5
        show yoichi2 grin1 at p5_5
        yi "Not my fault you left it scattered around in the first place! "

        show yoichi2 playful2 at p5_5
        voice audio.yoichi_v_unimpressed4
        yi "I mean, why do you have to strip off your shirt if you’re just taking a dump?!"

        show hiro annoyed4 at p5_1
        voice audio.hiro_v_rage1
        hi "Grrr! I knew it was you, Wolfboy!"

        hide yoichi2_sleep
        hide yoichi2 playful2
        show yoichi_sleep at p5_5
        show yoichi excited1 at p5_5
        voice audio.yoichi_v_scheming3
        yi "Here, you can have this instead!"

        hide hiro_undie
        hide hiro annoyed4
        show hiro_undie_face at p5_1
        show natsumi panic2 at p5_2
        voice audio.natsumi_v_yoichi7
        n "YOICHI!!!" with flash
        n "Oh my god. I’m terribly sorry, Hiro!"

        hide hiro_undie_face
        show hiro_undie at p5_1
        show hiro angry5 at p5_1
        voice audio.hiro_v_rage1
        hi "WHY YOU!!!" with vpunch


        hide hiro_undie at p5_1
        hide hiro angry5
        show hiro_undie_blush1 at p5_1
        show hiro angry6 at p5_1
        hi "You’re dead meat!!!"

        show yoichi relief1 at p5_5
        voice audio.yoichi_v_happy7
        yi "HAHAHAHA!"

        show hunter worry1 at p5_3
        voice audio.hunter_v_impatient2
        hu "Everyone, l-let’s keep it down. If the scoutmaster hears us, we’ll be in big trouble...!"

        hide natsumi_sleep_blush2
        hide natsumi_sweat1
        hide natsumi panic2
        show natsumi_sleep at p5_2
        show natsumi_sweat1 at p5_2
        show natsumi shy1 at p5_2
        voice audio.natsumi_v_hiro6
        n "Hiro! Don’t throw the pillows around! I just cleaned those!"

        hide hiro_undie_blush1
        hide hiro angry6
        show hiro_undie at p5_1
        show hiro angry4 at p5_1
        voice audio.hiro_v_hey2
        hi "Hey! Wolfboy started it!"

        show hiro worry1 at p5_1
        voice audio.hiro_v_keitaro13
        hi "Keitaro! Tell Wolfboy here to give me back my clothes!"

        $ shuffle_menu()
        $ working = False
        menu:
            hi "Keitaro! Tell Wolfboy here to give me back my clothes!{fast}"
            "The scoutmasters are coming!":
                $ working = True
                $ renpy.music.stop(channel='music', fadeout = 2.0)
                hide keitaro2_sleep
                hide keitaro2 shy1
                show keitaro_sleep at p5_4
                show keitaro pain1 at p5_4
                voice audio.keitaro_v_stopit2
                k "Everyone! The scoutmasters are coming!!"

                show yoichi awkward1 at p5_5
                show hiro serious2 at p5_1
                show natsumi awkward1 at p5_2
                hide natsumi_sweat1
                show hunter surprised3 at p5_3
                all "...!"

                hide keitaro_sleep
                hide keitaro pain1
                show keitaro2_sleep at p5_4
                show keitaro2 confused2 at p5_4
                voice audio.keitaro_v_surprised7
                k "E-Eh?"
            "Quit messing around, Yoichi!":
                $ score_hiro += 1
                $ working = True
                $ renpy.music.stop(channel='music', fadeout = 2.0)
                hide keitaro2_sleep
                hide keitaro2 shy1
                show keitaro_sleep at p5_4
                show keitaro pain1 at p5_4
                voice audio.keitaro_v_stopit2
                k "Yoichi! Quit messing around! It’s already late and you’re making so much noise!"

                show yoichi awkward1 at p5_5
                show hiro serious2 at p5_1
                show natsumi awkward1 at p5_2
                hide natsumi_sweat1
                show hunter surprised3 at p5_3
                all "...!"

                hide yoichi_sleep
                hide yoichi awkward1
                show yoichi2_sleep at p5_5
                show yoichi2 angry2 at p5_5
                voice audio.yoichi_v_apology2
                yi "Fine!"

                show yoichi2 angry2 at p5_5
                voice audio.yoichi_v_lame1
                yi "You’re all so boring!"
            "Yoichi! Don't take Hiro's stuff!":
                $ score_hiro += 2
                $ working = True
                $ renpy.music.stop(channel='music', fadeout = 2.0)
                hide keitaro2_sleep
                hide keitaro2 shy1
                show keitaro_sleep at p5_4
                show keitaro pain1 at p5_4
                voice audio.keitaro_v_stopit2
                k "Yoichi! Please give Hiro back his clothes!"

                show yoichi awkward1 at p5_5
                show hiro serious2 at p5_1
                show natsumi awkward1 at p5_2
                hide natsumi_sweat1
                show hunter surprised3 at p5_3
                all "...!"

                hide keitaro_sleep
                hide keitaro pain1
                show keitaro2_sleep at p5_4
                show keitaro2 shy1 at p5_4
                hide yoichi_sleep
                hide yoichi awkwatd1
                show yoichi2_sleep at p5_5
                show yoichi2 annoyed2 at p5_5
                voice audio.yoichi_v_hiro9
                yi "H-Here, Torch-head…"
            "Everyone, please stop!":
                $ score_hiro -= 1
                $ working = True
                $ renpy.music.stop(channel='music', fadeout = 2.0)
                hide keitaro2_sleep
                hide keitaro2 shy1
                show keitaro_sleep at p5_4
                show keitaro pain1 at p5_4
                voice audio.keitaro_v_stopit2
                k "Everyone, please stop it!!!"

                show yoichi awkward1 at p5_5
                show hiro serious2 at p5_1
                show natsumi awkward1 at p5_2
                hide natsumi_sweat1
                show hunter surprised3 at p5_3
                all "...!"

                hide keitaro_sleep
                hide keitaro pain1
                show keitaro2_sleep at p5_4
                show keitaro2 confused2 at p5_4
                voice audio.keitaro_v_surprised7
                k "E-Eh?"
        play music autumn_racoon loop
        hide yoichi2_sleep
        hide yoichi2 annoyed2
        hide yoichi2 angry2
        show yoichi_sleep at p5_5
        show yoichi tired1 at p5_5
        show natsumi surprised1 at p5_2
        voice audio.natsumi_v_amazed3
        n "I can’t believe that worked… Keitaro, you’re a natural at stopping fights!"

        hide keitaro_sleep
        hide keitaro pain1
        show keitaro2_sleep at p5_4
        show keitaro2 pain2 at p5_4
        voice audio.keitaro_v_aah2
        k "I-I just panicked...!"

        hide yoichi_sleep
        hide yoichi tired1
        show yoichi2_sleep at p5_5
        show yoichi2 confused3 at p5_5
        voice audio.yoichi_v_insult1
        yi "Your clothes are just behind the bathroom door, Torch-head."
        yi "You’re so lame; you didn’t even see them!"

        show hiro annoyed4 at p5_1
        voice audio.hiro_v_conjunction2a
        hi "Well, you shouldn’t have taken them in the first place!"

        show natsumi relief1 at p5_2
        voice audio.natsumi_v_laugh1
        n "I have to admit... All of this looked quite hilarious… Haha!"

        show hunter compassion5 at p5_3
        voice audio.hunter_v_laugh1
        hu "Y-Yeah… Haha…"

        hide hiro_undie
        hide hiro annoyed4
        show hiro2_undie at p5_1
        show hiro2 awkward1 at p5_1
        show yoichi2 confident2 at p5_5
        hide keitaro2_sleep
        hide keitaro2 pain2
        show keitaro_sleep at p5_4
        show keitaro laugh2 at p5_4
        voice audio.keitaro_v_laugh7
        k "Hahaha!"

        scene cg black with fade
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        k "{i}Man, there’s never a dull moment with these guys around. They’re all so amusing in their own ways.{/i}"
        k "{i}But I feel like I’m forgetting something important…{/i}"
        k "{i}At any rate, being able to spend time with everyone like this is everything I hoped for!{/i}"
        k "{i}What an amazing night!{/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)
        play sound sleeping_time
        $ time_transition_night_to_day()
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        jump day5
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
