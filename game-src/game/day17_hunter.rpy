label day17_hunter:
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
    hi "Hahaha! This picture you took is hysterical, Keitaro!"

    show yoichi playful1 at p5_3
    voice audio.yoichi_v_happy1
    yi "I knew you were naughty, Keitaro! But I didn’t know you dig this kind of stuff! HAHAHA!"

    show hunter2 compassion3 at p5_5
    voice audio.hunter_v_laugh3
    hu "Yoichi’s behavior must have been rubbing off on you, Keitaro…"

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
    g "I should have never trusted you with these boys being any different from last year’s batch!"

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
    yu "W-Wait, Dad!"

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

    show hunter2 sad6 at p7_1d
    voice audio.hunter_v_keitaro4
    hu "K-Keitaro…?"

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
    k "..."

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

    hide hunter_sleep
    hide hunter confused1
    show hunter2_sleep at p5_2
    show hunter2 sad1 at p5_2
    hu "..."

    show hunter2 worry2 at p5_2
    voice audio.hunter_v_suspicious3
    hu "Wait a second… Wasn’t your camera missing last night when we went out for a swim, Keitaro?"

    show natsumi2 confused2 at p5_5
    voice audio.natsumi_v_doubt1
    n "Really? But I’m sure I saw it here this morning."

    show keitaro2 worry1 at p5_3
    voice audio.keitaro_v_well2
    k "Well, yeah… it was definitely missing last night! I was searching for it before Hunter and I went out for night swimming with you guys!"

    show natsumi2 shy1 at p5_5
    voice audio.natsumi_v_worry4b
    n "It can’t be… Did one of you three take the picture?"

    hide hunter2_sleep
    hide hunter2 worry2
    show hunter_sleep at p5_2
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
    hide yoichi2 annoyed1
    show yoichi_sleep at p5_1
    show yoichi angry6 at p5_1
    voice audio.yoichi_v_question1c2
    yi "What the hell?! Are you seriously accusing me, Mr. Not-So-Perfect?! I don’t even know how to use that stupid camera!"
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
    hi "Huh?! Why would I be the one to take the picture?!"
    hi "It’s just like Natsumi said! If there’s anyone here who would pull a prank like that, it would be you, Wolfboy!"

    show hunter angry1 at p5_2
    voice audio.hunter_v_doubt1
    hu "G-Guys… Pointing fingers at each other isn’t going to help! "

    show hunter shy2 at p5_2
    hu "I don’t think any of us would have done that… So there’s no point arguing over it…"

    hide hiro_sleep
    hide hiro angry1
    show hiro2_sleep at p5_4
    show hiro2 confused1 at p5_4
    voice audio.hiro_v_hunter5
    hi "What about you, Hunter? You’ve been awfully quiet this whole time!!"

    hide hiro2_sleep
    hide hiro2 confused1
    show hiro_sleep at p5_4
    show hiro angry1 at p5_4

    hi "Maybe you’re the one who took that picture, and now you’re just trying to cover it up by getting us all to forget about it!"

    show hunter worry1 at p5_2
    voice audio.hunter_v_question3b1
    hu "W-What…?"

    show hiro angry3 at p5_4
    voice audio.hiro_v_suspicious1
    hi "Weren’t you with Keitaro the whole day yesterday? You're the only one who could have grabbed his camera last night!"

    show hunter worry1 at p5_2
    voice audio.hunter_v_surprised3b1
    hu "I would never do that! Especially not to Keitaro…"

    hide yoichi_sleep
    hide yoichi angry6
    show yoichi2_sleep at p5_1
    show yoichi2 shy1 at p5_1
    show hunter worry2 at p5_2
    hide keitaro2_sleep
    hide keitaro2 worry1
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

    voice audio.yuri_v_goro9b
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

    show keitaro2 sad2 at right
    voice audio.keitaro_v_apology2
    k "So, I’m really sorry, sir…"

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

    show hunter_camp at center
    show hunter sad2 at center
    with dissolve

    voice audio.hunter_v_goro1b1
    hu "S-Sir! If I may… Knowing Keitaro, I’d just like to say it was probably someone else who took the photo. "
    hu "It’s also possible the person who took the photo just did it for fun and didn’t mean any harm…"

    hide goro_camp
    hide goro angry2
    show goro2_camp at left
    show goro2 confused3 at left
    voice audio.goro_v_confused3b
    g "Didn’t mean any harm?! You’re saying that humiliating your superiors is all just ‘fun’ to you?!"
    g "I can’t believe how blindly you defend someone who is obviously at fault! He already admitted to the act!"

    show hunter worry2 at center
    voice audio.hunter_v_denial5
    hu "B-But Keitaro didn’t admit anything… he just took responsibility for it all because nobody else was speaking up…!"

    show goro2 annoyed2 at left
    voice audio.goro_v_keitaro4
    g "Boy, if you don’t silence yourself, I will have to expel you as well! Do not involve yourself in other people’s business!"

    $ shuffle_menu()
    $ working = False
    menu:
        g "Boy, if you don’t silence yourself, I will have to expel you as well! Do not involve yourself in other people’s business!{fast}"
        "Defend Hunter.":
            $ working = True
            $ score_hunter += 2
            show keitaro2 talking2 at right
            voice audio.keitaro_v_goro2
            k "Sir Goro, Hunter here only meant to say that because he was with me last night when we were both looking for my camera."
            k "I only found my camera along with the picture this morning."

            show keitaro2 worry1 at right
            voice audio.keitaro_v_denial5
            k "It was missing before we all went night swimming… So, it can’t have possibly been me…"
        "Reason with Goro more.":
            $ working = True
            $ score_hunter += 1
            show keitaro2 worry1 at right
            voice audio.keitaro_v_goro3
            k "S-Sir Goro, if I may, I only found my camera along with the picture this morning."

            show keitaro2 worry2 at right
            voice audio.keitaro_v_goro3
            k "It was missing last night when we all went night swimming!"
            k "So, it can’t have possibly been me…"
        "Fight for Hunter.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro2_camp
            hide keitaro2 panic1
            show keitaro_camp at right
            show keitaro talking2 at right
            voice audio.keitaro_v_goro2
            k "Sir Goro, no!"
            k "Hunter was only trying to speak up because he was with me last night when we were both looking for my camera!"
            k "I only found my camera along with the picture this morning."

            hide keitaro_camp
            hide keitaro talking2
            show keitaro2_camp at right
            show keitaro2 worry1 at right
            k "It was missing before we all went night swimming! So, it can’t have possibly been me!"
        "Exclude Hunter.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro2_camp
            hide keitaro2 panic1
            show keitaro_camp at right
            show keitaro worry1 at right
            voice audio.keitaro_v_hunter5
            k "H-Hunter! Don’t get yourself involved…!"

            show hunter sad2 at center
            voice audio.hunter_v_denial3
            hu "B-But, Keitaro..!"

            hide keitaro_camp
            hide keitaro worry1
            show keitaro2_camp at right
            show keitaro2 talking2 at right
            voice audio.keitaro_v_goro3
            k "S-Sir Goro, if I may, I only found my camera along with the picture this morning."
            k "My camera was missing last night when we all went night swimming!"

            show keitaro2 sad2 at right
            k "So, it can’t have possibly been me…"

    show hunter worry2 at center
    hu "...!"

    show goro2 angry3 at left
    voice audio.goro_v_question4b
    g "You what?!" with vpunch

    show goro2_camp at p4_1
    show goro2 angry3 at p4_1
    show hunter_camp at p4_3
    show hunter worry2 at p4_3
    show keitaro2_camp at p4_4
    show keitaro2 worry1 at p4_4
    with move

    show yoshinori_camp at p4_2
    show yoshinori panic1 at p4_2
    with dissolve

    voice audio.yoshinori_v_goro2
    yo "Sir Goro, I can explain. Last night’s swimming was completely under my supervision and—"

    show goro2 angry2 at p4_1
    voice audio.goro_v_rage1a
    g "Enough!! I can’t believe not one of you can obey one simple rule! This whole trip was a mistake!"

    show goro2 angry8 at p4_1
    voice audio.goro_v_yoshinori4
    g "Yoshinori! Not only did you mishandle your campers by letting them pull this childish prank on their superiors, but you’ve also gone so far as to encourage them to break the rules!"
    g "What kind of scoutmaster are you?!"

    show yoshinori panic3 at p4_2
    voice audio.yoshinori_v_goro8
    yo "B-But sir… Everyone’s here, safe and sound! Isn’t that what matters? We were all just enjoying our time and—"

    show goro2 angry2 at p4_1
    voice audio.goro_v_rage1d
    g "I DON’T WANT TO HEAR YOUR EXCUSES! " with vpunch

    show goro2_camp at p5_1
    show goro2 angry2 at p5_1
    show hunter_camp at p5_4
    show hunter worry2 at p5_4
    show keitaro2_camp at p5_5
    show keitaro2 sad1 at p5_5
    show yoshinori_camp at p5_3
    show yoshinori panic3 at p5_3
    with move

    show yuri_camp at p5_2
    show yuri worry2 at p5_2
    with dissolve

    voice audio.yuri_v_goro1b
    yu "D-Dad… Please…"
    yu "The campers… they’re scared of you…"

    show goro2 surprised6 at p5_1
    g "..."

    show goro2 angry2 at p5_1
    voice audio.goro_v_aiden1
    g "YOU."

    show goro2_camp at p6_1
    show goro2 angry2 at p6_1
    show hunter_camp at p6_4
    show hunter worry2 at p6_4
    show keitaro2_camp at p6_5
    show keitaro2 worry1 at p6_5
    show yoshinori_camp at p6_3
    show yoshinori panic3 at p6_3
    show yuri_camp at p6_2
    show yuri worry2 at p6_2
    with move

    show aiden2_camp at p6_6
    show aiden2 panic1 at p6_6
    with dissolve

    voice audio.aiden_v_surprised3a
    a "A-Ah! Y-Yes, sir?"

    show goro2 angry8 at p6_1
    voice audio.goro_v_request1
    g "Break down these tents. This trip is over."

    hide goro2_camp
    hide goro2 angry2
    with dissolve

    show yoshinori surprised4 at p6_3
    yo "..."

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p6_5
    show keitaro worry1 at p6_5
    voice audio.keitaro_v_goro3
    k "S-Sir…?"

    hide yoshinori_camp
    hide yoshinori surprised4
    with dissolve

    show yuri_camp at p6_3
    show yuri worry3 at p6_3
    with move

    voice audio.yuri_v_apology3
    yu "I-I’m very sorry, Keitaro. I’ll go and make sure everything is alright… "

    hide yuri_camp
    hide yuri worry3
    with dissolve

    hide aiden2_camp
    hide aiden2 panic1
    show aiden_camp at p6_6
    show aiden sigh2 at p6_6
    voice audio.aiden_v_sigh1
    a "*sigh*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop
    play bgsound sfxloop_forest2 loop

    show natsumi2_camp at p6_1
    show natsumi2 sigh1 at p6_1
    show yoichi2_camp at p6_2
    show yoichi2 annoyed1 at p6_2
    show hiro2_camp at p6_3
    show hiro2 sad1 at p6_3
    show hunter_camp at p6_4
    show hunter sad1 at p6_4
    show keitaro2_camp at p6_6
    show keitaro2 sad4 at p6_6
    voice audio.natsumi_v_sigh3
    n "Ahh… Everything is a mess… How did it all turn out like this…?"

    show yoichi2 talking3 at p6_2
    voice audio.yoichi_v_yeah1
    yi "Yeah, who would’ve thought the old man would get so pissed over that one photo."


    show hiro2 talking1 at p6_3
    voice audio.hiro_v_conjunction2a
    hi "Well, we did break the rules last night as well… And the situation with Sir Goro’s photo probably only made things a lot worse."

    show natsumi2 sad2 at p6_1
    voice audio.natsumi_v_scared2
    n "I’m really concerned about what Sir Goro said… Is he really going to expel Keitaro? "

    show yoichi2 thinking1 at p6_2
    voice audio.yoichi_v_thinking2
    yi "I think the old man just said that because he was ticked off that everyone knows what his butt looks like now."

    show natsumi2 sad2 at p6_1
    voice audio.natsumi_v_disagree3a
    n "No, Yoichi… This is actually the first time I’ve seen Sir Goro so angry before… He must feel humiliated right now."

    show natsumi2 sigh1 at p6_1
    voice audio.natsumi_v_sigh3
    n "*sigh* I knew I shouldn’t have let you guys take it outside."

    show hunter sad6 at p6_4
    voice audio.hunter_v_err1b
    hu "Please, let’s not point fingers now… none of us wanted it to turn out like this, right? "
    hu "What I’m really worried about is what’s going to happen Keitaro…"

    show hunter worry2 at p6_4

    hu "He looks really down right now… He must feel guilty about accidentally telling Sir Goro about our night swimming too…"

    show hiro2 sad2 at p6_3
    voice audio.hiro_v_agree4a
    hi "Oh, yeah... Knowing Keitaro, he must be blaming himself for everything right now…"

    show natsumi2 confused3 at p6_1
    voice audio.natsumi_v_thinking3a
    n "Maybe one of us could try to talk to him…?"

    show hiro2 confused1 at p6_3
    voice audio.hiro_v_confused1
    hi "W-What do we say, though? Should we ask if he’s okay…?"

    show yoichi2 annoyed1 at p6_2
    voice audio.yoichi_v_insult2
    yi "Obviously he’s not okay, stupid Torch-head. "

    show hiro2 pout1 at p6_3
    voice audio.hiro_v_hmph2
    hi "Why don’t you say something to make him feel better?"

    show yoichi2 annoyed3 at p6_2
    voice audio.yoichi_v_confused1
    yi "Do I look like the kind of guy who goes around cheering people up?"

    show natsumi2 shy2 at p6_1
    voice audio.natsumi_v_guys1b2
    n "Guys, you’re not helping at all…"

    show hunter_camp at p6_5
    show hunter sad1 at p6_5
    with move

    show keitaro2 sad1 at p6_6
    k "..."

    show hunter sad2 at p6_5
    voice audio.hunter_v_keitaro6a
    hu "Uhh… K-Keitaro, if you want someone to talk to, we’re all here to help…"
    hu "I-I know you blame yourself for everything that’s happened, but… I just want to say… that none of this is your fault!"

    show hunter thinking2 at p6_5
    voice audio.hunter_v_confident2
    hu "I'm sure you weren’t the one responsible for taking that photo…"

    show hunter worry2 at p6_5
    voice audio.hunter_v_denial4
    hu "But still… you were the one who took the blame for it all… "
    hu "We may not be able to fix everything in a snap, but… if you trust us, we can figure this out together…"

    show hunter compassion3 at p6_5
    voice audio.hunter_v_sympathy1
    hu "S-So please cheer up… We’re always here for you."

    show hiro2_camp at p6_4
    show hiro2 pout1 at p6_4
    with move

    hide hiro2_camp
    hide hiro2 pout1
    show hiro_camp at p6_4
    show hiro talking1 at p6_4
    voice audio.hiro_v_agree4e
    hi "Y-Yeah! What Hunter said! "

    show yoichi2_camp at p6_3
    show yoichi2 annoyed3 at p6_3
    with move

    hide yoichi2_camp
    hide yoichi2 annoyed3
    show yoichi_camp at p6_3
    show yoichi talking1 at p6_3
    voice audio.yoichi_v_apology2
    yi "If that stupid old man ever kicks you out, you can bet I'm gonna give him a knuckle sandwich!"

    show natsumi2_camp at p5_1
    show natsumi2 shy2 at p5_1
    show yoichi_camp at p5_2
    show yoichi talking1 at p5_2
    show hiro_camp at p5_3
    show hiro talking1 at p5_3
    show hunter_camp at p5_4
    show hunter compassion3 at p5_4
    show keitaro2_camp at p5_5
    show keitaro2 normal2 at p5_5
    with move

    k "..."

    show keitaro2 compassion1 at p5_5
    voice audio.keitaro_v_gratitude3b
    k "T-Thanks, guys… "

    show keitaro2 worry1 at p5_5
    voice audio.keitaro_v_apology1
    k "I… I’m sorry. I really don’t know what to say."

    show hunter smile1 at p5_4
    voice audio.hunter_v_compassion1b
    hu "It’s okay! We completely understand! We’re sure you’ve got plenty on your mind. You don’t have to give us a response right now."
    hu "We’re just here to remind you that we’re here for you."

    show keitaro2 compassion3 at p5_5
    voice audio.keitaro_v_guys1c
    k "Everyone…"

    show natsumi2_camp at p8_1
    show natsumi2 shy2 at p8_1
    show yoichi_camp at p8_2
    show yoichi talking1 at p8_2
    show hiro_camp at p8_3
    show hiro talking1 at p8_3
    show hunter_camp at p8_4
    show hunter smile1 at p8_4
    show keitaro2_camp at p8_5
    show keitaro2 worry1 at p8_5
    with move

    show eduard_camp at p8_6
    show eduard normal1 at p8_6
    show taiga2_camp at p8_7
    show taiga2 sigh2 at p8_7
    show lee_camp at p8_8
    show lee normal1 at p8_8
    with dissolve

    voice audio.taiga_v_sigh1
    t "*sigh* Kinda sucks that we have to go home so soon, doesn’t it? I was really enjoying myself."

    show eduard tired1 at p8_6
    voice audio.eduard_v_agree1c
    e "Yeah, it’s too bad! It’s been a while since I was able to have a beach paradise! I was so ready to put on my mermaid fantasy couture! "

    show lee talking2 at p8_8
    voice audio.lee_v_conjunction2c
    l "I was going to study sedimentation when minerals precipitate as water solutes as they settle out of suspension."

    show lee sigh2 at p8_8
    voice audio.lee_v_sad3a2
    l "But alas, it was our trip that ended up in suspension!"

    show keitaro2 sad1 at p8_5
    show taiga2 thinking5 at p8_7
    voice audio.taiga_v_conjunction2c
    t "Well, it can’t be helped! Some people just have to go too far to have fun, don’t they? "

    show natsumi2_camp at p8_1a
    show natsumi2 angry1 at p8_1a
    show yoichi_camp at p8_2a
    show yoichi angry1 at p8_2a
    show hiro_camp at p8_3a
    show hiro angry1 at p8_3a
    show hunter_camp at p8_4a
    show hunter angry1 at p8_4a
    show keitaro2_camp at p8_5a
    show keitaro2 sad1 at p8_5a
    show eduard_camp at p8_6a
    show eduard normal1 at p8_6a
    show taiga2_camp at p8_7a
    show taiga2 talking2 at p8_7a
    show lee_camp at p8_8a
    show lee sigh2 at p8_8a
    with move

    voice audio.taiga_v_surprised2c
    t "Oh? Keitaro, that was quite the scene back there. I’d hate to be in your shoes right now. "
    t "But don’t blame yourself for making us all go home. You didn’t mean to rat Scoutmaster Yoshi out by spilling about your little night adventure, did you?"

    hide taiga2_camp
    hide taiga2 talking2
    show taiga_camp at p8_7a
    show taiga playful2 at p8_7a
    voice audio.taiga_v_conjunction2a
    t "You were only defending yourself from that nasty photo. You know… the one you took."
    t "I mean, I get it… "

    hide taiga_camp
    hide taiga playful2
    show taiga2_camp at p8_7a
    show taiga2 sigh1 at p8_7a
    voice audio.taiga_v_sigh1
    t "Still, it’s pretty disappointing we all have to go home because of one mistake you made."

    show natsumi2_camp at p8_3a
    show natsumi2 angry1 at p8_3a
    show yoichi_camp at p8_5a
    show yoichi annoyed5 at p8_5a
    show hiro_camp at p8_4a
    show hiro angry1 at p8_4a
    show hunter_camp at p8_2a
    show hunter angry1 at p8_2a
    show keitaro2_camp at p8_1a
    show keitaro2 sad1 at p8_1a
    with move

    voice audio.yoichi_v_rage3
    yi "If you don’t shut your mouth, I’m gonna punch a hole in your ugly, smug-ass face!"

    voice audio.hiro_v_hey1
    hi "First of all, Keitaro didn’t rat out Scoutmaster Yoshi! And second, he didn’t take that picture!"

    hide natsumi2_camp
    hide natsumi2 angry1
    show natsumi_camp at p8_3a
    show natsumi angry2 at p8_3a
    voice audio.natsumi_v_yeah1
    n "Yeah, Keitaro would never do anything like that!"

    hide taiga2_camp
    hide taiga2 sigh1
    show taiga3_camp at p8_7a
    show taiga confident3 at p8_7a
    voice audio.taiga_v_response1c
    t "Whatever you guys say~ I’m just saying no one else could've done it, and the evidence is all here for everyone to see."

    show taiga relief2 at p8_7a
    voice audio.taiga_v_goodbye1b
    t "See y'all back at camp!"

    hide eduard_camp
    hide eduard normal1
    hide taiga3_camp
    hide taiga relief2
    hide lee_camp
    hide lee sigh2
    with dissolve

    show keitaro2_camp at p5_1
    show keitaro2 sad1 at p5_1
    show hunter_camp at p5_2
    show hunter angry1 at p5_2
    show natsumi_camp at p5_3
    show natsumi angry2 at p5_3
    show hiro_camp at p5_4
    show hiro angry4 at p5_4
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    with move

    voice audio.hiro_v_ugh2
    hi "Ugh! I can’t believe those three! "

    voice audio.yoichi_v_agree7a
    yi "If we weren’t already in trouble, I would’ve smashed all their faces together."

    hide hunter_camp
    hide hunter angry1
    show hunter2_camp at p5_2
    show hunter2 sad2 at p5_2
    voice audio.hunter_v_worry4a1
    hu "J-Just ignore them, guys. They’re clearly trying to provoke us."

    show natsumi sad2 at p5_3
    voice audio.natsumi_v_agree8c
    n "Hunter’s right… We don’t want to make another scene… Everything’s bad as it is right now…"

    show natsumi talking3 at p5_3
    voice audio.natsumi_v_rush3
    n "Let’s just follow our scoutmasters and head back to camp."

    scene cg black with fade
    k "{i}After packing everything up and trekking all the way back from the beach, we arrived back at the camp…{/i}"
    k "{i}The air was cold, and everyone looked so disappointed that our vacation time was cut short.{/i}"
    k "{i}I knew my friends told me not to blame myself but… it felt like I didn’t have any choice… {/i}"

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

    scene bg_office_sunset with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show goro2_camp at p4_1
    show goro2 talking8 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori sad3 at p4_2
    show aiden2_camp at p4_3
    show aiden2 sad5 at p4_3
    show yuri_camp at p4_4
    show yuri sad1 at p4_4
    voice audio.goro_v_sigh3
    g "I still can’t believe that you went out night swimming with those boys when it was one of the few activities I specifically prohibited! "
    g "On top of everything, I should have known better than to let that camper bring that camera with him!"

    show goro2 angry7 at p4_1
    voice audio.goro_v_cocky1
    g "This is exactly why I didn’t want the scouts to bring any devices on the trip!"

    show goro2 angry2 at p4_1
    voice audio.goro_v_yoshinori1
    g "You know I set these rules for a reason, Yoshinori!"

    hide yoshinori_camp
    hide yoshinori sad3
    show yoshinori2_camp at p4_2
    show yoshinori2 talking2 at p4_2
    voice audio.yoshinori_v_goro1
    yo "Sir, the night swimming I initiated with the scouts was fully under control! I had no problems while supervising them at all!"
    yo "I did it so the boys could really make the most of their time at the beach!"

    hide aiden2_camp
    hide aiden2 sad5
    show aiden_camp at p4_3
    show aiden talking5 at p4_3
    voice audio.aiden_v_agree5d
    a "In Yoshi’s defense, I was with him when he was watching the campers."
    a "He made sure everyone followed his rules while they were in the water!"

    show goro2 angry3 at p4_1
    voice audio.goro_v_rage1c
    g "Who told you to speak?!"

    show aiden sad2 at p4_3
    a "..."

    show goro2 confused2 at p4_1
    voice audio.goro_v_thinking1a
    g "This doesn’t change the fact that they misbehaved and pulled an immature prank on their superiors!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p4_2
    show yoshinori sad6 at p4_2
    voice audio.yoshinori_v_but2
    yo "I-It was just an innocent prank… you know how boys can be…"

    show goro2 angry2 at p4_1
    voice audio.goro_v_amazed3c
    g "I cannot believe you’re all still defending him when he’s obviously at fault!"
    g "I have never seen such a level of disrespect in my entire life! My decision remains the same. I want that Nagame boy expelled from this camp immediately!"

    show yuri panic1 at p4_4
    voice audio.yuri_v_goro1c
    yu "D-Dad, aren’t you being a bit too harsh on him? You’re letting your anger get the better of you again."
    yu "We haven’t even heard Keitaro’s side of the story yet."

    show goro2 confused3 at p4_1
    voice audio.goro_v_confused3b
    g "What do you mean?! He already confessed that he was the one responsible for that photo!"

    show yuri worry2 at p4_4
    voice audio.yuri_v_agree1d2
    yu "I understand, but… he did also say that he wasn’t the one who took it…"
    yu "I’ll try to talk to the boys and find out what really happened."

    show goro2 angry8 at p4_1
    voice audio.goro_v_disagree2b
    g "No! You are not allowed to do so!"

    hide goro2_camp
    hide goro2 angry8
    show goro_camp at p4_1
    show goro annoyed2 at p4_1
    voice audio.goro_v_cocky2
    g "My decision is final. There’s nothing else to talk about. This meeting is adjourned."

    hide goro_camp
    hide goro annoyed2
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show yoshinori_camp at left
    show yoshinori sad4 at left
    show aiden_camp at center
    show aiden sad1 at center
    show yuri_camp at right
    show yuri worry2 at right
    with move

    yo "..."

    voice audio.yuri_v_compassion3a
    yu "D-Don’t worry, Yoshi… I won’t let Dad stop me. I’m still talking to the boys, alright? "

    show yoshinori sad3 at left
    yo "..."

    show yuri sad3 at right
    voice audio.yuri_v_sympathy1
    yu "There, there, big guy! Looking all down in the dumps like that doesn’t suit you at all."
    yu "We’re partners, aren’t we? It’s why I’m here in the camp!"

    show yuri talking2 at right
    voice audio.yuri_v_thinking1
    yu "My father just doesn’t know how to handle these kinds of situations all that well yet. "
    yu "But as camp counselors, it’s our job to get to the bottom of this, alright?"

    hide aiden_camp
    hide aiden sad1
    show aiden2_camp at center
    show aiden2 compassion1 at center
    voice audio.aiden_v_agree5c
    a "Yuri’s right! One thing's for sure, though. None of us believe Keitaro did it."

    show aiden2 talking4 at center
    voice audio.aiden_v_thinking3b
    a "I mean, I’ve been hanging out a lot with him! He’s a really nice guy!"

    show yoshinori sad1 at left
    voice audio.yoshinori_v_agree1a
    yo "I know… Keitaro is quite the model scout… but what if this escalates into the exact same situation as last year…?"

    show yuri thinking1 at right
    voice audio.yuri_v_conjunction5a
    yu "Now, you’re just being negative."

    show yuri smile1 at right
    voice audio.yuri_v_buddylaw3
    yu "Relax. I know we can think of something to stop his expulsion! Turn that frown upside down! A buddy always shows a bright smile on his face, remember?"

    show yoshinori sad1 at left
    voice audio.yoshinori_v_agree6b
    yo "R-Right..."

    show yuri talking1 at right
    voice audio.yuri_v_confident4a
    yu "I’ll try to talk to my dad. He just needs some time to cool off."

    show yoshinori talking5 at left
    voice audio.yoshinori_v_gratitude3b
    yo "Alright, I’m counting on you, Yuri… Thanks…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show keitaro2_camp at center
    show keitaro2 sad3 at center
    k "..."

    show keitaro2_camp at p5_1
    show keitaro2 sad3 at p5_1
    with move

    show hunter_camp at p5_2
    show hunter worry1 at p5_2
    show natsumi2_camp at p5_3
    show natsumi2 sad1 at p5_3
    show yoichi2_camp at p5_4
    show yoichi2 normal2 at p5_4
    show hiro2_camp at p5_5
    show hiro2 normal2 at p5_5
    with dissolve

    voice audio.hunter_v_keitaro4
    hu "Keitaro…"

    show natsumi2 shy2 at p5_3
    voice audio.natsumi_v_worry3
    n "H-Hey, Keitaro. Are you feeling any better…? "

    show hiro2 worry1 at p5_5
    voice audio.hiro_v_agree4b
    hi "Yeah, we’re really worried about you."

    show keitaro2 sad1 at p5_1
    voice audio.keitaro_v_apology2
    k "I’m really sorry, guys… It’s just a little tough to put a smile on right now… "
    k "What if this is my last day with you guys…?"

    show keitaro2 sad3 at p5_1
    voice audio.keitaro_v_thinking4b
    k "Just the thought of it is making me feel so down…"

    show natsumi2 worry3 at p5_3
    voice audio.natsumi_v_worry4c
    n "Oh no, Keitaro…"

    show keitaro2 worry1 at p5_1
    voice audio.keitaro_v_apology1
    k "I’m sorry, guys. I just don't want to stress you all out seeing me like this…"
    k "I’ll just go walk outside a little bit…"

    hide keitaro2_camp
    hide keitaro2 worry1
    with dissolve

    show hunter_camp at p4_1
    show hunter normal1 at p4_1
    show natsumi2_camp at p4_2
    show natsumi2 worry2 at p4_2
    show yoichi2_camp at p4_3
    show yoichi2 normal1 at p4_3
    show hiro2_camp at p4_4
    show hiro2 worry1 at p4_4
    with move

    voice audio.natsumi_v_sigh1
    n "Poor Keitaro… I really hope he feels better soon…"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p4_1
    show hunter2 worry2 at p4_1
    voice audio.hunter_v_agree4e
    hu "Yeah… I’m really starting to get worried about him…"
    hu "He’s usually the one who keeps smiling, trying to cheer every one of us up."

    show yoichi2 annoyed2 at p4_3
    voice audio.yoichi_v_annoyed2
    yi "Geez… And now he's the one sulking this hard. It's bothering me a lot."

    hide hiro2_camp
    hide hiro2 worry1
    show hiro_camp at p4_4
    show hiro angry4 at p4_4
    voice audio.hiro_v_ugh2
    hi "Ugh! This is all because of that stupid photo!"

    hide natsumi2_camp
    hide natsumi2 worry2
    show natsumi_camp at p4_2
    show natsumi sigh1 at p4_2
    voice audio.natsumi_v_sigh3
    n "Yeah… I still can’t believe someone would do something like that..."

    show natsumi sad2 at p4_2
    n "We all know it wasn’t one of us. So, it must have been someone who really hates Keitaro…"
    n "But then that doesn’t make any sense. Basically everyone in camp is our friend."

    hide hiro_camp
    hide hiro angry4
    show hiro2_camp at p4_4
    show hiro2 talking1 at p4_4
    voice audio.hiro_v_conjunction2a
    hi "Well, not everyone… "

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p4_3
    show yoichi talking1 at p4_3
    voice audio.yoichi_v_yeah1
    yi "Yeah, Torch-head’s right! Isn’t it obvious by now that the only suspect we have is that sneaky twerp?"

    hide natsumi_camp
    hide natsumi sigh1
    show natsumi2_camp at p4_2
    show natsumi2 confused1 at p4_2
    voice audio.natsumi_v_question1
    n "You mean Taiga…?"

    show hunter2 confused2 at p4_1
    voice audio.hunter_v_suspicious1
    hu "I had the same idea too… But remember when we ran into him yesterday…?"
    hu "Keitaro told us he wanted to be friends and start fresh…"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p4_4
    show hiro talking1 at p4_4
    voice audio.hiro_v_confident3b
    hi "I knew I wasn’t the only one who noticed how fishy he's been acting!"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at p4_2
    show natsumi talking3 at p4_2
    voice audio.natsumi_v_conjunction2a
    n "I guess I did notice that too… but I just assumed he had a hard time adjusting to actually being friends like Keitaro said…"

    show yoichi annoyed5 at p4_3
    voice audio.yoichi_v_rush4c
    yi "Come on. He’s a terrible actor! He was just pretending to get along with us!"
    yi "I bet he’s still trying to get revenge for what happened during the sportsfest."

    hide yoichi_camp
    hide yoichi annoyed5
    show yoichi2_camp at p4_3
    show yoichi2 annoyed4 at p4_3
    voice audio.yoichi_v_sarcastic3
    yi "And duh! You didn’t hear him or his friends defend Keitaro when that old man was screaming at him!"

    show natsumi thinking1 at p4_2
    voice audio.natsumi_v_thinking3a
    n "Hmmm… That makes a lot of sense, Yoichi."
    n "Taiga has stirred up trouble before… But I had hoped he’d moved past all of that…"

    show natsumi talking2 at p4_2
    voice audio.natsumi_v_wait4
    n "Hold on… If you guys already thought about this, why didn’t any of you bring it up to the scoutmasters?"

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at p4_3
    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_sarcastic2
    yi "We don’t have any proof! Besides, out of all of us, they wouldn’t believe anything I have to say anyways!"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p4_4
    show hiro2 sad2 at p4_4
    voice audio.hiro_v_agree4d
    hi "Yeah… We might just get yelled at like Hunter did when he tried to defend Keitaro."

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_agree3a
    n "R-Right. And if we just keep making random accusations and pointing fingers it's only going to make Sir Goro even angrier."

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at p4_2
    show natsumi2 sigh1 at p4_2
    voice audio.natsumi_v_sigh3
    n "*sigh*… I hope we can all figure out how to prove Keitaro’s innocence."

    show hunter2 compassion1 at p4_1
    voice audio.hunter_v_disagree4
    hu "Now may not be the time for that, Natsumi… The scoutmasters are still angry at all of us."
    hu "I doubt they’d be able to judge this situation properly. It’s best that we follow their orders for now and wait for them to calm down."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at p4_2
    show natsumi sad1 at p4_2
    voice audio.natsumi_v_agree8b
    n "You’re right, Hunter…"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at p4_2
    show natsumi2 sigh1 at p4_2
    voice audio.natsumi_v_sigh1
    n "But still, I can’t help but worry about Keitaro…"

    hide hunter2_camp
    hide hunter2 compassion1
    show hunter_camp at p4_1
    show hunter thinking2 at p4_1
    voice audio.hunter_v_thinking4
    hu "Maybe we should go after him and make sure he’s okay."

    show hiro2 worry1 at p4_4
    voice audio.hiro_v_agree4d
    hi "Yeah... Thing is, I may be his best friend, but at times like this, I really don’t know what I can say to him to make him feel better."

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p4_3
    show yoichi2 annoyed1 at p4_3
    voice audio.yoichi_v_hey1
    yi "Now don’t look at me. I just told y'all a while ago I’m no good with mushy-feel-good stuff."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at p4_2
    show natsumi sad1 at p4_2
    voice audio.natsumi_v_hunter6a
    n "I think it’s best if you’re the one to go after Keitaro, Hunter. You’re the one closest to him, after all."

    show hunter surprised3 at p4_1
    hu "..."

    show hunter talking2 at p4_1
    voice audio.hunter_v_agree3a2
    hu "Alright! I’ll go follow him!"
    hu "I’ll let you guys know if he feels any better!"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_encourage1
    n "We’re counting on you, Hunter!"

    hide hunter_camp
    hide hunter talking2
    with dissolve

    show natsumi_camp at left
    show natsumi talking1 at left
    show yoichi2_camp at center
    show yoichi2 sigh1 at center
    show hiro2_camp at right
    show hiro2 worry1 at right
    with move

    voice audio.yoichi_v_sigh1
    yi "*sigh* This is last year’s summer camp all over again. I’m so sick and tired of all this dramatic crap."

    show natsumi compassion2 at left
    voice audio.natsumi_v_dontworry1
    n "Don’t worry; we just have to believe this’ll all work out in the end… "

    show hiro2 sad1 at right
    voice audio.hiro_v_agree4a
    hi "Sure hope it does…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()
    scene cg black with fade

    scene bg_fields_night with fade
    $ location = location_fields
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night
    play bgsound2 windy

    show keitaro2_camp at center
    show keitaro2 sad1 at center
    k "..."

    show keitaro2 sad3 at center
    k "{i}(I can't believe what I’ve gotten myself into…){/i}"

    show keitaro2 confused1 at center
    k "{i}(I wonder if these really are my last days here…){/i}"

    show keitaro2 thinking2 at center
    k "{i}(I don’t think I’m ready to leave this place yet…){/i}"
    k "{i}(But… if Sir Goro does decide to expel me, will there be anything I can do about it…?){/i}"

    show keitaro2_camp at right2
    show keitaro2 sad1 at right2
    with move

    show hunter_camp at p6_1
    show hunter talking1 at p6_1
    show hunter_sweat1 at p6_1
    with dissolve

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at right2
    show keitaro surprised1 at right2
    voice audio.hunter_v_keitaro1
    hu "K-Keitaro!"

    play music fireside loop
    show hunter_camp at left2
    show hunter sigh1 at left2
    show hunter_sweat1 at left2
    with move

    voice audio.hunter_v_pant1b
    hu "*huff* T-Thank goodness, *huff* I thought I wouldn’t *huff* find you…!"

    voice audio.keitaro_v_question4
    show keitaro worry1 at right2
    k "W-Wha?! H-Hunter! What are you doing out here?!"
    k "A-And why are you so out of breath…! Were you running on your way here…?!"

    voice audio.hunter_v_agree5a
    show hunter worry1 at left2
    hu "Y-Yes… I couldn’t find you anywhere inside the camp."
    hu "I was worried you’d gone really far away… So, I rushed outside to look for you…"

    show keitaro sad1 at right2
    voice audio.keitaro_v_hunter5
    k "Hunter… You didn’t have to chase after me like that…"

    show hunter talking1 at left2
    voice audio.hunter_v_conjunction4a
    hu "I-I know you wanted to have some time alone…"

    show hunter worry1 at left2
    voice audio.hunter_v_denial1
    hu "But I just couldn't stay quiet back there knowing you’re sad and upset…!"

    show hunter sad1 at left2
    hu "I know just how awful your own thoughts can get when you’re alone, after all…"

    show hunter worry2 at left2
    voice audio.hunter_v_thinking4
    hu "That’s why I was hoping you’d let me keep you company you at least…"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "That’s why I was hoping you’d let me keep you company you at least…{fast}"
        "Please go back.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_camp
            hide keitaro sad1
            show keitaro2_camp at right2
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_hunter5
            k "Please go back, Hunter. You don’t have to do this."

            show hunter talking1 at left2
            voice audio.hunter_v_denial4
            hu "But I insist, Keitaro…! I promise not to stress you out!"

            show keitaro2 awkward2 at right2
            voice audio.keitaro_v_aah2
            k "Ah…"

            show hunter confused3 at left2
            voice audio.hunter_v_keitaro4
            hu "Please, Keitaro…?"

            show keitaro2 sad2 at right2
            voice audio.keitaro_v_agree5c
            k "A-Alright… I guess I don’t mind having a bit of company."
        "Don't worry about me.":
            $ working = True
            hide keitaro_camp
            hide keitaro sad1
            show keitaro2_camp at right2
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_hunter5
            k "You don’t have to worry about me like that, Hunter."

            show hunter talking1 at left2
            voice audio.hunter_v_denial4
            hu "But I insist, Keitaro…! I promise not to stress you out!"

            show keitaro2 awkward2 at right2
            voice audio.keitaro_v_aah2
            k "Ah…"

            show hunter confused3 at left2
            voice audio.hunter_v_keitaro4
            hu "Please, Keitaro…?"

            show keitaro2 sad2 at right2
            voice audio.keitaro_v_agree5c
            k "A-Alright… I guess I don’t mind having a bit of company."
        "I'm sorry for making you worry.":
            $ working = True
            $ score_hunter += 1
            hide keitaro_camp
            hide keitaro sad1
            show keitaro2_camp at right2
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_apology1
            k "I’m sorry for making you worry like that, Hunter…"

            show keitaro2 compassion1 at right2
            k "I guess I don’t mind having a bit of company."
        "I don't mind having company.":
            $ working = True
            $ score_hunter += 2
            hide keitaro_camp
            hide keitaro sad1
            show keitaro2_camp at right2
            show keitaro2 compassion1 at right2
            voice audio.keitaro_v_agree4d
            k "I don’t mind having a bit of company, especially if it’s you, Hunter."

    show hunter relief2 at left2
    voice audio.hunter_v_relief4b2
    hu "Whew… That’s a relief..."

    show hunter worry1 at left2
    voice audio.hunter_v_worry3
    hu "H-How are you feeling now by the way?"

    show keitaro2 talking2 at right2
    voice audio.keitaro_v_response4
    k "I’m doing fine, I guess… but taking a stroll around tonight really helped me out get my mind off of things."

    show hunter smile1 at left2
    voice audio.hunter_v_agree3b1
    hu "That’s good! It’s really nice out too! The night breeze feels really nice…!"

    show keitaro2 compassion1 at right2
    voice audio.keitaro_v_agree4b
    k "Yeah, it makes me just wanna lie down and watch the stars."

    show hunter laugh2 at left2
    voice audio.hunter_v_laugh1
    hu "Haha! Then maybe we should!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}Without hesitation, Hunter grabbed my hand and told me to lie down on the grass…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg hunter6_1 with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_sad loop

    voice audio.keitaro_vsu5_line1
    k "W-Wow… I’ve never seen so many stars up in the night sky like this before!"

    voice audio.hunter_vsu5_line1
    hu "Isn’t it beautiful? "

    voice audio.keitaro_vsu5_line2
    k "Y-Yeah… It’s almost like you can see the entire galaxy!"

    show cg hunter6_2 with Dissolve(0.25)
    voice audio.hunter_vsu5_line2
    hu "*giggles* It’s funny… "

    voice audio.hunter_vsu5_line3
    hu "You know, I used to do this same exact thing back at home."

    show cg hunter6_3 with Dissolve(0.25)
    voice audio.keitaro_vsu5_line3
    k "Really? You used to stargaze like this before, Hunter?"

    show cg hunter6_4 with Dissolve(0.25)
    voice audio.hunter_vsu5_line4
    hu "In a way, yes…"

    voice audio.keitaro_vsu5_line4
    k "But I thought you didn’t go out much."

    voice audio.hunter_vsu5_line5
    hu "Well, I’ve never had to leave my home to watch the night sky…"

    voice audio.hunter_vsu5_line6
    hu "What I really like about it is that it never, ever leaves."

    voice audio.hunter_vsu5_line7
    hu "No matter what I do or how much time passes by, it’s always there for me."

    voice audio.hunter_vsu5_line8
    hu "It’s the only outdoor experience I’ve ever really had."

    voice audio.hunter_vsu5_line9
    hu "I’ve always loved staring at it for hours from my window, just watching all the stars twinkle at me from so far away..."

    voice audio.hunter_vsu5_line10
    hu "But I’ve never been able to watch it with someone else… and I have to admit, it’s much nicer… "

    show cg hunter6_5 with Dissolve(0.25)
    k "..."

    show cg hunter6_6 with Dissolve(0.25)
    voice audio.hunter_vsu5_line11
    hu "O-Oh, Keitaro, you’re smiling again."

    show cg hunter6_7 with Dissolve(0.25)
    voice audio.keitaro_vsu5_line5
    k "How can I not when I’m spending time with the person I care about the most?"

    voice audio.keitaro_vsu5_line6
    k "I know you’re trying hard to make me feel better. And I appreciate that."

    voice audio.hunter_vsu5_line12
    hu "I-I’m really glad I was able to make you smile, Keitaro! "

    voice audio.keitaro_vsu5_line7
    k "Haha, it’s funny that, just two days ago, I was doing everything I could to cheer you up."

    voice audio.keitaro_vsu5_line8
    k "But now you’re the one who’s doing it for me."

    show cg hunter6_8 with Dissolve(0.25)
    voice audio.hunter_vsu5_line13
    hu "I’m actually pretty surprised myself…"

    voice audio.hunter_vsu5_line14
    hu "I never thought I’d be this close with someone in my life. "

    voice audio.hunter_vsu5_line15
    hu "And there are so many things that I didn’t know I could do. "

    voice audio.hunter_vsu5_line16
    hu "And I owe it all to you. You’ve really changed me for the better. "

    show cg hunter6_9 with Dissolve(0.25)
    hu "..."

    show cg hunter6_10 with Dissolve(0.25)
    voice audio.hunter_vsu5_line17
    hu "B-But… There’s one thing that really scares me…"

    voice audio.keitaro_vsu5_line9
    k "What’s that, Hunter…?"

    show cg hunter6_11 with Dissolve(0.25)
    voice audio.hunter_vsu5_line18
    hu "I’m scared of you leaving…"

    voice audio.hunter_vsu5_line19
    hu "I mean… I’ve gotten to know so much about you, Keitaro... "

    voice audio.hunter_vsu5_line20
    hu "And just the thought of never seeing you again made me feel like I was waking up from a perfect dream…"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "And just the thought of never seeing you again made me feel like I was waking up from a perfect dream…{fast}"
        "But this isn't a dream...":
            $ working = True
            $ score_hunter -= 1
            voice audio.keitaro_vsu5_line10a1
            k "But Hunter, you're not dreaming at all."

            voice audio.hunter_vsu5_line21a1
            hu "Ah, sorry, Keitaro. I didn't mean it like that..."
        "I wouldn't know what to do...":
            $ working = True
            voice audio.keitaro_vsu5_line10b1
            k "If I woke up from that kind of dream, I don’t know what I'd do either."

            voice audio.hunter_vsu5_line21b1
            hu "Yeah. That's why I'm scared to even think about it."
        "I feel the same way.":
            $ working = True
            $ score_hunter += 1
            voice audio.keitaro_vsu5_line10c1
            k "I feel the same way, Hunter…"

            voice audio.keitaro_vsu5_line10c2
            k "I wouldn’t know what I’d do if I never see you again…"

            voice audio.hunter_vsu5_line21c1
            hu "Keitaro…"
        "I'm scared of that too...":
            $ working = True
            $ score_hunter += 2
            voice audio.keitaro_vsu5_line10d1
            k "To be honest, I'm scared of that too, Hunter."

            voice audio.keitaro_vsu5_line10c2
            k "I wouldn’t know what I’d do if I never see you again…"

            voice audio.hunter_vsu5_line21c1
            hu "Keitaro…"

    show cg hunter6_12 with Dissolve(0.25)
    voice audio.hunter_vsu5_line22
    hu "I just wish Sir Goro would change his mind and let everything that happened back at the beach go..."
    hu "..."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    voice audio.keitaro_vsu5_line11
    k "H-Hunter, look! "

    play music greatest_memories_slow loop
    show cg hunter6_13 with Dissolve(0.25)
    voice audio.keitaro_vsu5_line12
    k "T-The stars! T-They’re falling!"

    voice audio.hunter_vsu5_line23
    hu "W-Wow!"

    voice audio.hunter_vsu5_line24
    hu "I-It’s a meteor shower!"

    voice audio.hunter_vsu5_line25
    hu "I can’t believe what I'm seeing right now! It’s so amazing!"

    voice audio.hunter_vsu5_line26
    hu "I’ve never seen something as rare as this happen before!"

    show cg hunter6_14 with Dissolve(0.25)
    voice audio.keitaro_vsu5_line13
    k "And it happened right after you made your wish! Maybe it’s a sign that it’ll actually come true!"

    voice audio.hunter_vsu5_line27
    hu "*giggle* I'd be so happy if it did!"

    show cg hunter6_15 with Dissolve(0.25)
    hu "..."

    voice audio.hunter_vsu5_line28
    hu "Keitaro… "

    show cg hunter6_16 with Dissolve(0.25)
    voice audio.keitaro_vsu5_line14
    k "Yes, Hunter?"

    voice audio.hunter_vsu5_line29
    hu "I've been thinking... I never really told you what my answer was to Hiro's question back when we were at the beach…"

    voice audio.keitaro_vsu5_line15
    k "O-Oh… You mean when we were playing that game and you got flustered?"

    voice audio.hunter_vsu5_line30
    hu "Yeah… The truth is…"

    show cg hunter6_17 with Dissolve(0.25)
    voice audio.hunter_vsu5_line31
    hu "I do have a crush on you… Even more than that, I think…"

    show cg hunter6_18 with Dissolve(0.25)
    voice audio.hunter_vsu5_line32
    hu "I really like you, Keitaro!"

    voice audio.keitaro_vsu5_line16
    k "Hunter…!"

    show cg hunter6_19 with Dissolve(0.25)
    voice audio.hunter_vsu5_line33
    hu "You’re the first person who’s ever made me feel this way..."

    voice audio.hunter_vsu5_line34
    hu "When you’re with me, I always feel safe and happy…"

    voice audio.hunter_vsu5_line35
    hu "That’s why I’m glad I was able to make you smile tonight as well. "

    voice audio.hunter_vsu5_line36
    hu "Meeting you is one of the best things that’s ever happened to me…"

    voice audio.keitaro_vsu5_line17
    k "I feel the same about you, Hunter…!"

    voice audio.keitaro_vsu5_line18
    k "Ever since I met you and got to know you more and more…"

    voice audio.keitaro_vsu5_line19
    k "I knew that you meant so much more to me than just a friend…"

    voice audio.keitaro_vsu5_line20
    k "All this time, I’ve been holding back telling you that-"

    scene cg hunter7_1 with dissolve
    voice audio.keitaro_vsu5_line21
    k "I really like you too, Hunter!"

    hu "!!!"

    show cg hunter7_2 with Dissolve(0.25)
    k "{i}(As our lips touched, there was nothing but silence between me and Hunter…){/i}"
    k "{i}(I was so sure that, right now, our feelings for each other were the same…){/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_fields_night with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu

    show hunter_camp_blush1 at left3
    show hunter compassion2 at left3
    show keitaro2_camp_blush1 at right3
    show keitaro2 compassion1 at right3
    voice audio.hunter_v_keitaro6a
    hu "Keitaro… "
    hu "I can’t believe you like me too…"

    show keitaro2 compassion3 at right3
    voice audio.keitaro_v_hunter7
    k "I really do, Hunter…"
    k "I know I only met you at this camp this summer, but I’ve liked everything about you…"

    show keitaro2 smile1 at right3
    k "I've never felt so connected to someone before…"

    show hunter shy2 at left3
    voice audio.hunter_v_i1
    hu "This whole time, I was trying to convince myself that you only saw me as your friend…"
    voice audio.hunter_v_denial4
    hu "But as the days went by, you became closer and closer to me than anyone else…"

    show hunter talking3 at left3
    hu "I knew I had to stop overthinking my feelings and just enjoy the time we spent together…"

    show hunter shy1 at left3
    hu "But hearing this from you right now, everything finally makes sense…"

    show keitaro2 thinking1 at right3
    voice audio.keitaro_v_thinking1
    k "I also know I messed up at the start too…"
    k "You were only starting to really open up to me, but then I took things too fast with you and mistook your feelings of friendship with me…"

    show keitaro2 talking2 at right3
    voice audio.keitaro_v_conjunction2a
    k "As much as I wanted to be more than that… I realized that I should have given us time to grow and get to know each other better…"
    k "I hoped that even as friends, I could show you just how much I like you…"

    show keitaro2 compassion1 at right3
    voice audio.keitaro_v_but1
    k "But now… you’re right in front of me… telling me the things I only wished I could hear."

    hide keitaro2_camp_blush1
    hide keitaro2 compassion1
    show keitaro2_camp_blush2 at right3
    show keitaro2 compassion1 at right3
    k "That's why I hope you don't mind me not holding back this time..."

    show keitaro2_camp_blush2 at right4
    show keitaro2 smile1 at right4
    show hunter_camp_blush1 at left4
    show hunter smile1 at left4
    with move

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade

    k "{i}I kissed Hunter again, this time on his neck as I unbuttoned his shirt.{/i}"
    k "{i}Hunter then placed my hand on his crotch, and I didn’t hesitate to fondle it back.{/i}"
    k "{i}At that point, I knew how far he wanted me to take it with him…{/i}"

    scene cg black with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_slow loop
    play bgsound night loop
    play bgsound windy loop

    jump day17_hunter_6

label day17_aftersxhunter:

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}After everything that happened today, I didn't even know if there was a way for me to feel better tonight...{/i}"
    k "{i}But I'm so glad to know that I could count on Hunter to cheer me up even when I was feeling so down.{/i}"
    $ renpy.pause (1.0, hard=True)
    k "{i}Once Hunter and I were able to rest a little, we headed back to the cabin only to find everyone already asleep.{/i}"
    k "{i}Realizing just how tired we were, we decided to call it a night and head to bed as well.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day18_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
