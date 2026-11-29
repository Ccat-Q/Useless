label day34_natsumipe:
    $ day = timeline_day34
    $ day_num = "Day 34"
    $ time = timeline_timeday
    $ location = location_campsite
    scene bg_campsiteday with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show naoto_camp2 at center
    show naoto normal1 at center
    play sound sweep

    show natsumi_camp at right
    show natsumi talking1 at right
    with dissolve

    voice audio.natsumi_v_boastful1
    n "I just finished cleaning up over here, Naoto!"

    show naoto talking1 at center
    voice audio.naoto_v_agree1c3
    na "Great! I’m just about finished here too!"

    show naoto_camp2 at left2
    show naoto normal1 at left2
    show natsumi_camp at right2
    show natsumi grin1 at right2
    with move

    voice audio.natsumi_v_agree6a
    n "Okay! Let me help you!"

    play sound sweep
    show naoto relief2 at left2
    voice audio.naoto_v_relief1a
    na "Ahh~ It’s such a nice day out! No wonder why you like this place so much."

    show natsumi talking1 at right2
    voice audio.natsumi_v_yeah1
    n "Yeah. It’s really peaceful here in the morning~"

    show naoto laugh1 at left2
    voice audio.naoto_v_laugh1a
    na "I guess we should enjoy it before things get too lively again later~! This is the last day of the term, after all."

    show naoto relief2 at left2
    voice audio.naoto_v_relief1d
    na "A lot sure has happened in the few weeks I’ve been here… I gotta say, I’m really gonna miss all this! "
    na "I bet you’re gonna miss it a lot more, though. You have been here a lot longer than I have."

    show natsumi compassion2 at right2
    voice audio.natsumi_v_unsure1b
    n "Well, yeah. But it’s not like we’re not coming back next summer!"

    show naoto laugh1 at left2
    voice audio.naoto_v_laugh2d
    na "You’ve got a point. I’m sure it’ll be summer again before we know it."

    show naoto talking4 at left2
    voice audio.naoto_v_surprised1b
    na "By the way, Natsumi, any plans after camp? Or are you just gonna head back home like usual?"

    show natsumi thinking1 at right2
    voice audio.natsumi_v_thinking3a
    n "I mean, I guess I’ve still got school after all this too."

    show naoto talking1 at left2
    voice audio.naoto_v_surprised1a2
    na "Oh, right. You still got studies to worry about, haha!"

    show natsumi confused1 at right2
    voice audio.natsumi_v_question1
    n "How about you? I guess you’ll be going back to your old jobs, right? "

    show naoto talking2 at left2
    voice audio.naoto_v_conjunction1c
    na "Well, I’ve been thinking about it… And I’ve gotta say, Camp Buddy’s been a really unique experience for me."
    na "It’s been so refreshing here, and the thought of going back to my other jobs… actually feels kinda weird in a way, haha!"

    show naoto laugh1 at left2
    voice audio.naoto_v_laugh2a
    na "I guess I’ll just focus on what I’ve got here in camp, even during the off-season. Just laying low for now, you know?"
    na "And maybe spending a lot more time with my li’l bro! I mean, it’s been so long since we last hung out together, right?"

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree3a
    n "Yeah, I remember how much fun we used to have playing together."

    show naoto laugh2 at left2
    voice audio.naoto_v_surprised1c
    na "Oh! Tell you what, why don’t we go out for a vacation trip one of these days?"

    show naoto relief2 at left2
    na "Ah, I remember when we used to go to the beach and just swim the day away…"

    show naoto laugh3 at left2
    voice audio.naoto_v_laugh1b
    na "Those were great times~!"

    show natsumi smile1 at right2
    voice audio.natsumi_v_compliment1b
    n "That actually sounds really nice, Naoto! I’m always up for a swim! "

    show naoto laugh1 at left2
    voice audio.naoto_v_laugh2b
    na "Haha, I guess some things never change. You always did love the water~ "

    show naoto talking1 at left2
    voice audio.naoto_v_agree1c3
    na "Then I guess it’s a deal!"
    na "We’re definitely gonna go swimming after the term ends and before your school year begins! You leave all the planning to me."

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree6a
    n "Sure, Naoto! I’m looking forward to it!"

    show naoto_camp2 at center
    show naoto normal1 at center
    show natsumi_camp at right
    show natsumi normal1 at right
    with move

    show yoshinori_camp at left
    show yoshinori talking2 at left
    with dissolve

    voice audio.yoshinori_v_surprised4a
    yo "Oh! You guys are up early today! "

    show naoto talking1 at center
    voice audio.naoto_v_agree3a
    na "Haha, yeah! Natsumi and I are just about done with our morning chores, Yoshi."

    show yoshinori laugh2 at left
    voice audio.yoshinori_v_laugh1
    yo "Guess there’s no stopping you brothers from being the most reliable boys here, huh?"
    yo "I sure hope we can find more people like you to help around the camp for the next term!"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at right
    show natsumi2 talking4 at right
    voice audio.natsumi_v_surprised1
    n "Oh, before I forget, Scoutmaster Yoshi… are we going to have an activity for our last day in camp today?"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_conjunction4a
    yo "Actually, we do! I was on my way to wake the scouts up for that very announcement, Natsumi."

    show yoshinori laugh1 at left
    voice audio.yoshinori_v_laugh2
    yo "It’s something quite big, and I hope you’re all excited for it."

    show naoto thinking1 at center
    voice audio.naoto_v_thinking1c
    na "In that case, I’ll head to the cabins and wake the scouts!"

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at right
    show natsumi talking1 at right
    voice audio.natsumi_v_agree2a
    n "You can leave Cabin One to me, big bro! I can take care of them!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_impressed4
    yo "That’s really helpful, you two! Tell everyone to be in their uniforms and assemble here in the campgrounds! I’ll gather the other scoutmasters here as well!"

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
    play music warm_touch loop
    play bgsound birds loop

    show natsumi_camp at p4_1
    show natsumi talking1 at p4_1
    show keitaro_sleep at p4_2
    show keitaro normal1 at p4_2
    show hunter_sleep at p4_3
    show hunter normal1 at p4_3
    show hiro2_sleep at p4_4
    show hiro2 normal1 at p4_4
    voice audio.natsumi_v_greeting1
    n "Looks like you three are already awake!"

    show hiro2 laugh1 at p4_4
    voice audio.hiro_v_laugh2
    hi "Hehe~ I guess we were all excited, Natsumi. It’s the last day of camp!"

    show natsumi laugh1 at p4_1
    voice audio.natsumi_v_laugh2
    n "I was about to wake you guys up and ask you to prepare for an announcement."

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_oh3
    k "Oh, there’s another announcement, Natsumi?"

    show hiro2 confused2 at p4_4
    voice audio.hiro_v_thinking1
    hi "We’re not getting another scoutmaster again, are we?"

    show natsumi compassion1 at p4_1
    voice audio.natsumi_v_laugh1
    n "Haha, I’m sure it’s nothing like that!"

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_unsure1
    n "Scoutmaster Yoshi told me it was for a big activity! So, you guys better get ready~"

    show hunter thinking2 at p4_3
    voice audio.hunter_v_thinking2
    hu "If it’s anything like the announcement the day before, I’m actually really curious to see what it is!"

    show hiro2_sleep at p5_4
    show hiro2 normal1 at p5_4
    show keitaro_sleep at p5_2
    show keitaro normal1 at p5_2
    show natsumi_camp at p5_1
    show natsumi surprised2 at p5_1
    show hunter_sleep at p5_3
    show hunter smile1 at p5_3
    with move

    show yoichi2_sleep at p5_5
    show yoichi2 angry3 at p5_5
    with dissolve

    voice audio.yoichi_v_annoyed5b2
    yi "Ugh… Even on the last day, you guys won’t give me a break in the morning, will you?"

    show natsumi amazed1 at p5_1
    voice audio.natsumi_v_impressed2
    n "Wow! You were already awake too, Yoichi? That’s surprising!"

    show hunter laugh1 at p5_3
    voice audio.hunter_v_laugh2
    hu "Looks like everyone is really excited for our last day together."

    show keitaro laugh2 at p5_2
    voice audio.keitaro_v_laugh1
    k "Haha! That’s right, Hunter!"
    k "I wish I’d always woken up this early. I can’t believe how much stuff in the morning I’ve been missing because of my sleeping habits."

    hide hiro2_sleep
    hide hiro2 normal1
    show hiro_sleep at p5_4
    show hiro talking1 at p5_4
    voice audio.hiro_v_dontworry
    hi "Don’t worry, Keitaro! Nothing much happens this early, anyways!"

    show hiro laugh1 at p5_4
    voice audio.hiro_v_conjunction2a
    hi "Well, other than Natsumi doing chores and stuff… You know, the usual! Haha!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree5a
    n "Alright, guys! I think you should—"

    voice audio.yoichi_v_agree2
    yi "Yeah, yeah, we know already! I’ll go take a bath."

    hide yoichi2_sleep
    hide yoichi2 angry3
    with dissolve

    show hiro_sleep at p4_4
    show hiro normal1 at p4_4
    show keitaro_sleep at p4_3
    show keitaro normal1 at p4_3
    show natsumi_camp at p4_1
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
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show keitaro_camp_camera at p5_3
    show keitaro excited1 at p5_3
    show hunter2_camp_cap at p5_4
    show hunter2 normal2 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    voice audio.keitaro_v_excited1
    k "I’m really, really excited for today’s announcement!"

    show hiro laugh2 at p5_2
    voice audio.hiro_v_laugh1
    hi "I sure hope it’s something awesome for our last day! "

    show hunter2 surprised1 at p5_4
    voice audio.hunter_v_surprised1
    hu "Oh. Does Camp Buddy have some kind of tradition for the end of the term?"

    show yoichi2 playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "Hah! Yeah! The one where they send the campers back to their homes once this is all over!"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh2
    n "Haha, I guess they’re taking things up a notch this time, Yoichi."

    show natsumi_camp at p8_1a
    show natsumi normal1 at p8_1a
    show hiro_camp at p8_2a
    show hiro normal1 at p8_2a
    show keitaro_camp_camera at p8_3a
    show keitaro normal1 at p8_3a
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

    hide hunter_camp_cap
    hide hunter talking1
    hide eduard_camp
    hide eduard annoyed2
    hide lee_camp
    hide lee thinking2
    hide taiga2_camp
    hide taiga2 annoyed4
    hide felix_camp
    hide felix talking3
    hide seto_camp
    hide seto_headphone1
    hide seto talking3
    hide hiro2_camp
    hide hiro2 confident3
    hide yoichi2_camp
    hide yoichi2 annoyed3
    with moveoutright

    show natsumi_camp at left2
    show natsumi confused1 at left2
    show keitaro_camp_camera at right2
    show keitaro normal1 at right2
    with move

    hide natsumi_camp
    hide natsumi confused1
    show natsumi2_camp at left2
    show natsumi2 confused1 at left2
    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at right2
    show keitaro2 talking2 at right2
    voice audio.keitaro_v_natsumi3
    k "Natsumi? Aren’t you coming along?"

    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_thinking3a
    n "Hmmm… I was just wondering if my brother was going to come along."

    hide keitaro2_camp_camera
    hide keitaro2 talking2
    show keitaro_camp_camera at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Oh, you’re right. Come to think of it, I didn’t see him with the scoutmasters either."

    show natsumi2_camp at center
    show natsumi2 surprised1 at center
    show keitaro_camp_camera at right
    show keitaro surprised1 at right
    with move

    show naoto_camp2 at left
    show naoto talking1 at left
    with dissolve

    voice audio.naoto_v_greeting1a
    na "Hey, you two! What are you still doing here?"
    na "Everyone’s already heading out the entrance!"

    hide natsumi2_camp
    hide natsumi2 surprised1
    show natsumi_camp at center
    show natsumi surprised3 at center
    voice audio.natsumi_v_panic1
    n "A-Ah, Naoto! Aren’t you coming with us? "

    show naoto talking1 at left
    voice audio.naoto_v_natsumi1
    na "That’s alright, Natsumi! I talked to Yoshi and asked if I could just stay here and watch over the camp. "

    show natsumi surprised1 at center
    voice audio.natsumi_v_question3a
    n "What? Why? "

    show naoto talking2 at left
    voice audio.naoto_v_conjunction1a
    na "Well, since this is your last day, I really want to make this special for you and for your friends. "
    na "And I’m doing that by giving you the space you need for this last activity, Natsumi! "

    show naoto smile1 at left
    na "Besides, we’ll have lots of time to spend together after the camp, unlike your friends and scoutmasters who only have you for this last day!"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at center
    show natsumi2 confused1 at center
    voice audio.natsumi_v_unsure3
    n "A-Are you sure about this?"

    show naoto talking1 at left
    voice audio.naoto_v_agree2d
    na "I’m positive! I mean, somebody has to watch over the camp while everyone else is gone, right? And I did say I can handle whatever you throw at me!"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at center
    show natsumi laugh1 at center
    voice audio.natsumi_v_laugh2
    n "Haha, that is true."

    show naoto talking4 at left
    voice audio.naoto_v_rush1a
    na "Now, hurry and catch up with the everyone!"

    show natsumi talking2 at center
    voice audio.natsumi_v_agree5a
    n "R-Right! I’ll go on ahead, Naoto!"

    show keitaro talking1 at right
    voice audio.keitaro_v_goodbye3
    k "See you later, Naoto! We’ll be back soon!"

    show naoto talking1 at left
    voice audio.naoto_v_agree2b
    na "Of course! Enjoy, you guys!"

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
    voice audio.keitaro_v_thinking3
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
    n "I can’t believe this is the last time we’re all going to be together. "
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

    hide hunter_camp_cap
    hide hunter confused1
    show hunter2_camp_cap at p8_4a
    show hunter2 talking2 at p8_4a
    voice audio.hunter_v_thinking2
    hu "Hmm… well, I’ve been thinking about it, and I kinda wanted to enroll in an art school!"

    show natsumi2 surprised1 at p8_1a
    voice audio.natsumi_v_impressed2
    n "Wow, talk about planning your future! Will you be able to come back next year, though?"

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at p8_4a
    show hunter compassion2 at p8_4a
    voice audio.hunter_v_unsure3
    hu "I hope I can. It will depend on if my parents are going to work here again next summer or not."
    hu "But I don’t mind hanging out in my free time!"

    show hunter smile2 at p8_4a
    hu "I’m really going to miss all the fun I had here at Camp Buddy. It’s pretty quiet back at home, and I don’t really have friends there."
    hu "So, I’ll do everything I can to convince them to let me come back."

    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_natsumi6
    k "How about you, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 surprised1
    show natsumi_camp at p8_1a
    show natsumi talking1 at p8_1a
    voice audio.natsumi_v_unsure1d
    n "Well, I'll resume my studies as usual."
    n "I live pretty close to this area! So I can always pass by Camp Buddy whenever I’m heading to school."

    show natsumi smile1 at p8_1a
    voice audio.natsumi_v_conjunction2
    n "My brother actually asked me the same thing this morning. And we promised to hang out together more often just like we used to."

    show keitaro talking2 at p8_3a
    voice audio.keitaro_v_oh3
    k "Oh! Maybe I can come by your place too, Natsumi! We never really got the chance to drop by it before. "

    show hiro talking2 at p8_2a
    voice audio.hiro_v_agree1
    hi "That’s a good idea, Keitaro! Let’s crash there sometime! "

    show natsumi laugh1 at p8_1a
    voice audio.natsumi_v_laugh2
    n "I wouldn’t mind, really~!"

    hide natsumi_camp
    hide natsumi laugh1
    show natsumi2_camp at p8_1a
    show natsumi2 sad2 at p8_1a
    voice audio.natsumi_v_thinking2a
    n "I’ll definitely miss you guys, though… Things aren’t gonna be the same without all of us living together, even if we will see each other outside of camp."

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at p8_3a
    show keitaro2 compassion1 at p8_3a
    voice audio.keitaro_v_agree2
    k "Yeah… I’m gonna miss all the noise in the morning too."

    show hiro confused1 at p8_2a
    voice audio.hiro_v_thinking1
    hi "Speaking of noise, what about you, Wolfboy? Got any plans? "

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p8_5a
    show yoichi2 confused3 at p8_5a
    voice audio.yoichi_v_confused1
    yi "Huh? Didn’t I tell you guys already?"

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at p8_1a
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

    show natsumi surprised2 at p8_1a
    voice audio.natsumi_v_surprised2
    n "Oh, now the reason you’re always enrolled here every year makes sense!"

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p8_5a
    show yoichi talking1 at p8_5a
    voice audio.yoichi_v_soo1b
    yi "Enough of that! Frogboy, you haven’t told us what your plans after the summer are!"

    show keitaro2 talking3 at p8_3a
    voice audio.keitaro_v_well1
    k "Nothing special – I’ll be going back to school just like most of you guys!"
    k "My life is pretty plain to compared everyone else. It’s kinda why I’m happy I came to Camp Buddy this summer!"

    show yoichi talking1 at p8_5a
    voice audio.yoichi_v_hey1
    yi "How about you three? You guys have been awfully quiet!"

    show taiga surprised3 at p8_7a
    voice audio.taiga2_v_surprised2b
    t "A-Ah..! We’re just not used to being in a large group of friends like this."
    t "But we’re really enjoying listening to your stories. We never really got the chance to know about this stuff until now!"

    hide keitaro2_camp_camera
    hide keitaro2 talking3
    show keitaro_camp_camera at p8_3a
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
    show keitaro amazed2 at left2
    show natsumi_camp at right2
    show natsumi normal1 at right2
    with dissolve

    voice audio.keitaro_v_amazed1
    k "Oh, wow. We actually made it!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_laugh5a
    n "The sunset on these fields is always such a great sight…"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha, this reminds me of our first camping trip together."
    k "It was just the five of us watching the sunset…"

    hide natsumi_camp
    hide natsumi amazed1
    show natsumi2_camp at right2
    show natsumi2 compassion1 at right2
    voice audio.natsumi_v_agree3a
    n "Oh, yeah… It felt just like yesterday. I can’t believe this really is our last day here at camp."

    show keitaro talking2 at left2
    voice audio.keitaro_v_compassion10
    k "Yeah… but don’t worry! We’ll both be back here next year for sure, right? That’s something we can look forward to~"

    hide natsumi2_camp
    hide natsumi2 compassion1
    show natsumi_camp at right2
    show natsumi laugh2 at right2
    voice audio.natsumi_v_laugh1
    n "Haha, you’re totally right, Keitaro."
    n "Though I’m really gonna miss you once we leave camp…"

    hide natsumi_camp
    hide natsumi laugh2
    show natsumi2_camp at right2
    show natsumi2 sad1 at right2
    voice audio.natsumi_v_unsure1c
    n "A couple of months is a long time… and without you, I don’t think it would be the same, especially with school and everything."

    show keitaro compassion1 at left2
    voice audio.keitaro_v_aww1
    k "Aww, Natsumi. I promise we’ll be able to see each other in our free time! "

    hide natsumi2_camp
    hide natsumi2 sad1
    show natsumi_camp at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_yeah1
    n "Yeah, I could come over to your place after my classes!"

    show natsumi surprised1 at right2
    voice audio.natsumi_v_surprised1
    n "Oh! We could even go out to the mall together to watch movies and stuff like that!"

    show natsumi laugh3 at right2
    voice audio.natsumi_v_laugh1
    n "I’ll make sure we’ll spend time and do activities together just like here in camp!"

    hide keitaro_camp_camera
    hide keitaro compassion1
    show keitaro2_camp_camera at left2
    show keitaro2 laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "A-Activities…? Haha, I guess some things never really change!"

    hide natsumi_camp
    hide natsumi laugh3
    show natsumi2_camp at right2
    show natsumi2 confused3 at right2
    voice audio.natsumi_v_question1
    n "Oh? Was it something I said?"

    hide keitaro2_camp_camera
    hide keitaro2 laugh2
    show keitaro_camp_camera at left2
    show keitaro grin1 at left2
    voice audio.keitaro_v_agree2
    k "Of course, I’ll go out with you! That’s what couples do, right?"

    show natsumi2 panic1 at right2
    voice audio.natsumi_v_panic1
    n "A-Ah, I’m really not used to this boyfriend stuff yet! I’m so embarrassed…"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh10
    k "Hahaha! I can tell! You’re as red as a tomato!"

    hide natsumi2_camp
    hide natsumi2 panic1
    show natsumi_camp_blush1 at right2
    show natsumi compassion1 at right2
    voice audio.natsumi_v_but4
    n "But you know, Keitaro… you really are one of the best things that’s ever happened to me."

    voice audio.natsumi_v_conjunction6
    n "And I promise I’ll always take care of you!"

    show natsumi_camp_blush1 at left2
    show natsumi smile1 at left2
    with move

    show natsumi_camp_blush1 at right2
    show natsumi smile1 at right2
    with move

    hide natsumi_camp_blush1
    hide natsumi compassion1
    show natsumi_camp_blush2 at right2
    show natsumi smile1 at right2
    n "*kisses Keitaro's lips*"

    hide keitaro_camp_camera
    hide keitaro laugh2
    show keitaro2_camp_camera_blush2 at left2
    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ahh…"

    show keitaro2 thinking1 at left2
    k "..."

    hide natsumi_camp_blush2
    hide natsumi compassion1
    show natsumi_camp at right2
    show natsumi compassion5 at right2
    voice audio.natsumi_v_laugh3
    n "Haha! Now, you’re the one who’s all red, Keitaro!"

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_well2
    k "T-That’s because you kissed me out of nowhere! Someone could’ve seen us…"

    hide natsumi_camp
    hide natsumi compassion5
    show natsumi_camp_blush1 at right2
    show natsumi grin1 at right2
    voice audio.natsumi_v_unsure1b
    n "I’m just so glad that you chose me~ And I want the world to know that!"

    show keitaro2 shy1 at left2
    voice audio.keitaro_v_natsumi1
    k "S-Stop it, Natsumi! That’s so cheesy..."

    hide keitaro2_camp_camera_blush2
    hide keitaro2 shy1
    show keitaro_camp_camera at left2
    show keitaro compassion2 at left2
    hide natsumi_camp_blush1
    hide natsumi grin1
    show natsumi_camp at right2
    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh1
    n "Hahaha!"

    if sidequest_aiden == True:
        show keitaro_camp_camera at center
        show keitaro normal1 at center
        show natsumi_camp at right
        show natsumi normal1 at right
        with move

        show aiden_camp at left
        show aiden playful4 at left
        with dissolve

        voice audio.aiden_vsn14_line1
        a "Well, look at you two lovebirds~ Just can’t keep yourselves from each other, huh?"

        show keitaro talking2 at center
        voice audio.keitaro_vsn14_line1
        k "S-Sir Aiden!"

        show aiden playful3 at left
        voice audio.aiden_vsn14_line2
        a "You two have been all over each other nonstop for the past couple of weeks. Does this mean things are finally official now?"

        hide keitaro_camp_camera
        hide keitaro talking2
        show keitaro2_camp_camera at center
        show keitaro2 panic1 at center
        voice audio.keitaro_vsn14_line2
        k "A-Ah…"

        show natsumi talking1 at right
        voice audio.natsumi_vsn14_line1
        n "Yes, sir! Keitaro here is my boyfriend now!"

        hide keitaro2_camp_camera
        hide keitaro2 panic1
        show keitaro_camp_camera_blush1 at center
        show keitaro panic1 at center
        voice audio.keitaro_vsn14_line3
        k "Wah, Natsumi! You didn’t have to say that out loud…!"

        show aiden confused2 at left
        voice audio.aiden_vsn14_line3
        a "Why not, dude? You should be happy that Natsumi here is proud of you two!"

        show aiden sigh2 at left
        voice audio.aiden_vsn14_line4
        a "*sigh* Unlike a certain someone that I’ve been trying to chase after."

        hide natsumi_camp
        hide natsumi talking1
        show natsumi2_camp at right
        show natsumi2 talking4 at right
        voice audio.natsumi_vsn14_line2
        n "Oh! You have a special someone too, Sir Aiden?"

        hide keitaro_camp_camera_blush1
        hide keitaro panic1
        show keitaro2_camp_camera at center
        show keitaro2 confused2 at center
        voice audio.keitaro_vsn14_line4
        k "E-Eh…? Who’s that?"

        hide aiden_camp
        hide aiden sad1
        show aiden2_camp at left
        show aiden2 talking4 at left
        voice audio.aiden_vsu14_line11
        a "Well, it’s actually someone that you guys already know~ Someone you might have seen me sticking pretty close to the entire term."

        show natsumi2 thinking1 at right
        voice audio.natsumi_vsn14_line3
        n "I think I have an idea who it is… He’s a scoutmaster too, right?"

        hide keitaro2_camp_camera
        hide keitaro2 confused2
        show keitaro_camp_camera at center
        show keitaro surprised2 at center
        voice audio.keitaro_vsu14_line6
        k "Oh! Is it-?"

        show aiden2 relief5 at left
        voice audio.aiden_vsu14_line12
        a "Yup! It’s none other than Mr. Sheriff Brokeback~! Or at least that’s what Yoichi calls him! Hahaha!"

        hide natsumi2_camp
        hide natsumi2 thinking1
        show natsumi_camp at right
        show natsumi talking4 at right

        n "Oh! It finally makes sense! That’s why you and Scoutmaster Yoshi have been so close all this time!"

        show keitaro amazed1 at center

        k "That’s amazing, Sir Aiden! I'm sure you guys would make a great couple!"

        show aiden2 thinking1 at left
        voice audio.aiden_vsu14_line10
        a "Honestly... he’s not really a ‘boyfriend’ yet. But I am trying to get him there, ya know!"

        show aiden2 shy3 at left
        voice audio.aiden_vsu14_line15
        a "I’m always making moves on him, but sometimes… I just wish he’d do the same! I guess he already knows but just doesn't want to put any labels on us."

        show aiden2 sigh4 at left
        voice audio.aiden_vsu14_line16
        a "I’m ready to take it to the next level, but he’s just too busy to even notice!"

        hide aiden2_camp
        hide aiden2 sigh4
        show aiden_camp at left
        show aiden compassion4 at left
        voice audio.aiden_vsn14_line5
        a "That’s why you two are so lucky to be where you are now!"

        show natsumi smile2 at right
        voice audio.natsumi_vsn14_line5
        n "Hehe, thank you sir… I’m glad that you’re so supportive of us."

        hide aiden_camp
        hide aiden laugh2
        show aiden2_camp at left
        show aiden2 talking1 at left
        voice audio.aiden_vsn14_line6
        a "Of course! Ever since you and Keitaro got close, you’ve changed a lot for the better, dude!"

        voice audio.aiden_vsn14_line7
        a "You’ve learned how to relax, how to stand up for what’s right, and how to stop being so hard on yourself!"

        show natsumi talking1 at right
        voice audio.natsumi_vsn14_line6
        n "Well, I owe it to you for teaching me, sir! You’ve been an inspiration of how a real scoutmaster should be! I hope one day I’ll be as great as you!"

        show aiden2 compassion2 at left
        voice audio.aiden_vsn14_line8
        a "Aww, you flatter me too much, Natsumi~ But I’m really glad I was able to influence you like that!"

        hide aiden2_camp
        hide aiden2 compassion2
        show aiden_camp at left
        show aiden talking1 at left
        voice audio.aiden_vsn14_line9
        a "Like I told you back at the beach, it just makes me happy to know that I helped other people out."

        show natsumi grin1 at right
        voice audio.natsumi_vsn14_line7
        n "Yes, sir! I finally understand why you love your job so much!"

        voice audio.natsumi_vsn14_line8
        n "From now on, I’ll work hard to make sure I make the people around me happy and of course do things out of love!"

        show aiden grin1 at left
        voice audio.aiden_vsn14_line10
        a "Now you got it, Natsumi! "

        show aiden talking1 at left
        voice audio.aiden_vsn14_line11
        a "That’s why this job is more fulfilling than anything else I can think of."

        hide keitaro_camp_camera
        hide keitaro amazed1
        show keitaro2_camp_camera at center
        show keitaro2 talking2 at center
        voice audio.keitaro_vsn14_line5
        k "Oh, that reminds me, sir – didn’t you tell us that you were just here to save enough money for your studies at the start of the year, sir?"

        hide aiden_camp
        hide aiden talking1
        show aiden2_camp at left
        show aiden2 thinking3 at left
        voice audio.aiden_vsn14_line12
        a "Well, I was, but now that I’ve been promoted to scoutmaster, I don’t think there’s any reason for that now."

        show aiden2 laugh1 at left
        voice audio.aiden_vsn14_line13
        a "I’ve already got my dream job!"

        hide keitaro2_camp_camera
        hide keitaro2 talking2
        show keitaro_camp_camera at center
        show keitaro amazed1 at center
        voice audio.keitaro_vsn14_line6
        k "I’m so happy for you, sir!"

        hide aiden2_camp
        hide aiden2 laugh1
        show aiden_camp at left
        show aiden talking3 at left
        voice audio.aiden_vsn14_line14
        a "Anyway, I’ve taken enough of you guys’ time. I still gotta finish preparing the rest of our meal too after all~"

        show aiden talking1 at left
        voice audio.aiden_vsn14_line15
        a "Congrats again on being an official couple, you two! I’m looking forward to seeing you both at camp again next year!"

        show natsumi talking1 at right
        voice audio.natsumi_vsn14_line9
        n "Thanks again, Sir Aiden!"

        show aiden_camp at left2
        show aiden talking5 at left2
        with move

        voice audio.aiden_vsn14_line16
        a "And, before I go, Keitaro~ "

        show cg_fade at truecenter
        show fx_natsumi_sidequest_aiden at fx_pos with dissolve

        voice audio.aiden_vsn14_line17
        a "Really proud of you for being able to handle something so long…"
        voice audio.aiden_vsn14_line18
        a "Must’ve felt reaaaaaal nice, huh?"

        voice audio.keitaro_vsn14_line7
        k "W-Wah!!!"

        hide cg_fade
        hide fx_natsumi_sidequest_aiden
        with dissolve

        hide keitaro_camp_camera
        hide keitaro amazed1
        show keitaro_camp_camera_blush1 at center
        show keitaro panic2 at center
        show aiden laugh1 at left2
        voice audio.aiden_vsn14_line19
        a "Hahaha! Seeya!"

        hide aiden_camp
        hide aiden laugh1
        with moveoutleft

        show keitaro_camp_camera_blush1 at left2
        show keitaro panic1 at left2
        show natsumi_camp at right2
        show natsumi laugh1 at right2
        with move

        voice audio.keitaro_vsn14_line8
        k "Hnnn… Sir Aiden sure knows what to say to tease me, huh?"

        show natsumi smile2 at right2
        voice audio.natsumi_vsn14_line10
        n "I’m just so happy we can be so open with him about these things!"

        hide keitaro_camp_camera_blush1
        hide keitaro panic1
        show keitaro_camp_camera at left2
        show keitaro sigh1 at left2
        voice audio.keitaro_vsn14_line9
        k "I guess you’re right… But it’s still a little embarrassing…"

    if sidequest_seto == True:
        show keitaro_camp_camera at left
        show keitaro normal2 at left
        show natsumi_camp at center
        show natsumi normal1 at center
        with move

        show seto_camp at right
        show seto_headphone1 at right
        show seto talking1 at right
        with dissolve

        voice audio.seto_vsn15_line1
        s "Hey there, you two! Am I interrupting something?"

        hide keitaro_camp_camera
        hide keitaro normal2
        show keitaro2_camp_camera at left
        show keitaro2 talking2 at left
        voice audio.keitaro_vsn15_line1
        k "N-No, of course not, Seto!"

        show natsumi laugh2 at center
        voice audio.natsumi_vsn15_line1
        n "Haha, Keitaro and I were just talking a little bit~ "

        show seto laugh1 at right
        voice audio.seto_vsn15_line2
        s "I figured, haha! I’m gonna miss hanging around the two of you after today…"

        show seto talking3 at right
        voice audio.seto_vsn15_line3
        s "Hard to believe the camp term’s already over, huh?"

        show natsumi talking1 at center
        voice audio.natsumi_vsn15_line2
        n "Yeah, this year went by really quickly, much faster than the ones before!"

        hide keitaro2_camp_camera
        hide keitaro2 talking2
        show keitaro_camp_camera at left
        show keitaro talking1 at left
        voice audio.keitaro_vsn15_line2
        k "Do you think you’ll be joining again next year, Seto? I know both Natsumi and I are!"

        show seto thinking3 at right
        voice audio.seto_vsn15_line4
        s "Hmmm, not too sure… It’ll really depend on my parents."

        show seto talking4 at right
        voice audio.seto_vsn15_line5
        s "It was actually by accident that I came here thanks to my brother, but I’m glad I did!"

        show seto talking3 at right
        voice audio.seto_vsn15_line6
        s "If you guys want, I can give you guys my contact info and my address. We can totally hang out after camp."

        show keitaro excited1 at left
        voice audio.keitaro_vsn15_line3
        k "That sounds great, Seto!"

        show seto amazed1 at right
        voice audio.seto_vsn15_line7
        s "Awesome! We can even head over to my school – they have a really fancy sports complex, with a huge pool!"

        show natsumi talking4 at center
        voice audio.natsumi_vsn15_line3
        n "Oh, so that must mean your school has a really successful swim team then, Seto!"

        show seto talking1 at right
        voice audio.seto_vsn15_line8
        s "Yeah! I think they made it all the way to some national competition last year. "

        hide keitaro_camp_camera
        hide keitaro excited1
        show keitaro2_camp_camera at left
        show keitaro2 talking2 at left
        voice audio.keitaro_vsn15_line4
        k "Oh, does that mean you weren’t on the swim team then, Seto?"

        show seto talking4 at right
        voice audio.seto_vsn15_line9
        s "Nope, not yet at least! I only swim for fun, but thanks to all the time I spent swimming with Natsumi here, I’m gonna try to make it more than that!"

        show natsumi excited1 at center
        voice audio.natsumi_vsn15_line4
        n "That sounds great, Seto! Maybe we’ll see each other in competitions since I’m on the team at my school as well!"

        show seto laugh2 at right
        voice audio.seto_vsn15_line10
        s "Haha, I hope so! Gotta say I can’t wait for another rematch!"

        show seto talking3 at right
        voice audio.seto_vsn15_line11
        s "I wanna make sure I practice so that I can actually keep up with you next time, haha!"

        show natsumi laugh1 at center
        voice audio.natsumi_vsn15_line5
        n "Haha, I don’t think that’s going to be a problem, Seto. You’re already way faster than you think you are!"

        show natsumi talking1 at center
        voice audio.natsumi_vsn15_line6
        n "Even at the sportsfest, it took all my effort to win."

        show natsumi confident1 at center
        voice audio.natsumi_vsn15_line7
        n "But don’t think that means that I’ll stop improving! I don’t want to lose to you either, after all!"

        show seto laugh2 at right
        voice audio.seto_vsn15_line12
        s "Haha, sounds great, dude! I can’t wait~"

        show seto talking3 at right
        voice audio.seto_vsn15_line13
        s "Anyway, I guess I’d better get back to Felix before he comes looking for me – I wanna give him my contact info too before it’s too late."

        show seto laugh1 at right
        voice audio.seto_vsn15_line14
        s "Thanks again for all the good times this summer, guys! I’m really glad I came!"

        hide keitaro2_camp_camera
        hide keitaro2 talking2
        show keitaro_camp_camera at left
        show keitaro compassion3 at left
        voice audio.keitaro_vsn15_line5
        k "Aww, same here, Seto! See you later~"

        show seto talking3 at right
        voice audio.seto_vsn15_line15
        s "Bye~"

        hide seto_camp
        hide seto_headphone1
        hide seto talking3
        with dissolve

        show keitaro_camp_camera at left2
        show keitaro normal1 at left2
        show natsumi_camp at right2
        show natsumi talking1 at right2
        with move

        voice audio.natsumi_vsn15_line8
        n "It’s really nice to see Seto like that. When he first came to camp, he would keep to himself and his music or games."

        voice audio.natsumi_vsn15_line9
        n "And now, he’s planning to be an athlete! Who knew? "

        show keitaro laugh2 at left2
        voice audio.keitaro_vsn15_line6
        k "Hehe, I think that’s thanks to you, Natsumi. Seto just needed a rival to compete with and get him fired up."

        show keitaro talking1 at left2
        voice audio.keitaro_vsn15_line7
        k "I hope he does end up joining his swim team and compete with you!"

        show natsumi talking1 at right2
        voice audio.natsumi_vsn15_line10
        n "Me too, Keitaro!"

    if sidequest_hunter == True:
        show keitaro_camp_camera at p5_1
        show keitaro surprised1 at p5_1
        show natsumi_camp at p5_2
        show natsumi normal1 at p5_2
        with move

        show hunter_camp_cap at p5_5
        show hunter smile1 at p5_5
        with dissolve

        voice audio.keitaro_vsn16_line1
        k "Oh, isn’t that Hunter over there? What’s he doing?"

        show natsumi talking1 at p5_2
        voice audio.natsumi_vsn16_line1
        n "It looks like he’s drawing again. He must have wanted to sketch something out here while it’s still light out!"

        show keitaro excited1 at p5_1
        voice audio.keitaro_vsn16_line2
        k "Let’s go catch up to him!"

        show keitaro_camp_camera at left
        show keitaro talking1 at left
        show natsumi_camp at center
        show natsumi normal1 at center
        show hunter_camp_cap at right
        show hunter smile1 at right
        with move

        voice audio.keitaro_vsn16_line3
        k "Hey, Hunter! What are you drawing?"

        voice audio.hunter_vsn16_line1
        hu "Oh, hey guys~ I was just sketching the sunset!"

        show hunter talking1 at right
        voice audio.hunter_vsn16_line2
        hu "I wanted something to remember the last day of the trip by, so I thought it would be fun to sketch this!"

        show hunter talking2 at right
        voice audio.hunter_vsn16_line3
        hu "Besides, I can show it to my parents when I tell them about camp!"

        show hunter excited1 at right
        voice audio.hunter_vsn16_line4
        hu "I’m so excited when they see how much I’ve changed since camp started, I’ll be able to tell them all about the stories of what happened this year."

        show keitaro excited1 at left
        voice audio.keitaro_vsn16_line4
        k "Oh! I just had an idea! Why don’t we take a picture of the three of us together?"

        show keitaro talking1 at left
        voice audio.keitaro_vsn16_line5
        k "Then you can show your parents your new friends!"

        hide hunter_camp_cap
        hide hunter excited1
        show hunter2_camp_cap at right
        show hunter2 talking1 at right
        voice audio.hunter_vsn16_line5
        hu "O-Oh, are you sure you don’t mind, Keitaro?"

        show keitaro laugh1 at left
        voice audio.keitaro_vsn16_line6
        k "Haha, of course not, Hunter! I’ve already taken plenty of pictures for myself. I’d be happier if you were in more of them."

        show natsumi talking1 at center
        voice audio.natsumi_vsn16_line2
        n "Alright, let’s do it then!"

        show keitaro_camp_camera at left2
        show keitaro wink1 at left2
        show hunter2_camp_cap at right2
        show hunter2 talking1 at right2
        with move

        hide hunter2_camp_cap
        hide hunter2 talking1
        show hunter_camp_cap at right2
        show hunter smile1 at right2
        voice audio.keitaro_vsn16_line7
        k "Say cheese!"

        play sound camerashot
        with flash
        $ renpy.pause (1.0, hard=True)
        show keitaro smile2 at left2
        voice audio.keitaro_vsn16_line8
        k "There we go~ What a great shot!"

        show keitaro_camp_camera at left
        show keitaro smile2 at left
        show hunter_camp_cap at right
        show hunter smile1 at right
        with move

        show natsumi compassion1 at center
        voice audio.natsumi_vsn16_line3
        n "Aww, we look so cute together! "

        show hunter smile2 at right
        voice audio.hunter_vsn16_line6
        hu "I’m gonna miss having you two around all the time!"

        show hunter compassion3 at right
        voice audio.hunter_vsn16_line7
        hu "I really hope my parents end up working in this country again next summer."

        show natsumi confident1 at center
        voice audio.natsumi_vsn16_line4
        n "I’m sure they’ll consider letting you enroll back here after they see just how much you’ve come out of your shell!"

        show hunter compassion2 at right
        voice audio.hunter_vsn16_line8
        hu "Well, I kinda owe it to you guys for helping me. "

        show hunter smile1 at right
        voice audio.hunter_vsn16_line9
        hu "You two were like the big brothers I never had."

        show natsumi compassion1 at center
        voice audio.natsumi_vsn16_line5
        n "Aww, I’d be glad to have you as my little brother, Hunter!"

        show hunter talking1 at right
        voice audio.hunter_vsn16_line10
        hu "Oh! And speaking of brothers, I’m really happy for you and Mr. Naoto!"

        show hunter smile1 at right
        voice audio.hunter_vsn16_line11
        hu "I’m really looking forward to seeing you two together next term!"

        show hunter smile2 at right
        voice audio.hunter_vsn16_line12
        hu "And if you’re still planning to be a scoutmaster, Natsumi, you know I totally support that!"

        show natsumi talking1 at center
        voice audio.natsumi_vsn16_line6
        n "Thank you, Hunter! I promise I’ll work hard to earn that one day!"

        show hunter talking1 at right
        voice audio.hunter_vsn16_line13
        hu "A-Anyway, I think I'll head over to the other side of the campsite - it has the perfect angle for this drawing! Do you guys mind?"

        show keitaro talking1 at left
        voice audio.keitaro_vsn16_line9
        k "Oh, not at all! Here’s the picture, Hunter! I don’t wanna forget to give it to you!"

        show hunter smile1 at right
        voice audio.hunter_vsn16_line14
        hu "Thanks again, Keitaro~ And thanks for all the fun this summer, guys."

        show hunter smile2 at right
        voice audio.hunter_vsn16_line15
        hu "I’ll see you both at dinner!"

        show keitaro talking1 at left
        voice audio.keitaro_vsn16_line10
        k "Sure thing! Bye, Hunter!"

        hide hunter_camp_cap
        hide hunter smile2
        with dissolve

        show keitaro_camp_camera at left2
        show keitaro talking1 at left2
        show natsumi_camp at right2
        show natsumi normal1 at right2
        with move

        voice audio.keitaro_vsn16_line11
        k "Wow, Hunter has gotten a lot more confident since camp started, hasn’t he?"

        show natsumi talking4 at right2
        voice audio.natsumi_vsn16_line7
        n "Yeah… I’m really happy to see how much he’s changed."

        voice audio.keitaro_vsn16_line12
        show keitaro compassion1 at left2
        k "Well, we all did change for the better this summer~"

    if sidequest_yoshinori == True:
        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show natsumi_camp at center
        show natsumi normal1 at center
        with move

        show yoshinori_camp at right
        show yoshinori talking3 at right
        with dissolve

        voice audio.yoshinori_vsn17_line1
        yo "*ahem* Excuse me, boys?"

        show keitaro talking2 at left
        voice audio.keitaro_vsn17_line1
        k "O-Oh, Scoutmaster Yoshi!"

        show natsumi confused1 at center
        voice audio.natsumi_vsn17_line1
        n "Is it time to gather for dinner, sir? I can gather the other scouts-"

        show yoshinori talking1 at right
        voice audio.yoshinori_vsn17_line2
        yo "A-Ah, no, not yet, Natsumi!"

        show yoshinori talking3 at right
        voice audio.yoshinori_vsn17_line3
        yo "I actually just wanted to speak with you for a moment before this camp term officially ends."

        show natsumi talking4 at center
        voice audio.natsumi_vsn17_line2
        n "Oh, about what, sir?"

        show yoshinori talking2 at right
        voice audio.yoshinori_vsn17_line4
        yo "It’s about what you asked me a few days ago. When you told me that you wanted to be a scoutmaster and when I told you that… umm…"

        show natsumi surprised2 at center
        voice audio.natsumi_vsn17_line3
        n "Ah! I definitely understand what you meant that time now, Scoutmaster Yoshi!"

        show natsumi talking1 at center
        voice audio.natsumi_vsn17_line4
        n "There was a perfectly good reason I wasn’t ready to be a scoutmaster yet."

        show natsumi thinking1 at center
        voice audio.natsumi_vsn17_line5
        n "My intentions that time weren’t in line for the vision Camp Buddy had."

        hide natsumi_camp
        hide natsumi thinking1
        show natsumi2_camp at center
        show natsumi2 talking2 at center
        voice audio.natsumi_vsn17_line6
        n "To think I’ve been here in camp for years and haven’t taken that into heart is proof enough that I still have plenty to learn, sir."

        show yoshinori talking3 at right
        voice audio.yoshinori_vsn17_line5
        yo "Ah… well, it looks like you took the words right out of my mouth."

        voice audio.yoshinori_vsn17_line6
        yo "You are definitely right about what you just said. But that doesn’t mean you won’t be able to learn these things in time."

        show yoshinori talking1 at right
        voice audio.yoshinori_vsn17_line7
        yo "I want you to know that I’ll always be here as your scoutmaster, and your counselor for whatever I can help you with."

        show yoshinori smile1 at right
        voice audio.yoshinori_vsn17_line8
        yo "The door to opportunity for you to become a scoutmaster yourself will never close."

        hide natsumi2_camp
        hide natsumi2 talking2
        show natsumi_camp at center
        show natsumi talking1 at center
        voice audio.natsumi_vsn17_line7
        n "Thank you so much for being my guide this whole time, sir… "

        show natsumi compassion2 at center
        voice audio.natsumi_vsn17_line8
        n "You and Keitaro were the reason I grew so much in my stay here…"

        show natsumi compassion1 at center
        voice audio.natsumi_vsn17_line9
        n "I promise to always keep striving hard to be a better scout, a better friend, and a better person!"

        show yoshinori compassion1 at right
        voice audio.yoshinori_vsn17_line9
        yo "You don’t know how proud I am to hear that from you, Natsumi."

        voice audio.yoshinori_vsn17_line10
        yo "And for that, I’d like you to have this…"

        show cg_fade at truecenter
        show fx_natsumi_sidequest_yoshinori at fx_pos with dissolve

        voice audio.natsumi_vsn17_line10
        n "A badge…?"

        voice audio.yoshinori_vsn17_line11
        yo "It’s not just any badge, Natsumi. It’s a one-of-a-kind special token of my appreciation for you."

        voice audio.yoshinori_vsn17_line12
        yo "Throughout the years, you have been the most diligent, most considerate, and most reliable scout this camp has ever seen."

        voice audio.yoshinori_vsn17_line13
        yo "Even though this place has gone through a lot of obstacles, you’ve always stayed the same."

        voice audio.yoshinori_vsn17_line14
        yo "And during this term, you’ve only gotten better in ways I never expected."

        voice audio.yoshinori_vsn17_line15
        yo "That’s why you, in your own special way, will always be the best scout I’ve ever had."

        hide cg_fade
        hide fx_natsumi_sidequest_yoshinori
        with dissolve

        show natsumi compassion1 at center
        voice audio.natsumi_vsn17_line11
        n "T-Thank you so much, Scoutmaster Yoshi…"

        voice audio.natsumi_vsn17_line12
        n "This means so much to me! "

        show yoshinori smile1 at right
        voice audio.yoshinori_vsn17_line16
        yo "It’s my pleasure, Natsumi. I hope you wear it with pride by the next summer term!"

        show natsumi talking4 at center
        voice audio.natsumi_vsn17_line13
        n "Yes, sir!"

        show yoshinori talking1 at right
        voice audio.yoshinori_vsn17_line17
        yo "Now, let’s head over to everyone else by the campfire! They’re waiting for us!"
    if sidequest_yoshinori == False:
        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show natsumi_camp at center
        show natsumi normal1 at center
        with move

        show yoshinori_camp at right
        show yoshinori talking2 at right
        with dissolve

        voice audio.yoshinori_v_thereyouare1
        yo "Oh, there you two are!"

        show natsumi laugh2 at center
        voice audio.natsumi_v_yoshinori1
        n "Ah, Scoutmaster Yoshi! Is it time for dinner?"

        show yoshinori talking1 at right
        voice audio.yoshinori_v_agree4a
        yo "Yes, let’s head over to everyone else by the campfire! They’re waiting for us!"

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

    voice audio.keitaro_vsn18_line1
    k "{i}(I’ve come a long way since I joined Camp Buddy and met Natsumi.){/i}"

    voice audio.keitaro_vsh19_line2
    k "{i}(Remembering all of the events that happened during my stay here… it all feels just like yesterday.){/i}"

    voice audio.keitaro_vsh19_line3
    k "{i}(Making new friends… Going out on adventures… Doing exciting camp activities… Celebrating and bonding like one big family… ){/i}"

    voice audio.keitaro_vsn18_line2
    k "{i}(After everything Natsumi and I had gone through this term, we always made sure to be there for each other.){/i}"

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

    voice audio.keitaro_vsn18_line3
    k "{i}(I know that all of the memories I’ve shared with Natsumi and everyone else at Camp Buddy will always be in my heart!){/i}"
    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)
    voice audio.keitaro_vsn18_line4
    k "{i}It feels bittersweet to say goodbye to everyone. Especially to Natsumi.{/i}"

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

    $ after_credits = "day50_natsumipe"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
