label day34_yoichige:
    $ day = timeline_day34
    $ day_num = "Day 34"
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

    show yoichi2_sleep at right2
    show yoichi2 normal1 at right2
    with dissolve

    voice audio.keitaro_v_oh3
    k "Oh! Yoichi, you’re up early again!"

    show yoichi2 talking2 at right2
    voice audio.yoichi_v_agree9c
    yi "Yeah, I went to check on the puppies."

    show keitaro compassion2 at left2
    voice audio.keitaro_v_thinking5a
    k "How are they doing this morning?"

    show yoichi2 talking2 at right2
    voice audio.yoichi_v_conjunction1a1
    yi "Well, they’re sleeping, just like little angels."

    show keitaro_sleep at p4_3
    show keitaro compassion2 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 talking2 at p4_4
    with move

    show natsumi_sleep at p4_1
    show natsumi surprised2 at p4_1
    show hunter_sleep at p4_2
    show hunter normal2 at p4_2
    with dissolve

    voice audio.natsumi_v_surprised1
    n "Oh! Looks like you two are awake as well!"
    n "It’s really interesting to see you wake up so early, Yoichi~! Good for you!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_natsumi4
    hu "It can’t be helped, Natsumi. This is our last day at camp after all."
    hu "And Yoichi has puppies to take care of now, too!"

    show keitaro_sleep at p5_3
    show keitaro compassion2 at p5_3
    show yoichi2_sleep at p5_4
    show yoichi2 talking2 at p5_4
    show natsumi_sleep at p5_1
    show natsumi surprised2 at p5_1
    show hunter_sleep at p5_2
    show hunter talking2 at p5_2
    with move

    show hiro2_sleep at p5_5
    show hiro2 tired2 at p5_5
    with dissolve

    voice audio.hiro_v_worry1
    hi "Hnnn… what’s going on…?"

    show yoichi2 annoyed1 at p5_4
    voice audio.yoichi_v_annoyed2
    yi "You’re up the latest. That’s what’s going on~!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_greeting1
    k "Good morning, Hiro~! You still seem a little sleepy… Today’s our last day, so we have to make it count!"

    hide hiro2_sleep
    hide hiro2 tired2
    show hiro_sleep at p5_5
    show hiro pout2 at p5_5
    voice audio.hiro_v_hey3
    hi "H-Hey! You guys were the ones always waking up late all throughout camp!"

    hide yoichi2_sleep
    hide yoichi2 annoyed1
    show yoichi_sleep at p5_4
    show yoichi angry3 at p5_4
    voice audio.yoichi_v_whatever3
    yi "Whatever, Hiro!"

    show hiro panic2 at p5_5
    voice audio.hiro_v_ugh1
    hi "Hngh… It still feels weird to hear Yoichi call me by my name…"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_question1
    n "Didn’t you do it just now, too? "

    show hiro panic1 at p5_5
    voice audio.hiro_v_surprised3a
    hi "GAH! Why is this so weird?!"

    show hiro_sleep at p6_5
    show hiro talking1 at p6_5
    show keitaro_sleep at p6_3
    show keitaro laugh2 at p6_3
    show natsumi_sleep at p6_1
    show natsumi amazed1 at p6_1
    show hunter_sleep at p6_2
    show hunter laugh1 at p6_2
    show yoichi_sleep at p6_4
    show yoichi angry3 at p6_4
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
    yo "Hahaha! Perfect timing! I want you all to get into your uniforms! We’ll have everyone gather in the mess hall shortly!"

    show natsumi talking4 at p6_1
    voice audio.natsumi_v_agree2a
    n "Roger that!"

    hide yoshinori_camp
    hide yoshinori laugh1
    with dissolve

    show hiro_sleep at p5_5
    show hiro talking1 at p5_5
    show keitaro_sleep at p5_3
    show keitaro talking2 at p5_3
    show natsumi_sleep at p5_1
    show natsumi talking2 at p5_1
    show hunter_sleep at p5_2
    show hunter laugh1 at p5_2
    show yoichi_sleep at p5_4
    show yoichi angry3 at p5_4
    with move

    voice audio.natsumi_v_agree6a
    n "Okay, guys! Let’s-"

    voice audio.yoichi_v_agree8d2
    yi "Yeah, yeah, we know already! I’ll go take a bath."

    hide yoichi_sleep
    hide yoichi angry3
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
    show hunter2_camp_cap at p5_5
    show hunter2 normal2 at p5_5
    show yoichi2_camp at p5_4
    show yoichi2 normal1 at p5_4
    voice audio.keitaro_v_thinking5a
    k "I wonder why the scoutmasters gathered us today."

    show hiro2 talking2 at p5_2
    voice audio.hiro_v_conjunction2c
    hi "Well, it’s our last day. Maybe they’ve planned something special!"

    show hunter2 surprised1 at p5_5
    voice audio.hunter_v_surprised1
    hu "Oh. Does Camp Buddy have some kind of tradition for the end of the term?"

    show yoichi2 playful1 at p5_4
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
    show hunter2_camp_cap at p8_5a
    show hunter2 surprised1 at p8_5a
    show yoichi2_camp at p8_4a
    show yoichi2 playful1 at p8_4a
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

    show hunter2 thinking1 at p8_5a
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

    show yoichi2 annoyed4 at p8_4a

    yi "Oh god, please no. Both of those ideas will literally kill me."

    show natsumi_camp at p10_3a
    show natsumi confused2 at p10_3a
    show hiro_camp at p10_4a
    show hiro confused1 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro talking1 at p10_5a
    show hunter2_camp_cap at p10_7a
    show hunter2 surprised1 at p10_7a
    show yoichi2_camp at p10_6a
    show yoichi2 annoyed4 at p10_6a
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
    n "I don’t think the scoutmasters would do anything that needs too much work considering this is our last day."

    show taiga2 compassion3 at p10_9a
    voice audio.taiga2_v_conjunction2b
    t "Either way, if it’s alright, I really want to spend this last day with you guys…"

    show keitaro excited1 at p10_5a
    voice audio.keitaro_v_ofcourse2
    k "Of course, we’d love to! Isn’t that right, everyone?"

    hide hunter2_camp_cap
    hide hunter2 surprised1
    show hunter_camp_cap at p10_7a
    show hunter compassion3 at p10_7a
    voice audio.hunter_v_laugh4
    hu "It’s still so hard to believe just how much Taiga has changed these past few days."

    show taiga2 shy6 at p10_9a
    voice audio.taiga2_v_conjunction2b
    t "Don’t get me wrong… I’m still embarrassed about everything bad I’ve done…"

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at p10_6a
    show yoichi confused3 at p10_6a
    voice audio.yoichi_v_confused1
    yi "Are you seriously still thinking about that, Dynamite?! We’ve told you a million times to forget about it!"

    show taiga2 compassion5 at p10_9a
    voice audio.taiga2_v_gratitude2a1
    t "I’m really thankful you all chose to see through my mistakes."

    show yoichi angry1 at p10_6a
    voice audio.yoichi_v_doubt3a1
    yi "What the hell, man?! Don’t tell me you’re gonna keep that drama up on our last day?!"

    show natsumi laugh1 at p10_3a
    voice audio.natsumi_v_laugh1
    n "Haha! Yoichi’s right, Taiga! It’s best to use this chance to have fun together! As friends!"

    show eduard relief2 at p10_10a
    voice audio.eduard_v_impressed2
    e "Oh dear~ Hearing that all of us are besties now is like a dream come true!"

    show lee talking1 at p10_8a
    voice audio.lee_v_impressed1
    l "I never thought we’d be able to truly unite this summer."

    show seto compassion4 at p10_2a
    voice audio.seto_v_conjunction3c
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
    show hunter_camp_cap at p10_7a
    show hunter amazed1 at p10_7a
    show yoichi2_camp at p10_6a
    show yoichi2 grin1 at p10_6a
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

    show yoichi2 confused3 at p10_6a
    voice audio.yoichi_v_confused1
    yi "H-Huh? W-What’s with that stare, Hiro? Why are you looking at me like that?!"

    show hiro2 confident3 at p10_4a
    voice audio.hiro_v_scheming2
    hi "Isn’t this the part where you’ll say: “Oh great! Another lame camping trip! I thought it was something blah blah blah!”"

    show natsumi laugh3 at p10_3a
    voice audio.natsumi_v_laugh3
    n "Hahaha! That’s so on point, Hiro! I was waiting for Yoichi to say that too!"

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p10_6a
    show yoichi angry1 at p10_6a
    voice audio.yoichi_v_hey1
    yi "Hey! I wasn’t gonna say anything like that!"

    show hunter smile2 at p10_7a
    voice audio.hunter_v_laugh2
    hu "I guess Yoichi has changed too after all."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p10_6a
    show yoichi2 annoyed3 at p10_6a
    voice audio.yoichi_v_apology3
    yi "Hmph! You guys are always making me sound like the bad guy!"

    show keitaro laugh1 at p10_5a
    voice audio.keitaro_v_laugh7
    k "Haha! We’re just kidding, Yoichi!"

    show yoichi2 thinking1 at p10_6a
    voice audio.yoichi_v_thinking2
    yi "Though I’m worried about something…"
    yi "If we’re gonna go out, who’s gonna take care of the pups?"

    hide keitaro_camp_camera
    hide keitaro laugh1
    show keitaro2_camp_camera at p10_5a
    show keitaro2 confused3 at p10_5a
    voice audio.keitaro_v_conjunction2c
    k "Actually, I was about to bring that up too, Yoichi... "

    show hunter talking2 at p10_7a
    voice audio.hunter_v_conjunction4d1
    hu "Based on what they said, it looks like the scoutmasters will be coming along."

    hide hiro2_camp
    hide hiro2 confident3
    show hiro_camp at p10_4a
    show hiro talking1 at p10_4a
    voice audio.hiro_v_idea1
    hi "Then let’s just bring the puppies with us!"

    hide yoichi2_camp
    hide yoichi2 thinking1
    show yoichi_camp at p10_6a
    show yoichi angry3 at p10_6a
    voice audio.yoichi_v_disagree3
    yi "N-No way! They’re still too little! That’s gonna stress them out way too much!"

    hide keitaro2_camp_camera
    hide keitaro2 confused3
    show keitaro_camp_camera at p10_5a
    show keitaro talking2 at p10_5a
    voice audio.keitaro_v_letssee1
    k "Maybe we should ask Scoutmaster Yoshi about it! I’m sure he’s found a way to take care of them while we’re out."

    show yoichi talking1 at p10_6a
    voice audio.yoichi_v_agree9a1
    yi "I guess you’re right. I’ll go ask him before we leave. As long as they're fine, then I can party!"

    show natsumi talking1 at p10_3a
    voice audio.natsumi_v_unsure1d
    n "Speaking of which, I have to say, I’m really surprised that the scoutmasters prepared something extra special before we go our separate ways."

    show seto laugh1 at p10_2a
    voice audio.seto_v_amazed2
    s "Nice to know we don’t have to do a thing but enjoy the party today!"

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

    show hunter talking1 at p10_7a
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

    show yoshinori2_camp at right
    show yoshinori2 talking1 at right
    with move

    show yoichi_camp at center
    show yoichi normal1 at center
    show keitaro_camp_camera at left
    show keitaro talking1 at left
    with dissolve

    voice audio.keitaro_v_yoshinori1
    k "Scoutmaster Yoshi! We wanted to ask you something before we go."

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at right
    show yoshinori laugh2 at right
    voice audio.yoshinori_v_laugh1
    yo "Haha, don’t worry about the puppies, you two! They’re being well taken care of tonight!"

    show yoichi surprised1 at center
    voice audio.yoichi_v_what3
    yi "W-Wha… We haven’t even said anything yet!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_conjunction8a
    yo "Well, I’m really trying my best to know you better, Yoichi! And like Keitaro said, you can be pretty predictable."

    show yoshinori grin1 at right
    voice audio.yoshinori_v_laugh2
    yo "But listen to me when I say you have nothing to worry about~ The puppies are in good hands and being well taken care of. "
    yo "And besides, we won’t be gone for long~ We’ll be back by nighttime!"

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at center
    show yoichi2 confused3 at center
    voice audio.yoichi_v_confused1
    yi "A-Are you sure…?"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_agree2a
    yo "I promise! You can trust me, Yoichi!"

    show yoichi2 angry3 at center
    voice audio.yoichi_v_agree3b
    yi "F-Fine…"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_rush2
    yo "Now then! If you guys are all set, we can leave immediately!"

    hide yoichi2_camp
    hide yoichi2 angry3
    hide keitaro_camp_camera
    hide keitaro talking1
    with dissolve

    show yoshinori_camp at center
    show yoshinori talking2 at center
    with move

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at center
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
    yi "GAH! Enough with those flashes, Keitaro!" with flash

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
    hu "I’ll probably fly back home with my parents and continue my studies."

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

    hu "I hope so. It all depends on my parents coming to work here again next summer."

    show hunter talking2 at p8_4a
    voice audio.hunter_v_suspicious2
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
    n "Unlike Hunter, I live pretty close to this area, so I can always pass by Camp Buddy whenever I’m heading to school."

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p8_2a
    show hiro talking2 at p8_2a
    voice audio.hiro_v_surprised1a
    hi "Oh, good for you, Natsumi!"

    show natsumi sad2 at p8_1a
    voice audio.natsumi_v_thinking2a
    n "I’ll definitely miss all of you, though… I’ve never gotten this close to guys like you before. "

    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_but3
    n "But I can’t say that I’ll be completely lonely. I have my big brother at home to hang out with!"
    n "At least I’ll have him while you guys aren’t around."

    show natsumi confused2 at p8_1a
    voice audio.natsumi_v_keitaro2
    n "How about you, Keitaro?"

    show keitaro thinking2 at p8_3a
    voice audio.keitaro_v_thinking2
    k "Nothing special – I’ll just be going back to school!"

    show natsumi talking3 at p8_1a
    voice audio.natsumi_v_unsure2
    n "Well, I guess most of us are just gonna do the same thing."

    show hiro talking1 at p8_2a
    voice audio.hiro_v_ignored3
    hi "Same with me! I’ll be back at school, but I’ll probably swing by and hang out with Keitaro some, since he lives pretty close by!"

    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_surprised1
    n "Oh, that’s cool! You guys should invite us to come over too when you hang out!"

    show hunter talking2 at p8_4a
    voice audio.hunter_v_conjunction2c
    hu "If that’s the case, I should try to convince my parents to stay here longer so I can join you guys."
    hu "I bet it would be fun to spend time together outside of camp too!"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p8_5a
    show yoichi2 talking3 at p8_5a
    voice audio.yoichi_v_conjunction1a1
    yi "Guess I’ll really be stuck here by myself without all of you guys around. I don’t have anywhere else to go, after all."
    yi "Not that it’s a bad thing. I get to have free food here. And my puppies are here to keep me company."

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p8_5a
    show yoichi confident3 at p8_5a
    voice audio.yoichi_v_apology5
    yi "Yoshi could always use some help with all the stuff for next year's batch, anyway."

    show hiro surprised1 at p8_2a
    voice audio.hiro_v_panic1
    hi "What?! You mean you live here at Camp Buddy?! How come you never told us that?!"

    hide yoichi_camp
    hide yoichi confident3
    show yoichi2_camp at p8_5a
    show yoichi2 talking3 at p8_5a
    voice audio.yoichi_v_conjunction1a1
    yi "Well, now you know. It’s no big deal."

    show natsumi surprised2 at p8_1a
    voice audio.natsumi_v_surprised2
    n "Oh, now the reason you’re always enrolled here every year makes sense!"

    show keitaro talking2 at p8_3a
    voice audio.keitaro_v_conjunction2c
    k "That actually had me a bit worried…"
    k "Maybe I could stay here during the off season too? To help take care of the puppies?"

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p8_5a
    show yoichi angry1 at p8_5a
    voice audio.yoichi_v_unimpressed2
    yi "Don’t be stupid! I’m no baby! I know you have your own life out there to deal with!"

    show yoichi confident3 at p8_5a
    voice audio.yoichi_v_apology5
    yi "I’ll be fine here! "
    yi "Instead of hanging around Hiro, you can just come here instead!"

    show hiro angry1 at p8_2a
    voice audio.hiro_v_hey2
    hi "Hey! Don’t listen to him, Keitaro! "

    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_yoichi3
    n "You know you’re not a prisoner here, Yoichi - you can always join us when we hang out too."

    hide yoichi_camp
    hide yoichi confident3
    show yoichi2_camp at p8_5a
    show yoichi2 thinking1 at p8_5a
    voice audio.yoichi_v_thinking3
    yi "Hmm… I’ve never really been invited to come and hang out before. That’s all pretty new to me."

    show hunter talking3 at p8_4a
    voice audio.hunter_v_conjunction4c1
    hu "That sounded like something I would say…"

    hide yoichi2_camp
    hide yoichi2 thinking1
    show yoichi_camp at p8_5a
    show yoichi talking1 at p8_5a
    voice audio.yoichi_v_hey1
    yi "How about you three? You guys have been awfully quiet!"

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
    yi "What the hell… You’re starting to sound like Natsumi…"
    yi "Now I kinda want the old one back. But minus the jerk factor, of course!"

    show keitaro compassion1 at p8_3a
    voice audio.keitaro_v_aww1
    k "Aww~ Don’t say that about Taiga. He’s a really good guy now!"

    show taiga2 thinking5 at p8_7a
    voice audio.taiga2_v_thinking1c
    t "Yoichi, maybe if we were closer last year, I wouldn’t have even ended up doing all those stupid things."

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p8_5a
    show yoichi2 playful3 at p8_5a
    voice audio.yoichi_v_hah1
    yi "HA! There’s no way we would’ve bonded that much! It was every man for himself last year!"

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
    yi "Here’s a tip, Taiga. You can bully this dork all the time, and he won’t mind! I’ll teach you all the clever ways to tease someone without getting into actual trouble!"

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
    show keitaro relief4 at left2
    show yoichi2_camp at right2
    show yoichi2 normal1 at right2
    with dissolve

    voice audio.keitaro_v_relief2
    k "Phew… We finally made it!"
    k "I guess this really is our last time camping outside together, isn’t it, Yoichi?"

    show yoichi2 talking3 at right2
    voice audio.yoichi_v_soo1e
    yi "Yeah…"

    show keitaro confused3 at left2
    voice audio.keitaro_v_yoichi9
    k "Hmm? Is something the matter, Yoichi?"

    show yoichi2 talking4 at right2
    voice audio.yoichi_v_confused1
    yi "You’ll really be leaving camp tomorrow, huh?"
    yi "I won’t be able to wake up to your scent anymore… "

    show keitaro worry1 at left2
    voice audio.keitaro_v_yoichi5
    k "Aww… Yoichi…"
    k "If you want, I can find another way to-"

    show yoichi2 thinking1 at right2
    voice audio.yoichi_v_thinking2
    yi "I already told you, didn’t I? I can take care of myself and the puppies while you’re out there."

    show yoichi2 sad5 at right2
    voice audio.yoichi_v_sad5
    yi "It’s just… I…"

    $ renpy.pause (1.0, hard=True)
    show yoichi2 sigh1 at right2
    voice audio.yoichi_v_sigh2
    yi "I’m really going to miss having you here, you know…"

    hide keitaro_camp_camera
    hide keitaro worry1
    show keitaro2_camp_camera at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_yoichi5
    k "Yoichi…"

    hide yoichi2_camp
    hide yoichi2 sad5
    show yoichi_camp at right2
    show yoichi talking3 at right2
    voice audio.yoichi_v_thinking3
    yi "Anyway, I wanted you to have this."

    show cg_fade at truecenter
    show fx_yoichi10 at fx_pos with dissolve

    voice audio.keitaro_v_oh3
    k "That’s Yuki’s collar…!"

    voice audio.yoichi_v_rush4d
    yi "Keep it."

    voice audio.keitaro_v_surprised9
    k "E-Eh..? W-Why are you giving it to me? This is important to you, isn’t it?"

    hide cg_fade
    hide fx_yoichi10
    with dissolve

    show yoichi talking3 at right2

    yi "Yeah… But so are you. "

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    show keitaro_camp_camera_blush2 at left2
    show keitaro compassion3 at left2
    k "..."

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_apology5
    yi "But don’t get the wrong idea here. I’m only asking you to hold on to it while you’re not here with me."

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at right2
    show yoichi2 talking4 at right2
    voice audio.yoichi_v_soo1a
    yi "So, now that you have something that belongs to me, you better come back here to give it back. You got that?"

    hide keitaro_camp_camera_blush2
    hide keitaro compassion3
    show keitaro_camp_camera at left2
    show keitaro compassion2 at left2
    voice audio.keitaro_v_agree5a
    k "Got it, Yoichi… I’ll make sure to keep it safe!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_gratitude2
    k "Thank you, Yoichi!"

    show yoichi2 angry3 at right2
    voice audio.yoichi_v_whatever3
    yi "W-Whatever…"

    if sidequest_hiro == True:
        show keitaro_camp_camera at left
        show keitaro talking1 at left
        show yoichi2_camp at center
        show yoichi2 normal1 at center
        with move

        show hiro_camp at right
        show hiro talking1 at right
        with dissolve

        voice audio.hiro_vsy14_line1
        hi "HEY! Wolfboy!"

        show yoichi2 playful1 at center
        voice audio.yoichi_vsy14_line1
        yi "Ugh, what do you want, Hiro?"

        show hiro panic2 at right
        voice audio.hiro_vsy14_line2
        hi "Hngh… I’m still not used to you calling me by my name…"

        hide hiro_camp
        hide hiro panic2
        show hiro2_camp at right
        show hiro2 talking3 at right
        voice audio.hiro_vsy14_line3
        hi "B-But listen… I kinda have something I wanted to say to you before we leave the camp tomorrow…"

        show yoichi2 confused3 at center
        voice audio.yoichi_vsy14_line2
        yi "Huh? What's with the sudden drama, Torch-head?"

        show hiro2 shy2 at right
        voice audio.hiro_vsy14_line4
        hi "W-Well… I…"

        voice audio.hiro_vsy14_line5
        hi "I…"

        show yoichi2 angry1 at center
        voice audio.yoichi_vsy14_line3
        yi "Come on. Spit it out already! You cockblocked us way too many times already, so this better be something important!"

        show hiro2 angry1 at right
        voice audio.hiro_vsy14_line6
        hi "Give me a second!! This isn’t as easy as you think!"

        show hiro2 sigh1 at right
        voice audio.hiro_vsy14_line7
        hi "Y-You…"

        voice audio.hiro_vsy14_line8
        hi "You win…"

        show yoichi2 confused3 at center
        voice audio.yoichi_vsy14_line4
        yi "Huh? I win what?"

        show hiro2 talking1 at right
        voice audio.hiro_vsy14_line9
        hi "Well… Remember all those competitions we had? I was keeping count on all of them the whole time."

        voice audio.hiro_vsy14_line10
        hi "I did the math, and the score’s twenty-one to twenty."

        show hiro2 talking3 at right
        voice audio.hiro_vsy14_line11
        hi "So, yeah. I guess you win…"

        hide yoichi2_camp
        hide yoichi2 confused3
        show yoichi_camp at center
        show yoichi annoyed1 at center
        voice audio.yoichi_vsy14_line5
        yi "What the hell are you talking about, Hiro? "

        show yoichi talking1 at center
        voice audio.yoichi_vsy14_line6
        yi "You’re coming back next year, right? We’ll settle the score for real once you get back then! "

        voice audio.yoichi_vsy14_line7
        yi "Besides, I won’t be happy ‘til I’ve won twice as much as you have! "

        hide hiro2_camp
        hide hiro2 talking3
        show hiro_camp at right
        show hiro surprised2 at right
        hi "...!"

        show hiro talking2 at right
        voice audio.hiro_vsy14_line12
        hi "F-Fine! You’ll regret giving me another chance, Yoichi!"

        voice audio.hiro_vsy14_line13
        hi "I’ll beat you in every game we play next year, and that’s that!"

        show yoichi playful1 at center
        voice audio.yoichi_vsy14_line8
        yi "Hah! Looking forward to it, Hiro. You better bring your ‘A’ game!"

        show hiro talking1 at right
        voice audio.hiro_vsy14_line14
        hi "You bet! Anyway, now that’s out of the way, I gotta go help Bro-Aiden with dinner tonight – see you guys soon!"

        hide hiro_camp
        hide hiro talking1
        with dissolve

        show keitaro_camp_camera at left2
        show keitaro smile2 at left2
        show yoichi_camp at right2
        show yoichi annoyed1 at right2
        with move

        voice audio.keitaro_vsy14_line1
        k "Hehe~"

        show yoichi annoyed1 at right2
        voice audio.yoichi_vsy14_line9
        yi "W-What?"

        show keitaro talking1 at left2
        voice audio.keitaro_vsy14_line2
        k "You and Hiro are just such close friends~ I’m so glad you two get along much better now!"

        voice audio.keitaro_vsy14_line3
        k "And he did just call you by your name too~"

        hide yoichi_camp
        hide yoichi annoyed1
        show yoichi2_camp at right2
        show yoichi2 annoyed2 at right2
        voice audio.yoichi_vsy14_line10
        yi "Hmph! Whatever! He’s still as annoying as always!"

        voice audio.yoichi_vsy14_line11
        yi "But, you know, it definitely wouldn’t be the same without him around."

        show yoichi2_camp at right2
        show yoichi2 normal1 at right2
        show keitaro_camp_camera at left2
        show keitaro normal1 at left2
        with move
    if sidequest_aiden == True:
        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show yoichi2_camp at center
        show yoichi2 normal1 at center
        with move

        show aiden_camp at right
        show aiden talking1 at right
        with dissolve

        voice audio.aiden_vsy15_line1
        a "Hey there, lovebirds!"

        show keitaro talking2 at left
        voice audio.keitaro_vsy15_line1
        k "A-Ah, hello, Sir Aiden!"

        show aiden playful2 at right
        voice audio.aiden_vsy15_line2
        a "You two seem closer than before~ Did something change?"

        show keitaro awkward1 at left
        voice audio.keitaro_vsy15_line2
        k "W-Well…"

        hide yoichi2_camp
        hide yoichi2 normal1
        show yoichi_camp at center
        show yoichi talking2 at center
        voice audio.yoichi_vsy15_line1
        yi "Yeah! Keitaro and I are a family now!"

        show keitaro talking2 at left
        voice audio.keitaro_vsy15_line3
        k "Y-Yoichi!"

        show aiden surprised1 at right
        voice audio.aiden_vsy15_line3
        a "Whoa! That’s a huge step up! But good for you two~"

        voice audio.aiden_vsy15_line4
        a "I’ll admit that I was pretty worried about you the other day, Yoichi, but this explains why you were able to bounce back so quick!"

        show aiden talking1 at right
        voice audio.aiden_vsy15_line5
        a "Anyway, I didn’t come over here just to embarrass you two! Check this out, Yoichi!"

        show aiden_camp at right2
        show aiden talking1 at right2
        with move

        hide yoichi_camp
        hide yoichi talking2
        show yoichi2_camp at center
        show yoichi2 confused3 at center
        voice audio.yoichi_vsy15_line2
        yi "What’s this? “Aiden’s 12-Month Special Workout Plan”?"

        show aiden talking3 at right2
        voice audio.aiden_vsy15_line6
        a "Yup! I came up with an intense workout plan I’m gonna follow between this term and the next one!"

        voice audio.aiden_vsy15_line7
        a "What do you say, do you want in too?"

        hide yoichi2_camp
        hide yoichi2 confused3
        show yoichi_camp at center
        show yoichi excited1 at center
        voice audio.yoichi_vsy15_line3
        yi "You bet! That sounds kick-ass! "

        voice audio.yoichi_vsy15_line4
        yi "Plus, this is probably the only book you’ll ever get me to read, hehe!"

        show aiden talking2 at right2
        voice audio.aiden_vsy15_line8
        a "Alright! I thought you’d say yes! Better be ready, Keitaro, 'cause when you come back to camp next year, Yoichi’s gonna be bigger and sexier than ever~"

        show keitaro surprised1 at left
        voice audio.keitaro_vsy15_line4
        k "H-Huh?"

        show yoichi playful1 at center
        voice audio.yoichi_vsy15_line5
        yi "Hehe, with how crazy Keitaro is about my body now, I bet he’ll be throwing himself all over me once I get even buffer next year!"

        show keitaro shy4 at left
        voice audio.keitaro_vsy15_line5
        k "Y-Yoichi! That’s embarrassing!"

        show aiden laugh2 at right2
        voice audio.aiden_vsy15_line9
        a "Hahaha! Well, I’m looking forward to it, little bro! It’ll be great to have a partner for a change!"

        show keitaro talking2 at left
        voice audio.keitaro_vsy15_line6
        k "Oh, does that mean you’re gonna be working here full-time, Sir Aiden?"

        hide aiden_camp
        hide aiden laugh2
        show aiden2_camp at right2
        show aiden2 grin1 at right2
        voice audio.aiden_vsy15_line10
        a "Yep! I am a scoutmaster now after all!"

        show keitaro confused3 at left
        voice audio.keitaro_vsy15_line7
        k "But what about your plans to finish college? I remember you told me that was the whole reason you were working here."

        show aiden2 playful4 at right2
        voice audio.aiden_vsy15_line11
        a "Hehe~! A few years ago, when I applied for a job in this camp, all I wanted was to save enough money to get that sweet sports and recreation degree!"

        voice audio.aiden_vsy15_line12
        a "I actually saved more than enough for it already, but when I look at myself, where I am today…"

        voice audio.aiden_vsy15_line13
        a "I already feel so fulfilled as a helper, and now, as a scoutmaster here at Camp Buddy."

        voice audio.aiden_vsy15_line14
        a "And that degree I’m trying to get? I’m already doing WAY more than that here!"

        show keitaro grin1 at left
        voice audio.keitaro_vsy15_line8
        k "Oh yeah…! That makes sense!"

        show aiden2 thinking5 at right2
        voice audio.aiden_vsy15_line15
        a "Well… A part of me still wants to get that degree to be a legitimate pro! All the cool stuff I’d learn would be helpful for Camp Buddy too!"

        voice audio.aiden_vsy15_line16
        a "I’m not sure if I should continue studying or focus on helping the camp first, though."

        voice audio.aiden_vsy15_line17
        a "Either way, it will all depend on what I decide!"

        show yoichi angry1 at center
        voice audio.yoichi_vsy15_line6
        yi "Would you two stop with all that adult crap?!"

        show aiden2 laugh1 at right2
        voice audio.aiden_vsy15_line18
        a "Haha! You’re right, bro! This is our last day; we should all be having tons of fun! "

        hide aiden2_camp
        hide aiden2 laugh1
        show aiden_camp at right2
        show aiden talking1 at right2
        voice audio.aiden_vsy15_line19
        a "Anyway, I need to go and make sure everything is all set for dinner tonight!"

        hide yoichi_camp
        hide yoichi playful1
        show yoichi2_camp at center
        show yoichi2 normal1 at center
        voice audio.aiden_v_goodbye2
        voice audio.aiden_vsy15_line20
        a "See you guys later! Enjoy the evening!"

        hide aiden_camp
        hide aiden talking1
        with dissolve

        show yoichi2_camp at right2
        show yoichi2 normal1 at right2
        show keitaro_camp_camera at left2
        show keitaro normal1 at left2
        with move

    if sidequest_felix == True:
        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show yoichi2_camp at center
        show yoichi2 normal1 at center
        with move

        show felix_camp at p5_5
        show felix talking1 at p5_5
        with dissolve

        voice audio.felix_vsy16_line1
        f "U-Umm..."

        voice audio.keitaro_vsy16_line1
        k "Oh, Yoichi, someone’s behind you…"

        hide yoichi2_camp
        hide yoichi2 normal1
        show yoichi_camp at center
        show yoichi talking2 at center
        voice audio.yoichi_vsy16_line1
        yi "I know that’s you, Snowball. If you want something, come here and spit it out."

        show felix_camp at right
        show felix talking1 at right
        with move

        voice audio.felix_vsy16_line2
        f "Ah, hello, Keitaro and Yoichi. I’m sorry; I didn’t mean to bother you two."

        show yoichi confused1 at center
        voice audio.yoichi_vsy16_line2
        yi "Huh? What’s with the shy guy act, Snowball? Camp’s almost over, and I thought we were done with that."

        show felix shy1 at right
        voice audio.felix_vsy16_line3
        f "A-Actually, I came here to tell you something about that…"

        show yoichi talking1 at center
        voice audio.yoichi_vsy16_line3
        yi "Let’s hear it then!"

        show felix talking6 at right
        voice audio.felix_vsy16_line4
        f "W-Well… I wanted to thank you for everything you’ve done for me throughout the camp…"

        show yoichi confused3 at center
        voice audio.yoichi_vsy16_line4
        yi "Huh? What’s up with this cheesy crap?!"

        show felix confused2 at right
        voice audio.felix_vsy16_line5
        f "A-Ah… It’s just, when I first came here, I had no idea about what the real world or anything outside of my family was like…"

        show felix talking2 at right
        voice audio.felix_vsy16_line6
        f "There were lots of times that I know I was whiny or acted spoiled, but you were there to help me figure out what I was doing wrong."

        show felix talking3 at right
        voice audio.felix_vsy16_line7
        f "So I wanted to thank you for that."

        show yoichi annoyed1 at center
        voice audio.yoichi_vsy16_line5
        yi "Tch. I-I didn’t do any of that for you, of course! I only yelled at you-"

        show felix confident2 at right
        voice audio.felix_vsy16_line8
        f "-So that I’d stop annoying you. Yep, I know, Yoichi, hehe~"

        show yoichi panic2 at center
        voice audio.yoichi_vsy16_line6
        yi "Ghhh! Quit trying to read my mind, you weirdo!"

        show felix laugh2 at right
        voice audio.felix_vsy16_line9
        f "Haha, anyway, I also wanted to offer you and Keitaro the chance to come by and hang out with me during the school year."
        voice audio.felix_vsy16_line10
        f "I really do owe you two a lot, and I’d love to repay you by treating you to a weekend of luxury!"

        show keitaro excited1 at left
        voice audio.keitaro_vsy16_line2
        k "Waahhh! R-Really, Felix? That’s so nice of you!"

        show felix surprised1 at right
        voice audio.felix_vsy16_line11
        f "Oh, it’s really not a big deal – it’s the least I could do for all the help you two have given me, after all."
        voice audio.felix_vsy16_line12
        f "So what do you say, Yoichi? Want to try living the high life for a weekend?"

        hide yoichi_camp
        hide yoichi panic2
        show yoichi2_camp at center
        show yoichi2 angry3 at center
        voice audio.yoichi_vsy16_line7
        yi "No thanks."

        show felix surprised2 at right
        voice audio.felix_vsy16_line13
        f "W-What, really…?"

        voice audio.yoichi_vsy16_line8
        yi "I’ve already told you before, I don’t care about money or anything fancy like that."
        voice audio.yoichi_vsy16_line9
        yi "If you wanna hang out, then let’s just hang out."

        show yoichi2 annoyed2 at center
        voice audio.yoichi_vsy16_line10
        yi "We don’t need any of that luxurious crap."

        show felix talking4 at right
        voice audio.felix_vsy16_line14
        f "O-Oh! A-Alright, Yoichi! I’d love to just spend time with you!"

        hide yoichi2_camp
        hide yoichi2 annoyed2
        show yoichi_camp at center
        show yoichi playful1 at center

        yi "That’s more like it! Though I wouldn’t say no to some high-class marshmallows~"

        hide keitaro_camp_camera
        hide keitaro excited1
        show keitaro2_camp_camera at left
        show keitaro2 worry1 at left
        voice audio.keitaro_vsy16_line3
        k "I don’t think those exist, Yoichi…"

        show felix talking1 at right
        voice audio.felix_vsy16_line15
        f "W-Well, here, let me give you both my phone number! I’ll call you both sometime after camp is over, and we can get together!"

        show yoichi talking2 at center
        voice audio.yoichi_vsy16_line12
        yi "Sounds good to me – you can come back to the camp and spend time here with me and the pups anytime!"

        show felix talking3 at right
        voice audio.felix_vsy16_line16
        f "Thanks, Yoichi. Anyway, I promised Seto that I’d give him my number too, so let me go and find him!"

        show felix talking2 at right
        voice audio.felix_vsy16_line17
        f "Bye, guys!"

        hide keitaro2_camp_camera
        hide keitaro2 worry1
        show keitaro_camp_camera at left
        show keitaro talking1 at left
        hide yoichi_camp
        hide yoichi playful1
        show yoichi2_camp at center
        show yoichi2 normal1 at center
        voice audio.keitaro_vsy16_line4
        k "Bye, Felix!"

        hide felix_camp
        hide felix talking2
        with dissolve

        show keitaro_camp_camera at left2
        show keitaro compassion1 at left2
        show yoichi2_camp at right2
        show yoichi2 normal1 at right2
        with move

        voice audio.keitaro_vsy16_line5
        k "Aww~ Weren’t you touched, Yoichi? Felix was so grateful to you for taking care of him!"

        show yoichi2 annoyed1 at right2
        voice audio.yoichi_vsy16_line13
        yi "I told you I wasn’t taking care of him or anything like that!"

        show keitaro talking1 at left2
        voice audio.keitaro_vsy16_line6
        k "But it’s thanks to you that he’s so much more positive and open now! "
        voice audio.keitaro_vsy16_line7
        k "You might not know it, but you actually guided him and gave him advice a couple times through the term! "

        show keitaro playful1 at left2
        voice audio.keitaro_vsy16_line8
        k "It just goes to show how nice you really are~!"

        show yoichi2 angry1 at right2
        voice audio.yoichi_vsy16_line14
        yi "GAH! Stop that, Keitaro! You know I don’t like this kind of corny crap!"

        show keitaro laugh1 at left2
        voice audio.keitaro_vsy16_line9
        k "Hahaha!"

        show yoichi2_camp at right2
        show yoichi2 normal1 at right2
        show keitaro_camp_camera at left2
        show keitaro normal1 at left2
        with move
    if sidequest_yoshinori == True:
        show yoichi2 thinking1 at right2
        voice audio.yoichi_vsy17_line1
        yi "Anyway, I was thinking…"

        show keitaro worry1 at left2
        voice audio.keitaro_vsy17_line1
        k "Hmm? What is it, Yoichi?"

        show yoichi2 talking1 at right2
        voice audio.yoichi_vsy17_line2
        yi "There’s something I gotta do…"

        show keitaro confused3 at left2
        voice audio.keitaro_vsy17_line2
        k "Huh, what do you mean?"

        show yoichi2 talking1 at right2
        voice audio.yoichi_vsy17_line3
        yi "Just follow me…"

        voice audio.keitaro_vsy17_line3
        k "O-Okay…!"

        show keitaro_camp_camera at left
        show keitaro confused3 at left
        show yoichi2_camp at center
        show yoichi2 angry1 at center
        with move

        show yoshinori_camp at right
        show yoshinori angry1 at right
        with dissolve

        voice audio.yoichi_vsy17_line4
        yi "Hey! Yoshi!"

        show yoshinori talking2 at right
        voice audio.yoshinori_vsy17_line1
        yo "Oh, Yoichi? What brings you here? Are you hungry?"
        voice audio.yoshinori_vsy17_line2
        yo "Or is our last party getting a little too boring for you? Haha!"

        hide yoichi2_camp
        hide yoichi2 angry1
        show yoichi2_camp_blush2 at center
        show yoichi2 angry2 at center
        yi "..."

        show yoichi2_camp_blush2 at right2
        show yoichi2 angry2 at right2
        with move

        yi "*hugs Yoshinori*"

        show yoshinori surprised1 at right
        voice audio.yoshinori_vsy17_line3
        yo "Y-Yoichi…?!"

        show yoichi2 shy1 at right2
        voice audio.yoichi_vsy17_line7
        yi "T-Thank you… For everything…"

        show yoshinori surprised2 at right
        voice audio.yoshinori_vsy17_line4
        yo "O-Oh…! For what, Yoichi? "

        show yoshinori confused1 at right
        voice audio.yoshinori_vsy17_line5
        yo "Is your tummy upset? You’re acting rather unusual right now!"

        show yoichi2 annoyed1 at right2
        voice audio.yoichi_vsy17_line8
        yi "S-Shut up and just listen to what I have to say, got that?!"

        show yoshinori compassion1 at right
        voice audio.yoshinori_vsy17_line6
        yo "O-Of course, Yoichi… Here, I’m listening."

        show yoichi2 shy1 at right2
        voice audio.yoichi_vsy17_line9
        yi "You… *gulp*"
        voice audio.yoichi_vsy17_line10
        yi "Y-You’ve really been there for me more than most people ever have…"

        show yoichi2 talking3 at right2
        voice audio.yoichi_vsy17_line11
        yi "I really… I… I look up to you…"

        show yoshinori compassion1 at right
        voice audio.yoshinori_vsy17_line7
        yo "Y-Yoichi…"

        show yoichi2 shy1 at right2
        voice audio.yoichi_vsy17_line12
        yi "It’s 'cuz of you that I got to know what it’s like to have a dad."

        show yoshinori smile1 at right
        voice audio.yoshinori_vsy17_line8
        yo "You’ve never said anything like this before…"

        show yoichi2_camp_blush2 at center
        show yoichi2 angry3 at center
        with move

        voice audio.yoichi_vsy17_line13
        yi "W-Well, don’t expect me to say that again! I-I just figured that… after everything that’s happened… "

        hide yoichi2_camp_blush2
        hide yoichi2 angry3
        show yoichi_camp at center
        show yoichi angry4 at center
        voice audio.yoichi_vsy17_line14
        yi "GAH! You know what I’m trying to say!"

        show yoshinori talking1 at right
        voice audio.yoshinori_vsy17_line9
        yo "I do, Yoichi. And I’m so glad to hear that from you."

        show yoshinori compassion1 at right
        voice audio.yoshinori_vsy17_line10
        yo "It’s an absolute honor that you see me as your father!"

        show yoshinori laugh1 at right
        voice audio.yoshinori_vsy17_line11
        yo "Haha! So this is what having a son feels like!"

        show yoichi angry1 at center
        voice audio.yoichi_vsy17_line15
        yi "Stop making this more cheesy than it already is, you old man!!"

        show yoshinori laugh2 at right
        voice audio.yoshinori_vsy17_line12
        yo "Now you’re really making me feel old, hahaha!"

        play sound camerashot
        show keitaro compassion1 at left
        voice audio.keitaro_vsy17_line4
        k "Aww~ This is so precious…" with flash

        show yoichi panic1 at center
        voice audio.yoichi_vsy17_line16
        yi "Not you too, Keitaro! And did you just take a picture?!"

        show keitaro laugh1 at left
        voice audio.keitaro_vsy17_line5
        k "Yeah! You hugging Scoutmaster Yoshi is the cutest thing ever!"

        show yoshinori excited1 at right
        voice audio.yoshinori_vsy17_line13
        yo "Oh! Please give me a copy, Keitaro! Something so rare might not ever happen again! Hahaha!"

        hide yoichi_camp
        hide yoichi panic1
        show yoichi2_camp at center
        show yoichi2 sigh1 at center
        voice audio.yoichi_vsy17_line17
        yi "*sigh* I give up. You two are the lamest guys ever."

        show yoshinori talking2 at right
        voice audio.yoshinori_v_rush2
        voice audio.yoshinori_vsy17_line14
        yo "Haha, now come on and let’s all go sit around the campfire together!"
        voice audio.yoshinori_vsy17_line15
        yo "Let’s make this last night in Camp Buddy the best ever!"

    if sidequest_yoshinori == False:
        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show yoichi2_camp at center
        show yoichi2 normal1 at center
        with move

        show yoshinori_camp at right
        show yoshinori talking1 at right
        with dissolve


        yo "Hey there, you two! It’s already to time to gather up around the campfire! Everything is all set up!"

        hide yoshinori_camp
        hide yoshinori talking1
        show yoshinori2_camp at right
        show yoshinori2 talking2 at right
        voice audio.yoshinori_v_confident1
        yo "Follow me!"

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

    voice audio.keitaro_vsy18_line1
    k "{i}(I’ve come a long way since I joined Camp Buddy and met Yoichi.){/i}"

    voice audio.keitaro_vsh19_line2
    k "{i}(Remembering all of the events that happened during my stay here… it all feels just like yesterday.){/i}"

    voice audio.keitaro_vsh19_line3
    k "{i}(Making new friends… Going out on adventures… Doing exciting camp activities… Celebrating and partying like a big family…){/i}"

    voice audio.keitaro_vsy18_line2
    k "{i}(At first, everyone at camp thought Yoichi was just a troublemaker… But I always believed that there was more to him than met the eye…){/i}"

    voice audio.keitaro_vsy18_line3
    k "{i}(Once I got to know him, I saw that Yoichi was actually sincere and kind, and that his toughness was just a mask he put on to hide his past…){/i}"

    voice audio.keitaro_vsy18_line4
    k "{i}(Before long, we were close. And I realized that I had fallen in love with him…){/i}"

    voice audio.keitaro_vsy18_line5
    k "{i}(After everything we’d been through, I’m so glad to know he feels the same for me!){/i}"

    voice audio.keitaro_vsh19_line6
    k "{i}(It's amazing what can happen in such a short period of time.){/i}"

    voice audio.keitaro_vsh19_line7
    k "{i}(I used to feel afraid when I thought that I could forget all of these things in the future…){/i}"

    voice audio.keitaro_vsh19_line8
    k "{i}(But this place has made me realize that what's truly important, is enjoying every moment to the fullest with people you love and care for.){/i}"

    voice audio.keitaro_vsh19_line9
    k "{i}(Even without all the pictures I've taken, I don't think I can ever forget everything that's happened.){/i}"

    voice audio.keitaro_vsy18_line6
    k "{i}(I know that all of the memories I’ve shared with Yoichi and everyone else at Camp Buddy will always be in my heart!){/i}"
    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)

    voice audio.keitaro_vsy18_line7
    k "{i}It feels bittersweet to say goodbye to everyone, especially Yoichi.{/i}"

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

    $ after_credits = "day341_yoichige"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
