label day23_hiro:
    $ day = timeline_day23
    $ day_num = "Day 23"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop
    play bgsound birds loop

    show keitaro_sleep at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_sigh4
    k "*sigh*"
    k "{i}(As much as I want to take my mind off my journal... I just can't stop thinking about it...){/i}"
    k "{i}(All the pictures I took were in there too…){/i}"
    k "{i}(And just when Scoutmaster Yoshi was expecting to see it, this happens...){/i}"
    k "{i}(He must’ve been waiting for me to show it to him yesterday…){/i}"
    k "{i}(But I can't tell him about what happened to my journal... Taiga would just be expelled if I did.){/i}"
    k "{i}(I… shouldn’t really think about this for now… There are still lots of things to be done today anyway.){/i}"

    show natsumi_sleep at left
    show natsumi talking4 at left
    with dissolve

    voice audio.natsumi_v_greeting3b
    n "Rise and shine, guys—"

    show natsumi surprised2 at left
    voice audio.natsumi_v_surprised1a
    n "Oh! Keitaro, you’re already awake!"

    show keitaro talking2 at center
    voice audio.keitaro_v_agree4b
    k "Yeah, I guess I woke up earlier than usual today."

    show hiro2_sleep at right
    show hiro2 tired1 at right
    with dissolve

    voice audio.hiro_v_thinking3c
    hi "Mnnn…. Keitaro woke up before me? That’s a surprise…"

    hide keitaro_sleep
    hide keitaro sigh1
    show keitaro2_sleep at center
    show keitaro2 talking3 at center
    voice audio.keitaro_v_well2
    k "Well, we went to bed pretty early last night after all."

    voice audio.hiro_v_yawn1d
    hi "*yawn* Oh, yeah. I guess that’s true…"

    hide keitaro2_sleep
    hide keitaro2 talking3
    show keitaro_sleep at center
    show keitaro talking1 at center
    voice audio.keitaro_v_rush1
    k "Come on, Hiro! Let’s go and get ready for the day – I’m sure Sir Aiden is waiting on us to help with the cookies!"

    hide hiro2_sleep
    hide hiro2 tired1
    show hiro_sleep at right
    show hiro talking1 at right
    voice audio.hiro_v_surprised1a
    hi "Oh! You’re right! We get to make the first batch today! I’m so excited~"
    hi "But before that… how are you feeling? If you still feel a little upset, I can handle the bake sale, and you can rest here!"

    voice audio.keitaro_v_agree4b
    k "I’m alright, Hiro! I really do feel a lot better than yesterday. Besides, I’m really excited to bake! I wanna see the cute frog cookies!"

    show hiro talking2 at right
    voice audio.hiro_v_agree3d
    hi "Okay, if you say so! I’ll make them extra cute just for you!"

    show natsumi talking1 at left
    voice audio.natsumi_v_goodbye1
    n "I’ll go ahead and wake everyone else up while you two change – have fun with your activity!"

    show keitaro smile1 at center
    voice audio.keitaro_v_goodbye1
    k "You too, Natsumi! Bye!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_kitchen_day with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show keitaro_camp at left
    show keitaro talking1 at left
    show hiro_camp at center
    show hiro normal1 at center
    show aiden2_apron2 at right
    show aiden2 normal1 at right
    voice audio.keitaro_v_greeting1
    k "Good morning, Sir Aiden!"

    show aiden2 talking4 at right
    voice audio.aiden_v_surprised2b
    a "Oh, there you two are! I’ve been waiting for you guys to show up!"

    show aiden2 talking1 at right
    voice audio.aiden_v_apology2
    a "Sorry, but I’m putting you both straight to work! I need help prepping the ingredients while I set up the oven!"
    a "Hiro’s recipe is on the counter in case you guys forget what to get! There’s lots of work to be done!"

    show aiden2 talking2 at right
    voice audio.aiden_v_goodbye1
    a "Just call me if you need anything, alright?"

    show aiden2_apron2 at p6_6
    show aiden2 normal1 at p6_6
    with move

    show keitaro talking2 at left
    voice audio.keitaro_v_amazed2
    k "Wow, Sir Aiden sure is busy already…"

    show hiro laugh2 at center
    voice audio.hiro_v_laugh2
    hi "That’s not much of a surprise anymore."
    hi "You should see him first thing in the morning when he's getting our breakfast ready! He moves so quick, you’d think he has super-speed!"

    show hiro talking1 at center
    voice audio.hiro_v_conjunction1
    hi "Anyway, we better get to work!"

    $ renpy.pause (1.0, hard=True)
    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at center
    show hiro2 confused1 at center
    voice audio.hiro_v_thinking3a
    hi "Let’s see… The recipe says… eggs, milk, butter, flour…"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at center
    show hiro talking2 at center

    hi "Alright, Keitaro. How about you go ahead and start cracking these eggs?"


    hi "You can put them in the bowl over here!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left
    show keitaro2 sad1 at left
    k "..."

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at center
    show hiro2 confused1 at center
    voice audio.hiro_v_keitaro7
    hi "Keitaro? Helloooo?"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at left
    show keitaro surprised1 at left
    voice audio.keitaro_v_oh3
    k "Oh! Right, the eggs! Umm…"

    play sound eggdrop
    show keitaro panic1 at left
    voice audio.keitaro_v_aah2
    k "Ah! Oops!"

    hide aiden2_apron2
    hide aiden2 normal1
    show aiden_apron2 at p6_6
    show aiden talking2 at p6_6

    a "Careful over there!"

    show keitaro panic2 at left
    voice audio.keitaro_v_apology1
    k "Oh, sorry! That was careless… Let me clean that up!"

    show hiro2 confused2 at center

    hi "Keitaro? Are you alright? It’s not like you to be this clumsy."

    show keitaro surprised2 at left
    voice audio.keitaro_v_denial7b1
    k "N-No, I’m alright! I just spaced out for a second is all!"
    k "Here, let me get this cleaned up real quick, and I’ll get back to work!"

    show aiden_apron2 at p5_4
    show aiden normal1 at p5_4
    with move

    show goro_camp at p6_6
    show goro talking7 at p6_6
    with dissolve

    voice audio.goro_v_greeting5
    g "Good morning. Is everything going well here?"

    show aiden talking2 at p5_4
    voice audio.aiden_v_goro7
    a "Oh, Gramps! Good morning! Are you hungry for some cookies?"

    show goro talking8 at p6_6
    voice audio.goro_v_thinking2a
    g "I just thought I’d come and check on your progress. How are things going here?"

    show aiden playful5 at p5_4
    voice audio.aiden_v_impressed3a
    a "Oho~ It looks like someone is in a good mood today! When did you get all warm and chatty?"

    hide goro_camp
    hide goro talking8
    show goro2_camp at p6_6
    show goro2 annoyed2 at p6_6
    voice audio.goro_v_greeting3
    g "I asked you a question. And don’t call me Gramps!"
    g "I… I’m not that old, you know."

    hide aiden_apron2
    hide aiden playful5
    show aiden2_apron2 at p5_4
    show aiden2 laugh1 at p5_4
    voice audio.aiden_v_laugh2
    a "Haha! Don’t mind me. I’m just kidding around with you. Like always."

    show aiden2 talking3 at p5_4
    voice audio.aiden_v_conjunction1b
    a "Anyway, everything is coming along smoothly here! We’ve actually started up our first batch of cookies just now!"

    hide goro2_camp
    hide goro2 annoyed2
    show goro_camp at p6_6
    show goro talking1 at p6_6
    voice audio.goro_v_happy1a
    g "Good. And those two are helping you out?"

    show keitaro_camp at p4_1
    show keitaro normal2 at p4_1
    show hiro2_camp at p4_2
    show hiro2 confused2 at p4_2
    show aiden2_apron2 at p4_3
    show aiden2 normal1 at p4_3
    show goro_camp at p4_4
    show goro talking1 at p4_4
    with move

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p4_2
    show hiro talking1 at p4_2
    voice audio.hiro_v_goro2
    hi "Ah, yes sir! We’re trying to make some samples first before we move on to the finished product."
    hi "We thought it would be best to let everyone try them first so we know if they’ll sell or not."

    show goro talking2 at p4_4
    voice audio.goro_v_agree1b
    g "I see. Do you have some ready that I can try?"

    show aiden2 confused3 at p4_3
    voice audio.aiden_v_confused1a
    a "Eh? I had no idea you had a sweet tooth, Gramps!"

    show goro talking9 at p4_4
    voice audio.goro_v_cocky2
    g "I’m just assessing the product! And would you stop calling me Gramps, already?!"
    g "Oh, and Keitaro. I didn’t realize you were helping out here as well."

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_yessir1a
    k "Oh yes, sir! I wanted to help as much as I could. When Hiro asked me to lend a hand with the baking, I couldn’t say no!"

    hide goro_camp
    hide goro talking9
    show goro2_camp at p4_4
    show goro2 talking2 at p4_4
    voice audio.goro_v_happy2a
    g "You’re being helpful as always, Keitaro. Excellent work."
    g "I know this is off-topic, but my daughter mentioned that she gave you a welcome gift when you first arrived here. "

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p4_1
    show keitaro2 awkward2 at p4_1
    voice audio.keitaro_v_aah3
    k "A-Ah… Yes, sir… Ms. Yuri gave me a journal…"

    hide goro2_camp
    hide goro2 talking2
    show goro_camp at p4_4
    show goro confused1 at p4_4
    voice audio.goro_v_agree1a
    g "I see. And how has that been coming along?"

    show keitaro2 thinking3 at p4_1
    voice audio.keitaro_v_well2
    k "W-Well…"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p4_2
    show hiro2 pain3 at p4_2
    hide goro_camp
    hide goro confused1
    show goro2_camp at p4_4
    show goro2 surprised1 at p4_4
    voice audio.hiro_v_pain4b
    hi "Oww! I umm… I just cut myself!" with vpunch

    show aiden2_apron2 at center
    show aiden2 surprised3 at center
    with move

    voice audio.aiden_v_hiro3
    a "Little chef, I thought I told you to be more careful! "

    show hiro2 shy2 at p4_2
    voice audio.hiro_v_apology2
    hi "S-Sorry!"

    show hiro2 talking1 at p4_2
    voice audio.hiro_v_keitaro1
    hi "Keitaro! You’ve got some bandages, right? Can you get one for me real quick?"

    hide keitaro2_camp
    hide keitaro2 thinking3
    show keitaro_camp at p4_1
    show keitaro talking2 at p4_1
    voice audio.keitaro_v_oh3
    k "Oh! R-Right, I’ll just get them out of my bag – be right back!"
    k "Excuse me, sir!"

    hide keitaro_camp
    hide keitaro talking2
    with dissolve

    show goro2 angry8 at p4_4
    voice audio.goro_v_thinking2a
    g "Be careful when handling knives, Mr. Akiba."

    hide aiden2_apron2
    hide aiden2 surprised3
    show aiden_apron2 at center
    show aiden relief2 at center
    voice audio.aiden_v_relief1
    a "I’m getting goosebumps hearing you all nice and friendly like this, Gramps! The good kind, though!"

    hide goro2_camp
    hide goro2 angry8
    show goro_camp at p4_4
    show goro angry7 at p4_4
    voice audio.goro_v_cocky1
    g "Hmph. You should be a more vigilant scoutmaster by now, Aiden. You must supervise them at all times to avoid accidents like this!"

    show aiden playful2 at center
    voice audio.aiden_v_laugh2
    a "Now, that sounds more like the Gramps I know!"

    show goro annoyed1 at p4_4
    voice audio.goro_v_ignored1
    g "Ehem… Anyways, I’ll be on my way. I have to check on everyone else’s progress, after all."
    g "And, Scoutmaster Aiden? While I know it can get quite hot in the kitchen, I won’t tolerate such revealing attire. Change. Now."

    show aiden talking1 at center
    voice audio.aiden_v_goodbye2
    a "Right. Seeya, Gramps!"

    hide goro_camp
    hide goro annoyed1
    with dissolve

    show hiro2_camp at left2
    show hiro2 talking1 at left2
    show aiden_apron2 at right2
    show aiden talking1 at right2
    with move

    hide aiden_apron2
    hide aiden talking1
    show aiden2_apron2 at right2
    show aiden2 thinking2 at right2
    voice audio.aiden_v_worry1b
    a "Are you alright, little chef? Kinda weird to see you get cut like that in the kitchen. You've got better knife skills than I do."

    show aiden2 confused4 at right2
    voice audio.aiden_v_wait2
    a "Hold on… Why do you even need a knife? I don’t remember there being anything you needed to cut in this recipe…"

    show hiro2 awkward3 at left2
    voice audio.hiro_v_conjunction2c
    hi "W-Well… I kinda did it on purpose so that Sir Goro would stop asking about Keitaro’s journal…"

    show aiden2 surprised3 at right2
    voice audio.aiden_v_surprised1a
    a "What?? Why would you do that?!! Let’s get that cleaned up really quick!"

    show hiro2_camp at left3
    show hiro2 awkward3 at left3
    show aiden2_apron2 at right3
    show aiden2 confused2 at right3
    with move

    play sound tapwater
    voice audio.aiden_v_suspicious1
    a "Why would you wanna make him stop asking about the journal anyways? Isn’t that one of Keitaro’s favorite things?"

    show hiro2 awkward4 at left3

    hi "Well… You gotta promise not to tell, alright? I’m only gonna tell you because you’re my bro!"

    show aiden2 thinking1 at right3
    voice audio.aiden_v_agree4a
    a "O… kay?"

    hide hiro2_camp
    hide hiro2 awkward4
    show hiro_camp at left3
    show hiro angry3 at left3
    voice audio.hiro_v_hmph2
    hi "That stupid Taiga, well… he burned Keitaro’s journal yesterday…"

    show aiden2 surprised2 at right3
    voice audio.aiden_v_surprised1a
    a "W-What?! That’s terrible!"

    hide hiro_camp
    hide hiro angry3
    show hiro2_camp at left3
    show hiro2 sad2 at left3
    voice audio.hiro_v_agree4d
    hi "Yeah… Keitaro was really disappointed… He says he's alright, but it's obvious he's still taking it pretty hard..."

    show hiro2 confused1 at left3
    voice audio.hiro_v_thinking1
    hi "He doesn’t want us to tell the scoutmasters about it either, cause he thinks they’ll make a big deal of it and kick Taiga out…"
    hi "But he’s just so upset about it…"

    show aiden2 compassion2 at right3
    voice audio.aiden_v_relief1
    a "Man, Keitaro really is such a selfless guy, isn’t he? No wonder you’re so into him!"
    a "And that Taiga is kind of an ass too."

    show hiro2 talking1 at left3
    voice audio.hiro_v_thinking3a
    hi "That’s not something a scoutmaster should say, Bro-Aiden…"

    show aiden2 talking3 at right3
    voice audio.aiden_v_needtodo1
    a "You know you should do whatever you can to make him feel better! He’s obviously trying his best to be happy right now."
    a "I know I should do my job as a scoutmaster and tell Yoshi or Gramps, but then as your big bro, I’m gonna give you the perfect chance to show him just how much you care!"

    show aiden2 talking2 at right3
    voice audio.aiden_v_encourage3
    a "This is one of those times that he needs you the most!"

    show hiro2 pout1 at left3
    voice audio.hiro_v_hmph1
    hi "What do you think I’m doing right now? All hell will break loose if Sir Goro finds out what Taiga did!"

    show aiden2 worry1 at right3
    voice audio.aiden_v_compassion1a
    a "I get it - trust me! But don’t go hurting yourself again – that’s just crazy!"

    show hiro2 shy2 at left3
    voice audio.hiro_v_apology1
    hi "Y-You’re right… Sorry, I just panicked…"
    hi "D-Don’t tell him I mentioned any of this to you, okay?"

    show aiden2 confident5 at right3
    voice audio.aiden_v_agree2b
    a "My lips are sealed!"

    show hiro2_camp at center
    show hiro2 shy2 at center
    show aiden2_apron2 at right
    show aiden2 confident5 at right
    with move

    show keitaro_camp at left
    show keitaro talking1 at left
    with dissolve

    voice audio.keitaro_v_greeting2
    k "I’m back, Hiro! Here are some bandages…"

    hide hiro2_camp
    hide hiro2 shy2
    show hiro_camp at center
    show hiro talking2 at center
    voice audio.hiro_v_gratitude2
    hi "Oh thanks, Keitaro! "

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at left
    show keitaro2 worry1 at left
    voice audio.keitaro_v_response2
    k "No problem… Be more careful though, alright? "

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at center
    show hiro2 laugh3 at center
    voice audio.hiro_v_laugh2
    hi "Haha! Says the guy who accidentally dropped an egg a minute ago."

    hide aiden2_apron2
    hide aiden2 confident5
    show aiden_apron2 at right
    show aiden talking1 at right
    voice audio.aiden_v_agree3e
    a "Alright, you two! Now that we’re ready to work again, let’s go to our stations!"

    voice audio.aiden_v_gottawork1
    a "I’ve already laid out the designs over here, so we can start with whichever animal you guys wanna do first!"

    hide hiro2_camp
    hide hiro2 laugh3
    show hiro_camp at center
    show hiro talking1 at center
    voice audio.hiro_v_surprised1a
    hi "Oh, let’s start with the frog cookies! Keitaro will love those!"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at left
    show keitaro talking1 at left
    voice audio.keitaro_v_happy1
    k "Oh yeah! I’m excited to see them! Can we?"

    hide aiden_apron2
    hide aiden talking1
    show aiden2_apron2 at right
    show aiden2 excited1 at right
    voice audio.aiden_v_agree2a
    a "Of course! It’s baking time, bros! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_kitchen_sunset with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show keitaro_camp at left
    show keitaro smile2 at left
    show hiro_camp at center
    show hiro grin2 at center
    show aiden_apron2 at right
    show aiden smile1 at right

    show cg_fade at truecenter
    show fx_hiro8 at fx_pos with Dissolve(0.25)

    play sound ovending
    voice audio.hiro_v_celebrate1
    hi "Tada~! The first batch of animal cookies is all done!"

    voice audio.keitaro_v_aww2
    k "Aww~ They turned out so cute. Can I taste one?"

    voice audio.hiro_v_agree2f
    hi "Sure thing, Keitaro! Take as many as you want!"

    hide cg_fade
    hide fx_hiro8
    with dissolve

    show keitaro amazed1 at left
    voice audio.keitaro_v_exhale1b
    k "Yum~! The frog cookies are green-apple-flavored! I love it!"

    show hiro excited1 at center
    voice audio.hiro_v_happy1
    hi "Woohoo~! I’m so glad you like them, Keitaro! Our hard work really paid off!"

    hide aiden_apron2
    hide aiden smile1
    show aiden2_apron2 at right
    show aiden2 thinking5 at right
    voice audio.aiden_v_idea1
    a "Why don’t you two go around the camp and share some of these with your friends now? I’m sure they’d love to try some!"

    voice audio.hiro_v_surprised1a
    hi "Ooh, that’s a good idea! We did promise to give everyone a sample after all."

    show hiro talking2 at center
    voice audio.hiro_v_rush3
    hi "Come on, Keitaro! Let’s go see everyone!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show keitaro_camp at right2
    show keitaro normal1 at right2
    show hiro2_camp at left2
    show hiro2 confused1 at left2
    voice audio.hiro_v_thinking3a
    hi "Hmm… Where do you think everybody is?"

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_unsure2
    k "I’m not too sure… I guess they’re all working on their activities today?"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at left2
    show hiro laugh1 at left2
    voice audio.hiro_v_laugh2
    hi "Haha, yeah! I was expecting to at least find Natsumi, Seto or Lee out here doing their video. Maybe they’re with a scoutmaster?"

    show keitaro2 confused3 at right2
    voice audio.keitaro_v_thinking5a
    k "I guess so… "

    hide hiro_camp
    hide hiro laugh1
    show hiro2_camp at left2
    show hiro2 awkward1 at left2
    voice audio.hiro_v_thinking1
    hi "Oh, wait! I actually have to pee really badly!"

    show hiro2 awkward2 at left2
    voice audio.hiro_v_conjunction2d
    hi "I’ve been holding it for the last few hours and forgot about it!"
    hi "Can you stay here for a minute with the cookies? I’ll be quick!"

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at right2
    show keitaro laugh1 at right2
    voice audio.keitaro_v_compassion10
    k "Haha, it’s alright! Go ahead, Hiro! I’ll wait for you!"

    hide hiro2_camp
    hide hiro2 awkward2
    show hiro_camp at left2
    show hiro talking1 at left2
    voice audio.hiro_v_gratitude2
    hi "Thanks, Keitaro! Be right back!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_bathroom_sunset with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show hiro_camp at center
    show hiro pain2 at center
    voice audio.hiro_v_ugh1
    hi "Oh man, I’ve gotta go so bad…!!"

    play sound stallopen
    show hiro2_camp at right2
    show hiro2 pain2 at right2
    show taiga2_camp at left2
    show taiga2 shy1 at left2
    with move

    hide hiro2_camp
    hide hiro2 pain2
    show hiro_camp at right2
    show hiro surprised3 at right2
    voice audio.hiro_v_surprised4b
    hi "WAH!!"

    hide taiga2_camp
    hide taiga2 shy1
    show taiga3_camp at left2
    show taiga surprised1 at left2
    voice audio.taiga2_v_surprised2c
    t "AHHHH!"

    show hiro angry5 at right2
    voice audio.hiro_v_taiga2
    hi "Taiga?! What are you doing here?!"
    hi "Why are you sneaking around our bathroom?! Are you up to no good again?! Why can’t you just leave us alone?!"

    hide taiga3_camp
    hide taiga surprised1
    show taiga2_camp at left2
    show taiga2 worry3 at left2
    voice audio.taiga_v_wait1c
    t "W-Wait!! I’m not doing anything bad, I swear!"

    show hiro angry1 at right2
    voice audio.hiro_v_suspicious1
    hi "What do you have behind your back?!"

    show taiga2 shy1 at left2
    voice audio.taiga2_v_surprised2b
    t "I-It’s nothing. I-"

    show hiro angry5 at right2
    voice audio.hiro_v_hey1
    hi "Hey! That’s Keitaro’s journal! What are you trying to do to it now?! "

    show taiga2 worry4 at left2
    voice audio.taiga2_v_request1b
    t "P-Please, let me explain! I’m not here to cause trouble!"

    hide hiro_camp
    hide hiro angry5
    show hiro2_camp at right2
    show hiro2 annoyed2 at right2
    voice audio.hiro_v_sarcastic3
    hi "Oh yeah? Then why are you sneaking around in our bathroom, stealing Keitaro’s stuff?! "
    hi "Isn’t it bad enough that you’ve burnt it?!"

    show taiga2 talking1 at left2
    voice audio.taiga2_v_rush1b
    t "I’m here to fix it..! When I heard you come into the cabin, I rushed to hide here in the bathroom…"

    show hiro2 angry1 at right2
    voice audio.hiro_v_panic3
    hi "What…? Why should I believe you?"

    show taiga2 worry1 at left2
    voice audio.taiga2_v_hiro1b
    t "I-I’m not expecting you to just believe me… but… I just want you to hear me out…"

    show taiga2 sad5 at left2
    voice audio.taiga_v_conjunction4a1
    t "I’m trying to rewrite everything in the journal… But… I don’t know everything that was in it…"
    t "You’re the one who’s closest to him, right? I-I actually wanted to ask for your help too…"

    show taiga2 sad6 at left2
    voice audio.taiga2_v_conjunction3a
    t "I know what I did was wrong… And you must hate me for everything I’ve done…"

    show hiro2 annoyed3 at right2
    voice audio.hiro_v_question3
    hi "Huh?! Since when did you start acting like this?!"
    t "..."

    show taiga2 sad4 at left2
    voice audio.taiga_v_i2
    t "I… I just want to make up for my past..."

    hide hiro2_camp
    hide hiro2 annoyed3
    show hiro_camp at right2
    show hiro annoyed2 at right2
    voice audio.hiro_v_sooo3
    hi "So, you finally realized how much of a jerk you were then?"

    voice audio.taiga2_v_agree3a
    t "Y-Yes… I’m trying really hard to fix it… And I wanted to make it up to Keitaro especially…"

    show taiga2 sigh1 at left2
    voice audio.taiga2_v_confused1a
    t "But… I really need your help…"

    hide hiro_camp
    hide hiro annoyed2
    show hiro2_camp at right2
    show hiro2 confused1 at right2
    voice audio.hiro_v_thinking1
    hi "How can I be sure you’re not just scheming against us again?!"

    hide taiga2_camp
    hide taiga2 sigh1
    show taiga3_camp at left2
    show taiga panic1 at left2
    voice audio.taiga2_v_surprised2c
    t "I-I swear I’m not! Don’t you want to see Keitaro happy again?"

    show hiro2 angry6 at right2
    hi "..."

    hide taiga3_camp
    hide taiga panic1
    show taiga2_camp at left2
    show taiga2 thinking4 at left2
    voice audio.taiga2_v_conjunction3a
    t "W-Well…?"

    hide hiro2_camp
    hide hiro2 angry6
    show hiro_camp at right2
    show hiro annoyed1 at right2
    voice audio.hiro_v_wait3a
    hi "Hold that thought!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    play sound toiletflush
    scene cg black with fade

    scene bg_bathroom_sunset with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu

    show hiro2_camp at right2
    show hiro2 relief3 at right2
    show taiga2_camp at left2
    show taiga2 awkward1 at left2
    voice audio.hiro_v_relief6b
    hi "Whew, I thought I was gonna explode if I held that any longer."

    show taiga2 annoyed1 at left2
    voice audio.taiga2_v_thinking1d
    t "D-Did you really have to do that mid-conversation…?"

    hide hiro2_camp
    hide hiro2 relief3
    show hiro_camp at right2
    show hiro angry1 at right2
    voice audio.hiro_v_hey1
    hi "Hey! It’s not my fault! I almost peed myself when you startled me!"

    show taiga2 confused1 at left2
    voice audio.taiga2_v_conjunction3c
    t "Well, are you gonna help me or not?"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at right2
    show hiro2 confused1 at right2
    hi "{i}(Hmmm… Keitaro has been really upset since yesterday…){/i}"
    hi "{i}(Maybe this will be enough to make him smile again…?){/i}"
    hi "{i}(But how can I just trust that stupid Taiga?!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "{i}(But how can I just trust that stupid Taiga?!){fast}{/i}"
        "I'll help, but don't expect me to forgive you!":
            $ working = True
            $ score_hiro -= 1
            hide hiro2_camp
            hide hiro2 confused1
            show hiro_camp at right2
            show hiro talking3 at right2
            voice audio.hiro_v_conjunction2
            hi "A-Anyways! Fine, I’ll help you!"

            hide taiga2_camp
            hide taiga2 confused1
            show taiga3_camp at left2
            show taiga surprised3 at left2
            voice audio.taiga2_v_doubt1b
            t "R-Really?!"

            hide hiro_camp
            hide hiro talking3
            show hiro2_camp at right2
            show hiro2 annoyed1 at right2
            voice audio.hiro_v_agree4d
            hi "Yeah, but I’m still not ready to forgive you for what you’ve done."
            hi "You’re going to have to prove to me that you really wanna help Keitaro!"

            hide taiga3_camp
            hide taiga surprised3
            show taiga2_camp at left2
            show taiga2 relief3 at left2
            voice audio.taiga2_v_agree2a
            t "O-Okay… I didn’t expect you to let me off the hook so easily… But thank you for at least giving me a chance."

            show taiga2 talking2 at left2
            voice audio.taiga2_v_request2b
            t "So we should get started with-"
        "Fine, but only because it's what Keitaro would want!":
            $ working = True
            hide hiro2_camp
            hide hiro2 confused1
            show hiro_camp at right2
            show hiro talking3 at right2
            voice audio.hiro_v_conjunction2
            hi "A-Anyways! Fine, I’ll help you!"

            hide taiga2_camp
            hide taiga2 confused1
            show taiga3_camp at left2
            show taiga surprised3 at left2
            voice audio.taiga2_v_doubt1b
            t "R-Really?!"

            show hiro annoyed1 at right2
            voice audio.hiro_v_conjunction2a
            hi "But I wanna be clear – I’m doing this for Keitaro, not you."
            hi "Really, you should be fixing this mess yourself since you’re the one who caused it!"

            hide hiro_camp
            hide hiro annoyed1
            show hiro2_camp at right2
            show hiro2 annoyed3 at right2
            voice audio.hiro_v_thinking3a
            hi "But I guess you’re lucky some of Keitaro’s niceness has rubbed off on me."

            hide taiga3_camp
            hide taiga surprised3
            show taiga2_camp at left2
            show taiga2 talking2 at left2
            voice audio.taiga2_v_gratitude2a2
            t "T-Thank you…! So we should get started-"
        "We'll work together for Keitaro!":
            $ working = True
            $ score_hiro += 1
            hide hiro2_camp
            hide hiro2 confused1
            show hiro_camp at right2
            show hiro talking1 at right2
            voice audio.hiro_v_conjunction2
            hi "A-Anyways! Yeah, let’s redo the journal! "

            hide taiga2_camp
            hide taiga2 confused1
            show taiga3_camp at left2
            show taiga surprised3 at left2
            voice audio.taiga2_v_doubt1b
            t "R-Really?!"

            show hiro talking3 at right2
            voice audio.hiro_v_agree2e
            hi "Of course! That journal meant a lot to Keitaro, and fixing it will make him happy again."
            hi "He'd also want to see how much you've changed. And I can't just ignore what you've been doing to making things right."

            hide taiga3_camp
            hide taiga surprised3
            show taiga2_camp at left2
            show taiga2 compassion3 at left2
            voice audio.taiga2_v_gratitude2a2
            t "T-Thank you…! So, we should get started-"
        "Let's forget the past, and work on this journal together!":
            $ working = True
            $ score_hiro += 2
            hide hiro2_camp
            hide hiro2 confused1
            show hiro_camp at right2
            show hiro talking2 at right2
            voice audio.hiro_v_conjunction2
            hi "A-Anyways! I can tell that you really want to help. And that you’ve changed a lot since then. "
            hi "Let’s put the past behind us, and work together to make Keitaro happy again, alright?"

            hide taiga2_camp
            hide taiga2 confused1
            show taiga3_camp at left2
            show taiga surprised3 at left2
            voice audio.taiga2_v_doubt1b
            t "R-Really?! You’d forgive me so easily?!"

            show hiro laugh2 at right2
            voice audio.hiro_v_laugh2
            hi "Heh, I guess you could say that some of Keitaro’s kindness has rubbed off on me…"
            hi "There’s no point in holding grudges. They just make everyone miserable."

            hide taiga3_camp
            hide taiga surprised3
            show taiga2_camp at left2
            show taiga2 compassion2 at left2
            voice audio.taiga2_v_gratitude2a2
            t "T-Thank you, Hiro…. I promise you won’t regret it!"

            show taiga2 talking5 at left2
            voice audio.taiga2_v_request2b
            t "So, we should get started-"
    hide hiro2_camp
    hide hiro2 annoyed3
    hide hiro2 annoyed1
    show hiro_camp at right2
    show hiro talking1 at right2
    voice audio.hiro_v_wait3b
    hi "Hold on! We can’t work on it right now. Keitaro’s waiting for me outside, after all. We can talk about this more later."
    hi "Why don’t you meet me after sundown at the mess hall? We’ll talk after I finish all of my activities for the day!"

    show taiga2 talking3 at left2
    voice audio.taiga2_v_surprised1c
    t "O-Oh, okay…"

    voice audio.hiro_v_thinking3a
    hi "…And don’t mention this to Keitaro! He’s still pretty sensitive about the whole journal thing."

    show taiga2 talking3 at left2
    voice audio.taiga2_v_agree1b
    t "G-Got it…"

    hide hiro_camp
    hide hiro talking1
    with dissolve

    show taiga2_camp at center
    show taiga2 talking3 at center
    with move

    t "..."

    show taiga2 sigh1 at center
    voice audio.taiga_v_sigh1
    t "I-I didn’t expect that to go so well… I guess Hiro has changed too…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show hiro_camp at p5_1
    show hiro talking2 at p5_1
    show yoichi2_camp at p5_2
    show yoichi2 normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    show natsumi_camp at p5_5
    show natsumi normal1 at p5_5
    voice audio.hiro_v_keitaro2
    hi "Keitaro! I’m back- Oh! You found everyone?"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree2
    k "Yep! I happened to see everyone outside while I was waiting – but you missed it! Everyone already tried all the cookies!"

    show natsumi talking1 at p5_5
    voice audio.natsumi_v_amazed1
    n "These cookies were amazing, Hiro! I loved the mint-flavored beetle cookies!"

    show hunter talking3 at p5_4
    voice audio.hunter_v_agree1b
    hu "Yeah! I’m sure these will sell really well! The bunny cookie was so cute! I didn’t really want to eat it, but the lemon scent coming out from it was so irresistible!"
    hu "Have you guys figured out how you’re going to sell them yet? "

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p5_1
    show hiro2 confused1 at p5_1
    voice audio.hiro_v_thinking3a
    hi "Hmmm, we’re still not sure… I’ll have to ask Bro-Aiden about that."

    hide hunter_camp
    hide hunter talking3
    show hunter2_camp at p5_4
    show hunter2 thinking2 at p5_4
    voice audio.hunter_v_doubt1
    hu "I think you guys could reach a lot of people if you went door to door."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_5
    show natsumi2 talking4 at p5_5
    voice audio.natsumi_v_thinking1
    n "They could also sell a bunch if they set up a sales booth! "

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_1
    show hiro laugh2 at p5_1
    voice audio.hiro_v_laugh1
    hi "Haha! Well, we’re not expecting to be super successful or anything."
    hi "But we just want to help the camp however we can!"

    show hunter2 talking3 at p5_4
    voice audio.hunter_v_suspicious1
    hu "I think you’re selling yourself short, Hiro. These cookies are really good! I’m sure you’d be able to sell these really well!"

    hide hiro_camp
    hide hiro laugh2
    show hiro2_camp at p5_1
    show hiro2 compassion3 at p5_1
    voice audio.hiro_v_sad3
    hi "Aww, thanks, Hunter! I’m glad you guys like them so much~"
    hi "Speaking of, I haven’t actually tasted any of them yet! Where are the-"

    hide yoichi2_camp
    hide yoichi2 normal1
    show yoichi_camp at p5_2
    show yoichi surprised1 at p5_2
    voice audio.yoichi_v_eating1c
    yi "*munch munch* Oh."

    hide hiro2_camp
    hide hiro2 compassion3
    show hiro_camp at p5_1
    show hiro angry1 at p5_1
    voice audio.hiro_v_yoichi7
    hi "Yoichi! You frikkin' ate them all?! We were gonna share them with the scoutmasters, you hog!"

    show yoichi annoyed1 at p5_2
    voice audio.yoichi_v_hah1
    yi "Oh come on. It’s not that big of a deal… Besides, I guess these cookies are pretty good. "

    voice audio.hiro_v_panic3
    hi "You ate the whole tray and all you can say is that they’re “pretty good?” You’re the worst!"

    show yoichi angry1 at p5_2
    voice audio.yoichi_v_hey1
    yi "Stop being so noisy, Torch-head! You can just bake some more anyways!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p5_1
    show hiro2 annoyed2 at p5_1
    voice audio.hiro_v_sarcastic1
    hi "Sure thing! Let me just wave my magic wand, and the cookies will magically appear!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_2
    show yoichi2 angry3 at p5_2
    voice audio.yoichi_v_confident5c3
    yi "See? It doesn’t sound so hard!"

    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at p5_1
    show hiro angry3 at p5_1
    voice audio.hiro_v_ugh2
    hi "Do you even know how baking works?!"

    show yoichi2 annoyed2 at p5_2
    voice audio.yoichi_v_whatever3
    yi "Don’t know, don’t care! Call me if you have more cookies!"
    yi "Oh yeah, and make more of those s’mores wolf cookies, will you?"

    hide yoichi2_camp
    hide yoichi2 annoyed2
    with dissolve

    show hiro_camp at p4_1
    show hiro angry4 at p4_1
    show keitaro_camp at p4_2
    show keitaro laugh1 at p4_2
    show hunter2_camp at p4_3
    show hunter2 smile1 at p4_3
    show natsumi2_camp at p4_4
    show natsumi2 normal1 at p4_4
    with move

    voice audio.hiro_v_annoyed3
    hi "Ugh! So annoying! And I was so excited to try one of the raccoon cookies…"

    show keitaro laugh2 at p4_2
    voice audio.keitaro_v_laugh2
    k "Haha! It’s alright, Hiro! It just means that the cookies were really good!"
    k "We can cook up a fresh batch for the scoutmasters while it’s still light out!"

    show hiro talking2 at p4_1
    voice audio.hiro_v_agree4c
    hi "Yeah, you’re right! Bro-Aiden is probably waiting to hear everyone’s feedback anyways."
    hi "Sorry, guys! But we need to get back to work now, thanks to Wolfboy!"

    hide natsumi2_camp
    hide natsumi2 normal1
    show natsumi_camp at p4_4
    show natsumi laugh1 at p4_4
    voice audio.natsumi_v_laugh1
    n "Haha! No problem, Hiro! Our group is still busy with the video, after all."

    hide hunter2_camp
    hide hunter2 smile1
    show hunter_camp at p4_3
    show hunter smile2 at p4_3
    voice audio.hunter_v_gratitude3
    hu "Thanks for sharing the cookies with us, by the way. They were really good!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_response2
    k "No problem! We’re glad you guys liked them!"

    show hiro talking1 at p4_1
    voice audio.hiro_v_agree3d
    hi "Alright! Time for us to go, Keitaro! We’ll get this new batch whipped up in no time!"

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

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music warm_touch loop

    show hiro2_camp at left2
    show hiro2 tired2 at left2
    show keitaro_camp at right2
    show keitaro normal1 at right2
    voice audio.hiro_v_relief4
    hi "Fwaaah! I’m beat!"

    show keitaro sigh1 at right2
    voice audio.keitaro_v_agree2
    k "Yeah, me too… I’ve never spent so much time in a kitchen before!"
    k "But I’ve gotta hand it to you, Hiro. Cooking isn’t just a walk in the park!"

    show keitaro sigh2 at right2
    voice audio.keitaro_v_relief2
    k "It’s so tiring and you have to be so meticulous... That and the kitchen can get so hot and closed off!"

    hide hiro2_camp
    hide hiro2 tired2
    show hiro_camp at left2
    show hiro laugh2 at left2
    voice audio.hiro_v_laugh1
    hi "Haha, I’m already used to it! Besides, the exhaustion goes right away when you see the person you made it all for enjoying their food~"

    show hiro talking3 at left2
    voice audio.hiro_v_conjunction1
    hi "Anyway, I’m all sticky and sweaty from being in the kitchen all day… I think I’m gonna take a bath."
    hi "Wanna come with me~?"

    voice audio.keitaro_v_agree5a
    k "Sure, Hiro! A bath sounds nice~"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_bathroom_night_lightson with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon_slow loop
    play bgsound sfxloop_shower loop

    show hiro_soap at left2
    show hiro relief1 at left2
    show keitaro_soap at right2
    show keitaro normal1 at right2
    voice audio.hiro_v_relief4
    hi "Fwahhh… a bath feels so nice after a long day of work in the kitchen!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh4
    k "Haha, yeah~ I can feel all of my stress melting away!"

    show hiro compassion1 at left2
    voice audio.hiro_v_aww1a
    hi "Aww~ I’m so glad to see you smiling again, Keitaro~"
    hi "I’ve been worried about you all day, you know…"

    hide keitaro_soap
    hide keitaro laugh1
    show keitaro2_soap at right2
    show keitaro2 confused2 at right2
    voice audio.keitaro_v_surprised6
    k "Ehh? What do you mean…?"

    hide hiro_soap
    hide hiro compassion1
    show hiro2_soap at left2
    show hiro2 awkward1 at left2
    voice audio.hiro_v_well1
    hi "W-Well, you know… after what happened yesterday…"

    show keitaro2 sad1 at right2
    voice audio.keitaro_v_oh1
    k "O-Oh…"
    k "{i}(I had completely forgotten about what happened with my journal yesterday…){/i}"
    k "{i}(I guess Hiro had been trying to take my mind off of it all day…){/i}"

    show hiro2 worry1 at left2
    voice audio.hiro_v_keitaro9
    hi "K-Keitaro? Are you alright? "

    voice audio.hiro_v_apology1
    hi "S-Sorry, I shouldn’t have brought it up…"

    hide keitaro2_soap
    hide keitaro2 sad1
    show keitaro_soap at right2
    show keitaro surprised1 at right2
    voice audio.keitaro_v_denial7c2
    k "N-No, it’s not that! It’s just…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "N-No, it’s not that! It’s just…{fast}"
        "It was really nice of you to do.":
            $ working = True
            show keitaro compassion1 at right2
            voice audio.keitaro_v_laugh4
            k "It was really nice of you to take care of me today."

            show hiro2 confused1 at left2
            voice audio.hiro_v_question1
            hi "E-Eh? What?"

            hide keitaro_soap
            hide keitaro compassion1
            show keitaro2_soap at right2
            show keitaro2 compassion1 at right2
            voice audio.keitaro_v_well1
            k "I know you've been trying to cheer me up all day... So I wanna thank you for that..."

            hide hiro2_soap
            hide hiro2 confused1
            show hiro_soap at left2
            show hiro grin1 at left2
            voice audio.hiro_v_sad3
            hi "Aww~ It's my pleasure, Keitaro!"
            hi "I'm just glad to see you’re feeling better than before! I know you’ve had a lot on your mind."

            show keitaro2 compassion2 at right2
            voice audio.keitaro_v_agree2
            k "Y-Yeah, I guess you're right..."

            show hiro surprised1 at left2
            voice audio.hiro_v_idea2
            hi "Oh! I just got an idea! Come here, and I'll scrub your back~!"

            show keitaro2 smile1 at right2
            voice audio.keitaro_v_agree5a
            k "A-Alright..."

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            play sound clotheschanging
            scene cg black with fade
            jump day23_afterfanservice_hiro
        "You didn't have to do all of that for me.":
            $ working = True
            $ score_hiro -= 1
            hide keitaro_soap
            hide keitaro surprised1
            show keitaro2_soap at right2
            show keitaro2 awkward1 at right2
            voice audio.keitaro_v_surprised6
            k "You didn't have to do all of that for me, you know..."

            show hiro2 confused1 at left2
            voice audio.hiro_v_confused1
            hi "E-Eh?"

            show keitaro2 awkward2 at right2
            voice audio.keitaro_v_well1
            k "I mean... it must’ve been annoying to deal with me being mopey all day…"

            show hiro2 compassion1 at left2
            voice audio.hiro_v_compassion2
            hi "Don't worry, Keitaro! I totally understand! "
            hi "I know you’ve got a lot on your mind! And it’s alright to be sad sometimes!"

            show keitaro2 compassion2 at right2
            voice audio.keitaro_v_agree2
            k "Y-Yeah, I guess you're right..."

            hide hiro2_soap
            hide hiro2 compassion1
            show hiro_soap at left2
            show hiro surprised1 at left2
            voice audio.hiro_v_idea2
            hi "Oh! I just got an idea! Come here, and I'll scrub your back~!"

            show keitaro2 smile1 at right2
            voice audio.keitaro_v_agree5a
            k "A-Alright..."

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            play sound clotheschanging
            scene cg black with fade
            jump day23_afterfanservice_hiro
        "Offer to wash Hiro's back.":
            $ working = True
            $ score_hiro += 1
            show keitaro smile1 at right2
            voice audio.keitaro_v_thinking1
            k "...How about I wash your back for you?"

            show hiro2 confused1 at left2
            voice audio.hiro_v_question1
            hi "Eh? Where did that come from?"

            hide keitaro_soap
            hide keitaro smile1
            show keitaro2_soap at right2
            show keitaro2 compassion1 at right2
            voice audio.keitaro_v_well1
            k "W-Well, you’ve been doing such a good job taking care of me today…"

            show keitaro2 smile1 at right2
            k "It’s the least I could do to thank you!"

            hide hiro2_soap
            hide hiro2 confused1
            show hiro_soap at left2
            show hiro amazed1 at left2
            voice audio.hiro_v_sigh1
            hi "Wahhh... Keitaro..."

            show hiro grin1 at left2
            hi "I’d love to get a back scrub from you~"

            show hiro_soap at center
            show hiro grin1 at center
            with move

            hide keitaro2_soap
            hide keitaro2 smile1
            show keitaro_soap at right2
            show keitaro surprised1 at right2
            k "A-Ah..! Hiro, careful! The floor is covered in soa-"

            show hiro panic1 at center
            voice audio.hiro_v_pain4b
            hi "WAH!" with vpunch

            play sound fallingbody
            scene cg black
            jump day23_hirofanservice
        "Give Hiro a hug.":
            $ working = True
            $ score_hiro += 2
            show keitaro_soap at right4
            show keitaro smile1 at right4
            show hiro2_soap at left4
            show hiro2 worry1 at left4
            with move

            hide hiro2_soap
            hide hiro2 worry1
            show hiro_soap at left4
            show hiro surprised1 at left4
            voice audio.hiro_v_surprised4b
            hi "Wah! Keitaro!"
            k "*hugs tight*"

            show keitaro compassion1 at right4
            voice audio.keitaro_v_gratitude2
            k "Thank you for taking care of me all day, Hiro…"

            show hiro compassion1 at left4
            voice audio.hiro_v_sad3
            hi "Aww~ Keitaro..."
            hi "You know I'd do anything for you~"

            show keitaro playful2 at right4
            voice audio.keitaro_v_laugh1
            k "Hehe, hugging all soapy like this feels kinda weird~"

            hide hiro_soap
            hide hiro compassion1
            show hiro_soap_blush1 at left4
            show hiro playful2 at left4
            voice audio.hiro_v_keitarosexy1a2
            hi "I don’t mind, especially since I feel something else poking into me~"

            hide keitaro_soap
            hide keitaro playful2
            show keitaro_soap_blush1 at right4
            show keitaro panic1 at right4
            voice audio.keitaro_v_hiro4
            k "Wah! Hiro!"

            show hiro grin1 at left4
            voice audio.hiro_v_disagree3
            hi "Nope! You're not going anywhere!"

            show keitaro panic2 at right4
            voice audio.keitaro_v_wait1
            k "W-Wait, if you keep squirming like that I'm gonna get-"

            show hiro playful1 at left4
            voice audio.hiro_v_scheming1
            hi "Exactly!"

            show keitaro panic1 at right4
            voice audio.keitaro_v_hiro5
            k "Hiro! Don't move so much. It's really slippery, we might-"

            show hiro panic1 at left4
            voice audio.hiro_v_pain4b
            hi "WAH!" with vpunch

            play sound fallingbody
            scene cg black
            jump day23_hirofanservice

