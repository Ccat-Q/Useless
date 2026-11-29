label day17_yoichi:
    $ day = timeline_day17
    $ day_num = "Day 17"
    $ time = timeline_timeday
    scene bg_tent_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop

    show natsumi2_sleep at p4_1
    show natsumi2 compassion2 at p4_1
    show yoichi_sleep at p4_2
    show yoichi laugh1 at p4_2
    show hiro_sleep at p4_3
    show hiro compassion1 at p4_3
    show hunter2_sleep at p4_4
    show hunter2 compassion2 at p4_4
    voice audio.yoichi_v_happy4
    yi "HAHAHA! This is freaking hilarious!"

    show hiro laugh2 at p4_3
    voice audio.hiro_v_agree4c
    hi "Yeah, you’re right! Hahaha!"

    show natsumi2 grin2 at p4_1
    voice audio.natsumi_v_laugh4d
    n "W-We shouldn’t be laughing… *chuckles*… a-at this…"

    show hunter2 compassion4 at p4_4
    voice audio.hunter_v_laugh2
    hu "*chuckle* I didn’t think Keitaro would take this kind of picture…"

    show natsumi2_sleep at p5_2
    show natsumi2 grin2 at p5_2
    show yoichi_sleep at p5_3
    show yoichi laugh1 at p5_3
    show hiro_sleep at p5_4
    show hiro laugh2 at p5_4
    show hunter2_sleep at p5_5
    show hunter2 compassion4 at p5_5
    with move

    show keitaro2_sleep at p5_1
    show keitaro2 confused2 at p5_1
    with dissolve

    voice audio.keitaro_v_yawn1c
    k "*yawn* Huh? What’s so funny, everyone?"

    voice audio.hiro_v_laugh1
    hi "Hahaha! This picture you took last night is hysterical, Keitaro!"

    show yoichi playful1 at p5_3
    voice audio.yoichi_v_happy1
    yi "I knew you were naughty, Keitaro! But I didn’t know you dig this kind of stuff! HAHAHA!"

    show keitaro2 confused1 at p5_1
    voice audio.keitaro_v_confused2
    k "H-Huh? What are you guys talking about?"

    hide natsumi2_sleep
    hide natsumi2 grin2
    show natsumi_sleep at p5_2
    show natsumi compassion1 at p5_2
    voice audio.natsumi_v_unsure2
    n "It’s about the picture you took, Keitaro."

    show keitaro2 confused2 at p5_1
    voice audio.keitaro_v_question3
    k "What picture? Let me see."

    show cg_fade at truecenter
    show fx_gorophoto at fx_pos with Dissolve(0.25)
    voice audio.keitaro_v_panic3
    k "W-What?! Where did this come from?! And isn’t this Sir Goro?!"

    voice audio.yoichi_v_confused1
    yi "Huh? Don’t act all innocent now! We know you took this picture!"

    voice audio.hiro_v_annoyed1
    hi "Look, he even has hair around his butt! That’s gross!"

    voice audio.hunter_v_thinking4
    hu "Maybe Keitaro prefers more grown-up men like Sir Goro… "

    voice audio.keitaro_v_scared1
    k "N-No..! I mean! I don’t know anything about this!"

    voice audio.natsumi_v_laugh3
    n "I-I’m actually surprised by this Keitaro… Though I can’t help but laugh…"

    voice audio.keitaro_v_thinking4c
    k "N-No! I really don’t remember taking this picture…"
    k "When did this shot even happen?"

    hide cg_fade
    hide fx_gorophoto
    with dissolve

    show keitaro2 worry2 at p5_1
    show yoichi laugh3 at p5_3
    voice audio.yoichi_v_happy4
    yi "HAHAHA! We gotta show this to everyone! "

    show hiro excited2 at p5_4
    voice audio.hiro_v_agree1
    hi "You’re right, Wolfboy! I can’t wait for Felix and Seto to see this one!"

    show yoichi excited2 at p5_3
    voice audio.yoichi_v_impatient2
    yi "Hell yeah! Let’s go!!"

    hide hiro_sleep
    hide hiro excited2
    hide yoichi_sleep
    hide yoichi excited2
    with dissolve

    hide keitaro2_sleep
    hide keitaro2 worry2
    show keitaro_sleep at p5_1
    show keitaro panic2 at p5_1
    voice audio.keitaro_v_wait1
    k "W-Wait, guys…!"

    hide natsumi_sleep
    hide natsumi compassion1
    show natsumi2_sleep at p5_2
    show natsumi2 surprised2 at p5_2
    voice audio.natsumi_v_rush3
    n "I guess we should go after them and make sure they don’t get into trouble with that photo."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_beach_day_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesday loop

    show yoichi2_sleep at p4_1
    show yoichi2 grin1 at p4_1
    show hiro_sleep at p4_2
    show hiro confident2 at p4_2
    show seto_sleep at p4_3
    show seto normal1 at p4_3
    show felix_sleep at p4_4
    show felix normal1 at p4_4
    voice audio.yoichi_v_confident5c2
    yi "See?! Check this out!"

    show seto compassion4 at p4_3
    voice audio.seto_v_laugh1a
    s "Hahaha!!! That’s hilarious! How did you guys even catch that shot?!"

    show felix laugh2 at p4_4
    voice audio.felix_v_laugh1a
    f "Haha… I didn’t know Keitaro would do something like this…"

    show yoichi2 playful3 at p4_1
    voice audio.yoichi_v_agree7a
    yi "I know, right?! Turns out Keitaro’s got a great sense of humor after all!!"

    show yoichi2_sleep at p7_4d
    show yoichi2 awkward1 at p7_4d
    show hiro_sleep at p7_5d
    show hiro surprised1 at p7_5d
    show seto_sleep at p7_6d
    show seto normal2 at p7_6d
    show felix_sleep at p7_7d
    show felix normal3 at p7_7d
    with move

    show hunter_sleep at p7_1d
    show hunter normal1 at p7_1d
    show keitaro2_sleep at p7_2d
    show keitaro2 normal2 at p7_2d
    show natsumi_sleep at p7_3d
    show natsumi angry2 at p7_3d
    with dissolve

    show natsumi_sleep at p7_4d
    show natsumi angry2 at p7_4d
    with move

    show natsumi_sleep at p7_3d
    show natsumi angry2 at p7_3d
    with move

    voice audio.natsumi_v_yoichi1
    n "Now, now, Yoichi. Let’s not show this around everywhere."

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p7_1d
    show hunter2 worry1 at p7_1d
    voice audio.hunter_v_err1b
    hu "I-It was wrong that we made fun of Sir Goro like that…"

    show yoichi2 annoyed1 at p7_4d
    voice audio.yoichi_v_ignored1
    yi "Oh come on, Mr. Perfect! Give it back!"

    show hiro angry1 at p7_5d
    voice audio.hiro_v_agree4c
    hi "Yeah, Natsumi! We’re just having fun! No need to be such a killjoy!"

    show natsumi angry5 at p7_3d
    voice audio.natsumi_v_angry2a
    n "I’m serious, you guys! If Sir Goro finds out about this, we’ll all get into a lot of trouble!"

    show hunter2_sleep at p8_1a
    show hunter2 worry2 at p8_1a
    show keitaro2_sleep at p8_2a
    show keitaro2 shy1 at p8_2a
    show natsumi_sleep at p8_3a
    show natsumi surprised1 at p8_3a
    show yoichi2_sleep at p8_5a
    show yoichi2 worry1 at p8_5a
    show hiro_sleep at p8_6a
    show hiro surprised2 at p8_6a
    show seto_sleep at p8_7a
    show seto surprised3 at p8_7a
    show felix_sleep at p8_8a
    show felix surprised3 at p8_8a
    with move

    show goro_camp at p8_4a
    show goro talking1 at p8_4a
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.goro_v_ignored2
    g "If I were to find out what, exactly?"

    show natsumi panic1 at p8_3a
    voice audio.natsumi_v_goro2
    n "A-Ah! S-Sir Goro!"

    show goro talking1 at p8_4a
    voice audio.goro_v_thinking1b
    g "What are you holding there, Natsumi?"

    hide natsumi_sleep
    hide natsumi panic1
    show natsumi2_sleep at p8_3a
    show natsumi2 awkward3 at p8_3a
    voice audio.natsumi_v_surprised3a
    n "O-Oh! It’s nothing, sir!"

    hide natsumi2_sleep
    hide natsumi2 awkward3
    show natsumi_sleep at p8_3a
    show natsumi awkward1 at p8_3a
    show goro surprised3 at p8_4a
    g "..."

    show natsumi panic2 at p8_3a
    voice audio.natsumi_v_panic1
    n "A-Ah, Sir Goro, i-it’s not what you think! I was just about to dispose of-"

    play music where_am_i
    show keitaro2 shy1 at p8_2a
    hide natsumi_sleep
    hide natsumi panic2
    show natsumi2_sleep at p8_3a
    show natsumi2 worry1 at p8_3a
    hide goro_camp
    hide goro surprised3
    show goro2_camp at p8_4a
    show goro2 angry6 at p8_4a
    show seto shy1 at p8_7a
    show felix shy1 at p8_8a
    voice audio.goro_v_rage1a
    g "Silence!!!" with vpunch
    n "..."

    show goro2 angry9 at p8_4a
    voice audio.goro_v_thinking2a
    g "Now, I want a clear answer – which one of you is responsible for this?"
    all "..."

    show goro2 angry2 at p8_4a
    voice audio.goro_v_rush1c
    g "Answer me!!!" with vpunch
    g "You boys are only making it worse on yourselves!"
    all "..."

    show goro2 angry6 at p8_4a
    voice audio.goro_v_insult4a
    g "And to think that I let myself believe you all were different!"
    g "None of you can own up to your own actions! You’re all just a bunch of delinquents after all!"

    show hunter2_sleep at p10_1a
    show hunter2 worry2 at p10_1a
    show keitaro2_sleep at p10_2a
    show keitaro2 shy1 at p10_2a
    show natsumi2_sleep at p10_3a
    show natsumi2 worry1 at p10_3a
    show goro2_camp at p10_5a
    show goro2 angry1 at p10_5a
    show yoichi2_sleep at p10_7a
    show yoichi2 worry1 at p10_7a
    show hiro_sleep at p10_8a
    show hiro surprised2 at p10_8a
    show seto_sleep at p10_9a
    show seto shy1 at p10_9a
    show felix_sleep at p10_10a
    show felix shy1 at p10_10a
    with move

    show yoshinori_camp2 at p10_4a
    show yoshinori surprised1 at p10_4a
    show yuri_camp at p10_6a
    show yuri sad1 at p10_6a
    with dissolve

    voice audio.yoshinori_v_sir1b
    yo "S-Sir? What’s going on here?"

    hide goro2_camp
    hide goro2 angry1
    show goro_camp at p10_5a
    show goro angry8 at p10_5a
    voice audio.goro_v_thinking1a
    g "Your so-called well-mannered campers saw fit to publicly humiliate me!"
    g "I should never have trusted you. These boys are no different from last year’s batch! "

    show goro angry9 at p10_5a
    voice audio.goro_v_insult4c
    g "They’ve just been playing at being “good” when in reality they’re just manipulating all of us!!"

    show yuri worry3 at p10_6a
    voice audio.yuri_v_goro1b
    yu "D-Dad..! Calm down!"

    hide goro_camp
    hide goro angry9
    show goro2_camp at p10_5a
    show goro2 annoyed2 at p10_5a
    voice audio.goro_v_angry5c
    g "They spend their time skulking around, sneaking up on me during my private moments just to get a cheap laugh! It’s disgraceful!!"

    show yuri sad2 at p10_6a
    voice audio.yuri_v_sad2a
    yu "I’m sure they didn’t mean it that way, Dad…"
    yu "They were probably just trying to have some fun!"

    show goro2 angry3 at p10_5a
    voice audio.goro_v_disagree2b
    g "NO! I won’t hear it – If I let just one of these jokes slide, they’ll all fall into the same habits as last year!"
    g "This vacation was a mistake – they shouldn’t have earned a reward for manipulating their scoutmasters!"

    show hunter2 sad3 at p10_1a
    show keitaro2 worry2 at p10_2a
    show natsumi2 sad4 at p10_3a
    show yoshinori sad1 at p10_4a
    show goro2 panic3 at p10_5a
    show yuri panic4 at p10_6a
    show yoichi2 awkward2 at p10_7a
    hide hiro_sleep
    hide hiro surprised2
    show hiro2_sleep at p10_8a
    show hiro2 sad5 at p10_8a
    show seto sad1 at p10_9a
    show felix shy1 at p10_10a

    hide goro2_camp
    hide goro2 panic3
    with dissolve

    show yuri panic1 at p10_6a
    voice audio.yuri_v_surprised1a
    yu "W-Wait, Dad!! Calm down! "

    hide yuri_camp
    hide yuri panic1
    with dissolve

    show hunter2_sleep at p8_1a
    show hunter2 sad3 at p8_1a
    show keitaro2_sleep at p8_2a
    show keitaro2 worry2 at p8_2a
    show natsumi2_sleep at p8_3a
    show natsumi2 sad4 at p8_3a
    show yoshinori_camp2 at p8_4a
    show yoshinori sad2 at p8_4a
    show yoichi2_sleep at p8_5a
    show yoichi2 awkward2 at p8_5a
    show hiro2_sleep at p8_6a
    show hiro2 sad5 at p8_6a
    show seto_sleep at p8_7a
    show seto sad1 at p8_7a
    show felix_sleep at p8_8a
    show felix shy1 at p8_8a
    with move

    voice audio.yoshinori_v_keitaro5
    yo "Keitaro… Why would you do this?"
    yo "I never thought you, of all people, would do something this immature…"

    show keitaro2 worry3 at p8_2a
    voice audio.keitaro_v_denial4
    k "B-But, sir… I really didn’t-"

    show yoshinori angry1 at p8_4a
    voice audio.yoshinori_v_angry3
    yo "We let you bring your camera with you, trusting you would only use it for something meaningful. "
    yo "I have no choice but to confiscate it until this issue is resolved."

    voice audio.keitaro_v_yoshinori4
    k "Scoutmaster Yoshi, I-"

    hide yoshinori_camp2
    hide yoshinori angry1
    show yoshinori2_camp2 at p8_4a
    show yoshinori2 tired3 at p8_4a
    voice audio.yoshinori_v_request3a
    yo "I don’t want to hear any excuses right now. "

    show yoshinori2 sigh1 at p8_4a
    yo "I’d like all of you to go back to your respective tents and stand by until further notice... I’ll go and sort things out with Sir Goro."

    show natsumi2 sigh1 at p8_3a
    voice audio.natsumi_v_agree7b
    n "Y-Yes, sir…"

    hide yoshinori2_camp2
    hide yoshinori2 sigh2
    with dissolve

    show hunter2_sleep at p7_1d
    show hunter2 sad3 at p7_1d
    show keitaro2_sleep at p7_2d
    show keitaro2 sad3 at p7_2d
    show natsumi2_sleep at p7_3d
    show natsumi2 sigh1 at p7_3d
    show yoichi2_sleep at p7_4d
    show yoichi2 awkward2 at p7_4d
    show hiro2_sleep at p7_5d
    show hiro2 sad5 at p7_5d
    show seto_sleep at p7_6d
    show seto sad1 at p7_6d
    show felix_sleep at p7_7d
    show felix shy1 at p7_7d
    with move

    k "..."

    show hiro2 sad1 at p7_5d
    voice audio.hiro_v_keitaro11
    hi "K-Keitaro…?"

    hide keitaro2_sleep
    hide keitaro2 sad3
    with dissolve

    all "..."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_tent_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny_slow loop

    show keitaro2_sleep at p5_3
    show keitaro2 sad3 at p5_3
    k "...*"

    show yoichi2_sleep at p5_1
    show yoichi2 worry1 at p5_1
    show hunter_sleep at p5_2
    show hunter sad3 at p5_2
    show hiro2_sleep at p5_4
    show hiro2 sad5 at p5_4
    show natsumi2_sleep at p5_5
    show natsumi2 sad2 at p5_5
    with dissolve

    voice audio.natsumi_v_keitaro2
    n "Keitaro…? Are you alright?"
    k "..."

    show natsumi2 worry1 at p5_5
    voice audio.natsumi_v_apology2
    n "We’re sorry about what happened, Keitaro…"

    voice audio.hiro_v_apology1
    hi "This is our fault, Keitaro… Yoichi and I shouldn’t have taken that photo outside…"

    show yoichi2 awkward2 at p5_1
    voice audio.yoichi_v_annoyed4
    yi "Tch. Torch-head is right… I guess that’s my bad as well…"

    show hunter sad4 at p5_2
    voice audio.hunter_v_apology5
    hu "I-It’s my fault too… I should have stopped them from going outside…"

    show keitaro2 sad4 at p5_3
    voice audio.keitaro_v_oh4
    k "N-No… It’s not any of your faults… You guys didn’t do anything wrong…"

    show hiro2 confused2 at p5_4
    voice audio.hiro_v_thinking3a
    hi "I don’t get it, though… Why would you take that picture anyways, Keitaro?"

    show keitaro2 worry3 at p5_3
    voice audio.keitaro_v_disagree3a
    k "But I-I didn’t, Hiro... I-I wouldn’t have taken that photo! It’s just too mean…"

    show hunter confused1 at p5_2
    voice audio.hunter_v_conjunction4e
    hu "To be honest… I don’t think Keitaro is capable of doing something like that."

    show yoichi2 thinking1 at p5_1
    voice audio.yoichi_v_thinking3
    yi "Then who else could have done it?"

    show yoichi2 confused1 at p5_1
    voice audio.yoichi_v_thinking2
    yi "Wait a second… Wasn’t your camera missing last night when we went out for a swim, Keitaro?"

    show natsumi2 confused2 at p5_5
    voice audio.natsumi_v_doubt1
    n "Really? But I’m sure I saw it here this morning."

    show keitaro2 angry1 at p5_3
    voice audio.keitaro_v_rage2
    k "No! It was definitely missing last night! I was searching for it before Yoichi and I went out for night swimming with you guys!"

    show natsumi2 shy1 at p5_5
    voice audio.natsumi_v_worry4b
    n "It can’t be… Did one of you three take the picture?"

    show hunter worry1 at p5_2
    voice audio.hunter_v_natsumi2
    hu "W-Why would you ask that, Natsumi?"

    show natsumi2 sad6 at p5_5
    voice audio.natsumi_v_unsure1a
    n "Well… We all obviously believe that Keitaro didn’t take that picture… And it seems so out of character for him to do something so mischievous…"

    show natsumi2 sad2 at p5_5
    voice audio.natsumi_v_yoichi5
    n "Yoichi... tell us honestly, were you the one who did it? We all know that you have the reputation of being a prankster after all..."

    hide yoichi2_sleep
    hide yoichi2 confused1
    show yoichi_sleep at p5_1
    show yoichi angry6 at p5_1
    voice audio.yoichi_v_question1c2
    yi "Are you seriously accusing me, Mr. Not-So-Perfect?! I was with Keitaro last night looking for that camera, so how could it be me?!"
    yi "You’re the first one to point your finger. How do we know it wasn’t you?!"

    hide natsumi2_sleep
    hide natsumi2 sad2
    show natsumi_sleep at p5_5
    show natsumi panic1 at p5_5
    voice audio.natsumi_v_question3a
    n "M-Me?! I would never do such a thing…! Especially against the scoutmasters!"

    hide yoichi_sleep
    hide yoichi angry6
    show yoichi2_sleep at p5_1
    show yoichi2 angry2 at p5_1
    voice audio.yoichi_v_conjunction1d
    yi "Well, I’m telling you it wasn’t me either! "

    hide yoichi2_sleep
    hide yoichi2 angry2
    show yoichi_sleep at p5_1
    show yoichi angry1 at p5_1
    voice audio.yoichi_v_hiro1
    yi "Why don’t you all ask Torch-head? Just because he’s Keitaro’s best friend doesn’t mean he wouldn’t pull a prank on him!"

    hide hiro2_sleep
    hide hiro2 confused2
    show hiro_sleep at p5_4
    show hiro angry1 at p5_4
    voice audio.hiro_v_question2
    hi "Huh?! Why would I be the one to take the picture?! "
    hi "It’s just like Natsumi said! If there’s anyone here who would pull a prank like that, it would be you, Wolfboy!"

    show hunter angry1 at p5_2
    voice audio.hunter_v_doubt1
    hu "G-Guys… Pointing fingers at each other isn’t going to help! "

    show hunter shy2 at p5_2
    hu "I don’t think any of us would have done that… So there’s no point arguing over it…"

    show hiro angry1 at p5_4
    voice audio.hiro_v_hunter5
    hi "What about you, Hunter? You’ve been awfully quiet this whole time!!"
    hi "Maybe you’re the one who took that picture, and now you’re just trying to cover it up by getting us all to forget about it!"

    show hunter worry1 at p5_2
    voice audio.hunter_v_question3c2
    hu "W-What…?"

    hide yoichi_sleep
    hide yoichi angry6
    show yoichi2_sleep at p5_1
    show yoichi2 shy1 at p5_1
    show hunter worry2 at p5_2
    hide keitaro2_sleep
    hide keitaro2 worry3
    show keitaro_sleep at p5_3
    show keitaro angry1 at p5_3
    show hiro panic1 at p5_4
    hide natsumi_sleep
    hide natsumi panic1
    show natsumi2_sleep at p5_5
    show natsumi2 worry2 at p5_5
    voice audio.keitaro_v_stopit2
    k "GUYS! STOP!!!!"

    all "..."

    hide keitaro_sleep
    hide keitaro angry1
    show keitaro2_sleep at p5_3
    show keitaro2 sigh1 at p5_3
    voice audio.keitaro_v_sigh4
    k "I-I don’t believe any of you did it… And besides, fighting is the last thing I would want to happen between all of us…."

    show keitaro2 worry1 at p5_3
    k "We’ve all gotten to be such good friends… Let’s not accuse each other like this…"

    show natsumi2 sigh1 at p5_5
    voice audio.natsumi_v_agree8c
    n "Y-You’re right, Keitaro… I’m sorry, everyone. I shouldn’t have jumped to conclusions…"

    hide hiro_sleep
    hide hiro panic1
    show hiro2_sleep at p5_4
    show hiro2 sad4 at p5_4
    voice audio.hiro_v_apology2
    hi "M-Me too… I’m sorry, Keitaro."

    show yoichi2_sleep at p6_1
    show yoichi2 shy1 at p6_1
    show hunter_sleep at p6_2
    show hunter worry2 at p6_2
    show keitaro2_sleep at p6_3
    show keitaro2 worry1 at p6_3
    show hiro2_sleep at p6_4
    show hiro2 sad4 at p6_4
    show natsumi2_sleep at p6_5
    show natsumi2 sigh1 at p6_5
    with move

    show yuri_camp_cap at p6_6
    show yuri confused4 at p6_6
    with dissolve

    voice audio.yuri_v_thinking2
    yu "Excuse me, boys?"

    show natsumi2 surprised3 at p6_5
    voice audio.natsumi_v_yuri1
    n "Ah! Scoutmaster Yuri!"

    show yuri surprised2 at p6_6
    voice audio.yuri_v_rush1
    yu "Please get changed into your camp uniforms then we’ll gather outside, okay? Dad has an announcement he wants to make."

    hide natsumi2_sleep
    hide natsumi2 sigh1
    show natsumi_sleep at p6_5
    show natsumi talking4 at p6_5
    voice audio.natsumi_v_agree2a
    n "Y-Yes ma’am! We’ll be out there right away!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_day_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop
    play bgsound sfxloop_wavesday loop

    show goro2_camp at center
    show goro2 angry2 at center
    voice audio.goro_v_assemble1b
    g "Now that you’re all gathered here, I want to address a certain incident."
    g "We have someone among the scouts who has decided to partake in a repulsive and immature prank."

    show goro2 talking8 at center
    voice audio.goro_v_insult3c
    g "Behavior like this will not be tolerated, and if someone doesn’t take responsibility for their actions, then all of you will suffer the consequences as a group."
    g "If the person who did this doesn’t speak up, the beach trip will be cancelled and we will head back to camp immediately."

    hide goro2_camp
    hide goro2 talking8
    show goro_camp at center
    show goro confused4 at center
    voice audio.goro_v_rush2b
    g "Now, will one of you do the responsible thing and admit your mischief?"
    all "..."

    hide goro_camp
    hide goro confused4
    show goro2_camp at center
    show goro2 talking7 at center
    voice audio.goro_v_agree1a
    g "Then I guess all of you will get the same conseque—" with vpunch

    show goro2_camp at left
    show goro2 surprised2 at left
    with move

    show keitaro2_camp at right
    show keitaro2 shy1 at right
    with dissolve

    voice audio.keitaro_v_goro1
    k "S-Sir..!"

    voice audio.goro_v_surprised1
    g "Oh…?"

    show keitaro2 worry1 at right
    voice audio.keitaro_v_thinking1
    k "I-I don’t remember taking the picture… A-And I really wouldn’t do something like this…"

    show keitaro2 sigh3 at right
    voice audio.keitaro_v_but1
    k "B-But… I can’t stand the thought of everyone else getting punished…"
    k "The camera that took the photo was mine… Anything that happens to that camera is my responsibility…"

    hide goro2_camp
    hide goro2 surprised2
    show goro_camp at left
    show goro angry1 at left
    show keitaro2 worry2 at right
    voice audio.goro_v_keitaro4
    g "So, it WAS you?"
    g "I should have known! You spent the entire sports festival tricking me and everyone else here!"

    show goro angry2 at left
    voice audio.goro_v_rage2b
    g "Then you couldn’t even admit your mistake until you were forced to!"
    g "Camp Buddy has no need for the likes of you! You will be expelled as soon as we return to camp!"

    show keitaro2 panic1 at right
    k "...!"

    show goro_camp at p4_2
    show goro angry2 at p4_2
    show keitaro2_camp at p4_3
    show keitaro2 panic1 at p4_3
    with move

    show yoichi_camp at p4_1
    show yoichi normal2 at p4_1
    with dissolve

    yi "..!"

    show yoshinori2_camp at p4_4
    show yoshinori2 surprised2 at p4_4
    with dissolve

    voice audio.yoshinori_v_goro7
    yo "S-Sir! Don’t you think you’re being too rash with this decision—"

    show goro angry8 at p4_2
    voice audio.goro_v_rage1a
    g "ENOUGH! I’ve heard all that I need to! The moment we get back to camp, you’ll be sent home!"

    hide yoichi_camp
    hide yoichi normal2
    show yoichi2_camp at p4_1
    show yoichi2 annoyed2 at p4_1
    voice audio.yoichi_v_grr3
    yi "Grr…"

    show yoshinori2 angry2 at p4_4
    voice audio.yoshinori_v_goro9a1
    yo "You’re being too harsh, sir…!"

    show goro angry6 at p4_2
    voice audio.goro_v_disagree1a
    g "No! He’s the one who brought this upon himself! A delinquent will always be a delinquent!"

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p4_1
    show yoichi angry1 at p4_1
    voice audio.yoichi_v_angry1
    yi "THAT’S IT!!" with vpunch

    show yoichi_camp at p4_2
    show yoichi angry6 at p4_2
    show goro_camp at p4_1
    show goro surprised1 at p4_1
    with move

    voice audio.yoichi_v_rage8
    yi "Don’t you dare talk to Keitaro like that, you stupid old geezer!!"

    g "...!"

    hide goro_camp
    hide goro surprised1
    show goro2_camp at p4_1
    show goro2 angry5 at p4_1
    voice audio.goro_v_angry1c
    g "What did you just say to me?! How disrespectfu—"

    show yoichi angry1 at p4_2
    voice audio.yoichi_v_insult7a3
    yi "I said shut your mouth, you fucking old fart! Everyone here is so sick and tired of your mid-life crisis bullshit!"

    show yoshinori2 angry4 at p4_4
    voice audio.yoshinori_v_yoichi1
    yo "Y-Yoichi! Watch your language!"

    show yoichi annoyed4 at p4_2
    voice audio.yoichi_v_insult6a1
    yi "“Watch your language” my ass! If Keitaro said that he didn’t do it then he really didn’t do it. "
    yi "And what more do you want from him?! He already said he was sorry!!"

    show goro2_camp at left1
    show goro2 angry9 at left1
    with move

    voice audio.goro_v_rage2b
    g "You little brat! You need to be taught a lesson! "

    show yoichi angry5 at p4_2
    voice audio.yoichi_v_surprised2b
    yi "GRAHHH!!! LET GO OF ME! "

    show goro2_camp at p5_1
    show goro2 angry9 at p5_1
    show yoichi_camp at p5_3
    show yoichi surprised1 at p5_3
    show keitaro2_camp at p5_4
    show keitaro2 panic1 at p5_4
    show yoshinori2_camp at p5_5
    show yoshinori2 angry4 at p5_5
    with move

    show yuki_normal at p5_2
    show yuki angry at p5_2
    with dissolve

    show goro2 surprised1 at p5_1
    hide keitaro2_camp at p5_4
    hide keitaro2 panic1
    show keitaro_camp at p5_4
    show keitaro panic2 at p5_4

    show cg_fade at truecenter
    show fx_yoichi2 at fx_pos with Dissolve(0.25)

    voice audio.yuki_v_angry2
    y "*barks violently*"

    voice audio.goro_v_confused3c
    g "What the-?! What is a dog doing here?!"

    k "{i}(Oh no…! Why now, Yuki?!){/i}"

    hide cg_fade
    hide fx_yoichi2
    with dissolve

    show yuki growl at p5_2
    voice audio.yuki_v_growl2
    y "*growls*"

    show goro2 angry2 at p5_1
    voice audio.goro_v_angry7c
    g "Argh! S-Stay away from me, you wild animal, or I’ll beat you to a pulp!"

    show yuki_normal at p5_3
    show yuki angry at p5_3
    show yoichi_camp at p5_4
    show yoichi surprised1 at p5_4
    show keitaro_camp at p5_5
    show keitaro panic2 at p5_5
    show yoshinori2_camp at p5_2
    show yoshinori2 talking2 at p5_2
    with move

    voice audio.yoshinori_v_goro9a1
    yo "S-Sir Goro! "

    show yoshinori2 angry4 at p5_2
    voice audio.yoshinori_v_request3c
    yo "Down, girl! Get away!"

    voice audio.yuki_v_angry2
    y "*bark*"

    voice audio.yoshinori_v_annoyed4d
    yo "I SAID GET AWAY FROM HERE!!" with vpunch

    show yuki whimper at p5_3
    voice audio.yuki_v_whimper2
    y "*whimpers*"

    hide yuki_normal
    hide yuki angry
    with dissolve

    show goro2_camp at p4_1
    show goro2 angry2 at p4_1
    show yoshinori2_camp at p4_2
    show yoshinori2 angry4 at p4_2
    show yoichi_camp at p4_3
    show yoichi angry1 at p4_3
    show keitaro_camp at p4_4
    show keitaro surprised1 at p4_4
    with move

    voice audio.yoichi_v_doubt3a2
    yi "What the hell?! Why are you talking to her like that?!"

    voice audio.yoichi_v_grr2
    yi "She trusts you!! What is wrong with you?!"

    show yoshinori2 angry2 at p4_2
    voice audio.yoshinori_v_yoichi6
    yo "Enough, Yoichi! Control your dog, NOW!"

    show yoichi angry5 at p4_3
    yi "...!"

    show yoichi angry6 at p4_3
    voice audio.yoichi_v_argh2
    yi "Screw this!! I’m out of here!! "

    show yoichi talking5 at p4_3
    voice audio.yoichi_v_yuki3c
    yi "…Yuki!"

    hide yoichi_camp
    hide yoichi talking5
    with dissolve

    show keitaro talking2 at p4_4
    voice audio.keitaro_v_yoichi7
    k "Y-Yoichi!"

    show goro2_camp at p5_3
    show goro2 angry2 at p5_3
    show yoshinori2_camp at p5_4
    show yoshinori2 angry2 at p5_4
    show keitaro_camp at p5_5
    show keitaro worry1 at p5_5
    with move

    show aiden2_camp at p5_1
    show aiden2 worry1 at p5_1
    show yuri_camp at p5_2
    show yuri angry3 at p5_2
    with dissolve

    voice audio.yuri_v_worry2
    yu "D-Dad! Are you okay!? Did that dog bite you?"

    show goro2 angry8 at p5_3
    voice audio.goro_v_cocky1
    g "N-No… I’m alright."

    show goro2 angry7 at p5_3
    g "..."

    hide goro2_camp
    hide goro2 angry7
    show goro_camp at p5_3
    show goro angry2 at p5_3
    voice audio.goro_v_yoshinori1
    g "Yoshinori! "

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at p5_4
    show yoshinori surprised1 at p5_4
    voice audio.yoshinori_v_agree5c
    yo "Y-Yes, sir!"

    show goro talking3 at p5_3
    voice audio.goro_v_thinking2a
    g "Did I hear that correctly? That dog belonged to that… that delinquent?!"

    show yoshinori sad1 at p5_4
    voice audio.yoshinori_v_goro4
    yo "I… uh..."

    hide goro_camp
    hide goro talking3
    show goro2_camp at p5_3
    show goro2 angry2 at p5_3
    voice audio.goro_v_insult4a
    g "I can’t believe this!!!"

    show goro2 angry5 at p5_3
    voice audio.goro_v_insult3a
    g "So you’ve not only mishandled your campers while I was away, but you’ve also let them keep dangerous pets?!"

    hide yoshinori_camp
    hide yoshinori sad1
    show yoshinori2_camp at p5_4
    show yoshinori2 talking2 at p5_4
    voice audio.yoshinori_v_goro1
    yo "S-Sir! That animal is—"

    voice audio.goro_v_rage1d
    g "I DON’T WANT TO HEAR YOUR EXCUSES! "

    show goro2_camp at p5_2
    show goro2 angry5 at p5_2
    show yuri_camp at p5_3
    show yuri worry2 at p5_3
    with move

    voice audio.yuri_v_goro1b
    yu "D-Dad… Please…"
    yu "The campers… they’re scared of you…"

    show goro2 surprised6 at p5_2
    g "..."

    show goro2 angry2 at p5_2
    voice audio.goro_v_aiden1
    g "YOU."

    show aiden2 panic1 at p5_1
    voice audio.aiden_v_ahh2c
    a "A-Ah! Y-Yes, sir?"

    show goro2 angry8 at p5_2
    voice audio.goro_v_request1
    g "Break down these tents. This trip is over."

    hide goro2_camp
    hide goro2 angry8
    with dissolve

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p5_4
    show yoshinori surprised1 at p5_4
    yo "..."

    show keitaro worry3 at p5_5
    voice audio.keitaro_v_goro3
    k "S-Sir…?"

    hide yoshinori_camp
    hide yoshinori surprised1
    with dissolve

    show yuri_camp at p5_4
    show yuri worry3 at p5_4
    with move

    voice audio.yuri_v_apology3
    yu "I-I’m very sorry, Keitaro. I’ll go and make sure everything is alright… "

    hide yuri_camp
    hide yuri worry3
    with dissolve

    hide aiden2_camp
    hide aiden2 panic1
    show aiden_camp at p5_1
    show aiden sigh2 at p5_1
    voice audio.aiden_v_sigh1
    a "*sigh*"

    scene cg black with fade
    k "{i}I couldn’t believe what just happened…{/i}"
    k "{i}Everything fell apart so fast…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop

    show natsumi2_camp at p4_1
    show natsumi2 sigh1 at p4_1
    show hunter2_camp at p4_2
    show hunter2 sad1 at p4_2
    show hiro_camp at p4_3
    show hiro angry1 at p4_3
    show keitaro2_camp at p4_4
    show keitaro2 sad1 at p4_4
    voice audio.natsumi_v_panic1
    n "Ahh… Everything is a mess… How did it all turn out like this…?"

    show keitaro2 sad6 at p4_4
    voice audio.keitaro_v_worry2b
    k "Poor Yoichi… I really hope he’s doing okay…"

    voice audio.hiro_v_rush4
    hi "What?! You’re seriously still worried about him?!"

    show hiro angry5 at p4_3
    voice audio.hiro_v_angry3
    hi "He talked back to Sir Goro and almost got us all in trouble!"
    hi "Not to mention his crazy dog going berserk! I didn’t even know he HAD a dog!"

    show hiro angry1 at p4_3
    voice audio.hiro_v_hmph2
    hi "He dug himself into this mess! You should worry more about yourself right now!"

    show natsumi2 tired1 at p4_1
    voice audio.natsumi_v_hiro4
    n "H-Hiro… Please calm down… "

    show hiro angry5 at p4_3
    voice audio.hiro_v_sooo3
    hi "Why did you take the blame for the photo, anyway?!"

    show hiro angry1 at p4_3
    hi "We could’ve just sat there and let him cancel the trip! Then we wouldn’t even be in this mess… "

    voice audio.hiro_v_sigh1
    hi "Can you just stop thinking about everyone else for once?!"

    show keitaro2 worry2 at p4_4
    voice audio.keitaro_v_hiro7
    k "N-No, Hiro… It was my camera that took the picture. It would have been wrong of me to let someone else take the blame…"

    show hiro angry5 at p4_3
    voice audio.hiro_v_keitaro12
    hi "But even still, Keitaro! Now you’re probably going to be expelled thanks to this!"

    show hiro angry1 at p4_3
    hi "Talking back or trying to reason with somebody like that when they’re angry won’t work, you know!"

    show keitaro2 sad6 at p4_4
    voice audio.keitaro_v_apology2
    k "I… I’m sorry…"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_3
    show hiro2 sigh3 at p4_3
    voice audio.hiro_v_sigh1
    hi "*sigh* And to top it all off, stupid Wolfboy went and made things way worse…"

    hide hiro2_camp
    hide hiro2 sigh3
    show hiro_camp at p4_3
    show hiro annoyed4 at p4_3
    voice audio.hiro_v_hmph2
    hi "I wouldn’t be surprised if he was the one who took the picture, too!"

    show natsumi2 talking3 at p4_1
    voice audio.natsumi_v_thinking3c
    n "I have to agree with Hiro, Keitaro…"

    hide natsumi2_camp
    hide natsumi2 talking3
    show natsumi_camp at p4_1
    show natsumi talking3 at p4_1

    n "There wouldn’t be much of a reason for Yoichi to freak out like he did unless he was guilty… And it’s not unlike him to pull a prank like that…"

    $ shuffle_menu()
    $ working = False
    menu:
        n "There wouldn’t be much of a reason for Yoichi to freak out like he did unless he was guilty… And it’s not unlike him to pull a prank like that…{fast}"
        "You're all wrong!":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro2_camp
            hide keitaro2 sad6
            show keitaro_camp at p4_4
            show keitaro angry2 at p4_4
            voice audio.keitaro_v_stopit4
            k "You’re all wrong!"

            show keitaro angry1 at p4_4
            voice audio.keitaro_v_hmph1
            k "Yoichi would never do anything like that!"
        "Yoichi is our friend!":
            $ working = True
            $ score_yoichi += 1
            hide keitaro2_camp
            hide keitaro2 sad6
            show keitaro_camp at p4_4
            show keitaro angry1 at p4_4
            voice audio.keitaro_v_stopit4
            k "How can you guys say something like that?!"

            voice audio.keitaro_v_hmph1
            k "Yoichi is our friend!"
        "He already said he didn't do it!":
            $ working = True
            hide keitaro2_camp
            hide keitaro2 sad6
            show keitaro_camp at p4_4
            show keitaro angry1 at p4_4
            voice audio.keitaro_v_stopit4
            k "He already said he didn’t do it! What’s wrong with you guys?!"
        "He was just standing up for me!":
            $ working = True
            $ score_yoichi += 2
            hide keitaro2_camp
            hide keitaro2 sad6
            show keitaro_camp at p4_4
            show keitaro angry1 at p4_4
            voice audio.keitaro_v_stopit1
            k "Yoichi was just standing up for me!"

            voice audio.keitaro_v_hmph1
            k "How can you be all so cruel to him?!"
    show hiro talking3 at p4_3
    voice audio.hiro_v_keitaro9
    hi "Let’s be real here for a second, Keitaro—"

    hide hunter2_camp
    hide hunter2 sad1
    show hunter_camp at p4_2
    show hunter talking1 at p4_2
    voice audio.hunter_v_wait3
    hu "W-Wait…!"

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p4_2
    show hunter2 talking2 at p4_2
    hu "Before we keep pointing our fingers at Yoichi, can we just sit down and think about what happened?"

    voice audio.hunter_v_thinking2
    hu "I know Yoichi can be very mischievous… But Keitaro has a point!"

    show hunter2 talking3 at p4_2
    voice audio.hunter_v_unsure2
    hu "If he really pulled that prank, do you think he would have stood up to the scoutmasters the way that he did?"

    show hunter2 talking2 at p4_2
    voice audio.hunter_v_conjunction2c
    hu "Actually… I think he was trying to take the blame… but unfortunately, it didn’t work out when his dog showed up and threatened Sir Goro…"
    hu "I think we can all agree that Yoichi would never do something that would cause trouble for himself or his friends like that…"

    show hiro angry1 at p4_3
    voice audio.hiro_v_question2
    hi "How can you defend him too, Hunter?! Didn’t he bully you during your first few weeks here at camp?! "

    show hunter2 sigh2 at p4_2
    voice audio.hunter_v_agree1a
    hu "That may be true, but that also means that I've noticed how much he’s changed since then."

    show hunter2 talking1 at p4_2
    hu "Yoichi has been trying his hardest to be better ever since we all became friends, so we can’t start doubting him now."

    show hunter2 confused3 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "And besides, friends stick up for each other, don’t they?"

    voice audio.hunter_v_err1a2
    hu "I don’t want either Keitaro or Yoichi to get kicked out of camp. They both have become very important to me. And I’m sure you feel the same, Hiro…"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_3
    show hiro2 confused2 at p4_3
    hi "..."

    hide keitaro_camp
    hide keitaro angry1
    show keitaro2_camp at p4_4
    show keitaro2 sad2 at p4_4
    voice audio.keitaro_v_hunter5
    k "Hunter…"

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p4_3
    show hiro talking1 at p4_3
    voice audio.hiro_v_well2
    hi "W-Well, even if that’s true, then who else could have taken the photo?!"

    show hunter2 talking3 at p4_2
    voice audio.hunter_v_unsure1
    hu "I’m not sure, but I do have an idea…"

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_doubt1
    n "Really? Who do you think could have done something like that to Keitaro?"

    show hunter2 talking1 at p4_2
    voice audio.hunter_v_confident1
    hu "There really isn’t anyone else who could have done it but Taiga."

    show natsumi confused1 at p4_1
    voice audio.natsumi_v_confused1a
    n "B-But didn’t Taiga say just yesterday that he’s friends with us now? Why would he do it?"

    show hunter2 talking2 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "W-Well, the moment I saw Taiga leaving our tent, I wondered if he was up to something…"

    show hunter2 talking1 at p4_2
    hu "Plus he says he’s our friend, but he’s been avoiding us this whole beach trip."

    hide hunter2_camp
    hide hunter2 talking1
    show hunter_camp at p4_2
    show hunter thinking2 at p4_2
    voice audio.hunter_v_unsure5
    hu "I think he might really just be pretending to get along with us…"

    show keitaro2 confused2 at p4_4
    voice audio.keitaro_v_worry2a
    k "W-Why would Taiga do that…?"

    show hunter talking1 at p4_2
    voice audio.hunter_v_doubt3
    hu "I know you’re confused, Keitaro… But I bet he’s still trying to get revenge for the sportsfest."


    hu "I hate to say it, but I don’t think Taiga would have changed that much in such a short amount of time."

    hide natsumi_camp
    hide natsumi confused1
    show natsumi2_camp at p4_1
    show natsumi2 thinking2 at p4_1
    voice audio.natsumi_v_thinking1
    n "Hmmm… You might have a point, Hunter."

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p4_1
    show natsumi talking3 at p4_1
    voice audio.natsumi_v_unsure1
    n "Taiga has stirred up trouble before… But I had hoped he’d moved past all of that…"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p4_3
    show hiro2 confused1 at p4_3
    voice audio.hiro_v_hey1
    hi "If you’re so sure about this, why didn’t you bring this up to the scoutmasters before, Hunter?"

    show hunter talking2 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "I don’t really have any proof… I just thought about how some things didn’t quite add up, after all…"

    show hunter talking1 at p4_2
    hu "Making random accusations and pointing fingers will only make Sir Goro more furious…"

    voice audio.hunter_v_confident2
    hu "Besides, after what happened a while ago, I bet they wouldn’t have listened to us anyway."

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_agree3a
    n "You’re right, Hunter… I doubt the scoutmasters would be able to judge this situation properly."

    voice audio.natsumi_v_doubt3
    n "It’s best that we follow their orders for now and wait for them to calm down."

    show hiro2 sigh3 at p4_3
    voice audio.hiro_v_sigh1
    hi "*sigh* I guess we don’t have a choice, huh?"

    show natsumi talking4 at p4_1
    voice audio.natsumi_v_idea1
    n "For now, we need to get packed up and take down this tent as soon as possible before they get any angrier at us."

    show hunter confused3 at p4_2
    voice audio.hunter_v_keitaro2
    hu "Keitaro, could you pack up Yoichi’s stuff?"

    show keitaro2 sad2 at p4_4
    voice audio.keitaro_v_agree5c
    k "Alright…"

    scene cg black with fade
    k "{i}Hiro was really angry with Yoichi… I've never seen him explode like that before...{/i}"
    k "{i}At least Hunter was able to calm him down... I know everyone was worried about me, but it really isn't Yoichi's fault... {/i}"
    k "{i}Though I wonder if what they said about Taiga could be true... I admit that I can't think of anyone else who would have a motive...{/i}"
    k "{i}Even with all of Hiro's suspicions, there’s really no way that Yoichi could have been the one to take that picture!{/i}"
    $ renpy.pause (1.0, hard=True)
    k "{i}But despite all of these things going at once, there's one thing that makes me worry the most...{/i}"
    k "{i}Yoichi…{/i}"
    k "{i}Are you and Yuki safe out there..?{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_beach2_day
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show keitaro_camp at center
    show keitaro sad4 at center

    k "Alright… that should be all of Yoichi’s things…"

    hide keitaro_camp
    hide keitaro sad4
    show keitaro2_camp at center
    show keitaro2 sigh3 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* I wonder if he and Yuki are alright..."

    show keitaro2 sad1 at center
    k "..."

    show keitaro2_camp at left2
    show keitaro2 sad1 at left2
    with move

    show hiro2_camp at right2
    show hiro2 serious1 at right2
    with dissolve

    hi "..."

    show hiro2 sad4 at right2
    voice audio.hiro_v_keitaro10
    hi "Hey, Keitaro…"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at left2
    show keitaro sad1 at left2
    voice audio.keitaro_v_oh4
    k "O-Oh, Hiro."

    voice audio.hiro_v_thinking1
    hi "You done packing…?"

    voice audio.keitaro_v_agree4a
    k "Y-Yeah…"

    show hiro2 talking3 at right2
    voice audio.hiro_v_compassion1a
    hi "Y-You’re still worried about Yoichi, aren’t you?"

    hide keitaro_camp
    hide keitaro sad1
    show keitaro2_camp at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking2
    k "Umm…"

    show hiro2 sad2 at right2
    voice audio.hiro_v_compassion2
    hi "It’s alright. I’m not mad anymore."

    show hiro2 talking3 at right2
    voice audio.hiro_v_apology2
    hi "I’ve been thinking about what Hunter said… Maybe I was too hard on you a while ago… So I wanna apologize for that."

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_compassion11
    k "It’s alright, Hiro. I know you’re only worried about me, after all…"

    voice audio.keitaro_v_well2
    k "If I only stayed quiet and didn't take the blame for the picture, things could've turned out differently… like you said…"

    show hiro2 sad2 at right2
    voice audio.hiro_v_thinking1
    hi "S-Still... it was wrong of me to lecture you like that, anyways… I knew why you had to do that…"

    voice audio.hiro_v_but1b
    hi "But… I just don’t want my best friend to be in so much trouble, you know?"

    show hiro2 talking1 at right2
    voice audio.hiro_v_well2
    hi "I know Yoichi means a lot to you, so I’ll do my best to try and understand him better. "


    hi "But next time, don’t make any more rash decisions, alright…? "

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left2
    show keitaro sad2 at left2
    voice audio.keitaro_v_agree5c
    k "O-Okay, Hiro…"

    show hiro2 talking1 at right2
    voice audio.hiro_v_conjunction2
    hi "Anyway, we’ve already finished taking down the tents over here. We’re just waiting for the scoutmasters to give us orders."
    hi "I’ll just have to tell Bro-Aiden that we’re all set—"

    show keitaro_camp at left
    show keitaro sad2 at left
    show hiro2_camp at center
    show hiro2 serious1 at center
    with move

    show natsumi_camp at right
    show natsumi talking4 at right
    with dissolve

    voice audio.natsumi_v_hiro1
    n "Hiro! Sorry for interrupting, but could you please help me out with the cleanup? We can’t afford to get scolded again if we leave this place dirty."

    hide hiro2_camp
    hide hiro2 serious1
    show hiro_camp at center
    show hiro talking2 at center
    voice audio.hiro_v_agree3g
    hi "Ah, sure! I’ll be right there."

    show hiro compassion2 at center
    voice audio.hiro_v_keitaro4
    hi "Keitaro, can you go tell Bro-Aiden the tents are down for me?"

    show keitaro talking1 at left
    voice audio.keitaro_v_sure2
    k "Sure, Hiro."

    show hiro talking1 at center
    voice audio.hiro_v_gratitude2
    hi "Thanks! I’m counting on you!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_beach_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show keitaro2_camp at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… Where’s Sir Aiden…?"

    voice audio.goro_v_disagree2c
    g "It’s dangerous! What if that wild animal had hurt someone in this camp for real?!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show keitaro2 confused2 at center
    voice audio.keitaro_v_surprised6
    k "H-Huh…?"

    hide keitaro2_camp
    hide keitaro2 confused2
    with dissolve

    show yoshinori2_camp at left
    show yoshinori2 worry2 at left
    show goro2_camp at center
    show goro2 angry1 at center
    show yuri_camp at right
    show yuri worry1 at right
    with dissolve

    k "...!"

    play music where_am_i loop
    show yoshinori2 angry2 at left
    voice audio.yoshinori_v_apology1
    yo "I will take full responsibility for what happened, sir!"

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at left
    show yoshinori sad1 at left
    voice audio.yoshinori_v_but2
    yo "But please, let’s not leave without Yoichi… "

    show yoshinori sad6 at left
    yo "Let me at least try to go look for him. You don’t have to do anything. And I can bring Aiden to help me out."

    show goro2 angry2 at center
    voice audio.goro_v_insult4b
    g "No! That boy showed the utmost disrespect to me when I was merely trying to lecture him! Not to mention that I was almost attacked by his dog!"

    show goro2 angry8 at center
    g "If that boy is capable of running away like that, he should be brave enough to face the consequences!"

    hide yoshinori_camp
    hide yoshinori sad6
    show yoshinori2_camp at left
    show yoshinori2 angry4 at left
    voice audio.yoshinori_v_goro7
    yo "But sir!"

    show goro2 angry5 at center
    voice audio.goro_v_rage1a
    g "Enough! Don’t raise your voice at me, Yoshinori. Don’t think I forgot that you permitted that boy to keep that wild animal here in the first place."

    hide goro2_camp
    hide goro2 angry5
    show goro_camp at center
    show goro angry10 at center
    voice audio.goro_v_insult3a
    g "This is why your scouts keep disrespecting you! You’re spoiling them too much!"

    show yuri angry3 at right
    voice audio.yuri_v_goro1c
    yu "Dad, wait...! Can’t we at least wait for Yoichi to come back? "
    yu "We can’t just go back to camp and leave him out there in the woods! What if something bad were to happen to him?"

    show goro angry6 at center
    voice audio.goro_v_cocky1
    g "Tch…"

    show yuri worry3 at right
    voice audio.yuri_v_goro4c
    yu "Dad, please… "

    show goro angry7 at center
    g "..."

    show goro sigh2 at center
    voice audio.goro_v_agree3a
    g "Fine. We’ll wait until everyone has finished packing up. If he’s not back by then, we leave immediately."

    show goro angry8 at center

    g "And don’t think I’ll go easy on that boy once he returns. I’ll make sure he receives proper punishment for his insolence and insubordination. "

    show yoshinori2 worry2 at left
    voice audio.yoshinori_v_thinking2
    yo "But can I at least look for him, sir?"

    show goro talking8 at center
    voice audio.goro_v_disagree2b
    g "I said, we wait. That’s my final decision. Disregard my orders and I’ll have that boy expelled as well. "

    show yoshinori2 talking2 at left
    voice audio.yoshinori_v_goro8
    yo "S-Sir! You can’t–"

    hide goro_camp
    hide goro talking8
    with dissolve

    show yoshinori2_camp at left2
    show yoshinori2 talking2 at left2
    show yuri_camp at right2
    show yuri worry3 at right2
    with move

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at left2
    show yoshinori tired3 at left2
    yo "..."

    show yuri sad2 at right2
    voice audio.yuri_v_apology3
    yu "I’m sorry, Yoshi…"

    show yoshinori sad1 at left2
    voice audio.yoshinori_v_gratitude2
    yo "Don’t apologize, Yuri… You tried your best to convince your dad, after all…"

    show yoshinori sad2 at left2
    voice audio.yoshinori_v_sigh1
    yo "But I just can’t help but worry for Yoichi… "
    yo "I know he’s a very instinctive guy and he knows his way out there in the wild more than anyone else here…"

    show yoshinori sad1 at left2
    voice audio.yoshinori_v_but2
    yo "But he’s not the kind of guy who will come back with his tail between his legs…"

    voice audio.yoshinori_v_sigh1
    yo "I’m sure that he hasn't come back on purpose… He must be scared of what Sir Goro might do to Yuki if he does…"

    show yuri worry2 at right2
    voice audio.yuri_v_agree1d3
    yu "I get what you mean, Yoshi… Dad can get unreasonable when he’s angry…"

    show yoshinori talking5 at left2
    voice audio.yoshinori_v_thinking1
    yo "That’s why I wanted to search for him myself, I was hoping to convince him to come back here and make him apologize to Sir Goro…"

    voice audio.yoshinori_v_conjunction2a
    yo "Maybe if I could find him, we could settle this once and for all…"

    hide yoshinori_camp
    hide yoshinori talking5
    show yoshinori2_camp at left2
    show yoshinori2 worry2 at left2
    voice audio.yoshinori_v_conjunction6a
    yo "But then, if I decide to go out there… Sir Goro might really expel Yoichi."

    hide yoshinori2_camp
    hide yoshinori2 worry2
    show yoshinori_camp at left2
    show yoshinori sad2 at left2
    yo "There would be nowhere else for him to go… I can’t bear to think of what would happen to him…"

    show yuri sad3 at right2
    voice audio.yuri_v_yoshinori6
    yu "Yoshi…"

    show yoshinori sad6 at left2
    voice audio.yoshinori_v_sad1
    yo "I was the one who let Keitaro bring that camera, even though it was against the rules…"

    voice audio.yoshinori_v_sigh1
    yo "I allowed Yoichi to keep Yuki, even if she was a threat…"

    show yoshinori sad5 at left2
    voice audio.yoshinori_v_question1
    yo "I’m such a failure, Yuri… Two of my precious campers are in trouble because of me…"

    show yuri worry3 at right2
    voice audio.yuri_v_yoshinori6
    yu "Don’t say that, Yoshi… You only allowed them to do that because you knew that’s what would make them happy, and you trusted them."

    show yoshinori sad1 at left2
    yo "..."

    show yuri compassion1 at right2
    voice audio.yuri_v_counsel2a
    yu "Cheer up! Let’s just hope Yoichi will come to his senses and return to us safely! I’m sure he’ll make it back on time."

    show yoshinori sigh2 at left2
    voice audio.yoshinori_v_apology1
    yo "I’m sorry, Yuri but… I think I may need some space and time to think more about this…"

    hide yoshinori_camp
    hide yoshinori sigh2
    with dissolve

    show yuri worry2 at right2
    voice audio.yuri_v_yoshinori6
    yu "Yoshi… Don’t be too hard on yourself…"

    hide yuri_camp
    hide yuri worry2
    with dissolve

    show keitaro2_camp at center
    show keitaro2 panic1 at center
    with dissolve

    k "{i}(Oh no… Scoutmaster Yoshi can’t do anything to help…){/i}"
    k "{i}(I can’t just stand here and do nothing too…!){/i}"

    hide keitaro2_camp
    hide keitaro2 panic1
    show keitaro_camp at center
    show keitaro angry3 at center
    k "{i}(I should be the one to look for Yoichi!!){/i}"
    k "{i}(I know I promised Hiro I wouldn’t do anything rash… But there’s so much at stake!){/i}"
    k "{i}(I’m sorry, everyone! But someone has to do this! I‘ll bring Yoichi back as soon as I can!){/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop

    show keitaro_camp at center
    show keitaro worry1 at center
    voice audio.keitaro_v_yoichi5
    k "Yoichi… Come on, where are you…?"

    show keitaro_camp at right2
    show keitaro worry1 at right2
    with move

    show yoichi_camp at left2
    show yoichi angry1 at left2
    with dissolve

    voice audio.yoichi_v_hey1
    yi "Hey!"

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Ah! There you are, Yoichi!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at left2
    show yoichi2 talking3 at left2
    voice audio.yoichi_v_annoyed2
    yi "I thought I smelled you… What are you doing here?"

    show keitaro angry1 at right2
    voice audio.keitaro_v_well2
    k "I came to ask you to come back with me to the campsite! Everyone is worried sick about you!"

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at left2
    show yoichi annoyed1 at left2
    voice audio.yoichi_v_hah2
    yi "Worried? Don’t be stupid! Nobody there gives a crap about me!"

    hide keitaro_camp
    hide keitaro angry1
    show keitaro2_camp at right2
    show keitaro2 worry2 at right2
    voice audio.keitaro_v_rush3c
    k "Come on, Yoichi… At this rate they could expel you too…"

    show yoichi angry3 at left2
    voice audio.yoichi_v_whatever3
    yi "Like I care. I don’t want to be in a place where Yuki can’t live, and where that stupid scoutmaster can just toss us both aside like that!"

    voice audio.yoichi_v_apology6
    yi "I can’t believe we trusted him…"

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_surprised6
    k "Is that why you haven’t come back yet…?"

    hide yoichi_camp
    hide yoichi angry3
    show yoichi2_camp at left2
    show yoichi2 talking3 at left2
    voice audio.yoichi_v_disagree4
    yi "No."

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_yoichi8
    k "Yoichi…"

    show keitaro2 confused2 at right2
    k "W-Where’s Yuki…?"

    show yoichi2 sad3 at left2
    yi "..."

    voice audio.keitaro_v_yoichi5
    k "Yoichi…?"

    show yoichi2 worry2 at left2
    voice audio.yoichi_v_sad6
    yi "I… I can’t find her… She ran away terrified when that idiot scoutmaster yelled at her…"

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at right2
    show keitaro sad4 at right2
    voice audio.keitaro_v_worry2b
    k "Oh no…"

    hide yoichi2_camp
    hide yoichi2 worry2
    show yoichi_camp at left2
    show yoichi annoyed4 at left2
    voice audio.yoichi_v_sigh1
    yi "I’ve been looking for her for hours now, and I can’t even track her scent… She must be really far off…"

    show keitaro worry2 at right2
    k "{i}(Yoichi looks afraid and anxious… I’ve never seen him like this before.){/i}"
    k "{i}(Yuki must really mean the world to him…){/i}"

    show yoichi angry1 at left2
    voice audio.yoichi_v_grr1
    yi "There’s no way I’m going back, not without Yuki!"

    show yoichi angry3 at left2

    yi "You should go back though, Keitaro… They’ll only get angrier once they realize you’re gone too."

    $ shuffle_menu()
    $ working = False
    menu:
        yi "You should go back though, Keitaro… They’ll only get angrier once they realize you’re gone too.{fast}"
        "I'll help you look for Yuki!":
            $ working = True
            $ score_yoichi += 2
            show keitaro talking2 at right2
            voice audio.keitaro_v_rage1
            k "I’ll help you look for Yuki, Yoichi!"

            show keitaro angry1 at right2
            voice audio.keitaro_v_hmph1
            k "I know how much she means to you, and she’s my friend now too!"

            show yoichi annoyed4 at left2
            voice audio.yoichi_v_what3
            yi "What?! You’ll just get into more trouble!"
        "I'm not going anywhere without you!":
            $ working = True
            $ score_yoichi += 1
            show keitaro talking2 at right2
            voice audio.keitaro_v_rage1
            k "I’m not going anywhere without you! "

            show keitaro angry1 at right2
            voice audio.keitaro_v_hmph1
            k "Especially now that I know Yuki is missing!"
        "I don't care if I get expelled!":
            $ working = True
            show keitaro angry1 at right2
            voice audio.keitaro_v_rage1
            k "I don’t care if I get expelled! I’m staying here with you!"

            show yoichi angry3 at left2
            voice audio.yoichi_v_annoyed2
            yi "Tch! You’ll just get into more trouble, you idiot!"
        "Let's go back first and get some help!":
            $ working = True
            $ score_yoichi -= 1
            show keitaro talking2 at right2
            voice audio.keitaro_v_rush1
            k "Let’s go back to the campsite first and ask the scoutmasters to help us look for Yuki!"

            show yoichi angry1 at left2
            voice audio.yoichi_v_unsure1
            yi "Are you freaking stupid?! Those scoutmasters won’t give a crap that Yuki is missing!"
    show yoichi angry1 at left2
    voice audio.yoichi_v_unimpressed2
    yi "I’m the one who got myself into this mess, so you should try and save yourself! "

    voice audio.yoichi_v_annoyed5d1
    yi "Especially now that the old geezer will be focused on looking for me instead of raging over that stupid picture!"

    show keitaro sad2 at right2
    voice audio.keitaro_v_well1
    k "That’s just more of a reason not to leave you, Yoichi…"
    k "You only tried to defend me from Sir Goro, while Yuki did the same for you, after all."

    show keitaro angry1 at right2
    voice audio.keitaro_v_rush3c
    k "The least I can do is to make sure Yuki is safe! So please let me help you find her!"

    show yoichi annoyed2 at left2
    yi "...!"

    hide yoichi_camp
    hide yoichi annoyed2
    show yoichi2_camp at left2
    show yoichi2 confident2 at left2
    voice audio.yoichi_v_hah1
    yi "Heh… You really are an idiot…"

    show keitaro angry3 at right2
    k "..."

    show yoichi2 confident3 at left2
    voice audio.yoichi_v_hehe1
    yi "But I guess that’s what I like about you."

    show keitaro surprised1 at right2
    voice audio.keitaro_v_yoichi3
    k "Yoichi…!"

    hide yoichi2_camp
    hide yoichi2 confident3
    show yoichi_camp at left2
    show yoichi talking5 at left2
    voice audio.yoichi_v_conjunction1a1
    yi "We better get moving then! We’ll have a hard time looking for her if it gets too dark!"
    yi "And don’t you dare slow me down, you got that?!"

    show keitaro_camp at center
    show keitaro smile1 at center
    with move

    voice audio.keitaro_v_agree5a
    k "Y-Yes, Yoichi!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.pause (1.0, hard=True)
    $ time_transition_day_to_sunset()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach2_sunset with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    play bgsound sfxloop_wavesnight loop

    show hunter_camp at right2
    show hunter normal1 at right2
    show natsumi2_camp at left2
    show natsumi2 worry3 at left2
    voice audio.natsumi_v_worry4b
    n "It’s already sunset and Yoichi hasn’t come back yet…"

    show hunter talking2 at right2

    hu "And it looks like all the other campers’ tents are already packed up too…"


    hu "At this rate, the scoutmasters really might leave Yoichi behind…"

    hide natsumi2_camp
    hide natsumi2 worry3
    show natsumi_camp at left2
    show natsumi talking2 at left2

    n "I don’t think the scoutmasters would do something like that, Hunter!"

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at right2
    show hunter2 talking3 at right2
    voice audio.hunter_v_unsure5
    hu "I hope so…"

    show natsumi_camp at center
    show natsumi talking2 at center
    show hunter2_camp at right
    show hunter2 talking3 at right
    with move

    show hiro_camp at left
    show hiro talking1 at left
    with dissolve

    voice audio.hiro_v_greeting1
    hi "Hey, guys! Have you seen Keitaro? I found his stuff but I can’t seem to find him anywhere…"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at center
    show natsumi2 confused2 at center
    voice audio.natsumi_v_doubt1
    n "Huh…? Weren’t you just talking with him an hour ago?"

    voice audio.hiro_v_agree4a
    hi "Yeah, but after I asked him to talk to Bro-Aiden, he disappeared…"

    voice audio.natsumi_v_doubt3
    n "Maybe he’s with the scoutmasters…? You know… to talk about what happened before?"

    show hiro angry1 at left
    voice audio.hiro_v_agree3b
    hi "Alright… Let’s go and ask them!"

    hide hiro_camp
    hide hiro angry1
    hide natsumi2_camp
    hide natsumi2 confused2
    with dissolve

    show hunter2_camp at center
    show hunter2 worry2 at center
    with move

    voice audio.hunter_v_sigh5a3
    hu "I don’t have a good feeling about this…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_beach2_sunset with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    play bgsound sfxloop_wavesnight loop

    show yuri_camp at left
    show yuri worry3 at left
    show yoshinori_camp at center
    show yoshinori sad1 at center
    show aiden_camp at right
    show aiden serious1 at right
    voice audio.yuri_v_ohdear1
    yu "It’s already getting late and it looks like Yoichi really isn’t going to come back…"

    show yoshinori sigh2 at center
    voice audio.yoshinori_v_sigh1
    yo "*sigh* I knew this was going to happen…"

    show yoshinori sad2 at center
    voice audio.yoshinori_v_sad1
    yo "I should’ve gone looking for him when I had the chance… "

    hide aiden_camp
    hide aiden serious1
    show aiden2_camp at right
    show aiden2 talking4 at right
    voice audio.aiden_v_compassion1a
    a "You know you couldn’t have done anything, Yoshi… Gramps has been keeping his eye on you this whole time…"

    show aiden2 talking3 at right
    voice audio.aiden_v_conjunction2a
    a "Besides, I think we can still stall Gramps for a little while longer. There's a reason I didn't take his tent down just yet…"

    show yoshinori talking6 at center
    voice audio.yoshinori_v_gratitude1
    yo "Thanks, Aiden… That will buy us some time. "

    show yuri_camp at p6_1
    show yuri worry3 at p6_1
    show yoshinori_camp at p6_2
    show yoshinori surprised1 at p6_2
    show aiden2_camp at p6_3
    show aiden2 surprised1 at p6_3
    with move

    show hiro_camp at p6_4
    show hiro talking1 at p6_4
    show natsumi_camp at p6_5
    show natsumi confused1 at p6_5
    show hunter_camp at p6_6
    show hunter worry1 at p6_6
    with dissolve

    voice audio.hiro_v_yoshinori1
    hi "Scoutmaster Yoshi…!"

    voice audio.yoshinori_v_surprised4a
    yo "Oh! Hello there, scouts! Have you secured your belongings?"

    show hiro angry1 at p6_4
    voice audio.hiro_v_agree4c
    hi "Yes! But we’re here to ask you something really important!"

    show yoshinori confused3 at p6_2
    voice audio.yoshinori_v_thinking1
    yo "Hmm? What is it? Is something wrong?"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p6_4
    show hiro2 sad4 at p6_4
    voice audio.hiro_v_thinking1
    hi "Umm… Have you guys seen Keitaro? We haven’t seen him for more than an hour now…"

    show natsumi shy2 at p6_5
    voice audio.natsumi_v_unsure1
    n "We thought that Sir Goro might be talking with him…"

    show yuri worry2 at p6_1
    voice audio.yuri_v_disagree3c1
    yu "No, I’m sorry boys, but Dad said he wouldn’t be talking with him until we got back to camp."

    show hiro2 confused1 at p6_4
    voice audio.hiro_v_question1
    hi "Ehh? Then he’s really not here?!"

    show yoshinori confused3 at p6_2
    voice audio.yoshinori_v_worry1b
    yo "Are you all sure that he’s not just walking around the campsite? Where was the last place you saw him?"

    show hiro2 sad4 at p6_4
    voice audio.hiro_v_well1
    hi "W-Well… It was when I asked Keitaro to tell Bro-Aiden that our tent was already packed..."

    show aiden2 confused2 at p6_3
    voice audio.aiden_v_confused1a
    a "Really? Keitaro didn’t come talk to me at all – I just saw that the tents were down, and reported it to Yoshi myself!"

    hide hiro2_camp
    hide hiro2 sad4
    show hiro_camp at p6_4
    show hiro worry1 at p6_4
    voice audio.hiro_v_surprised2a
    hi "Oh no… Don’t tell me… that he went out to look for Yoichi?!"

    hide yoshinori_camp
    hide yoshinori confused3
    show yoshinori2_camp at p6_2
    show yoshinori2 panic2 at p6_2
    voice audio.yoshinori_v_surprised3a
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    yo "W-What?! Oh no… W-We can’t afford to have another missing scout!"
    yo "Could you guys check one more ti—"

    voice audio.goro_v_angry1a
    g "WHAT?! " with vpunch

    show yuri_camp at p7_1d
    show yuri surprised1 at p7_1d
    show yoshinori2_camp at p7_2d
    show yoshinori2 panic2 at p7_2d
    show aiden2_camp at p7_3d
    show aiden2 surprised1 at p7_3d
    show hiro_camp at p7_5d
    show hiro panic1 at p7_5d
    show natsumi_camp at p7_6d
    show natsumi surprised1 at p7_6d
    show hunter_camp at p7_7d
    show hunter worry1 at p7_7d
    with move

    play music where_am_i loop
    show goro2_camp at p7_4d
    show goro2 angry2 at p7_4d
    g "There’s another missing scout?!!" with vpunch

    voice audio.goro_v_annoyed4a
    g "Just what kind of scouts are you raising, Yoshinori?! "
    g "Who ran off this time?! "

    show yuri_camp at p8_1a
    show yuri surprised1 at p8_1a
    show yoshinori2_camp at p8_2a
    show yoshinori2 panic2 at p8_2a
    show aiden2_camp at p8_3a
    show aiden2 surprised1 at p8_3a
    show goro2_camp at p8_4a
    show goro2 angry2 at p8_4a
    show hiro_camp at p8_6a
    show hiro panic1 at p8_6a
    show natsumi_camp at p8_7a
    show natsumi surprised1 at p8_7a
    show hunter_camp at p8_8a
    show hunter worry1 at p8_8a
    with move

    show taiga_camp at p8_5a
    show taiga confident2 at p8_5a
    with dissolve

    voice audio.taiga_v_keitaro1h
    t "It was Keitaro, sir. "

    show taiga confident3 at p8_5a
    voice audio.taiga2_v_swear1b
    t "I saw him run off a while ago into the forest. He must’ve gone out to look for that guy who talked back to you."

    show goro2 surprised4 at p8_4a
    voice audio.goro_v_angry1c
    g "WHAT?! Wasn’t his prank with the photograph already enough?! Now he’s gone and run away as well?!"

    show goro2 angry5 at p8_4a
    voice audio.goro_v_angry5c
    g "That’s it! No more waiting! We’re leaving this instant!!!"

    show hiro panic2 at p8_6a
    voice audio.hiro_v_goro2
    hi "W-We can’t do that, sir! My best friend is—"

    show goro2 angry2 at p8_4a
    voice audio.goro_v_rage1a
    g "SILENCE! NOT ANOTHER WORD FROM YOU OR ELSE I’LL HAVE YOU EXPELLED TOO!" with vpunch

    voice audio.goro_v_rush2a
    g "We’re leaving this place. NOW!"

    hide goro2_camp
    hide goro2 angry2
    with dissolve

    show yuri worry3 at p8_1a
    voice audio.yuri_v_goro7b
    yu "D-Dad! We can’t do that!!"

    hide yuri_camp
    hide yuri worry3
    with dissolve

    show aiden2 sigh1 at p8_3a
    voice audio.aiden_v_worry3c
    a "Oh, man… this is getting worse and worse the longer we stay here…"

    show aiden2_camp at p8_1a
    show aiden2 sad3 at p8_1a
    with move

    voice audio.aiden_v_yoshinori2
    a "I think we really should go now, Yoshi… I’m sure we can look for them when we get back to camp…"

    hide yoshinori2_camp
    hide yoshinori2 panic2
    show yoshinori_camp at p8_2a
    show yoshinori angry5 at p8_2a
    yo "..."

    hide yoshinori_camp
    hide yoshinori angry5
    with moveoutleft

    show aiden2 surprised2 at p8_1a
    voice audio.aiden_v_woah1
    a "W-Whoa!!!"

    hide aiden2_camp
    hide aiden2 surprised2
    show aiden_camp at p8_1a
    show aiden sigh2 at p8_1a
    voice audio.aiden_v_sigh1
    a "*sigh* This has turned into a huge mess…"

    show aiden sad4 at p8_1a
    voice audio.aiden_v_rush2
    a "You guys should get ready to leave now, too… "

    hide aiden_camp
    hide aiden sad4
    with dissolve

    show taiga_camp at p4_1
    show taiga confident2 at p4_1
    show hiro_camp at left1
    show hiro angry1 at left1
    show natsumi_camp at p4_3
    show natsumi angry1 at p4_3
    show hunter_camp at p4_4
    show hunter angry1 at p4_4
    with move

    voice audio.hiro_v_angry3
    hi "WHAT THE HELL, TAIGA?! Why did you have to come in and make things worse?!" with vpunch

    show taiga relief2 at p4_1
    voice audio.taiga2_v_compassion3b
    t "C-Calm down, Hiro! I’m only telling the truth! "

    show hunter worry1 at p4_4
    voice audio.hunter_v_hiro1
    hu "W-Wah! Hiro…!"

    show taiga annoyed1 at p4_1
    voice audio.taiga_v_pain3
    t "Let go of me! You don’t wanna cause any more of a scene, now do you?!"

    show natsumi talking4 at p4_3
    voice audio.natsumi_v_agree3a
    n "T-Taiga’s right! Let’s not make the situation any worse, Hiro!"

    show hiro angry4 at left1
    voice audio.hiro_v_angry3
    hi "Grr…"

    show hiro_camp at p4_2
    show hiro angry4 at p4_2
    with move

    show taiga playful2 at p4_1
    voice audio.taiga_v_goodbye2a
    t "That’s better! We should all treat each other nicely – we’re friends after all~"

    hide taiga_camp
    hide taiga playful2
    with dissolve

    show hiro_camp at left
    show hiro angry1 at left
    show natsumi_camp at center
    show natsumi surprised1 at center
    show hunter_camp at right
    show hunter surprised1 at right
    with move

    voice audio.hiro_v_angry2
    hi "I knew Yoichi was a bad influence! I should have never given him a second chance!"

    voice audio.hiro_v_hmph2
    hi "I look away from Keitaro for just one second and he’s gone!"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at center
    show natsumi2 worry3 at center
    voice audio.natsumi_v_panic1
    n "A-Ah… What should we do, Hiro…?"

    show hiro angry5 at left
    voice audio.hiro_v_ugh2
    hi "I’m going to look for him! Screw that old man!"

    show hiro_camp at left
    show hiro angry5 at left
    show natsumi2_camp at right
    show natsumi2 worry3 at right
    show hunter_camp at center
    show hunter worry1 at center
    with move

    voice audio.hunter_v_disagree3
    hu "Y-You can’t do that, Hiro!"
    hu "We can’t act carelessly right now!"


    hu "Going out there to look for Keitaro and Yoichi will only make Sir Goro angrier at you, and even worse for them!"

    show hunter talking1 at center
    voice audio.hunter_v_well1
    hu "If Keitaro is with Yoichi, then I’m sure he’ll be fine!"

    voice audio.hunter_v_agree3c1
    hu "Let’s just follow the scoutmasters’ orders for now, alright?"

    show hiro angry1 at left
    voice audio.hiro_v_thatsucks3
    hi "Damn it! I knew there was nothing good about being friends with Yoichi!"

    show hiro angry4 at left
    voice audio.hiro_v_angry3
    hi "Grr… Just wait till I get my hands on him… "

    hide natsumi2_camp
    hide natsumi2 worry3
    show natsumi_camp at right
    show natsumi tired1 at right
    voice audio.natsumi_v_hiro5
    n "H-Hiro… Thinking like that isn’t going to help anything…"
    n "We haven’t even heard why they’re doing this in the first place… Let’s at least give them a chance to explain themselves, alright?"

    show hunter compassion1 at center
    voice audio.hunter_v_agree1a
    hu "I agree with Natsumi, Hiro… We’re all friends, aren’t we?"
    show hiro angry5 at left
    voice audio.hiro_v_hmph1
    hi "Hmph!"

    hide hiro_camp
    hide hiro angry5
    with dissolve

    show natsumi_camp at right2
    show natsumi tired1 at right2
    show hunter_camp at left2
    show hunter thinking2 at left2
    with move

    show hunter thinking2 at left2
    hu "..."

    show natsumi confused1 at right2
    n "..."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_tent_sunset with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show goro2_camp at right2
    show goro2 angry2 at right2
    show yuri_camp at left2
    show yuri sad4 at left2
    voice audio.goro_v_request4
    g "Why is this tent not taken down yet?! Didn't I order everything to be taken down already?"

    show yuri panic2 at left2
    voice audio.yuri_v_goro5b
    yu "Dad…! Please calm down already! Your temper isn't going to help us solve anything!"

    voice audio.goro_v_annoyed2c
    g "How am I supposed to calm down when nobody here respects my authority?!"

    show yuri_camp at p4_1
    show yuri panic1 at p4_1
    show goro2_camp at p4_2
    show goro2 angry2 at p4_2
    with move

    show yoshinori2_camp at p4_3
    show yoshinori2 angry2 at p4_3
    show aiden2_camp at p4_4
    show aiden2 surprised1 at p4_4
    with dissolve

    voice audio.yoshinori_v_goro5
    yo "Sir Goro!"

    voice audio.yuri_v_surprised3a2
    yu "Y-Yoshi, Aiden…! I don’t think this is the time to talk to Dad just ye-"

    voice audio.yoshinori_v_angry1
    yo "I’m really concerned about Keitaro and Yoichi! I know you forbade me from searching for them earlier…"

    show yoshinori2 angry4 at p4_3
    voice audio.yoshinori_v_but2
    yo "But if we don’t hurry they could be stranded in the woods for the night!"
    yo "I’m not sure those boys will be properly equipped to handle a night out there! So, will you allow me to start a search now?"

    show goro2 angry2 at p4_2
    voice audio.goro_v_surprised1
    g "You’re still going to bring this up, even when you know this was all caused by YOUR incompetence?!"

    show aiden2 panic1 at p4_4
    voice audio.aiden_v_woah1
    a "W-Whoa, Gramps! Easy! This isn’t Yoshi’s fault!"

    show goro2 annoyed2 at p4_2
    voice audio.goro_v_confused3a
    g "And who asked for your opinion?!"

    voice audio.goro_v_cocky2
    g "I’ve already lost my patience with those two. If they want to hide in the woods, so be it."

    show yoshinori2 panic2 at p4_3
    voice audio.yoshinori_v_goro7
    yo "You can’t possibly be thinking of leaving them behind, sir! That’s outrageous!"

    show yoshinori2 angry2 at p4_3
    yo "I know that Yoichi is quite capable of making his way back to Camp Buddy, but Keitaro isn’t familiar with the area!"

    voice audio.yoshinori_v_conjunction6a
    yo "Even if they are able to regroup, I’m sure the first place they’ll head back to is the beach! What do you think they’ll do when they find out that we’re gone?"

    show yoshinori2 angry4 at p4_3
    voice audio.yoshinori_v_conjunction3a
    yo "The hike is too far to make it from the beach back to camp in the dark. They could really get lost then! "
    yo "We can’t just let two scouts go missing, especially after the incident last year!"

    show yoshinori2 angry5 at p4_3
    voice audio.yoshinori_v_request2
    yo "Don’t you think that two missing scouts will only add to the damaged reputation of the camp?"

    show goro2 angry8 at p4_2
    voice audio.goro_v_request4
    g "I’ve already made my decision. You three will do nothing to help those two!"
    g "They’ve dug themselves into this hole, so now it’s only fair that they accept the consequences."

    show yuri surprised3 at p4_1
    show goro2 surprised1 at p4_2
    hide yoshinori2_camp
    hide yoshinori2 angry5
    show yoshinori_camp at p4_3
    show yoshinori angry4 at p4_3
    show aiden2 surprised4 at p4_4
    voice audio.yoshinori_v_annoyed2
    yo "I can’t take this anymore! You may refuse to see how serious this is, but didn’t you just hear what I said?!" with vpunch

    hide yoshinori_camp
    hide yoshinori angry4
    show yoshinori2_camp at p4_3
    show yoshinori2 panic2 at p4_3
    voice audio.yoshinori_v_angry1
    yo "We have two missing scouts! Is that not clear enough for you?!"
    yo "Whether or not you believe they’re delinquents doesn’t matter – their safety is much more important."

    show yoshinori2 angry4 at p4_3
    voice audio.yoshinori_v_goro5
    yo "I’m going to search for them. I don’t need your approval to do what I know is right!"

    show goro2 angry5 at p4_2
    voice audio.goro_v_yoshinori1
    g "Yoshinori! Don’t you dare walk away from me!"

    hide yoshinori2_camp
    hide yoshinori2 angry4
    with dissolve

    show yuri_camp at left
    show yuri surprised3 at left
    show goro2_camp at center
    show goro2 angry2 at center
    show aiden2_camp at right
    show aiden2 surprised4 at right
    with move

    voice audio.goro_v_annoyed2c
    g "Yoshinori! Get back here!"
    g "Will one of you two stop him?! He doesn’t listen to a word I say!"

    show aiden2 tired1 at right
    voice audio.aiden_v_disagree2
    a "You’re the one who’s not listening, Gramps."
    a "Be grateful that Yoshi is brave enough to do what you should have done."

    show aiden2 tired2 at right
    voice audio.aiden_v_thinking1
    a "I can’t believe that you would really risk the safety of two campers just for your own pride…"
    a "I’m going to help Yoshi. Maybe while we’re gone, you’ll come to your senses."

    hide aiden2_camp
    hide aiden2 tired2
    with dissolve

    show yuri_camp at left2
    show yuri surprised3 at left2
    show goro2_camp at right2
    show goro2 angry8 at right2
    with move

    voice audio.goro_v_angry7c
    g "It’s no wonder this whole damn place is falling apart! "

    show yuri sad4 at left2
    voice audio.yuri_v_goro1c
    yu "Dad… Do you really not see what’s going on here?"

    show goro2 worry2 at right2
    voice audio.goro_v_yuri5
    g "Yuri… you too?"

    show yuri sad3 at left2
    voice audio.yuri_v_apology3
    yu "I’m sorry Dad, but it’s just not right…"
    yu "You know how much Yoshi looks up to you… And yet you continue to fall further and further down this path of anger…"
    g "..."

    show yuri sigh2 at left2
    voice audio.yuri_v_sigh1
    yu "All of this…? Over a silly picture?"
    yu "When did you become so cruel…?"

    show goro2 angry4 at right2
    voice audio.goro_v_angry2b
    g "Now don’t you test my patience too, Yuri."
    g "Let them search all they want, but I will not stay here and wait for them."
    g "We have already packed up. I will not stay here for another night."

    show goro2 angry2 at right2
    voice audio.goro_v_rush2b
    g "We’re leaving this place now, with or without them. And that’s final!"

    hide goro2_camp
    hide goro2 angry2
    with dissolve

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

    scene bg_forest_night with fade
    $ location = location_forest
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop
    play bgsound night loop

    show yoichi_camp at left2
    show yoichi panic1 at left2
    show keitaro_camp at right2
    show keitaro thinking2 at right2
    k "..."

    show keitaro talking2 at right2
    voice audio.keitaro_v_yoichi5
    k "Yoichi, it’s already dark… Maybe we should wait and continue searching in the morning, when it’s light out?"

    show yoichi annoyed1 at left2
    voice audio.yoichi_v_disagree2
    yi "No! I won’t stop until I find her. This is why I told you not to come with me. "

    show yoichi angry1 at left2
    voice audio.yoichi_v_yuki3c
    yi "YUKI!!! WHERE ARE YOU?!"

    show keitaro worry2 at right2
    k "..."
    k "{i}(The guys back at the beach are probably worried sick…){/i}"
    k "{i}(I'm not even sure if they're still back there... They were already finished packing up before I left... I just hope that Scoutmaster Yoshi stopped them from leaving somehow…){/i}"
    k "{i}(If not, then thanks to the picture and the two of us going missing, we might really get expelled when we get back...){/i}"

    show keitaro confused2 at right2
    k "{i}(But it doesn’t matter right now! I can’t leave Yoichi like this!){/i}"
    k "{i}(I need to make sure we find Yuki together!){/i}"

    show yoichi panic2 at left2
    voice audio.yoichi_v_angry1
    yi "Damn it!! Where the hell did she go?!" with vpunch

    hide keitaro_camp
    hide keitaro confused2
    show keitaro2_camp at right2
    show keitaro2 worry3 at right2
    voice audio.keitaro_v_yoichi5
    k "Y-Yoichi… Try to calm down a little…"

    show yoichi angry1 at left2
    voice audio.yoichi_v_confused1
    yi "How am I supposed to calm down?! What if something happened to her?!"

    hide keitaro2_camp
    hide keitaro2 worry3
    show keitaro_camp at right2
    show keitaro worry2 at right2
    k "{i}(It really worries me to see Yoichi upset like this...){/i}"
    k "{i}(I understand now what Scoutmaster Yoshi meant when he said Yoichi isn’t as strong as he seems…){/i}"
    k "{i}(At times like this, Yoichi needs someone he can depend on!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(At times like this, Yoichi needs someone he can depend on!){fast}{/i}"
        "Let me sniff her scent myself.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro confused3 at right2
            voice audio.keitaro_v_thinking3
            k "How about I try sniffing her scent?"

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at left2
            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_what3
            yi "What?! Your nose doesn’t work like mine, stupid!"

            hide keitaro_camp
            hide keitaro confused3
            show keitaro2_camp at right2
            show keitaro2 sad4 at right2
            voice audio.keitaro_v_but2
            k "But we really don’t have any leads right now…"

            show yoichi2 angry1 at left2
            voice audio.yoichi_v_grr2
            yi "I’ve been trying to find her scent all day, but I haven’t found anything!"

            hide keitaro2_camp
            hide keitaro2 sad4
            show keitaro_camp at right2
            show keitaro worry1 at right2
            voice audio.keitaro_v_thinking5a
            k "Try taking a deep breath first, Yoichi..."
        "Try sniffing her scent again, Yoichi.":
            $ working = True
            show keitaro confused3 at right2
            voice audio.keitaro_v_thinking3
            k "Try sniffing her scent again, Yoichi."

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at left2
            show yoichi2 angry1 at left2
            voice audio.yoichi_v_grr2
            yi "I’ve been trying to find her scent all day, but I haven’t found anything!"

            show keitaro worry1 at right2
            voice audio.keitaro_v_thinking5a
            k "Try taking a deep breath first, Yoichi..."
        "We shouldn't lose our focus.":
            $ working = True
            $ score_yoichi += 1
            show keitaro sad5 at right2
            voice audio.keitaro_v_yoichi4
            k "We won’t be able to find her if we lose our focus, Yoichi."

            show keitaro confused3 at right2
            voice audio.keitaro_v_letssee1
            k "How about you try and track her scent once more?"

            show yoichi sad2 at left2
            voice audio.yoichi_v_annoyed5b1
            yi "I can only smell her when she’s nearby..."

            show keitaro worry1 at right2
            voice audio.keitaro_v_thinking5a
            k "Take a deep breath first, Yoichi… Focus only on how you remember Yuki smells."
        "Yuki is counting on us.":
            $ working = True
            $ score_yoichi += 2
            show keitaro angry1 at right2
            voice audio.keitaro_v_yoichi1
            k "Yuki is counting on us, Yoichi! We can’t panic at a time like this."

            show keitaro angry2 at right2
            voice audio.keitaro_v_well1
            k "Besides, Yuki is a strong girl, isn’t she? I’m sure she’s safe!"

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at left2
            show yoichi2 worry2 at left2
            voice audio.yoichi_v_but1a
            yi "Y-Yeah, but…"

            show keitaro talking1 at right2
            voice audio.keitaro_v_rush3b
            k "We won’t be able to find her if we lose our focus."

            hide yoichi2_camp
            hide yoichi2 worry2
            show yoichi_camp at left2
            show yoichi angry1 at left2
            voice audio.yoichi_v_annoyed5b1
            yi "I’ve been trying to track her scent all day… but everything smells the same…"

            voice audio.keitaro_v_thinking5a
            k "Take a deep breath first, Yoichi…. then try it again. Focus only on how you remember Yuki smells."

    hide yoichi_camp
    hide yoichi sad2
    hide yoichi angry1
    show yoichi2_camp at left2
    show yoichi2 angry3 at left2
    yi "..."

    show yoichi2 sniff1 at left2
    voice audio.yoichi_v_sniff1
    yi "*sniff*"

    show yoichi2 talking1 at left2
    voice audio.yoichi_v_thinking1
    yi "I… I smell something…"

    show keitaro surprised2 at right2
    voice audio.keitaro_v_doubt1
    k "R-Really?! That’s great!"

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at left2
    show yoichi talking5 at left2

    yi "Y-Yeah! It’s faint but… I think it’s coming from this way!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_forest_night with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music winter_wolf_slow loop

    show yoichi_camp at left2
    show yoichi surprised1 at left2
    show keitaro_camp at right2
    show keitaro surprised1 at right2
    voice audio.yoichi_v_agree9a1
    yi "That's definitely Yuki’s scent I'm smelling here!"

    show yoichi worry2 at left2
    voice audio.yoichi_v_thinking1
    yi "But I don’t hear any movement nearby…"

    show keitaro surprised2 at right2
    voice audio.keitaro_v_yoichi7
    k "Y-Yoichi! Look at that!"

    show cg_fade at truecenter
    show fx_yoichi5 at fx_pos with Dissolve(0.25)
    voice audio.yoichi_v_question1b3
    yi "T-That’s Yuki’s collar! "

    voice audio.keitaro_v_worry2a
    k "S-She must’ve gotten stuck in this bush while she was running away…"

    voice audio.yoichi_v_thinking2
    yi "So this is what I smelt a while ago…"

    voice audio.keitaro_v_well2
    k "But this is great! That means she must be somewhere nearby! "
    k "And if you look at it closely, the grass on these bushes are all flattened down. Maybe this is the way she went!"

    voice audio.yoichi_v_rush4e
    yi "Let’s go then!!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    play sound forestrunning
    $ renpy.pause (2.0, hard=True)
    $ renpy.music.stop(channel='sound', fadeout = 0.0)

    scene bg_forest_night with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music winter_wolf_slow loop

    show yoichi_camp at left2
    show yoichi normal1 at left2
    show keitaro_camp at right2
    show keitaro sad2 at right2
    voice audio.keitaro_v_thinking5a
    k "The trail ends here, Yoichi…"
    k "You think Yuki is around here?"

    show yoichi talking5 at left2
    voice audio.yoichi_v_agree9c
    yi "Yeah I’m sure she’s somewhere close! Her scent is getting a lot stronger! "

    show yoichi talking1 at left2

    yi "*whistles*"

    show yoichi angry1 at left2
    voice audio.yoichi_v_yuki3b
    yi "YUKI!!! Are you here, girl?!"

    play sound howlweak
    show keitaro surprised1 at right2
    show yoichi surprised1 at left2
    yi "...!"

    show keitaro talking2 at right2
    voice audio.keitaro_v_yuki4
    k "That sounds like Yuki!"

    show yoichi talking2 at left2
    voice audio.yoichi_v_confused1
    yi "It’s coming from that cave over there!"

    show yoichi_camp at left
    show yoichi talking2 at left
    with move

    show keitaro surprised2 at right2
    voice audio.keitaro_v_wait3
    k "W-Wait, Yoichi! We can’t just go inside that cave…"
    k "Can’t we just keep calling her from here and wait for her to come to us?"

    show yoichi angry1 at left
    voice audio.yoichi_v_what2
    yi "If she’s alright, she would’ve come out here already!"

    show keitaro worry1 at right2
    voice audio.keitaro_v_worry3a
    k "B-But are you sure it’s safe to go in there? It looks really dark and dangerous inside…"

    voice audio.yoichi_v_grr1
    yi "That’s exactly why we should go in there! Yuki could be in trouble!"

    show yoichi annoyed1 at left
    voice audio.yoichi_v_apology6
    yi "Just stay here and wait outside if you’re scared!"

    show keitaro panic2 at right2
    voice audio.keitaro_v_aah2
    k "Ah..! No, Yoichi! I’d rather stick with you."

    show yoichi angry6 at left
    voice audio.yoichi_v_rush1
    yi "Let’s go then! We can’t keep Yuki waiting! "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_cave_dark with fade
    $ location = location_cave
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound cavedrip loop

    show yoichi_camp at left2
    show yoichi worry1 at left2
    show keitaro_camp at right2
    show keitaro worry2 at right2
    voice audio.keitaro_v_worry2b
    k "I knew it… I-It’s so dark in here… I can’t see a thing…"

    show yoichi talking2 at left2
    voice audio.yoichi_v_yuki1b
    yi "Yuki! Are you here, girl?"

    y "*bark*"

    show yoichi talking1 at left2
    voice audio.yoichi_v_celebrate4a
    yi "Just wait there, Yuki! I’m coming for you!"

    hide yoichi_camp
    hide yoichi talking1
    with moveoutleft

    show keitaro talking2 at right2
    voice audio.keitaro_v_yoichi1
    k "S-Slow down, Yoichi!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_cave_dark with fade
    $ location = location_cave
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound cavedrip loop

    show keitaro2_camp at p5_1
    show keitaro2 tired1 at p5_1
    show yoichi_camp at p5_5
    show yoichi worry1 at p5_5
    voice audio.keitaro_v_pant1b
    k "*pant* *pant* I almost lost track of you, Yoichi…"

    voice audio.keitaro_v_relief4
    k "Thank goodness there’s some light in this part…"

    show keitaro2_camp at left2
    show keitaro2 confused2 at left2
    show yoichi_camp at right2
    show yoichi worry1 at right2
    with move

    voice audio.keitaro_v_yoichi5
    k "…Yoichi?"

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at left2
    show keitaro surprised2 at left2
    k "...!"

    show keitaro_camp at left
    show keitaro surprised2 at left
    show yoichi_camp at center
    show yoichi worry1 at center
    with move

    show yuki_nocollar at right
    show yuki whimper at right
    with dissolve

    voice audio.yuki_v_whimper2
    y "*whimper*"

    show keitaro worry3 at left
    voice audio.keitaro_v_worry2b
    k "Yuki! Oh no… Is she alright…?"

    show yoichi talking3 at center
    voice audio.yoichi_v_agree9c
    yi "She’s fine… Just a little scratch, is all… "

    hide keitaro_camp
    hide keitaro worry3
    show keitaro2_camp at left
    show keitaro2 sad2 at left
    voice audio.keitaro_v_thinking5a
    k "Why does she look so weak, Yoichi…?"

    show yoichi sad2 at center
    voice audio.yoichi_v_sigh1
    yi "She’s not…. She’s just still scared from what happened before…"

    hide yoichi_camp
    hide yoichi sad2
    show yoichi2_camp at center
    show yoichi2 sad3 at center
    voice audio.yoichi_v_yuki3f
    yi "I’m so glad I found you, Yuki…"


    yi "I thought I had lost you…"

    voice audio.yuki_v_whimper1
    y "*whimpers*"

    show yoichi2 angry1 at center
    voice audio.yoichi_v_apology2
    yi "Why did you run away in the first place, girl? I was so worried, you know!"

    show yoichi2 worry2 at center
    voice audio.yoichi_v_confused1
    yi "You must’ve scratched your paw on that bush, huh?"

    show yuki normal at right
    voice audio.yuki_v_bark3
    y "*bark*"

    voice audio.yoichi_v_sigh1
    yi "No wonder I couldn’t find your scent… You were hiding in this cave..."

    voice audio.yoichi_v_hah1
    yi "Heh… You also dropped your collar on your way here, you dummy."

    hide yuki_nocollar
    hide yuki normal
    show yuki_normal at right
    show yuki normal at right
    with dissolve

    hide yoichi2_camp
    hide yoichi2 worry2
    show yoichi_camp at center
    show yoichi talking2 at center
    voice audio.yoichi_v_hehe6
    yi "There we go! Good as new!"

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left
    show keitaro relief1 at left
    k "{i}(Yoichi…){/i}"
    k "{i}(This is the first time I’ve heard him talk so sincerely…){/i}"

    show keitaro compassion2 at left
    k "{i}(He’s really not holding back right now…){/i}"

    show yoichi smile1 at center
    voice audio.yoichi_v_compassion1b
    yi "It's alright, girl... I'm here... We don’t have to go anywhere…"
    k "{i}(Yoichi obviously doesn’t want to leave… But I don’t think we should stay out here either… What should we do?){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Yoichi obviously doesn’t want to leave… But I don’t think we should stay out here either… What should we do?){fast}{/i}"
        "Tend to Yuki's injury.":
            $ working = True
            $ score_yoichi += 2
            hide keitaro_camp
            hide keitaro compassion2
            show keitaro2_camp at left
            show keitaro2 talking2 at left
            voice audio.keitaro_v_well2
            k "We can’t let Yuki walk with us on our way back to camp…"

            show keitaro2 talking3 at left
            voice audio.keitaro_v_unsure1
            k "We should stay until her injury heals up…"

            hide yoichi_camp
            hide yoichi smile1
            show yoichi2_camp at center
            show yoichi2 confused3 at center
            voice audio.yoichi_v_thinking2
            yi "You know you can just go back to camp now… You can leave Yuki to me…"

            hide keitaro2_camp
            hide keitaro2 talking3
            show keitaro_camp at left
            show keitaro angry1 at left
            voice audio.keitaro_v_disagree2
            k "No, I’m staying here with you two! "

            show yoichi2 worry2 at center
            voice audio.yoichi_v_keitaro14
            yi "Keitaro…"

            show keitaro compassion3 at left
            voice audio.keitaro_v_laugh4
            k "I’ll try and set us up a campfire, alright?"
        "Stay the night.":
            $ working = True
            $ score_yoichi += 1
            hide keitaro_camp
            hide keitaro compassion2
            show keitaro2_camp at left
            show keitaro2 worry3 at left
            voice audio.keitaro_v_thinking1
            k "I guess it is too late to go back to camp tonight… "

            show keitaro2 thinking1 at left
            voice audio.keitaro_v_unsure1
            k "It might be best if we spend the night here."

            hide yoichi_camp
            hide yoichi smile1
            show yoichi2_camp at center
            show yoichi2 talking4 at center

            yi "Yeah. Yuki is injured, after all."

            show yoichi2 confused3 at center
            voice audio.yoichi_v_thinking2
            yi "You know you can just go back to camp now… You can leave Yuki to me…"

            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left
            show keitaro angry1 at left
            voice audio.keitaro_v_disagree2
            k "No, I’m staying here with you two! "

            show yoichi2 worry2 at center
            voice audio.yoichi_v_keitaro14
            yi "Keitaro…"

            show keitaro compassion3 at left
            voice audio.keitaro_v_laugh4
            k "I’ll try and set us up a campfire, alright?"
        "Return to the beach.":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro_camp
            hide keitaro compassion2
            show keitaro2_camp at left
            show keitaro2 confused2 at left
            voice audio.keitaro_v_thinking1
            k "Umm… Yoichi, should we go back to the beach? I’m sure everyone is worried about us…"

            hide yoichi_camp
            hide yoichi smile1
            show yoichi2_camp at center
            show yoichi2 talking4 at center
            voice audio.yoichi_v_disagree2
            yi "No, they’re not. They’re probably all back at the camp by now."

            show keitaro2 talking2 at left
            voice audio.keitaro_v_well2
            k "W-Well… I did hear them say that they were leaving soon…"

            hide yoichi2_camp
            hide yoichi2 talking4
            show yoichi_camp at center
            show yoichi angry1 at center
            voice audio.yoichi_v_unsure1
            yi "But Yuki is injured! I can’t make her walk with us like this!"

            voice audio.yoichi_v_apology3
            yi "I’m staying until she gets better!"

            show yoichi annoyed1 at center
            voice audio.yoichi_v_sarcastic2
            yi "If you wanna go back, then be my guest, but all that’s gonna happen is you getting yelled and screamed at by all those idiot scoutmasters."

            voice audio.yoichi_v_annoyed2
            yi "I know Yuki probably doesn’t want to go back to camp anymore…"

            hide keitaro2_camp
            hide keitaro2 talking2
            show keitaro_camp at left
            show keitaro sigh1 at left
            voice audio.keitaro_v_sigh5
            k "I guess we have no choice but to spend the night here then…"
        "Return to Camp Buddy.":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro_camp
            hide keitaro compassion2
            show keitaro2_camp at left
            show keitaro2 confused2 at left
            voice audio.keitaro_v_yoichi5
            k "Umm… Yoichi...?"

            hide keitaro2_camp
            hide keitaro2 confused2
            show keitaro_camp at left
            show keitaro sad2 at left
            voice audio.keitaro_v_thinking1
            k "Now that we’ve found Yuki, should we head back to camp? I’m sure everyone is worried about us…"

            show keitaro worry1 at left
            voice audio.keitaro_v_well2
            k "Before I went after you, I heard them say that they were leaving soon… So they must have made it back to Camp Buddy by now.."

            show yoichi angry1 at center
            voice audio.yoichi_v_unsure1
            yi "But Yuki is injured! I can’t make her walk with us like this!"

            voice audio.yoichi_v_apology3
            yi "I’m staying until she gets better!"

            show yoichi annoyed1 at center
            voice audio.yoichi_v_sarcastic2
            yi "If you wanna go back, then be my guest, but all that’s gonna happen is you getting yelled and screamed at by all those idiot scoutmasters."

            voice audio.yoichi_v_annoyed2
            yi "I know Yuki probably doesn’t want to go back to camp anymore…"

            show keitaro sigh1 at left
            voice audio.keitaro_v_sigh5
            k "I guess we have no choice but to spend the night here then…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)

    scene bg_office_night_lightson with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    play bgsound night loop

    show yuri_camp_cap at left2
    show yuri worry2 at left2
    show goro_camp at right2
    show goro normal1 at right2
    voice audio.yuri_v_goro4a
    yu "Dad, we still haven’t heard a word from Yoshinori and Aiden’s search party… I’m really getting worried."

    voice audio.goro_v_angry7c
    g "Grrr… As if those two troublemakers haven’t already caused enough problems for this camp."

    show goro angry8 at right2
    voice audio.goro_v_thinking2a
    g "Yoshinori should have never let that boy join in the first place!"
    g "I knew he should have listened to me when I told him to cancel the enrollment of that last batch of campers!"

    show yuri sad1 at left2
    yu "..."

    play sound doorknock
    $ renpy.pause (1.0, hard=True)

    show yuri surprised1 at left2
    voice audio.yuri_v_surprised1b
    yu "O-Oh! That must be Yoshi!"

    show yuri_camp_cap at p5_1
    show yuri surprised2 at p5_1
    show goro_camp at p5_2
    show goro surprised3 at p5_2
    with move

    show natsumi2_camp at p5_3
    show natsumi2 confused1 at p5_3
    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    show hiro2_camp at p5_5
    show hiro2 normal2 at p5_5
    with dissolve

    voice audio.yuri_v_surprised1a
    yu "Oh my, what brings you boys here at this time of the night?"

    show hiro2 worry1 at p5_5

    hi "We’re sorry for the sudden intrusion, Ms. Yuri… W-We just wanted to ask! Has there been any news about Keitaro...?"

    show yuri sad2 at p5_1
    voice audio.yuri_v_conjunction5b
    yu "Unfortunately, we haven’t heard anything yet, Hiro…"
    yu "But, don’t worry… Aiden and Yoshinori are already searching for them."

    show yuri compassion3 at p5_1
    yu "I’m sure they’re working as hard as they can to bring them back safely!"

    show yuri surprised3 at p5_1
    show hiro2 confused1 at p5_5
    voice audio.hiro_v_thinking2c
    hi "Is there some way we can help out…? We’re really getting worried…"

    show natsumi2 talking2 at p5_3
    voice audio.natsumi_v_idea1
    n "If I could, I’d like to offer my assistance in searching for them!"

    show hunter talking1 at p5_4
    voice audio.hunter_v_request1
    hu "I-I want to help as well... I may not know the outdoors very well, but Keitaro and Yoichi are my friends. I can’t just rest while they’re in trouble."

    hide goro_camp
    hide goro surprised3
    show goro2_camp at p5_2
    show goro2 annoyed4 at p5_2
    voice audio.goro_v_insult2a
    g "Are you three insane?! It’s already dark outside! "
    g "I don’t need three more missing scouts while I’m already trying to find two of them!"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_3
    show natsumi shy1 at p5_3
    voice audio.natsumi_v_disagree3a
    n "That’s all the more reason why we would like to help the search… It’s already dangerous outside…"

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p5_4
    show hunter2 thinking1 at p5_4
    voice audio.hunter_v_doubt1
    hu "They couldn’t have any food or water with them since they walked out without bringing anything."

    show goro2 confused1 at p5_2
    voice audio.goro_v_cocky1
    g "Why would you three go to these lengths for those two delinquents? You’ve only known them for two weeks!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_5
    show hiro angry1 at p5_5
    voice audio.hiro_v_goro1
    hi "Keitaro is my best friend, sir. I can’t just sit here while he’s out there! "

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p5_4
    show hunter sad3 at p5_4
    voice audio.hunter_v_conjunction4f
    hu "I-I was able to make friends here thanks to him… I think this is the least I can do to thank him…"

    show hunter angry1 at p5_4
    voice audio.hunter_v_conjunction2c
    hu "Besides! If we have more people looking, we’ll cover more ground, and find them quicker!"

    show goro2 angry2 at p5_2
    show natsumi sad1 at p5_3
    voice audio.goro_v_disagree1c
    g "No! I will not allow you three to—"

    show yuri angry4 at p5_1
    show natsumi surprised1 at p5_3
    show hunter surprised3 at p5_4
    voice audio.yuri_v_agree1g3
    yu "You know what? I agree."

    show yuri angry6 at p5_1
    yu "You three should go help look for your friends. It’s what they would do for all of you if they were in your shoes."

    voice audio.yuri_v_counsel6a
    yu "I’ll gladly tag along with you three just to be safe!"

    show goro2 surprised4 at p5_2
    voice audio.goro_v_yuri6
    g "YURI! Why are you contradicting me in front of the scouts?!"

    voice audio.goro_v_annoyed3a
    g "You will NOT go anywhere!"

    show yuri angry3 at p5_1
    voice audio.yuri_v_disagree1
    yu "I’m a scoutmaster. I will do my job and do what I think is right!"

    voice audio.yuri_v_hmph1a
    yu "Shame on you, Dad! I don’t even think I can call you a scoutmaster anymore!"

    show goro2 surprised6 at p5_2
    g "..."

    show yuri_camp_cap at p5_2
    show yuri angry3 at p5_2
    show goro2_camp at p5_1
    show goro2 surprised6 at p5_1
    with move

    voice audio.yuri_v_follow1a3
    yu "Come on, boys. Let’s go find your friends!"

    show goro2_camp at p7_2a
    show goro2 panic1 at p7_2a
    with move

    voice audio.goro_v_wait2a
    g "W-Wait…!"

    show goro2 shy5 at p7_2a
    g "..."

    show goro2 shy6 at p7_2a
    g "I will not allow you to go."

    show yuri angry1 at p5_2
    voice audio.yuri_v_disagree3b1
    yu "I already told you, Dad. We’ve made up our mind."

    hide goro2_camp
    hide goro2 shy6
    show goro_camp at p7_2a
    show goro sigh3 at p7_2a
    voice audio.goro_v_sigh1
    g "I’ll be the one to go with them."

    show yuri surprised1 at p5_2
    voice audio.yuri_v_surprised4a
    yu "W-What…?"

    show goro sigh2 at p7_2a
    voice audio.goro_v_sigh3
    g "I have more experience in the woods after dark, and I need someone I can trust to watch the other campers while I’m gone."
    g "I need you to stay here, Yuri."

    show yuri compassion3 at p5_2
    voice audio.yuri_v_goro4b
    yu "D-Dad…"

    hide goro_camp
    hide goro sigh2
    show goro2_camp at p7_2a
    show goro2 angry2 at p7_2a
    voice audio.goro_v_calling1
    g "You three! Get ready to go – we’re leaving in five minutes."

    hide goro2_camp
    hide goro2 angry2
    with dissolve

    show yuri_camp_cap at p4_1
    show yuri compassion3 at p4_1
    show natsumi_camp at p4_2
    show natsumi surprised1 at p4_2
    show hunter_camp at p4_3
    show hunter surprised3 at p4_3
    show hiro_camp at p4_4
    show hiro surprised1 at p4_4
    with move

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at p4_4
    show hiro2 confused1 at p4_4
    voice audio.hiro_v_thinking3c
    hi "T-That’s not what I expected to happen…"

    show natsumi angry1 at p4_2
    voice audio.natsumi_v_hiro4
    n "Shh, Hiro!"

    show yuri sigh1 at p4_1
    voice audio.yuri_v_apology3
    yu "I-I’m sorry you had to see that, boys…"

    show hunter compassion2 at p4_3
    voice audio.hunter_v_compassion1b
    hu "I-It’s alright, Ms. Yuri…"
    hu "We know that you're just as worried about them as we are."

    show yuri worry2 at p4_1
    voice audio.yuri_v_confident4a
    yu "Don’t be too hard on him, boys… His thoughts are just clouded…"

    show natsumi compassion5 at p4_2
    voice audio.natsumi_v_gratitude3
    n "Thank you for convincing Sir Goro to let us help with the search, Ms. Yuri."

    show yuri compassion1 at p4_1
    voice audio.yuri_v_compassion3a
    yu "I’m only doing my duty as your scoutmaster. Remember Buddy Law number two?"

    show hunter laugh2 at p4_3
    voice audio.hunter_v_laugh2
    hu "Always be ready to help a buddy in need!"

    show yuri grin1 at p4_1
    voice audio.yuri_v_agree1a
    yu "That’s right!"
    yu "Now I want you three to get ready for the search! I’ll tell Dad to meet you boys at the entrance arch in ten minutes to begin your search!"

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_agree1a
    n "Affirmative, Scoutmaster Yuri!"

    hide natsumi_camp
    hide natsumi talking4
    hide hunter_camp
    hide hunter laugh2
    hide hiro2_camp
    hide hiro2 confused1
    with dissolve

    show yuri worry1 at p4_1
    voice audio.yuri_v_sigh1
    yu "I just hope everything turns out fine…"
    yu "Please be safe, Yoichi, Keitaro…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene cave_dark with fade
    $ location = location_cave
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound cavedrip loop

    show keitaro2_camp at left2
    show keitaro2 sigh3 at left2
    show yoichi_camp at right2
    show yoichi annoyed1 at right2
    play sound stickrub
    voice audio.keitaro_v_sigh5
    k "Ugh… I can’t start a fire… This is too hard… These sticks keep breaking."

    voice audio.yoichi_v_keitaro10
    yi "Give it up, Keitaro. This cave is too damp."

    show keitaro2 sigh1 at left2
    voice audio.keitaro_v_sigh4
    k "*sigh* I should’ve brought the flint Natsumi gave me…"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at right2
    show yoichi2 angry2 at right2
    yi "..."

    show yoichi2 angry3 at right2
    voice audio.yoichi_v_annoyed2
    yi "You know, you can just go back. I can handle myself."

    hide keitaro2_camp
    hide keitaro2 sigh1
    show keitaro_camp at left2
    show keitaro angry1 at left2
    voice audio.keitaro_v_yoichi6
    k "That’s the fifth time you’ve said that, Yoichi… My answer is still the same. I don’t want to leave you here alone."

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_hah1
    yi "I’m not alone, Yuki is here with me."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_well1
    k "Well… the more the merrier, right? And besides, you can’t talk to Yuki the same way you talk to me."

    show yoichi2 annoyed3 at right2
    yi "..."

    show keitaro worry1 at left2
    voice audio.keitaro_v_rush3c
    k "Oh, come on, Yoichi! Don’t look so grumpy! "
    yi "..."

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at left2
    show keitaro2 thinking1 at left2
    k "{i}(Yoichi is so quiet... I wonder if he's thinking about what happened before.){/i}"
    k "{i}(I should try and say something to lighten up the mood, even just a little...){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(I should try and say something to lighten up the mood, even just a little...){fast}{/i}"
        "I'm thirsty.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro2 confused2 at left2
            voice audio.keitaro_v_thinking1
            k "I’m feeling a bit thirsty…"

            show yoichi2 tired2 at right2
            voice audio.yoichi_v_confused1
            yi "Man, even when the mood’s like this, you still want to have sex?"

            hide keitaro2_camp
            hide keitaro2 confused2
            show keitaro_camp_blush1 at left2
            show keitaro panic2 at left2
            voice audio.keitaro_v_denial1
            k "Y-Yoichi, t-that’s not what I meant!"

            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_apology3
            yi "I bet you stayed here just so you could get laid."

            show keitaro panic1 at left2
            voice audio.keitaro_v_panic1
            k "W-Wha…! That’s not true at all!"
        "Wanna sleep together?":
            $ working = True
            show keitaro2 confused2 at left2
            voice audio.keitaro_v_thinking1
            k "Wanna go and sleep together, Yoichi?"

            show yoichi2 tired2 at right2
            voice audio.yoichi_v_confused1
            yi "Man, even when the mood’s like this, you still want to have sex?"

            hide keitaro2_camp
            hide keitaro2 confused2
            show keitaro_camp_blush1 at left2
            show keitaro panic2 at left2
            voice audio.keitaro_v_denial1
            k "Y-Yoichi, t-that’s not what I meant!"

            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_apology3
            yi "I bet you stayed here just so you could get laid."

            show keitaro panic1 at left2
            voice audio.keitaro_v_panic1
            k "W-Wha…! That’s not true at all!"
        "Are you feeling cold?":
            $ working = True
            $ score_yoichi += 1
            show keitaro2 confused2 at left2
            voice audio.keitaro_v_yoichi9
            k "Yoichi, are you cold? "

            show yoichi2 angry3 at right2
            voice audio.yoichi_v_denial2
            yi "No, I’m fine."

            hide keitaro2_camp
            hide keitaro2 confused2
            show keitaro_camp at left2
            show keitaro worry1 at left2
            voice audio.keitaro_v_thinking1
            k "I can see your hands shaking a little, though…"

            show keitaro confused3 at left2
            voice audio.keitaro_v_well1
            k "Since we can’t set up a fire, maybe we can just share our body heat? I read in Hunter’s survival guide book that-"

            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_apology3
            yi "I told you, I’m not cold."

            show keitaro sad1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah…"

            show keitaro sad4 at left2
            voice audio.keitaro_v_well2
            k "Well, I am~"

            show yoichi2 annoyed3 at right2
            yi "..."

            show keitaro confused3 at left2
            voice audio.keitaro_v_thinking1
            k "What’s with that look, Yoichi?"

            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_wanttodoit7
            yi "You just want to have sex, don’t you?"

            hide keitaro_camp
            hide keitaro confused3
            show keitaro_camp_blush1 at left2
            show keitaro panic2 at left2
            voice audio.keitaro_v_denial4
            k "W-What?! No! "

            show keitaro panic1 at left2

            k "Y-Yoichi, t-that’s not what I meant!"
        "Let's stick together to stay warm.":
            $ working = True
            $ score_yoichi += 2
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_yoichi1
            k "Yoichi! Why don’t we stick together to stay warm?"

            show yoichi2 angry3 at right2

            yi "No, I’m fine."

            show keitaro worry1 at left2
            voice audio.keitaro_v_thinking1
            k "I can see your hands shaking a little, though…"

            show keitaro confused3 at left2
            voice audio.keitaro_v_well1
            k "Since we can’t set up a fire, maybe we can just share our body heat? I read in Hunter’s survival guide book that-"

            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_apology3
            yi "I told you, I’m not cold."

            show keitaro sad1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah…"

            show keitaro sad4 at left2
            voice audio.keitaro_v_well2
            k "Well, I am~"

            show yoichi2 annoyed3 at right2
            yi "..."

            show keitaro confused3 at left2
            voice audio.keitaro_v_thinking1
            k "What’s with that look, Yoichi?"

            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_wanttodoit7
            yi "You just want to have sex, don’t you?"

            hide keitaro_camp
            hide keitaro confused3
            show keitaro_camp_blush1 at left2
            show keitaro panic2 at left2
            voice audio.keitaro_v_denial4
            k "W-What?! No! "

            show keitaro panic1 at left2

            k "Y-Yoichi, t-that’s not what I meant!"
    show yoichi2_camp at center
    show yoichi2 playful3 at center
    with move

    voice audio.yoichi_v_conjunction1e
    yi "Well, you did help me out today… so, I guess you’ve earned something in return!"


    $ foreplay_bg = "cave"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Yoichi"
    $ label_afterforeplay = "afterforeplay_day17_yoichi"
    $ foreplay_costume_char1 = "camp"
    $ foreplay_costume_char2 = "camp"
    jump foreplay

    label afterforeplay_day17_yoichi:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        scene cg black with fade
        k "{i}With Yoichi being so forward, I just couldn’t resist him…{/i}"
        k "{i}As we touched each other, I noticed how turned on we both were...{/i}"
        $ renpy.pause (1.0, hard=True)
        k "{i}After Yoichi stripped me down, he forced me onto my knees and positioned himself behind me... {/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.pause (1.0, hard=True)

        scene sx yoichi4_1 with fade
        $ location = location_cave
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound cavedrip loop
        play music opposites_attract loop

        jump day17_yoichi_4

    label day17_aftersxyoichi:
        scene cg black with fade
        k "{i}Yoichi and I held onto each other for a few more minutes, letting the two of us catch our breath... {/i}"
        k "{i}Before too long, we reluctantly separated to clean ourselves up before we got too cold. {/i}"
        k "{i}After we got dressed again, Yoichi sat behind me and wrapped his arms around me once again…{/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.pause (1.0, hard=True)

        scene cg yoichi5_1 with fade
        $ location = location_cave
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound cavedrip loop
        play music winter_wolf_slow loop

        voice audio.yoichi_vsy4_line1
        yi "Y-You better not be cold after all that…"

        voice audio.keitaro_vsy4_line1
        k "W-Well, no... Not anymore… Thank you for warming me up."

        voice audio.yoichi_vsy4_line2
        yi "I should be the one thanking you… for helping me find Yuki."

        voice audio.yoichi_vsy4_line3
        yi "I don’t think I could have done it without you…"

        voice audio.keitaro_vsy4_line2
        k "W-What are you saying, Yoichi…? I really didn’t do much."

        show cg yoichi5_2 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line4
        yi "I realized I wasn’t thinking straight earlier… and if it weren’t for you being there, I wouldn’t have been able to pull myself together...."

        voice audio.yoichi_vsy4_line5
        yi "You were also nice enough to stay here with me, even though you knew it would get you in more trouble…"

        show cg yoichi5_3 with Dissolve(0.25)
        voice audio.keitaro_vsy4_line3
        k "You know I did that for Yuki’s sake too, Yoichi… I’ve gotten attached to her, after all."

        show cg yoichi5_4 with Dissolve(0.25)
        yi "..."

        voice audio.keitaro_vsy4_line4
        k "Is something wrong…?"

        show cg yoichi5_5 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line7
        yi "N-Nothing…"

        voice audio.keitaro_vsy4_line5
        k "Come on, there’s obviously something on your mind right now."

        show cg yoichi5_6 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line8
        yi "W-Well… I-I just don’t know what I’m feeling right now…"

        voice audio.yoichi_vsy4_line9
        yi "It’s like… What we did felt good, and it was always fun, but this time really felt different…"

        voice audio.yoichi_vsy4_line10
        yi "I always go on about how you’re the one who always wants us to do it, but when you think about it, it was me all along…"

        voice audio.keitaro_vsy4_line6
        k "Huh, what do you mean?"

        show cg yoichi5_7 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line11
        yi "Argh… You’re driving me crazy!"

        show cg yoichi5_8 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line12
        yi "I-I’m just not used to people being this close to me, okay?! This is a first for me…"

        voice audio.keitaro_vsy4_line7
        k "I-It’s alright, Yoichi… I think I know what you mean now."

        show cg yoichi5_9 with Dissolve(0.25)
        voice audio.keitaro_vsy4_line8
        k "You do have a soft heart, after all~"

        show cg yoichi5_10 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line13
        yi "S-Shut up… F-Forget I said anything."

        show cg yoichi5_11 with Dissolve(0.25)
        k "..."
        $ renpy.pause (2.0, hard=True)

        show cg yoichi5_12 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line14
        yi "T-This is so nice… To hug someone like this… "

        voice audio.yoichi_vsy4_line15
        yi "You’re… really warm… and it feels… good."

        voice audio.keitaro_vsy4_line10
        k "H-Huh…? Don’t you get hugs like this all the time, Yoichi?"

        show cg yoichi5_13 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line16
        yi "I’ve only gotten this kind of warmth from Yuki before…"

        show cg yoichi5_14 with Dissolve(0.25)
        voice audio.keitaro_vsy4_line11
        k "Yoichi…? I hope you don’t mind me asking, but I’ve been really curious… "

        voice audio.keitaro_vsy4_line12
        k "How did you and Yuki get this close?"

        voice audio.keitaro_vsy4_line13
        k "I know she’s your pet and you’ve been with her for a long time. But I really feel like you two share something more than that… "
        yi "..."

        show cg yoichi5_15 with Dissolve(0.25)
        voice audio.keitaro_vsy4_line14
        k "I-I’m sorry… I know I’m asking something very personal… Y-You don’t have to answer."

        voice audio.yoichi_vsy4_line18
        yi "N-No, Keitaro… It’s alright… I already trust you enough to tell you about it… "

        show cg yoichi5_16 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line19
        yi "Yuki isn’t just some pet to me… She’s family…"

        voice audio.yoichi_vsy4_line20
        yi "Both of us have come a long way, after all…"

        show cg_fade at truecenter
        show fx_yoichi6a at fx_pos with Dissolve(0.25)

        voice audio.yoichi_vsy4_line21
        yi "A long time ago, Yuki and I met each other on the streets during a rainy day…"

        voice audio.yoichi_vsy4_line22
        yi "She was in a box, all cold and alone… I couldn’t believe that someone would abandon something so small and helpless like that…"

        voice audio.yoichi_vsy4_line23
        yi "But despite all of that, she just seemed so happy to see me… She was shivering, but her tail kept wagging at the sight of me…"

        voice audio.yoichi_vsy4_line24
        yi "When she looked at me with those loving eyes, I felt a connection between the two of us… I just had to take her with me!"

        voice audio.yoichi_vsy4_line25
        yi "After just a short time, Yuki became my best and only friend. We depended on each other to survive."

        voice audio.yoichi_vsy4_line26
        yi "I doubt you’ll believe it, but Yuki is a serious prankster too!"

        voice audio.yoichi_vsy4_line27
        yi "She would always distract a vendor with those cute puppy eyes of hers, while I snatched some food for both of us!"

        voice audio.yoichi_vsy4_line28
        yi "Even the one time I got caught, Yuki showed up and saved the day!"

        hide fx_yoichi6a
        show fx_yoichi6c at fx_pos with Dissolve(0.25)

        voice audio.yoichi_vsy4_line29
        yi "We’d been living like that for as long as I could remember… "

        voice audio.yoichi_vsy4_line30
        yi "Spending our nights in dark alleys, trying to get by as much as we can…"

        voice audio.yoichi_vsy4_line31
        yi "I’m so thankful that I have her by my side…"

        voice audio.yoichi_vsy4_line32
        yi "Until one day, I met that stupid scoutmaster… and he offered me a place to stay here at Camp Buddy… "

        hide cg_fade
        hide fx_yoichi6c
        with dissolve

        show cg yoichi5_17 with Dissolve(0.25)
        k "{i}(Hearing Yoichi’s story, things have started to make more sense…){/i}"
        k "{i}(I now understand what Scoutmaster Yoshi meant when he told me how Yoichi had a rough childhood that led him to take Yoichi in…){/i}"
        k "{i}(But then… all this new information just makes me want to know more…){/i}"

        $ shuffle_menu()
        $ working = False
        menu:
            k "{i}(But then… all this new information just makes me want to know more…){fast}{/i}"
            "Ask about his family.":
                $ working = True
                $ score_yoichi -= 2
                show cg yoichi5_18a with Dissolve(0.25)
                voice audio.keitaro_vsy4_line15a1
                k "B-But… where is your family, Yoichi? Did you run away from home?"

                show cg yoichi5_18c with Dissolve(0.25)
                voice audio.yoichi_vsy4_line33a1
                yi "Tch…"

                voice audio.keitaro_vsy4_line15a2
                k "A-Ah… I’m sorry… I shouldn’t have asked that…"

                show cg yoichi5_17 with Dissolve(0.25)
                yi "..."
            "Ask about his home.":
                $ working = True
                $ score_yoichi -= 1
                show cg yoichi5_18a with Dissolve(0.25)
                voice audio.keitaro_vsy4_line15b1
                k "B-But... why were you living in the streets in the first place? Didn’t you have a home?"

                show cg yoichi5_18c with Dissolve(0.25)
                voice audio.yoichi_vsy4_line33a1
                yi "Tch…"

                voice audio.keitaro_vsy4_line15a2
                k "A-Ah… I’m sorry… I shouldn’t have asked that…"

                show cg yoichi5_17 with Dissolve(0.25)
                yi "..."
            "Don't ask more.":
                $ working = True
                $ score_yoichi += 1
                show cg yoichi5_18b with Dissolve(0.25)
                k "{i}(That’s right… I should be more patient…){/i}"
                k "{i}(This isn’t the time to be asking him more. I’m sure all my questions about him will be answered someday…){/i}"

                voice audio.yoichi_vsy4_line33c1
                yi "Well…"
            "I've heard more than enough.":
                $ working = True
                $ score_yoichi += 2
                show cg yoichi5_18d with Dissolve(0.25)
                k "{i}(That’s right… I should be grateful that Yoichi was willing to tell me what he did.){/i}"
                k "{i}(I’m sure all my questions about him will be answered someday…){/i}"

                voice audio.keitaro_vsy4_line15d1
                k "Thank you for telling me all of that, Yoichi…"

                voice audio.yoichi_vsy4_line33d2
                yi "I haven’t told that to anyone else, you know…"
        show cg yoichi5_19 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line34
        yi "I guess it kinda feels good to have someone to talk and listen like this…"

        voice audio.yoichi_vsy4_line35
        yi "Nobody has had the patience to handle me like you do… "

        voice audio.yoichi_vsy4_line36
        yi "Everyone usually gives up on me… but not you."

        show cg yoichi5_20 with Dissolve(0.25)
        voice audio.keitaro_vsy4_line16
        k "But really, Yoichi. I’m just glad to hear you being true to yourself like this…"

        voice audio.keitaro_vsy4_line17
        k "Thanks to that, I really understand now why Yuki is special to you!"

        show cg yoichi5_21 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line37
        yi "W-Well… You know, you’re kind of special to me now too…"

        show cg yoichi6_1 with Dissolve(0.25)
        k "!!!"
        k "{i}(Y-Yoichi…){/i}"

        show cg yoichi6_2 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line38
        yi "Just saying it didn’t seem like enough… "

        show cg yoichi6_3 with Dissolve(0.25)
        voice audio.yoichi_vsy4_line39
        yi "So listen… You better not leave me, alright? "

        voice audio.keitaro_vsy4_line18
        k "I won’t, Yoichi… I promise…"

        scene cg black with fade
        k "{i}Yoichi really is an unpredictable person… I can never completely tell what’s going on in that head of his…{/i}"
        k "{i}His past really was heartbreaking to hear, though… I didn’t know that he had gone through something like that…{/i}"
        k "{i}The fact that he was willing to tell me all of that means he must really trust me…{/i}"
        k "{i}I’m so happy to know that I’m special in his eyes…{/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day18_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
