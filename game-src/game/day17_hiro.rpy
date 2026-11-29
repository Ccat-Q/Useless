label day17_hiro:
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
    voice audio.goro_v_annoyed4b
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

    voice audio.yoshinori_v_goro9b
    yo "S-Sir? What’s going on here?"

    hide goro2_camp
    hide goro2 angry1
    show goro_camp at p10_5a
    show goro angry8 at p10_5a
    voice audio.goro_v_thinking1a
    g "Your so-called well-mannered campers saw fit to publicly humiliate me!"
    g "I should have never trusted you! These boys are no different from last year’s batch!"

    show goro angry9 at p10_5a
    voice audio.goro_v_insult4c
    g "They’ve just been pretending to be “good,” when in reality they’re just manipulating all of us!!"

    show yuri worry3 at p10_6a
    voice audio.yuri_v_goro1b
    yu "D-Dad..! Calm down!"

    hide goro_camp
    hide goro angry9
    show goro2_camp at p10_5a
    show goro2 annoyed2 at p10_5a
    voice audio.goro_v_rage2a
    g "They spend their time skulking around, sneaking up on me during my private moments just to get a cheap laugh! It’s disgraceful!!"

    show yuri sad2 at p10_6a
    voice audio.yuri_v_sad2a
    yu "I’m sure they didn’t mean it that way, Dad…"
    yu "They were probably just trying to have some fun!"

    show goro2 angry3 at p10_5a
    voice audio.goro_v_disagree2b
    g "NO! I won’t hear it – If I let just one of these jokes slide, these boys will all fall into the same habits as last year!"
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
    voice audio.goro_v_rush2a
    g "This trip is CANCELLED! Everyone will pack up to go home, NOW!!" with vpunch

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
    voice audio.hiro_v_thinking3c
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

    show hiro2 confused1 at p5_4
    voice audio.hiro_v_suspicious1
    hi "Wait a second… Wasn’t your camera missing last night when we went out for a swim, Keitaro?"

    show natsumi2 confused2 at p5_5
    voice audio.natsumi_v_doubt1
    n "Really? But I’m sure I saw it here this morning."

    hide hiro2_sleep
    hide hiro2 confused1
    show hiro_sleep at p5_4
    show hiro angry1 at p5_4
    voice audio.hiro_v_disagree2
    hi "No! It was definitely missing yesterday! Keitaro and I searched for it before we went out to swim with you guys after dinner."
    hi "I thought maybe Yoichi had taken it, but it wasn’t in any of our stuff!"

    show yoichi2 annoyed1 at p5_1
    voice audio.yoichi_v_ignored1
    yi "What does that have to do with anything, Torch-head? The picture didn’t take itself!"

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
    yi "How about you, Torch-head?! You were the one sleeping next to Keitaro, after all!"

    show hiro angry1 at p5_4
    voice audio.hiro_v_question2
    hi "Huh?! Why would I take that picture?! I would never do anything that’d put Keitaro in trouble!"
    hi "And weren’t you listening?! I was with Keitaro when we were both looking for the camera!"

    voice audio.yoichi_v_hah1
    yi "Looking for it so that you could take that picture!"

    show hunter angry1 at p5_2
    voice audio.hunter_v_doubt1
    hu "G-Guys… Pointing fingers at each other isn’t going to help! "

    show hunter shy2 at p5_2
    hu "I don’t think any of us would have done that… So there’s no point arguing over it…"

    show yoichi annoyed3 at p5_1
    voice audio.yoichi_v_doubt4b
    yi "Oh, really? You have been awful quiet the whole time."

    show yoichi angry6 at p5_1
    yi "Maybe you’re the one who took that picture, and now you’re just trying to cover it up by getting us all to forget about it!"

    show hunter worry1 at p5_2
    voice audio.hunter_v_question3b1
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
    g "Now, will one of you do the responsible thing and admit to your mischief?"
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

    show goro_camp at center
    show goro angry2 at center
    with move

    show yoshinori2_camp2 at left
    show yoshinori2 surprised2 at left
    with dissolve

    yo "S-Sir! Don’t you think you’re being too rash with this decision—"

    show goro angry8 at center
    voice audio.goro_v_rage1a
    g "ENOUGH! I’ve heard all that I need to! The moment we get back to camp, you’ll be sent home!"

    show goro_camp at p4_3
    show goro angry8 at p4_3
    show keitaro2_camp at p4_4
    show keitaro2 panic1 at p4_4
    show yoshinori2_camp2 at p4_2
    show yoshinori2 surprised2 at p4_2
    with move

    show yuri_camp at p4_1
    show yuri worry3 at p4_1
    with dissolve

    voice audio.yuri_v_goro7b
    yu "D-Dad! You’re being too harsh…"

    show goro angry6 at p4_3
    voice audio.goro_v_disagree1a
    g "No, Yuri! He’s the one who brought this upon himself! A delinquent will always be a delinquent!"


    show goro_camp at p5_3
    show goro angry3 at p5_3
    show keitaro2_camp at p5_5
    show keitaro2 worry1 at p5_5
    show yoshinori2_camp2 at p5_2
    show yoshinori2 surprised2 at p5_2
    show yuri_camp at p5_1
    show yuri worry3 at p5_1
    with move

    show hiro_camp at p5_4
    show hiro angry1 at p5_4
    with dissolve

    voice audio.hiro_v_hey2
    hi "HEY! Don’t you dare talk about Keitaro that way, you stupid old man!"
    hi "Keitaro is my best friend, and he’s the nicest guy I’ve ever known in my life!"

    show hiro angry4 at p5_4
    voice audio.hiro_v_angry3
    hi "He’s already done so much for this camp, and yet you’ll expel him just like that?!"
    hi "If Keitaro says he doesn’t know how that picture was taken, I believe him!"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "If Keitaro says he doesn’t know how that picture was taken, I believe him!{fast}"
        "Calm Hiro down.":
            $ working = True
            $ score_hiro -= 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at p5_5
            show keitaro sad2 at p5_5
            voice audio.keitaro_v_hiro6
            k "H-Hiro, please calm down… "

            show hiro angry2 at p5_4
            voice audio.hiro_v_keitaro11
            hi "B-But Keitaro, I can’t let him just badmouth you like that!"

            hide goro_camp
            hide goro angry3
            show goro2_camp at p5_3
            show goro2 angry5 at p5_3
            voice audio.goro_v_angry1a
            g "Don’t you dare raise your voice at me, boy!"
            g "Mr. Nagame just admitted that he was responsible for this himself – and yet you come up to me, insisting he didn't and lying to me."
        "Restrain Hiro.":
            $ working = True
            $ score_hiro -= 2
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at p5_5
            show keitaro angry1 at p5_5
            voice audio.keitaro_v_hiro6
            k "H-Hiro, don’t do anything stupid! You’re just going to get yourself in trouble!"

            show hiro angry2 at p5_4
            voice audio.hiro_v_keitaro11
            hi "B-But Keitaro, I can’t let him just badmouth you like that!"

            hide goro_camp
            hide goro angry3
            show goro2_camp at p5_3
            show goro2 angry5 at p5_3
            voice audio.goro_v_angry1a
            g "Don’t you dare raise your voice at me, boy!"
            g "Mr. Nagame just admitted that he was responsible for this himself – and yet you come up to me, insisting and lying just to protect him?"
        "Stay silent.":
            $ working = True
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at p5_5
            show keitaro worry1 at p5_5
            k "..."

            hide goro_camp
            hide goro angry3
            show goro2_camp at p5_3
            show goro2 angry5 at p5_3
            voice audio.goro_v_angry1a
            g "Mr. Nagame just admitted that he was responsible for this himself – and yet you come up to me, insisting he isn't and lying just to protect him?"
        "Reason out to Goro.":
            $ working = True
            $ score_hiro += 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at p5_5
            show keitaro sad2 at p5_5
            voice audio.keitaro_v_well2
            k "Sir, maybe we can fix this and find out who’s really—"

            hide goro_camp
            hide goro angry3
            show goro2_camp at p5_3
            show goro2 angry5 at p5_3
            voice audio.goro_v_angry1a
            g "Don’t you dare raise your voice at me, boy!"
            g "You just admitted that you are responsible for this!"

    show hiro angry5 at p5_4
    voice audio.hiro_v_ugh2
    hi "Keitaro only admitted it because he didn’t want everyone else to get into trouble! He just wants to protect us!"

    hide goro2_camp
    hide goro2 angry5
    show goro_camp at p5_3
    show goro annoyed4 at p5_3
    voice audio.goro_v_insult1a
    g "Don’t be stupid, boy! If he wasn’t guilty, then there’d be no reason for him to come forward."

    show hiro angry2 at p5_4
    voice audio.hiro_v_disagree1
    hi "N-No! Since there wasn’t anyone else obvious, he took it upon himself! He was framed!"

    show goro annoyed3 at p5_3
    voice audio.goro_v_question2
    g "Oh really? And where is your proof of that?"

    hide hiro_camp
    hide hiro angry2
    show hiro2_camp at p5_4
    show hiro2 shy2 at p5_4
    voice audio.hiro_v_thinking2a
    hi "I... Umm…"

    show goro angry7 at p5_3
    voice audio.goro_v_hmph1b
    g "Hmph. I thought so."

    show goro annoyed3 at p5_3
    g "Before you go making wild assumptions, why don’t you have some proof to back it up?"

    show goro annoyed1 at p5_3
    voice audio.goro_v_conjunction2a
    g "You should learn to treat your scoutmasters with respect. You’ll be punished for this as well. "
    g "Now I’m wondering if you had something to do with that picture as well!"

    show keitaro worry1 at p5_5
    k "...!"

    hide hiro2_camp
    hide hiro2 shy2
    show hiro_camp at p5_4
    show hiro angry4 at p5_4
    voice audio.hiro_v_angry1
    hi "Grrr…! Screw you!"

    hide hiro_camp
    hide hiro angry4
    with dissolve

    show keitaro surprised2 at p5_5
    voice audio.keitaro_v_hiro4
    k "H-Hiro…!"

    show keitaro panic2 at p5_5
    k "{i}(This situation has gotten way out of hand… What should I do?!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(This situation has gotten way out of hand… What should I do?!){fast}{/i}"
        "Chase Hiro.":
            $ working = True
            $ score_hiro += 2
            show keitaro angry3 at p5_5
            k "{i}(I can’t just stand here and do nothing!){/i}"
            k "{i}(Especially now that Hiro has run off alone to the woods! He could get lost!){/i}"
            k "{i}(I have to follow him right away!){/i}"
        "Walk out.":
            $ working = True
            $ score_hiro += 1
            show keitaro angry3 at p5_5
            k "{i}(This is pointless! Even if I try to explain what happened to Sir Goro, he won’t listen!){/i}"
            k "{i}(I just have to follow Hiro!){/i}"
        "Do nothing.":
            $ working = True
            show keitaro angry3 at p5_5
            k "{i}(I can’t just stand here and do nothing!){/i}"
            k "{i}(I have to follow Hiro!!!){/i}"
        "Reason out to Goro.":
            $ working = True
            $ score_hiro -= 1
            hide keitaro_camp
            hide keitaro panic2
            show keitaro2_camp at p5_5
            show keitaro2 shy3 at p5_5
            voice audio.keitaro_v_goro2
            k "Sir! Let’s please calm down first!"
            k "We want to find out what really happened just as much as you do!"

            hide goro_camp
            hide goro annoyed1
            show goro2_camp at p5_3
            show goro2 angry8 at p5_3
            voice audio.goro_v_rage1c
            g "I've heard enough lies and excuses out of you already today, now be silent!"

            hide keitaro2_camp
            hide keitaro2 shy3
            show keitaro_camp at p5_5
            show keitaro angry3 at p5_5
            k "{i}(This is useless! Sir Goro won't listen to a word I say...){/i}"
            k "{i}(I have no choice but to follow Hiro!){/i}"

    hide keitaro_camp
    hide keitaro angry3
    with dissolve

    hide goro_camp
    hide goro annoyed1
    show goro2_camp at p5_3
    show goro2 angry5 at p5_3
    voice audio.goro_v_angry4
    g "You insolent boy! Come back here!!!"

    show yuri_camp at left
    show yuri worry3 at left
    show yoshinori2_camp2 at center
    show yoshinori2 angry2 at center
    show goro2_camp at right
    show goro2 angry5 at right
    with move

    voice audio.yoshinori_v_annoyed4d
    yo "Those two headed into the forest! We have to follow them..! "

    show goro2 angry2 at right
    voice audio.goro_v_request1
    g "No one’s following them! That’s an order!"

    hide yoshinori2_camp2
    hide yoshinori2 angry2
    show yoshinori_camp2 at center
    show yoshinori surprised3 at center
    voice audio.yoshinori_v_surprised3a
    yo "What if they get lost there?!"

    show yuri worry4 at left

    yu "Yeah, Dad… You’re being way too hard on those two…"

    show goro2 talking7 at right
    voice audio.goro_v_question2
    g "I’m only doing it so the two of them will learn their lesson."
    g "You two saw what happened last year. You know we can’t afford to let these scouts get away with mischief, not even once."

    show yuri tired1 at left
    voice audio.yuri_v_conjunction5b
    yu "Making others fear you won’t teach them a lesson, Dad…"

    show yuri_camp at p6_1
    show yuri tired1 at p6_1
    show yoshinori_camp2 at p6_2
    show yoshinori surprised4 at p6_2
    show goro2_camp at p6_3
    show goro2 surprised2 at p6_3
    with move

    show natsumi_camp at p6_4
    show natsumi shy2 at p6_4
    show hunter_camp at p6_5
    show hunter worry1 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    with dissolve

    voice audio.natsumi_v_goro4
    n "S-Sir Goro! I’m terribly sorry for intruding but… I do agree with Hiro!"
    n "I don’t believe Keitaro would do such a thing… especially not to a scoutmaster…"

    show hunter worry2 at p6_5
    voice audio.hunter_v_agree1a
    hu "A-And I think Keitaro was framed too, sir...!"
    hu "I-I don’t have any proof, but I know Keitaro! And I just…"

    show hunter shy2 at p6_5
    voice audio.hunter_v_confident1
    hu "I believe what he was saying is true!"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_agree9c
    yi "Yeah! Really, there’s no way that twerp has the guts to take a picture like that anyways."

    show goro2 angry2 at p6_3
    voice audio.goro_v_confused3a
    g "You three as well?! So you want the same punishment as the two of them, then?!"

    show natsumi worry3 at p6_4
    voice audio.natsumi_v_unsure2
    n "If that means it will lessen the punishment for Keitaro, I’m willing to share the blame."

    show hunter angry1 at p6_5
    voice audio.hunter_v_agree1a
    hu "M-Me too! Keitaro is our friend, so I can’t just stand by and let him get expelled!"

    show yoichi annoyed5 at p6_6
    voice audio.yoichi_v_goro1a
    yi "Same here – do your worst, you old geezer!"

    show goro2 angry8 at p6_3
    voice audio.goro_v_annoyed1a
    g "You three are just as defiant then!"
    g "I should have known that this batch could never compare to the once upright and well-mannered generations of the past!"

    show yuri angry3 at p6_1
    voice audio.yuri_v_goro7a
    yu "Dad..! You’re being unreasonable in front of all the campers!"

    show goro2 angry7 at p6_3
    voice audio.goro_v_request1
    g "I want this place cleaned up by sundown. We’re leaving."

    hide goro2_camp
    hide goro2 angry7
    with dissolve

    show yuri worry1 at p6_1
    yu "..."

    show yoshinori sigh1 at p6_2
    voice audio.yoshinori_v_sigh1
    yo "I’ll… go talk to him…"

    hide yoshinori_camp2
    hide yoshinori sigh1
    with dissolve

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
    play music spring_bunny loop
    play bgsound sfxloop_forest1 loop

    show hiro_camp at center
    show hiro annoyed3 at center
    voice audio.hiro_v_annoyed2
    hi "That stupid old man… How can he talk to Keitaro like that?!"
    hi "How can they be so dumb to believe Keitaro would do something like that…?!"

    show hiro annoyed4 at center
    voice audio.hiro_v_hmph2
    hi "I know Keitaro, and there’s no way he’s guilty of that prank!"

    show hiro_camp at left2
    show hiro annoyed4 at left2
    with move

    show keitaro_camp at right2
    show keitaro_sweat1 at right2
    show keitaro pain1 at right2
    with dissolve

    voice audio.keitaro_v_hiro8
    k "H-Hiro…! Thank goodness I caught up with you!"

    show hiro confused1 at left2
    voice audio.hiro_v_keitaro7
    hi "Keitaro?! What are you doing out here?!"

    hide keitaro_sweat1
    show keitaro worry1 at right2
    voice audio.keitaro_v_thinking5a
    k "I should be asking you that! Where are you going?"

    show hiro angry1 at left2
    voice audio.hiro_v_hmph1
    hi "As far away from that stupid old man as I can! "
    hi "I can’t believe he would expel you from Camp Buddy!"

    show hiro angry4 at left2
    voice audio.hiro_v_angry3
    hi "If he’s really going to do that, then I’ll just quit this stupid camp too!"

    show keitaro sad2 at right2
    voice audio.keitaro_v_worry3a
    k "P-Please don’t get too carried away, Hiro! "
    k "Sir Goro is just angry right now… Maybe he didn’t mean all of that…"

    show hiro_camp at left
    show hiro pout2 at left
    with move

    voice audio.hiro_v_hmph2
    hi "Hmph!"

    show keitaro_camp at right3
    show keitaro pain2 at right3
    with move

    voice audio.keitaro_v_wait3
    k "P-Please, slow down…! Where are you going anyways? We have to go back to the beach!"

    show hiro angry1 at left
    voice audio.hiro_v_ugh2
    hi "I’m going back to the camp to pack our stuff. We’re getting expelled anyway so we might as well get there before that stupid old geezer kicks us out."

    show keitaro confused3 at right3
    voice audio.keitaro_v_thinking5a
    k "B-Back to camp? But Hiro, Camp Buddy is not in that direction."
    k "I guess even when you’re determined, you’re still bad with directions."

    show hiro sigh3 at left
    voice audio.hiro_v_sigh3a
    hi "*sigh* It’s all that stupid old geezer’s fault! If he didn’t yell at you like that in front of everyone, I wouldn’t be so mad!"

    show hiro sad4 at left
    voice audio.hiro_v_exhale1a
    hi "I-I couldn’t stand to watch him talk to you like that…"
    hi "Seeing you get yelled at in front of everyone was just… too much for me…"

    show keitaro sad4 at right3
    voice audio.keitaro_v_hiro7
    k "Hiro… I really appreciate you being worried for me. But acting against his orders will only make this situation worse…"
    k "I’m just as upset as you are, but let’s try not to handle this while we’re angry. That’s what made the camp go downhill in the first place, remember?"

    show hiro worry1 at left
    voice audio.hiro_v_keitaro11
    hi "Keitaro… You really care that much about this place, huh?"

    show keitaro compassion1 at right3
    voice audio.keitaro_v_agree4a
    k "Yeah… It’s where I’ve gotten to meet all our new friends… and most importantly, I get to spend unforgettable moments with you…"

    show hiro sigh1 at left
    voice audio.hiro_v_sigh3a
    hi "*sigh*"

    show hiro_camp at left2
    show hiro sigh1 at left2
    show keitaro_camp at right2
    show keitaro compassion3 at right2
    with move

    voice audio.keitaro_v_rush3b
    k "Come on, Hiro. Let’s go back! I’ll try and convince Sir Goro to let us stay."

    show hiro compassion2 at left2
    voice audio.hiro_v_agree3g
    hi "Alright… You know I can’t say no to you after all… "

    hide hiro_camp
    hide hiro compassion2
    show hiro2_camp at left2
    show hiro2 shy2 at left2
    voice audio.hiro_v_aww1a
    hi "Now I feel bad that I dragged you into this…"

    show hiro2 sigh2 at left2
    hi "You must be so disappointed in me now for making such a scene…"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "You must be so disappointed in me now for making such a scene…{fast}"
        "It can't be helped.":
            $ working = True
            show keitaro thinking2 at right2
            voice audio.keitaro_v_thinking4a
            k "It can’t be helped, Hiro. What Sir Goro said was really upsetting…"
            k "Though maybe next time, you should be more careful with your words too…"

            show hiro2 shy2 at left2
            voice audio.hiro_v_apology1
            hi "Alright… I’m sorry."
        "It's not your fault.":
            $ working = True
            $ score_hiro += 1
            show keitaro thinking2 at right2
            voice audio.keitaro_v_disagree3a
            k "It’s not your fault at all, Hiro. I know you were just upset about what happened."

            hide hiro2_camp
            hide hiro2 sigh2
            show hiro_camp at left2
            show hiro relief1 at left2
            voice audio.hiro_v_conjunction2a
            hi "I’m glad you understand why I talked back to him like that, Keitaro."
        "You stood up for me.":
            $ working = True
            $ score_hiro += 2
            show keitaro compassion2 at right2
            voice audio.keitaro_v_conjunction2c
            k "Actually, I just appreciate how you stood up for me in front of Sir Goro."
            k "Thank you for doing that, Hiro."

            hide hiro2_camp
            hide hiro2 sigh2
            show hiro_camp at left2
            show hiro smile2 at left2
            voice audio.hiro_v_response2
            hi "Of course, Keitaro. You know I’ll do anything for you."
        "Just don't do it again.":
            $ working = True
            $ score_hiro -= 1
            hide keitaro_camp
            hide keitaro compassion3
            show keitaro2_camp at right2
            show keitaro2 thinking3 at right2
            voice audio.keitaro_v_disagree1
            k "Maybe next time, you should just think about what comes out of your mouth…"

            show hiro2 shy2 at left2
            voice audio.hiro_v_apology1
            hi "Alright… I’m sorry."

    hide keitaro2_camp
    hide keitaro2 thinking3
    show keitaro_camp at right2
    show keitaro sigh1 at right2
    voice audio.keitaro_v_thinking1
    k "Just don’t go running off again like that next time. You made me worry so much!"

    hide hiro_camp
    hide hiro smile2
    hide hiro relief1
    show hiro2_camp at left2
    show hiro2 compassion2 at left2
    voice audio.hiro_v_sad3
    hi "Aww… I actually didn’t expect you to come all the way here just to fetch me!"

    hide hiro2_camp
    hide hiro2 compassion2
    show hiro_camp at left2
    show hiro normal1 at left2
    hi "Let’s go and try to get back to the campsite!"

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
    play music beachside_day loop

    show natsumi2_camp at left
    show natsumi2 worry2 at left
    show hunter2_camp at center
    show hunter2 normal1 at center
    show yoichi2_camp at right
    show yoichi2 normal1 at right
    voice audio.natsumi_v_sigh1
    n "Poor Keitaro… I really hope he’s doing okay…"

    show hunter2 worry2 at center
    voice audio.hunter_v_scared3
    hu "Yeah… I’m starting to worry since he and Hiro aren’t back yet…"

    hide natsumi2_camp
    hide natsumi2 worry2
    show natsumi_camp at left
    show natsumi tired1 at left
    voice audio.natsumi_v_annoyed3c
    n "I still can’t believe that it was Keitaro who took the picture... "

    show natsumi sad2 at left
    n "We all know it wasn’t one of us. So who could have done it?"

    show hunter2 shy4 at center
    voice audio.hunter_v_scheming1
    hu "It must have been someone who really hates Keitaro… But then that doesn’t make any sense since we get along with everybody at camp now."

    show yoichi2 thinking2 at right
    voice audio.yoichi_v_thinking1
    yi "Isn’t it obvious by now? There’s only one person who would do such a thing!"

    hide natsumi_camp
    hide natsumi sad2
    show natsumi2_camp at left
    show natsumi2 confused2 at left
    voice audio.natsumi_v_question1
    n "You seem to be so sure, Yoichi… Who is it?"

    show yoichi2 angry1 at right
    voice audio.yoichi_v_sarcastic3
    yi "Duh! It must’ve been that red-headed twerp!"

    show hunter2 confused2 at center
    voice audio.hunter_v_suspicious2
    hu "You mean Taiga…? B-But didn’t he just say yesterday that he’s friends with us now? Why would he do it?"

    hide yoichi2_camp
    hide yoichi2 angry1
    show yoichi_camp at right
    show yoichi annoyed5 at right
    voice audio.yoichi_v_annoyed1
    yi "Come on, he’s a terrible actor! He was just pretending to get along with us!"
    yi "I bet he’s still trying to get revenge for what happened during the sportsfest."

    hide yoichi_camp
    hide yoichi annoyed5
    show yoichi2_camp at right
    show yoichi2 annoyed4 at right
    voice audio.yoichi_v_rush4a
    yi "You didn’t hear him or his friends defend Keitaro when that old man was screaming at him!"

    show natsumi2 thinking1 at left
    voice audio.natsumi_v_thinking3b
    n "Hmmm… That makes a lot of sense, Yoichi."
    n "Taiga has stirred up trouble before… But I had hoped he’d moved past all of that…"

    show hunter2 confused3 at center
    voice audio.hunter_v_doubt4
    hu "Why didn’t you bring this up to the scoutmasters before, Yoichi?"

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at right
    show yoichi talking5 at right
    voice audio.yoichi_v_question1c1
    yi "I don’t have proof! You want me to end up like Torch-head?"

    show natsumi2 sad2 at left
    voice audio.natsumi_v_agree3a
    n "Y-Yeah… and just making random accusations and pointing fingers is only gonna make Sir Goro more furious."

    hide yoichi_camp
    hide yoichi talking5
    show yoichi2_camp at right
    show yoichi2 angry3 at right
    voice audio.yoichi_v_sigh1
    yi "Besides, out of all of us, they wouldn’t believe anything I have to say anyways!"

    show natsumi2 sigh1 at left
    voice audio.natsumi_v_sigh3
    n "*sigh*… I hope we can all figure out how to prove Keitaro’s innocence."

    show hunter2 compassion1 at center
    voice audio.hunter_v_unsure6
    hu "Now may not be the time for that, Natsumi… The scoutmasters are still angry at all of us."
    hu "I doubt they’d be able to judge this situation properly. It’s best that we follow their orders for now and wait for them to calm down."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at left
    show natsumi talking2 at left
    voice audio.natsumi_v_agree3a
    n "You’re right, Hunter. We need to get packed up as soon as possible before they get any angrier at us."

    show yoichi2 sigh1 at right
    voice audio.yoichi_v_sigh1
    yi "*sigh* This is last year’s summer camp all over again. I’m so sick and tired of this stupid drama."

    show natsumi serious1 at left
    voice audio.natsumi_v_rush2
    n "Let’s just finish packing up... We still have to take down this tent."

    hide hunter2_camp
    hide hunter2 compassion1
    show hunter_camp at center
    show hunter talking1 at center
    voice audio.hunter_v_agree2a
    hu "I’ll pack up Hiro and Keitaro’s stuff too!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.pause (1.0, hard=True)
    $ time_transition_day_to_sunset()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_forestsunset
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop
    play bgsound sfxloop_forest1 loop

    show keitaro2_camp at left2
    show keitaro2 confused2 at left2
    show hiro2_camp at right2
    show hiro2 normal2 at right2
    voice audio.keitaro_v_hiro11
    k "Hiro… We’ve been walking for hours… Haven’t we strayed really far off from the campsite?"

    show hiro2 confused3 at right2
    voice audio.hiro_v_thinking2a
    hi "I… I’m not sure…"

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at left2
    show keitaro surprised3 at left2
    voice audio.keitaro_v_surprised7
    k "Hiro! This is the same tree we passed by a while ago! It has the same mark that I left on it!"

    show hiro2 surprised1 at right2
    voice audio.hiro_v_surprised1a
    hi "Oh, you’re right! How could we have been going in circles when we’re walking on a straight path?"

    hide keitaro_camp
    hide keitaro surprised3
    show keitaro2_camp at left2
    show keitaro2 sigh2 at left2
    voice audio.keitaro_v_sigh5
    k "*sigh* It’s getting late too. The sun will set soon, and by then there’ll be no way for us to tell where we are."

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_hiro7
    k "Hiro… I think we should’ve followed what Scoutmaster Yoshi told us about getting lost in a forest."

    voice audio.keitaro_v_unsure1
    k "M-Maybe we should just stay in one spot? "

    hide hiro2_camp
    hide hiro2 surprised1
    show hiro_camp at right2
    show hiro tired3 at right2
    voice audio.hiro_v_disagree1
    hi "I’m not planning to stay here in the forest! We don’t have any shelter to spend the night in or any camping gear to survive!"

    show keitaro2 thinking3 at left2
    voice audio.keitaro_v_thinking1
    k "This would’ve been a lot easier if we had a map with us."

    hide hiro_camp
    hide hiro tired3
    show hiro2_camp at right2
    show hiro2 confused1 at right2
    voice audio.hiro_v_thinking3a
    hi "We probably just made a wrong turn! Let’s just keep going and cover more areas."

    show keitaro2 confused1 at left2
    voice audio.keitaro_v_doubt2
    k "Hmm... Isn’t it risky to continue wandering around the forest at this hour? "

    show hiro2 confused3 at right2
    voice audio.hiro_v_conjunction2b
    hi "It’s better than doing nothing, right…?"
    hi "How about we take a shortcut over here?"

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_unsure4b
    k "A-Are you sure, Hiro? That part is mostly just bushes…"
    hi "Well, we’ve been following these paths and they're just taking us in circles!"

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at right2
    show hiro confident3 at right2
    voice audio.hiro_v_scheming1
    hi "I’m positive this is a shortcut! Trust me, Keitaro! Just hold my hand and don’t let go."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show hiro_camp at right
    show hiro confident3 at right
    with move

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at left2
    show keitaro panic1 at left2
    voice audio.keitaro_v_annoyed1
    k "B-Be careful, Hiro. Watch where you’re going—"

    hide hiro_camp
    hide hiro confident3
    with moveoutbottom

    voice audio.hiro_v_surprised4a
    hi "Ahhhh!!!" with vpunch

    show cg_fade at truecenter
    show fx_hiro5 at fx_pos with Dissolve(0.25)

    voice audio.keitaro_v_hiro1
    k "Hiro!!!"

    voice audio.keitaro_v_encourage1
    k "D-Don’t worry! I’ve got you! "

    voice audio.hiro_v_surprised4c
    hi "Keitaro! D-Don’t let go! It looks really deep!"

    voice audio.keitaro_v_worry2c
    k "I… I’m trying! But I don’t know how much longer I can hold on..!"
    hi "Y-You’re slipping too, Keitaro…!"

    voice audio.keitaro_v_panic2
    k "W-Wah!!"
    hi "Keitaro!!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    play sound fallingbody
    $ renpy.pause (3.0, hard=True)

    scene bg_cave_day with fade
    $ location = location_cave
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop

    show keitaro2_camp at center
    show keitaro2 pain4 at center
    voice audio.keitaro_v_pain2
    k "Oww… What happened? Where are we?"

    hide keitaro2_camp
    hide keitaro2 pain4
    show keitaro_camp at center
    show keitaro panic1 at center
    voice audio.keitaro_v_worry2c
    k "H-Hiro..!"

    voice audio.hiro_v_thinking3a
    hi "...Hnn."

    hide keitaro_camp
    hide keitaro panic1
    show keitaro2_camp at center
    show keitaro2 sad4 at center
    voice audio.keitaro_v_sigh5
    k "Oh, thank goodness… he’s alright. It looks like he just passed out from the fall."

    show keitaro2 confused1 at center
    voice audio.keitaro_v_unsure1
    k "These walls look really high… I’m not sure I can climb out of here."

    hide keitaro2_camp
    hide keitaro2 confused1
    show keitaro_camp at center
    show keitaro angry3 at center
    k "Let me at least try!"

    voice audio.keitaro_v_annoyed3c
    k "Hnn!"

    play sound pebbles
    show keitaro pain1 at center
    voice audio.keitaro_v_panic3
    k "Waahh! There really is no way I can get out of here by climbing…" with vpunch

    hide keitaro_camp
    hide keitaro pain1
    show keitaro2_camp at center
    show keitaro2 worry2 at center
    k "And it looks like we’re walled in from all sides…"

    hide keitaro2_camp
    hide keitaro2 worry2
    show keitaro_camp at center
    show keitaro pain3 at center
    voice audio.keitaro_v_hey1a
    k "HELLOOOOOO?! IS ANYONE OUT THERE?!" with vpunch

    $ renpy.pause (1.0, hard=True)

    hide keitaro_camp
    hide keitaro pain3
    show keitaro2_camp at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* I didn’t think so…"

    show keitaro2_camp at left2
    show keitaro2 normal2 at left2
    with move

    show hiro2_camp at right2
    show hiro2 tired2 at right2
    with dissolve

    voice audio.hiro_v_keitaro11
    hi "Ahh…. Keitaro? Where are we?"

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at left2
    show keitaro compassion1 at left2
    voice audio.keitaro_v_hiro1
    k "Hiro! Thank goodness, you’re okay! I think we fell into some kind of pit…"

    show hiro2 worry1 at right2
    voice audio.hiro_v_panic3
    hi "Huh? A pit?! Oh no! You’re not hurt, are you?!"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_disagree3a
    k "N-No, I’m fine really! Just a few scrapes is all – how about you?"

    show hiro2 awkward4 at right2
    voice audio.hiro_v_thinking3a
    hi "Same here – just a little bit sore, but I’ll be fine. Do you see a way out of here?"

    show keitaro confused1 at left2
    voice audio.keitaro_v_well2
    k "No… There doesn’t seem to be an exit other than up top."
    k "And I tried climbing the walls, but I couldn’t find any good handholds…"

    hide hiro2_camp
    hide hiro2 awkward4
    show hiro_camp at right2
    show hiro confident2 at right2
    voice audio.hiro_v_relief1
    hi "Don’t you worry, Keitaro! I’ll climb these walls and get us out of here!"

    show keitaro surprised2 at left2
    voice audio.keitaro_v_hiro10
    k "Hiro! Wait!"

    show hiro_camp at right
    show hiro angry2 at right
    with move

    voice audio.hiro_v_hngh1a
    hi "HNGH!"

    play sound fallingbody
    play sound pebbles
    show hiro pain3 at right
    voice audio.hiro_v_pain4b
    hi "Oof!!" with vpunch
    hi "Man, those rocks are not sturdy at all…"

    show keitaro worry3 at left2
    voice audio.keitaro_v_compassion4
    k "Are you alright, Hiro?! You didn’t get hurt, did you?"

    show hiro angry2 at right
    voice audio.hiro_v_disagree1
    hi "N-No, I’m fine! Here, let me try again! I know I can get us out!"

    hide keitaro_camp
    hide keitaro worry3
    show keitaro2_camp at left2
    show keitaro2 sad2 at left2
    show hiro surprised2 at right
    voice audio.keitaro_v_hiro4
    k "No, Hiro! Please… Enough…"
    k "I don’t want you getting hurt…"

    show hiro_camp at right2
    show hiro sigh2 at right2
    with move
    hi "..."

    show hiro sigh1 at right2
    voice audio.hiro_v_apology2
    hi "I’m so sorry, Keitaro…"

    show hiro sigh3 at right2
    voice audio.hiro_v_worry2e
    hi "This is all my fault… If I had just listened to you earlier…"
    hi "Or if only I hadn't run away in the first place…"

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left2
    show keitaro confused3 at left2
    voice audio.keitaro_v_hiro6
    k "Hiro, don’t say that! Come on, we’re both safe, and that’s what matters, okay?"

    show hiro sigh2 at right2
    hi "..."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_rush3c
    k "Come on, I’m sure the scoutmasters are already looking for us! In the meantime, we should build a fire to keep us warm."

    hide hiro_camp
    hide hiro sigh2
    show hiro2_camp at right2
    show hiro2 sad1 at right2
    voice audio.hiro_v_thinking1
    hi "How do we build a fire…? We don’t have anything to make it with."

    hide keitaro_camp
    hide keitaro compassion3
    show keitaro2_camp at left2
    show keitaro2 talking2 at left2
    voice audio.keitaro_v_well2
    k "Well, I can use this flint that Natsumi gave me… I’ve been keeping hold of it ever since our last camping trip."

    show hiro2 sad4 at right2
    voice audio.hiro_v_surprised1b
    hi "Ohh… R-Right…"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at left2
    show keitaro compassion3 at left2
    voice audio.keitaro_v_conjunction1b
    k "Anyway, let’s get this fire started."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_beach2_sunset with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    play bgsound sfxloop_wavesnight loop

    show goro2_camp at center
    show goro2 talking2 at center
    voice audio.goro_v_agree3a
    g "Now that everything’s packed, we will leave in five minutes."

    show goro2_camp at p4_1
    show goro2 talking2 at p4_1
    with move

    show natsumi2_camp at p4_2
    show natsumi2 awkward3 at p4_2
    show hunter_camp at p4_3
    show hunter normal1 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal2 at p4_4
    with dissolve

    voice audio.natsumi_v_goro3
    n "E-Excuse me, Sir Goro… I can’t help but notice that Keitaro and Hiro aren’t here yet…"

    show hunter confused1 at p4_3
    voice audio.hunter_v_question2
    hu "May we ask what happened to them?"

    show goro2 angry2 at p4_1
    voice audio.goro_v_angry1c
    g "What?! Those two troublemakers aren’t back yet?!"

    show natsumi2 worry2 at p4_2
    voice audio.natsumi_v_disagree3a
    n "N-No they are not, sir…"

    hide goro2_camp
    hide goro2 angry2
    show goro_camp at p4_1
    show goro angry7 at p4_1
    voice audio.goro_v_hmph1a
    g "Tsk. They’re really testing my patience."

    show goro_camp at p5_1
    show goro angry7 at p5_1
    show natsumi2_camp at p5_3
    show natsumi2 surprised1 at p5_3
    show hunter_camp at p5_4
    show hunter surprised4 at p5_4
    show yoichi_camp at p5_5
    show yoichi surprised1 at p5_5
    with move

    show taiga_camp at p5_2
    show taiga talking1 at p5_2
    with dissolve

    voice audio.taiga_v_goro8
    t "Sir! I wouldn’t worry about those two! Both of them are just hiding from you!"

    hide goro_camp
    hide goro angry7
    show goro2_camp at p5_1
    show goro2 angry5 at p5_1
    voice audio.goro_v_angry1c
    g "What?!"

    hide taiga_camp
    hide taiga talking1
    show taiga2_camp at p5_2
    show taiga2 thinking5 at p5_2
    voice audio.taiga2_v_boastful1c
    t "I tried looking for them and I overheard them laughing while I was going around the woods!"
    t "I didn’t want to sell them out since they’re my friends now as well, but seeing you get played around by them like this is unforgivable!"

    hide goro2_camp
    hide goro2 angry5
    show goro_camp at p5_1
    show goro angry6 at p5_1
    voice audio.goro_v_angry7c
    g "Grr… So those two still want to play games, even after they’ve disrespected me?! "

    show goro angry2 at p5_1
    voice audio.goro_v_rush2b
    g "That’s it! We shall leave immediately, then! No more questions!"

    hide goro_camp
    hide goro angry2
    with dissolve

    show taiga2_camp at p4_1
    show taiga2 thinking5 at p4_1
    show natsumi2_camp at p4_2
    show natsumi2 angry2 at p4_2
    show hunter_camp at p4_3
    show hunter surprised4 at p4_3
    show yoichi_camp at p4_4
    show yoichi surprised1 at p4_4
    with move

    voice audio.natsumi_v_question3a
    n "W-What are you saying, Taiga?!"
    n "Sir Goro is already mad at Keitaro and Hiro! You didn’t need to add oil to the fire! "

    hide taiga2_camp
    hide taiga2 thinking5
    show taiga_camp at p4_1
    show taiga confident2 at p4_1
    voice audio.taiga_v_heh1
    t "Hey, it’s not my fault your friends are troublemakers! I’m just making this camp a better place for all of us!"

    show taiga angry6 at p4_1
    t "Tch! Can’t I get a little appreciation around here?!"

    hide taiga_camp
    hide taiga angry6
    with dissolve

    show natsumi2_camp at left
    show natsumi2 worry2 at left
    show hunter_camp at center
    show hunter worry1 at center
    show yoichi_camp at right
    show yoichi surprised1 at right
    with move

    voice audio.hunter_v_suspicious1
    hu "Do you guys think what Taiga said was true? "

    show yoichi angry1 at right
    voice audio.yoichi_v_surprised2a
    yi "What?! You two actually believe that they’re just hiding from that old geezer?!"
    yi "Those two aren’t stubborn enough to make the issue this big!"

    show natsumi2 thinking1 at left
    voice audio.natsumi_v_thinking1
    n "Although… the part about them hiding from Sir Goro could be true… I wouldn’t be surprised if both of them were too scared to come back here…"

    show yoichi angry3 at right
    voice audio.yoichi_v_disagree2
    yi "Not really, Mr. Perfect. I’d be sure to catch their scent if they were snooping around or trying to hide somewhere nearby."

    show natsumi2 confused2 at left
    voice audio.natsumi_v_question2
    n "Then where do you think they are, Yoichi?"

    hide yoichi_camp
    hide yoichi angry3
    show yoichi2_camp at right
    show yoichi2 thinking1 at right
    voice audio.yoichi_v_thinking1
    yi "They're probably on their way back to Camp Buddy."

    show hunter worry1 at center
    voice audio.hunter_v_panic1
    hu "Or worse… they got lost in the woods?!"

    show natsumi2 sigh2 at left
    voice audio.natsumi_v_hunter2a
    n "Oh, Hunter… Let’s just hope you’re wrong about that… "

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
    play music where_am_i loop
    play bgsound sfxloop_wavesnight loop

    show yuri_camp_cap at p4_1
    show yuri sad1 at p4_1
    show goro_camp at p4_2
    show goro normal1 at p4_2
    show yoshinori2_camp at p4_3
    show yoshinori2 worry1 at p4_3
    show aiden_camp at p4_4
    show aiden normal2 at p4_4
    voice audio.yoshinori_v_goro4
    yo "Sir, I’m really concerned about Keitaro and Hiro… Can we at least start a search for them before we leave this place?"
    yo "It’s already late, and if we don’t hurry they could be stranded in the woods for the night."

    show yoshinori2 worry2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "I’m not sure those boys are properly equipped to handle a night out there…"

    show goro angry7 at p4_2
    voice audio.goro_v_hmph1a
    g "Hmph. You’re overreacting to the situation, Yoshinori."
    g "I just received word from a scout that they are hiding on purpose and making the entire situation a joke!"
    g "All those two want is attention, so they’re just playing at being lost to get our sympathy."

    show yuri sad2 at p4_1
    voice audio.yuri_v_conjunction5c2
    yu "Even if that was the case Dad, I’m sure the first place they’ll head back to is the beach…"
    yu "What do you think they’ll do when they find out that we’re gone?"

    show yuri sad3 at p4_1
    voice audio.yuri_v_ohdear1
    yu "The hike is too far to make it from the beach back to camp in the dark. They could really get lost then!"

    show goro talking1 at p4_2
    voice audio.goro_v_annoyed2c
    g "You’re starting to sound like Yoshinori, Yuri. "
    g "They will come crawling back to camp before too long when they realize we aren’t willing to play their little game."

    show goro talking2 at p4_2
    voice audio.goro_v_annoyed4a
    g "After all the trouble they’ve caused, to think they’d continue to try and manipulate their scoutmasters like that! It’s outrageous!"

    hide aiden_camp
    hide aiden normal2
    show aiden2_camp at p4_4
    show aiden2 surprised5 at p4_4
    voice audio.aiden_v_goro6
    a "Whoa, Gramps… I don’t think they’re capable of doing those things…"
    a "Hiro has been working with me for quite some time now, and I don’t think he would do something like that…"

    hide aiden2_camp
    hide aiden2 surprised5
    show aiden_camp at p4_4
    show aiden thinking1 at p4_4
    show goro angry5 at p4_2
    voice audio.goro_v_cocky2
    g "And who asked for your opinion?!"

    show yoshinori2 angry2 at p4_3
    voice audio.yoshinori_v_goro7
    yo "Even still, sir! We can’t just let two scouts go missing, especially after the incident last year!"
    yo "Don’t you think that two missing scouts will only add to the damaged reputation of the camp?"

    show goro angry1 at p4_2
    voice audio.goro_v_request4
    g "I’ve already made my decision. You three will do nothing to help Keitaro and Hiro."
    g "They’ve dug themselves into this hole, so now it’s only fair that they accept the consequences."

    show yuri surprised3 at p4_1
    show goro surprised1 at p4_2
    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at p4_3
    show yoshinori angry4 at p4_3
    hide aiden_camp
    hide aiden thinking1
    show aiden2_camp at p4_4
    show aiden2 surprised4 at p4_4
    voice audio.yoshinori_v_angry2
    yo "I can’t take this anymore! You may refuse to see how serious this is, but didn’t you just hear what I said?!" with vpunch

    hide yoshinori_camp
    hide yoshinori angry4
    show yoshinori2_camp at p4_3
    show yoshinori2 panic2 at p4_3
    yo "We have two missing scouts! Is that not clear enough for you?!"

    voice audio.yoshinori_v_whatmatters1
    yo "Whether or not you believe they’re a bad influence doesn’t matter – their safety is much more important."

    show yoshinori2 angry4 at p4_3
    voice audio.yoshinori_v_annoyed2
    yo "I’m going to search for them. I don’t need your approval to do what I know is right!"

    show goro angry5 at p4_2
    voice audio.goro_v_angry2c
    g "Yoshinori! Don’t you dare walk away from me!"
    g "Don’t you realize that you’re just being played by those boys?! Your naiveté is what doomed this camp in the first place!"

    show yoshinori2 angry5 at p4_3
    voice audio.yoshinori_v_request4a1
    yo "No, sir! You’re the one who doesn’t understand!"

    hide yoshinori2_camp
    hide yoshinori2 angry5
    with dissolve

    show yuri_camp_cap at left
    show yuri surprised3 at left
    show goro_camp at center
    show goro angry5 at center
    show aiden2_camp at right
    show aiden2 surprised4 at right
    with move

    voice audio.goro_v_hey1c
    g "Yoshinori! Get back here!"
    g "Will one of you two stop him?! He doesn’t listen to a word I say!"

    hide aiden2_camp
    hide aiden2 surprised4
    show aiden_camp at right
    show aiden tired2 at right
    voice audio.aiden_v_goro17
    a "You’re the one who’s not listening, Gramps."
    a "Be grateful that Yoshi is brave enough to do what you should have done."

    show aiden angry2 at right
    voice audio.aiden_v_thinking1
    a "I can’t believe that you would really risk the safety of two campers just for your own pride…"
    a "I’m going to help Yoshi. Maybe while we’re gone, you’ll come to your senses."

    hide aiden_camp
    hide aiden angry2
    with dissolve

    show yuri_camp_cap at left2
    show yuri surprised3 at left2
    show goro_camp at right2
    show goro angry9 at right2
    with move

    voice audio.goro_v_insult4a
    g "It’s no wonder this whole damn place is falling apart! "

    show yuri sad4 at left2
    voice audio.yuri_v_goro4b
    yu "Dad… Do you really not see what’s going on here?"

    show goro worry2 at right2
    voice audio.goro_v_confused1a
    g "Yuri… you too?"

    show yuri sad3 at left2
    voice audio.yuri_v_disagree3c2
    yu "I’m sorry Dad, but it’s just not right…"
    yu "You know how much Yoshi looks up to you… And yet you continue to fall further and further down this path of anger…"
    g "..."

    show yuri sigh2 at left2
    voice audio.yuri_v_doubt4
    yu "All of this…? Over a silly picture?"
    yu "When did you become so cruel…?"

    show goro angry4 at right2
    voice audio.goro_v_angry2b
    g "Now don’t you test my patience too, Yuri."
    g "Let them search all they want, but I will not stay here and wait for them."
    g "We have already packed up. I will not stay here for another night."

    show goro angry2 at right2
    voice audio.goro_v_rush2b
    g "We’re leaving this place now, with or without them. And that’s final!"

    hide goro_camp
    hide goro angry2
    with dissolve

    show yuri tired1 at left2
    voice audio.yuri_v_sigh1
    yu "*sigh*"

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

    scene bg_cave_night_campfire with fade
    $ location = location_pit
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound bonfire loop
    play bgsound2 night loop

    show keitaro_camp at left2
    show keitaro pain2 at left2
    show hiro2_camp at right2
    show hiro2 sad3 at right2
    voice audio.keitaro_v_sick3c
    k "Brr… I’m already shivering…"

    show keitaro smile2 at left2
    voice audio.keitaro_v_relief2
    k "Good thing we managed to get this fire started."
    hi "..."

    hide keitaro_camp
    hide keitaro smile2
    show keitaro2_camp at left2
    show keitaro2 talking2 at left2
    show keitaro_sweat2 at left2
    voice audio.keitaro_v_thinking4a
    k "Y-You must be hungry too, right…? I think I have an energy bar right here in my pocket."
    k "I think this will be enough to get us through the night…"
    hi "..."

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_hiro9
    k "Hiro…? Why are you so quiet…?"

    show hiro2 sigh1 at right2
    voice audio.hiro_v_sigh1
    hi "I-It’s nothing…"

    voice audio.keitaro_v_thinking5a
    k "Come on, you can tell me! What are you thinking about?"

    show hiro2 sad2 at right2
    voice audio.hiro_v_apology1
    hi "I'm sorry, Keitaro... I've brought you nothing but trouble today... It was supposed to be fun for the both of us…"

    voice audio.keitaro_v_confused2
    k "Hiro... What are you talking about? I did have fun with you these past days. I wouldn’t have experienced any of this if it weren’t for you."

    voice audio.hiro_v_sigh1
    hi "It’s just, when I heard from Sir Goro that you were going to be expelled… I felt like all the fun we were having here was going to be over already…"

    show keitaro2 sad1 at left2
    k "{i}(Hiro is obviously still upset about earlier…){/i}"
    k "{i}(He’s definitely blaming himself for what happened today…){/i}"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at left2
    show keitaro compassion3 at left2
    voice audio.keitaro_v_cheerup
    k "Come on, Hiro! Looking so down doesn't suit you at all!"
    k "I like seeing you all bright and sunny, like you always are!"

    show hiro2 sad4 at right2
    voice audio.hiro_v_conjunction2a
    hi "I guess I’m just not up for it today, Keitaro…"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_encourage2
    k "Here, Hiro. Come sit next to me by the fire! It will warm you up!"

    scene cg hiro5_1 with fade
    hi "..."

    voice audio.hiro_vsh4_line1
    hi "This feels nice, Keitaro… It’s really warm…"

    voice audio.hiro_vsh4_line2
    hi "I wish we could stay like this forever…"

    show cg hiro5_2 with Dissolve(0.25)
    voice audio.keitaro_vsh4_line1
    k "Then everyone would be worried sick about us."

    show cg hiro5_3 with Dissolve(0.25)
    voice audio.hiro_vsh4_line3
    hi "I mean... It’s just that… I can’t help but feel thankful that we get to spend time together, just the two of us, like this…"

    voice audio.hiro_vsh4_line4
    hi "I still remember the times you would always come over to my place…"

    show cg hiro5_4 with Dissolve(0.25)
    voice audio.hiro_vsh4_line5
    hi "It’s so sad that as we grow older, we don’t really get to hang out as much anymore…"

    voice audio.keitaro_vsh4_line2
    k "Hiro... "

    voice audio.hiro_vsh4_line6
    hi "Well… At least we’re together, right…? For now…"

    show cg hiro5_5 with Dissolve(0.25)
    k "{i}(Hiro seems so worried about not being able to get together with me in the future…){/i}"

    k "{i}(Seeing him dwelling on these negative thoughts so much makes me feel like there’s something I don’t understand about him yet…){/i}"

    k "{i}(Is this what my other friends were telling me about..?){/i}"

    show cg hiro5_6 with Dissolve(0.25)
    voice audio.hiro_vsh4_line7
    hi "Keitaro… "

    voice audio.keitaro_vsh4_line3
    k "Y-Yes, Hiro?"

    voice audio.hiro_vsh4_line8
    hi "How long have we been friends…?"

    voice audio.keitaro_vsh4_line4
    k "U-Umm… Ever since kindergarten, Hiro. "

    show cg hiro5_7 with Dissolve(0.25)
    voice audio.hiro_vsh4_line9
    hi "It’s already been that long, huh...?"

    show cg hiro5_8 with Dissolve(0.25)
    voice audio.keitaro_vsh4_line5
    k "Yeah, you used to have the same hair color as me back then! "

    voice audio.keitaro_vsh4_line6
    k "Your mom would always scold you whenever you showed up with your hair dyed orange."

    voice audio.hiro_vsh4_line10
    hi "I kept dyeing my hair like this because of that superhero we used to watch back then."

    show cg hiro5_9 with Dissolve(0.25)
    voice audio.keitaro_vsh4_line7
    k "Speaking of your hair, I’ve wanted to ask you…"

    voice audio.keitaro_vsh4_line8
    k "Is that the hairpin I gave you back then…?"

    show cg hiro5_10 with Dissolve(0.25)
    voice audio.hiro_vsh4_line11
    hi "Oh, this? Yeah, I’ve been wearing this the whole time we’ve been at camp."

    voice audio.hiro_vsh4_line12
    hi "Did you just notice it now?"

    voice audio.keitaro_vsh4_line9
    k "N-No! I actually noticed it the very first time I saw you at the entrance arch! "

    voice audio.keitaro_vsh4_line10
    k "I just never got a chance to really talk about it with you…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "I just never got a chance to really talk about it with you…{fast}"
        "It looks cute on you.":
            $ working = True
            $ score_hiro += 2
            show cg hiro5_13 with Dissolve(0.25)
            voice audio.keitaro_vsh4_line11d
            k "I think you look really cute with it in your hair!"

            voice audio.hiro_vsh4_line13d
            hi "Really? You think it’s cute?"

            voice audio.keitaro_vsh4_line12d
            k "Y-Yeah! It fits you perfectly!"
        "I'm glad that you kept it all this time.":
            $ working = True
            $ score_hiro += 1
            show cg hiro5_12 with Dissolve(0.25)
            voice audio.keitaro_vsh4_line11c
            k "I was really glad to see that you kept it all this time!"

            voice audio.hiro_vsh4_line13c
            hi "You were…?"

            voice audio.keitaro_vsh4_line12c
            k "Yeah! Of course!"
        "I wish I could've given you something better.":
            $ working = True
            show cg hiro5_11 with Dissolve(0.25)
            voice audio.keitaro_vsh4_line11b
            k "I wish I could’ve given you something better than just a small hairpin, though…"

            voice audio.hiro_vsh4_line13b
            hi "Don’t say that, Keitaro! This is more than enough!"
        "You kinda look like a girl with it.":
            $ working = True
            $ score_hiro -= 1
            show cg hiro5_11 with Dissolve(0.25)
            voice audio.keitaro_vsh4_line11a
            k "I thought it kind of makes you look like a girl…"

            voice audio.hiro_vsh4_line13a
            hi "Oh…"

            voice audio.keitaro_vsh4_line12a
            k "Ah! I meant it in a good way..!"

    show cg hiro5_14 with Dissolve(0.25)
    voice audio.hiro_vsh4_line14
    hi "This hairpin is really special to me…"

    voice audio.hiro_vsh4_line15
    hi "Whenever you weren’t around, I always had this hairpin to remind me of you…"

    voice audio.hiro_vsh4_line16
    hi "It made me feel like a part of you was always with me."

    voice audio.keitaro_vsh4_line13
    k "H-Hiro…"

    show cg hiro5_15 with Dissolve(0.25)
    voice audio.hiro_vsh4_line17
    hi "Do you remember the day that you gave me this hairpin?"

    voice audio.keitaro_vsh4_line14
    k "Umm… All I can remember is it was on your birthday, wasn’t it?"

    voice audio.hiro_vsh4_line18
    hi "Yeah… And all I wanted to do was go out and celebrate it with you."

    voice audio.hiro_vsh4_line19
    hi "I asked you if we could go out and spend it together, and you agreed to come with me."

    show cg hiro5_16 with Dissolve(0.25)
    voice audio.hiro_vsh4_line20
    hi "I was really happy…"

    play music autumn_racoon_slow loop fadein 2.0
    show cg hiro5_17 with Dissolve(0.25)
    voice audio.hiro_vsh4_line21
    hi "We went to the arcade that we love and played lots of games!"

    voice audio.keitaro_vsh4_line15
    k "Oh yeah! I remember now too! We had tons of fun that day!"

    show cg_fade at truecenter
    show fx_hiro6a at fx_pos with Dissolve(0.25)

    voice audio.hiro_vsh4_line22
    hi "Yeah... That’s where I happened to see a stuffed raccoon toy in the crane machine."

    voice audio.hiro_vsh4_line23
    hi "I really wanted it, but I stunk at that game…"

    voice audio.hiro_vsh4_line24
    hi "I spent almost all of my money trying to get it, but I couldn’t get it no matter how hard I tried."

    voice audio.hiro_vsh4_line25
    hi "At some point, I just gave up and decided to use the rest of our pocket money to get us some drinks from the counter instead."

    hide fx_hiro6a
    show fx_hiro6b at fx_pos
    with dissolve

    voice audio.hiro_vsh4_line26
    hi "Then, when I came back, you were holding this hairpin in your hand and started apologizing…"

    voice audio.hiro_vsh4_line27
    hi "You said you ran out of money trying to get the raccoon toy, but all you could manage was to get the hairpin."

    voice audio.hiro_vsh4_line28
    hi "You may not remember it, but that hairpin was the best present I’ve ever gotten."

    voice audio.hiro_vsh4_line29
    hi "It meant so much to me that you’d be willing to do everything you could, just to make me happy…"

    hide cg_fade
    hide fx_hiro6b
    with dissolve

    show cg hiro5_18 with Dissolve(0.25)
    voice audio.keitaro_vsh4_line16
    k "Hiro…"

    voice audio.hiro_vsh4_line30
    hi "I was so happy then… And I’m always so happy when I’m around you, Keitaro."

    voice audio.hiro_vsh4_line31
    hi "And when you agreed to go to this summer camp with me and spend your summer vacation here, you don’t know how happy I was! "

    voice audio.hiro_vsh4_line32
    hi "I’ve been so glad to get to spend every day with you here, Keitaro. It’s like a dream come true… because… "

    show cg hiro5_19 with Dissolve(0.25)
    voice audio.hiro_vsh4_line33
    hi "…I don’t just think of you as my friend, Keitaro..."

    voice audio.hiro_vsh4_line34
    hi "T-To me, you’re so much more than that… "

    voice audio.hiro_vsh4_line35
    hi "I…"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg hiro6_1 with dissolve
    play music seagaze loop
    $ renpy.pause (1.0, hard=True)

    voice audio.hiro_vsh4_line36
    hi "I really like you, Keitaro."
    k "...!"

    show cg hiro6_2 with Dissolve(0.25)
    k "{i}(I can’t explain what I’m feeling right now… Having Hiro's soft lips touch mine, I just can’t help but kiss him back…){/i}"

    show cg hiro6_3 with Dissolve(0.25)
    $ renpy.pause (1.0, hard=True)
    k "{i}(I’ve been such a fool this whole time…){/i}"
    k "{i}(I didn’t realize your feelings were this strong, Hiro…){/i}"

    scene cg black with fade

    k "{i}As we continued to kiss, I completely forgot that we were trapped in the pit…{/i}"
    k "{i}I didn’t know what got into me, but my hands started unbuttoning Hiro’s shirt, touching his body all over, again and again, just to see that priceless face he made whenever he was turned on…{/i}"
    k "{i}But before I could make another move, Hiro once again placed himself on top of me…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg black with fade
    $ location = location_pit
    show screen location
    show screen timeline
    show screen quick_menu
    play music seagaze loop
    play bgsound bonfire loop
    play bgsound2 cavedrip loop

    jump day17_hiro_4

