label day33_natsumibe:
    $ day = timeline_day33
    $ day_num = "Day 33"
    $ time = timeline_timeday
    $ location = location_campsite
    scene bg_campsite_morning with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy loop

    show natsumi2_camp at left2
    show natsumi2 sad2 at left2
    with moveinleft

    show naoto_casual at right2
    show naoto surprised1 at right2
    with dissolve

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at left2
    show natsumi surprised2 at left2

    n "N-Naoto…!"
    n "I was just on my way to your room...! W-Why are you out here…?"

    hide natsumi_camp
    hide natsumi surprised2
    show natsumi2_camp at left2
    show natsumi2 surprised1 at left2
    voice audio.natsumi_v_surprised5a
    n "A-And… those bags... Don’t tell me you’re-"

    show naoto awkward3 at right2
    voice audio.naoto_v_thinking1b
    na "I’m leaving, Natsumi."

    show natsumi2 panic1 at left2
    voice audio.natsumi_v_question3a
    n "W-What…?"

    show naoto talking2 at right2
    voice audio.naoto_v_conjunction1c
    na "I already talked to the scoutmasters yesterday. I’m withdrawing from the job they offered me here in camp."

    show natsumi2 sad2 at left2
    voice audio.natsumi_v_confused2a
    n "Why would you do that…?"

    show naoto sad4 at right2
    voice audio.naoto_v_thinking1b
    na "I think it’s for the best, Natsumi. I don’t want to damage my relationship with you any more than I already have."

    show natsumi2 sad2 at left2
    voice audio.natsumi_v_wait3
    n "W-Wait, Naoto...! Let’s-"

    show naoto compassion2 at right2
    voice audio.naoto_v_compassion2c
    na "We can always talk again and sort things out back at home. But for now, please try to enjoy this last day at camp with everyone."

    show natsumi2 sad1 at left2
    n "..."

    show naoto talking2 at right2
    voice audio.naoto_v_agree1d
    na "Alright. I’ll be on my way now. I’ll see you after the camp term, alright?"

    hide naoto_casual
    hide naoto talking2
    with dissolve

    show natsumi2 sad3 at left2
    n "..."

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
    play bgsound birds loop
    play music fireside loop

    show hiro2_sleep at p4_1
    show hiro2 normal2 at p4_1
    show hunter2_sleep at p4_2
    show hunter2 normal1 at p4_2
    show keitaro2_sleep at p4_3
    show keitaro2 talking2 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 normal1 at p4_4
    voice audio.keitaro_v_oh4
    k "O-Oh… You guys are already awake?"

    show hiro2 worry1 at p4_1
    voice audio.hiro_v_agree4d
    hi "Ah, yeah… We were really worried about Natsumi, Keitaro."

    show keitaro2 worry1 at p4_3
    voice audio.keitaro_v_surprised6
    k "H-Huh? What happened?"

    show hunter2 talking2 at p4_2
    voice audio.hunter_v_unsure2
    hu "I don’t know, but he got up earlier than usual and walked out of the cabin…"

    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "Tch… He hasn’t even said a word since he got back here last night. "

    show hiro2 confused1 at p4_1
    voice audio.hiro_v_thinking1
    hi "And he’s still trying to avoid us this morning…"

    show keitaro2 sad1 at p4_3
    voice audio.keitaro_v_thinking5a
    k "He’s… still not okay, huh?"

    show hiro2 sad2 at p4_1
    voice audio.hiro_v_sad2
    hi "Aww, this really sucks… Are we really gonna end our camping days here like this?"

    show hunter2 worry1 at p4_2
    voice audio.hunter_v_scared4
    hu "Isn’t there anything we can do…?"

    show keitaro2 worry1 at p4_3
    voice audio.keitaro_v_unsure1
    k "Should we all go talk to him together? Maybe he’s a lot calmer now."

    show yoichi2 confused2 at p4_4
    voice audio.yoichi_v_disagree4
    yi "I don’t think so. He’s probably scared to see us after we heard all that stuff yesterday."

    show hunter2 thinking1 at p4_2
    voice audio.hunter_v_thinking1
    hu "Then maybe we shouldn’t ‘all’ go to talk to him… Out of all of us, he trusts Keitaro the most."

    show hiro2 confused2 at p4_1
    voice audio.hiro_v_sooo3
    hi "So, you think Keitaro should give it one more shot?"

    show keitaro2 sad2 at p4_3
    voice audio.keitaro_v_thinking4b
    k "I’m not sure what else I could say, but I can try…"

    show hiro2_sleep at p5_2
    show hiro2 normal2 at p5_2
    show hunter2_sleep at p5_3
    show hunter2 normal1 at p5_3
    show keitaro2_sleep at p5_4
    show keitaro2 normal2 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 normal1 at p5_5
    with move

    show yoshinori_camp at p5_1
    show yoshinori talking2 at p5_1
    with dissolve

    voice audio.yoshinori_v_goodmorning1a
    yo "Wake up, scouts! It’s time for-"

    show yoshinori amazed1 at p5_1
    voice audio.yoshinori_v_surprised1b
    yo "Whoa! You’re all up already!"

    hide hiro2_sleep
    hide hiro2 normal2
    show hiro_sleep at p5_2
    show hiro surprised1 at p5_2
    voice audio.hiro_v_yoshinori1
    hi "O-Oh! Good morning, Scoutmaster Yoshi! Are we going to have an activity today?"

    show yoshinori talking3 at p5_1
    voice audio.yoshinori_v_conjunction8c
    yo "W-Well, not exactly an activity. More like a farewell party for everyone since this is our last day."

    show hiro talking2 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Oh! That doesn’t sound too bad."

    hide hunter2_sleep
    hide hunter2 normal1
    show hunter_sleep at p5_3
    show hunter talking2 at p5_3
    voice audio.hunter_v_compliment1d
    hu "I guess it’ll be nice to spend time with everyone before we leave."

    hide yoichi2_sleep
    hide yoichi2 normal1
    show yoichi_sleep at p5_5
    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "As long as there are some games, count me in!"

    show yoshinori talking1 at p5_1
    voice audio.yoshinori_v_rush3
    yo "Then please get dressed! Everyone else is already gathered at the mess hall!"

    voice audio.yoshinori_v_goodbye3a
    yo "I’ll see you boys there!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show hiro_sleep at p4_1
    show hiro talking2 at p4_1
    show hunter_sleep at p4_2
    show hunter normal1 at p4_2
    show keitaro2_sleep at p4_3
    show keitaro2 normal2 at p4_3
    show yoichi_sleep at p4_4
    show yoichi normal1 at p4_4
    with move

    voice audio.hiro_v_confused1
    hi "Did you guys hear that? Everyone’s at the mess hall! "

    show hunter smile1 at p4_2
    voice audio.hunter_v_agree4b2
    hu "Oh yeah…! That means Natsumi must be there too!"

    show yoichi talking1 at p4_4
    voice audio.yoichi_v_impatient1
    yi "Then what are we waitin’ for? Let’s go there now!"

    hide keitaro2_sleep
    hide keitaro2 normal2
    show keitaro_sleep at p4_3
    show keitaro talking2 at p4_3
    voice audio.keitaro_v_agree5e
    k "Alright!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_party3_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound messhall loop
    play music summer_beetle loop
    play bgsound messhall loop

    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    show goro_camp at p4_2
    show goro normal2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show aiden2_camp at p4_4
    show aiden2 normal1 at p4_4

    voice audio.yoshinori_v_goodmorning1c2
    yo "Good morning, everyone!"
    yo "As you all know, today is the last day of the summer camp! That also means that we don't really know if we'll see each other again next year."

    show yoshinori talking3 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "We have never really held any farewell events like this in the past, but things have changed now."
    yo "We scoutmasters wanted to say something to all of you, our precious scouts."

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_goro1
    yo "Sir, if you will?"

    show goro talking7 at p4_2
    voice audio.goro_v_agree3a
    g "Right! Ehem…"

    show goro talking8 at p4_2
    voice audio.goro_v_conjunction4a
    g "This year has been one of the most special terms for us!"

    show goro talking1 at p4_2

    g "I honestly expected this year’s batch to be the last as I was certain that Camp Buddy would be closing down for good."
    g "But you all proved me wrong."

    show goro talking2 at p4_2
    voice audio.goro_v_gratitude4
    g "We have been through ups and downs, and I wanted to thank all of you for believing that this place is worth fighting for!"

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_2
    show goro2 talking3 at p4_2
    voice audio.goro_v_amazed1c
    g "Everyone’s resolve and cooperation are what made things turn around for the better!"

    show goro2 laugh1 at p4_2
    voice audio.goro_v_laugh1
    g "So as a means of showing our gratitude, we’ve prepared a final activity for all of you!"

    show goro2 talking8 at p4_2
    voice audio.goro_v_yuri1
    g "Yuri, dear?"

    show yuri laugh1 at p4_1
    voice audio.yuri_v_agree1b
    yu "Ah, yes! Scouts, I’m pleased to announce we will be having a little farewell party! Just like the one we had to welcome you all here!"

    show aiden2 talking1 at p4_4
    voice audio.aiden_v_atyourservice1
    a "The food has already been prepared, and we made sure to include all your favorite meals for you to enjoy on this last day!"

    show yuri laugh1 at p4_1
    voice audio.yuri_v_giggle2
    yu "We hope that this little event will mean as much to everyone as it means to us, your scoutmasters!"

    show yoshinori talking1 at p4_3
    voice audio.Yoshinori_v_conjunction1a
    yo "It's unfortunate to know we'll all be parting ways tomorrow with no guarantee that we'll see each other again..."

    voice audio.yoshinori_v_whatmatters1
    yo "But what truly matters most is that we create the greatest memories we can possibly make here and now!"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p4_3
    show yoshinori2 excited1 at p4_3
    voice audio.yoshinori_v_campers1a
    yo "So, campers! Please enjoy your final day here at Camp Buddy!"

    hide yuri_camp
    hide yuri talking2
    hide goro2_camp
    hide goro2 talking8
    hide yoshinori2_camp
    hide yoshinori2 exicted1
    hide aiden2_camp
    hide aiden2 talking1
    with dissolve

    show lee_camp at p9_1
    show lee normal1 at p9_1
    show taiga3_camp at p9_2
    show taiga laugh2 at p9_2
    show eduard_camp at p9_3
    show eduard normal1 at p9_3
    show yoichi2_camp at p9_4
    show yoichi2 normal1 at p9_4
    show hiro_camp at p9_5
    show hiro normal2 at p9_5
    show hunter_camp at p9_6
    show hunter normal1 at p9_6
    show keitaro2_camp at p9_7
    show keitaro2 normal2 at p9_7
    show seto_camp at p9_8
    show seto normal1 at p9_8
    show felix_camp at p9_9
    show felix normal1 at p9_9
    with dissolve

    voice audio.taiga2_v_laugh1a
    t "Haha! Pretty cool they prepared something like this for us on our last day, huh? "

    show eduard talking3 at p9_3
    voice audio.eduard_v_conjunction1c
    e "I was hoping they had something fancier for us, though~ Like a stage play! That would be soooooo lovely~"

    show lee thinking2 at p9_1
    voice audio.lee_v_thinking2a
    l "I prefer engaging in something more educational like a science fair or a research symposium!"

    show felix talking2 at p9_9
    voice audio.felix_v_oh3
    f "Ah… It sure is nice to be gathered like this with everyone."

    show taiga thinking1 at p9_2
    voice audio.taiga2_v_thinking1a
    t "Hmm… Hold on, isn’t someone missing?"

    show seto talking2 at p9_8
    voice audio.seto_v_agree3c
    s "Oh, yeah! Where’s Natsumi?"

    show keitaro2 confused2 at p9_7
    voice audio.keitaro_v_thinking1
    k "Y-Yeah… Have you guys seen him? We thought he’d be here at the party with everyone else."

    show lee thinking1 at p9_1
    voice audio.lee_v_thinking2a
    l "I don’t think we encountered him at all this morning."

    show felix sigh1 at p9_9
    voice audio.felix_v_sigh3
    f "I-Is everything alright…? He’s not sick or anything, right?"

    show eduard talking3 at p9_3
    voice audio.eduard_v_agree2c
    e "And I haven’t seen his hunky big brother too! Ahh… Where’s a Prince Charming when I need one?"

    show taiga thinking3 at p9_2
    voice audio.taiga2_v_conjunction3a
    t "Well, I’m sure those two are just around helping with the party hosting or something!"

    show taiga talking3 at p9_2
    voice audio.taiga2_v_rush1a
    t "Let’s go and start eatin’!"

    hide taiga3_camp
    hide taiga talking3
    with dissolve

    show lee talking3 at p9_1
    voice audio.lee_v_taiga1
    l "W-Wait for us, Taiga!"

    hide lee_camp
    hide lee talking3
    hide eduard_camp
    hide eduard talking3
    with dissolve

    show seto talking3 at p9_8
    voice audio.seto_v_goodbye2a
    s "I’ll see ya guys later~! Come on, Felix! Let’s get some food before it runs out!"

    hide seto_camp
    hide seto talking3
    hide felix_camp
    hide felix sigh1
    with dissolve

    show yoichi2_camp at p4_1
    show yoichi2 normal1 at p4_1
    show hiro_camp at p4_2
    show hiro normal2 at p4_2
    show hunter_camp at p4_3
    show hunter normal1 at p4_3
    show keitaro2_camp at p4_4
    show keitaro2 worry1 at p4_4
    with move

    voice audio.keitaro_v_guys1c
    k "Guys… I’m really worried about Natsumi…"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p4_3
    show hunter2 sad2 at p4_3
    voice audio.hunter_v_agree4a1
    hu "Yeah, Keitaro… Should we go and look for him?"

    hide hiro_camp
    hide hiro normal2
    show hiro2_camp at p4_2
    show hiro2 sigh2 at p4_2
    voice audio.hiro_v_sigh1
    hi "It’s really weird that Naoto isn’t around either. "

    show yoichi2 angry1 at p4_1
    voice audio.yoichi_v_conjunction1a2
    yi "Hate to say it, but my gut is telling me something else happened with those two."

    show keitaro2 worry2 at p4_4
    voice audio.keitaro_v_unsure2
    k "I’ll try asking Scoutmaster Yoshi first. Maybe he knows something."

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_agree3d3
    hu "Alright, Keitaro. We’ll be right here."

    hide keitaro2_camp
    hide keitaro2 worry2
    with moveoutright

    hide yoichi2_camp
    hide yoichi2 angry1
    hide hiro2_camp
    hide hiro2 sigh2
    hide hunter2_camp
    hide hunter2 talking2
    with dissolve

    show yoshinori_camp at left2
    show yoshinori thinking1 at left2
    with dissolve

    show keitaro_camp at right2
    show keitaro surprised2 at right2
    with moveinright

    voice audio.keitaro_v_yoshinori2
    k "Scoutmaster Yoshi…!"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_keitaro1
    yo "Oh, Keitaro! What’s up?"

    hide keitaro_camp
    hide keitaro surprised2
    show keitaro2_camp at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking1
    k "H-Have you seen Natsumi? I didn’t see him or Naoto at all here at the party…"

    show yoshinori thinking1 at left2
    voice audio.yoshinori_v_thinking1
    yo "Ah… About that…"
    yo "Natsumi’s by the docks, getting some fresh air. I believe he’s still upset over yesterday’s events…"

    show keitaro2 confused2 at right2
    voice audio.keitaro_v_surprised6
    k "H-How did you know about that, sir…?"

    show yoshinori talking4 at left2
    voice audio.yoshinori_v_conjunction8c
    yo "Well… Naoto talked to me yesterday about him getting into an argument with Natsumi over him becoming a scoutmaster."
    yo "He has decided to turn down the scoutmaster position we gave him and left the camp this morning."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_worry2b
    k "Oh no…"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction4a
    yo "I know this news is upsetting… And I’m really disappointed that I didn’t foresee something like this would happen. Especially over this particular matter. "
    yo "I tried talking to Natsumi about it this morning and invited him to join us for this party, but he asked me to allow him to skip this event."

    show yoshinori thinking1 at left2
    voice audio.yoshinori_v_thinking1
    yo "I didn’t want to force him, so I let him take his time…"

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_yoshinori4
    k "I-I need to talk with him, Scoutmaster Yoshi…!"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_agree1a
    yo "If you think that would be best, then please do, Keitaro."

    show keitaro2 worry2 at right2
    voice audio.keitaro_v_yessir1c
    k "Please excuse me…!"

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
    play music sweet_sorrow loop

    show natsumi2_camp at right
    show natsumi2 sad1 at right

    show keitaro_camp at left
    show keitaro surprised1 at left
    voice audio.keitaro_v_natsumi5
    k "Natsumi! There you are! I… I’ve been looking everywhere for you…"
    n "..."

    show natsumi2_camp at right2
    show natsumi2 sad1 at right2
    show keitaro_camp at left2
    show keitaro surprised1 at left2
    with move

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at left2
    show keitaro2 sad2 at left2
    voice audio.keitaro_v_apology2
    k "I heard about your brother. I’m so sorry things turned out that way."

    show natsumi2 sigh1 at right2
    voice audio.natsumi_v_sigh2
    n "You must think it’s my fault too, huh…?"

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_question4
    k "W-What?"

    show natsumi2 sad5 at right2
    voice audio.natsumi_v_annoyed3c
    n "I already know, Keitaro. I shouldn’t have planned on being a scoutmaster in the first place…"
    n "It’s only because of my stupid insecurity that I went as far as pushing my brother away…"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_natsumi4
    k "P-Please don’t beat yourself up like this, Natsumi…"
    k "This is our last day in camp and everyone’s having a party back there…"

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_rush2
    k "Let’s make this day count! Join in and have fun with us!"

    hide natsumi2_camp
    hide natsumi2 sad5
    show natsumi_camp at right2
    show natsumi shy3 at right2
    voice audio.natsumi_v_keitaro5
    n "I can’t just go back there pretending like nothing happened!"
    n "I don’t even have the guts to show my face to our friends anymore, Keitaro! Especially after they heard the things I said!"

    show natsumi sigh1 at right2
    voice audio.natsumi_v_i1
    n "I can barely even talk to you about all of this right now… "

    show keitaro2 sad1 at left2
    voice audio.keitaro_v_but1
    k "But we understand, Natsumi! We won’t change the way we see you because of that…!"

    show natsumi worry3 at right2
    voice audio.natsumi_v_denial3b
    n "It may not have changed anything for you guys… but it’s different for me, Keitaro!"
    n "I feel disgusted at myself for being so selfish all this time!"

    hide natsumi_camp
    hide natsumi worry3
    show natsumi2_camp at right2
    show natsumi2 tired1 at right2
    voice audio.natsumi_v_disgust1a
    n "And to know I only found out about this now, just shows how horrible I’ve really been…"

    show keitaro2 worry2 at left2
    k "..."

    show natsumi2 sigh1 at right2
    voice audio.natsumi_v_sigh3
    n "It really makes sense why Scoutmaster Yoshi didn’t think I deserved to be a scoutmaster now…"

    show natsumi2 sad2 at right2
    voice audio.natsumi_v_conjunction7
    n "All I wanted was attention, and I used everyone around me to feel better about myself. That’s the truth."

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_natsumi4
    k "Natsumi…"

    show natsumi2 sad2 at right2
    voice audio.natsumi_v_apology2
    n "I’m sorry our last day together here at camp had to be like this, Keitaro…."

    show natsumi2 sad6 at right2
    voice audio.natsumi_v_i2
    n "There’s just so much I need to learn… I really want to change, but I know I can’t do that overnight…"
    n "I have to reflect on everything I’ve done and make sure that I face everyone only when I finally know how I can make things right…"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_apology2
    k "I’m sorry too, Natsumi… Please know that I’ll always be here for you no matter what…"

    show natsumi2 sad4 at right2
    voice audio.natsumi_v_keitaro5
    n "Thank you, Keitaro…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}And I sat there with Natsumi, waiting for him to calm himself down completely.{/i}"
    k "{i}I made sure I brought him back to the farewell party with me, and we were able to spend the rest of the day together with everyone.{/i}"
    k "{i}Seeing Natsumi’s bittersweet smile as he tried his best to enjoy the last day of camp really broke my heart.{/i}"
    k "{i}Maybe things were meant to be like this… Maybe there really was nothing I could do to truly help him in the end…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ after_credits = "day50_natsumibe"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
