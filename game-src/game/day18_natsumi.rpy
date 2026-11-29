label day18_natsumi:
    $ day = timeline_day18
    $ day_num = "Day 18"
    $ time = timeline_timeday
    scene bg_tent_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop

    show natsumi2_sleep at p4_1
    show natsumi2 worry1 at p4_1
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

    show hunter2 compassion4 at p4_4
    voice audio.hunter_v_laugh2
    hu "*chuckle* I didn’t think Keitaro would take this kind of picture…"

    show natsumi2 shy1 at p4_1
    voice audio.natsumi_v_guys1a
    n "G-Guys…! We shouldn’t be laughing at this..."

    show natsumi2_sleep at p5_2
    show natsumi2 worry1 at p5_2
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

    show natsumi2 sad2 at p5_2
    voice audio.natsumi_v_unsure2
    n "It’s about the picture you took, Keitaro..."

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


    n "But who else could’ve done this…?"

    voice audio.keitaro_v_thinking4c
    k "I-I don’t know… I really don’t remember taking this picture…"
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
    hi "Haha! Great idea, Wolfboy! I can’t wait to see the look on their faces!"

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

    show natsumi2 panic1 at p5_2
    voice audio.natsumi_v_annoyed1
    n "H-Hey! Come back here, you two! Don’t bring that thing outside!"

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
    n "Yoichi! Please stop sharing that photo around!"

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
    voice audio.hiro_v_agree4e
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
    g "I should have never trusted you that these boys are any different from last year’s batch!"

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
    voice audio.goro_v_rage2a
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

    show natsumi2 sad2 at p7_3d
    voice audio.natsumi_v_keitaro5
    n "K-Keitaro…"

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
    n "We’re sorry about what happened..."

    voice audio.hiro_v_apology1
    hi "This is our fault, Keitaro… Yoichi and I shouldn’t have taken that photo outside…"

    show yoichi2 awkward2 at p5_1
    voice audio.yoichi_v_annoyed4
    yi "Tch. Torch-head is right… I guess that’s my bad as well…"

    show hunter sad4 at p5_2
    voice audio.hunter_v_apology5
    hu "I-It’s my fault too… I shouldn’t have made fun of Sir Goro in the first place…"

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

    show natsumi2 surprised1 at p5_5
    voice audio.natsumi_v_wait3
    n "Wait a second… Wasn’t your camera missing before we went out for a swim last night, Keitaro?"

    hide hiro2_sleep
    hide hiro2 confused2
    show hiro_sleep at p5_4
    show hiro confused1 at p5_4
    voice audio.hiro_v_question1
    hi "Eh? But it was right here this morning, along with that picture…."

    show hunter talking2 at p5_2
    voice audio.hunter_v_agree4c2
    hu "Yeah, Keitaro even offered to let us see the photos…"

    show keitaro2 worry1 at p5_3
    voice audio.keitaro_v_but1
    k "Natsumi’s telling the truth! It was definitely missing last night…! "
    k "I just can’t understand how it was missing from our tent last night and just suddenly back here with that picture this morning! "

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
    hide yoichi2 sad2
    show yoichi_sleep at p5_1
    show yoichi angry6 at p5_1
    voice audio.yoichi_v_question1c2
    yi "What the hell?! Are you seriously accusing me, Mr. Not-So-Perfect?! I don’t even know how to use that stupid camera!"
    yi "You’re the first one to point your finger. How do we know it wasn’t you?!"

    hide natsumi2_sleep
    hide natsumi2 shy2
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
    yi "Why don’t you all ask Torch-head?! He’s the one who snooped through Frogboy’s stuff and found that picture! "

    show hiro angry1 at p5_4
    voice audio.hiro_v_question2
    hi "Huh?! But I wasn’t the one who took the picture, dummy! I'd never use Keitaro's camera for something stupid like that."
    hi "It’s just like Natsumi said! If there’s anyone here who would pull a prank like that, it would be you, Wolfboy!"

    show hunter angry1 at p5_2
    voice audio.hunter_v_doubt1
    hu "G-Guys… Pointing fingers at each other isn’t going to help! "

    show hunter shy2 at p5_2
    hu "I don’t think any of us would have done that… So there’s no point arguing over it…"

    show hiro angry2 at p5_4
    voice audio.hiro_v_doubt1
    hi "Oh, really? You have been awful quiet this whole time."

    show hiro angry5 at p5_4
    hi "Maybe you’re the one who took that picture, and now you’re just trying to cover it up by getting us all to forget about it!"

    show hunter worry1 at p5_2
    voice audio.hunter_v_question3b1
    hu "W-What…?"

    show hunter worry2 at p5_2
    voice audio.hunter_v_surprised3b1
    hu "I would never do that! Especially not to Keitaro…"

    hide yoichi_sleep
    hide yoichi angry1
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
    k "The camera that took the photo was mine… "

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

    hide keitaro2_camp
    hide keitaro2 panic1
    hide goro_camp
    hide goro angry2
    with dissolve

    show yoichi_camp at p4_1
    show yoichi angry1 at p4_1
    show hiro_camp at p4_2
    show hiro angry1 at p4_2
    show natsumi2_camp at p4_3
    show natsumi2 worry1 at p4_3
    show hunter_camp_cap at p4_4
    show hunter worry1 at p4_4
    with dissolve

    voice audio.hunter_v_sigh2
    hu "This is getting bad… "

    show hiro talking1 at p4_2
    voice audio.hiro_v_natsumi1
    hi "Natsumi! You should do something…!"

    show natsumi2 panic1 at p4_3
    voice audio.natsumi_v_question3a
    n "W-What? M-Me? "

    show hiro angry1 at p4_2
    voice audio.hiro_v_agree4c
    hi "Yeah, you’re the one who can talk to the scoutmasters best! "

    show yoichi annoyed1 at p4_1
    voice audio.yoichi_v_hey2
    yi "And you’re the one who was with Frogboy when the camera was missing last night! "

    show natsumi2 sad1 at p4_3
    voice audio.natsumi_v_i1
    n "I… "

    show yoichi talking1 at p4_1
    voice audio.yoichi_v_rush4c
    yi "Come on! You can’t let Frogboy get kicked out like this! "

    hide yoichi_camp
    hide yoichi talking1
    hide hiro_camp
    hide hiro angry1
    hide hunter_camp_cap
    hide hunter worry1
    with dissolve

    show natsumi2_camp at center
    show natsumi2 talking2 at center
    with move

    show keitaro_camp at left
    show keitaro worry1 at left
    show goro_camp at right
    show goro angry1 at right
    with dissolve

    hide natsumi2_camp
    hide natsumi2 talking1
    show natsumi_camp at center
    show natsumi sad2 at center
    voice audio.natsumi_v_goro2
    n "S-Sir! If I may… Knowing Keitaro… I just have to say it was probably someone else who took the photo! "

    show goro angry1 at right
    voice audio.goro_v_angry1c
    g "I can’t believe how blindly you defend someone who is obviously at fault!"
    g "You think I’m going to believe what you have to say after that?! This is his camera! And he has already taken responsibility for it."

    show goro angry8 at right
    voice audio.goro_v_cocky1
    g "If you are going to defend him, you should at least have proof he did not do it first!"

    hide natsumi_camp
    hide natsumi sad2
    show natsumi2_camp at center
    show natsumi2 panic1 at center
    voice audio.natsumi_v_but3
    n "B-But, sir…! Keitaro couldn’t have taken that photo. It’s been missing since last night before Scoutmaster Yoshi came to invite everyone out for an activity! "
    n "We all just woke up this morning with the camera back in our tent along with the photo already inside! "

    show goro confused3 at right
    voice audio.goro_v_confused1b
    g "Invited you out for an activity? Last night? What do you mean?"

    show natsumi2 surprised1 at center
    show natsumi_sweat2 at center
    n "...!"

    show keitaro_camp at p4_1
    show keitaro awkward1 at p4_1
    show natsumi2_camp at p4_2
    show natsumi2 worry1 at p4_2
    show natsumi_sweat2 at p4_2
    show goro_camp at p4_3
    show goro confused3 at p4_3
    with move

    show yoshinori2_camp at p4_4
    show yoshinori2 panic2 at p4_4
    with dissolve

    voice audio.yoshinori_v_panic1
    yo "A-Ah, sir what Natsumi meant was—"

    show goro angry2 at p4_3
    voice audio.goro_v_rage1c
    g "Silence! I’m talking to Mr. Hamasaki!" with vpunch
    g "Didn’t I strictly set a night curfew? I thought everybody was already inside their tents after dinner?!"

    show goro angry1 at p4_3
    voice audio.goro_v_rush1
    g "Why were you and Mr. Nagame outside last night?"

    show natsumi2 panic1 at p4_2
    voice audio.natsumi_v_panic2
    n "W-Well… it wasn’t just me! I was with my friends and the scoutmaster!"

    hide keitaro_camp
    hide keitaro awkward1
    show keitaro2_camp at p4_1
    show keitaro2 worry1 at p4_1
    voice audio.keitaro_v_natsumi5
    k "W-Wait, Natsumi--!!"

    show goro confused3 at p4_3
    voice audio.goro_v_confused3c
    g "A scoutmaster…? What are you implying?!"
    g "I was told that all scoutmasters were only out last night to patrol the area for any leftover garbage to pick up."

    show goro angry1 at p4_3
    voice audio.goro_v_angry2a
    g "Are you just lying to cover up his prank?! "

    show natsumi2 panic1 at p4_2
    voice audio.natsumi_v_i2
    n "N-No, sir! I- "

    show goro angry2 at p4_3
    voice audio.goro_v_impatient1
    g "I will ask you one last time, boy. If you don’t tell me the truth then I will have no choice but to see you as an accomplice to this prank! "

    $ shuffle_menu()
    $ working = False
    menu:
        g "I will ask you one last time, boy. If you don’t tell me the truth then I will have no choice but to see you as an accomplice to this prank! {fast}"
        "Natsumi has nothing to do with this.":
            $ working = True
            $ score_natsumi += 2
            show keitaro2 worry2 at p4_1
            voice audio.keitaro_v_goro2
            k "B-But, sir! Natsumi has nothing to do with this…!"

            show goro angry2 at p4_3
            voice audio.goro_v_rage1a
            g "Stop trying to cut in! There’s something you’re all not telling me!"

            show goro angry2 at p4_3
            show natsumi2 panic1 at p4_2
            voice audio.goro_v_rush1
            g "Now tell me, Mr. Hamasaki?! What happened last night?!" with vpunch
        "Natsumi's telling the truth.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 worry2 at p4_1
            voice audio.keitaro_v_goro2
            k "B-But, sir! Natsumi really is telling the truth!"

            show goro angry2 at p4_3
            voice audio.goro_v_rage1a
            g "Stop trying to cut in! There’s something you’re all not telling me!"

            show goro angry2 at p4_3
            show natsumi2 panic1 at p4_2
            voice audio.goro_v_rush1
            g "Now tell me, Mr. Hamasaki?! What happened last night?!" with vpunch
        "You don't have to defend me, Natsumi.":
            $ working = True
            show keitaro2 shy1 at p4_1
            voice audio.keitaro_v_natsumi3
            k "N-Natsumi… You don’t have to defend me. You might get in trouble too…"

            show natsumi2 worry1 at p4_2
            voice audio.natsumi_v_keitaro7
            n "B-But, Keitaro!"

            show natsumi2 panic1 at p4_2
            show goro angry2 at p4_3
            voice audio.goro_v_rush1
            g "ANSWER ME, MR. HAMASAKI!!" with vpunch
        "Don't tell Sir Goro, Natsumi.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 shy1 at p4_1
            voice audio.keitaro_v_natsumi3
            k "N-Natsumi, please don’t tell Sir Goro that-"

            show natsumi2 panic2 at p4_2
            voice audio.natsumi_v_keitaro7
            n "B-But, Keitaro!"

            show natsumi2 panic1 at p4_2
            show goro angry2 at p4_3
            voice audio.goro_v_rush1
            g "ANSWER ME, MR. HAMASAKI!!" with vpunch

    show natsumi2 panic1 at p4_2
    n "!!!"

    voice audio.natsumi_v_unsure1a
    n "We… We were outside because… Scoutmaster Yoshi invited all of us to go night swimming…"

    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_but1
    n "But—"

    hide goro_camp
    hide goro angry2
    show goro2_camp at p4_3
    show goro2 panic3 at p4_3
    voice audio.goro_v_question4b
    g "YOU WHAT?!"

    hide yoshinori2_camp
    hide yoshinori2 panic2
    show yoshinori_camp at p4_4
    show yoshinori panic1 at p4_4
    voice audio.yoshinori_v_goro2
    yo "I can explain, sir...! Last night’s swimming was completely under my supervision and—"

    show goro2 angry2 at p4_3
    voice audio.goro_v_rage1a
    g "Enough!! I can’t believe not one of you can obey the few simple rules I’ve set! This whole trip was a mistake!"

    show goro2 angry8 at p4_3
    voice audio.goro_v_yoshinori4
    g "Yoshinori! Not only you mishandled your campers by letting them pull this childish prank on their superiors, but you’ve also gone so far as to encourage them to break the rules!"
    g "What kind of scoutmaster are you?!"

    show yoshinori panic3 at p4_4
    voice audio.yoshinori_v_goro8
    yo "B-But sir… Everyone’s here, safe and sound! Isn’t that what matters? We were all just enjoying our time and—"

    show goro2 angry2 at p4_3
    voice audio.goro_v_rage1d
    g "I DON’T WANT TO HEAR YOUR EXCUSES!"

    show keitaro2_camp at p5_1
    show keitaro2 sad1 at p5_1
    show natsumi2_camp at p5_2
    show natsumi2 worry1 at p5_2
    hide natsumi_sweat2
    show goro2_camp at p5_3
    show goro2 angry2 at p5_3
    show yoshinori_camp at p5_4
    show yoshinori panic1 at p5_4
    with move

    show yuri_camp at p5_5
    show yuri worry2 at p5_5
    with dissolve

    voice audio.yuri_v_goro1b
    yu "D-Dad… Please…"
    yu "The campers… they’re scared of you…"

    show goro2 surprised6 at p5_3
    g "..."

    show goro2 angry2 at p5_3
    voice audio.goro_v_aiden1
    g "YOU."

    show keitaro2_camp at p6_1
    show keitaro2 awkward1 at p6_1
    show natsumi2_camp at p6_2
    show natsumi2 worry1 at p6_2
    show goro2_camp at p6_3
    show goro2 angry2 at p6_3
    show yoshinori_camp at p6_4
    show yoshinori panic1 at p6_4
    show yuri_camp at p6_5
    show yuri worry2 at p6_5
    with move

    show aiden2_camp at p6_6
    show aiden2 panic1 at p6_6
    with dissolve

    voice audio.aiden_v_surprised3a
    a "A-Ah! Y-Yes, sir?"

    show goro2 angry8 at p6_3
    voice audio.goro_v_request1
    g "Break down these tents and pack everything up. This trip is over."

    hide goro2_camp
    hide goro2 angry8
    with dissolve

    show keitaro2_camp at p5_1
    show keitaro2 awkward1 at p5_1
    show natsumi2_camp at p5_2
    show natsumi2 worry1 at p5_2
    show yoshinori_camp at p5_3
    show yoshinori surprised4 at p5_3
    show yuri_camp at p5_4
    show yuri worry2 at p5_4
    show aiden2_camp at p5_5
    show aiden2 panic1 at p5_5
    with move

    yo "..."

    show natsumi2 sad1 at p5_2
    voice audio.natsumi_v_i1
    n "S-Sir! I… I’m sorry. I… I didn’t mean to…"

    show yoshinori sad1 at p5_3
    voice audio.yoshinori_v_natsumi6
    yo "This isn’t your fault, Natsumi…"
    yo "Please excuse me for a moment… We can talk about this later back at camp…"

    show yoshinori tired1 at p5_3
    voice audio.yoshinori_v_goodbye1
    yo "The rest of you, please pack your things and get ready to leave."

    hide yoshinori_camp
    hide yoshinori talking2
    with dissolve

    show yuri worry1 at p5_4
    voice audio.yuri_v_apology3
    yu "I-I’m very sorry, you two. I’ll go and make sure everything is alright."

    hide aiden2_camp
    hide aiden2 panic3
    show aiden_camp at p5_5
    show aiden sad1 at p5_5
    voice audio.aiden_v_sigh1
    a "I’ll go and disassemble the tents."

    hide aiden_camp
    hide aiden sad1
    hide yuri_camp
    hide yuri worry1
    with dissolve

    show yoichi2_camp at p5_3
    show yoichi2 annoyed1 at p5_3
    show hunter_camp_cap at p5_4
    show hunter sad1 at p5_4
    show hiro_camp at p5_5
    show hiro sad1 at p5_5
    with dissolve

    voice audio.yoichi_v_annoyed5a1
    yi "Way to go, Mr. Perfect. You sold everyone out."

    show natsumi2 sad2 at p5_2
    voice audio.natsumi_v_surprised5a
    n "N-No… I didn’t mean to… "

    show hunter sad2 at p5_4
    voice audio.hunter_v_yoichi4
    hu "D-Don’t be so hard on Natsumi, Yoichi… He was only trying to cover up for Keitaro like we asked…"

    show keitaro2 sad2 at p5_1
    voice audio.keitaro_v_agree4d
    k "Yeah… this isn’t his fault… "

    show natsumi2 sad4 at p5_2
    voice audio.natsumi_v_i1
    n "I… I was only trying to do the right thing…"

    show yoichi2 annoyed2 at p5_3
    voice audio.yoichi_v_annoyed2
    yi "And obviously, you doing the ‘right thing’ only screwed us up even more."

    show hiro angry2 at p5_5
    voice audio.hiro_v_ugh2
    hi "Would you stop that, Yoichi?! You’re not helping at all!"

    show hunter worry1 at p5_4
    voice audio.hunter_v_agree4e
    hu "Hiro’s right… Talking like this is making this worse than it already is…."
    hu "L-Let’s just pack our bags and follow the scoutmasters’ orders for now…"

    hide hiro_camp
    hide hiro angry2
    show hiro2_camp at p5_5
    show hiro2 sad1 at p5_5
    voice audio.hiro_v_keitaro11
    hi "Yeah. Come on, Keitaro, I’ll help you pack up."

    show keitaro2 sad1 at p5_1
    voice audio.keitaro_v_agree5b
    k "A-Alright…"

    show yoichi2 annoyed2 at p5_3
    voice audio.yoichi_v_annoyed2
    yi "Tch! Fine. Screw this and let’s get outta here."

    show natsumi2 sad1 at p5_2
    n "..."

    scene cg black with fade
    k "{i}I couldn’t believe what just happened…{/i}"
    k "{i}Everything fell apart so fast…{/i}"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)
    k "{i}As soon as all the bags and the campsite were packed up, we began our hike back to camp…{/i}"
    k "{i}The air was so tense around us, I couldn’t help but stay quiet, afraid of what was going to happen next…{/i}"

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
    play bgsound sfxloop_forest loop

    show natsumi2_camp at p7_1d
    show natsumi2 sad1 at p7_1d
    show yoichi_camp at p7_3d
    show yoichi annoyed3 at p7_3d
    show hiro2_camp at p7_4d
    show hiro2 sad1 at p7_4d
    show hunter_camp_cap at p7_5d
    show hunter sad3 at p7_5d
    show keitaro2_camp at p7_7d
    show keitaro2 sad1 at p7_7d

    voice audio.hunter_v_doubt2
    hu "Umm… I’m really worried about Natsumi and Keitaro… They look really upset over what happened…"

    show hiro2 sad2 at p7_4d
    voice audio.hiro_v_agree4a
    hi "Yeah, Keitaro went through a lot with Sir Goro… and Natsumi did kinda tell on the scoutmasters…"

    show yoichi annoyed1 at p7_3d
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh! I don’t get why Mr. Perfect didn’t just make up some stupid excuse so things wouldn't get worse like that?!"

    show hunter worry1 at p7_5d
    voice audio.hunter_v_denial4
    hu "But Sir Goro would find out the truth sooner or later, Yoichi… Then he’d have even less reason to trust everyone…"

    show yoichi angry1 at p7_3d
    voice audio.yoichi_v_angry4
    yi "I’m just so pissed! Isn’t it bad enough that stupid photo came outta nowhere? Did Mr. Perfect have to rat everyone out too!? "
    yi "What did he think was gonna happen if he suddenly told the old geezer about night swimming?!"

    show hunter talking2 at p7_5d
    voice audio.hunter_v_conjunction4b2
    hu "W-Well… We all know Natsumi isn’t the kind of person who’d lie to the scoutmasters. It would be the last thing he’d ever do…"

    show hiro2 worry1 at p7_4d
    voice audio.hiro_v_agree1
    hi "Yeah. Even if he did that, I’m pretty sure the scoutmasters would’ve seen right through him."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p7_3d
    show yoichi2 annoyed2 at p7_3d
    voice audio.yoichi_v_annoyed2
    yi "Tch… I’m just sayin’ none of this would’ve happened if he didn’t stick to the rules like an idiot so much!"

    hide hiro2_camp
    hide hiro2 worry1
    show hiro_camp at p7_4d
    show hiro angry1 at p7_4d
    voice audio.hiro_v_ugh2
    hi "Would you give Natsumi a break, Wolfboy?! We’re the ones who pushed him to defend Keitaro in the first place!"
    hi "And besides, I’m more worried about Keitaro… I’ve never seen him this upset… "

    hide hunter_camp_cap
    hide hunter talking2
    show hunter2_camp_cap at p7_5d
    show hunter2 thinking2 at p7_5d
    voice audio.hunter_v_unsure2
    hu "I’m not really sure what to do to cheer Keitaro up at this point either. We’re all part of the reason he’s in this mess… "

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p7_4d
    show hiro2 confused2 at p7_4d
    voice audio.hiro_v_conjunction2a
    hi "Maybe we should ask Natsumi to talk to Keitaro… They’re the ones who took Sir Goro's scolding after all..."

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p7_3d
    show yoichi angry2 at p7_3d
    voice audio.yoichi_v_apology2
    yi "Then let’s just ask him already! He’s right there!"

    hide keitaro2_camp
    hide keitaro2 sad1
    with dissolve

    show natsumi2_camp at p4_1
    show natsumi2 surprised1 at p4_1
    show yoichi_camp at p4_2
    show yoichi angry1 at p4_2
    show hiro2_camp at p4_3
    show hiro2 sad1 at p4_3
    show hunter2_camp_cap at p4_4
    show hunter2 normal1 at p4_4
    with move

    voice audio.yoichi_v_hey2
    yi "Hey, Mr. Perfect!"

    show natsumi2 surprised1 at p4_1
    voice audio.natsumi_v_guys1b2
    n "O-Oh, guys…"

    show natsumi2 sad2 at p4_1
    voice audio.natsumi_v_i1
    n "If you’re all mad at me because I spilled about the night swimming, I understand…"

    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_sarcastic2
    yi "Duh! Of course we are! But sulking over here isn’t gonna help anybody! "

    show yoichi_camp at p4_3
    show yoichi annoyed1 at p4_3
    show hiro2_camp at p4_2
    show hiro2 sad1 at p4_2
    with move

    hide hiro2_camp
    hide hiro2 sad1
    show hiro_camp at p4_2
    show hiro angry1 at p4_2
    voice audio.hiro_v_shush1
    hi "Shut it, Wolfboy!"

    hide hunter2_camp_cap
    hide hunter2 normal1
    show hunter_camp_cap at p4_4
    show hunter talking2 at p4_4
    voice audio.hunter_v_natsumi2
    hu "N-Natsumi, what he meant was… we know you didn’t mean to tell Sir Goro anything…"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_2
    show hiro2 sad1 at p4_2
    voice audio.hiro_v_agree4a
    hi "Y-Yeah… We kinda pressured you to speak up for Keitaro, so it's our fault too..."
    hi "We totally get it sucks that Sir Goro got so angry over that one photo…"

    hide hunter_camp_cap
    hide hunter talking2
    show hunter2_camp_cap at p4_4
    show hunter2 worry2 at p4_4
    voice audio.hunter_v_conjunction4b
    hu "And the fact that we broke the rules last night didn’t make that any better… "

    show natsumi2 sad2 at p4_1
    voice audio.natsumi_v_sigh2
    n "This is all my fault… If only I- "

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p4_3
    show yoichi2 angry1 at p4_3
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, shut up already! As much as I hate to admit it, this is all our fault!"

    show hiro2 sigh2 at p4_2
    voice audio.hiro_v_sigh3a
    hi "*sigh* Wolfboy’s kinda right, Natsumi… There’s no use trying to take the blame. No one wanted this…"

    hide hunter2_camp_cap
    hide hunter2 worry2
    show hunter_camp_cap at p4_4
    show hunter worry1 at p4_4
    voice audio.hunter_v_natsumi2
    hu "That’s also why we’re so worried about you and Keitaro… You two have been so quiet since we left the beach… "
    hu "We know you guys are trying to take responsibility for what happened..."
    hu "And that’s why we think we should all talk this out together to find out how we can fix this…"

    hide hiro2_camp
    hide hiro2 sigh2
    show hiro_camp at p4_2
    show hiro talking3 at p4_2
    voice audio.hiro_v_agree1
    hi "Hunter’s right! Because if we don’t do something, they might really expel Keitaro…!"

    show natsumi2 sad2 at p4_1
    voice audio.natsumi_v_scared2
    n "But… I really don’t know what to say to Keitaro at this point… "
    n "I just made the situation worse for him and everyone else… "

    show natsumi2 sad6 at p4_1
    voice audio.natsumi_v_conjunction6
    n "A-And…. I feel like, if I try to do anything more for Keitaro now, I'll only be causing him more trouble."

    show natsumi2 sad5 at p4_1
    voice audio.natsumi_v_apology1
    n "I… I’m not sure if I can face him right now… I’m sorry, guys… "

    hide natsumi2_camp
    hide natsumi2 sad5
    with dissolve

    hide yoichi2_camp
    hide yoichi2 angry1
    show yoichi_camp at p4_3
    show yoichi angry4 at p4_3
    voice audio.yoichi_v_grr2
    yi "GAH! What the hell?! He’s just gonna walk away after all that?!"

    show hunter worry1 at p4_4
    voice audio.hunter_v_worry4a2
    hu "C-Calm down, Yoichi… Please try to understand Natsumi better… He just might not be ready to work this out right now…"

    hide hiro_camp
    hide hiro talking3
    show hiro2_camp at p4_2
    show hiro2 sigh2 at p4_2
    voice audio.hiro_v_sigh3a
    hi "*sigh* I guess we have to talk to Keitaro without him…"

    hide hiro2_camp
    hide hiro2 sigh2
    hide yoichi_camp
    hide yoichi angry4
    hide hunter_camp_cap
    hide hunter worry1
    with dissolve

    show keitaro2_camp at center
    show keitaro2 sad3 at center
    with dissolve

    k "..."

    show keitaro2_camp at p5_1
    show keitaro2 sad3 at p5_1
    with move

    show eduard_camp at p5_3
    show eduard normal1 at p5_3
    show taiga2_camp at p5_4
    show taiga2 sigh2 at p5_4
    show lee_camp at p5_5
    show lee normal1 at p5_5
    with dissolve

    voice audio.taiga_v_sigh1
    t "*sigh* Kinda sucks that we have to go home so soon, huh? I was really enjoying myself!"

    show eduard tired1 at p5_3
    voice audio.eduard_v_agree1c
    e "Yeah, it’s too bad! It’s been a while since I was able to have a beach paradise! I didn’t even get a chance to try on my mermaid fantasy couture! "

    show lee talking2 at p5_5
    voice audio.lee_v_conjunction2c
    l "I was going to study sedimentation when minerals precipitate as water solutes as they settle out of suspension."

    show lee sigh2 at p5_5
    voice audio.lee_v_sad3a2
    l "But alas, it was our trip that ended up in suspension!"

    show taiga2 thinking5 at p5_4
    voice audio.taiga_v_conjunction2c
    t "Well, it can’t be helped! Some people just have to go too far to have fun, don’t they? "

    show keitaro2_camp at p4_1
    show keitaro2 sad3 at p4_1
    show eduard_camp at p4_2
    show eduard normal1 at p4_2
    show taiga2_camp at p4_3
    show taiga2 talking2 at p4_3
    show lee_camp at p4_4
    show lee normal1 at p4_4
    with move

    voice audio.taiga2_v_surprised2c
    t "Oh? Keitaro! Didn't see you there!"
    t "That was quite the scene back there. I’d hate to be in your shoes right now."
    t "But don’t blame yourself for making us all go home. "
    t "I’m sure your friend didn’t mean to rat Scoutmaster Yoshi out by spilling about your little night adventure, right?"

    hide taiga2_camp
    hide taiga2 grin1
    show taiga_camp at p4_3
    show taiga playful2 at p4_3
    voice audio.taiga_v_conjunction2a
    t "He was just protecting you from that nasty photo. You know… the one you took."

    hide taiga_camp
    hide taiga playful2
    show taiga2_camp at p4_3
    show taiga2 sigh1 at p4_3
    voice audio.taiga_v_sigh1
    t "Still, it’s pretty disappointing we all have to go home because of one mistake you made. "

    show keitaro2_camp at p8_1
    show keitaro2 sad3 at p8_1
    show eduard_camp at p8_6
    show eduard surprised1 at p8_6
    show taiga2_camp at p8_7
    show taiga2 normal2 at p8_7
    show lee_camp at p8_8
    show lee surprised1 at p8_8
    with move

    show hunter_camp_cap at p8_2
    show hunter angry1 at p8_2
    show hiro_camp at p8_3
    show hiro angry1 at p8_3
    show yoichi_camp at p8_4
    show yoichi annoyed5 at p8_4
    with dissolve

    hide taiga2_camp
    hide taiga2 normal2
    show taiga3_camp at p8_7
    show taiga surprised1 at p8_7
    voice audio.yoichi_v_rage3
    yi "If you don’t shut your mouth, I’m gonna punch a hole in your ugly, smug-ass face!"

    show hunter angry2 at p8_2
    voice audio.hunter_v_taiga4f1
    hu "Taiga, you're really not helping by saying these things, you know!"

    show hiro angry1 at p8_3
    voice audio.hiro_v_agree4e
    hi "Yeah! Besides, Keitaro would never do anything like that!"

    show taiga confident3 at p8_7
    voice audio.taiga_v_response1c
    t "Whatever you guys say~ I’m just saying no one else could've done it, and the evidence is all here for everyone to see."

    show taiga relief2 at p8_7
    voice audio.taiga_v_goodbye1b
    t "See y’all back at camp!"

    hide taiga3_camp
    hide taiga relief2
    hide eduard_camp
    hide eduard surprised1
    hide lee_camp
    hide lee surprised1
    with dissolve

    show keitaro2_camp at p4_1
    show keitaro2 sad3 at p4_1
    show hunter_camp_cap at p4_2
    show hunter angry1 at p4_2
    show hiro_camp at p4_3
    show hiro angry4 at p4_3
    show yoichi_camp at p4_4
    show yoichi angry1 at p4_4
    with move

    voice audio.hiro_v_ugh2
    hi "Ugh! I can’t believe those three! "

    show yoichi angry2 at p4_4
    voice audio.yoichi_v_apology3
    yi "If we weren’t already in trouble, I would’ve smashed all their faces together."

    show hunter sad1 at p4_2
    voice audio.hunter_v_worry4a1
    hu "J-Just ignore them, guys. They’re clearly trying to provoke us."
    hu "We don’t want to make another scene… We might just make things worse."

    hide hiro_camp
    hide hiro angry4
    show hiro2_camp at p4_3
    show hiro2 worry1 at p4_3
    voice audio.hiro_v_conjunction2
    hi "A-Anyway, Keitaro… Are you okay…? Those bullies didn't get to you, did they?"

    show keitaro2 sad2 at p4_1
    voice audio.keitaro_v_well2
    k "Taiga did have a point, though… Natsumi wouldn't have told about the night swimming if he didn't have to defend me from that photo…"
    k "That’s why I can’t help but feel responsible for all of this…"

    show yoichi angry1 at p4_4
    voice audio.yoichi_v_rush4b
    yi "Oh, come on! You can’t be blaming yourself like Mr. Perfect too!"

    show keitaro2 sad1 at p4_1
    voice audio.keitaro_v_but1
    k "But it's my fault Natsumi got caught up in all of this! I can’t imagine just how upset he must be right now…"

    show hunter talking2 at p4_2
    voice audio.hunter_v_conjunction4b2
    hu "Well… We actually tried convincing him to try and help us solve this situation... but I guess he’s not ready yet."

    hide hiro2_camp
    hide hiro2 worry1
    show hiro_camp at p4_3
    show hiro confused1 at p4_3
    voice audio.hiro_v_thinking1
    hi "We should worry more about Sir Goro expelling Keitaro right now…!"
    hi "I mean, there's gotta be a way to stop that, right?"

    show hunter sad1 at p4_2
    voice audio.hunter_v_hiro5
    hu "I don’t think this is the time or place to talk about that, Hiro…"

    show keitaro2 talking2 at p4_1
    voice audio.keitaro_v_agree4a
    k "H-Hunter’s right. We should just wait for Sir Goro’s final decision."

    hide hiro_camp
    hide hiro confused2
    show hiro2_camp at p4_3
    show hiro2 sigh1 at p4_3
    voice audio.hiro_v_sigh3a
    hi "*sigh* What a mess…"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p4_4
    show yoichi2 tired1 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "Tch. No way out of this one, huh…?"

    show hunter sad2 at p4_2
    voice audio.hunter_v_sigh2
    hu "We don’t have a choice but to wait until we're back at camp first. Then we'll see how things will turn out."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}After trekking all the way back from the beach, we arrived back at the camp…{/i}"
    k "{i}The air was cold, and everyone looked so disappointed that our vacation time was cut short.{/i}"
    k "{i}I knew my friends told me not to blame myself but… it felt like I didn’t have any choice… {/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    show yuri_camp at p4_1
    show yuri sad1 at p4_1
    show aiden_camp at p4_2
    show aiden sad1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori sad1 at p4_3
    show goro2_camp at p4_4
    show goro2 talking2 at p4_4
    voice audio.goro_v_aiden4
    g "Alright. Scoutmasters, I want a meeting organized immediately!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_agree5b1
    yo "Yes, sir…"

    show goro2 talking8 at p4_4
    voice audio.goro_v_keitaro4
    g "And Keitaro! Come forward."

    show yuri_camp at p5_1
    show yuri sad1 at p5_1
    show aiden_camp at p5_2
    show aiden sad1 at p5_2
    show yoshinori_camp at p5_3
    show yoshinori sad1 at p5_3
    show goro2_camp at p5_4
    show goro2 normal1 at p5_4
    with move

    show keitaro2_camp at p5_5
    show keitaro2 worry1 at p5_5
    with dissolve

    voice audio.keitaro_v_goro1
    k "S-Sir."

    hide goro2_camp
    hide goro2 normal1
    show goro_camp at p5_4
    show goro confused2 at p5_4

    g "You will also be attending this meeting."

    show goro talking2 at p5_4

    g "I’ll see you all at the office."

    show yoshinori talking2 at p5_3
    voice audio.yoshinori_v_agree5a
    yo "Understood…"

    hide goro_camp
    hide goro talking4
    with dissolve

    show yuri_camp at p4_1
    show yuri sad1 at p4_1
    show aiden_camp at p4_2
    show aiden sad1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori sad1 at p4_3
    show keitaro2_camp at p4_4
    show keitaro2 worry1 at p4_4
    with move

    show aiden worry1 at p4_2
    voice audio.aiden_v_sigh3c
    a "Sheesh! Was Gramps always this scary…?"

    show yoshinori sigh1 at p4_3
    voice audio.yoshinori_v_sigh1
    yo "*sigh* Just when I thought everything was going to be fine after the sportsfest."

    show keitaro2 sad2 at p4_4
    voice audio.keitaro_v_apology2
    k "I apologize, sir… I honestly didn’t know it would turn out like this."

    show yoshinori sad2 at p4_3
    voice audio.yoshinori_v_keitaro6
    yo "Keitaro… I know you couldn’t have done such a thing… Especially not after hearing you reason out to Sir Goro like that."
    yo "This meeting is your chance to prove you aren't responsible for that photo."

    show keitaro2 shy1 at p4_4
    voice audio.keitaro_v_aah2
    k "A-Ah… I’m not sure how I can do that, sir."

    show yoshinori sad1 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "You won’t be doing it alone. I’ll try to reason out with Sir Goro as much as I can, okay?"

    show keitaro2 sad2 at p4_4
    voice audio.keitaro_v_yoshinori4
    k "Scoutmaster Yoshi…"

    show yuri sad1 at p4_1
    voice audio.yuri_v_boys
    yu "Boys, I don’t think we should make my dad wait any longer. Let’s go."

    show yoshinori talking5 at p4_3
    voice audio.yoshinori_v_agree6a
    yo "Alright…"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_campers1a
    yo "Everyone! Please head back to your respective cabins, now!"

    hide yuri_camp
    hide yuri sad1
    hide aiden_camp
    hide aiden worry1
    hide yoshinori_camp
    hide yoshinori talking2
    hide keitaro2_camp
    hide keitaro2 sad2
    with dissolve

    show natsumi2_camp at p4_1
    show natsumi2 sad1 at p4_1
    show hunter_camp_cap at p4_2
    show hunter sad1 at p4_2
    show hiro2_camp at p4_3
    show hiro2 sigh1 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 annoyed3 at p4_4
    with dissolve

    voice audio.hiro_v_sigh3a
    hi "There they go… I really hope they’re not serious about kicking Keitaro out…"

    show hunter sad1 at p4_2
    voice audio.hunter_v_hiro5
    hu "The best thing we can do right now is to wait and avoid causing any more trouble, Hiro."

    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_agree3c
    yi "Ugh, fine. We might as well stick by the office and catch Frogboy once he's done in there."

    hide hiro2_camp
    hide hiro2 sigh1
    show hiro_camp at p4_3
    show hiro talking1 at p4_3
    voice audio.hiro_v_surprised1a
    hi "That’s a good idea, Wolfboy!"

    show hunter talking1 at p4_2
    voice audio.hunter_v_natsumi2
    hu "A-Ah, Natsumi! Aren’t you coming with us?"

    show natsumi2 sad3 at p4_1
    n "..."

    show hiro confused1 at p4_3
    voice audio.hiro_v_natsumi2
    hi "Natsumi?"

    show yoichi2 angry1 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "Psh! Screw you! If you really care more about moping around than Frogboy, suit yourself!"

    hide yoichi2_camp
    hide yoichi2 angry1
    with dissolve

    show hunter angry2 at p4_2
    voice audio.hunter_v_yoichi3
    hu "Y-Yoichi, wait…!"

    show hunter worry1 at p4_2
    voice audio.hunter_v_natsumi1
    hu "Natsumi, he didn’t mean-"

    hide hiro_camp
    hide hiro confused1
    show hiro2_camp at p4_3
    show hiro2 angry1 at p4_3
    voice audio.hiro_v_ugh2
    hi "It’s no use, Hunter."

    hide hiro2_camp
    hide hiro2 angry1
    show hiro_camp at p4_3
    show hiro serious1 at p4_3
    voice audio.hiro_v_agree3b
    hi "Natsumi, we’ll be going for now, alright?"
    hi "You know where to find us!"

    show hunter sad1 at p4_2
    hu "..."

    hide hiro_camp
    hide hiro serious1
    hide hunter_camp_cap
    hide hunter thinking2
    with dissolve

    show natsumi2 sad1 at p4_1
    n "..."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_office_day with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show yuri_camp at p5_1
    show yuri sad1 at p5_1
    show aiden2_camp at p5_2
    show aiden2 sad5 at p5_2
    show goro2_camp at p5_3
    show goro2 talking8 at p5_3
    show yoshinori_camp at p5_4
    show yoshinori sad3 at p5_4
    show keitaro2_camp at p5_5
    show keitaro2 sad1 at p5_5
    voice audio.goro_v_sigh3
    g "I still can’t believe that you went out night swimming with those boys when it was one of the few activities I specifically prohibited! "
    g "On top of everything, I should have known better than to let that camper bring that camera with him!"

    show goro2 angry8 at p5_3
    voice audio.goro_v_cocky1
    g "This is exactly why I didn’t want the scouts to bring any devices on the trip!"

    show goro2 angry2 at p5_3
    voice audio.goro_v_yoshinori5
    g "You know I set these rules for a reason, Yoshinori!"

    hide yoshinori_camp
    hide yoshinori sad3
    show yoshinori2_camp at p5_4
    show yoshinori2 talking2 at p5_4
    voice audio.yoshinori_v_goro1
    yo "Sir, the night swimming I initiated with the scouts was fully under control! I had no problems while supervising them at all!"
    yo "I did it so the boys could really make the most of their time at the beach!"

    hide aiden2_camp
    hide aiden2 sad5
    show aiden_camp at p5_2
    show aiden sad1 at p5_2
    voice audio.aiden_v_goro2
    a "And no one got hurt anyway, Gramps. Yoshi had his eye on everyone the whole time."

    show goro2 angry2 at p5_3
    voice audio.goro_v_rage1c
    g "I am not asking for your opinion, Flynn!"

    show aiden sad2 at p5_2
    a "..."

    show goro2 confused2 at p5_3
    voice audio.goro_v_thinking1a
    g "This doesn’t change the fact that this boy has pulled an immature prank on his superior!"

    show yuri angry3 at p5_1
    voice audio.yuri_v_goro1b
    yu "B-But it was just an innocent prank, Dad. You know how boys can be…"

    show goro2 angry2 at p5_3
    voice audio.goro_v_amazed3c
    g "I cannot believe you’re all still defending him when he’s obviously at fault!"

    show keitaro2 worry3 at p5_5
    voice audio.keitaro_v_goro1
    k "B-But, sir… I really didn’t do-"

    show goro2 angry2 at p5_3
    voice audio.goro_v_aiden1
    g "That camera was your responsibility! We can’t keep going in circles with you telling me you did not do it! "
    g "You obviously can’t prove you weren't involved with this prank."

    show goro2 angry5 at p5_3
    voice audio.goro_v_keitaro6a
    g "And that is why my decision remains the same. You will be expelled from this camp, Mr. Nagame!"

    show yoshinori2 angry1 at p5_4
    voice audio.yoshinori_v_goro7
    yo "This is absurd, sir! Aren’t you being unreasonable?!" with vpunch

    show goro2 surprised5 at p5_3
    voice audio.goro_v_question4c
    g "Unreasonable?! I have every reason to make this decision, Yoshinori! I have never seen such a level of disrespect in my entire life!"

    show yoshinori2 worry1 at p5_4
    voice audio.yoshinori_v_confused4a
    yo "Aren’t you at least going to give Keitaro a chance to prove himself?! "
    yo "We haven’t even talked to the other campers to find out what really happened!"

    show goro2 angry9 at p5_3
    voice audio.goro_v_cocky2
    g "There’s nothing else to talk about. This meeting is adjourned."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop
    play bgsound birds loop

    show aiden2_camp at p4_1
    show aiden2 worry1 at p4_1
    show yoshinori2_camp at p4_2
    show yoshinori2 angry2 at p4_2
    show keitaro2_camp at p4_3
    show keitaro2 sad1 at p4_3
    show yuri_camp at p4_4
    show yuri sad1 at p4_4
    voice audio.yoshinori_v_annoyed2
    yo "Damn it!"
    k "..."

    show yuri sad2 at p4_4
    voice audio.yuri_v_yoshinori6
    yu "C-Calm down, Yoshi…"
    yu "Dad just really doesn’t know how to handle this kind of situation all that well yet…"

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at p4_2
    show yoshinori sigh1 at p4_2
    voice audio.yoshinori_v_sigh2
    yo "*sigh* It’s just so frustrating how he isn't even taking the time to see things through properly!"

    show keitaro2 worry2 at p4_3
    voice audio.keitaro_v_but1
    k "B-But Scoutmaster Yoshi, I understand why Sir Goro is acting this way..."
    k "No one deserves to be humiliated like that in front of everyone, especially not the camp president."

    show keitaro2 worry1 at p4_3
    voice audio.keitaro_v_well2
    k "I would’ve made the same decision if I were in his shoes and only thinking about what's best for the camp..."

    show yoshinori sad2 at p4_2
    voice audio.yoshinori_v_keitaro6
    yo "I can’t believe that, even after this whole mess, you still look up to him with such respect, Keitaro."

    show yuri thinking1 at p4_4
    voice audio.yuri_v_thinking1
    yu "This is why I didn’t believe you could pull a prank like that either…"

    hide aiden2_camp
    hide aiden2 worry1
    show aiden_camp at p4_1
    show aiden sad1 at p4_1
    voice audio.aiden_v_agree5c
    a "Yeah! None of us did!"

    show yoshinori sad1 at p4_2
    voice audio.yoshinori_v_conjunction5a
    yo "And Keitaro has a point too... With Sir Goro's anger getting the best of him like this, none of us can really reason with him right now. "

    show yuri sad1 at p4_4
    voice audio.yuri_v_conjunction5a
    yu "I’ll talk with Dad a little and try to calm him down… I’m sure he’ll listen once he's had some time to cool off…"
    yu "Now, you two better take a breather too, okay? You’ve both had a rough day…"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_agree6e
    yo "Alright, Yuri…"

    hide yuri_camp
    hide yuri talking3
    with dissolve

    show aiden compassion1 at p4_1
    voice audio.aiden_v_boastful1
    a "I’ll take over the camp duties at least for today, Yoshi. Gramps'll just get mad again if things just settle down without anyone doing their jobs."

    show yoshinori compassion1 at p4_2
    voice audio.yoshinori_v_gratitude3c
    yo "Of course, Aiden…"

    hide aiden_camp
    hide aiden compassion1
    with dissolve

    show yoshinori sigh1 at p4_2
    voice audio.yoshinori_v_sigh2
    yo "*sigh* I’m really sorry, Keitaro… I didn’t expect things to turn out like this… "

    show keitaro2 sad2 at p4_3
    voice audio.keitaro_v_goro3
    k "I should be the one apologizing, sir… None of this would’ve happened if it weren’t for that picture…"

    show yoshinori sad6 at p4_2
    voice audio.yoshinori_v_conjunction8c
    yo "I played a big part in all this myself because of the rules I didn't follow. We’re in this together, Keitaro…"

    show keitaro2 sad2 at p4_3
    voice audio.keitaro_v_yoshinori4
    k "Scoutmaster Yoshi…"

    show yoshinori sad1 at p4_2
    voice audio.yoshinori_v_conjunction7d
    yo "I’m just relieved that Natsumi didn’t catch as much fire for this as we did…"

    show keitaro2 worry1 at p4_3
    voice audio.keitaro_v_but1
    k "But I’m sure he’s just as upset, sir… He’s been avoiding us since we left the beach…"

    show keitaro2 sad2 at p4_3
    voice audio.keitaro_v_thinking1
    k "Is it alright if I go look for him to try and talk him out of it…?"

    show yoshinori sad2 at p4_2
    voice audio.yoshinori_v_keitaro5
    yo "You’ve had a rough day already. Please take as much time to rest as you need while things settle down."

    show keitaro2 worry1 at p4_3
    voice audio.keitaro_v_goro3
    k "But, sir…"

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at p4_2
    show yoshinori2 talking6 at p4_2
    voice audio.yoshinori_v_request2
    yo "That is an order, Keitaro. Please let me fulfill my responsibility as your scoutmaster and do what I can to try and resolve this matter."

    show keitaro2 sad2 at p4_3
    voice audio.keitaro_v_compassion7
    k "I… I understand, sir."

    hide yoshinori2_camp
    hide yoshinori2 talking6
    show yoshinori_camp at p4_2
    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_goodbye1
    yo "Good. Now, head to your cabin and rest."

    show keitaro2 sad1 at p4_3
    voice audio.keitaro_v_yessir1d
    k "Y-Yes, sir…"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show keitaro2_camp at center
    show keitaro2 sad1 at center
    with move

    show hiro_camp at p8_6
    show hiro talking2 at p8_6
    show yoichi_camp at p8_7
    show yoichi normal1 at p8_7
    show hunter_camp_cap at p8_8
    show hunter talking1 at p8_8
    with dissolve

    voice audio.hiro_v_keitaro1
    hi "Hey, Keitaro!"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_guys1e2
    k "…Guys!"

    show keitaro_camp at p4_1
    show keitaro sad1 at p4_1
    show hiro_camp at p4_2
    show hiro angry2 at p4_2
    show yoichi_camp at p4_3
    show yoichi normal1 at p4_3
    show hunter_camp_cap at p4_4
    show hunter normal1 at p4_4
    with move

    voice audio.hiro_v_ugh2
    hi "We heard everything…!"

    show yoichi angry1 at p4_3
    voice audio.yoichi_v_insult6a2
    yi "I can’t believe that old man is still gonna expel you! This is bullshit!"

    hide keitaro_camp
    hide keitaro sad1
    show keitaro2_camp at p4_1
    show keitaro2 worry1 at p4_1
    voice audio.keitaro_v_well2
    k "There was no proof I didn't do it... I guess I never really stood a chance…"

    show hiro angry1 at p4_2
    voice audio.hiro_v_but1d1
    hi "But there wasn’t any proof you did it either! This isn’t fair!!"

    show keitaro2 sad2 at p4_1
    voice audio.keitaro_v_apology2
    k "I-I’m really sorry… I don’t know what else I could’ve said to change Sir Goro's mind…"

    show yoichi talking1 at p4_3
    voice audio.yoichi_v_slapem1
    yi "Then lemme talk to that old man and beat some sense into him!!"

    show keitaro2 angry2 at p4_1
    voice audio.keitaro_v_yoichi6
    k "N-No, Yoichi! Please don’t get yourselves into any more trouble because of me…!"

    show yoichi annoyed2 at p4_3
    voice audio.yoichi_v_annoyed2
    yi "Tch! And speaking of trouble, where's Mr. Perfect!? He should be here helping us!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_2
    show hiro2 sigh3 at p4_2
    voice audio.hiro_v_sigh3a
    hi "*sigh* I can’t believe Natsumi’s giving us the cold shoulder when we need him the most…"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "*sigh* I can’t believe Natsumi’s giving us the cold shoulder when we need him the most…{fast}"
        "He has the right to do so.":
            $ working = True
            $ score_natsumi -= 2
            show keitaro2 sad2 at p4_1
            voice audio.keitaro_v_well2
            k "He has the right to do so…"

            show keitaro2 worry1 at p4_1
            voice audio.keitaro_v_denial5
            k "I mean… I’ve already gotten him in so much trouble… I’m lucky he isn’t even mad at me…"

            show hunter talking2 at p4_4
            voice audio.hunter_v_agree1a
            hu "That’s right, Keitaro… You need to take care of yourself first…"

            show hunter talking2 at p4_4
            voice audio.hunter_v_confident1
            hu "I’m sure Natsumi will come back to us once he’s got enough time to think…"

            hide yoichi_camp
            hide yoichi annoyed2
            show yoichi2_camp at p4_3
            show yoichi2 talking1 at p4_3
            voice audio.yoichi_v_agree9b
            yi "I guess Twinkerbell is right. It's his decision to move away from us like that."

            show hiro2 confused1 at p4_2
            voice audio.hiro_v_conjunction2a
            hi "Besides, you’ve been pushing yourself a lot today, Keitaro… "
        "Leave him be.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 sad2 at p4_1
            voice audio.keitaro_v_guys1d
            k "Just leave him be, guys. "

            show keitaro2 worry1 at p4_1
            voice audio.keitaro_v_denial5
            k "If Natsumi feels like he needs this time to himself, I think we should just keep this to ourselves for now."

            show hunter talking2 at p4_4
            voice audio.hunter_v_agree1a
            hu "That’s right, Keitaro… You need to take care of yourself first…"

            show hunter talking2 at p4_4
            voice audio.hunter_v_confident1
            hu "I’m sure Natsumi will come back to us once he’s got enough time to think…"

            hide yoichi_camp
            hide yoichi annoyed2
            show yoichi2_camp at p4_3
            show yoichi2 talking1 at p4_3
            voice audio.yoichi_v_agree9b
            yi "I guess Twinkerbell is right. It's his decision to move away from us like that."

            show hiro2 confused1 at p4_2
            voice audio.hiro_v_conjunction2a
            hi "Besides, you’ve been pushing yourself a lot today, Keitaro… "
        "Give him more time.":
            $ working = True
            $ score_natsumi +=1
            show keitaro2 sad2 at p4_1
            voice audio.keitaro_v_well2
            k "Natsumi just needs a little more time to himself."

            show keitaro2 worry1 at p4_1
            voice audio.keitaro_v_denial5
            k "Once he feels like talking, I’m sure he’ll come around to help us like always."

            show hunter worry1 at p4_4
            voice audio.hunter_v_apology6b1
            hu "I’m sorry, Keitaro… But you need to take care of yourself first..."

            show hunter talking2 at p4_4
            voice audio.hunter_v_confident1
            hu "I’m sure Natsumi will come back to us once he’s got enough time to think…"

            hide yoichi_camp
            hide yoichi annoyed2
            show yoichi2_camp at p4_3
            show yoichi2 annoyed2 at p4_3
            voice audio.yoichi_v_annoyed2
            yi "Tch. I guess even Mr. Perfect needs some time alone after all this crap too."

            show hiro2 confused1 at p4_2
            voice audio.hiro_v_conjunction2a
            hi "And you can’t really keep pushing yourself like this, Keitaro…"
        "But he needs us too.":
            $ working = True
            $ score_natsumi += 2
            show keitaro2 sad2 at p4_1
            voice audio.keitaro_v_but2
            k "But he needs us too, Hiro. "

            show keitaro2 worry1 at p4_1
            voice audio.keitaro_v_denial5
            k "We can't forget Natsumi feels just as bad about this as we all do. Maybe even worse."

            show keitaro2 sad1 at p4_1

            k "If he’s going through so much, then we should look for him and make sure he's okay too."

            show hunter worry1 at p4_4
            voice audio.hunter_v_apology6b1
            hu "I’m sorry, Keitaro… But you need to take care of yourself first..."

            show hunter talking2 at p4_4
            voice audio.hunter_v_confident1
            hu "I’m sure Natsumi will come back to us once he’s got enough time to think…"

            hide yoichi_camp
            hide yoichi annoyed2
            show yoichi2_camp at p4_3
            show yoichi2 annoyed2 at p4_3
            voice audio.yoichi_v_annoyed2
            yi "Tch. I guess even Mr. Perfect needs some time alone after all this crap too."

            show hiro2 confused1 at p4_2
            voice audio.hiro_v_conjunction2a
            hi "And you can’t really keep pushing yourself like this, Keitaro…"
    show hiro2 confused2 at p4_2
    voice audio.hiro_v_thinking3a
    hi "Scoutmaster Yoshi gave you an order to rest up too…"

    show keitaro2 sad1 at p4_1
    k "..."

    hide yoichi2_camp
    hide yoichi2 annoyed2
    hide yoichi2 talking2
    show yoichi_camp at p4_3
    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_conjunction1d
    yi "We can’t just keep standing here waiting for a miracle like a buncha idiots!"

    show yoichi_camp at p4_2
    show yoichi angry1 at p4_2
    show hiro2_camp at p4_3
    show hiro2 confused2 at p4_3
    with move

    voice audio.yoichi_v_rush4c
    yi "Come on, Frogboy! Move it! You’re gonna rest whether you like it or not!"

    hide keitaro2_camp
    hide keitaro2 sad1
    hide yoichi_camp
    hide yoichi angry1
    with moveoutleft

    show hunter sigh2 at p4_4
    voice audio.hunter_v_sigh2
    hu "Now, I’m really worried about Natsumi…"

    show hiro2 sigh3 at p4_3
    voice audio.hiro_v_sigh3a
    hi "*sigh* Let’s just go for now, Hunter… "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_campfence_day with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show yoshinori_camp at left
    show yoshinori talking2 at left
    show natsumi_camp at right
    show natsumi sad1 at right
    voice audio.yoshinori_vsn4_line1
    yo "There you are, Natsumi…!"

    show yoshinori_camp at left2
    show yoshinori sad1 at left2
    show natsumi_camp at right2
    show natsumi surprised3 at right2
    with move

    voice audio.natsumi_vsn4_line1
    n "A-Ah… Scoutmaster Yoshi!"

    show yoshinori sad2 at left2
    voice audio.yoshinori_vsn4_line2
    yo "We're not having the best day today, huh?"

    hide natsumi_camp
    hide natsumi surprised3
    show natsumi2_camp at right2
    show natsumi2 sad1 at right2
    n "..."

    show yoshinori sad2 at left2
    voice audio.yoshinori_vsn4_line3
    yo "I guess Keitaro was telling the truth when he told me you were keeping away from everyone else."

    show yoshinori sad1 at left2
    voice audio.yoshinori_vsn4_line4
    yo "He was getting really worried about you, you know…"

    show natsumi2 surprised1 at right2
    voice audio.natsumi_vsn4_line2
    n "Keitaro said that…?"

    show yoshinori talking2 at left2
    voice audio.yoshinori_vsn4_line5
    yo "Yes. In fact, he wanted to talk and sort things out with you himself…"

    show yoshinori talking2 at left2
    voice audio.yoshinori_vsn4_line6
    yo "But I figured things were still a little tense between you two after what happened today, so I came looking for you instead."

    show natsumi2 sad2 at right2
    voice audio.natsumi_vsn4_line3
    n "I… I’m really sorry for causing all this trouble, Scoutmaster Yoshi. I didn’t mean to make things worse."

    show yoshinori sad1 at left2
    voice audio.yoshinori_vsn4_line7
    yo "Please don’t blame yourself, Natsumi. You were just trying to do the right thing by defending Keitaro…"

    show yoshinori talking5 at left2
    voice audio.yoshinori_vsn4_line8
    yo "I hope you understand that Sir Goro felt disrespected by what happened, and had every right to be upset."

    voice audio.yoshinori_vsn4_line9
    yo "On top of the photo, I crossed the line and broke the curfew by inviting you all to swim at night."

    show yoshinori talking2 at left2
    voice audio.yoshinori_vsn4_line10
    yo "He planned the whole trip to show how much he appreciated Camp Buddy raising model scouts again... and I let him down..."

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at right2
    show natsumi shy2 at right2
    voice audio.natsumi_vsn4_line4
    n "Scoutmaster Yoshi…."

    show yoshinori sad2 at left2
    voice audio.yoshinori_vsn4_line11
    yo "I should’ve listened to you the night before. I could see you were troubled about the whole decision to swim at night from the moment I said it."

    show yoshinori sigh2 at left2
    voice audio.yoshinori_vsn4_line12
    yo "I didn’t teach you boys to break the rules. And as your superior, I should’ve made a good example of myself. "

    show natsumi panic1 at right2
    voice audio.natsumi_vsn4_line5
    n "But I really do look up to you, Scoutmaster Yoshi!"

    show natsumi awkward1 at right2
    voice audio.natsumi_vsn4_line6
    n "I mean… Ever since I first enrolled in Camp Buddy, I’ve always admired everything you were able to accomplish by sticking to the rules so well."

    show natsumi shy2 at right2
    voice audio.natsumi_vsn4_line7
    n "It was also the reason you were able to get the camp back on its feet even after last year’s incident."

    show natsumi shy1 at right2
    voice audio.natsumi_vsn4_line8
    n "That's why I… I was so confused when you risked breaking the rules just so you could spend some time with us that night, sir."

    show yoshinori sad2 at left2
    voice audio.yoshinori_vsn4_line13
    yo "Ah…"

    hide natsumi_camp
    hide natsumi shy1
    show natsumi2_camp at right2
    show natsumi2 sad6 at right2
    voice audio.natsumi_vsn4_line9
    n "And when I thought I was doing the right thing today… it just felt so wrong…"

    show yoshinori sad1 at left2
    voice audio.yoshinori_vsn4_line14
    yo "Natsumi…"

    show yoshinori sad2 at left2
    voice audio.yoshinori_vsn4_line15
    yo "I think it's my fault that you're so confused..."

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at left2
    show yoshinori2 talking2 at left2
    voice audio.yoshinori_vsn4_line16
    yo "From the moment you joined camp, I knew just how much you looked up to me and dedicated yourself to proving you were the most outstanding scout here."

    voice audio.yoshinori_vsn4_line17
    yo "When I noticed how much you enjoyed achievement back then, I made sure I always gave you chances to perform your very best. "

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at left2
    show yoshinori sad2 at left2
    voice audio.yoshinori_vsn4_line18
    yo "And I think that's what made you see things in black or white…"

    hide natsumi2_camp
    hide natsumi2 sad6
    show natsumi_camp at right2
    show natsumi confused1 at right2
    voice audio.natsumi_vsn4_line10
    n "W-What do you mean, sir?"

    show yoshinori talking2 at left2
    voice audio.yoshinori_vsn4_line19
    yo "For the longest time, I taught and trained you to see things as they were without fully understanding what was under the surface…"

    show yoshinori talking5 at left2
    voice audio.yoshinori_vsn4_line20
    yo "I didn’t actually teach you that some rules are meant to be broken, especially if they’re for a better cause."

    show natsumi sad1 at right2
    n "..."

    show yoshinori sad2 at left2
    voice audio.yoshinori_vsn4_line21
    yo "I know it doesn’t apply to our situation right now. Despite my intentions, I still broke the rules, even though I shouldn’t have…"

    show yoshinori talking5 at left2
    voice audio.yoshinori_vsn4_line22
    yo "But it can help you with the way you think things through from now on. "

    show yoshinori talking2 at left2
    voice audio.yoshinori_vsn4_line23
    yo "You must understand that no one can truly be ‘right’ all the time. Everyone, even the people who are in charge, even your scoutmasters are bound to make mistakes."

    show yoshinori talking1 at left2
    voice audio.yoshinori_vsn4_line24
    yo "…And that’s why you should know when to truly stand up for the greater good."

    show yoshinori talking3 at left2
    voice audio.yoshinori_vsn4_line25
    yo "Just like how you stood up to me last night and to Sir Goro this morning."

    hide natsumi_camp
    hide natsumi sad1
    show natsumi2_camp at right2
    show natsumi2 talking2 at right2
    voice audio.natsumi_vsn4_line11
    n "I think I’m starting to understand, Scoutmaster Yoshi…"

    show yoshinori thinking1 at left2
    voice audio.yoshinori_vsn4_line26
    yo "Though I must admit, it took me this long to realize how complacent I've become as a scoutmaster, to you especially. "

    show yoshinori sad1 at left2
    voice audio.yoshinori_vsn4_line27
    yo "I've become so confident in you following my footsteps that I never thought you needed my guidance."

    show yoshinori sad2 at left2
    voice audio.yoshinori_vsn4_line28
    yo "And for me to go against the values I’ve taught you... it only makes sense why you're this bothered."

    show yoshinori compassion1 at left2
    voice audio.yoshinori_vsn4_line29
    yo "That’s why I’m not disappointed in you at all… I’m the one who let you down…"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at right2
    show natsumi sad3 at right2
    voice audio.natsumi_vsn4_line12
    n "So, this is what was Keitaro trying to tell me all this time…"

    show yoshinori surprised1 at left2
    voice audio.yoshinori_vsn4_line30
    yo "Oh… he tried to talk to you about this as well?"

    hide natsumi_camp
    hide natsumi sad3
    show natsumi2_camp at right2
    show natsumi2 sad2 at right2
    voice audio.natsumi_vsn4_line13
    n "Yes, sir… "

    show yoshinori talking2 at left2
    voice audio.yoshinori_vsn4_line31
    yo "You know, Keitaro really is one of a kind. "

    show yoshinori talking1 at left2
    voice audio.yoshinori_vsn4_line32
    yo "Despite almost being expelled, he still tried to understand Sir Goro... and he also put you first because he was worried about you."

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at right2
    show natsumi panic1 at right2
    voice audio.natsumi_vsn4_line14
    n "Is Sir Goro really expelling Keitaro?!"

    show yoshinori sigh1 at left2
    voice audio.yoshinori_vsn4_line33
    yo "Unfortunately, yes. That is his current decision."

    hide natsumi_camp
    hide natsumi panic1
    show natsumi2_camp at right2
    show natsumi2 worry1 at right2
    voice audio.natsumi_vsn4_line15
    n "T-That’s… terrible…"

    show yoshinori talking5 at left2
    voice audio.yoshinori_vsn4_line34
    yo "He might have made that call out of anger, though... so there’s still a chance of talking him out of it once he’s calmed down."

    hide natsumi2_camp
    hide natsumi2 worry1
    show natsumi_camp at right2
    show natsumi shy2 at right2
    voice audio.natsumi_vsn4_line16
    n "Is there anything that I can do to help, sir?"

    show yoshinori talking6 at left2
    voice audio.yoshinori_vsn4_line35
    yo "No, Natsumi. I promised Keitaro I'd fulfill my duty as a scoutmaster, so I’ll be the one to try and negotiate with Sir Goro again. "

    show yoshinori talking2 at left2
    voice audio.yoshinori_vsn4_line36
    yo "However, I can't guarantee anything..."

    show yoshinori talking6 at left2
    voice audio.yoshinori_vsn4_line37
    yo "It’s best that you scouts stay put for a while and let the fire burn out for now."

    show yoshinori talking5 at left2
    voice audio.yoshinori_vsn4_line38
    yo "This is beyond anything you boys should handle. So, please let us scoutmasters handle this issue amongst ourselves."

    show yoshinori sad1 at left2
    voice audio.yoshinori_vsn4_line39
    yo "It’s probably best that you head back to your friends for now… I’m sure Keitaro must be worried about you, after all."

    show yoshinori talking6 at left2
    voice audio.yoshinori_vsn4_line40
    yo "Just explain to them why you needed some time alone. They’ll understand. "

    show yoshinori talking2 at left2
    voice audio.yoshinori_vsn4_line41
    yo "Now, if you’ll excuse me, I need to try and compose myself before I go try and convince Sir Goro again. "

    show natsumi talking2 at right2
    voice audio.natsumi_vsn4_line17
    n "Y-Yes, sir… Thank you for this talk with me…"

    show yoshinori talking1 at left2
    voice audio.yoshinori_vsn4_line42
    yo "Of course, Natsumi. It’s my pleasure."

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show natsumi_camp at center
    show natsumi talking2 at center
    with move

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at center
    show natsumi2 sigh1 at center
    voice audio.natsumi_v_sigh3
    n "*sigh*"
    n "I guess I made things complicated by distancing myself from everyone like this… "

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at center
    show natsumi angry1 at center
    voice audio.natsumi_v_annoyed3a
    n "But it doesn’t matter right now… Keitaro is still in trouble! And moping around here won’t change anything…!"
    n "My friends were right…! It’s up to us to clear Keitaro’s name! "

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

    scene bg_cabin_sunset
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show yoichi2_camp at p5_3
    show yoichi2 annoyed2 at p5_3
    show hiro_camp at p5_4
    show hiro serious1 at p5_4
    show hunter_camp at p5_5
    show hunter normal1 at p5_5
    show natsumi_camp at p5_1
    show natsumi angry1 at p5_1
    voice audio.natsumi_v_annoyed3a
    n "G-Guys…!"

    show natsumi_camp at p4_1
    show natsumi angry2 at p4_1
    show yoichi2_camp at p4_2
    show yoichi2 talking1 at p4_2
    show hiro_camp at p4_3
    show hiro serious1 at p4_3
    show hunter_camp at p4_4
    show hunter normal1 at p4_4
    with move

    voice audio.yoichi_v_conjunction1a1
    yi "Well, look who decided to show up."

    hide natsumi_camp
    hide natsumi angry2
    show natsumi2_camp at p4_1
    show natsumi2 sad2 at p4_1
    voice audio.natsumi_v_worry1
    n "W-Where is Keitaro? Is he alright? "

    hide hiro_camp
    hide hiro serious1
    show hiro2_camp at p4_3
    show hiro2 confused1 at p4_3
    voice audio.hiro_v_thinking1
    hi "He’s right over there… Sleeping…"

    show hunter sad2 at p4_4
    voice audio.hunter_v_conjunction4c1
    hu "He was so exhausted from everything that happened today, we figured we’d let him rest for now... "

    show natsumi2 shy2 at p4_1
    voice audio.natsumi_v_isee3
    n "I see…"

    show yoichi2 angry3 at p4_2
    voice audio.yoichi_v_natsumi4
    yi "Why'd you come back here anyway, Mr. Perfect? I thought you were too good for us now."

    show natsumi2 sad2 at p4_1
    voice audio.natsumi_v_apology2
    n "I-I’m sorry, everyone… I-I didn’t mean to come off that way…"

    show natsumi2 sigh1 at p4_1
    voice audio.natsumi_v_sigh3
    n "My mind’s just been a bit clouded… I really didn’t know how to react to the situation earlier…"

    show hunter talking2 at p4_4
    voice audio.hunter_v_natsumi2
    hu "We understand, Natsumi. It must have been hard for you to say anything under all that pressure."

    show hiro2 sad2 at p4_3
    voice audio.hiro_v_agree4a
    hi "Yeah, we’re sorry we pushed you to talk to Sir Goro like that. "

    show hiro2 worry1 at p4_3
    voice audio.hiro_v_compassion1a
    hi "Are you okay now, though?"

    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_i1
    n "I’m alright… I had a talk with Scoutmaster Yoshi a while ago… "

    show yoichi2 annoyed2 at p4_2
    voice audio.yoichi_v_annoyed2
    yi "Then you probably already know what’s gonna happen to Frogboy, huh?"

    show natsumi2 sad2 at p4_1
    voice audio.natsumi_v_agree8c
    n "Y-Yeah… A-And we can't let him be expelled."

    show yoichi2 annoyed4 at p4_2
    voice audio.yoichi_v_question1c1
    yi "Just earlier today you wouldn’t even talk with us and now you’re telling us that?!"

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at p4_1
    show natsumi angry2 at p4_1
    voice audio.natsumi_v_guys1a
    n "But you guys were right. We can’t just stand by and let this happen! We have to do whatever we can for Keitaro right now. "

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p4_2
    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_conjunction1d
    yi "Hate to break it to you, Mr. Perfect, but it’s too late. There’s no way we can change that old man’s mind!"

    hide natsumi_camp
    hide natsumi angry2
    show natsumi2_camp at p4_1
    show natsumi2 sad2 at p4_1
    voice audio.natsumi_v_but4
    n "But we can’t just give up either! "

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at p4_1
    show natsumi angry1 at p4_1
    voice audio.natsumi_v_thinking3c
    n "I still think we can find a way through this… But I’m going to need all of you to help me."

    show hunter confused1 at p4_4
    voice audio.hunter_v_confused1
    hu "…Help with what, Natsumi? "

    show natsumi angry2 at p4_1
    voice audio.natsumi_v_denial3b
    n "With… proving Keitaro’s innocence."

    show yoichi surprised1 at p4_2
    voice audio.yoichi_v_doubt1
    yi "What the hell… Did you seriously hit your head or something?"

    hide hiro2_camp
    hide hiro2 worry1
    show hiro_camp at p4_3
    show hiro confused1 at p4_3
    voice audio.hiro_v_question1
    hi "How are we gonna do that, Natsumi?"

    hide natsumi_camp
    hide natsumi angry2
    show natsumi2_camp at p4_1
    show natsumi2 thinking1 at p4_1
    voice audio.natsumi_v_thinking2a
    n "I-I don’t know yet… but I’m definitely up to figure something out…"

    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_unsure1c
    n "Although, we need to talk somewhere Keitaro won’t overhear us. He'd never let us do anything like this if he found out..."

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p4_1
    show natsumi talking2 at p4_1
    voice audio.natsumi_v_followme2
    n "Luckily, I know just the place. Follow me, guys. "

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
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
    play music summer_beetle_slow loop

    show yoichi_camp at p4_1
    show yoichi normal1 at p4_1
    show hiro_camp at p4_2
    show hiro normal1 at p4_2
    show natsumi_camp at p4_3
    show natsumi talking1 at p4_3
    show hunter_camp at p4_4
    show hunter normal1 at p4_4
    voice audio.natsumi_v_agree5a
    n "Alright, this should be a good place to talk."

    show hunter surprised3 at p4_4
    voice audio.hunter_v_surprised1
    hu "O-Oh, the pier was a great idea, Natsumi! It can be our secret hangout!"

    show yoichi confused1 at p4_1
    voice audio.yoichi_v_doubt1
    yi "Are you all for real?! We’re out in the open for god’s sake!"

    show hiro angry1 at p4_2
    voice audio.hiro_v_shush1
    hi "Shush, Wolfboy! We’re not here to hear you complain!"

    show hiro talking1 at p4_2
    voice audio.hiro_v_natsumi1
    hi "Natsumi, where do we start?"

    show natsumi talking2 at p4_3
    voice audio.natsumi_v_conjunction8c
    n "Alright… The only thing we are confident about so far is that Keitaro wasn’t the one who took that picture."

    show natsumi talking2 at p4_3
    n "But obviously, that’s not enough to convince Sir Goro of his innocence."

    show natsumi talking2 at p4_3
    voice audio.natsumi_v_conjunction4
    n "On the other hand, we believe that someone else stole Keitaro’s camera, took the picture, then returned it to the tent before any of us noticed. "

    show natsumi thinking1 at p4_3
    voice audio.natsumi_v_unsure1
    n "We all know it wasn’t one of us. So our suspect must have been someone who really hates Keitaro…"

    show hunter confused1 at p4_4
    voice audio.hunter_v_confused1
    hu "But everyone in camp is our friend, Natsumi… "

    show yoichi angry1 at p4_1
    voice audio.yoichi_v_sarcastic2
    yi "Did you completely forget about that red-headed twerp?!"

    show hiro surprised1 at p4_2
    voice audio.hiro_v_surprised1b
    hi "You mean Taiga…?"

    show natsumi talking4 at p4_3
    voice audio.natsumi_v_ithinkso1
    n "I think he's our only potential culprit too… But remember when we ran into him back at the beach…?"
    n "He told Keitaro he wanted to be friends and start fresh…"

    show yoichi annoyed1 at p4_1
    voice audio.yoichi_v_rush4c
    yi "Come on. He was a terrible actor! He was just pretending the whole time!"

    show yoichi angry2 at p4_1
    voice audio.yoichi_v_annoyed2
    yi "Tch. I bet that brat is trying to get back at us for what happened back at the sportsfest! "

    hide hunter_camp
    hide hunter confused1
    show hunter2_camp at p4_4
    show hunter2 thinking1 at p4_4
    voice audio.hunter_v_thinking1
    hu "Hmm… Now that I think about it… we didn’t see him or his friends when Natsumi and Keitaro were being scolded by Sir Goro either…"

    show yoichi talking1 at p4_1
    voice audio.yoichi_v_agree9a1
    yi "Yeah! And remember when that twerp tried to guilt-trip the hell outta Keitaro on our way back to camp?"

    show hiro talking1 at p4_2
    voice audio.hiro_v_agree1
    hi "Oh, yeah! That was a dead giveaway!"

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at p4_3
    show natsumi2 thinking1 at p4_3
    voice audio.natsumi_v_thinking1
    n "Hmm… Now, this makes a lot of sense."
    n "Taiga has stirred up a lot of trouble before. I guess I was wrong to believe he’d moved past all of that."

    show hiro confused1 at p4_2
    voice audio.hiro_v_wait2b
    hi "Wait, wait, wait… If it’s already this obvious, then why don’t we just tell the scoutmasters that this is Taiga’s fault? "

    show yoichi angry1 at p4_1
    voice audio.yoichi_v_insult2
    yi "Don’t be stupid! If that old man didn’t even try to listen to Mr. Perfect here, why the hell do you think he’d listen to us? "

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p4_4
    show hunter talking2 at p4_4
    voice audio.hunter_v_well1
    hu "More importantly, we don’t really have any evidence to prove that Taiga was the one who did it."

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p4_3
    show natsumi talking2 at p4_3
    voice audio.natsumi_v_but2
    n "But we do agree on one thing: Taiga is the only one who had a motive to frame Keitaro like that."

    show yoichi confused1 at p4_1
    voice audio.yoichi_v_soo1a
    yi "So, what now, Mr. Perfect? Want me to drag that twerp all the way to the office and choke him 'til he confesses?"

    show natsumi angry2 at p4_3
    voice audio.natsumi_v_yoichi6
    n "Obviously, we can’t do that, Yoichi."

    show natsumi thinking1 at p4_3
    voice audio.natsumi_v_idea1
    n "But I do have this crazy idea… It’s gonna take a while to explain but hear me out."

    show natsumi angry1 at p4_3
    voice audio.natsumi_v_conjunction3b
    n "Right now, we all believe that Taiga is our main suspect here."
    n "The problem is, we can’t really prove that he did it unless we have some sort of evidence just like Hunter said. Accusing him blindly will only infuriate Sir Goro… "

    show natsumi serious1 at p4_3
    voice audio.natsumi_v_conjunction8b
    n "We need to get some clues about how the photo was taken in the first place. Then we can maybe use those to help prove Keitaro’s innocence."

    hide hiro_camp
    hide hiro confused1
    show hiro2_camp at p4_2
    show hiro2 confused3 at p4_2
    voice audio.hiro_v_question2
    hi "But how do we get any kind of clues? We’re already so far from the crime scene…"

    show natsumi angry1 at p4_3
    voice audio.natsumi_v_disagree3a
    n "Not quite, Hiro. We still have the most crucial evidence back here at the camp."
    n "And that is the actual photo of Sir Goro."

    show yoichi playful3 at p4_1
    voice audio.yoichi_v_hah2
    yi "Hah! Good luck getting that thing – it’s probably in that old man’s office by now."

    show natsumi talking2 at p4_3
    voice audio.natsumi_v_agree8c
    n "That’s true… Sir Goro was really embarrassed by that photo… He probably won’t want anyone to ever see it again."

    show natsumi talking4 at p4_3
    voice audio.natsumi_v_but4
    n "But on the bright side, I didn’t see the scoutmasters dispose or destroy it, so I’m sure they’ve kept it safe and hidden somewhere in there."
    n "And what better place to hide it than in Sir Goro’s drawer in the office. It’s where most confiscated items go. "

    show hiro2 confused2 at p4_2
    voice audio.hiro_v_doubt5
    hi "Are you sure that’s where the photo would even be?"

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at p4_3
    show natsumi2 thinking1 at p4_3
    voice audio.natsumi_v_unsure1b
    n "There’s nowhere else I think it could be…"

    show hiro2 confused1 at p4_2
    voice audio.hiro_v_conjunction2c
    hi "Well, it sounds like that’s the best lead we have right now."

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p4_4
    show hunter2 normal1 at p4_4
    voice audio.hunter_v_suspicious2
    hu "But how do we get the picture? Isn’t the office always occupied by at least one of the scoutmasters?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "But how do we get the picture? Isn’t the office always occupied by at least one of the scoutmasters?{fast}"
        "This is too risky.":
            $ working = True
            $ score_natsumi -= 1
            hide natsumi2_camp
            hide natsumi2 thinking1
            show natsumi_camp at p4_3
            show natsumi sigh2 at p4_3
            voice audio.natsumi_v_cringe1c
            n "You’re right, Hunter… It’s too risky to try and get that picture…"
            n "Even if we did distract the scoutmasters, we’ll probably get caught if we aren’t careful…"

            show yoichi confused1 at p4_1
            voice audio.yoichi_v_confused1
            yi "What, are you just gonna back down now?"

            hide natsumi_camp
            hide natsumi sigh2
            show natsumi2_camp at p4_3
            show natsumi2 sad2 at p4_3
            voice audio.natsumi_v_i2
            n "N-No, I just…"

            show yoichi angry1 at p4_1
            voice audio.yoichi_v_argh1
            yi "Screw this! Let’s just sneak in at night and steal the photo!"

            hide hiro2_camp
            hide hiro2 confused1
            show hiro_camp at p4_2
            show hiro talking2 at p4_2
            voice audio.hiro_v_agree1
            hi "Good call, Wolfboy! If we do it at that time, the office should be empty!"

            show yoichi confident3 at p4_1
            voice audio.yoichi_v_boastful3
            yi "I know, I know, I’m a genius~!"

            hide natsumi2_camp
            hide natsumi2 sad2
            show natsumi_camp at p4_3
            show natsumi sigh2 at p4_3
            voice audio.natsumi_v_sigh3
            n "*sigh* I guess we don’t have any other choice…"
        "Let's ask Scoutmaster Yoshi to help us.":
            $ working = True
            hide natsumi2_camp
            hide natsumi2 thinking1
            show natsumi_camp at p4_3
            show natsumi talking2 at p4_3
            voice audio.natsumi_v_unsure1
            n "Well… we could ask Scoutmaster Yoshi to help us out."
            n "After all, he doesn’t believe Keitaro took that photo either. Maybe he’d be willing to lend us a hand."

            show yoichi annoyed1 at p4_1
            voice audio.yoichi_v_unsure4
            yi "Fat chance! Even if Sheriff Brokeback’s on our side, there’s no way he’d steal that photo from the old geezer for us!"

            show natsumi surprised3 at p4_3
            voice audio.natsumi_v_surprised4a
            n "Oh… You’re right… It would put him in even more trouble than he's already in too…"

            show natsumi sad2 at p4_3
            voice audio.natsumi_v_apology2
            n "I’m sorry, that was a bad idea."

            show yoichi talking2 at p4_1
            voice audio.yoichi_v_conjunction1e
            yi "I say we just sneak in at night and steal the photo!"

            hide hiro2_camp
            hide hiro2 confused1
            show hiro_camp at p4_2
            show hiro talking2 at p4_2
            voice audio.hiro_v_agree1
            hi "Good call, Wolfboy! If we do it at that time, the office should be empty!"

            show yoichi confident3 at p4_1
            voice audio.yoichi_v_boastful3
            yi "I know, I know, I’m a genius~!"

            show natsumi sigh2 at p4_3
            voice audio.natsumi_v_sigh3
            n "*sigh* I guess we don’t have any other choice…"
        "The office is always empty at night.":
            $ working = True
            $ score_natsumi += 1
            hide natsumi2_camp
            hide natsumi2 thinking1
            show natsumi_camp at p4_3
            show natsumi talking4 at p4_3
            voice audio.natsumi_v_but4
            n "But the office is empty at night, Hunter."

            show hiro2 surprised3 at p4_2
            voice audio.hiro_v_wait2a
            hi "Wait. Are you saying we should break into the office and steal the photo, Natsumi?"

            hide natsumi_camp
            hide natsumi talking4
            show natsumi2_camp at p4_3
            show natsumi2 thinking1 at p4_3
            voice audio.natsumi_v_unsure2
            n "If we go inside the office while everyone’s asleep, we should be able to get the photo back without anyone knowing."

            show yoichi laugh2 at p4_1
            voice audio.yoichi_v_happy2
            yi "Haha, you’re planning something cool for a change! Where has this Mr. Perfect been all this time?"
        "Sneak in and steal the photo.":
            $ working = True
            $ score_natsumi += 2
            hide natsumi2_camp
            hide natsumi2 thinking1
            show natsumi_camp at p4_3
            show natsumi angry1 at p4_3
            voice audio.natsumi_v_here
            n "We have no choice but to… sneak in at night and steal the photo."

            show yoichi confused1 at p4_1
            voice audio.yoichi_v_confused1
            yi "Hold up. What did you just say?"

            show yoichi playful1 at p4_1
            voice audio.yoichi_v_hah1
            yi "Who knew you could even use the word 'steal' and 'sneak' in the same sentence, Mr. Perfect!"
            yi "You sure you didn’t just hit your head and go crazy earlier?"

            show natsumi sad2 at p4_3
            voice audio.natsumi_v_yoichi5
            n "Y-Yoichi, I’m serious…"

            show natsumi talking4 at p4_3
            voice audio.natsumi_v_unsure1
            n "If we go inside the office while everyone’s asleep, we should be able to get the photo back without anyone knowing."

            show yoichi laugh2 at p4_1
            voice audio.yoichi_v_happy2
            yi "Haha, you’re planning something cool for a change! Where has this Mr. Perfect been all this time?"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p4_3
    show natsumi thinking1 at p4_3
    voice audio.natsumi_v_thinking3a
    n "Although, our other problem is that the doors to the office are usually locked at night, and Scoutmaster Yuri usually keeps all the keys with her. "

    show hunter2 thinking1 at p4_4
    voice audio.hunter_v_doubt2
    hu "Will we have to steal those as well…?"

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p4_2
    show hiro2 confused3 at p4_2
    voice audio.hiro_v_thinking3a
    hi "Hmm… Isn’t there some other way we can get in, Natsumi?"

    hide natsumi_camp
    hide natsumi thinking1
    show natsumi2_camp at p4_3
    show natsumi2 talking2 at p4_3
    voice audio.natsumi_v_conjunction2
    n "Actually… there is… "
    n "T-There’s a low window right behind the office. The lock on it is broken right now…"
    n "Only I, Sir Aiden and Scoutmaster Yoshi know about this… Sir Aiden said that he’d fix it, but he hasn’t been able to work on it yet…"

    show yoichi grin1 at p4_1
    voice audio.yoichi_v_agree8c1
    yi "Then that’s our way in! "

    show yoichi laugh2 at p4_1
    voice audio.yoichi_v_happy2
    yi "Haha! I take back about what I said about you being lame, Mr. Perfect."

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p4_3
    show natsumi compassion2 at p4_3
    voice audio.natsumi_v_gratitude2
    n "O-Oh… Thank you, Yoichi… I guess…"

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at p4_1
    show yoichi2 tired1 at p4_1
    voice audio.yoichi_v_annoyed2
    yi "Psh. Don’t get mushy on me now."

    show hunter2 confused1 at p4_4
    voice audio.hunter_v_soo1a
    hu "So, who’s going inside the office to get the picture…?"

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p4_2
    show hiro grin2 at p4_2
    voice audio.hiro_v_idea5
    hi "Good question! Since Natsumi knows everything about the office and the camp, I think he should go in!"
    hi "That way, we can find the picture as fast as we can."

    hide natsumi_camp
    hide natsumi compassion2
    show natsumi2_camp at p4_3
    show natsumi2 thinking1 at p4_3
    voice audio.natsumi_v_conjunction2
    n "Actually… I wanted to ask for your help on that one… I’m afraid I wouldn’t be able to do it because the windows are too small for me to enter…"
    n "Any one of you would definitely fit through that window, though. I could just tell the three of you where the picture is stored exactly!"

    hide hunter2_camp
    hide hunter2 confused1
    show hunter_camp at p4_4
    show hunter sad1 at p4_4
    voice audio.hunter_v_conjunction4a1
    hu "Well… I don't think I should go inside either…"
    hu "I-I can’t move well within the dark… I might trip or make some loud noise that could get us caught… "

    show hunter sigh1 at p4_4
    hu "I don't want to be the one who gets us all in trouble…"

    hide yoichi2_camp
    hide yoichi2 tired1
    show yoichi_camp at p4_1
    show yoichi annoyed4 at p4_1
    voice audio.yoichi_v_annoyed5a2
    yi "What a bunch of chickens! If you guys won’t do it, I’ll just do it myself!"

    voice audio.yoichi_v_sigh2
    yi "You lame-os can just stand watch outside and tell me if anyone is coming."

    show hiro angry1 at p4_2
    voice audio.hiro_v_hey2
    hi "H-Hey! I’m coming with you! There’s no way I can trust you to find the picture by yourself!"

    show yoichi annoyed3 at p4_1
    voice audio.yoichi_v_annoyed2
    yi "Psh. You better not slow me down, Torch-head!"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p4_3
    show natsumi talking4 at p4_3
    voice audio.natsumi_v_agree5a
    n "Alright, then we all know the plan. "
    n "For now, all we can do is wait 'til midnight when everyone’s asleep… We’ll meet up at the office then!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_office_sunset with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu

    play sound doorknock
    show goro_camp at center
    show goro talking7 at center
    voice audio.goro_vsh5_line1
    g "Come in."

    show goro_camp at left
    show goro talking7 at left
    with move

    show yoshinori_camp at right
    show yoshinori talking5 at right
    with dissolve

    voice audio.yoshinori_vsn5_line1
    yo "Sir."

    show goro talking2 at left
    voice audio.goro_vsn5_line1
    g "What’s your business here, Yoshinori?"

    show yoshinori thinking1 at right
    voice audio.yoshinori_vsn5_line2
    yo "W-Well, sir… I’ve been thinking about what you said earlier… And I wanted to apologize for raising my voice."

    show goro talking2 at left
    voice audio.goro_vsn5_line2
    g "Is that so?"

    show yoshinori talking5 at right
    voice audio.yoshinori_vsn5_line3
    yo "You have every reason to be angry at how things have turned out to be."

    voice audio.yoshinori_vsn5_line4
    yo "I shouldn’t have disobeyed the rules and broken your trust in the first place."

    show goro talking8 at left
    voice audio.goro_vsn5_line3
    g "You know I only set these rules because I want everyone safe, Yoshinori. "

    show goro talking1 at left
    voice audio.goro_vsn5_line4
    g "If one of our scouts got hurt because of your negligence to observe the rules, we would have suffered an even bigger problem than last year’s incident."

    show yoshinori sad2 at right
    voice audio.yoshinori_vsn5_line5
    yo "I understand."

    show goro talking2 at left
    voice audio.goro_vsn5_line5
    g "It’s much easier on us both when you own up to your mistakes like this. "

    show goro talking9 at left
    voice audio.goro_vsn5_line6
    g "The only reason I’m giving you another chance is because no one was hurt under your watch."

    show yoshinori sad3 at right
    yo "..."

    show goro confused2 at left
    voice audio.goro_vsn5_line7
    g "Do you have any further business with me?"

    show yoshinori confused3 at right
    voice audio.yoshinori_vsn5_line6
    yo "W-Well, actually… I was concerned about Mr. Nagame’s expulsion."

    show goro talking2 at left
    voice audio.goro_vsn5_line8
    g "Ah. Speaking of, I want you to sign these papers."
    g "*hands over a paper to Yoshinori*"

    play music winter_wolf_slow loop
    voice audio.yoshinori_vsh5_line2
    yo "Is... Is this an expulsion notice…?"

    show goro talking8 at left
    voice audio.goro_vsh5_line2
    g "Yes, I have made up my mind. This camp is no place for that boy."

    show yoshinori surprised1 at right
    voice audio.yoshinori_vsn5_line7
    yo "W-Wait a minute, sir… S-Shouldn’t you think about this for a little longer? "

    show yoshinori talking2 at right
    voice audio.yoshinori_vsn5_line8
    yo "The main reason I'm here is to make you reconsider this."

    show goro talking7 at left
    voice audio.goro_vsn5_line9
    g "Then you obviously haven't been paying attention to what you or I have been saying."

    voice audio.goro_vsn5_line10
    g "He's violated enough rules for me to expel him."

    hide yoshinori_camp
    hide yoshinori surprised4
    show yoshinori2_camp at right
    show yoshinori2 surprised1 at right
    voice audio.yoshinori_vsh5_line3
    yo "B-But sir, y-you can’t do that!"

    show yoshinori2 talking2 at right
    voice audio.yoshinori_vsn5_line9
    yo "Keitaro is a good scout! I’ve known him long and well enough to know he would never be able to do such a thing!"

    show yoshinori2 talking6 at right
    voice audio.yoshinori_vsn5_line10
    yo "Can you at least give me a chance to prove he did not commit the prank?"

    hide goro_camp
    hide goro talking7
    show goro2_camp at left
    show goro2 angry2 at left
    voice audio.goro_vsn5_line11
    g "Why do you keep stalling my decision?! He deserves to be disciplined!"
    voice audio.goro_vsh5_line9
    g "I didn’t hear you reprimand your subordinates even once!"

    hide yoshinori2_camp
    hide yoshinori2 talking6
    show yoshinori_camp at right
    show yoshinori sad3 at right
    yo "..."

    show goro2 angry1 at left
    voice audio.goro_vsh5_line10
    g "I made you a scoutmaster so that you could be like me! Not so that you could go soft and forget what it means to discipline ill-mannered scouts!"

    hide yoshinori_camp
    hide yoshinori sad3
    show yoshinori2_camp at right
    show yoshinori2 angry2 at right
    voice audio.yoshinori_vsh5_line6
    yo "I did try to be like you, sir! But did you already forget what happened?!"

    show yoshinori2 angry4 at right
    voice audio.yoshinori_vsh5_line7
    yo "All of the scouts stopped respecting me… because of the way YOU ordered me to act!"
    voice audio.yoshinori_vsh5_line8
    yo "That’s what made most of them leave in the first place!"

    show yoshinori2 angry3 at right
    voice audio.yoshinori_vsh5_line10
    yo "I’ve always looked up to you, sir. I had always thought that you were someone I should aspire to be like."
    voice audio.yoshinori_vsh5_line11
    yo "But when I look at you now… it’s you who’s changed for the worse, sir. "

    show goro2 angry5 at left
    voice audio.goro_vsh5_line11
    g "Don’t you raise your voice at me!"

    hide yoshinori2_camp
    hide yoshinori2 angry3
    show yoshinori_camp at right
    show yoshinori sad2 at right
    voice audio.yoshinori_vsh5_line14
    yo "I’m sorry, sir. But I can’t just sit idly by… I promised myself I’d bring back the Camp Buddy you built."
    voice audio.yoshinori_vsh5_line15
    yo "The Camp Buddy that I grew up with! The one I dreamed of working at!"

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at right
    show yoshinori2 angry1 at right
    voice audio.yoshinori_vsh5_line16
    yo "That’s the whole reason I became a scoutmaster in the first place!"

    hide goro2_camp
    hide goro2 angry5
    show goro_camp at left
    show goro angry7 at left
    g "..."

    hide yoshinori2_camp
    hide yoshinori2 angry1
    show yoshinori_camp at right
    show yoshinori talking5 at right
    voice audio.yoshinori_vsh5_line17
    yo "Respect is something you earn. Fear is something you force."
    voice audio.yoshinori_vsh5_line18
    yo "The scouts don’t respect you, sir. They’re terrified of you. "

    show yoshinori talking6 at right
    voice audio.yoshinori_vsh5_line19
    yo "I thought a buddy was always supposed to show a bright smile on his face…"
    voice audio.yoshinori_vsh5_line20
    yo "I can’t believe those words came from someone who now can’t do anything but frown at every little bad thing that happens!"

    show yoshinori talking5 at right
    voice audio.yoshinori_vsh5_line21
    yo "What happened to you, sir…? Have you really given up on yourself?"
    voice audio.yoshinori_vsh5_line22
    yo "You used to tell me that this place is what gave you happiness…"

    show yoshinori sad2 at right
    voice audio.yoshinori_vsh5_line23
    yo "But why can’t I feel that at all from you anymore..?"
    yo "..."

    show goro angry4 at left
    voice audio.goro_vsn5_line12
    g "Get out of my sight."

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at right
    show yoshinori2 talking2 at right
    voice audio.yoshinori_v_goro7
    yo "But, sir…!"

    hide goro_camp
    hide goro angry4
    show goro2_camp at left
    show goro2 angry2 at left
    voice audio.goro_vsn5_line13
    g "NOW!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at right
    show yoshinori surprised2 at right
    yo "..."

    hide yoshinori_camp
    hide yoshinori surprised2
    with dissolve

    hide goro2_camp
    hide goro2 angry2
    show goro_camp at left
    show goro angry4 at left
    g "..."

    voice audio.goro_vsn5_line14
    g "*sigh*"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    show yuri_camp at center
    show yuri surprised1 at center
    show aiden2_camp at right
    show aiden2 surprised3 at right
    voice audio.aiden_v_surprised3a
    a "C-Crap, he’s coming out!"

    voice audio.yuri_v_surprised1b
    yu "O-Oh!"

    show yuri_camp at left
    show yuri surprised1 at left
    show aiden2_camp at center
    show aiden2 surprised3 at center
    with move

    show yoshinori_camp at right
    show yoshinori sad4 at right
    with dissolve

    yo "..."

    show aiden2 surprised2 at center
    voice audio.aiden_v_wait1
    a "W-Whoa there! Slow down, Yoshi!"

    show yuri sad3 at left
    voice audio.yuri_v_thinking1
    yu "W-We heard what happened, Yoshi… "
    yu "You and Dad are both upset right now. Getting just as mad as he is really isn’t going to solve anything."

    hide yoshinori_camp
    hide yoshinori sad4
    show yoshinori2_camp at right
    show yoshinori2 angry2 at right
    voice audio.yoshinori_v_panic1
    yo "I… I just can’t believe he still won’t listen… I apologized to him, and tried to reason with him calmly and rationally… "

    show yuri worry2 at left
    voice audio.yuri_v_yoshinori6
    yu "Yoshi… "

    show yoshinori2 angry3 at right
    voice audio.yoshinori_v_idea2
    yo "I need to talk to the scouts. I’m sure I can find a way to prove that this isn’t Keitaro’s fault."

    show yoshinori2_camp at right2
    show yoshinori2 angry3 at right2
    show aiden2_camp at left4
    show aiden2 surprised2 at left4
    with move

    hide yoshinori2_camp
    hide yoshinori2 angry3
    show yoshinori_camp at right2
    show yoshinori surprised2 at right2
    hide aiden2_camp
    hide aiden2 surprised2
    show aiden_camp at left4
    show aiden annoyed3 at left4
    voice audio.aiden_v_disagree2
    a "You’re not going anywhere, Yoshi. "

    show aiden annoyed3 at left4
    voice audio.aiden_v_needtodo1
    a "You need to take a breather, 'cause right now you’re just as tense as everyone else! "

    show yoshinori sad4 at right2
    yo "..."

    show aiden talking5 at left4
    voice audio.aiden_v_idea1
    a "Hey, I know! How about we go have a drink? I’ll shell out that booze I’ve been saving since last year! That should help you relax a little!"

    show yoshinori sigh2 at right2
    voice audio.yoshinori_v_sigh2
    yo "A-Alright…"

    hide aiden_camp
    hide aiden talking5
    hide yoshinori_camp
    hide yoshinori sigh3
    with dissolve

    show yuri_camp at center
    show yuri sigh2 at center
    with move

    voice audio.yuri_v_sigh1
    yu "*sigh* Maybe this camp really is destined to be shut down…"

    voice audio.yuri_v_ohdear1
    yu "If this keeps up, Yoshi and Dad will no longer get along…"
    yu "I should try calm down my dad as well…"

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

    scene bg_campsite_night_lightsoff with fade
    $ location = location_campsite
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show hunter_sleep at left
    show hunter normal1 at left
    show hiro2_sleep at center
    show hiro2 normal2 at center
    show yoichi2_sleep at right
    show yoichi2 annoyed1 at right
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, where is that stupid Mr. Perfect?! Isn't he always supposed to be on time or something?"

    show hiro2 talking1 at center
    voice audio.hiro_v_agree1
    hi "Yeah, Wolfboy… It is way past midnight already. He should've been here before us."

    show hunter talking2 at left
    voice audio.hunter_v_wait1
    hu "Guys, let’s wait a little longer. He did say he was just gonna do something in the cabin."

    show yoichi2 angry4 at right
    voice audio.yoichi_v_grr2
    yi "I say he chickened out! He’s probably too much of a goody-two-shoes for this."

    show hunter talking1 at left
    voice audio.hunter_v_yoichi4
    hu "D-Don't say that, Yoichi…. "

    show yoichi2 talking3 at right
    voice audio.yoichi_v_conjunction1a1
    yi "Well, I don't see him around, Twinkerbell. It's not like he's here to tell us he didn't ditch."

    show hiro2 confused1 at center
    voice audio.hiro_v_thinking1
    hi "Now that I think about it, I still can’t believe he asked to do something like this with us…"
    hi "Maybe he changed his mind…?"

    show yoichi2 annoyed2 at right
    voice audio.yoichi_v_annoyed2
    yi "Tch, we should’ve known better."

    show hunter_sleep at p4_2
    show hunter surprised1 at p4_2
    show hiro2_sleep at p4_3
    show hiro2 normal1 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 annoyed2 at p4_4
    with move

    show natsumi_sleep at p4_1
    show natsumi talking1 at p4_1
    with dissolve

    voice audio.natsumi_v_greeting2
    n "H-Hey, guys!"

    show hunter surprised1 at p4_2
    voice audio.hunter_v_surprised1
    hu "Oh! There you are, Natsumi!"

    show natsumi compassion2 at p4_1
    voice audio.natsumi_v_apology2a
    n "Sorry I’m late, guys! I was just making sure Keitaro was still asleep."
    n "He must have been exhausted, skipping dinner like that. But I guess that means he won’t wake up until we do this tonight."

    show natsumi compassion5 at p4_1
    voice audio.natsumi_v_laugh2
    n "At least, I hope he doesn’t."

    hide hiro2_sleep
    hide hiro2 normal1
    show hiro_sleep at p4_3
    show hiro grin1 at p4_3
    voice audio.hiro_v_boastful3a
    hi "I don’t think you have to worry that much about Keitaro waking up, Natsumi. That guy sleeps like a log!"

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_conjunction1
    n "Oh, I also passed by the scoutmaster's cabin to make sure they were asleep too."
    n "I saw Sir Aiden and Scoutmaster Yoshi in the mess hall, but they looked like they were too busy with something to be a problem for us tonight."

    hide yoichi2_sleep
    hide yoichi2 annoyed2
    show yoichi_sleep at p4_4
    show yoichi confident2 at p4_4
    voice audio.yoichi_v_hehe6
    yi "For a second there, I thought the plan was just for show and you were gonna bail on us! "

    show natsumi angry2 at p4_1
    voice audio.natsumi_v_denial2
    n "Of course not, Yoichi! "

    hide hiro_sleep
    hide hiro grin1
    show hiro2_sleep at p4_3
    show hiro2 talking1 at p4_3
    voice audio.hiro_v_conjunction2a
    hi "I have to admit, though… I really thought you weren't gonna show up too."

    show hunter normal1 at p4_2
    voice audio.hunter_v_thinking1
    hu "I mean… you're not exactly the kind of guy who'd ask us to break the rules like this."

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I mean… you're not exactly the kind of guy who'd ask us to break the rules like this.{fast}"
        "This is the right thing to do.":
            $ working = True
            $ score_natsumi += 2
            show natsumi serious1 at p4_1
            voice audio.natsumi_v_but4
            n "But we’re doing the right thing here."
            n "We can’t just let Keitaro get expelled over something he didn’t do…"
        "We're doing this for Keitaro.":
            $ working = True
            $ score_natsumi +=1
            hide natsumi_sleep
            hide natsumi angry2
            show natsumi2_sleep at p4_1
            show natsumi2 talking2 at p4_1
            voice audio.natsumi_v_unsure1c
            n "We’re doing this for Keitaro…"
            n "We can’t just let Keitaro get expelled over something he didn’t do…"
        "I'm partly to blame for all of this.":
            $ working = True
            hide natsumi_sleep
            hide natsumi angry2
            show natsumi2_sleep at p4_1
            show natsumi2 sad2 at p4_1
            voice audio.natsumi_v_unsure1c
            n "Well, I'm partly to blame for all this…"
            n "We have to do this if we don't want Keitaro to be expelled."
        "It's not like we have any other choice.":
            $ working = True
            $ score_natsumi -= 1
            hide natsumi_sleep
            hide natsumi angry2
            show natsumi2_sleep at p4_1
            show natsumi2 talking3 at p4_1
            voice audio.natsumi_v_unsure1b
            n "It’s not like we have any other choice…"
            n "We have to do this if we don't want Keitaro to be expelled."

    show hunter talking1 at p4_2
    voice audio.hunter_v_agree3b1
    hu "We understand, Natsumi."

    show hunter laugh3 at p4_2
    voice audio.hunter_v_laugh2
    hu "I'm really glad you made up your mind to do this!"

    show yoichi talking5 at p4_4
    voice audio.yoichi_v_rush1
    yi "Enough with the cheesy talk; let’s get this raid started already!"

    hide natsumi2_sleep
    hide natsumi2 talking3
    hide natsumi2 talking2
    hide natsumi2 sad2
    show natsumi_sleep at p4_1
    show natsumi talking1 at p4_1
    voice audio.natsumi_v_agree5a
    n "Ah, right! We can’t stay out here too long or else we’ll get caught."

    hide hiro2_sleep
    hide hiro2 talking1
    show hiro_sleep at p4_3
    show hiro talking1 at p4_3
    voice audio.hiro_v_sooo2
    hi "Alright, since Wolfboy and I are in charge of breaking into the office, where do we find the photo again, Natsumi?"

    hide natsumi_sleep
    hide natsumi talking1
    show natsumi2_sleep at p4_1
    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_thinking3a
    n "The scoutmasters keep the confiscated items in the left drawer of the big desk in the room… You really can’t miss it."

    show hiro talking1 at p4_3
    voice audio.hiro_v_agree3a
    hi "Alright, that’s all we needed to know! Come on, Wolfboy. Let’s get inside!"

    show yoichi playful1 at p4_4
    voice audio.yoichi_v_hehe3
    yi "Hehe, now the real fun starts!"

    hide natsumi2_sleep
    hide natsumi2 talking2
    show natsumi_sleep at p4_1
    show natsumi confident1 at p4_1
    voice audio.natsumi_v_relief1
    n "Hunter and I will stand guard out here. We'll let you two know if the scoutmasters or anyone else are coming."

    show hiro grin1 at p4_3
    voice audio.hiro_v_agree2c
    hi "Got it!"

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_agree6a
    n "Good luck, you two! We’re counting on you!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    scene bg_office_night_lightsoff with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show hiro_sleep at center
    show hiro talking1 at center
    voice audio.hiro_v_hey2
    hi "What’s the holdup, Wolfboy?! Get in here already!"

    voice audio.yoichi_v_rage3
    yi "Shut up, will you?!"
    yi "This stupid thing won’t open all the way… "

    voice audio.yoichi_v_grr3
    yi "Grrhh! I think I’m stuck!"

    show hiro angry3 at center
    voice audio.hiro_v_boastful3a
    hi "It’s because of your huge butt!"

    voice audio.yoichi_v_rage4
    yi "S-Shut it, Torch-head! You better watch your mouth!"
    yi "Just pull me in already!"

    show hiro pain1 at center
    voice audio.hiro_v_hngh1a
    hi "I’m trying! Hnnnghhh!!!"

    play sound fallingbody
    show hiro_sleep at left2
    show hiro pain1 at left2
    show yoichi_sleep at right2
    show yoichi angry6 at right2
    voice audio.yoichi_v_surprised2a
    yi "GAH!" with vpunch

    voice audio.natsumi_v_shh1a
    n "G-Guys, keep it down a little, you’re making a lot of noise…"

    show hiro angry6 at left2
    voice audio.hiro_v_ugh2
    hi "Hey! It’s Wolfboy’s fault for having such a giant butt!"

    show yoichi angry4 at right2
    voice audio.yoichi_v_rage3
    yi "I said shut it, Torch-head!!!"

    show hiro talking1 at left2
    voice audio.hiro_v_conjunction2
    hi "Let's just find that picture already. I'll look for it in the shelves over here, and you look in the drawers."

    show hiro_sleep at p5_1
    show hiro talking1 at p5_1
    show yoichi_sleep at p5_5
    show yoichi annoyed2 at p5_5
    with move

    yi "..."

    show hiro angry6 at p5_1
    voice audio.hiro_v_hey4
    hi "Found it yet, Wolfboy?"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_rage1
    yi "Stop pressuring me, Torch-head! I’m at the drawer, but I can’t find the photo! "
    yi "It’s too dark in this damn office!"

    show hiro annoyed3 at p5_1
    voice audio.hiro_v_hmph1
    hi "Where’s that search-dog-tier sense of smell when you need it?!"

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_insult3
    yi "Are you freaking stupid? Why would I sniff a piece of paper?!"

    show hiro angry5 at p5_1
    voice audio.hiro_v_rush1
    hi "We don’t have all night! Just hurry up!!!"

    show yoichi annoyed2 at p5_5
    voice audio.yoichi_v_grr1
    yi "Then come over here and look too, you stupid Torch-head!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    scene bg_campsite_night_lightsoff with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show natsumi_sleep at left2
    show natsumi sigh2 at left2
    show hunter_sleep at right2
    show hunter normal1 at right2
    voice audio.natsumi_v_sigh2
    n "*sigh* Those two never stop arguing, even in times like this. I hope they find the photo quickly before-"

    show hunter surprised2 at right2
    voice audio.hunter_v_natsumi5
    hu "Natsumi! It’s Scoutmaster Yoshi! And he's coming this way!"

    show hunter worry1 at right2
    voice audio.hunter_v_panic5
    hu "W-What do we do?! "
    hu "W-We’ll get in trouble if he sees us… And if he finds out what Hiro and Yoichi are doing…!"

    show natsumi confident1 at left2
    voice audio.natsumi_v_dontworry1
    n "It’s alright, Hunter! We’ll just have to think of a way to stall him! Follow my lead! "

    show natsumi_sleep at center
    show natsumi serious1 at center
    show hunter_sleep at right
    show hunter worry1 at right
    with move

    show yoshinori2_camp_blush2 at left
    show yoshinori2 normal1 at left
    with dissolve

    voice audio.yoshinori_v_campers1b
    yo "Hey! You two! What are you two doing out this late at night? You should both be in bed. "

    show natsumi talking1 at center
    voice audio.natsumi_v_yoshinori1
    n "O-Oh, Scoutmaster Yoshi! W-Well, I was having trouble sleeping tonight and needed a little fresh air."
    n "A-And Hunter's here to keep me company…!"

    hide yoshinori2_camp_blush2
    hide yoshinori2 normal1
    show yoshinori_camp_blush1 at left
    show yoshinori sad1 at left
    voice audio.yoshinori_v_hiccups1d
    yo "I couldn’t *hic* sleep either! Today has just been a roller coaster for all of us, huh?"

    show yoshinori sad2 at left
    voice audio.yoshinori_v_drunkthinking1b
    yo "Y-You’ve had such a *hic* rough *hic* time today, buddy… "

    hide natsumi_sleep
    hide natsumi talking1
    show natsumi2_sleep at center
    show natsumi2 relief1 at center
    voice audio.natsumi_v_unsure1a
    n "A-Ah, well, it’s alright, sir…"

    show yoshinori serious1 at left
    voice audio.yoshinori_v_hiccups1g
    yo "As your scoutmaster, I must do- *hic* "
    yo "I must do my best to… *hic*"

    show yoshinori confused4 at left
    voice audio.yoshinori_v_drunkthinking1b
    yo "Uhh… What was I talking about…?"

    hide natsumi2_sleep
    hide natsumi2 relief1
    show natsumi_sleep at center
    show natsumi worry2 at center
    voice audio.natsumi_v_compassion4
    n "S-Scoutmaster Yoshi, are you alright…?"

    show yoshinori sad1 at left
    voice audio.yoshinori_v_hiccups1i
    yo "*hic* I don't think so.... One of my scouts is getting booted out and I *hic* can't even do anything to stop it..."
    yo "Just what kind of scoutmaster am I....?"

    show natsumi shy2 at center
    voice audio.natsumi_v_yoshinori4
    n "C-Calm down, Scoutmaster Yoshi… "

    hide hunter_sleep
    hide hunter worry1
    show hunter2_sleep at right
    show hunter2 sad3 at right
    voice audio.hunter_v_sir1e
    hu "Maybe you should get some rest, sir…"

    show yoshinori smile1 at left
    voice audio.yoshinori_v_surprised4a
    yo "Oh… I didn’t know you could talk… You’re so adorable. *hic* "

    show hunter2 worry1 at right
    voice audio.hunter_v_doubt2
    hu "Umm… "

    show natsumi_sleep at right4
    show natsumi thinking2 at right4
    show hunter2_sleep at right2
    show hunter2 worry1 at right2
    with move

    voice audio.hunter_v_natsumi2
    hu "N-Natsumi… I think there’s something wrong with Scoutmaster Yoshi…"

    show natsumi awkward1 at right4
    voice audio.natsumi_v_ithinkso1
    n "It looks like he's intoxicated… I can smell alcohol in his breath…"
    n "So, that's what he was doing with Sir Aiden in the mess hall."

    hide hunter2_sleep
    hide hunter2 worry1
    show hunter_sleep at right2
    show hunter talking2 at right2
    voice audio.hunter_v_natsumi4
    hu "What do we do now, Natsumi?"

    hide natsumi_sleep
    hide natsumi talking2
    show natsumi2_sleep at right4
    show natsumi2 thinking1 at right4
    voice audio.natsumi_v_thinking3a
    n "We can actually use this to our advantage and trick him into going away before he sees Hiro and Yoichi coming out of the window."

    hide hunter_sleep
    hide hunter talking2
    show hunter2_sleep at right2
    show hunter2 worry2 at right2
    voice audio.hunter_v_thinking1
    hu "A-Are you sure about this, though…?"

    hide natsumi2_sleep
    hide natsumi2 talking2
    show natsumi_sleep at right4
    show natsumi talking1 at right4
    voice audio.natsumi_v_yeah1
    n "Yes. I'll try and make something up, so back me up, alright?"

    $ shuffle_menu()
    $ working = False
    menu:
        n "Yes. I'll try and make something up, so back me up, alright?{fast}"
        "Shouldn't you be on night patrol, sir?":
            $ working = True
            $ score_natsumi -= 1
            show natsumi_sleep at center
            show natsumi confused3 at center
            show hunter2_sleep at right
            show hunter2 worry2 at right
            with move

            voice audio.natsumi_v_yoshinori3
            n "Shouldn’t you be on night patrol, sir?"

            show yoshinori surprised1 at left
            voice audio.yoshinori_v_surprised4a
            yo "Oh! *hic* You’re right! I totally skipped that tonight, hahaha!"

            hide hunter2_sleep
            hide hunter2 worry2
            show hunter_sleep at right
            show hunter worry1 at right
            voice audio.hunter_v_wait1
            hu "W-Wait, Natsumi…! We might get caught if we just let Scoutmaster Yoshi wander around camp like this…!"

            show natsumi panic2 at center
            voice audio.natsumi_v_panic1
            n "A-Ah, that’s right! I have to trick him some other way…!"

            show natsumi panic1 at center
            voice audio.natsumi_v_cringe1a
            n "U-Um, sir! I think you should totally check out the mess hall area, right now!"
            n "The lights are all on there for some reason!"

            show yoshinori laugh1 at left
            voice audio.yoshinori_v_drunklaugh1b
            yo "Oh, yeah! I almost forgot Aiden is waiting for me there!"

            show yoshinori smile1 at left
            yo "He’s been trying to ease me up all night from all the stress. Isn’t he the sweetest?"
            yo "All the other staff already quit this camp except for him, you know?"

            show yoshinori sad1 at left
            voice audio.yoshinori_v_hiccups1f
            yo "I sure hope he doesn’t leave me too! I’d be *hic*… so sad if he does."

            hide natsumi_sleep
            hide natsumi panic1
            show natsumi2_sleep at center
            show natsumi2 thinking1 at center
            voice audio.natsumi_v_thinking2a
            n "U-Umm…"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_drunshh1b
            yo "Anyway! *hic* He’s waiting for me to come back!"

            hide yoshinori_camp_blush1
            hide yoshinori talking1
            show yoshinori2_camp_blush2 at left
            show yoshinori2 laugh1 at left
            voice audio.yoshinori_v_drunklaugh1b
            yo "HAHAHA! See you boys tomorrow!"

            hide yoshinori2_camp_blush2
            hide yoshinori2 laugh2
            with dissolve

            show hunter sigh1 at right
            voice audio.hunter_v_relief2
            hu "Phew… That was close."

            hide natsumi2_sleep
            hide natsumi2 thinking1
            show natsumi_sleep at center
            show natsumi relief4 at center
            voice audio.natsumi_v_agree8d
            n "Yeah. Good thing we managed to get past that."
        "We're on a date!":
            $ working = True
            show natsumi_sleep at center
            show natsumi surprised1 at center
            show hunter2_sleep at right
            show hunter2 worry2 at right
            with move

            voice audio.natsumi_v_conjunction2
            n "Hunter and I are actually on a date, sir! "

            hide hunter2_sleep
            hide hunter2 worry2
            show hunter_sleep at right
            show hunter worry1 at right
            voice audio.hunter_v_natsumi3
            hu "N-Natsumi?!"

            show yoshinori smile1 at left
            voice audio.yoshinori_v_drunklaugh1b
            yo "Awww, that's so sweet! *hic*"

            show yoshinori laugh1 at left
            voice audio.yoshinori_v_hiccups1f
            yo "I can't even remember *hic* the last time I had a date like you guys~"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_drunkthinking1b
            yo "Although... I guess it's not too late. *hic* I think he's still waiting for me in the mess hall~"
            yo "You two lovebirds have fun tonight *hic* but don't stay up too late! Your scoutmaster's just got some unfinished business to take care of~"

            show natsumi talking1 at center
            voice audio.natsumi_v_agree5a
            n "Alright, Scoutmaster Yoshi! Take care! Hunter and I will just spend some quality time under the stars here for now."

            show hunter compassion5 at right
            voice audio.hunter_v_agree4b1
            hu "Y-Yeah, Scoutmaster Yoshi. We'll be fine right here."

            show yoshinori smile1 at left
            voice audio.yoshinori_v_hiccups1f
            yo "Okay, boys! *hic* Goodnight!"

            hide yoshinori_camp_blush1
            hide yoshinori smile1
            with dissolve

            show hunter sigh1 at right
            voice audio.hunter_v_relief2
            hu "Phew… That was close."

            hide natsumi2_sleep
            hide natsumi2 thinking1
            show natsumi_sleep at center
            show natsumi relief4 at center
            voice audio.natsumi_v_agree8d
            n "Yeah. Good thing we managed to get past that."
        "Look it's a bird!":
            $ working = True
            $ score_natsumi +=1
            show natsumi_sleep at center
            show natsumi surprised1 at center
            show hunter2_sleep at right
            show hunter2 worry2 at right
            with move

            voice audio.natsumi_v_surprised1
            n "It’s a bird!"
            n "It’s a plane!"

            show natsumi laugh1 at center
            voice audio.natsumi_v_laugh2
            n "It’s Scoutmaster Yoshi’s fly open all the way!"

            show hunter2 laugh1 at right
            voice audio.hunter_v_laugh3
            hu "P-Pfft…!"

            show yoshinori surprised1 at left
            voice audio.yoshinori_v_surprised3a
            yo "Whoa! You got me there! Hahaha!"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_hiccups1f
            yo "I *hic* was just in the bathroom!"

            show yoshinori talking3 at left
            voice audio.yoshinori_v_drunshh1a
            yo "And that reminds me, *hic* Aiden and I have some *hic* unfinished business!"

            hide hunter2_sleep
            hide hunter2 laugh1
            show hunter_sleep at right
            show hunter surprised1 at right
            voice audio.hunter_v_question3a1
            hu "W-Wha…!"

            show yoshinori compassion1 at left
            voice audio.yoshinori_v_drunkthinking1b
            yo "I told him I don't need him to cheer me up like this! But he really is just the sweetest guy!"
            yo "All the other staff already quit this camp except for him, you know?"

            show yoshinori sad1 at left
            voice audio.yoshinori_v_hiccups1f
            yo "I sure hope he doesn’t leave me too! I’d be *hic*… so sad if he does."

            hide natsumi_sleep
            hide natsumi laugh1
            show natsumi2_sleep at center
            show natsumi2 thinking1 at center
            voice audio.natsumi_v_thinking2a
            n "U-Umm…"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_drunshh1b
            yo "Anyway! *hic* He’s waiting for me to come back!"

            hide yoshinori_camp_blush1
            hide yoshinori talking1
            show yoshinori2_camp_blush2 at left
            show yoshinori2 laugh1 at left
            voice audio.yoshinori_v_drunklaugh1b
            yo "HAHAHA! See you boys tomorrow!"

            hide yoshinori2_camp_blush2
            hide yoshinori2 laugh2
            with dissolve

            show hunter confused1 at right
            voice audio.hunter_v_doubt2
            hu "W-What… just happened…?"

            hide natsumi2_sleep
            hide natsumi2 thinking1
            show natsumi_sleep at center
            show natsumi compassion5 at center
            voice audio.natsumi_v_unsure1
            n "L-Let’s just pretend that we didn’t see any of that, Hunter…"

            show hunter talking1 at right
            voice audio.hunter_v_agree2a
            hu "R-Right…"
        "Intruder alert!":
            $ working = True
            $ score_natsumi += 1
            show natsumi_sleep at center
            show natsumi angry2 at center
            show hunter2_sleep at right
            show hunter2 worry2 at right
            with move

            voice audio.natsumi_v_yoshinori2
            n "Scoutmaster Yoshi! I think I just saw a person running in the direction of the mess hall. "

            hide hunter2_sleep
            hide hunter2 worry2
            show hunter_sleep at right
            show hunter talking1 at right
            voice audio.hunter_v_agree4b2
            hu "Yeah! We’re afraid it could’ve been a burglar…! "

            hide yoshinori_camp_blush1
            hide yoshinori smile1
            show yoshinori2_camp_blush2 at left
            show yoshinori2 laugh1 at left
            voice audio.yoshinori_v_drunkburger1a1
            yo "A burger?! Where?! I could use a burger right now! "

            hide yoshinori2_camp_blush2
            hide yoshinori2 laugh1
            show yoshinori_camp_blush1 at left
            show yoshinori compassion1 at left
            voice audio.yoshinori_v_compassion4e
            yo "Aww~ Did Aiden cook for me again? He’s just the sweetest guy!"
            yo "All the other staff already quit this camp except for him, you know?"

            show yoshinori sad1 at left
            voice audio.yoshinori_v_hiccups1f
            yo "I sure hope he doesn’t leave me too! I’d be *hic*… so sad if he does."

            hide natsumi_sleep
            hide natsumi talking1
            show natsumi2_sleep at center
            show natsumi2 thinking1 at center
            voice audio.natsumi_v_thinking2a
            n "U-Umm…"

            show yoshinori smile1 at left
            voice audio.yoshinori_v_drunshh1b
            yo "And just between you and me, I’ve always liked how Aiden serves me his buns."

            hide yoshinori_camp_blush1
            hide yoshinori smile1
            show yoshinori2_camp_blush2 at left
            show yoshinori2 laugh1 at left
            voice audio.yoshinori_v_drunklaugh1b
            yo "HAHAHAA… HA!"

            hide yoshinori2_camp_blush2
            hide yoshinori2 laugh1
            with dissolve

            show hunter confused1 at right
            voice audio.hunter_v_doubt2
            hu "W-What… just happened…?"

            hide natsumi2_sleep
            hide natsumi2 thinking1
            show natsumi_sleep at center
            show natsumi compassion5 at center
            voice audio.natsumi_v_unsure1
            n "L-Let’s just pretend that we didn’t see any of that, Hunter…"

            show hunter talking1 at right
            voice audio.hunter_v_agree2a
            hu "R-Right…"
    show natsumi_sleep at p4_1
    show natsumi normal1 at p4_1
    show hunter_sleep at p4_2
    show hunter smile2 at p4_2
    with move

    show hiro_sleep at p4_3
    show hiro laugh1 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 normal1 at p4_4
    with dissolve

    voice audio.hiro_v_celebrate2
    hi "Hey, guys! We did it! We got the picture!"

    show natsumi amazed1 at p4_1
    voice audio.natsumi_v_impressed2
    n "Good job, Hiro and Yoichi!"

    show hunter sad1 at p4_2
    voice audio.hunter_v_confused1
    hu "What took you guys so long…? We almost got caught by Scoutmaster Yoshi, you know…"

    show hiro annoyed1 at p4_3
    voice audio.hiro_v_hmph1
    hi "We could’ve gotten it faster if it weren’t for Yoichi‘s butt being stuck in that window!"

    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_annoyed5a2
    yi "Would you stop making fun of my butt already?!"

    show hiro confused1 at p4_3
    voice audio.hiro_v_thinking1
    hi "Wait a sec, you guys said Scoutmaster Yoshi came by?! How did you not get in trouble?!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_conjunction4b2
    hu "W-Well, he was a little bit drunk, so Natsumi kinda tricked him to make him go away."

    show yoichi2 confused1 at p4_4
    voice audio.yoichi_v_confused1
    yi "Seriously? I would have never thought you’d lie straight to Sheriff’s face, Mr. Perfect!"

    show natsumi panic2 at p4_1
    voice audio.natsumi_v_panic2
    n "A-Ah, well… It’s like we talked about before. This is for Keitaro’s sake…"
    n "I’m sure Scoutmaster Yoshi will understand later when we prove to him that Keitaro is innocent. "

    show yoichi2 angry2 at p4_4
    voice audio.yoichi_v_apology6
    yi "Hmph. I guess you weren’t bluffing earlier. That was actually pretty hardcore of you, Mr. Perfect!"

    show hunter laugh1 at p4_2
    voice audio.hunter_v_laugh2
    hu "Hehe, I think Yoichi just complimented you, Natsumi."

    show yoichi2 angry1 at p4_4
    voice audio.yoichi_v_rage4
    yi "S-Shut it, Twinkerbell."

    show natsumi compassion1 at p4_1
    voice audio.natsumi_v_aww1
    n "Aww… I’m really thankful for you all for helping me here… I just know we can find something from this picture!"

    show hiro talking1 at p4_3
    voice audio.hiro_v_rush3
    hi "Then let’s check it out right now! The sooner we find out, the better!"

    show natsumi shy2 at p4_1
    voice audio.natsumi_v_compassion7a
    n "N-Not now, Hiro. We were lucky enough to get away with this, and we can’t risk Sir Goro catching us now!"

    show natsumi thinking1 at p4_1
    voice audio.natsumi_v_thinking2a
    n "It’s best that we wait 'til the morning. Then we can search the picture for clues!"

    hide hiro_sleep
    hide hiro talking1
    show hiro2_sleep at p4_3
    show hiro2 tired2 at p4_3
    voice audio.hiro_v_yawn1b
    hi "*yawn* Alright… It is late anyways, and it’s been a long day."

    show hunter talking1 at p4_2
    voice audio.hunter_v_agree4a1
    hu "Yeah… I’m exhausted. I guess it’s best we all sleep for now?"

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_agree5a
    n "Right! And remember, don’t mention any of this to Keitaro tomorrow! "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day19_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