label day17_aftersxhiro:

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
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
    yu "Maybe we should’ve stayed back there and waited for them—"

    show goro annoyed5 at right2
    voice audio.goro_v_insult1a
    g "And what?! Make the entire camp wait the whole night?!"
    g "As if those two troublemakers haven’t already caused enough problems for this camp."

    show goro angry8 at right2
    voice audio.goro_v_thinking2a
    g "Yoshinori should have never let them join in the first place!"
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

    show natsumi_camp at p5_3
    show natsumi confused1 at p5_3
    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.yuri_v_surprised1a
    yu "Oh my, what brings you boys here at this time of the night?"

    hide natsumi_camp
    hide natsumi confused1
    show natsumi2_camp at p5_3
    show natsumi2 shy2 at p5_3
    voice audio.natsumi_v_apology2a
    n "We’re sorry for the sudden intrusion, Ms. Yuri… W-We just wanted to ask! Has there been any news on Keitaro and Hiro?"

    show yuri sad2 at p5_1
    voice audio.yuri_v_conjunction5b
    yu "Unfortunately, we haven’t heard anything yet, Natsumi…"
    yu "But, don’t worry… Aiden and Yoshinori are already searching for them."

    show yuri compassion3 at p5_1
    yu "I’m sure they’re working as hard as they can to bring them back safely!"

    show yuri surprised3 at p5_1
    show natsumi2 talking2 at p5_3
    voice audio.natsumi_v_idea1
    n "If I could, I’d like to offer my assistance in searching for them!"

    hide yoichi2_camp
    hide yoichi2 normal1
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_agree9a2
    yi "Count me in too! Those two idiots don’t have the same instincts as I do in the wild, so there’s no way I can just leave them alone in the woods!"

    show hunter talking1 at p5_4
    voice audio.hunter_v_request1
    hu "I-I want to help as well... I may not know the outdoors very well, but Keitaro and Hiro are my friends. I can’t just rest while they’re in trouble."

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

    show natsumi sad1 at p5_3
    voice audio.natsumi_v_request2
    n "Keitaro and Hiro are our friends, sir. Friends don’t abandon each other when they’re in need."

    show natsumi talking4 at p5_3
    n "We’ll always stand up and help them if we can."

    show yoichi angry2 at p5_5
    voice audio.yoichi_v_apology3
    yi "Those two may be dorks but I don’t wanna see them hurt or anything!"

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p5_4
    show hunter sad3 at p5_4
    voice audio.hunter_v_doubt1
    hu "I-I was able to make friends here thanks to them… I think this is the least I can do to thank them for all they’ve done for me…"

    show hunter angry1 at p5_4
    voice audio.hunter_v_conjunction2c
    hu "Besides! If we have more people looking, we’ll cover more ground, and find them quicker!"

    show goro2 angry2 at p5_2
    show yoichi normal1 at p5_5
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
    voice audio.goro_v_yuri7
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
    show yoichi_camp at p4_4
    show yoichi angry2 at p4_4
    with move

    hide yoichi_camp
    hide yoichi angry2
    show yoichi2_camp at p4_4
    show yoichi2 confused3 at p4_4
    voice audio.yoichi_v_soo1b
    yi "Soo… Is that how you guys handle everyday problems?"

    show natsumi angry1 at p4_2
    voice audio.natsumi_v_shh1a
    n "Shh, Yoichi!"

    show yuri sigh1 at p4_1
    voice audio.yuri_v_apology3
    yu "I-I’m sorry you had to see that, boys…"

    show hunter compassion2 at p4_3
    voice audio.hunter_v_compassion1b
    hu "I-It’s alright, Ms. Yuri…"
    hu "We know that you’re just as worried about Keitaro and Hiro as we are."

    show yoichi2 tired3 at p4_4
    voice audio.yoichi_v_relief3
    yi "At least that old man finally agreed to do something. It took him long enough!"

    show yuri worry2 at p4_1
    voice audio.yuri_v_confident4a
    yu "Don’t be too hard on him, boys… His mind is just clouded…"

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
    hide yoichi2_camp
    hide yoichi2 tired3
    with dissolve

    show yuri worry1 at p4_1
    voice audio.yuri_v_sigh1
    yu "I just hope everything turns out fine…"
    yu "Please be safe, Hiro, Keitaro…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cave_night_campfire with fade
    $ location = location_pit
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play bgsound2 bonfire loop

    show keitaro_camp at left3
    show keitaro compassion1 at left3
    show hiro2_camp at right3
    show hiro2 tired3 at right3
    k "{i}(Hiro is sleeping so peacefully…){/i}"
    k "{i}(You must be really tired and hungry from today.){/i}"
    k "..."
    k "{i}(Seeing you cling to me like this… I can’t help but remember how you kissed my lips and said that you like me…){/i}"
    k "{i}(There’s no denying that when you said that to me, you wanted more than to just be friends.){/i}"
    k "{i}(This must be what my other friends meant when they said I didn’t realize something about you.){/i}"
    k "{i}(When I heard you say those words, I don’t know why I couldn’t bring myself to respond the same way.){/i}"

    hide keitaro_camp
    hide keitaro compassion1
    show keitaro2_camp at left3
    show keitaro2 normal2 at left3
    k "{i}(But then I ended up doing more things to you than I was supposed to… Things that friends don’t normally do to each other…){/i}"
    k "{i}(Does that mean that I feel the same way as you do?){/i}"
    k "{i}(Do I get to say that I like you just because we’ve been best friends for so long?){/i}"

    show keitaro2 sigh4 at left3
    k "{i}(I feel like I’m being so unfair to you… Doing those things with you even when I’m not sure about myself…){/i}"
    k "{i}(I don’t want to take you for granted, so I hope you can give me more time to realize exactly what you mean to me, Hiro.){/i}"

    show keitaro2 awkward1 at left3
    show hiro2 tired1 at right3
    voice audio.hiro_v_keitaro11
    hi "Mmnn… You’re still awake, Keitaro? Is everything alright…?"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Mmnn… You’re still awake, Keitaro? Is everything alright…?{fast}"
        "It's nothing.":
            $ working = True
            $ score_hiro -= 1
            show keitaro2 compassion2 at left3
            voice audio.keitaro_v_agree2
            k "O-Oh, it’s nothing, Hiro!"
            k "I was thinking of something, is all…"

            show hiro2 relief1 at right3
            voice audio.hiro_v_thinking1
            hi "Oh, well don’t think too much right now…."

            show hiro2 relief4 at right3
            voice audio.hiro_v_exhale1a
            hi "You need to rest too… Let’s sleep…"

            show keitaro2 compassion1 at left3
            voice audio.keitaro_v_agree1
            k "O-Okay…"
        "I was just watching you sleep.":
            $ working = True
            show keitaro2 compassion2 at left3
            voice audio.keitaro_v_agree2
            k "O-Oh..! I was just watching you sleep, is all…"

            show hiro2 relief1 at right3
            voice audio.hiro_v_thinking1
            hi "Don’t go all creepy on me, Keitaro…"

            show hiro2 relief4 at right3
            voice audio.hiro_v_exhale1a
            hi "You need to rest too… Let’s sleep…"

            show keitaro2 compassion1 at left3
            voice audio.keitaro_v_agree1
            k "O-Okay…"
        "*snuggle closer*":
            $ working = True
            $ score_hiro += 1
            show keitaro2_camp at left4
            show keitaro2 smile1 at left4
            show hiro2_camp at right4
            show hiro2 tired1 at right4
            with move

            k "*snuggles closer to Hiro*"

            show hiro2 compassion2 at right4
            voice audio.hiro_v_sad3
            hi "Aww, Keitaro~"
            hi "Let’s get some sleep… we’ve had a long day."

            show keitaro2 smile1 at left4
            voice audio.keitaro_v_agree1
            k "Okay, Hiro~ Good night."
        "You're so cute when you sleep.":
            $ working = True
            $ score_hiro += 2
            show keitaro2 laugh2 at left3
            voice audio.keitaro_v_laugh4
            k "I just couldn’t help but notice how cute you are when you sleep…"

            show hiro2 compassion1 at right3
            voice audio.hiro_v_sad3
            hi "Aww, Keitaro~"
            hi "You’re so sweet… But we need to get some sleep."

            show keitaro2_camp at left4
            show keitaro2 compassion1 at left4
            show hiro2_camp at right4
            show hiro2 smile2 at right4
            with move

            hi "*snuggles closer* "
            hi "Come on, I’m sure we’ll be found first thing in the morning, so we better rest while we can~"

            show keitaro2 smile1 at left4
            voice audio.keitaro_v_agree1
            k "Okay, Hiro~ Good night."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()
    jump day18_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
