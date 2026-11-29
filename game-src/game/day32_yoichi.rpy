label day32_yoichi:
    $ day = timeline_day32
    $ day_num = "Day 32"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day_rain with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound thunder loop

    show keitaro_sleep at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show keitaro confused2 at center
    voice audio.keitaro_v_surprised6
    k "H-Huh…? I wonder where everyone is today…"
    k "Ehh…? I think it’s going to rain soon... It’s pretty dark outside."

    show keitaro_sleep at left2
    show keitaro confused2 at left2
    with move

    show natsumi_camp at right2
    show natsumi talking1 at right2
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Good morning, Keitaro!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_greeting2
    k "Hello, Natsumi! Are we having an activity today?"

    show natsumi talking3 at right2
    voice audio.natsumi_v_disagree3a
    n "Ah, not right now! I just have to take the laundry in before it starts raining!"

    show natsumi talking2 at right2
    n "It’s been thundering for a while outside, so this might be a heavy rain… Come to think of it, I should probably move the plants too."

    show keitaro talking1 at left2
    voice audio.keitaro_v_oh4
    k "Oh, I see. Do you know where everyone else is, though?"

    show natsumi thinking2 at right2
    voice audio.natsumi_v_thinking1
    n "Hmm… Let’s see… Hiro and Hunter are doing their usual thing. Yoichi is just running around the camp. I’m sure he’s being wild as always!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_isee1
    k "Ah, I’ll go get dressed and see what Yoichi’s up to then!"

    show natsumi talking2 at right2
    voice audio.natsumi_v_agree5a
    n "Alright! Don’t stay out too long! You might get caught in the rain!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_dontworry2
    k "Don’t worry. I won’t, Natsumi!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsite_rain with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy loop
    play bgsound2 thunder loop

    show keitaro_camp at p5_1
    show keitaro talking2 at p5_1
    show yoichi2_camp at p5_5
    show yoichi2 sad5 at p5_5
    voice audio.keitaro_v_oh3
    k "Oh! There he is! Yoichi! "

    show keitaro_camp at left2
    show keitaro talking2 at left2
    show yoichi2_camp at right2
    show yoichi2 sad5 at right2
    with move

    yi "..."

    show keitaro confused3 at left2
    voice audio.keitaro_v_whatsgoingon2
    k "What’s wrong? Y-You look upset…"

    hide yoichi2_camp
    hide yoichi2 sad5
    show yoichi_camp at right2
    show yoichi worry2 at right2
    voice audio.yoichi_v_yuki3e1
    yi "Yuki… I-I can’t find her anywhere…"

    show keitaro worry2 at left2
    voice audio.keitaro_v_question6
    k "W-What? Didn’t we tie her up at her doghouse last night? Is she not there?"

    show yoichi talking1 at right2
    voice audio.yoichi_v_agree9b
    yi "I checked there first, but it looked like she chewed through her leash..!"
    yi "She must have run away…"

    show keitaro confused2 at left2
    voice audio.keitaro_v_thinking5a
    k "Have you asked Scoutmaster Yoshi if he’s seen her yet? M-Maybe he just walked Yuki outside..?"

    show yoichi worry2 at right2
    voice audio.yoichi_v_keitaro13
    yi "N-No, Keitaro… I passed by him a while ago when I was looking for Yuki, and I didn’t tell him anything yet…"
    yi "I’m afraid the old man might go ballistic again if he found out Yuki was off her leash and out causing trouble…"

    voice audio.yoichi_v_soo1a
    yi "W-What should I do, Keitaro? This is the first time Yuki’s ever done something like this…!"

    show keitaro worry1 at left2
    voice audio.keitaro_v_well2
    k "I’m sure we can find her just like we did before! Have you at least tried tracking her scent?"

    show yoichi sad4 at right2
    voice audio.yoichi_v_sigh3
    yi "I can’t… This stupid weather is messing with my nose!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_idea1
    k "Let’s split up so we can find her faster..!"

    show yoichi sad2 at right2
    voice audio.yoichi_v_agree9d
    yi "Y-You’re right…!"

    show yoichi talking1 at right2
    yi "I’ll head into the woods! I have a feeling she might have run off there!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_sure1
    k "I’ll go search for her around the camp and ask the scoutmasters for help too…! I’ll catch up to you as soon as we find her!"

    show yoichi_camp at p5_5
    show yoichi talking1 at p5_5
    with move

    voice audio.yoichi_v_gratitude3b
    yi "Got it…! Thanks, Keitaro."

    hide yoichi_camp
    hide yoichi talking1
    with dissolve

    show keitaro worry2 at left2
    k "{i}(Yuki… Please be okay…!){/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_office_day with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show yoshinori_camp at p4_2
    show yoshinori normal1 at p4_2
    show aiden_camp at p4_3
    show aiden normal1 at p4_3
    show goro_camp at p4_4
    show goro normal1 at p4_4

    show keitaro_camp at p4_1
    show keitaro talking2 at p4_1
    with dissolve

    voice audio.keitaro_v_goro2
    k "S-Sir…!"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_keitaro2
    yo "Oh, Keitaro! What brings you here?"

    show keitaro worry1 at p4_1
    voice audio.keitaro_v_apology1
    k "I’m sorry to bother you, sir, but have you seen Yuki around?"

    show yoshinori confused3 at p4_2
    voice audio.yoshinori_v_confused4a
    yo "Yuki…? I haven’t actually… her breakfast is still an hour away. Why? Did something happen?"

    show keitaro worry3 at p4_1
    voice audio.keitaro_v_well2
    k "W-Well… It seems like Yuki’s run away again…"

    hide goro_camp
    hide goro normal1
    show goro2_camp at p4_4
    show goro2 surprised1 at p4_4
    voice audio.goro_v_confused3a
    g "The dog is missing? I thought she was on a leash. "

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_conjunction2c
    k "W-We made sure her leash was secure last night, sir! But it seems like she chewed through it…"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_thinking1
    yo "Does Yoichi know that she’s missing? "

    show keitaro worry1 at p4_1
    voice audio.keitaro_v_yessir1a
    k "Y-Yes, sir… He’s the one who told me, and he’s out there looking for her right now."

    show goro2 talking5 at p4_4
    voice audio.goro_v_expectation2
    g "Then I think it’s clear what needs to happen – Mr. Yukimura’s dog must be located as soon as possible."

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_compassion2a
    yo "You can leave that to me, sir! I’ll take Keitaro with me to help with the search!"

    show aiden talking2 at p4_3
    voice audio.aiden_v_yoshinori1
    a "Do you want me to come too, Yoshi?"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_disagree2
    yo "No, it’s alright, Aiden! Yuki can’t have gone too far. The two of us and Yoichi should be able to find her."

    show yoshinori angry2 at p4_2
    voice audio.yoshinori_v_rush2
    yo "Keitaro, let’s go!"

    show keitaro angry1 at p4_1
    voice audio.keitaro_v_yessir1a
    k "Y-Yes, sir!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_forest_gloom with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy
    play bgsound2 thunder

    play sound thunder1
    show yoshinori_camp at left2
    show yoshinori panic1 at left2
    show keitaro_camp at right2
    show keitaro panic1 at right2
    voice audio.yoshinori_v_sigh1
    yo "This is bad… It’s definitely going to rain soon. Are you sure Yoichi headed this way, Keitaro?" with flash

    show keitaro talking2 at right2
    voice audio.keitaro_v_yessir1c
    k "Y-Yes, sir…!"

    show yoshinori confused1 at left2
    voice audio.yoshinori_v_agree4a
    yo "That makes sense… We couldn’t find Yuki anywhere in the camp. It’s no wonder Yoichi would look for her here in the woods…"
    yo "I just hope they’re both alright…."

    play sound puppycry
    show keitaro panic1 at right2
    voice audio.keitaro_v_surprised9
    k "E-Eh…? What’s that sound?"

    show yoshinori surprised1 at left2
    voice audio.yoshinori_v_surprised1a
    yo "Those are…. puppies…!"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction2a
    yo "Yuki must have given birth already!"

    play sound thunder1
    show yoshinori surprised2 at left2
    show keitaro surprised3 at right2
    k "...!" with flash

    play bgsound drizzle loop
    show yoshinori surprised3 at left2
    voice audio.yoshinori_v_yoichi1
    yo "And there’s Yoichi over there…!"

    show yoshinori_camp at p5_1
    show yoshinori surprised3 at p5_1
    show keitaro_camp at p5_2
    show keitaro surprised3 at p5_2
    with move

    show yoichi2_camp at p5_5
    show yoichi2 sad3 at p5_5
    with dissolve
    yi "..."

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_yoichi1
    k "Yoichi! There you are…! Did you find Yu-"

    show yoshinori surprised1 at p5_1
    show keitaro surprised1 at p5_2
    k "...!"

    scene cg yoichi8_1 with dissolve
    play music winter_wolf_slow loop

    voice audio.keitaro_vsy12_line1
    k "Y-Yoichi…? W-What happened…?"

    voice audio.yoichi_vsy12_line1
    yi "*sobs*"

    voice audio.keitaro_vsy12_line2
    k "Y-Yuki…! Yoichi… D-Did she…?"

    voice audio.yoichi_vsy12_line2
    yi "Why…? Why did this have to happen…?"

    voice audio.yoichi_vsy12_line3
    yi "She was… she was doing just fine yesterday… We were having so much fun together…"

    voice audio.yoichi_vsy12_line4
    yi "H-How…? How did it turn out like this…?"
    k "…"

    voice audio.yoshinori_vsy12_line1
    yo "Yoichi…"

    voice audio.yoichi_vsy12_line5
    yi "I thought… you guys said she’d be alright… So, why…?"

    voice audio.yoichi_vsy12_line6
    yi "Why was she taken away from me…?"

    voice audio.yoshinori_vsy12_line2
    yo "Y-Yoichi… P-Please listen. Nobody wanted this to happen—"

    voice audio.yoichi_vsy12_line7
    yi "Enough… I don’t want to hear anymore…"

    voice audio.yoichi_vsy12_line8
    yi "Please… just… leave me alone…"

    voice audio.keitaro_vsy12_line3
    k "Yoichi, please don’t push us away… We’re here to help…"

    voice audio.yoshinori_vsy12_line3
    yo "And we can’t leave you like this… What about the puppies? They might get sick if we stay here any longer-"

    voice audio.yoichi_vsy12_line9
    yi "TAKE THEM AND LEAVE!!" with vpunch

    play sound thunder1
    scene bg_forest_rain with flash
    show yoshinori_camp at p5_1
    show yoshinori sad2 at p5_1
    show keitaro_camp at p5_2
    show keitaro sad2 at p5_2
    show yoichi2_camp at p5_5
    show yoichi2 sad3 at p5_5
    voice audio.yoichi_vsy12_line10
    yi "I’ll find a safe spot to bury Yuki… "

    voice audio.keitaro_vsy12_line4
    k "Yoichi…"

    show yoichi2 sad5 at p5_5
    voice audio.yoichi_vsy12_line11
    yi "Please… Don’t make this harder for me than it already is…"

    k "{i}(Yoichi’s entire world fell apart right before our eyes…){/i}"
    k "{i}(His eyes were dead. His voice was full of grief…){/i}"
    k "{i}(I’ve always known how Yuki meant the world to Yoichi… What would this do to him?){/i}"

    show yoshinori sad1 at p5_1
    voice audio.yoshinori_vsy12_line4
    yo "Keitaro, please take the puppies and bring them back to camp… Put them somewhere warm and safe."

    voice audio.keitaro_vsy12_line5
    show keitaro worry1 at p5_2
    k "B-But, sir…! What about Yoichi…?"

    show yoshinori serious1 at p5_1
    voice audio.yoshinori_vsy12_line5
    yo "You can leave him to me… Please follow my orders immediately."

    voice audio.keitaro_vsy12_line6
    show keitaro sad1 at p5_2
    k "Yes, sir…!"

    hide keitaro_camp
    hide keitaro sad1
    with dissolve

    show yoshinori_camp at left2
    show yoshinori sad1 at left2
    show yoichi2_camp at right2
    show yoichi2 sad5 at right2
    with move

    voice audio.yoichi_vsy12_line12
    yi "*crying*"

    voice audio.yoshinori_vsy12_line6
    yo "Yoichi…"

    hide yoichi2_camp
    hide yoichi2 sad5
    show yoichi_camp at right2
    show yoichi angry1 at right2
    voice audio.yoichi_vsy12_line13
    yi "Why are you still here?! I told you to leave me alone!"

    show yoshinori sad2 at left2
    voice audio.yoshinori_vsy12_line7
    yo "Yoichi… Please, calm down… I only want to help you…"

    play sound thunder2
    show yoichi angry5 at right2
    voice audio.yoichi_vsy12_line14
    yi "YOU! This is all your fault!!!" with flash

    voice audio.yoichi_vsy12_line15
    yi "You put poison in Yuki’s food, didn’t you?! Or maybe you took her to that fucking doctor to kill her!"

    show yoichi angry4 at right2
    voice audio.yoichi_vsy12_line16
    yi "I shouldn’t have trusted you with Yuki! Now she’s gone! "

    voice audio.yoichi_vsy12_line17
    yi "Yuki has always been strong! I know she wouldn’t die to something like this!"

    show yoshinori_camp at left3
    show yoshinori sad2 at left3
    with move

    voice audio.yoshinori_vsy12_line8
    yo "Yoichi… Please, listen to me…"

    show yoichi angry1 at right2
    voice audio.yoichi_vsy12_line18
    yi "Let go of me! You murderer!!!"

    play sound thunder1
    show cg_fade at truecenter
    show fx_yoichi9_1 at fx_pos with flash

    voice audio.yoshinori_vsy12_line9
    yo "Yoichi… I would never do that to you… "

    voice audio.yoshinori_vsy12_line10
    yo "You know I loved Yuki as much as you did…"

    voice audio.yoshinori_vsy12_line11
    yo "I can’t stand to see you suffering like this…"

    voice audio.yoshinori_vsy12_line12
    yo "Please, don’t hold back… I know you must be so devastated…"

    voice audio.yoshinori_vsy12_line13
    yo "You have every right to be hurt and angry…"

    show fx_yoichi9_2 at fx_pos with Dissolve(0.25)
    voice audio.yoichi_vsy12_line24
    yi "*cries*"

    voice audio.yoichi_vsy12_line20
    yi "THIS IS SO UNFAIR!!!"

    voice audio.yoichi_vsy12_line21
    yi "Please tell me this is just a fucking nightmare!!!"

    voice audio.yoshinori_vsy12_line14
    yo "Yoichi… I’m so sorry… If there was any way to change this, I would do it without hesitation…"

    voice audio.yoshinori_vsy12_line15
    yo "But we have to accept the truth… Yuki has left us for a better place now…"

    show fx_yoichi9_3 at fx_pos with Dissolve(0.25)
    voice audio.yoichi_vsy12_line22
    yi "I don’t understand…! Why did she have to leave me too?!"

    voice audio.yoichi_vsy12_line23
    yi "What did I do to deserve all of this? Haven’t I suffered enough already?!"

    voice audio.yoshinori_vsy12_line16
    yo "You’re right, Yoichi… You don’t deserve this… No one does…"

    voice audio.yoshinori_vsy12_line17
    yo "But please remember that you’ll never be alone… We’re all here for you. Always…"

    show fx_yoichi9_4 at fx_pos with Dissolve(0.25)
    voice audio.yoichi_vsy12_line24
    yi "*cries*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_rain with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy
    play bgsound2 drizzle

    play sound puppycry
    show keitaro_camp_wet at center
    show keitaro worry1 at center
    voice audio.keitaro_v_pant1b
    k "*huff* *huff* "
    k "Oh, no… Oh, no… What should I do…?!"

    show keitaro_camp_wet at left2
    show keitaro worry1 at left2
    with move

    show aiden_camp at right2
    show aiden talking2 at right2
    with dissolve

    voice audio.aiden_v_surprised4a
    a "Hey, Keitaro! What happened to-"

    show aiden surprised2 at right2
    voice audio.aiden_v_woah1
    a "W-Whoa! Are those Yuki’s puppies?!"

    show keitaro worry3 at left2
    voice audio.keitaro_v_aiden5
    k "S-Sir Aiden, please help! "

    show keitaro panic2 at left2
    voice audio.keitaro_v_yuki4
    k "Y-Yuki’s out there and I think she’s dead…! And Yoichi… and Scoutmaster Yoshi… All of these puppies… and… and…"

    hide aiden_camp
    hide aiden surprised2
    show aiden2_camp at right2
    show aiden2 talking4 at right2
    voice audio.aiden_v_wait1
    a "Whoa, whoa. Calm down, Keitaro!"
    a "Take a deep breath and tell me what exactly happened."

    show keitaro panic1 at left2
    voice audio.keitaro_v_well1
    k "Scoutmaster Yoshi and I were looking for Yoichi and Yuki in the forest… but when we got there, it was already too late…"

    show aiden2 worry1 at right2
    voice audio.aiden_v_worry3c
    a "Oh, no… She must’ve passed away after giving birth…."

    show keitaro worry3 at left2
    voice audio.keitaro_v_question4
    k "W-What should I do with these puppies, Sir Aiden? I… I don’t know what to d—"

    show aiden2_camp at center
    show aiden2 sad4 at center
    with move

    voice audio.aiden_v_compassion1a
    a "Don’t panic, Keitaro. Here, let me take care of those for you. "
    a "You go inside the cabin and change into something dry, alright? If you stay out here for too long, you’ll get a fever again."

    show keitaro worry1 at left2
    voice audio.keitaro_v_but2
    k "B-But what about the puppies…? "

    show aiden2 confident2 at center
    voice audio.aiden_v_compassion2b
    a "Don’t worry, Keitaro. I’ve got them. "

    show aiden2 talking2 at center
    voice audio.aiden_v_needtodo1
    a "You’re still in shock… Go and calm yourself down first. Got it?"

    show aiden2 grin1 at center
    voice audio.aiden_v_confident1
    a "I’ll make sure nothing bad happens to these puppies. I promise."

    show keitaro sigh1 at left2
    voice audio.keitaro_v_agree5c
    k "I understand, sir… "

    show keitaro sad5 at left2
    voice audio.keitaro_v_thinking4c
    k "But I should go and catch up with Yoichi at least…!"

    show aiden2 thinking3 at center
    voice audio.aiden_v_thinking1
    a "I told you, Keitaro… Relax. Is Yoshi with him?"

    show keitaro sad2 at left2
    voice audio.keitaro_v_agree4d
    k "Y-Yes…"

    show aiden2 smile1 at center
    voice audio.aiden_v_compassion2b
    a "Then there’s nothing to worry about. You can talk to Yoichi after he calms down, okay? "

    hide keitaro_camp_wet
    hide keitaro sad2
    show keitaro2_camp_wet at left2
    show keitaro2 sad1 at left2
    k "..."

    show aiden2 talking4 at center
    voice audio.aiden_v_keitaro2
    a "Everything’s gonna be alright, Keitaro… Just trust in Yoichi. I know he’s tough!"
    a "Now, please head to your cabin and get changed…"

    show keitaro2 sigh1 at left2
    voice audio.keitaro_v_agree5c
    k "A-Alright…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_day_rain with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop
    play bgsound drizzle

    show hunter_camp at p4_1
    show hunter surprised1 at p4_1
    show natsumi_camp at p4_2
    show natsumi surprised1 at p4_2
    show hiro_camp at p4_3
    show hiro surprised1 at p4_3
    show keitaro_camp_wet at p4_4
    show keitaro sad3 at p4_4
    voice audio.hiro_v_keitaro1
    hi "Keitaro?! W-What happened to you?! You’re soaked..!"

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_surprised1
    n "Let’s get you changed into something dry! You might catch a cold!"

    show hunter talking2 at p4_1
    voice audio.hunter_v_wait1
    hu "I-I’ll get some towels…!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    play sound clotheschanging
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day_rain with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu

    show hunter_camp at p4_1
    show hunter talking1 at p4_1
    show natsumi_camp at p4_2
    show natsumi worry1 at p4_2
    show hiro_camp at p4_3
    show hiro worry1 at p4_3
    show keitaro_camp at p4_4
    show keitaro sad3 at p4_4
    voice audio.hunter_v_thinking1
    hu "It’s a good thing your spare uniform is clean, Keitaro…"

    hide hiro_camp
    hide hiro worry1
    show hiro2_camp at p4_3
    show hiro2 worry1 at p4_3
    voice audio.hiro_v_worry4
    hi "What happened? Why were you out in the rain?!"

    hide keitaro_camp
    hide keitaro sad3
    show keitaro2_camp at p4_4
    show keitaro2 sad3 at p4_4
    voice audio.keitaro_v_sniff1b
    k "*sniff* "

    show hiro2 surprised1 at p4_3
    voice audio.hiro_v_compassion1a
    hi "W-Whoa, Keitaro… A-Are you crying?!"

    show hunter worry1 at p4_1
    voice audio.hunter_v_keitaro4
    hu "What’s wrong, Keitaro…? Please tell us…"

    show natsumi confused2 at p4_2
    voice audio.natsumi_v_worry4b
    n "D-Did something happen out there…?"

    show keitaro2 sad5 at p4_4
    voice audio.keitaro_v_thinking4b
    k "It’s… "

    show keitaro2 sad2 at p4_4

    k "Yuki… "

    show keitaro2 sad3 at p4_4
    voice audio.keitaro_v_mnn1b
    k "S-She died… giving birth to her puppies…"

    hide hiro2_camp
    hide hiro2 surprised1
    show hiro_camp at p4_3
    show hiro surprised3 at p4_3
    voice audio.hiro_v_panic3
    hi "W-What?!"

    show hunter worry1 at p4_1
    voice audio.hunter_v_panic1
    hu "Oh, no…"

    show keitaro2 worry1 at p4_4
    voice audio.keitaro_v_yoichi5
    k "Yoichi is devastated… I’m not sure how he’s handling it right now… I don’t know what I should do…"

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_conjunction8a
    n "Where is Yoichi now? Why isn’t he with you…?"

    show keitaro2 sad4 at p4_4
    voice audio.keitaro_v_thinking4a
    k "He’s with Scoutmaster Yoshi in the forest… "

    show hunter confused3 at p4_1
    voice audio.hunter_v_keitaro2
    hu "What about the puppies, Keitaro? Are they okay?"

    show keitaro2 worry1 at p4_4
    voice audio.keitaro_v_agree4d
    k "Y-Yes… They’re with Sir Aiden now… "

    show natsumi sad2 at p4_2
    voice audio.natsumi_v_sigh4
    n "H-How could this happen…? Yuki was completely fine yesterday… "

    hide hunter_camp
    hide hunter confused3
    show hunter2_camp at p4_1
    show hunter2 sad6 at p4_1
    voice audio.hunter_v_mnn1b2
    hu "She even played with us some the past few days…"

    show keitaro2 sad5 at p4_4
    voice audio.keitaro_v_conjunction2c
    k "I don’t understand what went wrong either… It was all so sudden…"

    show hiro talking3 at p4_3
    voice audio.hiro_v_conjunction2a
    hi "Well, dwelling on why it happened won’t change the fact that it was her time…"
    hi "And it’s not going to help Yoichi either…"

    hide natsumi_camp
    hide natsumi sad2
    show natsumi2_camp at p4_2
    show natsumi2 sad1 at p4_2
    show hunter2 sad2 at p4_1
    hide hiro_camp
    hide hiro talking3
    show hiro2_camp at p4_3
    show hiro2 sad1 at p4_3
    show keitaro2 sad3 at p4_4
    all "..."

    show hiro2 sad2 at p4_3
    voice audio.hiro_v_thinking3a
    hi "Look, guys… We all know how much Yuki meant to Yoichi…"
    hi "But times like this are when he needs us to be there for him… Especially you, Keitaro… You’re the one he trusts and relies on the most, after all…"

    show keitaro2 worry3 at p4_4
    voice audio.keitaro_v_but2
    k "But… I don’t know what to say to him… I was so shocked when I saw what happened… And Yoichi pushed me away too..."

    show hiro2 sad2 at p4_3
    voice audio.hiro_v_apology2
    hi "I’m really sorry this happened today, Keitaro… But right now, I bet Yoichi is feeling lonelier than he’s ever felt before…"
    hi "I… really hate to admit it, but… even if he annoys me, Yoichi has always been there for you and tried to do what’s best for you."

    $ shuffle_menu()
    $ working = False
    menu:
        hi "I… really hate to admit it, but… even if he annoys me, Yoichi has always been there for you and tried to do what’s best for you.{fast}"
        "I should give him some space.":
            $ working = True
            $ score_yoichi -= 2
            show keitaro2 worry1 at p4_4
            voice audio.keitaro_v_unsure1
            k "Maybe I… should give Yoichi some space for now…"

            show hiro2 worry1 at p4_3

            hi "If there’s anyone who can help Yoichi out of this, it’s you, Keitaro… "

            show hunter2 talking3 at p4_1
            voice audio.hunter_v_agree1b
            hu "That’s right… You should trust Yoichi enough to let you stay by his side, especially now that he needs you the most."

            show keitaro2 sad2 at p4_4
            voice audio.keitaro_v_thinking4a
            k "If only it were that simple… Yuki is…"

            show hiro2 sad2 at p4_3
            voice audio.hiro_v_keitaro11
            hi "You won’t know until you try, Keitaro. "

            show natsumi2 sad2 at p4_2

            n "Now that Yuki's gone, you're the only one he can rely on, after all..."

            hide keitaro2_camp
            hide keitaro2 sad2
            show keitaro_camp at p4_4
            show keitaro sad5 at p4_4

            k "Y-You guys are right… I’ll head over to Yoichi right now…!"
        "What if he pushes me away again?":
            $ working = True
            $ score_yoichi -=1
            show keitaro2 worry1 at p4_4
            voice audio.keitaro_v_thinking5a
            k "But Yoichi is in so much pain right now… What if he just pushes me away?"

            show hiro2 worry1 at p4_3
            voice audio.hiro_v_thinking3a
            hi "If there’s anyone who can help Yoichi out of this, it’s you, Keitaro… "

            show hunter2 talking3 at p4_1
            voice audio.hunter_v_agree1b
            hu "That’s right… You should trust Yoichi enough to let you stay by his side, especially now that he needs you the most."

            show keitaro2 sad2 at p4_4
            voice audio.keitaro_v_thinking4a
            k "If only it were that simple… Yuki is…"

            show hiro2 sad2 at p4_3
            voice audio.hiro_v_keitaro11
            hi "You won’t know until you try, Keitaro. "

            show natsumi2 sad2 at p4_2

            n "Now that Yuki's gone, you're the only one he can rely on, after all..."

            hide keitaro2_camp
            hide keitaro2 sad2
            show keitaro_camp at p4_4
            show keitaro sad5 at p4_4
            voice audio.keitaro_v_agree5a
            k "Y-You guys are right… I’ll head over to Yoichi right now…!"
        "I have to do the same for him.":
            $ working = True
            $ score_yoichi += 1
            hide keitaro2_camp
            hide keitaro2 worry3
            show keitaro_camp at p4_4
            show keitaro worry1 at p4_4
            voice audio.keitaro_v_thinking5a
            k "…And Yoichi only deserves the same from me."
            k "I may not know what exactly to say right now, but the best thing I can do is be there for him…!"

            hide hiro2_camp
            hide hiro2 sad2
            show hiro_camp at p4_3
            show hiro talking1 at p4_3
            voice audio.hiro_v_boastful3a
            hi "Now, that’s the Keitaro I know!"
            hi "Go and see him – you can’t keep him waiting!"

            hide hunter2_camp
            hide hunter2 sad2
            show hunter_camp at p4_1
            show hunter talking1 at p4_1
            voice audio.hunter_v_keitaro1
            hu "We’re counting on you, Keitaro…!"

            hide natsumi2_camp
            hide natsumi2 sad1
            show natsumi_camp at p4_2
            show natsumi talking1 at p4_2
            voice audio.natsumi_v_encourage1
            n "We know you can do it, Keitaro!"

            show keitaro compassion3 at p4_4
            voice audio.keitaro_v_gratitude1
            k "T-Thank you, guys…! I’ll really do my best! I’ll see you guys soon!"
        "I have to be by his side no matter what.":
            $ working = True
            $ score_yoichi += 2
            show keitaro2 talking2 at p4_4
            voice audio.keitaro_v_agree4d
            k "Y-You’re right, Hiro…"

            hide keitaro2_camp
            hide keitaro2 talking2
            show keitaro_camp at p4_4
            show keitaro angry1 at p4_4

            k "I can’t just sit here… I should be at Yoichi’s side no matter what! "

            hide hiro2_camp
            hide hiro2 sad2
            show hiro_camp at p4_3
            show hiro talking1 at p4_3
            voice audio.hiro_v_mykeitaro1
            hi "Now, that’s the Keitaro I know!"
            hi "Go and see him – you can’t keep him waiting!"

            hide hunter2_camp
            hide hunter2 sad2
            show hunter_camp at p4_1
            show hunter talking1 at p4_1
            voice audio.hunter_v_keitaro1
            hu "We’re counting on you, Keitaro…!"

            hide natsumi2_camp
            hide natsumi2 sad1
            show natsumi_camp at p4_2
            show natsumi talking1 at p4_2
            voice audio.natsumi_v_encourage1
            n "We know you can do it, Keitaro!"

            show keitaro compassion3 at p4_4
            voice audio.keitaro_v_gratitude1
            k "T-Thank you, guys…! I’ll really do my best! I’ll see you guys soon!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_rain with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy

    show keitaro_camp at p5_1
    show keitaro talking2 at p5_1
    show yoshinori_camp_wet at p5_5
    show yoshinori sad6 at p5_5
    voice audio.keitaro_v_yoshinori2
    k "S-Scoutmaster Yoshi!"

    show keitaro_camp at left2
    show keitaro talking2 at left2
    show yoshinori_camp_wet at right2
    show yoshinori sad6 at right2
    with move

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_thinking1
    k "W-Where’s Yoichi…? Why isn’t he with you…?"

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_conjunction8d
    yo "W-Well, we just finished burying Yuki… I did everything I could to calm him down… "
    yo "He asked me to leave him alone for now, but I believe he needs you to go and see him."

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at left2
    show keitaro worry3 at left2
    voice audio.keitaro_v_isee2
    k "I-I was just heading over to him, sir! Can you tell me where he went? "

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_conjunction8d
    yo "He’s at the pier… "

    voice audio.yoshinori_v_keitaro6
    yo "K-Keitaro, I know this may sound strange, but… since we all got caught in the rain earlier, maybe you could help convince Yoichi to change into some new clothes?"

    show yoshinori talking5 at right2
    voice audio.yoshinori_v_sigh1
    yo "I… I can’t really bear to see him in a state any worse than he’s in now."

    show keitaro worry1 at left2
    voice audio.keitaro_v_ofcourse1
    k "Of course, Scoutmaster Yoshi."

    show yoshinori talking6 at right2
    voice audio.yoshinori_v_gratitude2
    yo "I leave Yoichi in your hands, Keitaro. I hope you’ll be able to help him see that everything will be alright…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_yessir1a
    k "Yes, Scoutmaster Yoshi! I will!"

    $ persistent.gamebeat = True

    if score_yoichi <= 0:
        jump day32_yoichiwe
    if score_yoichi >= 1 and score_yoichi <= 49:
        jump day32_yoichibe
    if score_yoichi >= 50 and score_yoichi <= 89:
        jump day32_yoichige
    if score_yoichi >= 90:
        jump day32_yoichipe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