label day23_hirofanservice:
    scene cg hiro3v2_1 with fade
    voice audio.hiro_vsh9_line1
    hi "O-Oww!"

    voice audio.keitaro_vsh9_line1
    k "A-Are you alright, Hiro?! It looks like you hit your head…!"

    show cg hiro3v2_2 with Dissolve(0.25)
    voice audio.hiro_vsh9_line2
    hi "Y-Yeah, I’m fine, it’s just a little bump…"
    k "..."
    k "{i}(Seeing Hiro like this feels so familiar... It’s just like that time we first took a shower together.){/i}"
    k "{i}(But this time, he's much more exposed... With only those soap suds covering him... it makes me want to-){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(But this time, he's much more exposed... With only those soap suds covering him... It makes me want to-){fast}{/i}"
        "Give him a 'shower.'":
            $ working = True
            show cg hiro3v2_4a with Dissolve(0.25)
            voice audio.hiro_vsh9_line3b1
            hi "Ah…!"

            show cg hiro3v2_4b with Dissolve(0.25)
            voice audio.hiro_vsh9_line3b2
            hi "Hehe, you really wanna give me a bath that much?"

            voice audio.keitaro_vsh9_line2b1
            k "Ahh… I can see everything from here…"

            voice audio.hiro_vsh9_line3b3
            hi "I’m enjoying the angle from down here too~"

            play sound doorclose
            voice audio.hiro_vsh9_line4d
            hi "Eh? Did you hear that, Keitaro?"

            voice audio.taiga_vsh9_line1
            t "Hiro??"

            scene bg_bathroom_night_lightson with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu

            show hiro_naked_blush1 at left3
            show hiro surprised1 at left3
            show keitaro2_naked_blush1 at right3
            show keitaro2 confused1 at right3
            hi "{i}(Oh crap! That must be Taiga! I totally forgot I was meeting him at the mess hall! He must be looking for me now!){/i}"

            show hiro annoyed1 at left3
            hi "{i}(Why am I so unlucky… Just when Keitaro’s in the mood to play with me again…){/i}"

            show keitaro2 confused2 at right3
            k "That sounds like… "

            hide hiro_naked_blush1
            hide hiro surprised1
            show hiro2_naked_blush1 at left3
            show hiro2 laugh2 at left3
            voice audio.hiro_v_surprised1a
            hi "Oh, Keitaro! That’s gotta be Wolfboy! I forgot he had something he wanted to give me! Hahaha!"
            hi "Sorry, Keitaro, but I better not keep him waiting!"

            show keitaro2 talking1 at right3
            voice audio.keitaro_v_sure1
            k "S-Sure, Hiro! Please go ahead! You’re already washed up, anyway!"

            show hiro2 smile1 at left3
            voice audio.hiro_v_alright2
            hi "Alright, Keitaro! I’ll go get dressed!"

            hide hiro2_naked_blush1
            hide hiro2 smile1
            with dissolve

            show keitaro2_naked_blush1 at center
            show keitaro2 confused1 at center
            with move

            voice audio.keitaro_v_thinking5b
            k "Huh...? That was weird..."
            k "Oh well, Hiro and Yoichi are always unpredictable anyways."
        "Water-gun that crotch!":

            $ working = True
            $ score_hiro -= 1
            play sound waterspray1
            show cg hiro3v2_3a with Dissolve(0.25)
            voice audio.keitaro_vsh9_line2a1
            k "Water gun!"

            voice audio.hiro_vsh9_line3a1
            hi "Oww! Oww! Keitaro! That hurts!"

            show cg hiro3v2_3b with Dissolve(0.25)
            voice audio.keitaro_vsh9_line2a2
            k "A-Ah..! I’m so sorry, Hiro!"

            voice audio.hiro_vsh9_line3a2
            hi "Whew… I thought I was gonna lose my dick!"

            voice audio.keitaro_vsh9_line2a3
            k "I forgot I had the shower hose at max…"

            voice audio.keitaro_vsh9_line2a4
            k "Let me just tweak it and…"

            show cg hiro3v2_3c with Dissolve(0.25)
            voice audio.hiro_vsh9_line3a3
            hi "Hehe, you really wanna give me a bath that much?"

            play sound doorclose
            voice audio.hiro_vsh9_line4d
            hi "Eh? Did you hear that, Keitaro?"

            voice audio.taiga_vsh9_line1
            t "Hiro??"

            scene bg_bathroom_night_lightson with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu

            show hiro_naked_blush1 at left3
            show hiro surprised1 at left3
            show keitaro2_naked_blush1 at right3
            show keitaro2 confused1 at right3
            hi "{i}(Oh crap! That must be Taiga! I totally forgot I was meeting him at the mess hall! He must be looking for me now!){/i}"

            show hiro annoyed1 at left3
            hi "{i}(Why am I so unlucky… Just when Keitaro’s in the mood to play with me again…){/i}"

            show keitaro2 confused2 at right3
            k "That sounds like… "

            hide hiro_naked_blush1
            hide hiro surprised1
            show hiro2_naked_blush1 at left3
            show hiro2 laugh2 at left3
            voice audio.hiro_v_surprised1a
            hi "Oh, Keitaro! That’s gotta be Wolfboy! I forgot he had something he wanted to give me! Hahaha!"
            hi "Sorry, Keitaro, but I better not keep him waiting!"

            show keitaro2 talking1 at right3
            voice audio.keitaro_v_sure1
            k "S-Sure, Hiro! Please go ahead! You’re already washed up, anyway!"

            show hiro2 smile1 at left3
            voice audio.hiro_v_alright2
            hi "Alright, Keitaro! I’ll go get dressed!"

            hide hiro2_naked_blush1
            hide hiro2 smile1
            with dissolve

            show keitaro2_naked_blush1 at center
            show keitaro2 confused1 at center
            with move

            voice audio.keitaro_v_thinking5b
            k "Huh...? That was weird..."
            k " Oh well, Hiro and Yoichi are always unpredictable anyways."
        "Masterbathe.":

            $ working = True
            $ score_hiro += 1
            play sound waterspray1
            show cg hiro3v2_5a with Dissolve(0.25)
            voice audio.hiro_vsh9_line3c1
            hi "Wah!"

            show cg hiro3v2_5b with Dissolve(0.25)
            voice audio.hiro_vsh9_line3c2
            hi "WAHAHAHA! T-That tickles, Keitaro! S-Stop!!"

            show cg hiro3v2_5c with Dissolve(0.25)
            voice audio.hiro_vsh9_line3c3
            hi "Whew… Look at what you did, Keitaro…"

            voice audio.keitaro_vsh9_line2d3
            k "T-The soap was in the way, and I wanted to see all of you…"

            show cg hiro3v2_5d with Dissolve(0.25)
            voice audio.hiro_vsh9_line3c4
            hi "Hehe, you really wanna give me a bath that badly?"

            voice audio.hiro_vsh9_line3c5
            hi "Someone’s really naughty today~"

            voice audio.keitaro_vsh9_line2d4
            k "I can’t help it… "

            voice audio.hiro_vsh9_line3c6
            hi "Now come here, and take care of this~ It’s been a while since we last-"

            play sound doorclose
            voice audio.hiro_vsh9_line4d
            hi "Eh? Did you hear that, Keitaro?"

            voice audio.taiga_vsh9_line1
            t "Hiro??"

            scene bg_bathroom_night_lightson with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu

            show hiro_naked_hard_blush1 at left3
            show hiro surprised1 at left3
            show keitaro2_naked_hard_blush1 at right3
            show keitaro2 confused1 at right3
            hi "{i}(Oh crap! That must be Taiga! I totally forgot I was meeting him at the mess hall! He must be looking for me now!){/i}"

            show hiro annoyed1 at left3
            hi "{i}(Why am I so unlucky… Just when Keitaro’s in the mood to play with me again…){/i}"

            show keitaro2 confused2 at right3
            k "That sounds like… "

            hide hiro_naked_hard_blush1
            hide hiro surprised1
            show hiro2_naked_blush1_hard at left3
            show hiro2 laugh2 at left3
            voice audio.hiro_v_surprised1a
            hi "Oh, Keitaro! That’s gotta be Wolfboy! I forgot he had something he wanted to give me! Hahaha!"
            hi "Sorry, Keitaro, but I better not keep him waiting!"

            show keitaro2 talking1 at right3
            voice audio.keitaro_v_sure1
            k "S-Sure, Hiro! Please go ahead! You’re already washed up, anyway!"

            show hiro2 smile1 at left3
            voice audio.hiro_v_alright2
            hi "Alright, Keitaro! I’ll go get dressed!"

            hide hiro2_naked_blush1_hard
            hide hiro2 smile1
            with dissolve

            show keitaro2_naked_hard_blush1 at center
            show keitaro2 confused1 at center
            with move

            voice audio.keitaro_v_thinking5b
            k "Huh...? That was weird..."
            k " Oh well, Hiro and Yoichi are always unpredictable anyways."
        "Scrub-a-dubba-rubber-duck!":

            $ working = True
            $ score_hiro += 2
            play sound soapsound
            show cg hiro3v2_6a with Dissolve(0.25)
            voice audio.hiro_vsh9_line3d1
            hi "Wah! Keitaro!"

            show cg hiro3v2_6b with Dissolve(0.25)
            voice audio.keitaro_vsh9_line2d1
            k "Ahh… You’re so cute, Hiro…"

            show cg hiro3v2_6c with Dissolve(0.25)
            voice audio.hiro_vsh9_line3d2
            hi "Haa… Keitaro, if you keep doing that I’m gonna…"

            show cg hiro3v2_6d with Dissolve(0.25)
            voice audio.hiro_vsh9_line3d3
            hi "Heh…"

            voice audio.hiro_vsh9_line3d4
            hi "F-Feels good…"

            show cg hiro3v2_6e with Dissolve(0.25)
            voice audio.hiro_vsh9_line3c3
            hi "Whew… Look at what you did, Keitaro…"

            voice audio.keitaro_vsh9_line2d3
            k "T-The soap was in the way, and I wanted to see all of you…"

            show cg hiro3v2_6f with Dissolve(0.25)
            voice audio.hiro_vsh9_line3c4
            hi "Hehe, you really wanna give me a bath that badly?"

            voice audio.hiro_vsh9_line3c5
            hi "Someone’s really naughty today~"

            voice audio.keitaro_vsh9_line2d4
            k "I can’t help it… "

            voice audio.hiro_vsh9_line3c6
            hi "Now come here, and take care of this~ It’s been a while since we last-"

            play sound doorclose
            voice audio.hiro_vsh9_line4d
            hi "Eh? Did you hear that, Keitaro?"

            voice audio.taiga_vsh9_line1
            t "Hiro??"

            scene bg_bathroom_night_lightson with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu

            show hiro_naked_blush1_hard at left3
            show hiro surprised1 at left3
            show keitaro2_naked_hard_blush1 at right3
            show keitaro2 confused1 at right3
            hi "{i}(Oh crap! That must be Taiga! I totally forgot I was meeting him at the mess hall! He must be looking for me now!){/i}"

            show hiro annoyed1 at left3
            hi "{i}(Why am I so unlucky… Just when Keitaro’s in the mood to play with me again…){/i}"

            show keitaro2 confused2 at right3
            k "That sounds like… "

            hide hiro_naked_blush1_hard
            hide hiro surprised1
            show hiro2_naked_blush1_hard at left3
            show hiro2 laugh2 at left3
            voice audio.hiro_v_surprised1a
            hi "Oh, Keitaro! That’s gotta be Wolfboy! I forgot he had something he wanted to give me! Hahaha!"
            hi "Sorry, Keitaro, but I better not keep him waiting!"

            show keitaro2 talking1 at right3
            voice audio.keitaro_v_sure1
            k "S-Sure, Hiro! Please go ahead! You’re already washed up, anyway!"

            show hiro2 smile1 at left3
            voice audio.hiro_v_alright2
            hi "Alright, Keitaro! I’ll go get dressed!"

            hide hiro2_naked_blush1_hard
            hide hiro2 smile1
            with dissolve

            show keitaro2_naked_hard_blush1 at center
            show keitaro2 confused1 at center
            with move

            voice audio.keitaro_v_thinking5b
            k "Huh...? That was weird..."
            k " Oh well, Hiro and Yoichi are always unpredictable anyways."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    play sound clotheschanging
    scene cg black with fade
    jump day23_afterfanservice_hiro

