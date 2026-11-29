label day22_hunter:
    $ day = timeline_day22
    $ day_num = "Day 22"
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
    k "{i}(As much as I wanted to take my mind off my journal… I just couldn’t stop thinking about it…){/i}"
    k "{i}(All the pictures I took were in there too…){/i}"
    k "{i}(And just when Scoutmaster Yoshi was expecting to see it, this happened…){/i}"
    k "{i}(He must’ve been waiting for me to show it to him yesterday…){/i}"
    k "{i}(But I couldn't tell him about what happened to my journal.... Taiga would be expelled for sure if I did...){/i}"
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
    voice audio.keitaro_v_agree4a
    k "Yeah, I guess I woke up earlier than usual today."

    show hunter_sleep at right
    show hunter smile1 at right
    with dissolve

    voice audio.hunter_v_keitaro1a
    hu "Good morning, Keitaro. How are you feeling?"

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_aah2
    k "Ah, I think I’m okay…"
    k "Maybe we should just go and continue with our activity for the day. We still have the poster to make, right?"

    hide hunter_sleep
    hide hunter smile1
    show hunter2_sleep at right
    show hunter2 talking2 at right
    voice audio.hunter_v_agree4d1
    hu "Yeah… But… are you sure you’re up for it, Keitaro…? You know you can take the day off if you’d like…"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_compassion10
    k "No, I’m alright, really! I think it’d be better for me to find something to work on, anyway."

    hide hunter2_sleep
    hide hunter2 talking2
    show hunter_sleep at right
    show hunter talking1 at right
    voice audio.hunter_v_agree2b
    hu "Okay, I guess you’re right."

    show keitaro talking1 at center
    voice audio.keitaro_v_rush3b
    k "Come on. Let’s go get ready and see Scoutmaster Yuri!"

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

    scene bg_office_day with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show keitaro_camp at left2
    show keitaro normal2 at left2
    show hunter_camp at right2
    show hunter talking2 at right2
    voice audio.hunter_v_yuri4
    hu "Ms. Yuri? We’re ready for the activity…!"

    show keitaro_camp at center
    show keitaro normal2 at center
    show hunter_camp at right
    show hunter normal1 at right
    with move

    show goro_camp at left
    show goro talking2 at left
    with dissolve

    voice audio.goro_v_greeting5
    g "Oh, good morning, scouts – need anything here?"

    show hunter talking1 at right
    voice audio.hunter_v_goro1e2
    hu "A-Ah! Good morning, sir…!"

    show hunter talking2 at right
    hu "Sorry for barging in on such short notice. We were just looking for Ms. Yuri, so she could help us get started on the advertisement posters."

    show goro confused2 at left
    voice audio.goro_v_surprised3
    g "Oh, she just went to fetch some printing paper from the storage shed. She’ll be here shortly. "

    show hunter smile1 at right
    voice audio.hunter_v_yessir1c
    hu "Understood, sir. Maybe I can sketch some ideas while we wait. "
    hu "You can help me brainstorm, Keitaro!"

    show keitaro talking2 at center
    voice audio.keitaro_v_sure2
    k "Ah, alright, Hunter! Sure!"

    show goro confused1 at left
    voice audio.goro_v_thinking2a
    g "Ah, so you two will be the ones designing the poster then? "

    show hunter talking1 at right
    voice audio.hunter_v_yessir1a
    hu "Yes, sir!"

    show goro talking3 at left
    voice audio.goro_v_amazed2a
    g "That’s great to hear! I know you two will be very helpful."

    voice audio.goro_v_hunter1f
    g "Based on what I’ve seen you do, you’re quite the artist, Mr. Springfield. "
    g "And I see Mr. Nagame is assisting you with this activity. It’s nice to see you putting your photography talents to more… productive use today."

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at center
    show keitaro2 compassion1 at center
    voice audio.keitaro_v_gratitude3a
    k "A-Ah, thank you, Sir Goro."

    show goro talking2 at left
    voice audio.goro_v_conjunction4a
    g "I’m sure both you and Mr. Springfield will complement each other nicely in this activity."

    show goro talking3 at left
    voice audio.goro_v_keitaro6f
    g "Oh, speaking of your camera, that does remind me – I heard my daughter gave you a welcoming gift when you first joined the camp…"

    show keitaro2 worry1 at center
    voice audio.keitaro_v_yessir1c
    k "Y-Yes, sir… That would be my journal…"

    show hunter worry2 at right
    hu "...!"

    show goro confused1 at left
    voice audio.goro_v_thinking2a
    g "Have you been keeping up with your entries recently?"

    show keitaro2 shy1 at center
    voice audio.keitaro_v_well2
    k "W-Well… about that…"

    show hunter worry2 at right
    hu "{i}(Oh, no… just when I thought I’d be able to distract Keitaro from his journal…){/i}"
    hu "{i}(I should say something to avoid the topic!){/i}"

    show hunter surprised1 at right
    voice audio.hunter_v_surprised1
    hu "Oh! Sir, have you seen some of the brochure designs I drew? I have them right here!"

    show goro confused2 at left
    voice audio.goro_v_impressed2a
    g "Hmm… Impressive."
    g "I can see just how much thought you’ve put in to create this layout… "

    show hunter smile1 at right
    show hunter_sweat1 at right
    voice audio.hunter_v_gratitude2
    hu "T-Thank you, sir! "

    show goro_camp at p4_1
    show goro normal1 at p4_1
    show keitaro2_camp at p4_3
    show keitaro2 normal2 at p4_3
    show hunter_camp at p4_4
    show hunter smile1 at p4_4
    hide hunter_sweat1
    with move

    show yuri_camp at p4_2
    show yuri surprised1 at p4_2
    with dissolve

    voice audio.yuri_v_surprised1a
    yu "Oh, you’re both already here~ You guys seem to be pretty lively this morning."

    show hunter talking1 at p4_4
    voice audio.hunter_v_yuri5
    hu "Ms. Yuri!! Let’s get started on making our poster now, shall we? I’m so excited to design it! Come on! Let’s go and get on it now!"

    show yuri talking1 at p4_2
    voice audio.yuri_v_confident4b
    yu "O-Oh, haha. Don’t worry. We’ll get to it right away. "
    yu "Looks like somebody’s ready to seize the day~"

    show goro talking3 at p4_1
    voice audio.goro_v_agree3a
    g "Alright, since this department seems all ready for the day’s activity, I’ll take my leave for now. I have yet to check on the progress of the other groups."

    voice audio.goro_v_goodbye1a
    g "If you’ll excuse me…"

    show yuri grin2 at p4_2
    voice audio.yuri_v_goodbye1
    yu "Okay, Dad~ See you soon!"

    hide goro_camp
    hide goro talking3
    with dissolve

    show yuri_camp at left
    show yuri grin2 at left
    show keitaro2_camp at center
    show keitaro2 normal2 at center
    show hunter_camp at right
    show hunter sigh1 at right
    with move

    hu "{i}(Whew, that was a close one, Ms. Yuri. You’re a lifesaver…){/i}"

    show yuri talking2 at left

    yu "You seem quite jumpy today, Hunter. Is something the matter?"

    show hunter surprised3 at right
    voice audio.hunter_v_surprised2
    hu "It’s nothing, Ms. Yuri! We’re just excited to get started. Isn’t that right, Keitaro?"

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at center
    show keitaro awkward1 at center
    voice audio.keitaro_v_agree4b
    k "R-Right…"

    show yuri relief4 at left
    voice audio.yuri_v_scheming3
    yu "O… kay?"

    show yuri talking1 at left
    voice audio.yuri_v_conjunction2
    yu "Anyway, I was just in the shed to get some paper. But it seems like we’ve completely run out just from printing the brochures yesterday."
    yu "I was thinking of going into town to restock for the posters! Mr. Fitzpatrick has agreed to accompany me to go find the right paper."

    show yuri thinking1 at left
    voice audio.yuri_v_thinking1
    yu "While we’re out, we thought you could maybe start work on our campaign poster? "

    show hunter smile1 at right
    voice audio.hunter_v_agree2a
    hu "Sure thing, Ms. Yuri! Keitaro and I can sketch a few drafts just like we did for the brochures yesterday!"

    show yuri talking1 at left
    voice audio.yuri_v_hunter5a
    yu "These are the criteria we have for the poster! Hunter, I’m trusting your judgment on this, alright?"
    yu "Sorry we have to leave so sudden, boys. But I promise we’ll be back as soon as I can!"

    show hunter talking4 at right
    voice audio.hunter_v_compassion1b
    hu "It’s okay, Ms. Yuri! When you guys get back, I’ll be sure to have a lot of drafts for you to choose from!"

    show yuri grin1 at left
    voice audio.yuri_v_encourage2
    yu "Awesome! I know inspiration is a hard thing to achieve, especially for something as important as our official poster, so feel free to work anywhere in the camp!"

    show hunter smile1 at right
    voice audio.hunter_v_agree2b
    hu "Yes, Ms. Yuri! We’ll get to work on it right away!"

    show yuri talking1 at left
    voice audio.yuri_v_agree3b1
    yu "Alright, best of luck! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_pier_day with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_camp at left2
    show keitaro2 normal2 at left2
    show hunter_camp at right2
    show hunter relief2 at right2
    voice audio.hunter_v_relief4b
    hu "*breathes in* Ahhh…"
    hu "It’s really a nice day today out here, isn’t it, Keitaro? "

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_agree2
    k "Yeah, it sure is…"

    show hunter shy2 at right2
    hu "{i}(Keitaro is still looking a little down… I should try and involve him in this as much as I can!){/i}"

    show hunter smile2 at right2
    voice audio.hunter_v_keitaro2
    hu "Why don’t we get started, Keitaro?"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_sure2
    k "O-Oh, sure, Hunter. What are we doing first?"

    show hunter talking2 at right2
    voice audio.hunter_v_well1
    hu "Well, first we need to decide on a design… I’ll draw us a bunch of sketches and we can decide which ones we like best!"

    show hunter surprised1 at right2
    voice audio.hunter_v_idea1a3
    hu "Oh, I just had an idea, Keitaro! Why don’t you try and draw with me this time?"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised7
    k "E-Eh? Really…? But Hunter, I’m really not that skilled in drawing yet."

    show hunter thinking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Well, I did promise I’d teach you how to draw. Now might be the perfect time to do just that! "
    hu "That is… if you want me to."

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at left2
    show keitaro compassion3 at left2
    voice audio.keitaro_v_oh4
    k "O-Oh, that’d be great, Hunter! How do we start?"

    show hunter talking1 at right2
    voice audio.hunter_v_thinking1
    hu "Based on the criteria Ms. Yuri gave me…. the theme we’re going for is “Nature and Camping with Friends.” "
    hu "We just need a design that really captures that kind of feeling. "

    show hunter talking2 at right2
    voice audio.hunter_v_soo1d
    hu "When you think of camping and nature, what’s the first thing that pops into your head?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "When you think of camping and nature, what’s the first thing that pops into your head?{fast}"
        "A bear attack!":
            $ working = True
            $ score_hunter -= 1
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh! A bear attack, Hunter!"

            hide hunter_camp
            hide hunter talking2
            show hunter2_camp at right2
            show hunter2 sad3 at right2
            voice audio.hunter_v_err1b
            hu "Ah, that’s kinda scary…"

            hide hunter2_camp
            hide hunter2 sad3
            show hunter_camp at right2
            show hunter talking2 at right2
            voice audio.hunter_v_conjunction4b1
            hu "Although I’m not sure if it’s a great representation of the theme."

            show hunter shy1 at right2
            voice audio.hunter_v_thinking2
            hu "Hmm… How about something like a campfire, Keitaro? And it could have a starry night sky just like what we saw back then!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_oh3
            k "Oh, that’s a much better idea, Hunter!"
        "The forest.":
            $ working = True
            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmmm… the forest!"

            show hunter surprised3 at right2
            voice audio.hunter_v_surprised2
            hu "Oh, that makes sense."

            show hunter talking2 at right2
            voice audio.hunter_v_conjunction4b1
            hu "Although I’m not sure if it’s a great representation of the theme."

            show hunter shy1 at right2
            voice audio.hunter_v_thinking2
            hu "Hmm… How about something like a campfire, Keitaro? And it could have a starry night sky just like what we saw back then!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_oh3
            k "Oh, that’s a much better idea, Hunter!"
        "A campfire song!":
            $ working = True
            $ score_hunter += 1
            show keitaro talking2 at left2
            voice audio.keitaro_v_idea1
            k "How about a campfire song? It’s got camping, nature, and friends!"

            show hunter amazed1 at right2
            voice audio.hunter_v_compliment2a3
            hu "That’s great, Keitaro! Now, what elements do you want to see in the poster with that kind of theme?"

            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm… I guess I’d have to say a campfire, first of all, haha! "
            k "Next are friends getting cozy and warm together…. And maybe someone playing a guitar!"
        "Stargazing!":
            $ working = True
            $ score_hunter += 2
            show keitaro surprised1 at left2
            voice audio.keitaro_v_idea1
            k "How about stargazing? It’s camping, nature, and friends!"

            show hunter amazed1 at right2
            voice audio.hunter_v_compliment2a
            hu "That’s great, Keitaro! It reminds me of that night I spent in the fields with you!"
            hu "Now, what elements do you want to see in the poster with that kind of theme?"

            show keitaro confused1 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm… I guess I’d have to say an open field and the night sky filled with stars! Just like what we saw back then!"

    show hunter talking4 at right2
    voice audio.hunter_v_laugh1
    hu "Great! We’ve already got an image in mind. What else do you want to add, Keitaro?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_idea1
    k "Oh, I know! Log seats! That way, everyone can gather round and enjoy things together!"

    show hunter smile1 at right2
    voice audio.hunter_v_agree3e2
    hu "There we go! You just thought of a scene! Now, we just have to draw it in the sketchbook!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_aah2
    k "A-Ahh… Are you sure it’s okay for me to do this, Hunter? "

    show hunter talking1 at right2
    voice audio.hunter_v_compassion1b
    hu "It’s alright, Keitaro. You don’t have to do anything fancy!"

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at left2
    show keitaro shy1 at left2
    voice audio.keitaro_v_confident1
    k "Alright… I’ll try…!"

    play sound scribble
    show keitaro confused1 at left2
    k "..."

    play sound scribble
    show keitaro normal1 at left2
    k "......"

    play sound scribble
    show keitaro grin2 at left2
    k "........."

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "T-There! I’m not sure if it’s good enough…"

    show hunter laugh1 at right2
    voice audio.hunter_v_agree3c3
    hu "Alright, let’s see it!"

    show cg_fade at truecenter
    show fx_hunter7 at fx_pos with Dissolve(0.25)

    voice audio.hunter_v_amazed2
    hu "Wow, Keitaro! This is really good!"

    voice audio.keitaro_v_doubt2
    k "R-Really, Hunter?"

    voice audio.hunter_v_agree5b
    hu "Yes! Why haven’t you ever told me you could draw too?"

    voice audio.keitaro_v_well1
    k "W-Well, I know I can’t draw anything as good as you can."
    k "And I only really sketch during school activities. Usually, I just try to draw the photos I take with my camera."

    voice audio.hunter_v_laugh1
    hu "That’s really great, Keitaro! You have a really good eye for concepts and composition!"

    voice audio.keitaro_v_relief4
    k "Phew! I’m glad that you think this works!"

    voice audio.hunter_v_agree1c
    hu "Of course! It fits the theme well. Would you like to sketch another one?"

    hide cg_fade
    hide fx_hunter7
    with dissolve

    show keitaro talking2 at left2
    voice audio.keitaro_v_sure1
    k "S-Sure! But I can’t do all of them, haha! "

    show hunter smile1 at right2
    voice audio.hunter_v_compassion1b
    hu "Don’t worry, Keitaro. This is our project, and now, you’re playing an even bigger part in it."
    hu "Besides, it’s really fun to see you draw~!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_agree5a
    k "Hehe, alright! Why don’t we try an idea from you next, Hunter? I’m sure you’ve already got a concept for the poster too!"

    show hunter excited1 at right2
    voice audio.hunter_v_agree2b
    hu "Of course! Let’s draw that together!"

    scene cg black with fade
    k "{i}Hunter and I continued to draft up some ideas for the poster all morning, taking turns designing each one.{/i}"
    k "{i}He even showed me some really cool techniques I never heard of! It was really fun!{/i}"
    k "{i}I knew Hunter was trying his hardest to keep my mind of my journal… And I’m really thankful for that.{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop
    play bgsound birds loop

    show keitaro_camp at left2
    show keitaro relief4 at left2
    show hunter_camp at right2
    show hunter smile2 at right2
    voice audio.keitaro_v_relief4
    k "And… done! Whew, that was a lot of work!"

    show hunter laugh1 at right2
    voice audio.hunter_v_agree4c1
    hu "Hehe, yeah. I’m amazed we were able to finish all the sketches!"
    hu "You really helped getting everything drafted out, Keitaro."

    show hunter smile2 at right2
    voice audio.hunter_v_laugh2
    hu "I’m sure Ms. Yuri’s gonna have a hard time picking which one she likes out of all these sketches. They all look so great!"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_aww1
    k "Aww, thanks, Hunter~ You’ve been such a good teacher! I learned all kinds of things about art from you, and we’ve only been here a couple of hours!"

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "There’s a lot more I can teach you too…! But I guess we can just save it for another time!"

    play sound stomachgrowl
    show keitaro surprised1 at left2
    k "...!"

    show hunter laugh2 at right2
    voice audio.hunter_v_laugh1
    hu "A-And… probably get something to eat. Haha!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_apology2
    k "Ah, sorry. I guess all that drawing really made me hungry."

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_rush1
    k "Since Ms. Yuri isn’t here yet, want to grab something from the mess hall? "

    show hunter talking2 at right2
    voice audio.hunter_v_agree2b
    hu "Sure thing! Let me just put all these sketches in our cabin, and I can catch up with you."

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree5a
    k "Alright, Hunter! I’ll grab you some food so you don’t have to fall in line."

    show hunter smile1 at right2
    voice audio.hunter_v_gratitude2
    hu "Aww, that’s really sweet! Thank you, Keitaro!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_goodbye1
    k "See you at the mess hall!"

    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show hunter_camp at center
    show hunter talking1 at center
    with move

    voice audio.hunter_v_agree2c
    hu "Okay, I better head to the cabin."

    play sound grassrustle
    show hunter confused3 at center
    voice audio.hunter_v_confused1
    hu "Huh? Is someone there…?"

    hide hunter_camp
    hide hunter confused3
    show hunter2_camp at center
    show hunter2 thinking2 at center
    hu "..."

    show hunter2 thinking1 at center
    voice audio.hunter_v_thinking1
    hu "I swear, I heard something in that bush…"

    show hunter2_camp at left2
    show hunter2 thinking1 at left2
    with move

    voice audio.hunter_v_greeting1
    hu "H-Hello…?"

    show taiga3_camp at left
    show taiga surprised1 at left
    show hunter2_camp at right
    show hunter2 thinking1 at right
    with vpunch

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at right
    show hunter surprised2 at right
    voice audio.hunter_v_surprised3c2
    hu "Wah!!"

    show hunter surprised1 at right
    voice audio.hunter_v_taiga4f2
    hu "T-Taiga?! What are you doing sneaking around our cabin?!"

    show taiga surprised3 at left
    voice audio.taiga_v_hunter7
    t "Shh!! Keep it down!"

    show hunter confused3 at right
    voice audio.hunter_v_question3d
    hu "W-What are you doing?!"

    show taiga surprised3 at left
    voice audio.taiga2_v_wait1a
    t "Hold on. I can explain! I was actually looking for you! "

    hide hunter_camp
    hide hunter confused3
    show hunter2_camp at right
    show hunter2 confused2 at right
    voice audio.hunter_v_confused3
    hu "H-Huh? What for?"

    hide taiga3_camp
    hide taiga surprised3
    show taiga2_camp at left
    show taiga2 worry1 at left
    voice audio.taiga2_v_here1a
    t "For this. "

    show cg_fade at truecenter
    show fx_burntjournal at fx_pos with Dissolve(0.25)

    voice audio.hunter_v_surprised1
    hu "T-That’s Keitaro’s journal! Why is it with you now?!"

    voice audio.hunter_v_sigh5a1
    hu "After yesterday, don’t you think you’ve done enough with it already?! "

    voice audio.hunter_v_angry2
    hu "Give me that!"

    hide cg_fade
    hide fx_burntjournal
    with dissolve

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at left
    show taiga panic3 at left
    voice audio.taiga2_v_denial1a
    t "N-No! W-Wait! That’s not why I’m here!"

    voice audio.taiga_v_i3
    t "I-I… "

    hide taiga3_camp
    hide taiga panic3
    show taiga2_camp at left
    show taiga2 sad1 at left
    t "I want to fix it…!"

    show hunter2 confused3 at right
    voice audio.hunter_v_confused1
    hu "Huh…?"

    show taiga2 sad3 at left
    voice audio.taiga2_v_conjunction3a
    t "I-I know you have no reason to believe me, but… I just want you to hear me out…"
    t "I’m trying to rewrite Keitaro’s journal from scratch…"

    show taiga2 worry1 at left
    voice audio.taiga2_v_unsure1a
    t "But… I’m not sure about everything that was in it…"
    t "You’re the one closest to him, right? I-I actually wanted to ask for your help…"

    show taiga2 sad6 at left
    voice audio.taiga2_v_conjunction4a
    t "What I did was wrong… You must hate me for everything I’ve done…"
    t "And I know I wasn’t exactly nice to you either… After all, I know I said some awful things before that made you crumple that drawing you worked so hard on… "

    show taiga2 sad2 at left
    voice audio.taiga2_v_apology1c
    t "I’m sorry… I know it probably doesn’t mean much, but I really do feel awful about all of that…"

    show hunter2 angry1 at right
    voice audio.hunter_v_taiga4b
    hu "W-What’s going on with you, Taiga…? Is this some kind of trick…?"

    show taiga2 worry1 at left
    voice audio.taiga2_v_swear1a
    t "N-No, not at all! I promise!! I’m trying really hard to fix the journal… I want to make it up to Keitaro…"
    t "But… I really need your help…"

    hide hunter2_camp
    hide hunter2 angry1
    show hunter_camp at right
    show hunter angry1 at right
    voice audio.hunter_v_confused3
    hu "After all that you’ve done, you think that I’ll just believe you like that?! You don’t know how sad and upset Keitaro was because of what you did!"

    show taiga2 worry3 at left
    voice audio.taiga2_v_agree3a
    t "I-I know…! We talked last night!"

    hide hunter_camp
    hide hunter angry1
    show hunter2_camp at right
    show hunter2 talking2 at right
    voice audio.hunter_v_really1
    hu "L-Last night? "

    show taiga2 sad5 at left
    voice audio.taiga_v_i1
    t "Yes… I told him how I ended up doing what I did to him…"
    t "But most importantly, I told him I was sorry. For everything. "

    show taiga2 sigh1 at left
    voice audio.taiga2_v_request1c
    t "So, please. Will you give me one more chance…? "

    $ shuffle_menu()
    $ working = False
    menu:
        t "So, please. Will you give me one more chance…?{fast}"
        "Keitaro would probably do the same.":
            $ working = True
            $ score_hunter += 2
            hide hunter2_camp
            hide hunter2 talking2
            show hunter_camp at right
            show hunter talking2 at right
            voice audio.hunter_v_taiga4b1
            hu "Alright, Taiga… I'll help you."

            show hunter thinking2 at right
            hu "If Keitaro was in my position, I know he’d do the same…."

            show hunter compassion1 at right
            voice audio.hunter_v_conjunction2c
            hu "I know Keitaro still wants to be friends with you, even after all you’ve done."
            hu "I know how hurt he would be if he found out I just said no to you. "

            show hunter smile2 at right
            voice audio.hunter_v_soo1b2
            hu "So, I’ll help you. And maybe, if you prove to me you’re telling the truth, we can all move on from everything that’s happened. "
        "We'll work together for Keitaro.":
            $ working = True
            $ score_hunter += 1
            hide hunter2_camp
            hide hunter2 talking2
            show hunter_camp at right
            show hunter talking2 at right
            voice audio.hunter_v_agree5a
            hu "Alright, Taiga. I’ll work with you. For Keitaro’s sake."
            hu "This is what he’d want, after all…"

            show taiga2 worry2 at left
            voice audio.taiga2_v_doubt1a
            t "R-Really, Hunter?! You’re gonna help me?!"

            show hunter thinking2 at right
            voice audio.hunter_v_conjunction4b1
            hu "At this point, you don’t have any reason to pull another trick on us. If you did, you wouldn’t have come to me like this…"

            show hunter compassion1 at right
            voice audio.hunter_v_conjunction2c
            hu "I know Keitaro still wants to be friends with you, even after all you’ve done."
            hu "I know how hurt he would be if he found out I just said no to you. "

            show hunter smile2 at right
            voice audio.hunter_v_soo1b2
            hu "So, I’ll help you. And maybe, if you prove to me you’re telling the truth, we can all move on from everything that’s happened. "
        "You'll have to prove you're sorry.":
            $ working = True
            hide hunter2_camp
            hide hunter2 talking2
            show hunter_camp at right
            show hunter confused1 at right
            voice audio.hunter_v_thinking1
            hu "I’ll help you, but only on one condition."
            hu "You have to prove to me that you’re really sorry for what you did to Keitaro. "

            show taiga2 sad5 at left
            voice audio.taiga2_v_agree4b
            t "O-Of course!"

            show hunter sigh2 at right
            voice audio.hunter_v_sigh5a
            hu "*sigh* Somehow, I can tell that you really do feel bad for everything you’ve done and that you’re trying to make things right now."

            show taiga2 worry1 at left
            voice audio.taiga2_v_doubt1b
            t "You do?!"
        "How do I know you're not lying again?":
            $ working = True
            $ score_hunter -= 1
            show hunter2 thinking1 at right
            voice audio.hunter_v_thinking1
            hu "How do I know you’re not lying again?"

            show taiga2 worry2 at left
            voice audio.taiga2_v_rush1a
            t "You really have to believe me this time, Hunter…!"
            t "There’s no reason for me to try and trick anyone again… I wouldn’t be asking this from you if there was."

            hide hunter2_camp
            hide hunter2 thinking1
            show hunter_camp at right
            show hunter sigh2 at right
            voice audio.hunter_v_sigh5a
            hu "*sigh* Somehow, I can tell that you really do feel bad for everything you’ve done and that you’re trying to make things right now."

            show taiga2 worry1 at left
            voice audio.taiga2_v_doubt1b
            t "You do?!"

    hide taiga2_camp
    hide taiga2 worry1
    hide taiga2 worry2
    hide taiga2 sigh1
    show taiga3_camp at left
    show taiga compassion2 at left
    voice audio.taiga_v_gratitude2b
    t "T-Thank you, Hunter…! That’s all I could ask for!"
    t "I promise I won’t let you down! So, should we get started-"

    show hunter surprised2 at right
    voice audio.hunter_v_confused1
    hu "Not right now, Taiga. I’m supposed to meet Keitaro at the mess hall, and I don’t want him getting the wrong idea if he sees us working together. "

    show hunter sad2 at right
    hu "I’m doing my best to cheer him up today after everything he went through because of you."

    hide taiga3_camp
    hide taiga compassion2
    show taiga2_camp at left
    show taiga2 sad3 at left
    voice audio.taiga2_v_response3c
    t "I-I see…"

    show hunter confused2 at right
    voice audio.hunter_v_thinking1
    hu "Listen. Let me just finish all of my campaign activities for the day, and then I’ll find a better time for us to work together. "
    hu "We can meet up at the mess hall by sunset… Is that okay? "

    show taiga2 talking5 at left
    voice audio.taiga2_v_agree2a
    t "Y-Yes! That sounds great! I’ll meet you there tonight!"

    show hunter smile1 at right
    voice audio.hunter_v_agree3d1
    hu "Alright then…"

    show hunter_camp at p5_5
    show hunter talking2 at p5_5
    with move

    voice audio.hunter_v_taiga4c
    hu "…And Taiga."

    show hunter angry2 at p5_5
    voice audio.hunter_v_mnn1c2
    hu "This is the last time you’ll ever have my trust. If you break it, I’m sorry… but I won’t ever help you again. "

    hide hunter_camp
    hide hunter angry2
    with dissolve

    show taiga2 worry2 at left
    t "..."

    show taiga2 thinking3 at left
    voice audio.taiga2_v_thinking1d
    t "Hunter feels like a completely different person from when he first joined the camp…"
    t "And for him to stand up to me like that… I guess he really has grown so much all because of Keitaro."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show hunter_camp at p6_1
    show hunter surprised1 at p6_1
    show keitaro_camp at p6_3
    show keitaro normal1 at p6_3
    show hiro_camp at p6_4
    show hiro normal1 at p6_4
    show natsumi_camp at p6_5
    show natsumi normal1 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    hu "{i}(Oh, Keitaro’s over there!{/i}"
    hu "{i}(And it looks like everyone else is with him too.{/i}"

    show hunter_camp at p5_1
    show hunter smile1 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal1 at p5_2
    show hiro_camp at p5_3
    show hiro normal1 at p5_3
    show natsumi_camp at p5_4
    show natsumi normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    with move

    voice audio.hunter_v_greeting1
    hu "Hi, guys. Sorry I’m late! "

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_oh3
    k "Oh, hey, Hunter! I was wondering where you were. I just got here myself. "

    show yoichi playful3 at p5_5
    voice audio.yoichi_v_hah1
    yi "Heh, it’s so weird whenever I see you two not together now. "

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_yeah1
    n "Yeah! Hunter and Keitaro always seem to come in a bundle nowadays! "

    show hiro angry1 at p5_3
    voice audio.hiro_v_starving1
    hi "Good thing we saved you both a seat! Let’s have lunch! I’m starving! "

    show hunter smile1 at p5_1
    voice audio.hunter_v_gratitude2
    hu "Oh! Thank you!"

    show natsumi talking2 at p5_4
    voice audio.natsumi_v_conjunction8c
    n "So, how has everyone’s activities for the day been going? "

    show yoichi annoyed4 at p5_5
    voice audio.yoichi_v_annoyed5a1
    yi "TERRIBLE! Sheriff Brokeback is a frikkin’ slave driver! He’s been making me practice the same stupid script for two days straight now!"
    yi "If I even get one word wrong, he makes me start over! And it’s only gonna get worse from here!"

    show keitaro surprised1 at p5_2
    voice audio.keitaro_v_surprised7
    k "Eh? What do you mean, Yoichi?"

    show yoichi angry2 at p5_5
    voice audio.yoichi_v_apology2
    yi "He’s making us go into town tomorrow! We’re actually gonna have to go knock on doors and pretend to be nice to people!"

    show yoichi angry5 at p5_5
    voice audio.yoichi_v_insult4
    yi "All to get some stupid cash for this stupid camp! Ugh!"

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at p5_1
    show hunter2 talking2 at p5_1
    voice audio.hunter_v_yoichi1
    hu "I don’t think that’s the main reason you guys are going out there, though."

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_agree3a
    n "Hunter’s right! Fundraising is just one part of the campaign! Our bigger focus is getting more recruits for the next year!"

    show hiro talking2 at p5_3
    voice audio.hiro_v_agree4c
    hi "Yeah, Wolfboy! It’s not that bad! "
    hi "You’d be surprised by how many people are willing to help out."

    show hiro confident2 at p5_3
    voice audio.hiro_v_boastful1
    hi "Besides, Bro-Aiden and Scoutmaster Yoshi said our cookies were gonna be sold door-to-door by you guys, anyway!"
    hi "So, it’s not like you’ll be going empty-handed."

    show yoichi playful3 at p5_5
    voice audio.yoichi_v_confused1
    yi "Really…? The same cookies you guys made me try out before…? "

    show hiro angry1 at p5_3
    voice audio.hiro_v_hey2
    hi "HEY! I know that face! You better not eat any of them, you stupid dog! Munch on any of those, and you’ll owe the camp money!"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p5_5
    show yoichi2 angry5 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Then at least give me some more rejects or something! "
    yi "I’ll die if all I can do is stare at those cookies and talk to all those people in the same day! "

    show hunter2 talking2 at p5_1
    voice audio.hunter_v_natsumi2
    hu "What about you, Natsumi? How has your fundraising activity been going?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_4
    show natsumi2 talking2 at p5_4
    voice audio.natsumi_v_unsure1b
    n "W-Well… nothing like I expected, really."
    n "Lee is very precise and down to the letter about everything. He really doesn’t let anything slide, and it can get quite exhausting."

    hide yoichi2_camp
    hide yoichi2 angry5
    show yoichi_camp at p5_5
    show yoichi playful3 at p5_5
    voice audio.yoichi_v_hah2
    yi "Heh, sounds like Mr. Perfect’s finally met his match in Four-eyes."

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_4
    show natsumi confident1 at p5_4
    voice audio.natsumi_v_conjunction4
    n "But I know the extra steps we’re taking will make it all worth it! I’m sure Seto’s followers will be really pleased with the final result!"

    show natsumi talking1 at p5_4
    n "What about you two? How has your activity been?"

    show keitaro surprised1 at p5_2
    voice audio.keitaro_v_oh3
    k "Oh, it’s been lots of fun! Hunter and I have started drafting up ideas for the poster based on what you guys told us yesterday!"

    show keitaro laugh2 at p5_2
    voice audio.keitaro_v_laugh2
    k "We were able to get all the sketches done before lunch!"

    show hiro confused1 at p5_3
    voice audio.hiro_v_question1
    hi "Ehh? Did I hear that right?! Keitaro is drawing?!"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p5_1
    show hunter smile1 at p5_1
    voice audio.hunter_v_agree5a
    hu "Yes, and he’s doing a great job. The way he draws is actually really cute!"

    show keitaro compassion3 at p5_2
    voice audio.keitaro_v_gratitude3a
    k "Aww, thanks, Hunter~ But I know my sketches don’t look nearly as good as yours!"
    k "Even your sketches look like they’re the finished product!"

    show yoichi annoyed4 at p5_5
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh, I think I’m gonna be sick. I’d rather go recite more lines with Sheriff Brokeback than listen to this crap back and forth. "

    show yoichi talking3 at p5_5
    voice audio.yoichi_v_goodbye1
    yi "I’m outta here."

    hide yoichi_camp
    hide yoichi talking3
    with dissolve

    show hunter_camp at p4_1
    show hunter smile1 at p4_1
    show keitaro_camp at p4_2
    show keitaro normal1 at p4_2
    show hiro_camp at p4_3
    show hiro normal1 at p4_3
    show natsumi_camp at p4_4
    show natsumi laugh1 at p4_4
    with move

    voice audio.natsumi_v_laugh2
    n "Haha, Yoichi is such a spoilsport sometimes! Although, I am glad the two of you are having fun in the art department. "

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_conjunction1
    n "Speaking of, I guess I should get back to my group. We’re about to start filming the tour of the obstacle course! "
    n "I’ve got a full safety instructional prepared for the video as well! I’m sure everyone will love it! "

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p4_3
    show hiro2 awkward3 at p4_3
    voice audio.hiro_v_ignored4
    hi "I need to get back to the kitchen too… Bro-Aiden let me take a break for lunch, but I guess he’s gotta eat too, haha! "

    hide hiro2_camp
    hide hiro2 awkward3
    show hiro_camp at p4_3
    show hiro talking1 at p4_3
    voice audio.hiro_v_goodbye1
    hi "I’ll see you guys later! Have fun!"

    show hunter smile1 at p4_1
    voice audio.hunter_v_goodbye1
    hu "Bye, guys! "

    hide hiro_camp
    hide hiro talking1
    hide natsumi_camp
    hide natsumi talking1
    with dissolve

    show hunter_camp at left2
    show hunter talking2 at left2
    show keitaro_camp at right2
    show keitaro normal1 at right2
    with move

    voice audio.hunter_v_keitaro2
    hu "Should we get back to work too, Keitaro?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush1
    k "Sure! Let’s go~! Ms. Yuri and Eduard are probably back with the papers by now."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_office_sunset with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show yuri_camp at left
    show yuri grin1 at left
    show hunter_camp at center
    show hunter normal1 at center
    show keitaro_camp at right
    show keitaro normal1 at right
    voice audio.yuri_v_surprised2a
    yu "This is amazing!!!"
    yu "I can’t decide which one to use! Each and every one of these sketches has its own special charm! Great job, Hunter!"

    show hunter talking2 at center
    voice audio.hunter_v_conjunction2a
    hu "Actually, Ms. Yuri… these were all collaborations by me and Keitaro."

    show yuri surprised1 at left
    voice audio.yuri_v_surprised2b
    yu "Wow! Really?!"

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at right
    show keitaro2 talking2 at right
    voice audio.keitaro_v_well1
    k "W-Well, Hunter guided me every stroke of the way! He’s a really good teacher. "

    show yuri talking1 at left
    voice audio.yuri_v_celebrate2
    yu "You just never fail to impress me, Mr. Springfield!"
    yu "And I can say the same for you too, Keitaro! I can’t believe you learned how to draw this well in just a matter of hours!"

    show keitaro2 awkward2 at right
    voice audio.keitaro_v_aah2
    k "A-Ah… Thank you, Ms. Yuri. But I really couldn’t have done it without Hunter, of course. "

    show yuri talking2 at left
    voice audio.yuri_v_conjunction5a
    yu "I suppose this means we’re done with the drafts! Our next step is to ask my dad and Yoshinori which design they prefer the most!"
    yu "Once we have our pick, all that’ll be left for me to do is transfer it digitally."

    show yuri thinking1 at left
    voice audio.yuri_v_thinking1
    yu "By the looks of things, this’ll keep me busy for the rest of the day."
    yu "In the meantime, why don’t you two leave the rest to me? I’m sure you two have worked really hard to create such masterpieces. "

    show yuri smile1 at left
    voice audio.yuri_v_giggle1
    yu "We’ll start printing first thing in the morning~!"

    show hunter talking1 at center
    voice audio.hunter_v_agree2b
    hu "Okay, Ms. Yuri!"

    show yuri talking1 at left
    voice audio.yuri_v_gratitude1
    yu "Thank you again for all your help, guys! I know for sure just how much better this fundraising campaign will be because of all your hard work!"

    hide keitaro2_camp
    hide keitaro2 awkward2
    show keitaro_camp at right
    show keitaro talking1 at right
    voice audio.keitaro_v_response2
    k "We’re very glad we could help, Ms. Yuri!"

    show yuri talking1 at left
    voice audio.yuri_v_goodbye1
    yu "Teehee~ I wonder which one Yoshi and Dad will pick~"

    hide yuri_camp
    hide yuri talking1
    with dissolve

    show hunter_camp at left2
    show hunter normal1 at left2
    show keitaro_camp at right2
    show keitaro laugh1 at right2
    with move

    voice audio.keitaro_v_laugh2
    k "Isn’t this great, Hunter? We get to have the rest of the day off! "

    show hunter smile1 at left2
    voice audio.hunter_v_agree4c2
    hu "Yeah! What do you want to do for now, Keitaro?"

    hide keitaro_camp
    hide keitaro laugh1
    show keitaro2_camp at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_well1
    k "W-Well, I… don’t have any other plans. Usually, I’d write in my journal but… I don’t think that’s possible now. "

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at left2
    show hunter2 talking2 at left2
    voice audio.hunter_v_surprised1
    hu "O-Oh… right..."

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at right2
    show keitaro thinking2 at right2
    voice audio.keitaro_v_unsure3
    k "Maybe I’ll just take a bath and chill in the cabin!"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at left2
    show hunter talking1 at left2
    voice audio.hunter_v_agree3a
    hu "A-Alright, Keitaro. I’ll just put these art materials back into the storage."
    hu "You can go ahead and I’ll catch up! "

    show keitaro talking2 at right2
    voice audio.keitaro_v_okay1
    k "Okay, Hunter! See you later!"

    hide keitaro_camp
    hide keitaro talking2
    with dissolve

    show hunter_camp at center
    show hunter sigh2 at center
    with move

    voice audio.hunter_v_sigh5c2
    hu "*sigh* I accidentally reminded Keitaro of his journal again…"
    hu "Just when I thought I took his mind off it for the day…"

    hide hunter_camp
    hide hunter sigh2
    show hunter2_camp at center
    show hunter2 thinking1 at center
    voice audio.hunter_v_suspicious2
    hu "Wait a minute… am I forgetting something…?"
    hu "K-Keitaro’s journal…"

    show hunter2 surprised1 at center
    voice audio.hunter_v_surprised1
    hu "!!!" with vpunch

    hide hunter2_camp
    hide hunter2 surprised1
    show hunter_camp at center
    show hunter surprised2 at center

    hu "T-Taiga! "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_messhall_night with fade
    $ location = location_messhall
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music summer_beetle_slow loop
    play bgsound night loop

    show taiga2_camp at center
    show taiga2 worry3 at center
    voice audio.taiga_v_sigh1
    t "Where is he…? I really hope he didn’t change his mind…"

    show taiga2_camp at left2
    show taiga2 worry3 at left2
    with move

    show hunter_camp at right2
    show hunter worry1 at right2
    with dissolve

    voice audio.hunter_v_apology6c4
    hu "Ah! Sorry I’m late, Taiga…!"

    show taiga2 relief2 at left2
    voice audio.taiga2_v_relief1b
    t "Whew… I was worried you weren’t gonna show up."

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "W-Well… to be honest, it almost slipped my mind. I was so busy doing my activity with Keitaro. "
    hu "Besides, we both know I can’t meet up with you if he’s still with me."

    show taiga2 talking3 at left2
    voice audio.taiga2_v_surprised2b
    t "O-Oh, right, that makes sense… I guess it’s best if he doesn’t see the journal until we’re done working on it… "

    show hunter smile1 at right2
    voice audio.hunter_v_agree3d
    hu "Right. So, how do we get started?"

    show taiga2 thinking3 at left2
    voice audio.taiga_v_conjunction2c
    t "Well, I-"

    show taiga2_camp at p5_1
    show taiga2 worry1 at p5_1
    show hunter_camp at p5_2
    show hunter worry1 at p5_2
    with move

    show natsumi_camp at p5_3
    show natsumi sad2 at p5_3
    show hiro_camp at p5_4
    show hiro confused1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal2 at p5_5
    with dissolve

    voice audio.natsumi_v_hunter6b
    n "Hunter? What are you doing here with Taiga…?"

    show hunter worry2 at p5_2
    voice audio.hunter_v_surprised3c1
    hu "A-Ah…!"

    show hiro angry4 at p5_4
    voice audio.hiro_v_angry3
    hi "This little punk must be trying to bully Hunter again!"

    show yoichi angry5 at p5_5
    voice audio.yoichi_v_argh1
    yi "Didn’t you get enough satisfaction yesterday, you jackass?! Come on, Torch-head. It’s about time we taught this loser a lesson!"

    show hunter_camp at p6_2
    show hunter worry2 at p6_2
    show natsumi_camp at p6_1
    show natsumi worry1 at p6_1
    show hiro_camp at p6_4
    show hiro angry1 at p6_4
    show taiga2_camp at p6_5
    show taiga2 worry1 at p6_5
    show yoichi_camp at p6_6
    show yoichi angry2 at p6_6
    with move

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at p6_5
    show taiga panic3 at p6_5
    voice audio.taiga2_v_wait1b
    t "W-Wait. I-"

    voice audio.hiro_v_disagree1
    hi "No way we’re listening to you this time! It’s bad enough you bullied Keitaro. Now, you’re here picking on Hunter?!"

    show natsumi shy2 at p6_1
    voice audio.natsumi_v_compassion4
    n "Are you alright, Hunter?"

    show hunter surprised1 at p6_2
    voice audio.hunter_v_wait2
    hu "W-Wait! It’s not-"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_hunter6a
    yi "Did he hurt you, Twinkerbell? ‘Cuz I’m not gonna hold back if he did."

    show hiro_camp at p6_3
    show hiro surprised1 at p6_3
    show taiga3_camp at p6_4
    show taiga surprised1 at p6_4
    show hunter_camp at p6_5
    show hunter sad2 at p6_5
    show yoichi_camp at p6_6
    show yoichi surprised1 at p6_6
    with move

    voice audio.hunter_v_wait1
    hu "Hold on a second, everyone…!"
    hu "Taiga’s not doing anything wrong this time…"

    show natsumi sad2 at p6_1
    voice audio.natsumi_v_question2
    n "Huh? What do you mean, Hunter?"

    show hiro angry5 at p6_3
    voice audio.hiro_v_agree4e
    hi "Yeah! Why are you defending this jerk?!"

    show hunter thinking2 at p6_5
    voice audio.hunter_v_thinking1
    hu "L-Look, I know this sounds weird, but… Taiga’s actually here to help."

    show hunter compassion1 at p6_5
    voice audio.hunter_v_conjunction2c
    hu "He actually approached me while we were working today and asked me to help him fix Keitaro’s journal… "

    show yoichi confused1 at p6_6
    voice audio.yoichi_v_what3
    yi "What?! That sounds like a load of bullcrap!"

    hide taiga3_camp
    hide taiga surprised1
    show taiga2_camp at p6_4
    show taiga2 worry1 at p6_4
    voice audio.taiga2_v_swear1a
    t "I-It’s true! I really do want to fix it! "
    t "I know I’ve been a jerk to everyone here, especially Keitaro and Hunter, and I just want to make up for all that I’ve done…"

    show hiro angry2 at p6_3
    voice audio.hiro_v_hmph2
    hi "Hmph. I’m not falling for that lame excuse again!"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_agree9a1
    yi "Yeah! You seriously think we’re buying that shit?! "

    show hunter talking1 at p6_5
    voice audio.hunter_v_conjunction4b1
    hu "I know it’s hard to believe, and I’m not totally sure I trust him either. "

    show hunter talking2 at p6_5
    voice audio.hunter_v_denial4
    hu "But I’m doing this for Keitaro! You guys all saw how disappointed he was yesterday…"

    show natsumi worry2 at p6_1
    voice audio.natsumi_v_agree8c
    n "Y-Yeah… I’ve never seen Keitaro that upset… It was even worse than when he was almost expelled…"

    show hiro angry3 at p6_3
    voice audio.hiro_v_ugh2
    hi "…Which is also this jerk’s fault!!"

    hide natsumi_camp
    hide natsumi worry2
    show natsumi2_camp at p6_1
    show natsumi2 talking2 at p6_1
    voice audio.natsumi_v_but3
    n "B-But… maybe Hunter has a point…"

    show hiro panic2 at p6_3
    voice audio.hiro_v_panic1
    hi "What?!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p6_6
    show yoichi2 angry5 at p6_6
    voice audio.yoichi_v_unsure2
    yi "Oh, you’ve gotta be kidding me, Mr. Perfect!"

    show natsumi2 talking3 at p6_1
    voice audio.natsumi_v_unsure1
    n "Well… It is pretty hard to believe, considering all the things Taiga has done in the past…"

    hide natsumi2_camp
    hide natsumi2 talking3
    show natsumi_camp at p6_1
    show natsumi talking2 at p6_1
    voice audio.natsumi_v_but2
    n "But think about it. If Keitaro and Hunter trusts him, there has to be a reason. "
    n "I say we hear him out at least."

    show hunter shy1 at p6_5
    voice audio.hunter_v_gratitude2
    hu "Thank you, Natsumi… Besides, wouldn’t Keitaro be much happier if we actually restored his journal?"

    show hunter talking2 at p6_5
    hu "But just to be safe, if Taiga tries anything sneaky again? At least, all of us will be here to deal with him! "

    show hiro angry2 at p6_3
    voice audio.hiro_v_hmph2
    hi "HMPH! Fine! But I’m only doing this for Keitaro, alright?!"

    show yoichi2 angry2 at p6_6
    yi "..."

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p6_5
    show hunter2 thinking1 at p6_5
    voice audio.hunter_v_thinking4
    hu "What do you say, Yoichi…?"

    show yoichi2 angry3 at p6_6
    voice audio.yoichi_v_agree8g1
    yi "Tch. Fine! But I’ll be watching even closer than Torch-head! So, no funny business!"
    yi "If I sniff out even the slightest hint of bullshit from you, I’ll make sure you never see sunlight again!"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p6_6
    show yoichi angry2 at p6_6
    voice audio.yoichi_v_apology2
    yi "And trust me. Not even Keitaro will be able stop me then. "

    show yoichi rage2 at p6_6
    voice audio.yoichi_v_argh1
    yi "YOU GOT THAT?!" with vpunch

    show taiga2 shy5 at p6_4
    voice audio.taiga2_v_agree1c
    t "*gulp* R-Right…"

    show natsumi_camp at p5_1
    show natsumi normal2 at p5_1
    show hiro_camp at p5_2
    show hiro serious1 at p5_2
    show taiga2_camp at p5_3
    show taiga2 shy5 at p5_3
    show hunter2_camp at p5_4
    show hunter2 talking2 at p5_4
    show yoichi_camp at p5_5
    show yoichi annoyed1 at p5_5
    with move

    voice audio.hunter_v_taiga4a
    hu "How do you plan on restoring Keitaro’s journal anyway, Taiga?"

    hide taiga2_camp
    hide taiga2 shy5
    show taiga3_camp at p5_3
    show taiga talking3 at p5_3
    voice audio.taiga2_v_conjunction3c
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

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p5_4
    show hunter smile1 at p5_4
    voice audio.hunter_v_agree4c1
    hu "That sounds like a good idea. I remember when Keitaro first approached me…"

    show hunter smile2 at p5_4
    voice audio.hunter_v_laugh2
    hu "I didn’t really want to make friends until then. He was so warm and welcoming!"

    show natsumi laugh2 at p5_1
    voice audio.natsumi_v_laugh2
    n "Haha, I first met Keitaro with Hiro! We went on a tour around the campgrounds."
    n "Though I guess we didn’t get close until after that…"

    show hiro talking1 at p5_2
    voice audio.hiro_v_rush4
    hi "Even if we could rewrite everything, what’s the point? The photos are all burnt up, and that’s what he worked hard on and liked the most!"

    show natsumi sad2 at p5_1
    voice audio.natsumi_v_agree8d
    n "That is true… most of the photos really are too damaged to be used again…"

    show hunter surprised1 at p5_4
    voice audio.hunter_v_idea1a3
    hu "Oh! I have an idea! I could doodle miniature versions of ourselves to replace them! It’ll feel really special that way~!"

    hide hunter_camp
    hide hunter surprised1
    show hunter2_camp at p5_4
    show hunter2 talking1 at p5_4
    voice audio.hunter_v_natsumi2
    hu "What do you think, Natsumi?"

    show natsumi thinking2 at p5_1
    n "...?"

    show hunter2 confused3 at p5_4
    voice audio.hunter_v_natsumi4
    hu "Natsumi? "

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_surprised2
    n "Oh, sorry. I was just reading the journal Taiga made so far… There’s already a lot of days written in this journal…"

    show natsumi confused3 at p5_1
    n "There are even parts that I’m sure you weren’t around for!"
    n "How did you know about us telling scary stories?!"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_2
    show hiro2 confused3 at p5_2
    voice audio.hiro_v_question4
    hi "Huh? That’s in there?!"

    show natsumi awkward4 at p5_1
    voice audio.natsumi_v_yeah1
    n "Yeah, it’s all written down – even the part when Sir Goro showed up!"

    show hunter2 surprised1 at p5_4
    voice audio.hunter_v_surprised1
    hu "Oh, you’re right… Even our conversation during the sunset in the fields is here…."

    show yoichi confused3 at p5_5
    voice audio.yoichi_v_question1a
    yi "What?! How the hell did that happen?!"
    yi "There’s no way you would have known about these! Explain yourself!"

    hide taiga3_camp
    hide taiga talking3
    show taiga2_camp at p5_3
    show taiga2 thinking1 at p5_3
    voice audio.taiga_v_i2
    t "I… umm…"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_hey2
    yi "You better not be hiding something from us, or I’ll punch the hell out of you! I told you, no dirty tricks!"

    show taiga2 shy6 at p5_3
    voice audio.taiga2_v_conjunction3c
    t "W-Well…"

    show yoichi annoyed5 at p5_5
    voice audio.yoichi_v_rush4f2
    yi "Spit it out already!"

    show taiga2 shy3 at p5_3
    voice audio.taiga_v_i3
    t "I…"
    t "I was secretly reading Keitaro’s journal… whenever you guys left your cabin…"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_question1c2
    yi "What?! You’re a freaking stalker!!"

    show natsumi angry3 at p5_1
    voice audio.natsumi_v_annoyed3c
    n "That wasn’t very nice, Taiga. That journal wasn’t yours!"

    hide taiga2_camp
    hide taiga2 shy3
    show taiga3_camp at p5_3
    show taiga shy4 at p5_3
    voice audio.taiga2_v_swear1a
    t "I know! I know! It was wrong, but that was the old me! I swear!"
    t "I’m trying to make up for acting like that…"

    show hunter2 talking3 at p5_4
    voice audio.hunter_v_conjunction4b1
    hu "Well, at least you’re owning up to your mistakes. I don’t think you’d be acting like this if it was all a lie."

    show hunter2 talking1 at p5_4
    voice audio.hunter_v_thinking2
    hu "The longer we talk, the more I’m convinced you’re telling the truth."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_5
    show yoichi2 annoyed4 at p5_5
    voice audio.yoichi_v_whatever3
    yi "Even still, that’s creepy as hell! Do you have some sort of sick crush on Keitaro or something?!"

    show taiga panic3 at p5_3
    show taiga_sweat1 at p5_3
    voice audio.taiga_v_denial4a
    t "W-Wha– N-No! Nothing like that!"

    show taiga worry3 at p5_3
    voice audio.taiga2_v_conjunction4a
    t "A-And besides, it’ll help us fix the journal, right?"

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p5_2
    show hiro angry1 at p5_2
    voice audio.hiro_v_ugh2
    hi "It wouldn’t have to be fixed if you didn’t burn it in the first place!"

    hide taiga3_camp
    hide taiga worry3
    show taiga2_camp at p5_3
    show taiga2 sad1 at p5_3
    t "..."

    hide hunter2_camp
    hide hunter2 talking1
    show hunter_camp at p5_4
    show hunter angry1 at p5_4
    voice audio.hunter_v_angry5a1
    hu "Come on, guys! Cut it out! We aren’t getting anywhere just yelling at Taiga like this..."

    show hunter sad2 at p5_4
    hu "We have to try and move forward if we wanna get anything done together. "
    hu "Besides, even though Taiga wrote most of the entries back in, there are still a lot of details missing."

    show hunter talking2 at p5_4
    voice audio.hunter_v_agree3c1
    hu "Let’s just focus on fixing it, alright?"

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_agree3a
    n "Hunter’s right! I guess we can each start with the individual experiences we’ve all had with Keitaro first."

    show hiro sigh1 at p5_2
    voice audio.hiro_v_sigh3a
    hi "*sigh* Fine… Let’s get this started before Keitaro catches us. "

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p5_4
    show hunter2 thinking1 at p5_4
    voice audio.hunter_v_thinking1
    hu "Now let’s see, on our first day at camp…"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day22hunter_afterjournal"
    $ journal_day = 14
    jump journal_start

    label day22hunter_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day23_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
