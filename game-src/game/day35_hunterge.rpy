label day35_hunterge:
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

    show keitaro_sleep at right2
    show keitaro talking1 at right2
    with move

    show hunter_sleep at left2
    show hunter smile1 at left2
    voice audio.hunter_v_greeting1
    hu "Good morning, Keitaro!"

    show hunter_sleep at p4_2
    show hunter smile1 at p4_2
    show keitaro_sleep at p4_3
    show keitaro normal1 at p4_3
    with move

    show natsumi_sleep at p4_1
    show natsumi surprised2 at p4_1
    show hiro_sleep at p4_4
    show hiro normal1 at p4_4
    with dissolve

    voice audio.natsumi_v_surprised1
    n "Oh! Looks like you two are awake as well!"

    show hiro talking2 at p4_4
    voice audio.hiro_v_laugh2
    hi "Hehe~ It can’t be helped, Natsumi. This is our last day at camp after all."

    show hiro_sleep at p5_4
    show hiro normal1 at p5_4
    show keitaro_sleep at p5_3
    show keitaro normal1 at p5_3
    show natsumi_sleep at p5_1
    show natsumi surprised2 at p5_1
    show hunter_sleep at p5_2
    show hunter smile1 at p5_2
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
    n "Hahaha! Yoichi is really surprising me today!"

    voice audio.hunter_v_laugh2
    hu "I guess he’s just as excited as us."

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
    yi "Hah! Yeah! The one where they shoo everyone back home once it's all over? "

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

    hide hunter2_camp_cap
    hide hunter2 surprised1
    show hunter_camp_cap at p8_4a
    show hunter confused1 at p8_4a
    voice audio.hunter_v_confused1
    hu "Away from the camp? You mean like a camping trip?"

    show natsumi confused1 at p8_1a
    voice audio.natsumi_v_confused1b
    n "That doesn’t sound right… The scoutmasters usually tell us ahead of time if we’re going on an outdoor camping trip to give us time to prepare."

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
    show hunter_camp_cap at p10_6a
    show hunter surprised1 at p10_6a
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
    voice audio.eduard_v_keitaro3
    e "Yoohoo, Keitaro~ Your model’s over here!"

    show keitaro talking2 at p8_3a
    voice audio.keitaro_v_oh3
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
    hi "Hey, Keitaro! How about you take a picture of me and Wolfboy together?"

    show keitaro excited2 at p8_3a
    voice audio.keitaro_v_sure1
    k "Oh sure thing, Hiro!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p8_5a
    show yoichi awkward1 at p8_5a
    voice audio.yoichi_v_what3
    yi "What?! Why me?! "

    show hiro talking1 at p8_2a
    voice audio.hiro_v_rush3
    hi "Aww, come on. I just wanted a souvenir! "

    hide yoichi_camp
    hide yoichi awkward1
    show yoichi2_camp at p8_5a
    show yoichi2 annoyed1 at p8_5a
    voice audio.yoichi_v_what1
    yi "What, to remember how lame you are compared to me?"

    show keitaro thinking2 at p8_3a
    voice audio.keitaro_v_thinking5a
    k "Now that you mention it, I’ve never had a picture of you two alone together before!"

    show hiro talking2 at p8_2a
    voice audio.hiro_v_rush4
    hi "See? Come on! "

    show yoichi2 annoyed2 at p8_5a
    voice audio.yoichi_v_annoyed2
    yi "Why are you so annoy— "

    show hiro angry6 at p8_2a
    voice audio.hiro_v_angry4d1
    hi "OH MY GOD! JUST LET KEITARO TAKE THE DAMN PICTURE!" with vpunch

    show hiro_camp at p8_4a
    show hiro grin1 at p8_4a
    show hunter_camp_cap at p8_2a
    show hunter smile1 at p8_2a
    with move

    show keitaro wink2 at p8_3a
    voice audio.keitaro_v_saycheese1
    k "Say cheese!"

    play sound camerashot
    show keitaro grin1 at p8_3a
    voice audio.keitaro_v_goodshot3
    k "What a good shot!"

    show hiro_camp at p8_2a
    show hiro playful1 at p8_2a
    show hunter_camp_cap at p8_4a
    show hunter smile1 at p8_4a
    with move

    voice audio.hiro_v_scheming1
    hi "There we go~ Now, that wasn’t too bad now was it, Wolfboy? "

    show yoichi2 thinking2 at p8_5a
    yi "..."

    show yoichi2 angry2 at p8_5a
    voice audio.yoichi_v_apology2
    yi "You weird me out so much sometimes, Torch-head."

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
    n "I can’t believe this is the last time we’re all going out together."
    n "To be honest, this has been the only camp term that I didn’t want to end."

    hide yoichi2_camp
    hide yoichi2 angry1
    show yoichi_camp at p8_5a
    show yoichi annoyed4 at p8_5a
    voice audio.yoichi_v_conjunction1a1
    yi "Time flies when you’re having fun, after all."
    yi "Though I have to admit, it’ll be way more boring without you guys around. "

    show keitaro talking2 at p8_3a
    voice audio.keitaro_v_oh4
    k "Oh, that reminds me. What are you guys going to do after the camp?"

    hide hiro_camp
    hide hiro playful1
    show hiro2_camp at p8_2a
    show hiro2 confused2 at p8_2a
    voice audio.hiro_v_thinking3a
    hi "Hmm, I’ll probably just stay with my mom~ I live pretty close by, so I might drop by every now and then."

    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_agree2
    k "Ah, right! Tell her I said hi, Hiro! "

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p8_2a
    show hiro compassion2 at p8_2a
    voice audio.hiro_v_agree3a
    hi "I will. Don’t worry!~"
    hi "How about you guys?"

    hide natsumi2_camp
    hide natsumi2 compassion2
    show natsumi_camp at p8_1a
    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_unsure1d
    n "Well, I'll resume my studies as usual."
    n "I live pretty close to this area too! So I can always pass by Camp Buddy whenever I’m heading to school."

    show hiro talking2 at p8_2a
    voice audio.hiro_v_surprised1a
    hi "Oh, good for you, Natsumi!"

    show natsumi sad2 at p8_1a
    voice audio.natsumi_v_thinking2a
    n "I’ll definitely miss all of you though… I’ve never gotten close to anyone like this before."

    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_but3
    n "But I won't be lonely since my big brother will be there to hang out with me."
    n "At least I’ll have him while you guys aren’t around."

    show yoichi confused3 at p8_5a
    voice audio.yoichi_v_question1c1
    yi "What? You mean, there’s two of you? "

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p8_1a
    show natsumi2 confused3 at p8_1a
    voice audio.natsumi_v_confused3a
    n "Have I never told anyone about him? "

    show hunter talking2 at p8_4a
    voice audio.hunter_v_disagree2
    hu "I don’t think so, Natsumi. It’s the first time we’re hearing about it."

    show hunter thinking2 at p8_4a
    voice audio.hunter_v_doubt2
    hu "What’s he like?"

    hide yoichi_camp
    hide yoichi confused3
    show yoichi2_camp at p8_5a
    show yoichi2 playful3 at p8_5a
    voice audio.yoichi_v_hah2
    yi "Probably just a lame cardboard cutout of the same dork!"

    hide natsumi2_camp
    hide natsumi2 confused3
    show natsumi_camp at p8_1a
    show natsumi laugh1 at p8_1a
    voice audio.natsumi_v_unsure1d
    n "Ahaha, well, I guess I’ll let you get to know all about him in my route."

    show yoichi2 confused3 at p8_5a
    voice audio.yoichi_v_confused1
    yi "What did you say?"

    show natsumi laugh1 at p8_1a
    voice audio.natsumi_v_laugh3
    n "N-Nothing. Nevermind~"

    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_yoichi2
    n "Enough about me. What about you, Yoichi? Any plans after Camp Buddy?"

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
    yi "Now you know. It’s no big deal."

    show natsumi surprised2 at p8_1a
    voice audio.natsumi_v_surprised1d
    n "Oh, now the reason you’re enrolled here every year makes sense!"

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p8_5a
    show yoichi talking1 at p8_5a
    voice audio.yoichi_v_soo1b
    yi "Enough of that! Frogboy, you and Twinkerbell haven’t told us what your plans after the summer are!"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p8_3a
    show keitaro2 talking3 at p8_3a
    voice audio.keitaro_v_well1
    k "Nothing special – I’ll just be going back to school!"

    show hunter talking1 at p8_4a
    voice audio.hunter_v_err1a
    hu "And I’ll be following wherever my parents go. "

    show hunter shy1 at p8_4a
    voice audio.hunter_v_denial4
    hu "But if they decide that I can go to art school then that would make me really, really happy!"
    hu "Because it means I’ll be able to stay here and hang out with you guys."

    hide hunter_camp_cap
    hide hunter talking2
    show hunter2_camp_cap at p8_4a
    show hunter2 thinking1 at p8_4a
    voice audio.hunter_v_doubt2
    hu "But if not, I’ll most likely be flying back abroad to my hometown soon."

    show natsumi talking2 at p8_1a
    voice audio.natsumi_v_surprised2
    n "O-Oh… will you be able to come back next term, though?"

    hide hunter2_camp_cap
    hide hunter2 thinking1
    show hunter_camp_cap at p8_4a
    show hunter laugh2 at p8_4a
    voice audio.hunter_v_laugh2
    hu "Knowing how my parents let me stay? I think it’s highly likely!"

    show hunter talking1 at p8_4a
    voice audio.hunter_v_conjunction4b1
    hu "My parents know how much I’ve grown here in Camp Buddy. And I’m sure they want nothing more for me than to continue learning great things in here."
    hu "And even if they did say no… with Keitaro here, I know I’d find a way."

    hide keitaro2_camp_camera
    hide keitaro2 talking3
    show keitaro_camp_camera at p8_3a
    show keitaro compassion3 at p8_3a
    voice audio.keitaro_v_aww1
    k "Aww, that’s really sweet, Hunter."

    show yoichi annoyed4 at p8_5a
    voice audio.yoichi_v_annoyed5a1
    yi "That’s it. I’m done. You two are officially the cheesiest thing I’ve ever seen! Ugh. "

    show yoichi talking1 at p8_5a
    voice audio.yoichi_v_hey1
    yi "How about those three? They’ve been way too quiet! "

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
    l "As for me, I’ve recently noticed that I’ve been focusing too much on my mental strength for the past few years. "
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
    n "*sigh* Just when I thought we wouldn’t have any more troublemakers next year…"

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
    show keitaro amazed1 at left2
    show hunter_camp_cap at right2
    show hunter smile1 at right2
    with dissolve

    voice audio.keitaro_v_amazed2
    k "Oh, wow. We actually made it!"

    show hunter confused1 at right2
    voice audio.hunter_v_wait3
    hu "Wait a minute, Keitaro. Aren’t these the fields we always used to play around in?"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh3
    k "Oh! I think you’re right, Hunter! I must’ve been too tired to notice!"
    k "That hike took us waaaay longer than it was supposed to!"

    show hunter laugh1 at right2
    voice audio.hunter_v_laugh2
    hu "Looks like everyone’s really making the most out of this last day, huh?"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha, you said it, Hunter. And I guess it’s only fair that we make every moment count, especially here in the fields."

    show hunter shy1 at right2
    voice audio.hunter_v_keitaro2
    hu "Do you still remember that night we spent out here, Keitaro? Just talking and watching the stars above?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Of course, Hunter! You and the others have given me so many amazing experiences from the moment I arrived in Camp Buddy. "

    show hunter laugh2 at right2
    voice audio.hunter_v_laugh4
    hu "It’s definitely been the best summer we’ve ever had! "

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "Who knows? It might be even better when we come back next year! "

    show hunter talking1 at right2
    voice audio.hunter_v_agree4d1
    hu "Yeah…"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_v_hunter4
    k "Hm? What’s the matter, Hunter?"

    show hunter thinking2 at right2
    voice audio.hunter_v_thinking2
    hu "This is really it, huh? Our last camping trip here at Camp Buddy… I’m gonna miss being with you like this… "

    hide keitaro2_camp_camera
    hide keitaro2 confused1
    show keitaro_camp_camera at left2
    show keitaro compassion3 at left2
    voice audio.keitaro_v_aww1
    k "Aww. We’re supposed to be happy on our last camping trip, remember? "

    show keitaro_camp_camera at center
    show keitaro talking1 at center
    with move

    voice audio.keitaro_v_conjunction2b
    k "Here. I actually have something to cheer you up!"


    show hunter surprised3 at right2
    voice audio.hunter_v_amazed1
    hu "Oh, wow, Keitaro! Are these…"

    voice audio.keitaro_v_thinking1
    k "They’re a collection of the photos I took here in camp, Hunter. These are all the ones we didn’t put in the journal."

    voice audio.keitaro_v_well1
    k "I wanted you to hold onto them after we leave Camp Buddy."

    show hunter shy2 at right2
    voice audio.hunter_v_itsokay1
    hu "W-Wah, Keitaro… Are you sure about this? "

    voice audio.keitaro_v_ofcourse3
    k "Of course! This way, if you ever miss me or anyone from the camp, you can always just look at these and remember all the great times we all shared!"

    show hunter compassion5 at right2
    voice audio.hunter_v_gratitude2
    hu "Thank you so much, Keitaro! I promise to always keep them safe! "

    show keitaro smile2 at center
    voice audio.keitaro_v_response2
    k "It’s my pleasure, Hunter! And you can count on me to take a lot of new pictures for a new journal after the summer too!"

    show keitaro grin1 at center
    k "I might even try drawing on it like you did on my journal before!"

    show hunter amazed1 at right2
    voice audio.hunter_v_amazed1
    hu "That sounds amazing, Keitaro! You know, maybe I can even start writing my own journal too!"

    if sidequest_aiden == True:
        $ working = True
        show keitaro_camp_camera at center
        show keitaro normal1 at center
        show hunter_camp_cap at right
        show hunter normal1 at right
        with move

        show aiden_camp at p5_1
        show aiden playful4 at p5_1
        with dissolve

        voice audio.aiden_vsu14_line1
        a "Oho~ Looks like my buddies are having a moment over here~!"

        show keitaro talking1 at center
        voice audio.keitaro_vsu14_line1
        k "Ah, Sir Aiden…!"

        show aiden_camp at left
        show aiden laugh1 at left
        with move

        voice audio.aiden_vsu14_line2
        a "Hehe, I was just passing by when I noticed you two!"

        show aiden playful4 at left
        voice audio.aiden_vsu14_line3
        a "Looks like you two lovebirds are finally official now, huh?"

        show keitaro panic2 at center
        voice audio.keitaro_vsu14_line2
        k "W-What?! H-How did you know that, sir…? We haven’t told anyone besides our friends!"

        show hunter talking2 at right
        voice audio.hunter_vsu14_line1
        hu "Well, they might have mentioned it around Sir Aiden earlier… "

        show aiden laugh2 at left
        voice audio.aiden_vsu14_line4
        a "Pfft, it’s not like that! I don’t need anyone to tell me that you two are together!"

        show hunter shy1 at right
        voice audio.hunter_vsu14_line2
        hu "Now that I think of it, our friends did say something like that too… "

        show keitaro compassion3 at center
        voice audio.keitaro_vsu14_line3
        k "Oh well, I guess it couldn’t be helped. Everyone would find out sooner or later."

        show aiden talking1 at left
        voice audio.aiden_vsu14_line5
        a "Either way, I’m happy for the both of you~! About time you two finally got that sweet label! "

        show aiden talking1 at left
        voice audio.aiden_vsu14_line6
        a "I actually thought you’d let the term pass without ending up as boyfriends!"

        show aiden compassion2 at left
        voice audio.aiden_vsu14_line7
        a "Seeing you two finally together… it must be nice to take it to the next level!"

        show hunter surprised3 at right
        voice audio.hunter_vsu14_line3
        hu "O-Oh, speaking of relationships, there's something I've been wanting to ask you, Sir Aiden. Don’t you have a boyfriend too?"

        hide aiden_camp
        hide aiden compassion2
        show aiden2_camp at left
        show aiden2 surprised2 at left
        voice audio.aiden_vsu14_line8
        a "Whoa, whoa, whoa! There you go again, trying to put me in the hot seat, buddy!"

        show hunter talking2 at right
        voice audio.hunter_vsu14_line4
        hu "Well… I just noticed you were always trying to hide this stuff from us… "

        voice audio.hunter_vsu14_line5
        hu "I’m pretty sure Sir Aiden knows what I’m talking about, Keitaro…"

        show keitaro surprised1 at center
        voice audio.keitaro_vsu14_line4
        k "Whoa! Really?! Sir Aiden has someone special too?"

        show aiden2 sigh2 at left
        voice audio.aiden_vsu14_line9
        a "*sigh* Alright, alright. If you two really wanna know this much, I guess it won’t hurt to tell you on the last day."

        show aiden2 thinking6 at left
        voice audio.aiden_vsu14_line10
        a "Honestly... he’s not really a ‘boyfriend’ yet. But I am trying to get him there, ya know!"

        show keitaro talking2 at center
        voice audio.keitaro_vsu14_line5
        k "Ooh! Who is it, Sir Aiden? "

        show aiden2 talking4 at left
        voice audio.aiden_vsu14_line11
        a "Well, it’s actually someone that you guys already know~ Someone you might have seen me sticking pretty close to the entire term."

        show hunter smile1 at right
        voice audio.hunter_vsu14_line6
        hu "I think I have an idea who it is… He’s a scoutmaster too, right?"

        show keitaro surprised2 at center
        voice audio.keitaro_vsu14_line6
        k "Oh! Is it---?!"

        show aiden2 confident5 at left
        voice audio.aiden_vsu14_line12
        a "Yup! It’s none other than Mr. Sheriff Brokeback~! Or at least that’s what Yoichi calls him! Hahaha!"

        hide hunter_camp_cap
        hide hunter smile1
        show hunter_camp_cap_blush1 at right
        show hunter amazed2 at right
        voice audio.hunter_vsu14_line7
        hu "Wahhh… I knew it! I always saw how close you and Scoutmaster Yoshi were!"

        show keitaro amazed1 at center
        voice audio.keitaro_vsu14_line7
        k "That’s amazing, Sir Aiden! I'm sure you guys would make a great couple!"

        hide aiden2_camp
        hide aiden2 relief5
        show aiden_camp at left
        show aiden playful4 at left
        voice audio.aiden_vsu14_line13
        a "Aww, stop it. I’m embarrassed that I even told you guys!"

        hide hunter_camp_cap_blush1
        hide hunter amazed2
        show hunter_camp_cap at right
        show hunter confused1 at right
        voice audio.hunter_vsu14_line8
        hu "But why aren't you guys official yet, Sir Aiden? You must have known Scoutmaster Yoshi for a long time already, right?"

        show aiden talking4 at left
        voice audio.aiden_vsu14_line14
        a "That's exactly my problem right there."

        show aiden talking5 at left
        voice audio.aiden_vsu14_line15
        a "I’m always making moves on him, but sometimes… I just wish he’d do the same! I guess he already knows but just doesn't want to put any labels on us."

        show aiden sad3 at left
        voice audio.aiden_vsu14_line16
        a "I’m ready to take it to the next level, but he’s just too busy to even notice! "

        hide hunter_camp_cap
        hide hunter confused1
        show hunter2_camp_cap at right
        show hunter2 surprised1 at right
        voice audio.hunter_vsu14_line9
        hu "Oh… Keitaro and I know what that feels like, sir..."

        show aiden compassion2 at left
        voice audio.aiden_vsu14_line17
        a "Yeah, you guys get it! You two just really beat me to it, is all!"

        show keitaro surprised1 at center
        voice audio.keitaro_vsu14_line8
        k "Oh! Maybe as soon as the camp term ends, you can ask him out and talk to him about it, sir!"

        show aiden laugh2 at left
        voice audio.aiden_vsu14_line18
        a "Haha, you’re probably right, Keitaro. Maybe it’s about time to seal the deal on this and ask him for sure. "

        hide hunter2_camp_cap
        hide hunter2 surprised1
        show hunter_camp_cap at right
        show hunter smile1 at right
        voice audio.hunter_vsu14_line10
        hu "Alright! Although, with so much going on the past few weeks… you have been busy yourself, Sir Aiden. "

        show aiden talking3 at left
        voice audio.aiden_vsu14_line19
        a "You can say that again. I barely have time to myself anymore! "

        show aiden talking1 at left
        voice audio.aiden_vsu14_line20
        a "But after how well the campaign turned out, I know I’m gonna have a lot more helping hands next year! "

        show keitaro laugh2 at center
        voice audio.keitaro_vsu14_line9
        k "Haha! You won’t have to do the gardening, maintenance, or first-aid anymore!"

        show aiden talking2 at left
        voice audio.aiden_vsu14_line21
        a "Oohh! That’s right!"

        show aiden talking2 at left
        voice audio.aiden_vsu14_line22
        a "Ah, speaking of tasks, I should be getting back to mine."

        show aiden grin1 at left
        voice audio.aiden_vsu14_line23
        a "Congratulations again, you two! And I’ll keep that advice in mind, buddies! "

        voice audio.aiden_vsu14_line24
        a "Make sure you guys take care of each other! I want to see you two back at camp, happy again, next year!"

        show keitaro talking2 at center
        voice audio.keitaro_vsu14_line10
        k "Oh, so you’re going to keep working at Camp Buddy, sir? "

        hide aiden_camp
        hide aiden excited1
        show aiden2_camp at left
        show aiden2 talking2 at left
        voice audio.aiden_vsu14_line25
        a "Well, I was gonna continue with my studies, but the degree I wanted was for getting a job like this anyway! "

        voice audio.aiden_vsu14_line26
        a "I figured if I already got the job, why do I even need the degree, right? "

        show keitaro talking2 at center
        voice audio.keitaro_vsu14_line11
        k "Yes, sir!"

        show aiden2 talking2 at left
        voice audio.aiden_vsu14_line27
        a "Anyways~ I’ve gotta get our campfire dinner ready! "

        show aiden2 talking1 at left
        voice audio.aiden_vsu14_line28
        a "Hope to see you two again next summer!"

        hide aiden2_camp
        hide aiden2 talking1
        with dissolve
    if sidequest_felix == True:
        show keitaro_camp_camera at p6_5
        show keitaro talking2 at p6_5
        show hunter_camp_cap at p6_6
        show hunter normal2 at p6_6
        with move

        show seto_camp at p6_1
        show seto normal1 at p6_1
        show seto_headphone1 at p6_1
        show felix_camp at p6_2
        show felix smile1 at p6_2
        with dissolve

        voice audio.keitaro_vsu15_line1
        k "Look, Hunter! It’s Seto and Felix!"

        show hunter confused2 at p6_6
        voice audio.hunter_vsu15_line1
        hu "Hmm? It looks like they’re busy with something."

        show felix talking2 at p6_2
        voice audio.felix_vsu15_line1
        f "Oh, Seto...! I think someone might've seen us...!"

        show seto_camp at p4_1
        show seto normal1 at p4_1
        show seto_headphone1 at p4_1
        show felix_camp at p4_2
        show felix normal1 at p4_2
        show keitaro_camp_camera at p4_3
        show keitaro talking1 at p4_3
        show hunter_camp_cap at p4_4
        show hunter normal1 at p4_4
        with move

        voice audio.keitaro_vsu15_line2
        k "Ah, hello, Seto, Felix! What are you guys up to?"

        show seto laugh1 at p4_1
        voice audio.seto_vsu15_line1
        s "Hehe, hey there, guys. I was just getting Felix to listen to some of my music~"

        show felix surprised5 at p4_2
        voice audio.felix_vsu15_line2
        f "S-Seto..! We're not supposed to let anyone know we're using gadgets...!"

        show seto thinking3 at p4_1
        voice audio.seto_vsu15_line2
        s "Well, this is our last day in camp, and we’re not on an activity either. So, I’m pretty sure they’ll let the rule slide for today~!"

        show keitaro excited1 at p4_3
        voice audio.keitaro_vsu15_line3
        k "Yeah! I’m pretty sure the scoutmasters won’t mind!"

        show seto relief4 at p4_1
        voice audio.seto_vsu15_line3
        s "Man, did I miss my phone! I’m so glad I can finally play my stuff without having to hide anything!"

        show felix talking1 at p4_2
        voice audio.felix_vsu15_line3
        f "Seto was actually teaching me to play some games and letting me listen to some of his music!"

        show hunter talking2 at p4_4
        voice audio.hunter_vsu15_line2
        hu "How do you like it so far, Felix?"

        show felix laugh1 at p4_2
        voice audio.felix_vsu15_line4
        f "Haha, well… it isn’t anything I’m used to hearing yet, but it all does sound really nice~"

        show felix talking3 at p4_2
        voice audio.felix_vsu15_line5
        f "So far, my favorite is this song called “Greatest Memories!” It’s so catchy! "

        show seto laugh1 at p4_1
        voice audio.seto_vsu15_line4
        s "Haha, that actually was trending a while back so I just went ahead and downloaded it."

        show hunter amazed2 at p4_4
        voice audio.hunter_vsu15_line3
        hu "Wow, Felix. It looks like you’re even getting into all the things Seto likes now. That’s great news! "

        show seto playful1 at p4_1
        voice audio.seto_vsu15_line5
        s "And he hasn’t complained once for the whole hike either! You guys are basically looking at a new and improved Felix here!"

        show felix talking2 at p4_2
        voice audio.felix_vsu15_line6
        f "H-Hey! Seto!"

        show seto laugh1 at p4_1
        voice audio.seto_vsu15_line6
        s "Hahaha! Dude, I’m just teasing."

        show felix talking3 at p4_2
        voice audio.felix_vsu15_line7
        f "Well, to be honest, I’m just really thankful that Seto has taken the time to teach me about all his interests and hobbies! "

        show felix talking2 at p4_2
        voice audio.felix_vsu15_line8
        f "Even I can see how much I was whining back then... but that's why I've been working on myself for a while now."

        show seto laugh2 at p4_1
        voice audio.seto_vsu15_line7
        s "Well, we still have tons of stuff to do after the term, Felix!"

        show keitaro talking2 at p4_3
        voice audio.keitaro_vsu15_line4
        k "Like what, Seto? "

        show seto talking3 at p4_1
        voice audio.seto_vsu15_line8
        s "Felix actually asked me to teach him about being a cooler kind of guy in public more… so he invited me to come over to his house from time to time!"

        show felix angry2 at p4_2
        voice audio.felix_vsu15_line9
        f "H-Hey, Seto! That was supposed to be our secret!"

        show felix talking1 at p4_2
        voice audio.felix_vsu15_line10
        f "And besides, you’re not just coming over to our estate. I’ll be coming over to your house to play video games too!"

        show felix thinking1 at p4_2
        voice audio.felix_vsu15_line11
        f "Basically, we’re going to try seeing what it’s like in each other’s shoes after summer."

        show felix talking2 at p4_2
        voice audio.felix_vsu15_line12
        f "I’m actually quite curious what a normal, middle-class citizen’s day is like. "

        show seto talking4 at p4_1
        voice audio.seto_vsu15_line9
        s "I’m… gonna try and take that as a compliment."

        show seto playful1 at p4_1
        voice audio.seto_vsu15_line10
        s "‘Cuz at least, I’m getting a taste of the rich life!~"

        show keitaro talking2 at p4_3
        voice audio.keitaro_vsu15_line5
        k "Ohh! That does sound fun! And to think you guys were such opposites before…"

        show keitaro talking1 at p4_3
        voice audio.keitaro_vsu15_line6
        k "It's great to see you getting along so well now!"

        show felix talking5 at p4_2
        voice audio.felix_vsu15_line13
        f "Well, I only agreed because I don’t have anything else better to do back at home, really. "

        show seto surprised1 at p4_1
        voice audio.seto_vsu15_line11
        s "Oh! Felix! Why don’t we vlog whenever we go to each other’s places! That’ll be awesome content for sure!"

        show felix worry2 at p4_2
        voice audio.felix_vsu15_line14
        f "A-Ah, well, it’s up to you, Seto…"

        show seto talking3 at p4_1
        voice audio.seto_vsu15_line12
        s "“I Was A Billionaire For A Day” – Yeah, that’s a good title. "

        show seto talking1 at p4_1
        voice audio.seto_vsu15_line13
        s "And we can make a part two of it - “From Riches to Rags!” - with your segment! "

        show felix laugh1 at p4_2
        voice audio.felix_vsu15_line15
        f "Haha, that kinda seems like a downgrade compared to yours, Seto!"

        show keitaro laugh2 at p4_3
        voice audio.keitaro_vsu15_line7
        k "Hahaha! Seems like you two really do have a ton of stuff planned after camp! I’m so happy for you guys."

        show felix talking2 at p4_2
        voice audio.felix_vsu15_line16
        f "Happy for us…? What do you mean, Keitaro? "

        show keitaro confused1 at p4_3
        voice audio.keitaro_vsu15_line8
        k "Well, you guys are dati—"

        show seto compassion4 at p4_1
        voice audio.seto_vsu15_line14
        s "Oh, hey! Would you look at the time! Let’s get a move on, Felix! "

        show felix angry2 at p4_2
        voice audio.felix_vsu15_line17
        f "W-What? But Keitaro isn’t finished talking ye—"

        show seto_camp at left
        show seto talking5 at left
        show seto_headphone1 at left
        with move

        voice audio.seto_vsu15_line15
        s "Sorry we gotta go! Later, guys!"

        hide seto_camp
        hide seto talking5
        hide seto_headphone1
        hide felix_camp
        hide felix angry2
        with moveoutleft

        show keitaro_camp_camera at left2
        show keitaro confused1 at left2
        show hunter_camp_cap at right2
        show hunter normal1 at right2
        with move

        voice audio.keitaro_vsu15_line9
        k "Is it just me or do you think those two are together now too…?"

        show hunter talking2 at right2
        voice audio.hunter_vsu15_line4
        hu "I think they are too, Keitaro. We did always see them together through the term."

        show hunter talking1 at right2
        voice audio.hunter_vsu15_line5
        hu "Even though they had a rocky start at first, things turned out great for them in the end!"

        show keitaro talking1 at left2
        voice audio.keitaro_vsu15_line10
        k "I feel the same way, Hunter!"
    if sidequest_yuri == True:
        show keitaro_camp_camera at left2
        show keitaro awkward1 at left2
        show hunter_camp_cap at right2
        show hunter surprised4 at right2
        with move

        voice audio.yuri_vsu16_line1
        yu "*heavy breathing*"

        show keitaro confused1 at left2
        voice audio.keitaro_vsu16_line1
        k "Wait a minute… I’d know that heavy breathing anywhere…"

        show keitaro_camp_camera at center
        show keitaro thinking2 at center
        show hunter_camp_cap at right
        show hunter normal1 at right
        with move

        show yuri_camp_cap at left
        show yuri laugh1 at left
        with dissolve

        voice audio.keitaro_vsu16_line2
        k "Ms. Yuri… What is it this time?"

        voice audio.yuri_vsu16_line2
        yu "Hihihi~ You two already know me too well not to see what’s going on~ "

        show yuri fangirl2 at left
        voice audio.yuri_vsu16_line3
        yu "But I just can’t help it! You two have just been sooo close with each other and giving me fuel for my fantasies this morning! Kyaaa~! "

        show keitaro talking2 at center
        voice audio.keitaro_vsu16_line3
        k "B-But… we haven’t done anything yet today…"

        show yuri excited2 at left
        voice audio.yuri_vsu16_line4
        yu "That’s the point! The suspense is killing me! "

        show hunter talking2 at right
        voice audio.hunter_vsu16_line1
        hu "Keitaro, I think we need to give Ms. Yuri some space."

        show yuri talking4 at left
        voice audio.yuri_vsu16_line5
        yu "W-Wait! I didn’t just come over here to gush over you two! I promise!"

        show yuri talking3 at left
        voice audio.yuri_vsu16_line6
        yu "Anyway, like on your first day Keitaro, I would like to give you both a gift too, a parting gift to be precise."

        show hunter surprised3 at right
        voice audio.hunter_vsu16_line2
        hu "Oh, a parting gift, Ms. Yuri?"

        show yuri talking1 at left
        voice audio.yuri_vsu16_line7
        yu "Yes! It’s something special I’ve been working on behind the scenes for a while now! "

        show cg_fade at truecenter
        show fx_hunter_sidequest_yuri1 at fx_pos with dissolve

        voice audio.yuri_vsu16_line8
        yu "Here they are! Works of mine written and made with pure love and passion, if you know what I mean. *wink wink*"

        voice audio.keitaro_vsu16_line4
        k "Ah, this is--!"

        voice audio.hunter_vsu16_line3
        hu "Ms. Yuri… don’t tell me these are your…"

        voice audio.yuri_vsu16_line9
        yu "You guessed it! These are just a few of my finished fanfictions! Now, for your reading pleasure!"

        voice audio.hunter_vsu16_line4
        hu "Oh, wow! All of these are for us, Ms. Yuri? How long have you been writing them?"

        voice audio.yuri_vsu16_line10
        yu "Just this term, Hunter~"

        voice audio.hunter_vsu16_line5
        hu "W-Whoa! These are like a hundred pages each… Are you sure you want us to have these, Ms. Yuri? "

        voice audio.yuri_vsu16_line11
        yu "Oh, don’t worry, I’ve got copies~ Besides, it’s best if you two are my first readers for this particular collection, anyway! "

        voice audio.yuri_vsu16_line12
        yu "With the how much inspiration you boys gave me this summer to write them, I think it’s only natural you guys get the first, original copy~"

        voice audio.keitaro_vsu16_line5
        k "Thank you, Ms. Yuri…! W-We’ll be sure to read all of these together!"

        hide cg_fade
        hide fx_hunter_sidequest_yuri1
        with dissolve

        hide yuri_camp_cap
        hide yuri talking1
        show yuri2_camp_cap at left
        show yuri2 fangirl14 at left
        voice audio.yuri_vsu16_line13
        yu "Kyaaaa~!! Please, please, read them together! That’d be so sweet!"

        show hunter worry1 at right
        voice audio.hunter_vsu16_line6
        hu "W-Wait a minute, Ms. Yuri…"

        voice audio.hunter_vsu16_line7
        hu "T-These titles… "

        show yuri2 fangirl11 at left
        voice audio.yuri_vsu16_line14
        yu "Teehee~ Creative, aren’t they?"

        show cg_fade at truecenter
        show fx_hunter_sidequest_yuri2 at fx_pos with dissolve

        voice audio.yuri_vsu16_line15
        yu "The first one is called “The Frog Prince Who Found Everlasting Love…“"

        voice audio.yuri_vsu16_line16
        yu "This takes place in a fantasy land where a brunette prince was turned into a frog by an evil witch! And only true love’s kiss will save him!"

        voice audio.yuri_vsu16_line17
        yu "Luckily, a cute blonde artist finds him and uses him as a painting subject! After learning he can talk, the two bond, falling in love that breaks the curse with the artist's kiss."

        voice audio.yuri_vsu16_line18
        yu "Now, frogs don’t wear clothes, right? So, you boys can only guess what happens in the end~ *wink wink*"

        show fx_hunter_sidequest_yuri3 at fx_pos with dissolve
        voice audio.yuri_vsu16_line19
        yu "This second one is called “In Your Wildest Wet Dreams!”"

        voice audio.yuri_vsu16_line20
        yu "This one can get a little… edgier, if that’s your cup of tea~ It involves mystery, suspense, and of course, lots and lots of leather!"

        show fx_hunter_sidequest_yuri4 at fx_pos with dissolve
        voice audio.yuri_vsu16_line21
        yu "This last one is my personal favorite! It’s called “Booty Hunter”"

        voice audio.yuri_vsu16_line22
        yu "Not much story here! JUST. PURE. ABSOLUTE. SMUT."

        hide cg_fade
        hide fx_hunter_sidequest_yuri2
        hide fx_hunter_sidequest_yuri3
        hide fx_hunter_sidequest_yuri4
        with dissolve

        hide hunter_camp_cap
        hide hunter worry1
        show hunter_camp_cap_blush1 at right
        show hunter shy3 at right
        show keitaro shy1 at center
        voice audio.hunter_vsu16_line8
        hu "M-Ms. Yuri… Are these fanfics… about us? "

        show yuri2 fangirl4 at left
        voice audio.yuri_vsu16_line23
        yu "Oh, wow! I thought I was being subtle… "

        show yuri2 fangirl1 at left
        voice audio.yuri_vsu16_line24
        yu "But yes! As I’ve said before you guys are my main inspiration on all of these novels!"

        hide keitaro_camp_camera
        hide keitaro shy1
        show keitaro_camp_camera_blush1 at center
        show keitaro shy2 at center
        voice audio.keitaro_vsu16_line6
        k "T-The characters' names are literally Keitahoe and Ghunter! These are definitely us!"

        show yuri2 fangirl1 at left
        voice audio.yuri_vsu16_line25
        yu "Aww, so I get a little creator’s block on character names! It’s all just a coincidence, really~"

        hide keitaro_camp_camera_blush1
        hide keitaro shy2
        show keitaro_camp_camera at center
        show keitaro normal1 at center
        hide hunter_camp_cap_blush1
        hide hunter shy3
        show hunter_camp_cap at right
        show hunter shy1 at right
        voice audio.hunter_vsu16_line9
        hu "E-Either way, I think it’s really thoughtful of you, Ms. Yuri. And I’m really glad Keitaro and I were able to give you some inspiration… one way or another…"

        show yuri2_camp_cap at p4_2
        show yuri2 fangirl1 at p4_2
        show keitaro_camp_camera at p4_3
        show keitaro surprised1 at p4_3
        show hunter_camp_cap at p4_4
        show hunter surprised1 at p4_4
        show yoshinori_camp at p4_1
        show yoshinori angry1 at p4_1
        voice audio.yoshinori_vsu16_line1
        yo "Yuri!" with vpunch

        show yuri2 fangirl3 at p4_2
        voice audio.yuri_vsu16_line26
        yu "Eeep!"

        show yoshinori confused3 at p4_1
        voice audio.yoshinori_vsu16_line2
        yo "What are you showing to the boys now?"

        show yuri2 fangirl15 at p4_2
        voice audio.yuri_vsu16_line27
        yu "N-Nothing! Just some fine literature as you can see…"

        show yoshinori sigh2 at p4_1
        voice audio.yoshinori_vsu16_line3
        yo "*sigh* Alright. Well, if you’re done, Aiden and I could use some help setting up for dinner right now, Yuri."

        show yuri2 fangirl3 at p4_2
        voice audio.yuri_vsu16_line28
        yu "W-Waiiiit! I didn’t even get to tell them about this last novel I’m working on! "

        show yoshinori talking2 at p4_1
        voice audio.yoshinori_vsu16_line4
        yo "Yuri, you shouldn’t be doing this to our scouts on their last camping trip!"

        show yoshinori talking5 at p4_1
        voice audio.yoshinori_vsu16_line5
        yo "Now, please, let’s go. "

        show yuri2 fangirl2 at p4_2
        voice audio.yuri_v_takenaway5
        yu "Nooo…"

        hide yoshinori_camp
        hide yoshinori talking5
        hide yuri2_camp_cap
        hide yuri2 fangirl2
        with moveoutleft

        show keitaro_camp_camera at left2
        show keitaro relief4 at left2
        show hunter_camp_cap at right2
        show hunter relief1 at right2
        with move

        voice audio.keitaro_vsu16_line7
        k "Phew, thank goodness Scoutmaster Yoshi came just in time…"

        show hunter talking2 at right2
        voice audio.hunter_vsu16_line10
        hu "Do you think we should’ve told Ms. Yuri about us, Keitaro? Maybe that would have stopped her from fantasizing too much…"

        show keitaro laugh2 at left2
        voice audio.keitaro_vsu16_line8
        k "Haha, I don’t think so, Hunter. It might just make her do it even more."

        show hunter laugh2 at right2
        voice audio.hunter_vsu16_line11
        hu "Haha! I guess you’re right, Keitaro. "

        show hunter shy1 at right2
        voice audio.hunter_vsu16_line12
        hu "But you know, I’m actually really gonna miss Ms. Yuri once the camp term is over!"

        show keitaro talking1 at left2

        k "Same here, Hunter. But at least, she's given us lots of books for us to remember her now."

        show hunter laugh1 at right2
        voice audio.hunter_vsu16_line13
        hu "I’m not sure even I can read all of these before next year comes along, haha!"
    if sidequest_natsumi == True:
        show keitaro_camp_camera at center
        show keitaro normal1 at center
        show hunter_camp_cap at right
        show hunter normal1 at right
        with move

        show natsumi_camp at left
        show natsumi talking1 at left
        with dissolve

        voice audio.natsumi_vsu17_line1
        n "Hi there, you two!"

        show hunter talking4 at right
        voice audio.hunter_vsu17_line1
        hu "Oh, hello, Natsumi!"

        show natsumi compassion1 at left
        voice audio.natsumi_vsu17_line2
        n "Isn’t this a nice way to end our term, guys? Everything’s just so peaceful today~"

        show keitaro amazed1 at center
        voice audio.keitaro_vsu17_line1
        k "Wow, I don’t think I’ve ever seen you so relaxed, Natsumi."

        show hunter laugh1 at right
        voice audio.hunter_vsu17_line2
        hu "Haha, yeah. Usually, we either see you doing chores or thinking about them."

        show natsumi talking3 at left
        voice audio.natsumi_vsu17_line3
        n "Well~ The scoutmasters are taking care of all that today!"

        show natsumi compassion1 at left
        voice audio.natsumi_vsu17_line4
        n "Besides, this is our last day! So, I’m going to use every moment of it to have fun!"

        show natsumi grin1 at left
        voice audio.natsumi_vsu17_line5
        n "Anyway~ I wanted to congratulate you guys again for finally getting together."

        show natsumi talking4 at left
        voice audio.natsumi_vsu17_line6
        n "I honestly never thought that you two would grow with each other the way you did this term!"

        show keitaro compassion3 at center
        voice audio.keitaro_vsu17_line2
        k "Aww, Natsumi. It’s really embarrassing when you say it like that, haha!"

        show natsumi talking1 at left
        voice audio.natsumi_vsu17_line7
        n "You know, sometimes I wonder when I’ll find love like both of yours~ "

        show natsumi compassion2 at left
        voice audio.natsumi_vsu17_line8
        n "Or if there’s anyone out there who’s even patient enough to deal with me."

        hide natsumi_camp
        hide natsumi compassion2
        show natsumi2_camp at left
        show natsumi2 thinking1 at left
        voice audio.natsumi_vsu17_line9
        n "I think… maybe I can ask Yoichi about it?"

        show keitaro panic1 at center
        voice audio.keitaro_vsu17_line3
        k "A-Ah… I’m not sure about that, Natsumi. Yoichi might be the last guy you’d want to ask advice for when it comes to love."

        show hunter surprised1 at right
        voice audio.hunter_vsu17_line3
        hu "Oh, speaking of advice! There’s actually something I wanted to tell you, Natsumi!"

        show natsumi2 confused1 at left
        voice audio.natsumi_vsu17_line10
        n "Hmm? What is it, Hunter?"

        show hunter shy1 at right
        voice audio.hunter_vsu17_line4
        hu "I just wanted to personally say thank you!"

        show hunter sad2 at right
        voice audio.hunter_vsu17_line5
        hu "When I was having a rough time in my first few weeks here at camp, you helped me out through everything, just like Keitaro did."

        show hunter talking1 at right
        voice audio.hunter_vsu17_line6
        hu "You taught me to be myself and always looked out for me to make sure I felt like I belonged even though I was lagging behind."

        show hunter amazed2 at right
        voice audio.hunter_vsu17_line7
        hu "You were really the older brother that I always wished I had! And I just wanted you to know that before the end of term!"

        hide natsumi2_camp
        hide natsumi2 confused1
        show natsumi_camp at left
        show natsumi compassion1 at left
        voice audio.natsumi_vsu17_line11
        n "Aww, Hunter! You’re gonna make me tear up again!"

        show natsumi grin1 at left
        voice audio.natsumi_vsu17_line12
        n "I know how nice and helpful it is to have a caring brother you can always count on!"

        show natsumi relief5 at left
        voice audio.natsumi_vsu17_line13
        n "And to know that you let me have the honor of being a big brother to you... it makes me feel just as happy and fulfilled~!"

        show natsumi talking1 at left
        voice audio.natsumi_vsu17_line14
        n "I’m really proud of how much you've grown to finally speak your mind, Hunter!"

        show natsumi talking4 at left
        voice audio.natsumi_vsu17_line15
        n "And Keitaro! You’ve basically saved the camp with how much you’ve done for us throughout this term."

        show natsumi amazed1 at left
        voice audio.natsumi_vsu17_line16
        n "I can’t think of a better ending for the two friends I’ve come to love so much!"

        show natsumi compassion1 at left
        voice audio.natsumi_vsu17_line17
        n "Even though it’s a little sad our time here at camp is ending, I have to say, this has been the best term I’ve ever had in Camp Buddy because of you both!"

        show keitaro compassion3 at center
        voice audio.keitaro_vsu17_line4
        k "Aww, Natsumi… Thank you so much for that…"

        show natsumi laugh1 at left
        voice audio.natsumi_vsu17_line18
        n "Hunter, your big bro’s gonna be waiting here for you, okay? So, you better come back with Keitaro next year!"

        show hunter smile1 at right
        voice audio.hunter_vsu17_line8
        hu "Y-Yes, Natsumi! We’ll be back here next summer!"

        voice audio.yoshinori_vsu17_line1
        yo "Alright, everyone! It’s time to gather round!"

        show natsumi surprised2 at left
        voice audio.natsumi_vsu17_line19
        n "Ah! Scoutmaster Yoshi’s calling us now!"

        show hunter compassion3 at right
        voice audio.hunter_vsu17_line9
        hu "You wanna lead the way one last time, Natsumi?"

        show natsumi grin1 at left
        voice audio.natsumi_vsu17_line20
        n "It would be my pleasure!"
    if sidequest_natsumi == False:
        show keitaro_camp_camera at center
        show keitaro normal1 at center
        show hunter_camp_cap at right
        show hunter normal1 at right
        with move

        show natsumi_camp at left
        show natsumi talking1 at left
        with dissolve

        voice audio.natsumi_v_greeting2
        n "Hey there, you two! It sounds like it’s time for dinner!"

        show keitaro talking1 at center
        voice audio.keitaro_v_agree5e
        k "Ah, right, Natsumi! Let’s go, Hunter!"

        show hunter smile1 at right
        voice audio.hunter_v_agree2b
        hu "Okay!"

    scene cg black with fade
    k "{i}As soon as Scoutmaster Yoshi gathered everyone for dinner, our whole night turned into a huge party.{/i}"
    k "{i}Everyone was having fun, playing games and enjoying food, and talking about all the good times we shared together here at Camp Buddy. {/i}"
    k "{i}I couldn’t help but wish the day would never end.{/i}"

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

    voice audio.keitaro_vsu18_line1
    k "{i}(I’ve come a long way since I joined Camp Buddy and met Hunter.){/i}"

    voice audio.keitaro_vsh19_line2
    k "{i}(Remembering all of the events that happened during my stay here… it all feels just like yesterday.){/i}"

    voice audio.keitaro_vsh19_line3
    k "{i}(Making new friends… Going out on adventures… Doing exciting camp activities… Celebrating and partying like a big family…){/i}"

    voice audio.keitaro_vsu18_line2
    k "{i}(After everything Hunter and I had gone through this term, we always made sure to stick by each other’s sides.){/i}"

    voice audio.keitaro_vsh19_line5
    k "{i}(To think that our relationship would reach a point where we would confess our love for each other…){/i}"

    voice audio.keitaro_vsh19_line6
    k "{i}(It's amazing what can happen in such a short period of time.){/i}"

    voice audio.keitaro_vsh19_line7
    k "{i}(I used to feel afraid when I thought that I could forget all of these things in the future…){/i}"

    voice audio.keitaro_vsh19_line8
    k "{i}(But this place has made me realize that what's truly important, is enjoying every moment to the fullest with people you love and care for.){/i}"

    voice audio.keitaro_vsh19_line9
    k "{i}(Even without all the pictures I've taken, I don't think I can ever forget everything that's happened.){/i}"

    voice audio.keitaro_vsu18_line3
    k "{i}(I know that all of the memories I’ve shared with Hunter and everyone else at Camp Buddy will always be in my heart!){/i}"
    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)

    voice audio.keitaro_vsu18_line4
    k "{i}It feels bittersweet to say goodbye to everyone. Especially to Hunter.{/i}"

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

    $ after_credits = "day50_hunterge"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
