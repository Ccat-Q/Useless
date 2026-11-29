label day34_hirobe:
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
    show keitaro normal1 at center
    voice audio.keitaro_v_agree5d
    k "There we go! I’ve finished updating my journal!"

    show cg_fade at truecenter
    show fx_newjournal at fx_pos with Dissolve(0.25)

    k "{i}(I can’t believe that this new journal is almost full as well.){/i}"
    k "{i}(When I first came to Camp Buddy, the only thing on my mind was to make as many great memories as possible.){/i}"
    k "{i}(I wanted to keep those memories forever with the pictures I took and everything I wrote in my journal.){/i}"
    k "{i}(But when my first journal was ruined, I thought the memories I tried to preserve were gone as well.){/i}"
    k "{i}(I was wrong.){/i}"
    k "{i}(Everyone put their heart and soul into making this new journal. It’s proof that all the times we spent together were remembered and always will be.){/i}"
    k "{i}(To think that all of this happened in just the one month I’ve been staying here.){/i}"
    k "{i}(And now that there’s just today left before the camp ends…){/i}"

    hide cg_fade
    hide fx_newjournal
    with dissolve

    show keitaro relief1 at center
    voice audio.keitaro_v_relief2
    k "Phew…! I’m probably thinking about this a lot more than I should."

    show keitaro_sleep at left2
    show keitaro relief1 at left2
    with move

    show hiro_sleep at right2
    show hiro talking2 at right2
    with dissolve

    voice audio.hiro_v_greeting1
    hi "Hey, Keitaro! You’re up early."

    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh3
    k "Oh, Hiro! I was just updating my journal… We only have today before the term ends after all!"

    hide hiro_sleep
    hide hiro talking2
    show hiro2_sleep at right2
    show hiro2 sad4 at right2
    voice audio.hiro_v_agree4a
    hi "Yeah…"

    show hiro2_sleep at p4_4
    show hiro2 sad4 at p4_4
    show keitaro_sleep at p4_3
    show keitaro surprised1 at p4_3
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

    show hiro2_sleep at p5_4
    show hiro2 sad4 at p5_4
    show keitaro_sleep at p5_3
    show keitaro surprised1 at p5_3
    show natsumi_sleep at p5_1
    show natsumi surprised2 at p5_1
    show hunter_sleep at p5_2
    show hunter talking2 at p5_2
    with move

    show yoichi2_sleep at p5_5
    show yoichi2 angry3 at p5_5
    with dissolve

    voice audio.yoichi_v_annoyed5b2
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

    hide hiro2_sleep
    hide hiro2 sad4
    show hiro_sleep at p5_4
    show hiro talking1 at p5_4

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
    show yoshinori talking2 at p6_6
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

    voice audio.natsumi_v_agree5a
    n "Okay, guys! Let’s-"

    voice audio.yoichi_v_agree2a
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

    scene bg_messhall_party3_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound messhall loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hiro2_camp at p5_2
    show hiro2 normal1 at p5_2
    show keitaro2_camp_camera at p5_3
    show keitaro2 thinking1 at p5_3
    show hunter2_camp at p5_4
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
    show hunter2_camp at p8_4a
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


    t "Are you guys excited for today’s activity?!"

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at p8_3a
    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_oh3
    k "Oh! Good morning, Taiga!"

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at p8_2a
    show hiro confused1 at p8_2a
    voice audio.hiro_v_thinking3a
    hi "Wait a minute. Did you just say ‘activity’?"

    show taiga2 talking6 at p8_7a

    t "Yeah! I heard from the scoutmasters that we’re doing something away from the camp today!"

    show natsumi confused2 at p8_1a
    voice audio.natsumi_v_confused2a
    n "Away from the camp? You mean like a camping trip?"

    show hunter2 thinking1 at p8_4a
    voice audio.hunter_v_suspicious2
    hu "That doesn’t sound right… The scoutmasters usually tell us ahead of time if we’re going on an outdoor camping trip to give us time to prepare."

    show taiga2 thinking1 at p8_7a

    t "Well, it’s what I heard. "

    show eduard talking1 at p8_8a
    voice audio.eduard_v_celebrate10c
    e "Aren’t you all excited? They might bring us somewhere fancy like a theater or an opera house! That would be soooooo lovely~"

    show lee thinking2 at p8_6a
    voice audio.lee_v_conjunction3a1
    l "I prefer going to someplace educational like a science emporium or a planetarium!"

    show yoichi2 annoyed4 at p8_5a
    voice audio.yoichi_v_omg1
    yi "Oh God, please no. Both of those ideas will literally kill me."

    show natsumi_camp at p10_3a
    show natsumi confused2 at p10_3a
    show hiro_camp at p10_4a
    show hiro confused1 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro talking1 at p10_5a
    show hunter2_camp at p10_6a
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
    show seto talking3 at p10_2a
    with dissolve

    voice audio.seto_v_conjunction3a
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
    voice audio.keitaro_v_sure1
    k "Of course, we’d love to! Isn’t that right, everyone?"

    hide hunter2_camp
    hide hunter2 surprised1
    show hunter_camp at p10_6a
    show hunter compassion3 at p10_6a
    voice audio.hunter_v_err1b1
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
    n "Ah! The scoutmasters are ready to make the announcement! Line up, everyone!"

    hide felix_camp
    hide felix laugh1
    hide seto_camp
    hide seto compassion4
    hide natsumi_camp
    hide natsumi surprised2
    hide hiro_camp
    hide hiro talking2
    hide keitaro_camp_camera
    hide keitaro talking1
    hide hunter_camp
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

    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    show goro_camp at p4_2
    show goro normal2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show aiden2_camp at p4_4
    show aiden2 normal1 at p4_4
    with dissolve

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

    show yuri talking2 at p4_1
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

    show felix_camp at p10_1a
    show felix normal2 at p10_1a
    show seto_camp at p10_2a
    show seto normal2 at p10_2a
    show natsumi_camp at p10_3a
    show natsumi surprised1 at p10_3a
    show hiro_camp at p10_4a
    show hiro excited2 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro amazed2 at p10_5a
    show hunter_camp at p10_6a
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

    show keitaro talking2 at p10_5a
    voice audio.keitaro_v_oh3
    k "I’ve gotta take plenty of pictures while we’re all still together!"

    play sound camerashot
    hide yoichi2_camp
    hide yoichi2 grin1
    show yoichi_camp at p10_7a
    show yoichi annoyed4 at p10_7a
    voice audio.yoichi_v_surprised2a
    yi "GAH! Would you stop that, Frogboy?! You’re gonna blind me with all those flashes!" with flash

    show hiro laugh1 at p10_4a
    voice audio.hiro_v_laugh1
    hi "Hahaha! Let him be, Wolfboy! You know how much Keitaro loves taking pictures!"

    show eduard laugh4 at p10_10a

    e "Yoohoo, Keitaro~ Your model’s over here!"

    show keitaro talking2 at p10_5a

    k "Oh yeah! I don’t have any pictures of you yet, Eduard!"

    show eduard laugh5 at p10_10a
    voice audio.eduard_v_laugh2
    e "You’re like totally missing out then~ Go ahead. I’ll bring it to the runway~"

    show keitaro_camp_camera at p10_9a
    show keitaro wink1 at p10_9a
    show hunter_camp at p10_5a
    show hunter amazed1 at p10_5a
    show yoichi_camp at p10_6a
    show yoichi annoyed4 at p10_6a
    show lee_camp at p10_7a
    show lee normal2 at p10_7a
    show taiga2_camp at p10_8a
    show taiga2 grin2 at p10_8a
    with move

    play sound camerashot
    show eduard playful1 at p10_10a
    voice audio.eduard_v_scheming1
    e "I’m serving you that sassy but never shady, prim and preppy model scout look~" with flash

    play sound camerashot
    show eduard relief2 at p10_10a
    voice audio.eduard_v_celebrate9c
    e "WORK." with flash

    play sound camerashot
    show eduard confident4 at p10_10a
    voice audio.eduard_v_celebrate8a
    e "SLAY." with flash

    show eduard relief3 at p10_10a
    voice audio.eduard_v_lee8
    e "Lee~ I need my retouch please!"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p10_6a
    show yoichi2 annoyed1 at p10_6a
    voice audio.yoichi_v_annoyed5b1
    yi "Brrrr… That Spaghetti-boy never fails to give me chills."

    show lee sigh4 at p10_7a
    voice audio.lee_v_sigh3
    l "*sigh* He’s always like this."

    show taiga2 annoyed4 at p10_8a
    voice audio.taiga2_v_wait1a
    t "Oh come on, Eduard. You’re gonna have Keitaro run out of film with just pictures of you."

    show keitaro talking1 at p10_9a
    voice audio.keitaro_v_compassion11
    k "It’s alright, Taiga! I brought extra!"

    play sound camerashot
    hide taiga2_camp
    hide taiga2 annoyed4
    show taiga_camp at p10_8a
    show taiga surprised1 at p10_8a
    t "...!" with flash

    show keitaro laugh3 at p10_9a
    voice audio.keitaro_v_laugh4
    k "Haha! I finally have a picture of you too, Taiga!"

    hide taiga_camp
    hide taiga surprised1
    show taiga2_camp at p10_8a
    show taiga2 thinking1 at p10_8a
    voice audio.taiga_v_question1a
    t "W-What? You seriously don’t have a single picture of me?"

    show keitaro laugh2 at p10_9a
    voice audio.keitaro_v_laugh1
    k "Haha, I was too afraid to take a picture of you back then!"
    k "I was worried you might hit me if I tried."

    show taiga2 shy6 at p10_8a
    voice audio.taiga2_v_disagree2a
    t "I-I wouldn’t go that far, you know…"
    t "Y-You can take as many pictures of me as you want anyway…"

    show keitaro_camp_camera at p10_5a
    show keitaro laugh2 at p10_5a
    show hunter_camp at p10_6a
    show hunter talking3 at p10_6a
    show yoichi2_camp at p10_7a
    show yoichi2 annoyed1 at p10_7a
    show lee_camp at p10_8a
    show lee sigh4 at p10_8a
    show taiga2_camp at p10_9a
    show taiga2 shy6 at p10_9a
    with move

    voice audio.hunter_v_surprised1
    hu "Ahh… I just remembered the first time Keitaro hiked in the forest with us. He kept taking pictures just like this."

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_agree2
    k "Yeah! Except this time we’re with more people! Isn’t this fun?!"

    show natsumi sigh1 at p10_3a
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    show hunter confused1 at p10_6a
    voice audio.hunter_v_natsumi2
    hu "What's with the sigh, Natsumi?"

    hide natsumi_camp
    hide natsumi sigh1
    show natsumi2_camp at p10_3a
    show natsumi2 compassion2 at p10_3a
    voice audio.natsumi_v_sigh2
    n "Ah… I was just thinking… I’m really going to miss all of this."

    show natsumi2 thinking1 at p10_3a
    voice audio.natsumi_v_thinking1
    n "I can’t believe this is the last time we’re all going out together."
    n "To be honest, this has been the only camp term that I didn’t want to end."

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p10_7a
    show yoichi annoyed4 at p10_7a
    voice audio.yoichi_v_conjunction1a1
    yi "Time flies when you’re having fun, after all."
    yi "Though I have to admit, it’ll be way more boring without you guys around. "

    show keitaro talking2 at p10_5a
    voice audio.keitaro_v_oh4
    k "Oh, that reminds me. What are you guys going to do after the camp?"

    hide hunter_camp
    hide hunter confused1
    show hunter2_camp at p10_6a
    show hunter2 talking2 at p10_6a
    voice audio.hunter_v_unsure2
    hu "I’ll probably fly back to my country with my parents and continue my studies."

    hide hiro_camp
    hide hiro excited2
    show hiro2_camp at p10_4a
    show hiro2 confused3 at p10_4a
    voice audio.hiro_v_surprised1a
    hi "Will you be able to come back next year, though?"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p10_6a
    show hunter compassion2 at p10_6a
    voice audio.hunter_v_unsure3
    hu "I hope I can. It will depend on if my parents are going to work here again next summer or not."

    show hunter smile2 at p10_6a
    hu "I’m really going to miss all the fun I had here at Camp Buddy. It’s pretty quiet back at home, and I don’t really have friends there."
    hu "So, I’ll do everything I can to convince them to let me come back."

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_natsumi6
    k "How about you, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p10_3a
    show natsumi talking1 at p10_3a
    voice audio.natsumi_v_unsure1d
    n "I’ll probably just go back to my studies like usual."
    n "Unlike Hunter, I live pretty close to this area so I can always pass by Camp Buddy whenever I’m heading to school."

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p10_4a
    show hiro talking2 at p10_4a
    voice audio.hiro_v_surprised1a
    hi "Oh, good for you, Natsumi!"

    show natsumi sad2 at p10_3a
    voice audio.natsumi_v_conjunction4
    n "I’ll definitely miss all of you, though… I’ve never gotten close to anyone like this before."

    show natsumi talking1 at p10_3a
    voice audio.natsumi_v_but3
    n "But I won't be lonely since my big brother will be there to hang out with me."
    n "At least, I’ll have him while you guys aren’t around."

    show keitaro talking2 at p10_5a
    voice audio.keitaro_v_yoichi9
    k "How about you, Yoichi?"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p10_7a
    show yoichi2 confused3 at p10_7a
    voice audio.yoichi_v_confused1
    yi "Huh? Didn’t I tell you guys already?"

    show natsumi talking3 at p10_3a
    voice audio.natsumi_v_disagree3a
    n "I’m afraid you haven’t yet, Yoichi…"

    show yoichi2 talking3 at p10_7a
    voice audio.yoichi_v_conjunction1a1
    yi "Well, I’ll be stuck here by myself without all of you guys around. I don’t have anywhere else to go, after all."
    yi "Not that it’s a bad thing. I get to have free food here."
    yi "Plus, Sheriff Brokeback could always use some help with all the stuff for next year's batch."

    show hiro surprised1 at p10_4a
    voice audio.hiro_v_panic1
    hi "What?! You mean you live here at Camp Buddy?! How come you never told us that?!"

    show yoichi2 talking3 at p10_7a
    voice audio.yoichi_v_conjunction1a1
    yi "Now you know. It’s no big deal."

    show natsumi surprised2 at p10_3a
    voice audio.natsumi_v_surprised2
    n "Oh, now the reason you’re enrolled here every year makes sense!"

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p10_7a
    show yoichi talking1 at p10_7a
    voice audio.yoichi_v_annoyed5b2
    yi "Enough of that! Frogboy, you and Torch-head haven’t told us what your plans after the summer are!"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at p10_5a
    show keitaro2 talking3 at p10_5a
    voice audio.keitaro_v_well1
    k "Nothing special – I’ll just be going back to school!"

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at p10_4a
    show hiro2 sigh3 at p10_4a
    voice audio.hiro_v_sigh1
    hi "*sigh* I’ll most likely be transferring to another school somewhere in the capital. So, I’m not sure if I’ll even be able to enroll in Camp Buddy again next year."
    hi "I might not be able to see you guys again…"

    hide keitaro2_camp_camera
    hide keitaro2 talking3
    show keitaro_camp_camera at p10_5a
    show keitaro angry1 at p10_5a
    voice audio.keitaro_v_hiro5
    k "Don’t say that, Hiro! I’m sure we’ll find a way to meet with everyone else again next summer!"

    show hunter compassion3 at p10_6a
    voice audio.hunter_v_compassion1b
    hu "And we’ll all pray for your mom’s recovery too!"

    hide hiro2_camp
    hide hiro2 sigh3
    show hiro_camp at p10_4a
    show hiro compassion3 at p10_4a
    voice audio.hiro_v_sad1
    hi "Aww~ Thank you! You guys really are the best!"

    show yoichi talking1 at p10_7a
    voice audio.yoichi_v_hey1
    yi "How about those three? They’ve been way too quiet!"

    hide taiga2_camp
    hide taiga2 shy6
    show taiga_camp at p10_9a
    show taiga surprised3 at p10_9a
    voice audio.taiga2_v_surprised2b
    t "O-Oh..! We’re just not used to being in a large group of friends like this."
    t "But we’re really enjoying listening to your stories. We never really got the chance to know about this stuff until now!"

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_compassion10
    k "Don’t be shy! Tell us your plans for after camp too! We all want to hear them!"

    show eduard talking1 at p10_10a
    voice audio.eduard_v_conjunction1c
    e "Well, if you insist~ I’ll be the one to go first~!"
    e "Lee and I actually go to the same school~ So, just like everybody else, we’ll be busy with all that again!"

    show eduard playful5 at p10_10a
    voice audio.eduard_v_thinking1b
    e "But if you’re going to ask me personally, I wanna pursue my dream and try to join a modeling agency~!"
    e "I wanna be proud of who I am, and I don’t care what anybody else thinks!"

    show eduard laugh5 at p10_10a
    voice audio.eduard_v_celebrate10c
    e "Soooo…. Yeahhh… Wish me luck~"

    show lee talking2 at p10_8a
    voice audio.lee_v_thinking2a
    l "As for me, I’ve recently noticed that I’ve been focusing too much on my mental strength for the past few years."
    l "I realized that my physical well-being is just as important! So I’m planning to get myself into shape!"

    show lee talking1 at p10_8a
    voice audio.lee_v_taigaisthebest1
    l "I’ll definitely try to build my body to be big and strong just like Taiga!"
    l "With my intellectual prowess, I’m sure I’ll be able to create a fitness program that fits my capacity!"

    show keitaro amazed1 at p10_5a
    voice audio.keitaro_v_amazed2
    k "Wow! That’s really interesting, you guys! I hope it all goes well!"

    show eduard talking1 at p10_10a
    voice audio.eduard_v_gratitude4b
    e "Thanks~"

    show eduard confused1 at p10_10a
    voice audio.eduard_v_conjunction2b
    e "Anyways, since we’re talking about this. I’m curious! What are you doing after camp, Taiga?"

    hide taiga_camp
    hide taiga surprised3
    show taiga2_camp at p10_9a
    show taiga2 thinking5 at p10_9a
    voice audio.taiga_v_surprised2c
    t "E-Eh? Me?"

    show lee talking2 at p10_8a
    voice audio.lee_v_agree4a2
    l "Yes! You never told us anything about yourself outside of Camp Buddy!"

    show taiga2 talking5 at p10_9a
    voice audio.taiga_v_conjunction3a
    t "Well… I kinda want to apply and do volunteer work here at Camp Buddy."
    t "This place already means a lot to me… So I want to take care of it too."

    show lee surprised1 at p10_8a
    show hunter surprised1 at p10_6a
    show yoichi panic1 at p10_7a
    show taiga2 grin3 at p10_9a
    show keitaro amazed2 at p10_5a
    show hiro surprised2 at p10_4a
    show natsumi surprised1 at p10_3a
    show eduard surprised1 at p10_10a
    all "...!"

    voice audio.eduard_v_surprised2e
    e "Say whaaaat?!"

    show lee talking2 at p10_8a
    voice audio.lee_v_surprised4c
    l "I know my vision is impaired, but are my ears defunct as well?!"

    show hiro laugh3 at p10_4a
    voice audio.hiro_v_laugh1
    hi "Hahaha! You got us with that one, Taiga! "

    show taiga2 compassion2 at p10_9a
    voice audio.taiga2_v_guys2b
    t "I-I’m not joking… I’m really serious about it."

    show hunter talking3 at p10_6a
    voice audio.hunter_v_excited3
    hu "I can’t believe it… Taiga’s changed so much."

    show yoichi surprised2 at p10_7a
    voice audio.yoichi_v_question1c2
    yi "WHAT?! Then that means I’m gonna be stuck with this guy for the rest of the year until you guys come back?!"

    show natsumi laugh2 at p10_3a
    voice audio.natsumi_v_laugh2
    n "Isn’t that great, Yoichi? You’ll get some company!"

    show taiga2 compassion5 at p10_9a
    voice audio.taiga2_v_swear1a
    t "I promise I won’t cause trouble, Yoichi! I’ll do my best to be useful around here!"

    show yoichi annoyed1 at p10_7a
    voice audio.yoichi_v_doubt2
    yi "What the hell… You’re starting to sound like Mr. Perfect."
    yi "Now I kinda want the old Taiga back. But minus the jerk factor, of course!"

    show keitaro awkward2 at p10_5a
    voice audio.keitaro_v_aww1
    k "Aww~ Don’t say that about Taiga. He’s a really good guy now!"

    show taiga2 thinking5 at p10_9a
    voice audio.taiga2_v_thinking1c
    t "Yoichi, maybe if we were closer last year, I wouldn’t have even ended up doing all those stupid things."

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p10_7a
    show yoichi2 playful3 at p10_7a
    voice audio.yoichi_v_hah1
    yi "HA! There’s no way we would’ve gotten close! It was ‘every man for himself’ last year!"

    show natsumi angry2 at p10_3a
    voice audio.natsumi_v_yoichi6
    n "Yoichi, that’s all in the past now! We all get along now, thanks to Keitaro!"

    show yoichi2 angry2 at p10_7a
    voice audio.yoichi_v_apology3
    yi "Hmph! Taiga started it!"

    hide taiga2_camp
    hide taiga2 thinking5
    show taiga_camp at p10_9a
    show taiga panic1 at p10_9a
    voice audio.taiga2_v_denial1a
    t "W-What..?! I didn’t mean it like that!"

    show yoichi2 pout1 at p10_7a
    voice audio.yoichi_v_vomit1b
    yi "Bleh."

    show taiga annoyed3 at p10_9a
    voice audio.taiga2_v_keitaro1b
    t "Ack! Keitaro, how do you even deal with this guy?"

    hide keitaro_camp_camera
    hide keitaro awkward2
    show keitaro2_camp_camera at p10_5a
    show keitaro2 awkward2 at p10_5a
    voice audio.keitaro_v_well2
    k "Well…"

    show hiro laugh2 at p10_4a
    voice audio.hiro_v_laugh1
    hi "You better get used to his obnoxiousness if you’re gonna stick with him for the whole year, Taiga~"

    hide taiga_camp
    hide taiga annoyed3
    show taiga2_camp at p10_9a
    show taiga2 sigh2 at p10_9a
    voice audio.taiga_v_sigh1
    t "*sigh*"

    show natsumi compassion1 at p10_3a
    voice audio.natsumi_v_aww1
    n "Aww~ Now, you guys are getting me teary again! I’m going to miss all of these little dogfights!"

    show yoichi2 talking2 at p10_7a
    voice audio.yoichi_v_happy1
    yi "Here’s a tip, Taiga. You can bully this dork all the time, and he won’t mind! I’ll teach you a bunch of ways you can tease someone without getting into trouble!"

    show taiga2 confident2 at p10_9a
    voice audio.taiga2_v_laugh1a
    t "Heh~ That should be fun!"

    show hunter talking1 at p10_6a
    voice audio.hunter_v_yoichi3
    hu "You better not have Taiga revert back to his old self while we’re gone, Yoichi… "

    show natsumi sigh1 at p10_3a
    voice audio.natsumi_v_sigh3
    n "*sigh* Just when I thought we wouldn’t have any more troublemakers next year… "

    show lee laugh2 at p10_8a
    show hunter laugh3 at p10_6a
    show yoichi2 grin1 at p10_7a
    show taiga2 laugh2 at p10_9a
    show keitaro2 laugh3 at p10_5a
    show hiro laugh3 at p10_4a
    show natsumi laugh2 at p10_3a
    show eduard laugh1 at p10_10a
    all "Hahaha!"

    scene cg black with fade
    k "{i}Everyone was having fun, playing games and enjoying food, and talking about all the good times we shared together here at Camp Buddy. {/i}"
    k "{i}I couldn’t help but wish the day would never end.{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_messhall_party3_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories loop

    show natsumi_camp at p5_1
    show natsumi smile1 at p5_1
    show hunter_camp at p5_2
    show hunter smile1 at p5_2
    show keitaro_camp_camera at p5_3
    show keitaro smile1 at p5_3
    show hiro_camp at p5_4
    show hiro tired3 at p5_4
    show yoichi_camp at p5_5
    show yoichi smile1 at p5_5
    voice audio.hiro_v_relief4
    hi "Fwaah… I’m so full…"

    show hunter compassion2 at p5_2
    voice audio.hunter_v_agree4d1
    hu "Me too… I can’t believe we ran out of marshmallows…"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh2
    n "Haha! That’s because Yoichi here ate around five bags of them!"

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
    k "My camera batteries are almost empty and I have just one roll of film left from all the pictures I took tonight!"

    show natsumi_camp at p8_1a
    show natsumi laugh1 at p8_1a
    show hunter_camp at p8_2a
    show hunter talking3 at p8_2a
    show keitaro2_camp_camera at p8_3a
    show keitaro2 talking2 at p8_3a
    show hiro_camp at p8_4a
    show hiro laugh1 at p8_4a
    show yoichi_camp at p8_5a
    show yoichi annoyed4 at p8_5a
    with move

    show lee_camp at p8_6a
    show lee normal1 at p8_6a
    show taiga3_camp at p8_7a
    show taiga grin3 at p8_7a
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
    show hunter_camp at p10_4a
    show hunter talking3 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro laugh1 at p10_5a
    show hiro_camp at p10_6a
    show hiro laugh1 at p10_6a
    show yoichi_camp at p10_7a
    show yoichi annoyed4 at p10_7a
    show lee_camp at p10_8a
    show lee normal1 at p10_8a
    show taiga3_camp at p10_9a
    show taiga grin3 at p10_9a
    show eduard_camp at p10_10a
    show eduard normal2 at p10_10a
    with move

    show felix_camp at p10_1a
    show felix normal1 at p10_1a
    show seto_camp at p10_2a
    show seto talking3 at p10_2a
    with dissolve

    voice audio.seto_v_laugh2a
    s "Hehe~ It was pretty good while it lasted, huh?"

    show felix laugh2 at p10_1a
    voice audio.felix_v_laugh2c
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
    hide seto talking1
    hide natsumi_camp
    hide natsumi talking3
    hide hunter_camp
    hide hunter talking2
    hide keitaro_camp_camera
    hide keitaro compassion3
    hide hiro_camp
    hide hiro compassion2
    hide yoichi2_camp
    hide yoichi2 relief3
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
    show yuri_camp at p4_4
    show yuri compassion2 at p4_4
    with dissolve

    voice audio.yuri_v_sad2a
    yu "Aww… Look at our boys. They’re really going to miss each other. It’s so sweet…"

    show yuri grin1 at p4_4
    voice audio.yuri_v_giggle2
    yu "I’m in tears over the bond that everyone has created here at the camp!"

    show yuri talking1 at p4_4
    voice audio.yuri_v_counsel1b
    yu "But let’s all remember the third buddy law!"

    show yuri talking4 at p4_4
    voice audio.yuri_v_buddylaw3
    yu "A buddy always shows a bright smile on his face~"

    show yoshinori talking3 at p4_2
    voice audio.yoshinori_v_suspicious2
    yo "I know this night has passed by quicker than we all thought."

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_but1
    yo "But we saw that all of you were making the most out of this day, talking to each other, having fun together as a big family."

    show yoshinori sigh2 at p4_2
    voice audio.yoshinori_v_sigh1
    yo "I can’t help but feel a little sad too, knowing that it’s not certain that all of us will meet one another in the near future."

    show yoshinori compassion2 at p4_2
    voice audio.yoshinori_v_conjunction5a
    yo "But then, I feel happy thanks to all the time we’ve all spent together here and I’m excited for what lies ahead for each of us, and for Camp Buddy."

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_happy4b2
    yo "So, let’s celebrate this moment with all we’ve got!"

    scene cg black with fade
    k "{i}I’ve come a long way since joining Camp Buddy.{/i}"
    k "{i}Remembering all of the events that happened during my stay here… It all feels just like yesterday.{/i}"
    k "{i}Making new friends… Going out on adventures… Doing exciting camp activities… Celebrating and partying like a big family…{/i}"
    k "{i}It’s amazing what can happen in such a short period of time.{/i}"
    k "{i}I used to feel afraid when I think that I might forget all of these things in the future…{/i}"
    k "{i}But this place has made me realize that what’s truly important is to enjoy the moment to the fullest with the people around me.{/i}"
    k "{i}Even without all those pictures I’ve taken, I don’t think I’ll ever forget everything that has happened.{/i}"
    k "{i}Especially all the great times I spent with Hiro… We might be going our separate ways after this summer…{/i}"
    k "{i}But I know that all of the memories I’ve shared with him and everyone else in Camp Buddy will always be in my heart!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ after_credits = "day341_hirobe"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
