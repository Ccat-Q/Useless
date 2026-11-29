label day35_hiroge:
    $ day = timeline_day35
    $ day_num = "Day 35"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro_sleep at center
    show keitaro talking1 at center
    voice audio.keitaro_v_greeting5b
    k "Good morning, everyone!"

    show keitaro_sleep at left2
    show keitaro talking1 at left2
    with move

    show hiro_sleep at right2
    show hiro talking2 at right2
    voice audio.hiro_v_greeting1
    hi "Good morning, Keitaro! You’re up early!"

    show hiro_sleep at p4_4
    show hiro normal1 at p4_4
    show keitaro_sleep at p4_3
    show keitaro normal1 at p4_3
    with move

    show natsumi_sleep at p4_1
    show natsumi surprised2 at p4_1
    show hunter_sleep at p4_2
    show hunter normal2 at p4_2
    with dissolve

    voice audio.natsumi_v_surprised1
    n "Oh! Looks like you two are awake as well!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_natsumi4
    hu "It can’t be helped, Natsumi. This is our last day at camp after all."

    show hiro_sleep at p5_4
    show hiro normal1 at p5_4
    show keitaro_sleep at p5_3
    show keitaro normal1 at p5_3
    show natsumi_sleep at p5_1
    show natsumi surprised2 at p5_1
    show hunter_sleep at p5_2
    show hunter talking2 at p5_2
    with move

    show yoichi2_sleep at p5_5
    show yoichi2 angry3 at p5_5
    with dissolve

    voice audio.yoichi_v_annoyed5a2
    yi "Even on the last day, you guys won’t give me a break in the morning, will you?"

    show natsumi amazed1 at p5_1
    voice audio.natsumi_v_impressed2
    n "Wow! You were already awake too, Yoichi? That’s surprising!"

    show hunter laugh1 at p5_2
    voice audio.hunter_v_laugh2
    hu "Looks like everyone is really excited for our last day together."

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh1
    k "Haha! That’s right, Hunter!"
    k "I wish I’d always woken up this early. I can’t believe how much stuff I’ve been missing out on because of how much I sleep in."

    show hiro talking1 at p5_4
    voice audio.hiro_v_dontworry
    hi "Don’t worry, Keitaro! Nothing much happens this early, anyways!"

    show hiro_sleep at p6_4
    show hiro talking1 at p6_4
    show keitaro_sleep at p6_3
    show keitaro laugh2 at p6_3
    show natsumi_sleep at p6_1
    show natsumi amazed1 at p6_1
    show hunter_sleep at p6_2
    show hunter laugh1 at p6_2
    show yoichi2_sleep at p6_5
    show yoichi2 angry3 at p6_5
    with move

    play sound doublewhistle
    show yoshinori_camp at p6_6
    show yoshinori laugh1 at p6_6
    with dissolve

    voice audio.yoshinori_v_goodmorning1c1
    yo "Wake up, scouts! It’s time for-"

    show yoshinori amazed1 at p6_6
    voice audio.yoshinori_v_surprised1b
    yo "Whoa! You’re all up already!"

    show keitaro talking2 at p6_3
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    show yoshinori laugh1 at p6_6
    voice audio.yoshinori_v_laugh3
    yo "Hahaha! Perfect timing! I want you all to get into your uniforms! We’ll have everyone gather in the campgrounds shortly!"

    show natsumi talking4 at p6_1
    voice audio.natsumi_v_agree2a
    n "Roger that!"

    hide yoshinori_camp
    hide yoshinori laugh1
    with dissolve

    show hiro_sleep at p5_4
    show hiro talking1 at p5_4
    show keitaro_sleep at p5_3
    show keitaro talking2 at p5_3
    show natsumi_sleep at p5_1
    show natsumi talking2 at p5_1
    show hunter_sleep at p5_2
    show hunter laugh1 at p5_2
    show yoichi2_sleep at p5_5
    show yoichi2 angry3 at p5_5
    with move

    voice audio.natsumi_v_agree6a
    n "Okay, guys! Let’s-"

    voice audio.yoichi_v_agree8d2
    yi "Yeah, yeah, we know already! I’ll go take a bath."

    hide yoichi2_sleep
    hide yoichi2 angry3
    with dissolve

    show hiro_sleep at p4_4
    show hiro talking1 at p4_4
    show keitaro_sleep at p4_3
    show keitaro talking2 at p4_3
    show natsumi_sleep at p4_1
    show natsumi laugh3 at p4_1
    show hunter_sleep at p4_2
    show hunter laugh1 at p4_2
    with move

    voice audio.natsumi_v_laugh1
    n "Hahaha! It’s one surprise after the other from Yoichi today!"

    voice audio.hunter_v_laugh2
    hu "I guess he’s just as excited as we are."

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_rush1
    k "What are we waiting for then? Let’s go!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    play sound clotheschanging
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hiro2_camp at p5_2
    show hiro2 normal1 at p5_2
    show keitaro2_camp_camera at p5_3
    show keitaro2 thinking1 at p5_3
    show hunter2_camp_cap at p5_4
    show hunter2 normal2 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    voice audio.keitaro_v_thinking5a
    k "I wonder why the scoutmasters gathered us today."

    show hiro2 talking2 at p5_2
    voice audio.hiro_v_conjunction2c
    hi "Well, it’s our last day. Maybe they’ve planned something special!"

    show hunter2 surprised1 at p5_4
    voice audio.hunter_v_surprised1
    hu "Oh. Does Camp Buddy have some kind of tradition for the end of the term?"

    show yoichi2 playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "Hah! Yeah! The one where they send the campers back to their homes once this is all over!"

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_agree3a
    n "I’m afraid Yoichi is right. It was just a regular day when the camp term ended last year."

    show natsumi_camp at p8_1a
    show natsumi talking2 at p8_1a
    show hiro2_camp at p8_2a
    show hiro2 talking2 at p8_2a
    show keitaro2_camp_camera at p8_3a
    show keitaro2 thinking1 at p8_3a
    show hunter2_camp_cap at p8_4a
    show hunter2 surprised1 at p8_4a
    show yoichi2_camp at p8_5a
    show yoichi2 playful1 at p8_5a
    with move

    show lee_camp at p8_6a
    show lee normal1 at p8_6a
    show taiga2_camp at p8_7a
    show taiga2 talking5 at p8_7a
    show eduard_camp at p8_8a
    show eduard normal2 at p8_8a
    with dissolve

    voice audio.taiga2_v_excited1a
    t "Are you guys excited for today’s activity?!"

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at p8_3a
    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_greeting5b
    k "Oh! Good morning, Taiga!"

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at p8_2a
    show hiro confused1 at p8_2a
    voice audio.hiro_v_wait2b
    hi "Wait a minute. Did you just say ‘activity’?"

    show taiga2 talking6 at p8_7a
    voice audio.taiga2_v_agree3d
    t "Yeah! I heard from the scoutmasters that we’re doing something away from the camp today!"

    show natsumi confused2 at p8_1a
    voice audio.natsumi_v_confused2a
    n "Away from the camp? You mean like a camping trip?"

    show hunter2 thinking1 at p8_4a
    voice audio.hunter_v_suspicious2
    hu "That doesn’t sound right… The scoutmasters usually tell us ahead of time if we’re going on an outdoor camping trip to give us time to prepare."

    show taiga2 thinking1 at p8_7a
    voice audio.taiga2_v_conjunction3a
    t "Well, it’s what I heard. "

    show eduard talking1 at p8_8a
    voice audio.eduard_v_celebrate10c
    e "Aren’t you all excited? They might bring us somewhere fancy like a theater or an opera house! That would be soooooo lovely~"

    show lee thinking2 at p8_6a
    voice audio.lee_v_conjunction2b
    l "I prefer going to someplace educational like a science emporium or a planetarium!"

    show yoichi2 annoyed4 at p8_5a
    voice audio.yoichi_v_omg1
    yi "Oh god, please no. Both of those ideas will literally kill me."

    show natsumi_camp at p10_3a
    show natsumi confused2 at p10_3a
    show hiro_camp at p10_4a
    show hiro confused1 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro talking1 at p10_5a
    show hunter2_camp_cap at p10_6a
    show hunter2 surprised1 at p10_6a
    show yoichi2_camp at p10_7a
    show yoichi2 annoyed4 at p10_7a
    show lee_camp at p10_8a
    show lee thinking2 at p10_8a
    show taiga2_camp at p10_9a
    show taiga2 thinking1 at p10_9a
    show eduard_camp at p10_10a
    show eduard talking1 at p10_10a
    with move

    show felix_camp at p10_1a
    show felix normal2 at p10_1a
    show seto_camp at p10_2a
    show seto_headphone1 at p10_2a
    show seto talking3 at p10_2a
    with dissolve

    voice audio.seto_v_idea3
    s "I bet we’re going somewhere cool like a gaming convention!"

    show felix talking3 at p10_1a
    voice audio.felix_v_idea2
    f "It’d be nice if we can have a stay-cation in a five-star hotel. I know a good place."

    voice audio.keitaro_v_greeting3
    k "Oh hi, Seto and Felix!"

    show seto laugh2 at p10_2a
    voice audio.seto_v_laugh1c
    s "Hehe! I guess you guys are just as curious as us about this ‘special event!’"

    show hiro excited2 at p10_4a
    voice audio.hiro_v_agree4c
    hi "I know, right?! I know they’re up to something!"

    show natsumi thinking2 at p10_3a
    voice audio.natsumi_v_disagree3a
    n "I don’t think the scoutmasters would do anything that involves too much work since this is our last day."

    show taiga2 compassion3 at p10_9a
    voice audio.taiga2_v_conjunction2b
    t "Either way, if it’s alright, I really want to spend this last day with you guys…"

    show keitaro excited1 at p10_5a
    voice audio.keitaro_v_ofcourse2
    k "Of course, we’d love to! Isn’t that right, everyone?"

    hide hunter2_camp_cap
    hide hunter2 surprised1
    show hunter_camp_cap at p10_6a
    show hunter compassion3 at p10_6a
    voice audio.hunter_v_laugh4
    hu "It’s still so hard to believe how much Taiga has changed these past few days."

    show taiga2 shy6 at p10_9a
    voice audio.taiga2_v_conjunction2b
    t "Don’t get me wrong… I’m still embarrassed about everything bad I’ve done…"

    show hiro talking2 at p10_4a
    voice audio.hiro_v_rush4
    hi "Oh come on, Taiga, we’ve been telling you over and over - that’s all in the past!"

    show taiga2 compassion5 at p10_9a
    voice audio.taiga2_v_gratitude2a1
    t "I’m really thankful you all chose to see through my mistakes."

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at p10_7a
    show yoichi angry1 at p10_7a
    voice audio.yoichi_v_doubt3a1
    yi "What the hell, man?! Don’t tell me you’re gonna keep moping about that on our last day?!"

    show natsumi laugh1 at p10_3a
    voice audio.natsumi_v_laugh1
    n "Haha! Yoichi’s right, Taiga! It’s best to use this chance to have fun together, as friends!"

    show eduard relief2 at p10_10a
    voice audio.eduard_v_impressed2
    e "Oh dear~ Hearing that all of us are besties now is like a dream come true!"

    show lee talking1 at p10_8a
    voice audio.lee_v_impressed1
    l "I never thought we’d be able to truly unite this summer."

    show seto compassion4 at p10_2a
    voice audio.seto_v_conjunction3a
    s "Well, if you guys hadn’t made it so hard at the beginning, we would have all been buddies from day one!"

    show felix laugh1 at p10_1a
    voice audio.felix_v_laugh1a
    f "I guess things really were just meant to happen this way."

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_dontworry1
    k "What matters is that everything’s okay now! "

    voice audio.yoshinori_v_greeting1
    yo "Attention!"

    show natsumi surprised2 at p10_3a
    voice audio.natsumi_v_surprised1
    n "Oh! The scoutmasters are ready to make the announcement! Line up, everyone!"

    hide felix_camp
    hide felix laugh1
    hide seto_camp
    hide seto_headphone1
    hide seto compassion4
    hide natsumi_camp
    hide natsumi surprised2
    hide hiro_camp
    hide hiro talking2
    hide keitaro_camp_camera
    hide keitaro talking1
    hide hunter_camp_cap
    hide hunter compassion3
    hide lee_camp
    hide lee talking1
    hide taiga2_camp
    hide taiga2 compassion5
    hide eduard_camp
    hide eduard relief2
    hide yoichi_camp
    hide yoichi angry1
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
    yo "As you all know, today is the last day of the summer camp! That also means that we don't really know if we'll see each other again next year."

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

    show yuri talking1 at p4_1
    voice audio.yuri_v_agree1b
    yu "Ah, yes! We will be going back to our roots! We’re going to have a little bonfire party!"
    yu "We’ll take a short hike to get to the location, and then be all together like one, big, happy family!"

    show yuri excited1 at p4_1
    voice audio.yuri_v_excited2
    yu "You can say that this is more of a farewell party!"
    yu "It’s been a while since we’ve held an outdoor activity together without worrying about anything, after all!"

    show aiden2 talking1 at p4_4
    voice audio.aiden_v_atyourservice1
    a "And you guys don’t have to worry about the food we’re having either! "
    a "I got that all prepped up! All you have to bring is yourselves!"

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

    show felix_camp at p10_1a
    show felix normal2 at p10_1a
    show seto_camp at p10_2a
    show seto_headphone1 at p10_2a
    show seto normal2 at p10_2a
    show natsumi_camp at p10_3a
    show natsumi surprised1 at p10_3a
    show hiro_camp at p10_4a
    show hiro excited2 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro amazed2 at p10_5a
    show hunter_camp_cap at p10_6a
    show hunter amazed1 at p10_6a
    show yoichi2_camp at p10_7a
    show yoichi2 grin1 at p10_7a
    show lee_camp at p10_8a
    show lee normal2 at p10_8a
    show taiga2_camp at p10_9a
    show taiga2 grin2 at p10_9a
    show eduard_camp at p10_10a
    show eduard smile1 at p10_10a
    with dissolve

    voice audio.keitaro_v_amazed4
    k "I can’t believe this! We’re really having a big party before camp ends!"

    hide hiro_camp
    hide hiro excited2
    show hiro2_camp at p10_4a
    show hiro2 confused2 at p10_4a
    voice audio.hiro_v_thinking3a
    hi "Hmm…"

    show yoichi2 confused3 at p10_7a
    voice audio.yoichi_v_confused1
    yi "H-Huh? W-What’s with that stare, Torch-head? Why are you looking at me like that?!"

    show hiro2 confident3 at p10_4a
    voice audio.hiro_v_scheming2
    hi "Isn’t this the part where you’ll say: “Oh great! Another lame camping trip! I thought it was something blah blah blah!”"

    show natsumi laugh3 at p10_3a
    voice audio.natsumi_v_laugh3
    n "Hahaha! That’s so accurate, Hiro! I was waiting for Yoichi to say that too!"

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p10_7a
    show yoichi angry1 at p10_7a
    voice audio.yoichi_v_hey1
    yi "Hey! I wasn’t gonna say anything like that!"

    show hunter smile2 at p10_6a
    voice audio.hunter_v_laugh2
    hu "I guess Yoichi has changed too after all."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p10_7a
    show yoichi2 annoyed3 at p10_7a
    voice audio.yoichi_v_apology3
    yi "Hmph! You guys are always making me sound like the bad guy!"

    show keitaro laugh1 at p10_5a
    voice audio.keitaro_v_laugh7
    k "Haha! We’re just kidding, Yoichi!"

    show natsumi talking1 at p10_3a
    voice audio.natsumi_v_unsure1d
    n "I have to say, I’m really surprised that the scoutmasters prepared something extra special before we all go our separate ways."

    show seto laugh1 at p10_2a
    voice audio.seto_v_amazed2
    s "It’s nice to know we don’t have to do a thing but enjoy the party today!"

    show taiga2 sad6 at p10_9a
    voice audio.taiga_v_sigh1
    t "I don’t feel like we deserve this much from them…"

    show seto talking3 at p10_2a
    voice audio.seto_v_question4b
    s "Of course we do, dude! We all love this place, and we worked together to keep it running!"

    show felix talking3 at p10_1a
    voice audio.felix_v_agree1c
    f "That’s right. Now we can just appreciate this event and have fun together with the time we have left."

    show eduard surprised2 at p10_10a
    voice audio.eduard_v_angry2
    e "Oh my gosh! I just remembered! If this is going to be an outdoor party, I have to bring my oil cleanse, hydrating face masks, my makeup kit… Oh! And my firming body lotion too!"

    show lee confused2 at p10_8a
    voice audio.lee_v_eduard13
    l "Why would you need all of that, Ed?"

    show eduard annoyed2 at p10_10a
    voice audio.eduard_v_question3
    e "Well, duh! I have to take care of my fabulous face~"

    show taiga2 annoyed4 at p10_9a
    voice audio.taiga2_v_rush1b
    t "We don’t have the time for that, you two. Everyone’s already heading to the entrance arch to leave."

    show hunter talking1 at p10_6a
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
    show natsumi normal1 at p8_1a
    show hiro_camp at p8_2a
    show hiro grin1 at p8_2a
    show keitaro_camp_camera at p8_3a
    show keitaro grin2 at p8_3a
    show hunter_camp_cap at p8_4a
    show hunter normal1 at p8_4a
    show yoichi2_camp at p8_5a
    show yoichi2 normal2 at p8_5a
    show lee_camp at p8_6a
    show lee normal1 at p8_6a
    show taiga2_camp at p8_7a
    show taiga2 smile1 at p8_7a
    show eduard_camp at p8_8a
    show eduard smile1 at p8_8a
    with dissolve

    voice audio.keitaro_v_excited3
    k "Gotta take plenty of pictures while we’re still all together!"

    play sound camerashot
    hide yoichi2_camp
    hide yoichi2 normal2
    show yoichi_camp at p8_5a
    show yoichi dizzy1 at p8_5a
    voice audio.yoichi_v_surprised2a
    yi "GAH! Would you stop that, Frogboy?! You’re gonna blind me with all those flashes!" with flash

    show hiro laugh1 at p8_2a
    voice audio.hiro_v_laugh1
    hi "Hahaha! Let him be, Wolfboy! You know how much Keitaro loves taking pictures!"

    show eduard laugh4 at p8_8a
    voice audio.eduard_v_keitaro8
    e "Yoohoo, Keitaro~ Your model’s over here!"

    show keitaro talking2 at p8_3a
    voice audio.keitaro_v_agree4a
    k "Oh yeah! I don’t have any pictures of you yet, Eduard!"

    show eduard laugh5 at p8_8a
    voice audio.eduard_v_laugh2
    e "You’re like totally missing out then~ Go ahead. I’ll bring it to the runway~"

    show keitaro_camp_camera at p8_7a
    show keitaro wink1 at p8_7a
    show hunter_camp_cap at p8_3a
    show hunter amazed1 at p8_3a
    show yoichi_camp at p8_4a
    show yoichi annoyed4 at p8_4a
    show lee_camp at p8_5a
    show lee normal2 at p8_5a
    show taiga2_camp at p8_6a
    show taiga2 grin2 at p8_6a
    with move

    play sound camerashot
    show eduard playful1 at p8_8a
    voice audio.eduard_v_scheming1
    e "I’m serving you that sassy but never shady, prim and preppy model scout look~" with flash

    play sound camerashot
    show eduard relief2 at p8_8a
    voice audio.eduard_v_celebrate9d
    e "WORK." with flash

    play sound camerashot
    show eduard confident4 at p8_8a
    voice audio.eduard_v_celebrate8c
    e "SLAY." with flash

    show eduard relief3 at p8_8a
    voice audio.eduard_v_lee3
    e "Lee~ I need my retouch please!"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p8_4a
    show yoichi2 tired2 at p8_4a
    voice audio.yoichi_v_cringe1c2
    yi "Brrrr… That Spaghetti-boy never fails to give me chills."

    show lee sigh2 at p8_5a
    voice audio.lee_v_sigh3
    l "*sigh* He’s always like this."

    show taiga2 annoyed4 at p8_6a
    voice audio.taiga_v_eduard12
    t "Oh come on, Eduard. You’re gonna have Keitaro run out of film with just pictures of you."

    show keitaro talking1 at p8_7a
    voice audio.keitaro_v_compassion11
    k "It’s alright, Taiga! I brought extra!"

    play sound camerashot
    hide taiga2_camp
    hide taiga2 annoyed4
    show taiga3_camp at p8_6a
    show taiga awkward4 at p8_6a
    t "...!" with flash

    show keitaro laugh2 at p8_7a
    voice audio.keitaro_v_laugh4
    k "Haha! I finally have a picture of you too, Taiga!"

    hide taiga3_camp
    hide taiga surprised1
    show taiga2_camp at p8_6a
    show taiga2 thinking1 at p8_6a
    voice audio.taiga_v_question1a
    t "W-What? You seriously don’t have a single picture of me?"

    show keitaro laugh2 at p8_7a
    voice audio.keitaro_v_laugh1
    k "Haha, I was too afraid to take a picture of you back then!"
    k "I was worried you might hit me if I tried."

    show taiga2 shy6 at p8_6a
    voice audio.taiga_v_i1
    t "I-I wouldn’t go that far, you know…"
    t "Y-You can take as many pictures of me as you want anyway…"

    show keitaro_camp_camera at p8_3a
    show keitaro laugh2 at p8_3a
    show hunter_camp_cap at p8_4a
    show hunter talking3 at p8_4a
    show yoichi2_camp at p8_5a
    show yoichi2 annoyed1 at p8_5a
    show lee_camp at p8_6a
    show lee awkward1 at p8_6a
    show eduard thinking1 at p8_8a
    show taiga2_camp at p8_7a
    show taiga2 shy6 at p8_7a
    with move

    hide taiga2_camp
    hide taiga2 shy6
    show taiga3_camp at p8_7a
    show taiga awkward1 at p8_7a
    show hiro excited2 at p8_2a
    voice audio.hiro_v_keitaro1
    hi "Hey, Keitaro! How about you take a picture of me and Natsumi together?"

    show keitaro excited2 at p8_3a
    voice audio.keitaro_v_sure1
    k "Oh sure thing, Hiro!"

    show natsumi compassion1 at p8_1a
    voice audio.natsumi_v_aww1
    n "Aww~ Hiro! Now that you mentioned it, we really don’t have any pictures of just the two of us together!"
    n "How about we get a hug shot? That would be so adorable!"

    show keitaro wink2 at p8_3a
    voice audio.keitaro_v_saycheese1
    k "Say cheese!"

    play sound camerashot
    show keitaro grin1 at p8_3a
    voice audio.keitaro_v_goodshot3
    k "What a good shot!"

    show hunter compassion2 at p8_4a
    voice audio.hunter_v_conjunction2a
    hu "Ahh… I just remembered the first time Keitaro hiked in the forest with us. He kept taking pictures just like this."

    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_agree2
    k "Yeah! Except this time we’re with more people! Isn’t this fun?!"

    show natsumi sigh1 at p8_1a
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    show hunter confused1 at p8_4a
    voice audio.hunter_v_natsumi2
    hu "What's with the sigh, Natsumi?"

    hide natsumi_camp
    hide natsumi sigh1
    show natsumi2_camp at p8_1a
    show natsumi2 sad2 at p8_1a
    voice audio.natsumi_v_sigh2
    n "Ah… I was just thinking… I’m really going to miss all of this."

    show natsumi2 compassion2 at p8_1a
    n "I can’t believe this is the last time we’re all going to be together. "
    n "To be honest, this has been the only camp term that I didn’t want to end."

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p8_5a
    show yoichi annoyed4 at p8_5a
    voice audio.yoichi_v_conjunction1a1
    yi "Time flies when you’re having fun, after all."
    yi "Though I have to admit, it’ll be way more boring without you guys around. "

    show keitaro talking2 at p8_3a
    voice audio.keitaro_v_oh4
    k "Oh, that reminds me. What are you guys going to do after the camp?"

    hide hunter_camp_cap
    hide hunter confused1
    show hunter2_camp_cap at p8_4a
    show hunter2 talking2 at p8_4a
    voice audio.hunter_v_unsure2
    hu "I’ll probably fly back to my country with my parents and continue my studies."

    hide hiro_camp
    hide hiro excited2
    show hiro2_camp at p8_2a
    show hiro2 confused3 at p8_2a
    voice audio.hiro_v_surprised1a
    hi "Will you be able to come back next year, though?"

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at p8_4a
    show hunter talking3 at p8_4a
    voice audio.hunter_v_unsure3
    hu "I hope I can. It will depend on if my parents are going to work here again next summer or not."

    show hunter talking2 at p8_4a
    hu "I’m really going to miss all the fun I had here at Camp Buddy. It’s pretty quiet back at home, and I don’t really have friends there."
    hu "So, I’ll do everything I can to convince them to let me come back."

    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_natsumi6
    k "How about you, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p8_1a
    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_unsure1d
    n "Well, I'll resume my studies as usual."
    n "Unlike Hunter, I live pretty close to this area So I can always pass by Camp Buddy whenever I’m heading to school."

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p8_2a
    show hiro talking2 at p8_2a
    voice audio.hiro_v_surprised1a
    hi "Oh, good for you, Natsumi!"

    show natsumi sad2 at p8_1a
    voice audio.natsumi_v_thinking2a
    n "I’ll definitely miss all of you, though… I’ve never gotten close to anyone like this before."

    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_but3
    n "But I won't be lonely since my big brother will be there to hang out with me."
    n "At least I’ll have him while you guys aren’t around."

    show keitaro talking2 at p8_3a
    voice audio.keitaro_v_yoichi9
    k "How about you, Yoichi?"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p8_5a
    show yoichi2 confused3 at p8_5a
    voice audio.yoichi_v_confused1
    yi "Huh? Didn’t I tell you guys already?"

    show natsumi talking3 at p8_1a
    voice audio.natsumi_v_disagree3a
    n "I’m afraid you haven’t yet, Yoichi…"

    show yoichi2 talking3 at p8_5a
    voice audio.yoichi_v_conjunction1a1
    yi "Well, I’ll be stuck here by myself without all of you guys around. I don’t have anywhere else to go, after all."
    yi "Not that it’s a bad thing. I get to have free food here."
    yi "Plus, Sheriff Brokeback could always use some help with all the stuff for next year's batch."

    show hiro surprised1 at p8_2a
    voice audio.hiro_v_panic1
    hi "What?! You mean you live here at Camp Buddy?! How come you never told us that?!"

    show yoichi2 talking1 at p8_5a
    voice audio.yoichi_v_whatever1
    yi "Well, now you know. It’s no big deal."
    yi "I’ve got a dog too! But you’ll learn a lot more about her when it’s my route next! For now though, I guess I’ll be stuck at this boring old camp again."

    show natsumi surprised2 at p8_1a
    voice audio.natsumi_v_surprised1d
    n "Oh, now the reason you’re enrolled here every year makes sense!"

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p8_5a
    show yoichi talking1 at p8_5a
    voice audio.yoichi_v_soo1b
    yi "Enough of that! Frogboy, you and Torch-head haven’t told us what your plans after the summer are!"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at p8_3a
    show keitaro2 talking3 at p8_3a
    voice audio.keitaro_v_well1
    k "Nothing special – I’ll just be going back to school!"

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at p8_2a
    show hiro2 sigh3 at p8_2a
    voice audio.hiro_v_sigh1
    hi "*sigh* I’ll most likely be transferring to another school somewhere in the capital. So, I’m not sure if I’ll even be able to enroll in Camp Buddy again next year."
    hi "I might not be able to see you guys again…"

    hide keitaro2_camp_camera
    hide keitaro2 talking3
    show keitaro_camp_camera at p8_3a
    show keitaro angry1 at p8_3a
    voice audio.keitaro_v_hiro5
    k "Don’t say that, Hiro! I’m sure we’ll find a way to meet with everyone else again next summer!"

    show hunter compassion3 at p8_4a
    voice audio.hunter_v_compassion1b
    hu "And we’ll all pray for your mom’s recovery too!"

    hide hiro2_camp
    hide hiro2 sigh3
    show hiro_camp at p8_2a
    show hiro compassion3 at p8_2a
    voice audio.hiro_v_sad1
    hi "Aww~ Thank you! You guys really are the best!"

    show yoichi talking1 at p8_5a
    voice audio.yoichi_v_hey1
    yi "How about those three? They’ve been way too quiet!"

    show taiga surprised3 at p8_7a
    voice audio.taiga2_v_surprised2b
    t "A-Ah..! We’re just not used to being in a large group of friends like this."
    t "But we’re really enjoying listening to your stories. We never really got the chance to know about this stuff until now!"

    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_compassion10
    k "Don’t be shy! Tell us your plans for after camp too! We all want to hear them!"

    show eduard talking1 at p8_8a
    voice audio.eduard_v_conjunction1c
    e "Well, if you insist~ I’ll be the one to go first~!"
    e "Lee and I actually go to the same school~ So, just like everybody else, we’ll be busy with all that again!"

    show eduard playful5 at p8_8a
    voice audio.eduard_v_thinking1b
    e "But if you’re going to ask me personally, I wanna pursue my dream and try to join a modeling agency~!"
    e "I wanna be proud of who I am, and I don’t care what anybody else thinks!"

    show eduard laugh5 at p8_8a
    voice audio.eduard_v_celebrate10c
    e "Soooo… Yeahhh… Wish me luck~"

    show lee talking2 at p8_6a
    voice audio.lee_v_thinking2a
    l "As for me, I’ve recently noticed that I’ve been focusing too much on my mental strength for the past few years."
    l "I realized that my physical well-being is just as important! So I’m planning to get myself into shape!"

    show lee talking1 at p8_6a
    voice audio.lee_v_taigaisthebest1
    l "I’ll definitely try to build my body to be big and strong just like Taiga!"
    l "With my intellectual prowess, I’m sure I’ll be able to create a fitness program that fits my capacity!"

    show keitaro amazed1 at p8_3a
    voice audio.keitaro_v_amazed2
    k "Wow! That’s really interesting, you guys! I hope it all goes well!"

    show eduard talking1 at p8_8a
    voice audio.eduard_v_gratitude4b
    e "Thanks~"

    show eduard confused1 at p8_8a
    voice audio.eduard_v_conjunction2b
    e "Anyways, since we’re talking about this. I’m curious! What are you doing after camp, Taiga?"

    hide taiga3_camp
    hide taiga surprised3
    show taiga2_camp at p8_7a
    show taiga2 thinking5 at p8_7a
    voice audio.taiga_v_surprised2c
    t "E-Eh? Me?"

    show lee talking2 at p8_6a
    voice audio.lee_v_agree4a2
    l "Yes! You never told us anything about yourself outside of Camp Buddy!"

    show taiga2 talking1 at p8_7a
    voice audio.taiga2_v_conjunction3a
    t "Well… I kinda want to apply and do volunteer work here at Camp Buddy."
    t "This place already means a lot to me… So I want to take care of it too."

    show lee surprised1 at p8_6a
    show hunter surprised1 at p8_4a
    show yoichi panic1 at p8_5a
    show taiga2 grin3 at p8_7a
    show keitaro amazed2 at p8_3a
    show hiro surprised2 at p8_2a
    show natsumi surprised1 at p8_1a
    show eduard surprised1 at p8_8a
    all "...!"

    voice audio.eduard_v_surprised2e
    e "Say whaaaat?!"

    show lee talking2 at p8_6a
    voice audio.lee_v_surprised4c
    l "I know my vision is impaired, but are my ears defunct as well?!"

    show hiro laugh3 at p8_2a
    voice audio.hiro_v_laugh1
    hi "Hahaha! You got us with that one, Taiga! "

    show taiga2 compassion2 at p8_7a
    voice audio.taiga2_v_guys2b
    t "I-I’m not joking… I’m really serious about it."

    show hunter amazed2 at p8_4a
    voice audio.hunter_v_amazed3
    hu "I never expected to hear that from you, Taiga…"

    show yoichi surprised2 at p8_5a
    voice audio.yoichi_v_question1c2
    yi "WHAT?! Then that means I’m gonna be stuck with this guy for the rest of the year until you guys come back?!"

    show natsumi laugh1 at p8_1a
    voice audio.natsumi_v_isntitgreat1
    n "Isn’t that great, Yoichi? You’ll get some company!"

    show taiga2 compassion5 at p8_7a
    voice audio.taiga2_v_swear1c
    t "I promise I won’t cause trouble, Yoichi! I’ll do my best to be useful around here!"

    show yoichi annoyed1 at p8_5a
    voice audio.yoichi_v_doubt2
    yi "What the hell… You’re starting to sound like Mr. Perfect."
    yi "Now I kinda want the old one back. But minus the jerk factor, of course!"

    show keitaro compassion1 at p8_3a
    voice audio.keitaro_v_aww1
    k "Aww~ Don’t say that about Taiga. He’s a really good guy now!"

    show taiga2 thinking5 at p8_7a
    voice audio.taiga2_v_thinking1c
    t "Maybe if we got closer last year, Yoichi, I wouldn’t have ended up doing all those bad things."

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p8_5a
    show yoichi2 playful3 at p8_5a
    voice audio.yoichi_v_hah1
    yi "HA! There’s no way we would’ve gotten close! It was ‘every man for himself’ last year!"

    show natsumi angry2 at p8_1a
    voice audio.natsumi_v_yoichi6
    n "Yoichi, that’s all in the past! We all get along now, thanks to Keitaro!"

    show yoichi2 angry2 at p8_5a
    voice audio.yoichi_v_apology3
    yi "Hmph! Taiga started it!"

    hide taiga2_camp
    hide taiga2 thinking5
    show taiga3_camp at p8_7a
    show taiga panic1 at p8_7a
    voice audio.taiga2_v_denial1a
    t "W-What..?! I didn’t mean it like that!"

    show yoichi2 pout1 at p8_5a
    voice audio.yoichi_v_vomit1b
    yi "Bleh."

    hide taiga3_camp
    hide taiga panic1
    show taiga2_camp at p8_7a
    show taiga2 shy2 at p8_7a
    voice audio.taiga2_v_keitaro1e
    t "*sigh* Keitaro, how do you even deal with this guy?"

    hide keitaro_camp_camera
    hide keitaro compassion1
    show keitaro2_camp_camera at p8_3a
    show keitaro2 awkward2 at p8_3a
    voice audio.keitaro_v_well2
    k "Well…"

    show hiro laugh2 at p8_2a
    voice audio.hiro_v_laugh1
    hi "You better get used to his obnoxiousness if you’re gonna stick with him for the whole year, Taiga~"

    show taiga2 sigh2 at p8_7a
    voice audio.taiga_v_sigh1
    t "*sigh*"

    show natsumi compassion1 at p8_1a
    voice audio.natsumi_v_aww1
    n "Aww~ Now, you guys are getting me teary-eyed again! I’m going to miss all of these little dogfights!"

    show yoichi2 talking2 at p8_5a
    voice audio.yoichi_v_happy1
    yi "Here’s a tip, you can bully this dork all the time, and he won’t mind! I’ll teach you a bunch of ways you can tease someone without getting into trouble!"

    show taiga2 confident2 at p8_7a
    voice audio.taiga2_v_laugh1a
    t "Heh~ That should be fun!"

    show hunter talking1 at p8_4a
    voice audio.hunter_v_yoichi3
    hu "You better not convert Taiga back to his old self while we’re gone, Yoichi…"

    show natsumi sigh1 at p8_1a
    voice audio.natsumi_v_sigh3
    n "*sigh* Just when I thought we wouldn’t have any more troublemakers next year… "

    show lee laugh2 at p8_6a
    show hunter laugh3 at p8_4a
    show yoichi2 grin1 at p8_5a
    show taiga2 laugh2 at p8_7a
    show keitaro2 laugh2 at p8_3a
    show hiro laugh3 at p8_2a
    show natsumi compassion5 at p8_1a
    show eduard laugh1 at p8_8a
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
    show keitaro relief3 at left2
    show hiro2_camp at right2
    show hiro2 tired3 at right2
    voice audio.keitaro_v_relief4
    k "Whew! That hike took us waaaay longer than it was supposed to!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "Hehe~ Looks like everyone’s really making the most out of this last day, huh?"

    show hiro2 talking2 at right2
    voice audio.hiro_v_agree4c
    hi "Yeah…"

    hide keitaro_camp_camera
    hide keitaro relief3
    show keitaro2_camp_camera at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_v_hiro9
    k "Hm? What’s the matter, Hiro?"

    show hiro2 sad4 at right2
    voice audio.hiro_v_conjunction2a
    hi "This is really it, huh? Our last camping trip here at Camp Buddy… I’m gonna miss being with you all the time like this…"

    hide keitaro2_camp_camera
    hide keitaro2 confused1
    show keitaro_camp_camera at left2
    show keitaro compassion3 at left2
    voice audio.keitaro_v_dontworry1
    k "Aww… Don’t worry, Hiro! This isn't the last time that we'll be together with our friends!"
    k "Besides, it's no time to be down! Let's have fun and enjoy ourselves!"

    show keitaro wink1 at left2
    voice audio.keitaro_v_well1
    k "You know I like it better when I can see you smiling, cutie~"

    hide hiro2_camp
    hide hiro2 sad4
    show hiro_camp at right2
    show hiro shy3 at right2
    voice audio.hiro_v_keitaro10
    hi "A-Ah, Keitaro... I'm still not used to having you call me pet names...."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha, it's unusual to see you as the one getting flustered now!"

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "And you are cute after all! So I can't help but say it~"

    hide hiro_camp
    hide hiro shy3
    show hiro2_camp at right2
    show hiro2 compassion2 at right2
    voice audio.hiro_v_aww1b
    hi "Aww, Keitaro~ You really are the sweetest."

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Well, I have to treat my boyfriend the best I can after all~"

    hide hiro2_camp
    hide hiro2 compassion2
    show hiro_camp at right2
    show hiro shy3 at right2
    voice audio.hiro_v_hngh1a
    hi "Hngh... Hearing it out loud still sounds so crazy!"

    show keitaro laugh3 at left2
    voice audio.keitaro_v_laugh3
    k "Haha, but we are! We'll have to start doing regular couple things too, you know~"

    show hiro talking1 at right2
    voice audio.hiro_v_surprised1a
    hi "Oh! You mean like going on dates?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree2
    k "Yeah! We can go out to dinner, and go to the movies, and all kinds of other stuff!"

    show hiro excited1 at right2
    voice audio.hiro_v_excited3
    hi "Oh, that sounds fun! I know that even though Mom is still getting better at the hospital with me, we can still do our best to make things work."

    show keitaro_camp_camera at left3
    show keitaro talking1 at left3
    show hiro_camp at right3
    show hiro surprised1 at right3
    with move

    voice audio.keitaro_v_idea1
    k "Oh, I know, Hiro! How about we do a pinky promise again one last time? I wanna show you how much I really mean to hang out with you after camp!"

    show hiro shy1 at right3
    voice audio.hiro_v_keitaro3
    hi "…Ah, Keitaro!"

    show cg_fade at truecenter
    show fx_hiro2 at fx_pos with dissolve

    voice audio.keitaro_v_laugh2
    k "Haha! There we go! Double pinky promise~!"
    k "Now, it’s gonna be twice as strong. "

    voice audio.hiro_v_agree2b
    hi "Right…!"

    voice audio.keitaro_v_well1
    k "For now, let's make our last day at camp with everyone count!"

    voice audio.hiro_v_agree3a
    hi "Okay, Keitaro!"

    hide cg_fade
    hide fx_hiro2
    with dissolve

    if sidequest_seto == True:
        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show hiro_camp at center
        show hiro normal1 at center
        with move

        show seto_camp at right
        show seto_headphone1 at right
        show seto talking3 at right
        with dissolve

        voice audio.seto_vsh15_line1
        s "Hey there, lovebirds! Congrats on being officially together!"

        show keitaro talking2 at left
        voice audio.keitaro_vsh15_line1
        k "O-Oh! Seto!"

        hide hiro_camp
        hide hiro grin1
        show hiro2_camp at center
        show hiro2 talking2 at center
        voice audio.hiro_vsh15_line1
        hi "Hey! How did you know that?"

        show seto laugh1 at right
        voice audio.seto_vsh15_line2
        s "Haha! I knew you guys were into each other from the start! And seeing you two closer than ever now, it looks like you’re finally going out!"

        show hiro2 shy2 at center
        voice audio.hiro_vsh15_line2
        hi "Maaan… Are we really that obvious?"

        show seto laugh2 at right
        voice audio.seto_vsh15_line3
        s "Haha, yup!"

        show keitaro talking2 at left
        voice audio.keitaro_vsh15_line2
        k "A-Anyway, Seto! We weren’t able to ask you yet. Do you have any plans after summer camp?"

        show seto talking1 at right
        voice audio.seto_vsh15_line4
        s "Well, there’s still a few weeks left before the first day of school so I guess I’m gonna be playing video games like usual!"

        show hiro2 confused1 at center
        voice audio.hiro_vsh15_line3
        hi "Speaking of which, did you ever finish that game you were playing back at the beach?"

        show seto talking3 at right
        voice audio.seto_vsh15_line5
        s "Yup! I finished all the main character routes with the best endings possible!"

        voice audio.seto_vsh15_line6
        s "I’m planning to grab the expansion pack and finish that with the rest of my summer vacation!"

        show keitaro amazed1 at left
        voice audio.keitaro_vsh15_line3
        k "Wow! That sounds fun, Seto!"

        show seto talking5 at right
        voice audio.seto_vsh15_line7
        s "If you guys are interested we can still keep in touch after Camp Buddy! You know, we can chat online and play games together! I’m always on!"

        hide hiro2_camp
        hide hiro2 confused1
        show hiro_camp at center
        show hiro excited2 at center
        voice audio.hiro_vsh15_line4
        hi "I’d love to, Seto! Not sure about Keitaro here though. He’s rarely ever online. Heck, he barely even uses his computer!"

        show keitaro annoyed1 at left
        voice audio.keitaro_vsh15_line4
        k "Hey! I can try to be more active on the internet, especially now that I have more friends to talk to!"

        show seto laugh1 at right
        voice audio.seto_vsh15_line8
        s "Haha! I’ll give you guys my Dicksword account ID then! I have a channel where I can introduce you two to my friends there!"

        show keitaro confused3 at left
        voice audio.keitaro_vsh15_line5
        k "Dick… sword?"

        hide hiro_camp
        hide hiro excited2
        show hiro2_camp at center
        show hiro2 talking3 at center
        voice audio.hiro_vsh15_line5
        hi "It’s a messaging app, Keitaro! Just like the one I have in my phone!"

        show seto talking2 at right
        voice audio.seto_vsh15_line9
        s "Oh! And I’ll give my Steamy account here too in case you guys wanna play games together with me!"

        show keitaro talking1 at left
        voice audio.keitaro_vsh15_line6
        k "Thank you so much, Seto! "

        show seto confident2 at right
        voice audio.seto_vsh15_line10
        s "No problem!"

        show seto laugh2 at right
        voice audio.seto_vsh15_line11
        s "You know, going to this camp wasn’t such a bad idea after all."

        show seto shy3 at right
        voice audio.seto_vsh15_line12
        s "Back at home, my family couldn’t get me out of the house no matter how hard they tried. My eyes were always glued to either my computer or my gaming consoles."

        show seto laugh1 at right
        voice audio.seto_vsh15_line13
        s "Thanks to this place, I got to go on fun adventures and made some real-life friends along the way!"

        voice audio.seto_vsh15_line14
        s "That includes you two!"

        show hiro2 compassion2 at center
        voice audio.hiro_vsh15_line6
        hi "Aww, Seto~"

        show seto thinking4 at right
        voice audio.seto_vsh15_line15
        s "I’m not sure if I can attend Camp Buddy again, though. That’ll be up to my parents!"

        voice audio.seto_vsh15_line16
        s "So, make sure to drop me a message if you guys wanna hang out or come over to my place after today, okay?!"

        show keitaro talking1 at left
        voice audio.keitaro_vsh15_line7
        k "Of course, Seto! We’ll be sure to contact you!"

        show seto talking3 at right
        voice audio.seto_vsh15_line17
        s "Cool! Well, I need to go, guys! Felix is waiting for me!"

        hide hiro2_camp
        hide hiro2 compassion2
        show hiro_camp at center
        show hiro talking2 at center
        voice audio.hiro_vsh15_line7
        hi "Seeya, Seto!"

        hide seto_camp
        hide seto_headphone1
        hide seto talking3
        with dissolve

        show keitaro_camp_camera at left2
        show keitaro normal1 at left2
        show hiro_camp at right2
        show hiro talking2 at right2
        with move
    if sidequest_aiden == True:
        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show hiro_camp at center
        show hiro normal1 at center
        with move

        show aiden2_camp at right
        show aiden2 talking1 at right
        with dissolve

        voice audio.aiden_vsh16_line1
        a "Hey there, you two! Enjoying your last day?"

        show keitaro talking1 at left
        voice audio.keitaro_vsh16_line1
        k "Ah! Sir Aiden! Yes, we are!"

        show aiden2 playful4 at right
        voice audio.aiden_vsh16_line2
        a "Hehe~ It looks like you two are finally a ‘thing’ now, huh?"

        voice audio.aiden_vsh16_line3
        a "I’m so proud of you two! I knew you guys would be able to do it!"

        hide hiro_camp
        hide hiro normal1
        show hiro2_camp at center
        show hiro2 talking3 at center
        voice audio.hiro_vsh16_line1
        hi "Well… I owe you a lot for this, bro! If it weren’t for all the advice you gave me, I wouldn’t have had the courage to tell Keitaro!"

        hide aiden2_camp
        hide aiden2 playful4
        show aiden_camp at right
        show aiden grin2 at right
        voice audio.aiden_vsh16_line4
        a "What can I say~ I’m only doing my job as your big brother and scoutmaster!"

        voice audio.aiden_vsh16_line5
        a "I gotta admit though, it was frustrating to see you two holding back your feelings for each other!"

        hide keitaro_camp_camera
        hide keitaro talking1
        show keitaro2_camp_camera at left
        show keitaro2 confused2 at left
        voice audio.keitaro_vsh16_line2
        k "Ahh… I’m really sorry for all that trouble, Sir Aiden…"

        show aiden confident2 at right
        voice audio.aiden_vsh16_line6
        a "No problem! What’s important is that you two are finally a couple now! Ahh~ I really feel like a cupid hitting the bull’s eye!"

        hide keitaro2_camp_camera
        hide keitaro2 confused2
        show keitaro_camp_camera at left
        show keitaro talking1 at left
        voice audio.keitaro_vsh16_line3
        k "Thank you so much for taking care of us all this time, Sir Aiden…"

        hide aiden_camp
        hide aiden confident2
        show aiden2_camp at right
        show aiden2 thinking5 at right
        voice audio.aiden_vsh16_line7
        a "Enough with the formalities, why don’t you start calling me Bro-Aiden too?!"

        show keitaro excited2 at left
        voice audio.keitaro_vsh16_line4
        k "O-Oh! I’d love to! I don’t have a big brother after all!"

        voice audio.keitaro_vsh16_line5
        k "Thank you again, big bro!"

        show aiden2 compassion2 at right
        voice audio.aiden_vsh16_line8
        a "Aww~ I’m gonna miss you two so bad… Especially you, my little chef!"

        voice audio.aiden_vsh16_line9
        a "Kitchen work is gonna be a lot tougher without you around."

        show hiro2 sad2 at center
        voice audio.hiro_vsh16_line2
        hi "I don’t know if I’ll be able to enroll here again, bro. I have to take care of my mom."

        voice audio.hiro_vsh16_line3
        hi "Though I’m gonna miss all the yummy food you’ve been cooking for us… I’m not gonna forget all the new recipes I’ve learned from you!"

        show aiden2 talking2 at right
        voice audio.aiden_vsh16_line10
        a "Oh! That reminds me! I made a little present for you!"

        a "*hands Hiro a notebook*"

        hide hiro2_camp
        hide hiro2 sad2
        show hiro_camp at center
        show hiro surprised1 at center
        voice audio.hiro_vsh16_line4
        hi "W-Wah..! This is…"

        show aiden2 amazed1 at right
        voice audio.aiden_vsh16_line11
        a "That’s right, little chef! I’m giving you my personal recipe collection!"

        voice audio.aiden_vsh16_line12
        a "I updated it last night with a lot of new healthy recipes you can cook for your mom! "

        hide aiden2_camp
        hide aiden2 amazed1
        show aiden_camp at right
        show aiden grin2 at right
        voice audio.aiden_vsh16_line13
        a "You’re gonna be using a lot of medicinal herbs in these hearty dishes so you can help speed up her recovery!"

        show hiro amazed1 at center
        voice audio.hiro_vsh16_line5
        hi "Oh wow! Just reading through this is making my mouth water! Thank you so much, bro!"

        show aiden grin1 at right
        voice audio.aiden_vsh16_line14
        a "No problem, Hiro! Make sure your mom gets better so I can see you again next summer!"

        show hiro talking1 at center
        voice audio.hiro_vsh16_line6
        hi "I’ll do my best!"

        hide aiden_camp
        hide aiden grin1
        show aiden2_camp at right
        show aiden2 talking1 at right
        voice audio.aiden_vsh16_line15
        a "I’ll be expecting that, okay?! I’ll be here waiting!"

        show keitaro talking2 at left
        voice audio.keitaro_vsh16_line6
        k "Oh, does that mean you’re gonna be working here full-time, big bro?"

        show aiden2 confident2 at right
        voice audio.aiden_vsh16_line16
        a "Yep! I’ve been promoted to scoutmaster, remember?"

        show keitaro confused3 at left
        voice audio.keitaro_vsh16_line7
        k "But what about your plans to continue college, big bro? I remember you telling me at the start that was the reason you were working here."

        show aiden2 playful4 at right
        voice audio.aiden_vsh16_line17
        a "Hehe~! A few years ago, when I applied for a job in this camp, all I wanted was to save enough money to get that sweet ‘sports and recreation’ degree!"

        voice audio.aiden_vsh16_line18
        a "I actually saved more than enough for it already, but when I look at myself, where I am today…"

        show aiden2 laugh1 at right
        voice audio.aiden_vsh16_line19
        a "I already feel so fulfilled as a helper, and now, as a scoutmaster here at Camp Buddy."

        voice audio.aiden_vsh16_line20
        a "And that degree I’m trying to get? I’m already doing WAY more than that here!"

        show keitaro normal1 at left
        voice audio.keitaro_vsh16_line8
        k "Oh yeah…! That makes sense!"

        show aiden2 thinking5 at right
        voice audio.aiden_vsh16_line21
        a "Well… A part of me still wants to get that degree to be a legitimate pro! All the cool stuff I’d learn would be helpful for Camp Buddy too!"

        show aiden2 talking1 at right
        voice audio.aiden_vsh16_line22
        a "I’m not sure if I should continue studying or focus on helping the camp first, though."

        voice audio.aiden_vsh16_line23
        a "Either way, it will all depend on what I decide!"

        show aiden2 sigh3 at right
        voice audio.aiden_vsh16_line24
        a "*sigh* Being an adult really sucks…"

        show hiro laugh3 at center
        voice audio.hiro_vsh16_line7
        hi "Haha! You said it, bro!"

        show aiden2 laugh1 at right
        voice audio.aiden_vsh16_line25
        a "That’s why you two shouldn’t rush things! The relationship you have now is only a brand-new starting point for what comes ahead in life!"

        show keitaro talking1 at left
        voice audio.keitaro_vsh16_line9
        k "We’ll be sure to remember all the advice you’ve given us, big bro!"

        show aiden2 laugh2 at right
        voice audio.aiden_vsh16_line26
        a "Hahaha! You’re making me sound like a wise old man!"

        hide aiden2_camp
        hide aiden2 laugh2
        show aiden_camp at right
        show aiden talking3 at right
        voice audio.aiden_vsh16_line27
        a "Anyways~ I’ve gotta get our campfire dinner ready! "

        show aiden talking1 at right
        voice audio.aiden_vsh16_line28
        a "Hope to see you two again!"

        hide aiden_camp
        hide aiden talking1
        with dissolve

        show keitaro_camp_camera at left2
        show keitaro normal1 at left2
        show hiro_camp at right2
        show hiro normal1 at right2
        with move
    if sidequest_yoichi == True:
        show keitaro_camp_camera at p5_1
        show keitaro normal1 at p5_1
        show hiro_camp at p5_2
        show hiro normal1 at p5_2
        with move

        show yoichi2_camp at p5_5
        show yoichi2 normal2 at p5_5
        with dissolve

        yi "..."

        show keitaro talking2 at p5_1
        voice audio.keitaro_vsh17_line1
        k "Oh, Hiro! Isn’t that Yoichi standing over there?"

        hide hiro_camp
        hide hiro normal1
        show hiro2_camp at p5_2
        show hiro2 confused2 at p5_2
        voice audio.hiro_vsh17_line1
        hi "That’s weird. Why is he alone?"

        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show hiro2_camp at center
        show hiro2 confused2 at center
        show yoichi2_camp at right
        show yoichi2 normal2 at right
        with move

        hide hiro2_camp
        hide hiro2 confused2
        show hiro_camp at center
        show hiro talking1 at center
        voice audio.hiro_vsh17_line2
        hi "Hey, Wolfboy! Why are you staring blankly into space like that?!"

        show yoichi2 angry3 at right
        voice audio.yoichi_vsh17_line1
        yi "Shut up. I’m fine."

        show hiro playful2 at center
        voice audio.hiro_vsh17_line3
        hi "Hehe~ Looks like someone’s really going to miss me after camp!"

        show keitaro compassion1 at left
        voice audio.keitaro_vsh17_line2
        k "Don’t worry! We’ll see each other again, Yoichi! And who knows? Maybe next year we’ll all be together again for the whole summer!"

        show yoichi2 angry1 at right
        voice audio.yoichi_vsh17_line2
        yi "That’s the thing, stupid! It’s gonna be a whole year that I’m stuck with Sheriff Brokeback, Crazy lady, the old geezer and that Dynamite!"

        voice audio.yoichi_vsh17_line3
        yi "And you guys aren’t even sure if you’ll enroll again either!"

        show hiro compassion2 at center
        voice audio.hiro_vsh17_line4
        hi "Come on, Wolfboy! It’s not like you to be saying gloomy stuff like this!"

        show yoichi2 angry3 at right
        voice audio.yoichi_vsh17_line4
        yi "I can't help it! Being here with you guys was the best thing that's ever happened to me! And I know you all feel the same way..."

        hide yoichi2_camp
        hide yoichi2 angry3
        show yoichi_camp at right
        show yoichi talking4 at right
        voice audio.yoichi_vsh17_line5
        yi "Look! What I’m trying to say is just… the exact same stuff you did, Hiro."

        voice audio.yoichi_vsh17_line6
        yi "I’m really going to miss you two. A-And everyone else too..!"

        hide keitaro_camp_camera
        hide keitaro confident4
        show keitaro2_camp_camera at left
        show keitaro2 compassion3 at left
        voice audio.keitaro_vsh17_line3
        k "Aww~ That’s so sweet coming from you, Yoichi…"

        show hiro surprised3 at center
        voice audio.hiro_vsh17_line5
        hi "What the hell?! Did you just call me by my name?! Being nice doesn’t fit you at all, Yoichi!"

        hide yoichi_camp
        hide yoichi talking4
        show yoichi2_camp at right
        show yoichi2 annoyed1 at right
        voice audio.yoichi_vsh17_line7
        yi "Stupid! You just called me by my name too!"

        show hiro pain3 at center
        voice audio.hiro_vsh17_line6
        hi "Eww! Eww! Eww!"

        hide keitaro2_camp_camera
        hide keitaro2 compassion3
        show keitaro_camp_camera at left
        show keitaro laugh1 at left
        voice audio.keitaro_vsh17_line4
        k "Hahaha! "

        show yoichi2 angry2 at right
        voice audio.yoichi_vsh17_line8
        yi "Hmph! And it’s so annoying to see you two all lovey-dovey with that couple shit now!"

        show hiro playful3 at center
        voice audio.hiro_vsh17_line7
        hi "Hehe~ Are you jealous, Yoichi?"

        hide yoichi2_camp
        hide yoichi2 angry2
        show yoichi_camp at right
        show yoichi angry1 at right
        voice audio.yoichi_vsh17_line9
        yi "Not in a million years, Hiro! If there’s anyone who’s a jealous prick here, it’s you!"

        hide hiro_camp
        hide hiro pain3
        show hiro2_camp at center
        show hiro2 talking2 at center
        voice audio.hiro_vsh17_line8
        hi "Well, that WAS true! It’s thanks to you whacking some sense into me that I’m not anymore, though!"

        show yoichi angry3 at right
        voice audio.yoichi_vsh17_line10
        yi "Don’t worry, it wasn’t just you! I did the same for Keitaro with all that dense-dense-revolution shit he was pulling all the time too."

        show keitaro panic2 at left
        voice audio.keitaro_vsh17_line5
        k "A-Ahh… I’m so sorry about that, Yoichi."

        hide yoichi_camp
        hide yoichi angry3
        show yoichi2_camp at right
        show yoichi2 talking4 at right
        voice audio.yoichi_vsh17_line11
        yi "Meh~! In the end, everything turned out like you both hoped for, didn’t it? So, just enjoy it!"

        hide hiro2_camp
        hide hiro2 talking2
        show hiro_camp at center
        show hiro compassion2 at center
        voice audio.hiro_vsh17_line9
        hi "Aww~ Yoichi really cares about us~ Come here. Let me give you a hug!"

        show cg_fade at truecenter
        show fx_hiro_sidequest_yoichi at fx_pos with dissolve

        voice audio.yoichi_vsh17_line12
        yi "GAH! Don’t touch me! Get away from me, you freak!"

        hide cg_fade
        hide fx_hiro_sidequest_yoichi
        with dissolve

        show yoichi2_camp at p5_5
        show yoichi2 angry1 at p5_5
        with move

        voice audio.yoichi_vsh17_line13
        yi "Screw this! I didn’t come here to get mooshy-smoochy with you two!"

        voice audio.yoichi_vsh17_line14
        yi "Oi, Hiro! You and your boyfriend better come back here next year or else I’ll frikking barge into your house and drag you back here myself!"

        hide yoichi2_camp
        hide yoichi2 angry1
        with dissolve

        show keitaro_camp_camera at left2
        show keitaro laugh1 at left2
        show hiro_camp at right2
        show hiro normal1 at right2
        with move

        voice audio.keitaro_vsh17_line7
        k "Hahaha! Looks like Yoichi really wants us back here next year, huh?"

        show hiro talking2 at right2
        voice audio.hiro_vsh17_line10
        hi "Ahh~ I won't lie, though... I'm gonna miss that stupid Wolfboy the most when we leave camp!"

        show keitaro normal1 at left2
        show hiro normal1 at right2
    if sidequest_yuri == True:
        show keitaro_camp_camera at left
        show keitaro surprised1 at left
        show hiro_camp at center
        show hiro surprised1 at center
        with move

        show yuri2_camp_cap at right
        show yuri2 fangirl14 at right
        with dissolve

        voice audio.yuri_v_heavybreathing3
        voice audio.yuri_vsh18_line1
        yu "Ha… haa… haaa…!"

        hide keitaro_camp_camera
        hide keitaro surprised1
        show keitaro2_camp_camera at left
        show keitaro2 confused3 at left
        voice audio.keitaro_vsh18_line1
        k "Scoutmaster Yuri..?"

        show yuri2 fangirl11 at right
        voice audio.yuri_vsh18_line2
        yu "I… I have to know…"

        hide hiro_camp
        hide hiro surprised1
        show hiro2_camp at center
        show hiro2 awkward4 at center
        voice audio.hiro_vsh18_line1
        hi "K-Keitaro… I have a bad feeling about this… M-Maybe it’s a good idea if we leav-"

        show yuri2 fangirl1 at right
        voice audio.yuri_vsh18_line3
        yu "NO!!! STAY WHERE YOU ARE!!!" with vpunch

        voice audio.yuri_vsh18_line4
        yu "I… Is.. Is… Is it true that you two are official now?!"

        hide hiro2_camp
        hide hiro2 awkward4
        show hiro_camp_blush1 at center
        show hiro panic2 at center
        voice audio.hiro_vsh18_line2
        hi "W-Who told you that, Ms. Yuri?!"

        show yuri2 fangirl2 at right
        voice audio.yuri_vsh18_line5
        yu "NEVERMIND WHO TOLD ME! IS IT TRUE?!"

        hide keitaro2_camp_camera
        hide keitaro2 confused3
        show keitaro2_camp_camera_blush1 at left
        show keitaro2 confused3 at left
        voice audio.keitaro_vsh18_line2
        k "Well…"

        show yuri2 fangirl9 at right
        voice audio.yuri_vsh18_line6
        yu "KYAAA!!! My OTP is canon! This is a fujoshi’s dream come true!!!"

        hide hiro_camp_blush1
        hide hiro panic2
        show hiro2_camp at center
        show hiro2 confused1 at center
        voice audio.hiro_vsh18_line3
        hi "Fu-Fu.. what now?"

        show yuri2 fangirl2 at right
        voice audio.yuri_vsh18_line7
        yu "Why didn’t you tell me sooner?! All those days! Wasted!"

        voice audio.yuri_vsh18_line8
        yu "I could’ve gathered a lot of material from a real-life BL scenario!"

        show yuri2 fangirl10 at right
        voice audio.yuri_vsh18_line9
        yu "How long have you two been official?! Tell me every juicy detail!"

        show keitaro2 thinking1 at left
        voice audio.keitaro_vsh18_line3
        k "U-Umm… It’s a long story…"

        show yuri2 jizz1 at right
        voice audio.yuri_vsh18_line10
        yu "There’s no doubt you two have already done it here in the camp! Don’t you dare lie to me!"

        hide hiro2_camp
        hide hiro2 confused1
        show hiro_camp_blush1 at center
        show hiro panic1 at center
        voice audio.hiro_vsh18_line4
        hi "W-Whaaa…"

        show yuri2 jizz3 at right
        voice audio.yuri_vsh18_line11
        yu "There are so many places here you could get it on! So come on, tell me! Did you two do it in the cabin? The bathroom? The kitchen?! IN PUBLIC?!"

        show yuri2 fangirl8 at right
        voice audio.yuri_vsh18_line12a
        yu "In most fanfics I’ve read, the childhood friends always ended in a cold and bitter relationship because they were too afraid to ruin the friendship they had!"

        voice audio.yuri_vsh18_line12b
        yu "In doing so, held nothing but unrequited love for the rest of their lives!"

        voice audio.yuri_vsh18_line13
        yu "That’s why I can’t believe it was a good ending in your cases! How did Hiro manage to get out of the friendzone?!"

        show yuri2 fangirl1 at right
        voice audio.yuri_vsh18_line14
        yu "It's just too good to be true! I won’t accept it until I see some proof!!!"

        hide keitaro2_camp_camera_blush1
        hide keitaro2 thinking1
        show keitaro_camp_camera at left
        show keitaro playful1 at left
        voice audio.keitaro_vsh18_line4
        k "Hmm… Proof, huh…?"

        show cg_fade at truecenter
        show fx_hiro_sidequest_yuri at fx_pos with dissolve

        voice audio.yuri_vsh18_line15
        yu "KYAHHHH! They're kissing right in front of me!!"

        voice audio.hiro_vsh18_line5
        hi "K-Keitaro! T-This is embarrassing...."

        voice audio.yuri_vsh18_line16
        yu "S-Such.... Pure... LOVE... It's too much!!"

        hide cg_fade
        hide fx_hiro_sidequest_yuri
        with dissolve

        show keitaro_camp_camera at p4_1
        show keitaro surprised1 at p4_1
        show hiro_camp_blush1 at p4_2
        show hiro panic1 at p4_2
        show yuri2_camp_cap at p4_3
        show yuri2 fangirl8 at p4_3
        with move

        show yoshinori2_camp at p4_4
        show yoshinori2 angry4 at p4_4
        with dissolve

        voice audio.yoshinori_vsh18_line1
        yo "Y-Yuri!"

        show yuri2 fangirl2 at p4_3
        voice audio.yuri_vsh18_line17
        yu "WHAT?! Don’t interrupt me! I’m having a very important conversation! This means the world to me!"

        show yoshinori2 angry2 at p4_4
        voice audio.yoshinori_vsh18_line2
        yo "Calm down. Why do you always get triggered like this when you’re around these two?"

        show yuri2 fangirl11 at p4_3
        voice audio.yuri_vsh18_line18
        yu "CALM DOWN?! CALM DOWN?!!?!?! I’M PERFECTLY FUCKING CALM!!!!"
        yu "*twitches*"

        hide yuri2_camp_cap
        hide yuri2 fangirl11
        with moveoutbottom

        yu "*faints*"

        hide yoshinori2_camp
        hide yoshinori2 angry2
        show yoshinori_camp at p4_4
        show yoshinori sigh1 at p4_4
        voice audio.yoshinori_vsh18_line3
        yo "*sigh* This is exactly what happened when she first met the two of you."

        hide hiro_camp_blush1
        hide hiro panic1
        show hiro2_camp at p4_2
        show hiro2 compassion3 at p4_2
        voice audio.hiro_vsh18_line6
        hi "I-It’s alright, Scoutmaster Yoshi. We’ve kinda accepted Ms. Yuri for all she is by now."

        show keitaro laugh2 at p4_1
        voice audio.keitaro_vsh18_line5
        k "Scoutmaster Yuri has always been watching the two of us during our stay here anyway…"

        show yoshinori talking1 at p4_4
        voice audio.yoshinori_vsh18_line4
        yo "That’s right, Keitaro! I’m sure Yuri here is just overwhelmed with happiness to find out that you two are finally together."

        hide hiro2_camp
        hide hiro2 compassion3
        show hiro_camp at p4_2
        show hiro panic2 at p4_2
        voice audio.hiro_vsh18_line7
        hi "Whaaat?! Even you, Scoutmaster Yoshi? You already know about me and Keitaro?!"

        show yoshinori talking2 at p4_4
        voice audio.yoshinori_vsh18_line5
        yo "Of course! I’m the father figure of this camp after all! So, this is all just as important to me!"

        voice audio.yoshinori_vsh18_line6
        yo "I might as well give you two some relationship advice while I’m at it!"

        show keitaro panic1 at p4_1
        voice audio.keitaro_vsh18_line6
        k "I-It’s okay, Scoutmaster Yoshi! I’m sure you’re busy with--"

        show yoshinori angry2 at p4_4
        voice audio.yoshinori_vsh18_line7
        yo "Ahem!"

        hide hiro_camp
        hide hiro panic2
        show hiro2_camp at p4_2
        show hiro2 sigh3 at p4_2
        voice audio.hiro_vsh18_line8
        hi "Uhh… Here we go again…"

        show yoshinori talking3 at p4_4
        voice audio.yoshinori_vsh18_line8
        yo "Relationships aren’t something to be taken so lightly! At some point, you may find yourselves in a slump the moment things don’t go the way you expect!"

        voice audio.yoshinori_vsh18_line9
        yo "But don’t worry! The conflicts you two encounter will serve as opportunities that allow the relationship to grow deeper!"

        hide yoshinori_camp
        hide yoshinori talking3
        show yoshinori2_camp at p4_4
        show yoshinori2 talking2 at p4_4
        voice audio.yoshinori_vsh18_line10
        yo "As long as you face all of life’s challenges together, your relationship and love for each other will endure! "

        voice audio.yoshinori_vsh18_line11
        yo "And that is my personal advice for the two of you! "

        show hiro2 tired1 at p4_2
        voice audio.hiro_vsh18_line9
        hi "Whew! That was a mouthful, Scoutmaster Yoshi! I guess some things really don’t change, huh?"

        hide yoshinori2_camp
        hide yoshinori2 talking2
        show yoshinori_camp at p4_4
        show yoshinori laugh1 at p4_4
        voice audio.yoshinori_vsh18_line12
        yo "Hahaha! The only difference this time is that you’ve actually given me your attention."

        show keitaro talking1 at p4_1
        voice audio.keitaro_vsh18_line7
        k "Thank you so much for giving us your advice, Scoutmaster Yoshi! We’ll be sure to remember everything you taught us!"

        show hiro2 angry1 at p4_2
        voice audio.hiro_vsh18_line10
        hi "Heeyyy, Keitaro! You’re starting to sound like Scoutmaster Yoshi!"

        show yoshinori laugh2 at p4_4
        voice audio.yoshinori_vsh18_line13
        yo "Oh, who knows? Maybe Keitaro will take over as an actual scoutmaster one day! Hahaha!"

        show yoshinori talking1 at p4_4
        voice audio.yoshinori_vsh18_line14
        yo "Anyway, boys! It’s already time to gather up around the campfire! Everything is all set up!"

        hide yoshinori_camp
        hide yoshinori talking1
        show yoshinori2_camp at p4_4
        show yoshinori2 talking2 at p4_4
        voice audio.yoshinori_vsh18_line15
        yo "I hope you two can excuse Yuri's behavior one last time. I'll just carry her somewhere nearby so she can rest. You two may go on ahead!"
    if sidequest_yuri == False:
        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show hiro_camp at center
        show hiro normal1 at center
        with move

        show yoshinori_camp at right
        show yoshinori talking1 at right
        with dissolve

        voice audio.yoshinori_v_campers1c
        yo "Hey there, you two! It’s already to time to gather up around the campfire! Everything is all set up!"

        hide yoshinori_camp
        hide yoshinori talking1
        show yoshinori2_camp at p4_4
        show yoshinori2 talking2 at p4_4
        voice audio.yoshinori_v_confident1
        yo "Follow me!"

    scene cg black with fade
    k "{i}As soon as Scoutmaster Yoshi gathered everyone for dinner, our night turned into a huge party.{/i}"
    k "{i}Everyone was having fun, playing games and enjoying food, and talking about all the good times we shared together here at Camp Buddy. {/i}"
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

    show natsumi_camp at p5_1
    show natsumi smile1 at p5_1
    show hunter_camp_cap at p5_2
    show hunter smile1 at p5_2
    show keitaro_camp_camera at p5_3
    show keitaro smile1 at p5_3
    show hiro_camp at p5_4
    show hiro tired2 at p5_4
    show yoichi_camp at p5_5
    show yoichi smile1 at p5_5
    voice audio.hiro_v_relief4
    hi "Fwaah… I’m so full…"

    show hunter compassion2 at p5_2
    voice audio.hunter_v_agree4d1
    hu "Me too… I can’t believe we ran out of marshmallows…"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh2
    n "Haha! That’s because Yoichi here ate around five bags of them! "

    show yoichi annoyed6 at p5_5
    voice audio.yoichi_v_annoyed1
    yi "Psh! Says the guy who kept serving me and everyone food!"

    show keitaro compassion3 at p5_3
    voice audio.keitaro_v_aww1
    k "Isn’t this exactly like our first outdoor camping trip together?"

    show hiro laugh1 at p5_4
    voice audio.hiro_v_agree1
    hi "Haha! Yeah, you’re right! Except this time Keitaro was taking photos like crazy!"

    hide keitaro_camp_camera
    hide keitaro compassion3
    show keitaro2_camp_camera at p5_3
    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_agree2
    k "My camera’s battery is almost empty, and I only have one roll of film left after all the pictures I took tonight!"

    show natsumi_camp at p8_1a
    show natsumi laugh1 at p8_1a
    show hunter_camp_cap at p8_2a
    show hunter shy1 at p8_2a
    show keitaro2_camp_camera at p8_3a
    show keitaro2 talking2 at p8_3a
    show hiro_camp at p8_4a
    show hiro laugh1 at p8_4a
    show yoichi_camp at p8_5a
    show yoichi annoyed6 at p8_5a
    with move

    show lee_camp at p8_6a
    show lee normal1 at p8_6a
    show taiga3_camp at p8_7a
    show taiga talking5 at p8_7a
    show eduard_camp at p8_8a
    show eduard normal2 at p8_8a
    with dissolve

    voice audio.taiga2_v_laugh2a
    t "You’re gonna need another journal for all those new pictures then, Keitaro!"

    hide keitaro2_camp_camera
    hide keitaro2 talking2
    show keitaro_camp_camera at p8_3a
    show keitaro laugh1 at p8_3a
    voice audio.keitaro_v_laugh1
    k "Haha! You’re right, Taiga! It was just so fun getting to hang out with you guys."

    show natsumi_camp at p10_3a
    show natsumi laugh1 at p10_3a
    show hunter_camp_cap at p10_4a
    show hunter shy1 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro laugh1 at p10_5a
    show hiro_camp at p10_6a
    show hiro laugh1 at p10_6a
    show yoichi_camp at p10_7a
    show yoichi annoyed4 at p10_7a
    show lee_camp at p10_8a
    show lee normal1 at p10_8a
    show taiga3_camp at p10_9a
    show taiga talking5 at p10_9a
    show eduard_camp at p10_10a
    show eduard normal2 at p10_10a
    with move

    show felix_camp at p10_1a
    show felix normal1 at p10_1a
    show seto_camp at p10_2a
    show seto_headphone1 at p10_2a
    show seto talking3 at p10_2a
    with dissolve

    voice audio.seto_v_laugh2a
    s "Hehe~ It was pretty good while it lasted, huh?"

    show felix laugh2 at p10_1a
    voice audio.felix_v_agree1a
    f "I have no regrets about joining this camp."

    show keitaro sigh2 at p10_5a
    voice audio.keitaro_v_sigh5
    k "*sigh* I can’t believe this really is our last night together at Camp Buddy…"

    show seto talking1 at p10_2a
    voice audio.seto_v_conjunction3a
    s "I know this sounds corny, but I can say for sure this was the best summer I’ve ever had."

    show felix talking4 at p10_1a
    voice audio.felix_v_laugh1b
    f "If it weren’t for this place, I wouldn’t have met all of you…"

    show lee talking3 at p10_8a
    voice audio.lee_v_agree2a
    l "Precisely! I have never experienced such companionship until today!"

    show eduard compassion3 at p10_10a
    voice audio.eduard_v_celebrate5a
    e "Only in here have I felt accepted for everything that I am."

    show taiga smile2 at p10_9a
    voice audio.taiga2_v_agree3a
    t "Even if things started out really bumpy, it all turned out better than I could ever have hoped for."

    show natsumi compassion2 at p10_3a
    voice audio.natsumi_v_everyone1b
    n "This is where I really belong… A place where everyone appreciates and cares for each other…"

    show hunter smile1 at p10_4a
    voice audio.hunter_v_gratitude1
    hu "I can’t help but be grateful for all the friends I’ve made here."

    hide yoichi_camp
    hide yoichi annoyed6
    show yoichi2_camp at p10_7a
    show yoichi2 compassion5 at p10_7a
    voice audio.yoichi_v_sigh3
    yi "So, this is what it feels like to have a real family…"

    show hiro compassion2 at p10_6a
    voice audio.hiro_v_agree4e
    hi "We’ve gone through so much together. And it all made us grow for the better."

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
    hide keitaro_camp_camera
    hide keitaro compassion3
    hide hiro_camp
    hide hiro compassion2
    hide yoichi2_camp
    hide yoichi2 compassion5
    hide lee_camp
    hide lee talking3
    hide taiga3_camp
    hide taiga smile2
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

    show goro talking3 at p4_3
    voice audio.goro_v_conjunction3a
    g "Everyone’s desire to keep this home alive, were all discovered by our investor through Keitaro’s journal. "

    hide goro_camp
    hide goro talking3
    show goro2_camp at p4_3
    show goro2 talking2 at p4_3
    voice audio.goro_v_keitaro6f
    g "Mr. Nagame. I believe this belongs to you."

    show cg_fade at truecenter
    show fx_newjournal at fx_pos with Dissolve(0.25)
    k "!!!"

    voice audio.hiro_v_amazed3
    hi "This is so unreal, Keitaro!"

    voice audio.hunter_v_amazed1
    hu "I... I can’t believe it either…"

    voice audio.natsumi_v_celebrate1
    n "I can’t get over the fact that Camp Buddy has finally found a sponsor...!"

    voice audio.yoichi_v_impressed2
    yi "Not only that, Keitaro here is gonna be popular too! Haha!"

    voice audio.taiga2_v_impressed2b
    t "That’s really great news..!"

    hide cg_fade
    hide fx_newjournal
    hide aiden2_camp
    hide aiden2 laugh2
    hide yoshinori_camp
    hide yoshinori laugh1
    hide goro2_camp
    hide goro2 talking2
    hide yuri_camp_cap
    hide yuri talking1
    with dissolve

    show felix_camp at p10_1a
    show felix surprised1 at p10_1a
    show seto_camp at p10_2a
    show seto_headphone1 at p10_2a
    show seto surprised1 at p10_2a
    show natsumi_camp at p10_3a
    show natsumi amazed1 at p10_3a
    show hunter_camp_cap at p10_4a
    show hunter amazed1 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro amazed1 at p10_5a
    show hiro_camp at p10_6a
    show hiro excited1 at p10_6a
    show yoichi_camp at p10_7a
    show yoichi smile1 at p10_7a
    show lee_camp at p10_8a
    show lee smile1 at p10_8a
    show taiga3_camp at p10_9a
    show taiga grin1 at p10_9a
    show eduard_camp at p10_10a
    show eduard surprised2 at p10_10a
    with dissolve

    voice audio.eduard_v_omg2
    e "Just how did this happen?!"

    show lee thinking2 at p10_8a
    voice audio.lee_v_thinking3a1
    l "Hold on… Isn’t Clermont Felix’s family name?"

    show seto surprised1 at p10_2a
    voice audio.seto_v_surprised3a
    s "O-Oh! That’s right! Don’t tell me it was your dad who invested in Camp Buddy, Felix?!"

    show felix confused2 at p10_1a
    voice audio.felix_v_conjunction2c
    f "I-I didn’t know he already did it… I only had him visit the camp yesterday to see if it could be sponsored…"
    f "He didn’t tell me he actually went through with it… I can’t believe that my dad has already read through Keitaro’s journal."

    show taiga excited1 at p10_9a
    voice audio.taiga2_v_keitaro6a
    t "Keitaro, you saved the camp..!"

    show keitaro compassion3 at p10_5a
    voice audio.keitaro_v_well2
    k "That journal was something that all of us made."
    k "It’s all thanks to the great memories we’ve shared together!"

    hide felix_camp
    hide felix confused2
    hide seto_camp
    hide seto_headphone1
    hide seto surprised1
    hide natsumi_camp
    hide natsumi amazed1
    hide hunter_camp_cap
    hide hunter amazed1
    hide keitaro_camp_camera
    hide keitaro compassion3
    hide hiro_camp
    hide hiro excited1
    hide yoichi_camp
    hide yoichi smile1
    hide lee_camp
    hide lee thinking2
    hide taiga3_camp
    hide taiga grin2
    hide eduard_camp
    hide eduard surprised2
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

    show yoshinori talking1 at p4_2

    yo "We were sent a letter requesting the author’s approval. "

    voice audio.yoshinori_v_keitaro5
    yo "So what do you say, Keitaro?"

    show aiden2_camp at p5_1
    show aiden2 normal1 at p5_1
    show yoshinori_camp at p5_2
    show yoshinori talking1 at p5_2
    show goro_camp at p5_4
    show goro normal2 at p5_4
    show yuri_camp_cap at p5_5
    show yuri compassion2 at p5_5
    with move

    show keitaro_camp_camera at p5_3
    show keitaro excited1 at p5_3
    with dissolve

    voice audio.keitaro_v_yessir1a
    k "I say yes, sir! I want the world to know that Camp Buddy is an amazing home for everyone!"

    show yoshinori smile1 at p5_2
    voice audio.yoshinori_v_impressed5c
    yo "You really are an amazing person, Keitaro."

    hide yoshinori_camp
    hide yoshinori smile1
    show yoshinori2_camp at p5_2
    show yoshinori2 talking1 at p5_2
    voice audio.yoshinori_v_gratitude1
    yo "I want to express my sincere gratitude for reminding your scoutmasters and showing your fellow campers what this place is truly about."

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p5_2
    show yoshinori laugh1 at p5_2
    voice audio.yoshinori_v_campfire1b
    yo "To celebrate this last moment and lighten your spirits up, how about we gather around once more and have a little campfire song?"

    show yoshinori laugh2 at p5_2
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

    voice audio.keitaro_vsh19_line1
    k "{i}(I’ve come a long way since I joined Camp Buddy with Hiro.){/i}"
    voice audio.keitaro_vsh19_line2
    k "{i}(Remembering all of the events that happened during my stay here… it all feels just like yesterday.){/i}"
    voice audio.keitaro_vsh19_line3
    k "{i}(Making new friends… Going out on adventures… Doing exciting camp activities… Celebrating and partying like a big family…){/i}"
    voice audio.keitaro_vsh19_line4
    k "{i}(Even through those challenging times and moments when we misunderstood each other, Hiro was always by my side.){/i}"
    voice audio.keitaro_vsh19_line5
    k "{i}(To think that our relationship would reach a point where we would confess our love for each other…){/i}"
    voice audio.keitaro_vsh19_line6
    k "{i}(It’s amazing what can happen in such a short period of time.){/i}"
    voice audio.keitaro_vsh19_line7
    k "{i}(I used to feel afraid when I thought that I could forget all of these things in the future…){/i}"

    voice audio.keitaro_vsh19_line8
    k "{i}(But this place has made me realize that what's truly important, is enjoying every moment to the fullest with people you love and care for.){/i}"

    voice audio.keitaro_vsh19_line9
    k "{i}(Even without all the pictures I've taken, I don't think I can ever forget everything that's happened.){/i}"
    voice audio.keitaro_vsh19_line10
    k "{i}(I know that all of the memories I’ve shared with Hiro and everyone else at Camp Buddy will always be in my heart!){/i}"
    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)
    voice audio.keitaro_vsh19_line11
    k "{i}It feels bittersweet to say goodbye to everyone. Especially to Hiro.{/i}"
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

    $ after_credits = "day341_hiroge"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