label day23_afterfanservice_hiro:
    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu

    show taiga2_sleep at p5_1
    show taiga2 compassion1 at p5_1
    show hiro2_sleep at p5_5
    show hiro2 normal2 at p5_5
    voice audio.taiga2_v_surprised2b
    t "Ah! There you are, Hiro! I thought you ditched me! I was waiting at the mess hall for almost an hour…"

    show taiga2_sleep at left2
    show taiga2 shy1 at left2
    show hiro2_sleep at right2
    show hiro2 annoyed1 at right2
    with move

    voice audio.hiro_v_shush2a
    hi "Shh, Taiga! Keitaro’s still in the bathroom…! You’re gonna blow our cover!"

    voice audio.taiga2_v_surprised1c
    t "O-Oh…! Right!"

    show hiro2 talking1 at right2
    voice audio.hiro_v_rush3
    hi "Come on. Let’s go to the mess hall like we planned."

    show taiga2 awkward1 at left2
    voice audio.taiga2_v_agree1b
    t "S-Sure, Hiro."

    show hiro2_sleep at p5_5
    show hiro2 talking2 at p5_5
    with move

    voice audio.hiro_v_keitaro4
    hi "Keitaro! I’m gonna head to the mess hall and get a snack, okay? You go ahead and sleep when you finish up!"

    voice audio.keitaro_v_agree5a
    k "Alright, Hiro!"

    show hiro2_sleep at right2
    show hiro2 talking1 at right2
    with move

    voice audio.hiro_v_rush3
    hi "Okay, that should work. Let’s go."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_night with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show taiga2_sleep at left2
    show taiga2 awkward1 at left2
    show hiro_sleep at right2
    show hiro normal2 at right2
    voice audio.taiga2_v_thinking1e
    t "S-So, do you and Keitaro always take baths together...?"

    show hiro annoyed1 at right2
    voice audio.hiro_v_hey1
    hi "Hey! We were sticky and gross from working in the kitchen all day, so we needed to clean each other up!"
    hi "But that's not important right now. First, I wanna ask: How did you want to fix this journal?"

    show hiro angry1 at right2
    voice audio.hiro_v_hmph1
    hi "And remember! No sneaky tricks or I’ll have to kick your butt!"

    show taiga2 talking1 at left2
    voice audio.taiga2_v_thinking2a
    t "R-Right! So I was thinking-"

    show taiga2_sleep at p5_1
    show taiga2 shy1 at p5_1
    show hiro_sleep at p5_2
    show hiro surprised1 at p5_2
    with move

    show natsumi_sleep at p5_3
    show natsumi confused3 at p5_3
    show hunter_sleep at p5_4
    show hunter worry1 at p5_4
    show yoichi_sleep at p5_5
    show yoichi angry1 at p5_5
    with dissolve

    voice audio.natsumi_v_hiro3
    n "H-Hiro?"

    voice audio.hiro_v_surprised2a
    hi "G-Guys! What are you doing here?!"

    show hunter talking2 at p5_4
    voice audio.hunter_v_suspicious3
    hu "We saw you running towards the mess hall… We thought it was something serious, so we followed you here…"
    hu "Why are you here with Taiga?"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_question1a
    yi "Is he blackmailing you or something?!"

    show hiro talking1 at p5_2
    voice audio.hiro_v_disagree1
    hi "N-No, it’s nothing like that…"

    hide natsumi_sleep
    hide natsumi confused3
    show natsumi2_sleep at p5_3
    show natsumi2 thinking1 at p5_3
    voice audio.natsumi_v_thinking3a
    n "Then why are you with him…? It’s very unusual to see you two together and not arguing…"

    show taiga2 annoyed1 at p5_1
    voice audio.taiga2_v_annoyed1a
    t "We should’ve gone somewhere more private, Hiro!"

    show natsumi2 confused1 at p5_3
    voice audio.natsumi_v_confused1a
    n "What is he talking about, Hiro? This is all sounding very suspicious…"

    voice audio.hiro_v_compassion2
    hi "I-It’s nothing bad, I promise! Taiga isn’t here to cause any trouble!"

    hide hiro_sleep
    hide hiro talking1
    show hiro2_sleep at p5_2
    show hiro2 confused1 at p5_2
    voice audio.hiro_v_thinking1
    hi "He’s actually here to ask for help…"

    show yoichi annoyed4 at p5_5
    voice audio.yoichi_v_insult6a2
    yi "Help?! I can’t believe this is coming from you, Torch-head!"
    yi "He’s the one who’s been messing with us all this time! Or did you forget?!"

    hide hiro2_sleep
    hide hiro2 confused1
    show hiro_sleep at p5_2
    show hiro angry1 at p5_2
    voice audio.hiro_v_ugh2
    hi "Just give me a second to explain, Wolfboy!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_unsure4
    yi "Don’t you remember what he did JUST yesterday?!"

    show taiga2 talking1 at p5_1
    voice audio.taiga2_v_wait1a
    t "T-That’s why I’m here! I wanted to apologize!"
    t "All this time I’ve caused nothing but trouble for you guys…"

    show taiga2 worry1 at p5_1
    voice audio.taiga2_v_conjunction1a
    t "And… well… I’ve been doing a lot of thinking…"
    t "I want to make up for my mistakes! To you guys and to Keitaro!"

    show yoichi angry3 at p5_5
    voice audio.yoichi_v_insult7a1
    yi "You seriously think we’re buying that shit?! "

    show hunter talking3 at p5_4
    voice audio.hunter_v_agree1a
    hu "…It is pretty hard to believe, considering all the things Taiga has done in the past…"

    hide natsumi2_sleep
    hide natsumi2 confused1
    show natsumi_sleep at p5_3
    show natsumi talking3 at p5_3
    voice audio.natsumi_v_agree3a
    n "That is true… You made Keitaro cry yesterday, you know..."

    show hiro talking2 at p5_2
    voice audio.hiro_v_conjunction2c
    hi "Look, I know it’s hard to believe. I’m not sure If I should trust him either."
    hi "But I’m doing this for Keitaro! You guys all saw how disappointed he was yesterday."

    show hiro talking2 at p5_2
    voice audio.hiro_v_unsure3
    hi "We can see if Taiga really wants to make up for all of his mistakes. And if he tries anything sneaky again, well… at least all of us are here!"

    show natsumi thinking1 at p5_3
    voice audio.natsumi_v_doubt3
    n "Alright… I guess it’s worth a try…"

    show hunter talking3 at p5_4
    voice audio.hunter_v_unsure1
    hu "Maybe it wouldn’t hurt to listen to what he has to say, after all."

    hide yoichi_sleep
    hide yoichi angry3
    show yoichi2_sleep at p5_5
    show yoichi2 angry2 at p5_5
    yi "..."

    hide hiro_sleep
    hide hiro talking2
    show hiro2_sleep at p5_2
    show hiro2 confused1 at p5_2
    voice audio.hiro_v_yoichi3
    hi "What do you say, Yoichi…?"

    show yoichi2 angry3 at p5_5
    voice audio.yoichi_v_agree8g1
    yi "Tch. Fine! But I’ll be watching even closer than Torch-head! So no funny business!"

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_thinking3a
    n "What do you need help with anyways, Taiga?"

    show taiga2 talking2 at p5_1
    voice audio.taiga2_v_conjunction3c
    t "Well, I wanted to try and fix Keitaro’s journal, to make it up to him…"

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_apology3
    yi "Hmph. We wouldn’t have to fix it if you didn’t burn it in the first place!"

    show taiga2 sad1 at p5_1
    t "..."

    show natsumi angry2 at p5_3
    voice audio.natsumi_v_yoichi1
    n "Yoichi. Let Taiga finish first."

    hide hunter_sleep
    hide hunter talking3
    show hunter2_sleep at p5_4
    show hunter2 talking2 at p5_4
    voice audio.hunter_v_scheming1
    hu "How did you plan to fix it, Taiga?"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show taiga2 talking3 at p5_1
    voice audio.taiga2_v_conjunction3b
    t "Well…"

    show cg_fade at truecenter
    show fx_taigajournal at fx_pos with Dissolve(0.25)
    voice audio.taiga2_v_thinking1c
    t "This is my journal, and… I haven’t really put much into it yet, but…"
    t "I’ve started rewriting some of the moments I remember Keitaro had in the past…"
    t "I wanted to try and rewrite all of the memories he had here, from the moment he joined the camp."

    voice audio.taiga2_v_conjunction4c
    t "Besides, I could still read some of the journal's pages... so I was able get a little bit of info out of them."

    voice audio.taiga_v_sigh1
    t "I know there are lots of pages that are gone, though. That’s where I need your help… You guys were with Keitaro for most of the camp, so I know you remember all the experiences he’s had…"

    hide cg_fade
    hide fx_taigajournal
    with dissolve

    hide hunter2_sleep
    hide hunter2 talking2
    show hunter_sleep at p5_4
    show hunter talking3 at p5_4
    voice audio.hunter_v_agree4c1
    hu "That sounds like a good idea. I remember when Keitaro first approached me…"
    hu "I didn’t really want to make friends until then. He was really warm and welcoming!"

    show natsumi laugh2 at p5_3
    voice audio.natsumi_v_laugh2
    n "Haha, I first met Keitaro with Hiro! We went on a tour around the campgrounds."
    n "Though I guess we didn’t get close until after that…"

    show yoichi2 confused1 at p5_5
    voice audio.yoichi_v_rush4c
    yi "Even if we could rewrite everything, what’s the point? The photos are all burnt up and that’s what he liked the most!"

    show natsumi sad2 at p5_3
    voice audio.natsumi_v_agree8d
    n "That is true… most of the photos are really too damaged to be used again…"

    show hunter surprised1 at p5_4
    voice audio.hunter_v_idea1b1
    hu "Oh! I have an idea! I could doodle some miniature versions of ourselves to replace them!"

    hide hiro2_sleep
    hide hiro2 confused1
    show hiro_sleep at p5_2
    show hiro talking2 at p5_2
    voice audio.hiro_v_impressed1
    hi "That’s perfect, Hunter! And as for you, Wolfboy! Don’t be such a downer! Keitaro will love it just because we all made it as a team!"

    hide natsumi_sleep
    hide natsumi sad2
    show natsumi2_sleep at p5_3
    show natsumi2 thinking2 at p5_3
    voice audio.natsumi_v_thinking3a
    n "Hmmm… Taiga, there are lots of entries already written in here…"

    hide natsumi2_sleep
    hide natsumi2 thinking2
    show natsumi_sleep at p5_3
    show natsumi talking4 at p5_3
    n "There are even parts that I’m sure you weren’t around for!"
    n "How did you know about us telling scary stories?!"

    hide hiro_sleep
    hide hiro talking2
    show hiro2_sleep at p5_2
    show hiro2 confused3 at p5_2
    voice audio.hiro_v_question4
    hi "Huh? That’s in there?!"

    show natsumi awkward4 at p5_3
    voice audio.natsumi_v_yeah1
    n "It’s all written down – even when Sir Goro showed up!"

    show hunter talking2 at p5_4
    voice audio.hunter_v_wait3
    hu "Our conversation during the sunset in the fields is here too…."

    hide yoichi2_sleep
    hide yoichi2 confused1
    show yoichi_sleep at p5_5
    show yoichi confused3 at p5_5
    voice audio.yoichi_v_question1c2
    yi "What?! How the hell did that happen?!"
    yi "There’s no way you would have known about these! Explain yourself!"

    show taiga2 thinking1 at p5_1
    voice audio.taiga_v_i2
    t "I… ummm…."

    show yoichi angry4 at p5_5
    voice audio.yoichi_v_hey2
    yi "You better not be hiding something from us, or I’ll punch you!"

    show taiga2 shy4 at p5_1
    voice audio.taiga2_v_conjunction3b
    t "W-Well…"

    show yoichi annoyed5 at p5_5
    voice audio.yoichi_v_rush4f2
    yi "Spit it out already!"

    show taiga2 shy1 at p5_1
    voice audio.taiga_v_i1
    t "I…"
    t "I was secretly reading Keitaro’s journal… whenever you guys left your cabin…"

    show yoichi angry6 at p5_5
    voice audio.yoichi_v_question1b2
    yi "What?! You’re a freaking stalker!!"

    show natsumi angry2 at p5_3
    voice audio.natsumi_v_annoyed3c
    n "That wasn’t very nice, Taiga. That journal wasn’t yours!"

    hide taiga2_sleep
    hide taiga2 shy1
    show taiga3_sleep at p5_1
    show taiga shy4 at p5_1
    voice audio.taiga2_v_swear1a
    t "I know, I know… It was wrong, but that was the old me! I swear!"
    t "I’m trying to make up for acting like that…"

    show hunter talking3 at p5_4
    voice audio.hunter_v_conjunction4d2
    hu "Well, at least you’re owning your mistakes. I don’t think you’d be acting like this if it was all a lie."
    hu "The longer we talk, the more I’m convinced you’re telling the truth."

    hide yoichi_sleep
    hide yoichi angry6
    show yoichi2_sleep at p5_5
    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_whatever3
    yi "Even still, that’s creepy as hell! Do you have some sort of sick crush on Keitaro or something?!"

    show taiga panic3 at p5_1
    show taiga_sweat1 at p5_1
    voice audio.taiga_v_denial4a
    voice audio.taiga2_v_denial1b
    t "W-Wha– N-No! Nothing like that!"

    show taiga worry3 at p5_1
    voice audio.taiga2_v_conjunction4b
    t "A-And besides, it’ll help us fix the journal, right?"

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_apology2
    yi "It still wouldn’t have to be fixed if it wasn’t for you!"

    hide taiga3_sleep
    hide taiga_sweat1
    hide taiga worry3
    show taiga2_sleep at p5_1
    show taiga2 sad1 at p5_1
    t "..."

    hide hiro2_sleep
    hide hiro2 confused3
    show hiro_sleep at p5_2
    show hiro angry3 at p5_2
    voice audio.hiro_v_unimpressed2
    hi "Come on, guys! Cut it out! We aren’t getting anywhere just yelling at Taiga."

    show hiro talking1 at p5_2
    voice audio.hiro_v_thinking3a
    hi "We have to try and move forward if we wanna work together. "
    hi "Besides, even though Taiga wrote most of the stuff, there are still a lot of details missing."

    voice audio.hiro_v_conjunction2a
    hi "Let’s just focus on fixing it, alright?"

    show natsumi talking3 at p5_3
    voice audio.natsumi_v_agree3a
    n "Hiro’s right! I guess we can each start with our individual experiences with Keitaro."

    show hunter talking1 at p5_4
    voice audio.hunter_v_wait3
    hu "I’ll go and get my art supplies too."

    show hiro talking2 at p5_2
    voice audio.hiro_v_celebrate2
    hi "That’s the spirit! Now let’s see, on our first day at camp…"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day23hiro_afterjournal"
    $ journal_day = 6
    jump journal_start

    label day23hiro_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day24_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
