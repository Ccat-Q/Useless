label day34_taigage:
    $ day = timeline_day34
    $ location = location_cabin
    $ time = timeline_timeday
    scene bg_cabin_taiga_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 tired2 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show keitaro2_sleep at left2
    show keitaro2 tired2 at left2
    with move

    show taiga3_sleep at right2
    show taiga compassion3 at right2
    with dissolve

    voice audio.taiga2_v_greeting1c
    t "Hey there, sleepy-head."

    hide keitaro2_sleep
    hide keitaro2 tired2
    show keitaro_sleep at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_taiga1
    k "Oh, Taiga! You’re awake."

    show taiga confused1 at right2
    voice audio.taiga2_v_confused1a
    t "Why are you always so surprised when I wake up first? You've slept in every day of camp, so this isn't news to you."

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at left2
    show keitaro2 sigh2 at left2
    voice audio.keitaro_v_agree4d
    k "*sigh* You’re right… I wish I’d always woken up earlier though. "
    k "I can’t believe how much stuff I’ve been missing out on because of my habit…"

    show taiga talking3 at right2
    voice audio.taiga2_v_disagree1c
    t "Nah. Nothing much happens this early, anyway."

    show keitaro2_sleep at center
    show keitaro2 talking1 at center
    with move

    hide keitaro2_sleep
    hide keitaro2 talking1
    show keitaro_sleep at center
    show keitaro talking1 at center
    voice audio.keitaro_v_conjunction1c
    k "Anyway, it looks like you’re busy. What are you up to over here?"

    show taiga talking2 at right2
    voice audio.taiga2_v_surprised1c
    t "Oh, I was just rereading my journal."
    t "Seeing myself then and now, really makes feel like I’ve come a long way."

    show taiga relief2 at right2
    voice audio.taiga2_v_relief2a
    t "It feels good to be able to look back without feeling this sense of dread in me."
    t "You were right all along… I should’ve put more trust in everyone from the start."

    show keitaro talking2 at center
    voice audio.keitaro_v_well1
    k "Well… You were in a dark place back then… What’s important is what happens next!"

    show taiga talking3 at right2
    voice audio.taiga2_v_boastful1c
    t "Heh, you just want me to keep writing so you’ve got more to snoop on."

    show keitaro panic2 at center
    voice audio.keitaro_v_aah2
    k "Ack! T-Taiga… "

    show taiga laugh1 at right2
    voice audio.taiga2_v_laugh1b
    t "Hahaha! I’m just kidding. "
    t "Though don’t expect me to forget about it anytime soon! Teasing you is part of your punishment!"

    show keitaro sigh1 at center
    voice audio.keitaro_v_sigh1
    k "I guess I saw this coming…"
    k "I still feel really guilty about it… even though you forgave me already…"

    show keitaro talking2 at center
    voice audio.keitaro_v_conjunction2c
    k "It would make me feel better if I could do something to make up for it at least…"
    k "Maybe we’d be even if I let you read my journal?"

    hide taiga3_sleep
    hide taiga laugh1
    show taiga2_sleep at right2
    show taiga2 annoyed4 at right2
    voice audio.taiga2_v_keitaro6a
    t "Oh, come on, that’s stupid. I don’t wanna read your journal."
    t "You probably just whined about how much of a bully I was or said a bunch of cheesy shit about me being nice."

    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh6
    k "H-Haha… I guess you do know me pretty well…"

    hide taiga2_sleep
    hide taiga2 annoyed4
    show taiga3_sleep at right2
    show taiga talking3 at right2
    voice audio.taiga2_v_conjunction2a
    t "Anyway, why don’t we get dressed and see what’s going on? Don’t want to spend the last day here just talking about cheesy shit with you."

    show keitaro talking1 at center
    voice audio.keitaro_v_agree5a
    k "Hahaha, alright."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_campsiteday with fade
    play music camping_time loop
    play bgsound birds loop

    show keitaro2_camp_camera at left2
    show keitaro2 thinking1 at left2
    show taiga3_camp at right2
    show taiga normal3 at right2
    voice audio.keitaro_v_thinking5a
    k "I wonder what everyone’s up to…"

    show taiga talking2 at right2
    voice audio.taiga2_v_conjunction3b
    t "Well, it’s our last day at camp. Maybe the scoutmasters planned something for us."

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at left2
    show keitaro sigh2 at left2
    voice audio.keitaro_v_relief5c
    k "Wah… I can’t believe it’s almost over… Time flew by so fast…"

    show taiga talking3 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah… it feels like yesterday I was calling you a dweeb."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh6
    k "Hahaha!"

    show taiga talking1 at right2
    voice audio.taiga2_v_hey1l
    t "Hey, it looks like everyone’s gathered over there."

    show keitaro talking2 at left2
    voice audio.keitaro_v_rush2
    k "Oh, let’s check it out!"

    show keitaro_camp_camera at p12_11
    show keitaro talking1 at p12_11
    show taiga3_camp at p12_12
    show taiga normal3 at p12_12
    with move

    show yoichi_camp at p12_1
    show yoichi normal2 at p12_1
    show hiro_camp at p12_2
    show hiro smile1 at p12_2
    show hunter_camp_cap at p12_3
    show hunter smile1 at p12_3
    show natsumi_camp at p12_4
    show natsumi smile1 at p12_4
    show eduard_camp at p12_5
    show eduard normal1 at p12_5
    show lee_camp at p12_6
    show lee normal1 at p12_6
    show seto_camp at p12_7
    show seto_headphone1 at p12_7
    show seto normal1 at p12_7
    show felix_camp at p12_8
    show felix normal1 at p12_8
    with dissolve

    voice audio.keitaro_v_greeting2
    k "Hey, guys!"

    show hiro talking1 at p12_2
    voice audio.hiro_v_keitaro6
    hi "Oh, over here, Keitaro!"

    show yoichi_camp at p10_1a
    show yoichi normal2 at p10_1a
    show hiro_camp at p10_2a
    show hiro normal1 at p10_2a
    show hunter_camp_cap at p10_3a
    show hunter smile1 at p10_3a
    show natsumi_camp at p10_4a
    show natsumi talking1 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro normal1 at p10_5a
    show taiga3_camp at p10_6a
    show taiga normal3 at p10_6a
    show eduard_camp at p10_7a
    show eduard normal1 at p10_7a
    show lee_camp at p10_8a
    show lee normal1 at p10_8a
    show seto_camp at p10_9a
    show seto_headphone1 at p10_9a
    show seto normal1 at p10_9a
    show felix_camp at p10_10a
    show felix normal1 at p10_10a
    with move

    voice audio.natsumi_v_greeting3b
    n "Good morning, Keitaro and Taiga! "

    show hiro excited1 at p10_2a
    voice audio.hiro_v_excited1
    hi "Are you two excited for the activity?"

    show taiga confused2 at p10_6a
    voice audio.taiga2_v_thinking2b
    t "You guys know what we’re doing today?"

    show hunter talking2 at p10_3a
    voice audio.hunter_v_unsure4
    hu "Not exactly, but we heard from the scoutmasters that we’re doing something away from the camp today."

    show keitaro confused3 at p10_5a
    voice audio.keitaro_v_oh4
    k "Oh… kinda like a camping trip? "

    show lee talking3 at p10_8a
    voice audio.lee_v_disagree4a1
    l "These facts do not add up – typically, the scoutmasters would provide prior warning of their intent to have us leave camp."

    show natsumi talking3 at p10_4a
    voice audio.natsumi_v_unsure1
    n "All I know is Scoutmaster Yoshi asked me to gather everyone here at the campgrounds for an activity announcement."

    show felix thinking1 at p10_10a
    voice audio.felix_v_thinking2a
    f "Does Camp Buddy have some kind of tradition at every end of the term?"

    show natsumi thinking1 at p10_4a
    voice audio.natsumi_v_thinking3b
    n "Hmm… Not that I know of… "

    show yoichi playful3 at p10_1a
    voice audio.yoichi_v_hah2
    yi "Hah! The only tradition this place has at the end of the term is losing more campers!"

    show hiro angry3 at p10_2a
    voice audio.hiro_v_ugh2
    hi "Do you really have to ruin every conversation, Wolfboy?"

    show eduard talking2 at p10_7a
    voice audio.eduard_v_conjunction3a
    e "I’m actually quaking right now! They might bring us somewhere fancy like a theater or an opera house! That would be soooooo lovely~"

    show lee thinking2 at p10_8a
    voice audio.lee_v_conjunction2b
    l "I prefer going to someplace educational like a science emporium or a planetarium!"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p10_1a
    show yoichi2 annoyed4 at p10_1a
    voice audio.yoichi_v_omg2
    yi "Oh god, please no. Both of those ideas will literally kill me."

    show seto talking3 at p10_9a
    voice audio.seto_v_agree4d
    s "I bet we’re going somewhere cool like a gaming convention!"

    show felix talking3 at p10_10a
    voice audio.felix_v_idea2
    f "It’d be nice if we can have a stay-cation in a five-star hotel. I know a good place."

    show natsumi thinking2 at p10_4a
    voice audio.natsumi_v_disagree3a
    n "I don’t think the scoutmasters would do anything that involves too much work since this is our last day."

    show keitaro thinking2 at p10_5a
    voice audio.keitaro_v_thinking5a
    k "I guess we’ll just wait for them to tell us about it."

    show eduard talking1 at p10_7a
    voice audio.eduard_v_conjunction2c
    e "By the way, can we kiki about how we’re totally squad goals now~? "

    show lee talking1 at p10_8a
    voice audio.lee_v_agree1a
    l "Indeed, I too must admit that I never predicted my circle of friends would be this extended and diverse."

    show hunter compassion2 at p10_3a
    voice audio.hunter_v_conjunction4b1
    hu "I remember my first day here… I was so sure that I wouldn’t be friends with someone like Yoichi or Taiga, but here we are now."

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at p10_1a
    show yoichi angry1 at p10_1a
    voice audio.yoichi_v_hey2
    yi "Hey! Don’t compare me to Dynamite! I wasn’t a total asshole like him!"

    hide taiga3_camp
    hide taiga thinking1
    show taiga2_camp at p10_6a
    show taiga2 shy3 at p10_6a
    voice audio.taiga2_v_agree3e
    t "You aren’t wrong about that... Just thinking about how I was the first half of the term makes me cringe…"

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Taiga, what matters now is how much you’ve changed!"

    show hiro talking2 at p10_2a
    voice audio.hiro_v_agree4c
    hi "Yeah, Keitaro’s right! "

    show taiga2 shy4 at p10_6a
    voice audio.taiga2_v_guys2a
    t "Don’t get me wrong… I’m still embarrassed about everything bad I’ve done… "

    show natsumi talking1 at p10_4a
    voice audio.natsumi_v_compassion6b
    n "Like we told you before, Taiga - that’s all in the past!"

    hide taiga2_camp
    hide taiga2 shy4
    show taiga3_camp at p10_6a
    show taiga compassion3 at p10_6a
    voice audio.taiga2_v_gratitude2a1
    t "I’m really thankful you all chose to see through my mistakes."

    show eduard compassion3 at p10_7a
    voice audio.eduard_v_compassion1b
    e "Oh dear~ Hearing that all of us are besties now is like so fetch~!"

    show lee talking2 at p10_8a
    voice audio.lee_v_conjunction3a3
    l "I never thought we’d be able to truly unite this summer."

    show seto talking1 at p10_9a
    voice audio.seto_v_conjunction3a
    s "Well, if you guys hadn’t made it so hard at the beginning, we would have all been buddies from day one!"

    show felix thinking1 at p10_10a
    voice audio.felix_v_thinking1b
    f "I guess things really were just meant to happen this way."

    show taiga talking2 at p10_6a
    voice audio.taiga2_v_conjunction1b
    t "If there’s something to talk about here… it’s how Keitaro brought us all together."

    show yoichi talking1 at p10_1a
    voice audio.yoichi_v_agree2
    yi "Yeah, yeah, we get it! You have a great boyfriend. Stop rubbing it in our faces."

    show taiga panic1 at p10_6a
    voice audio.taiga2_v_denial1c
    t "W-Wha…! That’s not what I meant!!"

    voice audio.yoshinori_v_greeting1
    yo "Attention!"

    show natsumi surprised2 at p10_4a
    voice audio.natsumi_v_surprised1
    n "Oh! The scoutmasters are ready to make the announcement! Line up, everyone!"

    hide yoichi_camp
    hide yoichi talking1
    hide hiro_camp
    hide hiro talking2
    hide hunter_camp_cap
    hide hunter compassion2
    hide natsumi_camp
    hide natsumi surprised2
    hide keitaro_camp_camera
    hide keitaro talking1
    hide taiga3_camp
    hide taiga panic1
    hide eduard_camp
    hide eduard compassion3
    hide lee_camp
    hide lee talking2
    hide seto_camp
    hide seto_headphone1
    hide seto talking1
    hide felix_camp
    hide felix thinking1
    with dissolve

    show yuri_camp_cap at p4_1
    show yuri normal1 at p4_1
    show goro_camp at p4_2
    show goro normal2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show aiden2_camp at p4_4
    show aiden2 normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_goodmorning1a
    yo "Good morning, everyone!"
    yo "As you all know, today is the last day of the summer camp! And that partly means none of us really know if we’ll all see each other again next year."

    show yoshinori talking3 at p4_3
    voice audio.yoshinori_v_thinking1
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

    show yuri talking2 at p4_1
    voice audio.yuri_v_agree1b
    yu "Ah, yes! We will be going back to our roots! We’re going to have a little bonfire party!"
    yu "We’ll take a short hike to get to the location, and then be all together like one, big, happy family!"

    show yuri excited1 at p4_1
    voice audio.yuri_v_excited2
    yu "You can say that this is more of a farewell party!"
    yu "It’s been a while since we’ve held an outdoor activity together without worrying about anything, after all!"

    show aiden2 talking1 at p4_4
    voice audio.aiden_v_atyourservice1
    a "And you guys don’t have to worry about anything, especially about the food we’re having there!"
    a "I got that all prepped up! All you have to bring is yourselves!"

    show yuri laugh1 at p4_1
    voice audio.yuri_v_giggle2
    yu "We hope that this little event will mean as much to everyone as it means to us, your scoutmasters!"

    show yoshinori talking1 at p4_3
    voice audio.Yoshinori_v_conjunction1a
    yo "Knowing we’ll all be parting ways tomorrow without the promise of seeing each other again is unfortunate…"

    voice audio.yoshinori_v_whatmatters1
    yo "But what truly matters most is that we create the greatest memories we can possibly make here and now!"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p4_3
    show yoshinori2 excited1 at p4_3
    voice audio.yoshinori_v_confident1
    yo "Now follow me, campers!"

    hide yuri_camp_cap
    hide yuri talking2
    hide goro2_camp
    hide goro2 talking8
    hide yoshinori2_camp
    hide yoshinori2 exicted1
    hide aiden2_camp
    hide aiden2 talking1
    with dissolve

    show yoichi_camp at p10_1a
    show yoichi grin1 at p10_1a
    show hiro_camp at p10_2a
    show hiro excited1 at p10_2a
    show hunter_camp_cap at p10_3a
    show hunter amazed1 at p10_3a
    show natsumi_camp at p10_4a
    show natsumi surprised1 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro amazed2 at p10_5a
    show taiga3_camp at p10_6a
    show taiga grin2 at p10_6a
    show eduard_camp at p10_7a
    show eduard smile1 at p10_7a
    show lee_camp at p10_8a
    show lee normal2 at p10_8a
    show seto_camp at p10_9a
    show seto_headphone1 at p10_9a
    show seto normal1 at p10_9a
    show felix_camp at p10_10a
    show felix normal1 at p10_10a
    with dissolve

    voice audio.keitaro_v_amazed4
    k "I can’t believe this! We’re really having a big party before camp ends!"

    hide hiro_camp
    hide hiro excited1
    show hiro2_camp at p10_2a
    show hiro2 confused1 at p10_2a

    hi "Hmm…"

    hide yoichi_camp
    hide yoichi grin1
    show yoichi2_camp at p10_1a
    show yoichi2 confused3 at p10_1a
    voice audio.yoichi_v_confused1
    yi "H-Huh? W-What’s with that stare, Torch-head? Why are you looking at me like that?!"

    show hiro2 angry3 at p10_2a
    voice audio.hiro_v_scheming2
    hi "Isn’t this the part where you’ll say: \"Oh great! Another lame camping trip!\""

    show natsumi laugh3 at p10_4a
    voice audio.natsumi_v_laugh3
    n "Hahaha! That’s so accurate, Hiro! I was waiting for Yoichi to say that too!"

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p10_1a
    show yoichi angry1 at p10_1a
    voice audio.yoichi_v_hey1
    yi "Hey! I wasn’t gonna say anything like that!"

    show hunter smile2 at p10_3a
    voice audio.hunter_v_laugh2
    hu "I guess Yoichi has changed too after all."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p10_1a
    show yoichi2 annoyed3 at p10_1a
    voice audio.yoichi_v_apology3
    yi "Hmph! You guys are always making me sound like the bad guy!"

    show keitaro laugh1 at p10_5a
    voice audio.keitaro_v_laugh7
    k "Haha! We’re just kidding, Yoichi!"

    show natsumi talking1 at p10_4a
    voice audio.natsumi_v_unsure1d
    n "I have to say, I’m really glad that the scoutmasters prepared something extra special for us before we all go our separate ways."

    show seto laugh1 at p10_9a
    voice audio.seto_v_amazed2
    s "It’s nice to know we don’t have to do anything but enjoy the party too!"

    hide taiga3_camp
    hide taiga grin2
    show taiga2_camp at p10_6a
    show taiga2 sad6 at p10_6a
    voice audio.taiga_v_sigh1
    t "I don’t feel like we deserve this much from them…"

    show seto talking3 at p10_9a
    voice audio.seto_v_agree3b
    s "Of course we do, dude! We all love this place, and we worked together to keep it running!"

    show felix talking3 at p10_10a
    voice audio.felix_v_agree1c
    f "That’s right. Now we can just appreciate this event and have fun together with the time we have left."

    show eduard surprised2 at p10_7a
    voice audio.eduard_v_omg1
    e "Oh my gosh! I just remembered! If this is going to be an outdoor party, I have to bring my oil cleanse, hydrating face masks, my makeup kit… Oh! And my firming body lotion too!"

    show lee confused2 at p10_8a
    voice audio.lee_v_eduard13
    l "Why would you need all of that, Ed?"

    show eduard annoyed2 at p10_7a
    voice audio.eduard_v_question3
    e "Well, duh! I have to take care of my fabulous face~"

    hide taiga2_camp
    hide taiga2 sad6
    show taiga3_camp at p10_6a
    show taiga annoyed4 at p10_6a
    voice audio.taiga2_v_rush1a
    t "We don’t have the time for that, you two. Everyone’s already heading to the entrance arch to leave."

    show hunter talking1 at p10_3a
    voice audio.hunter_v_surprised1
    hu "O-Oh! Taiga’s right! We should go now!"

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_rush2
    k "Alright, guys! Let’s go!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop

    show yoshinori2_camp at center
    show yoshinori2 talking1 at center
    voice audio.yoshinori_v_assemble1
    yo "Alright! Everyone’s here!"

    show yoshinori2 confident1 at center
    voice audio.yoshinori_v_confident1
    yo "Remember! Just follow your scoutmasters until we reach our destination!"
    yo "Our last adventure of the summer begins!"

    show yoshinori2 laugh1 at center
    voice audio.yoshinori_v_123march3
    yo "One, two, three, MARCH!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop
    play bgsound birds loop

    show natsumi_camp at p8_1a
    show natsumi normal2 at p8_1a
    show hunter_camp_cap at p8_2a
    show hunter smile1 at p8_2a
    show hiro_camp at p8_3a
    show hiro grin1 at p8_3a
    show taiga3_camp at p8_4a
    show taiga smile1 at p8_4a
    show keitaro_camp_camera at p8_5a
    show keitaro grin2 at p8_5a
    show yoichi_camp at p8_6a
    show yoichi normal1 at p8_6a
    show eduard_camp at p8_7a
    show eduard normal1 at p8_7a
    show lee_camp at p8_8a
    show lee normal1 at p8_8a
    voice audio.keitaro_v_excited3
    k "Gotta take plenty of pictures while we’re still all together!"

    play sound camerashot
    show yoichi annoyed5 at p8_6a
    voice audio.yoichi_v_surprised2a
    yi "GAH! Would you stop that, Frogboy?! You’re gonna blind me with all those flashes!" with flash

    show hiro laugh1 at p8_3a
    voice audio.hiro_v_laugh1
    hi "Hahaha! Let him be, Wolfboy! You know how much Keitaro loves taking pictures!"

    show eduard laugh1 at p8_7a
    voice audio.eduard_v_keitaro3
    e "Yoohoo, Keitaro~ Your model’s over here!"

    show keitaro talking2 at p8_5a
    voice audio.keitaro_v_oh3
    k "Oh, I’m on my way!"

    show keitaro_camp_camera at p8_6a
    show keitaro playful1 at p8_6a
    show yoichi_camp at p8_5a
    show yoichi surprised1 at p8_5a
    with move

    play sound camerashot
    show eduard playful1 at p8_7a
    voice audio.eduard_v_scheming1
    e "I’m serving you that sassy but never shady, prim and preppy model scout look~" with flash

    play sound camerashot
    show eduard relief2 at p8_7a
    voice audio.eduard_v_celebrate9d
    e "WORK." with flash

    play sound camerashot
    show eduard confident4 at p8_7a
    voice audio.eduard_v_celebrate8c
    e "SLAY." with flash

    show eduard relief3 at p8_7a
    voice audio.eduard_v_lee3
    e "Lee~ I need my retouch, please!"

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at p8_5a
    show yoichi2 tired2 at p8_5a
    voice audio.yoichi_v_cringe1c2
    yi "Brrrr… That Spaghetti-boy never fails to give me chills."

    show lee sigh2 at p8_8a
    voice audio.lee_v_sigh2
    l "*sigh* He’s always like this."

    show taiga annoyed4 at p8_4a
    voice audio.taiga_v_eduard12
    t "Oh come on, Eduard. You’re gonna have Keitaro run out of film with just pictures of you."

    show keitaro talking1 at p8_6a
    voice audio.keitaro_v_compassion10
    k "It’s alright, Taiga! I brought extra!"

    show taiga worry1 at p8_4a
    voice audio.taiga2_v_keitaro5c
    t "You’re gonna run out of film before you know it if you stick with Eduard."

    show eduard laugh1 at p8_7a
    voice audio.eduard_v_boastful1
    e "Hey, is it my fault I look so perfect? It’s just a little chapstick~!"

    hide yoichi2_camp
    hide yoichi2 tired2
    show yoichi_camp at p8_5a
    show yoichi annoyed1 at p8_5a
    voice audio.yoichi_v_rush4a
    yi "Oh, come on, Dynamite, you’re just jealous since Frogboy isn’t taking pictures of you."

    show keitaro talking2 at p8_6a
    voice audio.keitaro_v_oh3
    k "That reminds me! We don’t actually have any pictures together, Taiga!"
    k "Since today’s our last chance, maybe we should take one! We can take two actually~ So that we both have a copy."

    show yoichi annoyed2 at p8_5a
    voice audio.yoichi_v_nyeh1c1
    yi "Bleh… Can’t you two be icky somewhere else."

    show hiro talking1 at p8_3a
    voice audio.hiro_v_confident2
    hi "Oh, I can take it for you, guys!"

    show keitaro talking1 at p8_6a
    voice audio.keitaro_v_gratitude3a
    k "That would be great, Hiro! "

    show hiro_camp at p8_6a
    show hiro smile1 at p8_6a
    with move

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro_camp at p8_6a
    show keitaro normal1 at p8_6a
    with dissolve

    show yoichi_camp at p8_3a
    show yoichi normal1 at p8_3a
    show hiro_camp at p8_4a
    show hiro talking2 at p8_4a
    show taiga3_camp at p8_5a
    show taiga normal3 at p8_5a
    show keitaro_camp at p8_6a
    show keitaro grin1 at p8_6a
    with move

    voice audio.hiro_v_agree3a
    hi "Okay, scoot closer and say cheese! "

    play sound camerashot
    with flash
    $ renpy.pause (1.0, hard=True)
    show taiga grin1 at p8_5a
    show hiro amazed2 at p8_4a
    voice audio.hiro_v_impressed1
    hi "There we go! "

    show hunter laugh1 at p8_2a
    show taiga normal4 at p8_5a
    show keitaro normal1 at p8_6a
    voice audio.hunter_v_laugh3
    hu "Aww, you two look really cute here! "

    show natsumi sigh1 at p8_1a
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    show hunter confused1 at p8_2a
    voice audio.hunter_v_natsumi2
    hu "What's with the sigh, Natsumi?"

    hide natsumi_camp
    hide natsumi sigh1
    show natsumi2_camp at p8_1a
    show natsumi2 sad2 at p8_1a
    voice audio.natsumi_v_sigh2
    n "Ah… I was just thinking… I’m really going to miss all of this."

    show natsumi2 compassion2 at p8_1a
    n "I can’t believe this is the last time we’re all going out together. "
    n "To be honest, this has been the only camp term that I didn’t want to end."

    show yoichi talking1 at p8_3a
    voice audio.yoichi_v_agree9a1
    yi "Yeah, I have to admit, it’ll be way more boring without you guys around. "

    show keitaro talking2 at p8_6a
    voice audio.keitaro_v_oh4
    k "Oh, that reminds me. What are you guys going to do after the camp?"

    hide hunter_camp_cap
    hide hunter confused1
    show hunter2_camp_cap at p8_2a
    show hunter2 talking2 at p8_2a
    voice audio.hunter_v_unsure2
    hu "I’ll probably fly back to my country with my parents and continue my studies."

    hide hiro_camp
    hide hiro amazed2
    show hiro2_camp at p8_4a
    show hiro2 confused3 at p8_4a
    voice audio.hiro_v_surprised1a
    hi "Will you be able to come back next year, though?"

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at p8_2a
    show hunter compassion2 at p8_2a
    voice audio.hunter_v_unsure3
    hu "I hope I can. It will depend on if my parents are going to work here again next summer or not."

    show hunter smile2 at p8_2a
    hu "I’m really going to miss all the fun I had here at Camp Buddy. It’s pretty quiet back at home, and I don’t really have friends there."
    hu "So, I’ll do everything I can to convince them to let me come back."

    show keitaro talking1 at p8_6a
    voice audio.keitaro_v_natsumi6
    k "How about you, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 compassion2
    show natsumi_camp at p8_1a
    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_unsure1d
    n "I’ll probably just go back to my studies as usual."
    n "Unlike Hunter, I live pretty close to this area so I can always pass by Camp Buddy whenever I’m heading to school."

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p8_4a
    show hiro talking2 at p8_4a
    voice audio.hiro_v_surprised1a
    hi "Oh, good for you, Natsumi!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p8_1a
    show natsumi2 sad2 at p8_1a
    voice audio.natsumi_v_conjunction4
    n "I’ll definitely miss all of you though… I’ve never gotten close to anyone like this before."

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at p8_1a
    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_but3
    n "But I won't be lonely since my big brother will be there to hang out with me."
    n "At least I’ll have him while you guys aren’t around."

    show keitaro talking2 at p8_6a
    voice audio.keitaro_v_yoichi9
    k "How about you, Yoichi?"

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at p8_3a
    show yoichi2 talking3 at p8_3a
    voice audio.yoichi_v_conjunction1a1
    yi "Well, I’ll be stuck here by myself without all of you guys around. I don’t have anywhere else to go, after all."
    yi "Not that it’s a bad thing. I get to have free food here."
    yi "Plus, Sheriff Brokeback could always use some help with all the stuff for next year's batch."

    show hiro surprised1 at p8_4a
    voice audio.hiro_v_panic1
    hi "What?! You mean you live here at Camp Buddy?! How come you never told us that?!"

    show yoichi2 talking1 at p8_3a
    voice audio.yoichi_v_whatever1
    yi "Now you know. It’s no big deal."

    show natsumi confused1 at p8_1a
    voice audio.natsumi_v_keitaro2
    n "How about you, Keitaro?"

    show keitaro thinking2 at p8_6a
    voice audio.keitaro_v_thinking2
    k "Nothing special – I’ll just be going back to school too!"

    show natsumi compassion1 at p8_1a
    voice audio.natsumi_v_iguess
    n "Well, I guess most of us are just gonna do the same thing."

    show hiro talking1 at p8_4a
    voice audio.hiro_v_ignored3
    hi "Same with me! I’ll be back at school, but I’ll probably swing by and hang out with Keitaro some, since he lives pretty close by!"

    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_surprised1
    n "Oh, that’s cool! You guys should invite us to come over too when you hang out!"

    show hunter talking4 at p8_2a
    voice audio.hunter_v_conjunction4b1
    hu "If that’s the case, I should try to convince my parents to stay here longer so I can join you guys."
    hu "I bet it would be fun to spend time together outside of camp too!"

    show keitaro confused1 at p8_6a
    voice audio.keitaro_v_thinking2
    k "What about you, Eduard and Lee?"

    show eduard talking2 at p8_7a
    voice audio.eduard_v_conjunction1c
    e "If you’re going to ask me personally, I wanna pursue my dream and try to join a modeling agency~!"
    e "I wanna be proud of who I am and I don’t care what anybody else thinks!"

    show eduard laugh5 at p8_7a
    voice audio.eduard_v_celebrate10c
    e "Soooo… Yeahhh… Wish me luck~"

    show lee talking2 at p8_8a
    voice audio.lee_v_thinking2a
    l "As for me, I noticed that I’ve been focusing on my mental strength the past few years. "
    l "I realized that my physical well-being is just as important! So I’m planning to get myself into shape!"

    show lee talking1 at p8_8a
    voice audio.lee_v_taigaisthebest1
    l "I’ll definitely try to build my body to be big and strong just like Taiga!"
    l "With my genius prowess, I’m sure I’ll be able to create a fitness program that fits my capacity!"

    show keitaro amazed2 at p8_6a
    voice audio.keitaro_v_amazed2
    k "Wow! That’s really interesting, you guys! I hope it all goes well!"

    show eduard talking1 at p8_7a
    voice audio.eduard_v_gratitude4b
    e "Thanks~"

    show eduard confused1 at p8_7a
    voice audio.eduard_v_conjunction2b
    e "Anyways, since we’re talking about this. I’m curious! What are you doing after camp, Taiga?"

    hide taiga3_camp
    hide taiga grin1
    show taiga2_camp at p8_5a
    show taiga2 thinking5 at p8_5a
    voice audio.taiga2_v_confused1a
    t "E-Eh? Me?"

    show lee talking2 at p8_8a
    voice audio.lee_v_agree1c
    l "Yes! You never told us anything about yourself outside of Camp Buddy!"

    hide taiga2_camp
    hide taiga2 thinking5
    show taiga3_camp at p8_5a
    show taiga talking2 at p8_5a
    voice audio.taiga2_v_conjunction1a
    t "Well… I kinda want to apply and do volunteer work here at Camp Buddy."
    t "This place already means a lot to me… So, I want to take care of it too."

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p8_3a
    show yoichi surprised2 at p8_3a
    voice audio.yoichi_v_question1d2
    yi "WHAT?! Then that means I’m gonna be stuck with this guy for the rest of the year until you guys come back?!"

    show natsumi laugh1 at p8_1a
    voice audio.natsumi_v_isntitgreat1
    n "Isn’t that great, Yoichi? You’ll get some company!"

    show taiga compassion5 at p8_5a
    voice audio.taiga2_v_swear1c
    t "I promise I won’t cause trouble, Yoichi! I’ll do my best to be useful around here!"

    show yoichi annoyed1 at p8_3a
    voice audio.yoichi_v_annoyed5a2
    yi "What the hell… You’re starting to sound like Mr. Perfect…"
    yi "Now I kinda want the old one back. But minus the jerk factor, of course!"

    show hiro laugh2 at p8_4a
    voice audio.hiro_v_laugh1
    hi "You better get used to his obnoxiousness if you’re gonna stick with him for the whole year, Taiga~"

    hide taiga3_camp
    hide taiga compassion5
    show taiga2_camp at p8_5a
    show taiga2 sigh2 at p8_5a
    voice audio.taiga_v_sigh1
    t "*sigh*"

    show natsumi compassion1 at p8_1a
    voice audio.natsumi_v_aww1
    n "Aww~ Now you guys are getting me teary again! I’m going to miss all of these little catfights!"

    show hunter talking1 at p8_2a
    voice audio.hunter_v_yoichi3
    hu "You better not convert Taiga back to his old self while we’re gone, Yoichi… "

    show natsumi compassion5 at p8_1a
    show hunter laugh3 at p8_2a
    show yoichi laugh3 at p8_3a
    show hiro laugh3 at p8_4a
    show keitaro laugh2 at p8_6a
    hide taiga2_camp
    hide taiga2 sigh2
    show taiga3_camp at p8_5a
    show taiga laugh2 at p8_5a
    show eduard laugh1 at p8_7a
    show lee laugh2 at p8_8a
    all "Hahaha!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_fieldsunset with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories loop

    show yoshinori2_camp at center
    show yoshinori2 talking1 at center
    voice audio.yoshinori_v_scout1b
    yo "We’ve arrived, scouts! "
    yo "I’m sure all of you are tired from our hike, so please take some time to rest while your scoutmasters set up the campsite!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at center
    show yoshinori smile1 at center
    voice audio.yoshinori_v_goodbye3a
    yo "We’ll call everyone once everything is ready! You’re all dismissed for now!"

    hide yoshinori_camp
    hide yoshinori smile1
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro relief1 at left2
    show taiga3_camp at right2
    show taiga normal3 at right2
    with dissolve

    voice audio.keitaro_vst18_line1
    k "Phew… we finally made it."

    show taiga tired1 at right2
    voice audio.taiga_vst18_line1
    t "Damn, that was a long hike. I’m glad we got here before the sun set though."

    voice audio.taiga_vst18_line2
    t "It really sucks that you have to leave tomorrow…"

    show keitaro talking2 at left2
    voice audio.keitaro_vst18_line2
    k "W-Well, it’s not like we won’t see each other again, Taiga."

    voice audio.keitaro_vst18_line3
    k "Even with school, I’ll definitely come visit you here all the time!"

    hide taiga3_camp
    hide taiga tired1
    show taiga2_camp at right2
    show taiga2 worry1 at right2
    voice audio.taiga_vst18_line3
    t "Yeah, I know, but it’s not gonna be the same as it is now…"

    voice audio.taiga_vst18_line4
    t "I guess what I’m trying to say is… "

    show taiga2 worry3 at right2
    voice audio.taiga_vst18_line5
    t "I’m really gonna miss you… "

    show keitaro compassion3 at left2
    voice audio.keitaro_vst18_line4
    k "Aww, Taiga…"

    hide taiga2_camp
    hide taiga2 worry3
    show taiga3_camp at right2
    show taiga compassion1 at right2
    voice audio.taiga_vst18_line6
    t "But I’ll definitely keep myself busy helping the camp get ready for next year’s term!"

    show keitaro smile2 at left2
    voice audio.keitaro_vst18_line5
    k "Hehe, I guess there’s nothing for me to worry about then."

    show taiga talking2 at right2
    voice audio.taiga_vst18_line7
    t "Yeah! And before I forget…"

    voice audio.taiga_vst18_line8
    t "I made something for you this morning while I was waiting for you to wake up."

    show keitaro confused3 at left2
    voice audio.keitaro_vst18_line6
    k "Eh? What is it?"

    show taiga talking3 at right2
    voice audio.taiga_vst18_line9
    t "I thought it’d be nice to give you a little keepsake…"

    show cg_fade at truecenter
    show fx taiga7_4 at fx_pos with dissolve

    voice audio.keitaro_vst18_line7
    k "Oh, wow! It’s our friendship bracelets…!"

    voice audio.taiga_vst18_line10
    t "It’s nothing too special, but I kinda tinkered with it a little. I saw them lying around this morning by your bed."

    voice audio.keitaro_vst18_line8
    k "You added a pendant to it! That’s really crafty of you, Taiga!"

    voice audio.taiga_vst18_line11
    t "If you put yours and mine together, it makes a star emblem of the camp with our initials on the back."

    voice audio.keitaro_vst18_line9
    k "Aww, that’s so sweet!"

    voice audio.taiga_vst18_line12
    t "Hehe, I know it’s cheesy, but it's kinda like one of those couple bracelets."

    hide cg_fade
    hide fx taiga7_4
    with dissolve

    hide taiga3_camp
    hide taiga talking3
    show taiga3_camp4 at right2
    show taiga normal3 at right2
    hide keitaro_camp_camera
    hide keitaro confused3
    show keitaro_camp_camera2 at left2
    show keitaro talking1 at left2
    voice audio.keitaro_vst18_line10
    k "Thank you, Taiga! I really love it! "

    show taiga talking5 at right2
    voice audio.taiga_vst18_line13
    t "I’m glad - it’s the least I could do to remind us of each other while we’re apart."

    show keitaro worry3 at left2
    voice audio.keitaro_vst18_line11
    k "Now I feel bad I didn’t get you anything as a gift…!"

    show taiga relief2 at right2
    voice audio.taiga_vst18_line14
    t "Don’t be stupid, you already gave me some pictures to look at every day. At least we’re even now."

    if sidequest_eduard == True:
        show keitaro_camp_camera2 at center
        show keitaro normal1 at center
        show taiga3_camp4 at right
        show taiga normal3 at right
        with move

        show eduard_camp at left
        show eduard talking1 at left
        with dissolve

        voice audio.eduard_vst19_line1
        e "Helloooo, lovebirds~"

        hide taiga3_camp4
        hide taiga normal3
        show taiga_camp4 at right
        show taiga annoyed2 at right
        voice audio.taiga_vst19_line1
        t "E-Eduard! Would you stop calling us that already?"

        show eduard laugh1 at left
        voice audio.eduard_vst19_line2
        e "I can’t help it! I’m just so hashtag blessed to see you two get a fairy-tale ending together~"

        voice audio.eduard_vst19_line3
        e "To see everything you two went through this summer, it’s really just so magical~"

        show taiga confused1 at right
        voice audio.taiga_vst19_line2
        t "D-Did you really come over here just to say all this cheesy crap, Ed?"

        show eduard laugh2 at left
        voice audio.eduard_vst19_line4
        e "Totally! I really wanted to personally thank you two for putting up with me this whole time. I know I can be a lot to deal with sometimes!"

        hide taiga_camp4
        hide taiga confused1
        show taiga2_camp4 at right
        show taiga2 talking2 at right
        voice audio.taiga_vst19_line3
        t "Heh… sometimes is an understatement, Ed."

        show eduard talking1 at left
        voice audio.eduard_vst19_line5
        e "I mean like, really! I feel like, out of everyone I’ve been with here at camp, you two had the most influence on me! And the good kind too!"

        voice audio.eduard_vst19_line6
        e "Sooo… Yeah! I'm just saying I'm really gonna miss you, Taiga, and you too, Keitaro~!"

        show keitaro compassion3 at center
        voice audio.keitaro_vst19_line1
        k "Aww, I’m gonna miss you too, Eduard."

        hide taiga2_camp4
        hide taiga2 talking2
        show taiga3_camp4 at right
        show taiga talking2 at right
        voice audio.taiga_vst19_line4
        t "Yeah… It’s gonna be a little quiet around here without your energy."

        show eduard compassion1 at left
        voice audio.eduard_vst19_line7
        e "Ugh, don’t get me started; you’ll have the waterworks going!"

        voice audio.eduard_vst19_line8
        e "But I do have a mission for you both while we’re gone."

        show taiga confused1 at right
        voice audio.taiga_vst19_line5
        t "Huh? What’s that?"

        show eduard talking4 at left
        voice audio.eduard_vst19_line9
        e "You have GOT to improve that Brunette’s fashion before he comes back here next year, Taiga!"

        hide keitaro_camp_camera2
        hide keitaro compassion3
        show keitaro2_camp_camera2 at center
        show keitaro2 confused3 at center
        voice audio.keitaro_vst19_line2
        k "W-What? What’s wrong with my-"

        show eduard annoyed1 at left
        voice audio.eduard_vst19_line10
        e "PUH-LEASE! Just look at you – all those browns and greens make you look like Mother Nature!"

        voice audio.eduard_vst19_line11
        e "Cut that tumbleweed hair of yours or wear some more color, I swear!"

        show taiga sigh2 at right
        voice audio.taiga_vst19_line6
        t "*sigh* Ed… "

        show eduard surprised1 at left
        voice audio.eduard_vst19_line12
        e "Whatttt? I’m just looking out for you two! Now that you’re hashtag couple goals, you two don’t wanna look like a Christmas holiday collection together, do you?!"

        show eduard talking4 at left
        voice audio.eduard_vst19_line13
        e "I’m taking Lee on as my first project while we’re in school, so I thought I’d give Taiga an assignment as well!"

        hide keitaro2_camp_camera2
        hide keitaro2 confused3
        show keitaro_camp_camera2 at center
        show keitaro talking1 at center
        voice audio.keitaro_vst19_line3
        k "Oh, that’s right - you and Lee go to the same school! Do you guys live near each other too?"

        show eduard angry5 at left
        voice audio.eduard_vst19_line14
        e "Yuppp~ And I’ll be spending all my free time trying to correct the disaster that is that bowl cut!"

        show taiga laugh1 at right
        voice audio.taiga_vst19_line7
        t "Hehe, it sounds like you’ll have your work cut out for you, Ed."

        show eduard confident2 at left
        voice audio.eduard_vst19_line15
        e "Just you wait, you’ll be blown away by all the changes you see next year!"

        voice audio.eduard_vst19_line16
        e "Lee will be almost as fashionable as me!"

        show eduard laugh2 at left
        voice audio.eduard_vst19_line17
        e "And I expect to see some improvement on Keitaro here too, understood?"

        show taiga talking2 at right
        voice audio.taiga_vst19_line8
        t "Fine, fine… Leave it to me."

        show eduard talking1 at left
        voice audio.eduard_vst19_line18
        e "Bombshell~! Then I’ll let you two get back to being cute together~ "

        voice audio.eduard_vst19_line19
        e "Tootle-loo~"

        hide eduard_camp
        hide eduard talking1
        with dissolve

        show keitaro_camp_camera2 at left2
        show keitaro smile1 at left2
        show taiga3_camp4 at right2
        show taiga confused1 at right2
        with move

        voice audio.taiga_vst19_line9
        t "I don’t know which is crazier, his cheesy talk or his sassiness…"

        show keitaro laugh3 at left2
        voice audio.keitaro_vst19_line4
        k "Hahaha, I guess that’s just his way of livening things up around us."

        show taiga talking2 at right2
        voice audio.taiga_vst19_line10
        t "Nah, pretty sure he’s just being himself."

        voice audio.taiga_vst19_line11
        t "Although, Ed would have never opened up like that before I changed my attitude."

        show taiga laugh2 at right2
        voice audio.taiga_vst19_line12
        t "I guess he’s just really happy to have friends who will listen to him now."

        show keitaro talking1 at left2
        voice audio.keitaro_vst19_line5
        k "Hehe, yeah~"
    if sidequest_lee == True:
        voice audio.lee_vst20_line1
        l "WAH…!!"

        show keitaro surprised1 at left2
        voice audio.keitaro_vst20_line1
        k "W-What was that?"

        show keitaro_camp_camera2 at p5_1
        show keitaro surprised1 at p5_1
        show taiga3_camp4 at p5_2
        show taiga talking1 at p5_2
        with move

        show lee_camp at p5_5
        show lee worry3 at p5_5
        with dissolve

        voice audio.taiga_vst20_line1
        t "I-It’s Lee…! He looks like he tripped over there."

        show keitaro_camp_camera2 at left
        show keitaro normal1 at left
        show taiga3_camp4 at center
        show taiga normal1 at center
        show lee_camp at right
        show lee worry3 at right
        with move

        voice audio.lee_vst20_line2
        l "Ack, Taiga…! You have caught me in a rather perplexing situation….!"

        show taiga talking1 at center
        voice audio.taiga_vst20_line2
        t "Wait… Aren’t these your board game dices and pieces on the ground…?"

        show lee talking1 at right
        voice audio.lee_vst20_line3
        l "Astute observation, Taiga! Since this will be our last opportunity to partake in friendly games with one another, I thought it would be pertinent to bring my gaming dice with me."

        voice audio.lee_vst20_line4
        l "I have many an adventure planned out that would fit perfectly around the campfire!"

        show lee talking3 at right
        voice audio.lee_vst20_line5
        l "But alas, my legs have given up from all the walking earlier, thus I tripped and made this mess…"

        show taiga surprised3 at center
        voice audio.taiga_vst20_line3
        t "Wait, so you’re telling me you carried all this stuff with you the whole hike?! How did we not notice it when we were chatting?!"

        show lee shy2 at right
        voice audio.lee_vst20_line6
        l "I… I may have returned to camp midway through our hike… The idea for a campfire game struck me after we had departed."

        show taiga annoyed4 at center
        voice audio.taiga_vst20_line4
        t "*sigh* Lee, you know it probably wasn’t the best idea to bring these here."

        voice audio.taiga_vst20_line5
        t "It’s almost dark – I don’t want you to lose any of your collection."

        show lee talking3 at right
        voice audio.lee_vst20_line7
        l "You’re correct, Taiga… I believe I erred in judgement to bring these with me, but I assure you, my intentions were genuine!"

        show taiga talking2 at center
        voice audio.taiga_vst20_line6
        t "Yeah, yeah, I know. I wouldn’t mind playing the game with you, but you gotta use your common sense more often."

        show lee talking3 at right
        voice audio.lee_vst20_line8
        l "It’s true that is one area that I’ve always been lacking in despite my intellect."

        voice audio.lee_vst20_line9
        l "But I can assure you, I am attempting to remedy this mindset as best as I can! For example, I have now learned a lesson about bringing roleplaying materials in the woods!"

        hide keitaro_camp_camera2
        hide keitaro normal1
        show keitaro2_camp_camera2 at left
        show keitaro2 awkward1 at left
        voice audio.keitaro_vst20_line2
        k "T-That’s a little too specific…"

        show taiga talking3 at center
        voice audio.taiga_vst20_line7
        t "Now come on; let me help you pick these up…"

        show taiga3_camp4 at right4
        show taiga surprised1 at right4
        with move

        show lee surprised2 at right
        voice audio.lee_vst20_line10
        l "N-NO, THANK YOU…!!" with vpunch

        show taiga3_camp4 at center
        show taiga confused3 at center
        with move

        voice audio.taiga_vst20_line8
        t "W-What?"

        show lee talking2 at right
        voice audio.lee_vst20_line11
        l "I-I mean…! I’m perfectly capable of picking these up…!"

        voice audio.lee_vst20_line12
        l "Taiga… From the moment you took me under your wing, I have been absolutely dependent on your help and guidance…"

        voice audio.lee_vst20_line13
        l "As much as I am honored and grateful to be blessed by your kindness, I realized that I have been relying far too much on you, to the point that I am becoming a burden…"

        hide taiga3_camp4
        hide taiga confused3
        show taiga2_camp4 at center
        show taiga2 sad3 at center
        voice audio.taiga_vst20_line9
        t "H-Hey, I didn’t think of it like that, Lee."

        show lee excited1 at right
        voice audio.lee_vst20_line14
        l "I-I know… You are and will always be my role model, but it’s about time I take actions to improve my self-sufficiency…!"

        voice audio.lee_vst20_line15
        l "A-And hopefully one day, be capable of giving back to you, Taiga…!"

        hide taiga2_camp4
        hide taiga2 sad3
        show taiga3_camp4 at center
        show taiga laugh2 at center
        voice audio.taiga_vst20_line10
        t "Hehehe… You always take things so seriously, Lee. I was just literally trying to help you pick your things up."

        voice audio.taiga_vst20_line11
        t "But hey, I’ll take it. Things better be different when you get back here next year. I’m not gonna babysit you and Eduard anymore."

        show lee talking1 at right
        voice audio.lee_vst20_line16
        l "I have taken all the lessons you’ve given me to heart, and I will endeavor to be improved by the time we meet again! "

        voice audio.lee_vst20_line17
        l "T-That’s a guarantee, Taiga…! "

        show taiga thinking1 at center
        voice audio.taiga_vst20_line12
        t "Let me at least do one last favor for you, though…."

        show taiga3_camp4 at right4
        show taiga talking2 at right4
        with move

        voice audio.taiga_vst20_line13
        t "Here. "

        voice audio.taiga_vst20_line14
        t "There’s no way I’m gonna let you pick up all this stuff alone. With that bad eyesight of yours, you’ll definitely lose a piece or two."

        show lee talking1 at right
        voice audio.lee_vst20_line18
        l "T-Thank you again, Taiga…"

        hide keitaro2_camp_camera2
        hide keitaro2 awkward1
        show keitaro_camp_camera2 at left
        show keitaro confused1 at left
        voice audio.keitaro_vst20_line3
        k "D-Do you need help carrying them, Lee?"

        show lee talking3 at right
        voice audio.lee_vst20_line19
        l "I can manage it from here on! Please, feel free to join me later for one last game before camp ends!"

        show taiga talking3 at right4
        voice audio.taiga_vst20_line15
        t "Seeya later, Lee!"

        hide lee_camp
        hide lee talking3
        with dissolve

        show keitaro_camp_camera2 at left2
        show keitaro talking1 at left2
        show taiga3_camp4 at right2
        show taiga normal3 at right2
        with move

        voice audio.keitaro_vst20_line4
        k "Wow, Taiga… That’s probably the nicest I’ve ever seen you be with Lee."

        show taiga confident1 at right2
        voice audio.taiga_vst20_line16
        t "Psh, it’s nothing. Let’s just hope that he learns to talk a little simpler next year too."

        voice audio.taiga_vst20_line17
        t "I swear I need a dictionary just to understand him sometimes."

        show keitaro laugh2 at left2
        voice audio.keitaro_vst20_line5
        k "Hahaha!"

    if sidequest_goro == True:
        show keitaro_camp_camera2 at center
        show keitaro normal1 at center
        show taiga3_camp4 at right
        show taiga normal3 at right
        with move

        show goro_camp at left
        show goro talking8 at left
        with dissolve

        voice audio.goro_vst21_line1
        g "*ahem* Excuse me, boys. Do you have a moment?"

        show keitaro talking2 at center
        voice audio.keitaro_vst21_line1
        k "O-Oh, Sir Goro! What can we do for you?"

        show goro talking2 at left
        voice audio.goro_vst21_line2
        g "I just wanted to speak with you both before dinner tonight."

        show taiga talking2 at right
        voice audio.taiga_vst21_line1
        t "Sure, what’s up?"

        hide goro_camp
        hide goro talking2
        show goro2_camp at left
        show goro2 talking1 at left
        voice audio.goro_vst21_line3
        g "I realized that I had never gotten the chance to properly apologize for my misjudgment of you both, as well as acknowledge the development you two have achieved over the term."

        voice audio.goro_vst21_line4
        g "Mr. Nagame, when camp started, I assumed you were another shallow scout who was here for his own selfish reasons, and you’ve proved me wrong a thousand times over."

        show goro2 talking2 at left
        voice audio.goro_vst21_line5
        g "Meanwhile, Mr. Akatora, while you had a rough start and caused trouble, you’ve turned yourself around wonderfully and been steadfast in your improvement for the rest of the term."

        voice audio.goro_vst21_line6
        g "I’m grateful to both of you, for helping not only Camp Buddy, but also myself, in times of need."

        show goro2 talking3 at left
        voice audio.goro_vst21_line7
        g "You both truly embody the Buddy Law that I created all those years ago."

        show keitaro compassion3 at center
        voice audio.keitaro_vst21_line2
        k "S-Sir Goro…"

        show taiga compassion5 at right
        voice audio.taiga_vst21_line2
        t "Hehe, don’t sweat it, sir. Although I think you might have been hanging around Scoutmaster Yoshi a little too much."

        hide goro2_camp
        hide goro2 talking3
        show goro_camp at left
        show goro confused2 at left
        voice audio.goro_vst21_line8
        g "H-Huh? Why do you say that?"

        show taiga playful2 at right
        voice audio.taiga_vst21_line3
        t "Come on, that speech was totally ripped from him!"

        show keitaro talking2 at center
        voice audio.keitaro_vst21_line3
        k "T-Taiga!"

        show goro talking8 at left
        voice audio.goro_vst21_line9
        g "*ahem* W-Well, I do have a great deal of respect for your scoutmaster. It’s only natural that I would assume some of his habits. "

        show taiga laugh1 at right
        voice audio.taiga_vst21_line4
        t "Haha, that makes sense~ You two are the perfect match for each other!"

        hide goro_camp
        hide goro talking8
        show goro2_camp at left
        show goro2 surprised1 at left
        voice audio.goro_vst21_line10
        g "W-What do you mean by that?!"

        show taiga awkward4 at right
        voice audio.taiga_vst21_line5
        t "L-Like to be running the camp together…?"

        show goro2 compassion4 at left
        voice audio.goro_vst21_line11
        g "A-Ah, of course! What was I thinking…?"

        hide taiga3_camp4
        hide taiga awkward4
        show taiga2_camp4 at right
        show taiga2 confused1 at right
        voice audio.taiga_vst21_line6
        t "W-Wait a minute… Did you think I meant-"

        hide goro2_camp
        hide goro2 compassion4
        show goro_camp at left
        show goro annoyed2 at left
        voice audio.goro_vst21_line12
        g "ANYWAY! I believe I have to assist your scoutmasters with assembling the campsite."

        show goro compassion2 at left
        voice audio.goro_vst21_line13
        g "I just wanted to wish you both well before the end of the term, and I hope to see you again next year!"

        show keitaro talking1 at center
        voice audio.keitaro_vst21_line4
        k "Y-Yes, sir! We’ll definitely be back."

        show goro talking3 at left
        voice audio.goro_vst21_line14
        g "Good. Enjoy the evening then, boys. I’ll be on my way."

        hide goro_camp
        hide goro talking3
        with dissolve

        show keitaro_camp_camera2 at left2
        show keitaro annoyed1 at left2
        show taiga2_camp4 at right2
        show taiga2 normal2 at right2
        with move

        hide taiga2_camp4
        hide taiga2 normal2
        show taiga3_camp4 at right2
        show taiga normal1 at right2
        voice audio.keitaro_vst21_line5
        k "T-Taiga! You didn’t have to tease Sir Goro like that!"

        show taiga laugh1 at right2
        voice audio.taiga_vst21_line7
        t "He's the one who took that ‘perfect match’ comment out of context!"

        show keitaro compassion3 at left2
        voice audio.keitaro_vst21_line6
        k "W-Well... he did freak out about it..."

        show taiga talking2 at right2
        voice audio.taiga_vst21_line8
        t "Either way, I wouldn’t be surprised if they start dating too."

        show taiga laugh2 at right2
        voice audio.taiga_vst21_line9
        t "Yuri would totally flip if they did, hehehe."

        show keitaro sigh2 at left2
        voice audio.keitaro_vst21_line7
        k "*sigh* Sir Goro would really lose it if he heard you say that."

    if sidequest_yoshinori == True:
        show keitaro_camp_camera2 at center
        show keitaro normal1 at center
        show taiga3_camp4 at right
        show taiga normal3 at right
        with move

        show yoshinori_camp at left
        show yoshinori talking1 at left
        with dissolve

        voice audio.yoshinori_vst22_line1
        yo "Hello, boys! Enjoying the evening?"

        show keitaro talking1 at center
        voice audio.keitaro_vst22_line1
        k "Oh, hello, Scoutmaster Yoshi! Yes, we are!"

        show yoshinori talking2 at left
        voice audio.yoshinori_vst22_line2
        yo "Great! You know we- "

        show yoshinori surprised1 at left
        voice audio.yoshinori_vst22_line3
        yo "Oh!"

        show keitaro confused3 at center
        voice audio.keitaro_vst22_line2
        k "W-What is it, sir?"

        show yoshinori confused3 at left
        voice audio.yoshinori_vst22_line4
        yo "Those bracelets – you two made your own friendship bracelets?"

        show keitaro talking2 at center
        voice audio.keitaro_vst22_line3
        k "A-Ah, actually, Taiga did, sir!"

        show taiga talking2 at right
        voice audio.taiga_vst22_line1
        t "Y-Yeah, and I used the bracelets you gave us to start with."

        show yoshinori talking1 at left
        voice audio.yoshinori_vst22_line5
        yo "That’s wonderful! I’m so glad to see you two finally wearing them!"

        voice audio.yoshinori_vst22_line6
        yo "And putting your own touch on them was such a great idea! Now you can truly call them your own!"

        show yoshinori laugh2 at left
        voice audio.yoshinori_vst22_line7
        yo "Haha, not that I should be surprised, though! Taiga here has always been crafty!"

        show keitaro excited1 at center
        voice audio.keitaro_vst22_line4
        k "Yeah! I’m glad I have something like this to remember him by~"

        hide yoshinori_camp
        hide yoshinori talking1
        show yoshinori2_camp at left
        show yoshinori2 compassion1 at left
        voice audio.yoshinori_vst22_line8
        yo "Make sure and cherish that, Keitaro! You can always look at it and look back on your memories fondly!"

        voice audio.yoshinori_vst22_line9
        yo "While I remember when I was a scout, Sir Goro gave me-"

        hide taiga3_camp4
        hide taiga talking2
        show taiga_camp4 at right
        show taiga annoyed4 at right
        voice audio.taiga_vst22_line2
        t "Gah! Come on, Scoutmaster Yoshi, can we not have any more cheesy stories today?"

        hide yoshinori2_camp
        hide yoshinori2 compassion1
        show yoshinori_camp at left
        show yoshinori laugh1 at left
        voice audio.yoshinori_vst22_line10
        yo "Hahaha, alright, alright! I won’t bore you both with my stories this time – there will be plenty of that during your volunteer work, Taiga!"

        hide taiga_camp4
        hide taiga annoyed4
        show taiga2_camp4 at right
        show taiga2 sigh1 at right
        voice audio.taiga_vst22_line3
        t "Ugh… Maybe I shouldn’t have signed up…"

        show yoshinori compassion1 at left
        voice audio.yoshinori_vst22_line11
        yo "Now, don’t think like that! There will be lots of fun too! "

        voice audio.yoshinori_vst22_line12
        yo "We have a lot of work to do to get ready for next year, after all."

        show keitaro worry3 at center
        voice audio.keitaro_vst22_line5
        k "Aww, I wish I could help! I can’t wait to see all the changes you guys make while I’m gone!"

        show yoshinori compassion1 at left
        voice audio.yoshinori_vst22_line13
        yo "You’re more than welcome to stop by any time you like, Keitaro. I’m sure Taiga here would be glad to have your company whenever he can."

        show keitaro talking2 at center
        voice audio.keitaro_vst22_line6
        k "T-Thank you, sir. I definitely will!"

        show yoshinori talking1 at left
        voice audio.yoshinori_vst22_line14
        yo "Good! Now, I was actually about to gather all the scouts for dinner – are you two ready?"

        hide taiga2_camp4
        hide taiga2 sigh1
        show taiga3_camp4 at right
        show taiga excited3 at right
        voice audio.taiga_vst22_line4
        t "Hell yeah! I’m starving!"

        show yoshinori grin1 at left
        voice audio.yoshinori_vst22_line15
        yo "Great! Then let’s get over to the campfire!"

        voice audio.yoshinori_vst22_line16
        yo "Follow me!"
    if sidequest_yoshinori == False:
        show keitaro_camp_camera2 at center
        show keitaro normal1 at center
        show taiga3_camp4 at right
        show taiga normal3 at right
        with move

        show yoshinori_camp at left
        show yoshinori talking1 at left
        with dissolve

        voice audio.yoshinori_v_campers1b
        yo "Hey there, you two! It’s already to time to gather up around the campfire! Everything is all set up!"

        hide yoshinori_camp
        hide yoshinori talking1
        show yoshinori2_camp at left
        show yoshinori2 talking2 at left
        voice audio.yoshinori_v_confident1
        yo "Follow me!"

    scene cg black with fade
    k "{i}As soon as Scoutmaster Yoshi gathered everyone for dinner, our night turned into a huge party.{/i}"
    k "{i}Everyone was having fun, roasting food over the campfire while talking about all the good times we shared together at Camp Buddy. {/i}"
    k "{i}I couldn’t help but wish that the night would never end.{/i}"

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

    scene bg_fieldscampfirenight with fade
    $ location = location_fields
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_electric loop
    play bgsound night loop
    play bgsound2 bonfire loop

    show natsumi_camp at p10_1a
    show natsumi normal1 at p10_1a
    show hunter_camp_cap at p10_2a
    show hunter normal1 at p10_2a
    show yoichi_camp at p10_3a
    show yoichi smile1 at p10_3a
    show hiro_camp at p10_4a
    show hiro relief1 at p10_4a
    show keitaro_camp_camera2 at p10_5a
    show keitaro normal1 at p10_5a
    show taiga3_camp4 at p10_6a
    show taiga normal3 at p10_6a
    show eduard_camp at p10_7a
    show eduard normal1 at p10_7a
    show lee_camp at p10_8a
    show lee normal1 at p10_8a
    show seto_camp at p10_9a
    show seto_headphone1 at p10_9a
    show seto normal1 at p10_9a
    show felix_camp at p10_10a
    show felix normal1 at p10_10a
    voice audio.hiro_v_relief4
    hi "Fwaah… I’m so full…"

    show hunter compassion2 at p10_2a
    voice audio.hunter_v_agree4d1
    hu "Me too… I can’t believe we ran out of marshmallows…"

    show natsumi laugh1 at p10_1a
    voice audio.natsumi_v_laugh2
    n "Haha! That’s because Yoichi here ate around five bags of them! "

    show yoichi annoyed6 at p10_3a
    voice audio.yoichi_v_annoyed3
    yi "Psh! Says the guy who kept serving me and everyone food!"

    show keitaro compassion3 at p10_5a
    voice audio.keitaro_v_aww1
    k "Isn’t this exactly like our first outdoor camping trip together?"

    show hiro laugh1 at p10_4a
    voice audio.hiro_v_agree1
    hi "Haha! Yeah, you’re right! Except this time Keitaro was taking photos like crazy!"

    hide keitaro_camp_camera2
    hide keitaro compassion3
    show keitaro2_camp_camera2 at p10_5a
    show keitaro2 talking2 at p10_5a
    voice audio.keitaro_v_agree2
    k "My camera batteries are almost empty and I have just one roll of film left from all the pictures I took tonight!"

    show taiga laugh1 at p10_6a
    voice audio.taiga2_v_laugh1a
    t "You’re gonna need another journal for all those new pictures then, Keitaro!"

    hide keitaro2_camp_camera2
    hide keitaro2 talking2
    show keitaro_camp_camera2 at p10_5a
    show keitaro laugh1 at p10_5a
    voice audio.keitaro_v_laugh1
    k "Haha! It was just so fun getting to hang out with everyone!"

    show seto talking3 at p10_9a
    voice audio.seto_v_laugh2a
    s "Hehe~ It was pretty good while it lasted, huh?"

    show felix laugh1 at p10_10a
    voice audio.felix_v_agree1a
    f "I have no regrets about joining this camp."

    show keitaro sigh2 at p10_5a
    voice audio.keitaro_v_sigh5
    k "*sigh* I can’t believe this really is our last night together at Camp Buddy…"

    show seto talking1 at p10_9a
    voice audio.seto_v_conjunction3a
    s "I know this sounds corny, but I can say for sure this was the best summer I’ve ever had. "

    show felix talking4 at p10_10a
    voice audio.felix_v_laugh1b
    f "If it weren’t for this place, I wouldn’t have met all of you…"

    show lee talking3 at p10_8a
    voice audio.lee_v_agree2a
    l "Precisely! I have never experienced such companionship until today!"

    show eduard compassion3 at p10_7a
    voice audio.eduard_v_celebrate5a
    e "Only in here have I felt accepted for everything that I am."

    show hiro talking2 at p10_4a
    voice audio.hiro_v_agree4c
    hi "Even if things started out really bumpy, it all turned out better than I could ever have hoped for."

    show natsumi compassion2 at p10_1a
    voice audio.natsumi_v_everyone1b
    n "This is where I really belong… A place where everyone appreciates and cares for each other…"

    show hunter smile1 at p10_2a
    voice audio.hunter_v_gratitude1
    hu "I can’t help but be grateful for all the friends I’ve made here."

    hide yoichi_camp
    hide yoichi annoyed6
    show yoichi2_camp at p10_3a
    show yoichi2 compassion5 at p10_3a
    voice audio.yoichi_v_sigh3
    yi "So, this is what it feels like to have a real family…"

    show taiga compassion2 at p10_6a
    voice audio.taiga2_v_agree3c
    t "We’ve gone through so much together. And it all made us grow for the better."

    show keitaro compassion3 at p10_5a
    voice audio.keitaro_v_guys1c
    k "Everyone…"

    hide felix_camp
    hide felix talking4
    hide seto_camp
    hide seto_headphone1
    hide seto talking1
    hide natsumi_camp
    hide natsumi compassion2
    hide hunter_camp_cap
    hide hunter smile1
    hide keitaro_camp_camera2
    hide keitaro compassion3
    hide hiro_camp
    hide hiro talking2
    hide yoichi2_camp
    hide yoichi2 compassion5
    hide lee_camp
    hide lee talking3
    hide taiga3_camp4
    hide taiga compassion2
    hide eduard_camp
    hide eduard compassion3
    with dissolve

    show aiden2_camp at p4_1
    show aiden2 normal1 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori normal1 at p4_2
    show goro_camp at p4_3
    show goro normal2 at p4_3
    show yuri_camp_cap at p4_4
    show yuri compassion2 at p4_4
    with dissolve

    voice audio.yuri_v_sad2a
    yu "Aww… Look at our boys. They’re really going to miss each other. It’s so sweet…"

    show yuri grin1 at p4_4
    voice audio.yuri_v_giggle2
    yu "I’m in tears over the bond that everyone has created here at the camp!"

    show yuri talking1 at p4_4
    voice audio.yuri_v_counsel1b
    yu "But let’s all remember the third Buddy Law!"

    show yuri talking4 at p4_4
    voice audio.yuri_v_buddylaw3
    yu "A buddy always shows a bright smile on his face~"

    show yoshinori talking3 at p4_2
    voice audio.yoshinori_v_suspicious2
    yo "I know this night has passed by quicker than we all thought."

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_but1
    yo "But we saw that all of you were making the most out of this day, talking to each other, and having fun together as a big family."

    show yoshinori sigh2 at p4_2
    voice audio.yoshinori_v_sigh1
    yo "I can’t help but feel a little sad too, knowing that it’s not certain that all of us will meet one another in the near future."

    show yoshinori compassion2 at p4_2
    voice audio.yoshinori_v_conjunction5a
    yo "But then again, I feel happy thanks to all the time we’ve all spent together here, and I’m excited for what lies ahead for each of us, and for Camp Buddy."

    show goro talking8 at p4_3
    voice audio.goro_v_ignored1
    g "Ehem… May I have a word?"

    show goro talking7 at p4_3
    voice audio.goro_v_thinking2a
    g "Our farewell isn’t the only reason why we have celebrated like this."

    hide goro_camp
    hide goro talking7
    show goro2_camp at p4_3
    show goro2 talking3 at p4_3
    voice audio.goro_v_conjunction4b
    g "I’m very excited to announce to everyone that Camp Buddy has found a new investor!"

    show yoshinori laugh1 at p4_2
    voice audio.yoshinori_v_excited1
    yo "In other words, our camp has been sponsored for many years to come! Camp Buddy will be standing stronger than ever!"

    show yuri smile2 at p4_4
    voice audio.yuri_v_giggle2
    yu "Congratulations to us for a very successful term!"

    show aiden2 relief2 at p4_1
    voice audio.aiden_v_relief1
    a "I was barely holding myself back from spilling the beans this morning! "

    show aiden2 laugh2 at p4_1
    voice audio.aiden_v_celebrate2
    a "Yoshi here knew you guys would feel sad once the party was over, so he saved you all this last bit of great news to cheer you all up!"

    hide goro2_camp
    hide goro2 talking3
    show goro_camp at p4_3
    show goro normal2 at p4_3
    voice audio.goro_v_conjunction4b
    g "We know this may sound sudden, and most of you might be wondering how this is all possible."
    g "Our investor, Clermont Media Incorporated, saw the potential of the camp through this year’s batch of campers!"

    hide yuri_camp_cap
    hide yuri talking1
    hide aiden2_camp
    hide aiden2 laugh2
    hide goro_camp
    hide goro talking7
    hide yoshinori_camp
    hide yoshinori laugh1
    with dissolve

    show natsumi_camp at p10_1a
    show natsumi amazed1 at p10_1a
    show hunter_camp_cap at p10_2a
    show hunter amazed1 at p10_2a
    show yoichi_camp at p10_3a
    show yoichi smile1 at p10_3a
    show hiro_camp at p10_4a
    show hiro smile1 at p10_4a
    show keitaro_camp_camera2 at p10_5a
    show keitaro amazed1 at p10_5a
    show taiga3_camp4 at p10_6a
    show taiga amazed3 at p10_6a
    show eduard_camp at p10_7a
    show eduard surprised5 at p10_7a
    show lee_camp at p10_8a
    show lee excited2 at p10_8a
    show seto_camp at p10_9a
    show seto_headphone1 at p10_9a
    show seto smile1 at p10_9a
    show felix_camp at p10_10a
    show felix smile1 at p10_10a
    with dissolve

    voice audio.natsumi_v_amazed2
    n "Oh wow! This is unexpected! "

    show taiga talking5 at p10_6a
    voice audio.taiga2_v_impressed2b
    t "I can’t believe he went through with it! "

    show felix talking3 at p10_10a
    voice audio.felix_v_agree1a
    f "Me too… He only said he’d think about it when he was talking to me before he left… I didn’t know he actually did it."

    show eduard talking1 at p10_7a
    voice audio.eduard_v_hashtag2a
    e "I guess he really liked the tour that you guys gave him! "

    show keitaro talking2 at p10_5a
    voice audio.keitaro_v_disagree2
    k "I don’t think it was just that."
    k "When I was giving him the tour and showing him around, he was quiet for the first few minutes…."

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_conjunction2a
    k "But when we started to meet up with each of you guys, he became more and more interested."

    show seto thinking1 at p10_9a
    voice audio.seto_v_thinking3c
    s "Hmm, it was weird that he was asking a lot of questions… I didn’t know that he was actually reviewing us."

    show hiro laugh2 at p10_4a
    voice audio.hiro_v_laugh2
    hi "I guess we were really lucky that we were all being productive then!"

    show lee talking1 at p10_8a
    voice audio.lee_v_conjunction3a1
    l "To be fair, we have been productive our entire time at camp. Anytime he would’ve come, I believe the outcome would’ve been the same."

    show hunter talking4 at p10_2a
    voice audio.hunter_v_agree4b1
    hu "Yeah, that’s what I believe too…"

    show taiga smile1 at p10_6a
    voice audio.taiga2_v_conjunction3a
    t "I guess it’s thanks to everyone that he decided to support us!"

    show keitaro excited1 at p10_5a
    voice audio.keitaro_v_excited1
    k "I’m so excited! With Mr. Clermont’s help, Camp Buddy is really saved!"

    hide natsumi_camp
    hide natsumi amazed1
    hide hunter_camp_cap
    hide hunter talking4
    hide yoichi_camp
    hide yoichi smile1
    hide hiro_camp
    hide hiro laugh2
    hide keitaro_camp_camera2
    hide keitaro excited1
    hide taiga3_camp4
    hide taiga smile1
    hide eduard_camp
    hide eduard talking1
    hide lee_camp
    hide lee talking1
    hide seto_camp
    hide seto_headpone1
    hide seto thinking1
    hide felix_camp
    hide felix talking3
    with dissolve

    show aiden2_camp at p4_1
    show aiden2 normal1 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori amazed1 at p4_2
    show goro_camp at p4_3
    show goro normal2 at p4_3
    show yuri_camp_cap at p4_4
    show yuri compassion2 at p4_4
    with dissolve

    voice audio.yoshinori_v_amazed2
    yo "It was truly an unbelievable thing to happen, especially on our last day."
    yo "And adding to that, the founder of Clermont Media has made plans to publish a new book inspired from the story of this year’s batch."

    hide yoshinori_camp
    hide yoshinori amazed1
    show yoshinori2_camp at p4_2
    show yoshinori2 talking1 at p4_2
    voice audio.yoshinori_v_gratitude1
    yo "I want to express my sincere gratitude for reminding your scoutmasters and showing your fellow campers what this place is truly about."

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p4_2
    show yoshinori laugh1 at p4_2
    voice audio.yoshinori_v_campfire1b
    yo "To celebrate this last moment and lighten your spirits up, how about we gather around once more and have a little campfire song?"

    show yoshinori laugh2 at p4_2
    voice audio.yoshinori_v_laugh1
    yo "I believe it’ll be a moment we can all remember!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 1.0)
    $ renpy.pause (1.0, hard=True)

    scene cg campfire with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_acoustic loop

    voice audio.keitaro_vst23_line1
    k "{i}(I’ve come a long way since I joined Camp Buddy with Taiga.){/i}"
    voice audio.keitaro_vsh19_line2
    k "{i}(Remembering all of the events that happened during my stay here… it all feels just like yesterday.){/i}"
    voice audio.keitaro_vsh19_line3
    k "{i}(Making new friends… Going out on adventures… Doing exciting camp activities… Celebrating and partying like a big family…){/i}"
    voice audio.keitaro_vst23_line2
    k "{i}(Even though Taiga and I were complete opposites in the beginning, we've come so far together!){/i}"
    voice audio.keitaro_vsh19_line5
    k "{i}(To think that our relationship would reach a point where we would confess our love for each other…){/i}"
    voice audio.keitaro_vsh19_line6
    k "{i}(It’s amazing what can happen in such a short period of time.){/i}"
    voice audio.keitaro_vsh19_line7
    k "{i}(I used to feel afraid when I thought that I could forget all of these things in the future…){/i}"
    voice audio.keitaro_vsh19_line8
    k "{i}(But this place has made me realize that what’s truly important is enjoying every moment to the fullest with people you love and care for.){/i}"
    voice audio.keitaro_vsh19_line9
    k "{i}(Even without all the pictures I’ve taken, I don’t think I could ever forget everything that's happened.){/i}"
    voice audio.keitaro_vst23_line3
    k "{i}(I know that all of the memories I’ve shared with Taiga and everyone else at Camp Buddy will always be in my heart!){/i}"
    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)
    voice audio.keitaro_vst23_line4
    k "{i}It feels bittersweet to say goodbye to everyone. Especially to Taiga.{/i}"
    voice audio.keitaro_vsh19_line12
    k "{i}It’s true that all good things come to an end.{/i}"
    voice audio.keitaro_vsh19_line13
    k "{i}I now accept that.{/i}"
    voice audio.keitaro_vsh19_line14
    k "{i}Because I know that in the end will always be a new beginning.{/i}"
    voice audio.keitaro_vsh19_line15
    k "{i}A brand new chance to make even more great memories!{/i}"
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg white with Dissolve(3.0)

    $ after_credits = "day63_taigage"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
