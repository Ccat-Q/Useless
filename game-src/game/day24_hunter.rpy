label day24_hunter:
    $ day = timeline_day24
    $ day_num = "Day 24"
    $ time = timeline_timeday
    $ location = location_cabin
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu
    voice audio.hunter_v_keitaro1a
    hu "Wake up, Keitaro."

    scene bg_cabin_day with fade
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at left2
    show keitaro2 tired1 at left2
    show hunter_sleep at right2
    show hunter smile1 at right2
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show hunter smile2 at right2
    voice audio.hunter_v_laugh4
    hu "Ah, finally you’re awake~"

    hide keitaro2_sleep
    hide keitaro2 tired1
    show keitaro_sleep at left2
    show keitaro confused1 at left2
    voice audio.keitaro_v_surprised6
    k "What’s going on, Hunter…? Did I sleep in again?"

    show hunter talking1 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Well, not really. It’s only seven in the morning."

    show keitaro panic2 at left2
    voice audio.keitaro_v_surprised1c
    k "Wah! It’s still so early, Hunter! Why are we getting up right now?!"

    show hunter thinking2 at right2
    voice audio.hunter_v_thinking1
    hu "Well, I was woken up a little earlier by Ms. Yuri. She said we’d be hanging the posters and giving out brochures out today."
    hu "She wanted me to be the one to wake you up, though. She said something about it being much sweeter that way…"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha, well, that's exactly what Ms. Yuri would say."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "But alright. I’m already up. Let me just get ready."

    play sound stomachgrowl
    show keitaro surprised2 at left2
    k "..."

    show hunter talking1 at right2
    voice audio.hunter_v_surprised1
    hu "Oh! It sounds like you’re hungry!"

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "Hehe, I guess so… Now that I think about it, we were so busy with the poster yesterday I think we actually skipped dinner last night…"

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Well, the reason Ms. Yuri wanted to wake us up so early was so we’d have enough time to get ourselves energized before we go out."

    show keitaro talking1 at left2
    voice audio.keitaro_v_oh3
    k "Oh, that does make sense."

    show hunter smile1 at right2
    voice audio.hunter_v_agree3a1
    hu "Let’s get breakfast then! And then we’ll head over to Ms. Yuri after!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_sure1
    k "Sure~ That sounds nice!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show keitaro_camp_camera at left2
    show keitaro relief4 at left2
    show hunter_camp_cap at right2
    show hunter normal1 at right2
    voice audio.keitaro_v_relief5a
    k "Ahh, I’ve never had breakfast so fresh in the morning…! It smells so yummy… "

    show hunter smile1 at right2
    voice audio.hunter_v_yummy1a4
    hu "Those pancakes look like they just came straight out of the pan too… I don’t think I can resist taking a bite right now…"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree4b
    k "Me neither! I think I could really eat this all up in no time!"

    show keitaro_camp_camera at center
    show keitaro surprised1 at center
    show hunter_camp_cap at right
    show hunter surprised1 at right
    with move

    show hiro_camp at left
    show hiro confident2 at left
    with dissolve

    voice audio.hiro_v_boastful1
    hi "I know, right? Bro-Aiden just makes the best breakfast, doesn't he?"

    show keitaro talking2 at center
    voice audio.keitaro_v_hiro3
    k "Oh, hey, Hiro! "
    k "Whoa. You already look a little tired. How long have you been up today? "

    hide hiro_camp
    hide hiro confident2
    show hiro2_camp at left
    show hiro2 confused2 at left
    voice audio.hiro_v_thinking3a
    hi "Hmm, I guess since about five in the morning? "

    show hunter thinking2 at right
    voice audio.hunter_v_thinking1
    hu "He must be helping Sir Aiden again with the breakfast shift."

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at left
    show hiro talking2 at left
    voice audio.hiro_v_agree2b
    hi "Yep! And we just finished prepping for the bake sale later too! I’m actually taking a short break right now to have breakfast with you guys!"

    show keitaro talking1 at center
    voice audio.keitaro_v_compliment1b
    k "That’s great, Hiro! Let’s go get a table!"

    show hunter talking2 at right
    voice audio.hunter_v_question2
    hu "Ah, mind if you guys go ahead? I just want to make a cup of coffee. I want to be extra alert before we go out today."

    show keitaro smile2 at center
    voice audio.keitaro_v_agree5a
    k "Alright, Hunter! We’ll see you in a minute~"

    hide hunter_camp_cap
    hide hunter talking2
    with dissolve

    show hiro_camp at left2
    show hiro craving1 at left2
    show keitaro_camp_camera at right2
    show keitaro normal1 at right2
    with move

    voice audio.hiro_v_mmm3
    hi "*munch* *munch* All of this is so yummy! Aren’t you gonna eat too, Keitaro?"

    show keitaro surprised1 at right2
    voice audio.keitaro_v_oh3
    k "Oh, I will! I’m just gonna wait for Hunter – he should be done soon!"

    hide hiro_camp
    hide hiro craving1
    show hiro2_camp at left2
    show hiro2 confused1 at left2
    voice audio.hiro_v_thinking1
    hi "Waiting for Hunter before you eat, huh? Hmm…"

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at right2
    show keitaro2 confused1 at right2
    voice audio.keitaro_v_surprised7
    k "Eh? What’s with that look, Hiro?"

    show hiro2 talking2 at left2
    voice audio.hiro_v_conjunction2b
    hi "You know… You and Hunter have been hanging around an awful lot recently…"
    hi "And I couldn’t help but get really curious… Is there something going on between you two?"

    show keitaro2 confused3 at right2
    voice audio.keitaro_v_confused2
    k "Huh? What do you mean?"

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at left2
    show hiro talking1 at left2
    voice audio.hiro_v_rush4
    hi "Oh, come on! You know what I’m talking about! You’re not dense on this route, remember?! "

    show keitaro2 thinking3 at right2
    voice audio.keitaro_v_thinking1
    k "Umm…"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at left2
    show hiro2 talking2 at left2
    voice audio.hiro_v_conjunction4
    hi "Well, me and the others are getting a little suspicious about how close you and Hunter have been getting… "
    hi "And as your best friend, I wanna know what’s up!"

    hide keitaro2_camp_camera
    hide keitaro2 thinking3
    show keitaro_camp_camera at right2
    show keitaro compassion1 at right2
    voice audio.keitaro_v_well1
    k "Honestly, there’s nothing “up” with me and Hunter, Hiro…"

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at left2
    show hiro angry3 at left2
    voice audio.hiro_v_rush4
    hi "Come on, Keitaro. I thought best friends don't keep secrets…!"

    show keitaro confused3 at right2
    voice audio.keitaro_v_hiro5
    k "I’m telling the truth, Hiro! I don’t even know what you’re talking about…"
    k "Can you be a little more specific…?"

    hide hiro_camp
    hide hiro angry3
    show hiro2_camp at left2
    show hiro2 talking1 at left2
    voice audio.hiro_v_agree3h
    hi "I guess you’re still as dense as always… Alright! I’m asking you now… "
    hi "And make sure you answer properly, alright? I want a clear answer! "

    show keitaro awkward1 at right2
    voice audio.keitaro_v_agree5c
    k "A-Alright…?"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at left2
    show hiro confused1 at left2
    voice audio.hiro_v_sooo2
    hi "Are you and Hunter dating now?"

    show keitaro panic1 at right2
    voice audio.keitaro_v_question4
    k "D-Dating?! W-What?! Of course not!" with vpunch

    show hiro angry1 at left2
    voice audio.hiro_v_keitaro12
    hi "Come on, Keitaro! Don’t lie to me!"
    hi "Ever since Hunter went after you when we got back from the beach, it's like you two have been glued together or something!"

    show hiro confused3 at left2
    hi "You even let him doodle in your journal! You never let any of us do that!"

    show keitaro awkward2 at right2
    voice audio.keitaro_v_hiro7
    k "R-Really, Hiro! T-There’s nothing like that between us… "

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at left2
    show hiro2 confused1 at left2
    voice audio.hiro_v_doubt1
    hi "What? So, you’re saying you two aren’t even ‘together’ yet?"

    hide keitaro_camp_camera
    hide keitaro awkward2
    show keitaro2_camp_camera at right2
    show keitaro2 awkward2 at right2
    voice audio.keitaro_v_agree6a
    k "Y-Yeah… kind of like that…"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at left2
    show hiro surprised1 at left2
    voice audio.hiro_v_surprised1b
    hi "Oh, now that’s news to me! You know everyone in the camp thinks you two are a thing now, right?"

    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking5a
    k "I didn’t think it really came off that way to you guys."

    show hiro confused1 at left2
    voice audio.hiro_v_conjunction2c
    hi "But let me get one thing clear at least… You like Hunter, don’t you?"

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_agree4d
    k "I… I do."

    show hiro confused2 at left2
    voice audio.hiro_v_thinking3a
    hi "And you wanna be more than just close friends, right?"
    hi "Then why haven’t you confessed? It’s been forever already! "

    show hiro shy2 at left2
    voice audio.hiro_v_sigh3b
    hi "Are you two seriously just waiting for each other to step in and do it?"

    $ working = False
    $ shuffle_menu()
    menu:
        hi "Are you two seriously just waiting for each other to step in and do it?{fast}"
        "I'll tell him when I'm ready.":
            $ working = True
            $ score_hunter -= 1
            show keitaro2 shy4 at right2
            voice audio.keitaro_v_conjunction2c
            k "I don’t think I’m ready to confess to Hunter yet."

            show hiro surprised1 at left2
            voice audio.hiro_v_panic1
            hi "What?! But what about Hunter…? "

            hide hiro_camp
            hide hiro surprised1
            show hiro2_camp at left2
            show hiro2 confused3 at left2
            voice audio.hiro_v_thinking3d
            hi "Aren’t you worried that you’re ignoring his feelings?"

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_denial7a
            k "N-No! You’ve got it all wrong, Hiro."

            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_well1
            k "I want to wait ‘til I feel it’s the right moment."

            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at right2
            show keitaro thinking2 at right2
            voice audio.keitaro_v_thinking5a
            k "I think that’s what Hunter wants for us too."
        "I don't want to pressure him.":
            $ working = True
            show keitaro2 worry3 at right2
            voice audio.keitaro_v_conjunction2c
            k "I think I need to wait a little more before I confess."
            k "It might put a lot of pressure on him if I tried to do that now."

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_well2
            k "I don't want to stress Hunter, after all."
            k "We can wait and talk about our feelings another time."
        "I'll tell him when he's ready.":
            $ working = True
            $ score_hunter += 1
            show keitaro2 awkward2 at right2
            voice audio.keitaro_v_conjunction2a
            k "I’ll confess when Hunter is ready for it, Hiro."
            k "Right now, I’m taking things slow for him."

            show hiro confused1 at left2
            voice audio.hiro_v_question2
            hi "Woah, so you have thought about this before?"

            show keitaro2 talking2 at right2
            voice audio.keitaro_v_well1
            k "Well, yes… But I don’t want to force him into something he’s not ready for yet."
            k "He needs to be able to decide he wants to be with me too."
        "I'm waiting for the right moment.":
            $ working = True
            $ score_hunter += 2
            show keitaro2 awkward2 at right2
            voice audio.keitaro_v_conjunction2b
            k "I need to wait for the right moment to tell him how I feel."
            k "For now, Hunter and I will just keep getting closer at our own pace."

            hide keitaro2_camp_camera
            hide keitaro2 awkward2
            show keitaro_camp_camera at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_well1
            k "There’s no point in trying to force something to happen! "

            show keitaro smile2 at right2
            voice audio.keitaro_v_laugh4
            k "Besides, I trust Hunter."

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at left2
    show hiro surprised1 at left2
    voice audio.hiro_v_amazed4
    hi "Whoa, that’s really understanding of you, Keitaro. I’m surprised you’ve been thinking about it this much!"

    hide keitaro_camp_camera
    hide keitaro smile2
    hide keitaro thinking2
    show keitaro2_camp_camera at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_well2
    k "W-Well, it’s been on my mind a lot lately… But there has been something else more important…"
    k "It’s the art school Hunter wants to join. I’m just worried over what his parents will think when he tells them about it."

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction2a
    k "All I want to do is show him how much I support him right now, especially when we start giving out his brochures and posters all around town today."
    k "It’s also the reason I haven’t had the time to confess to--"

    show keitaro_camp_camera at center
    show keitaro awkward1 at center
    show hiro_camp at left3
    show hiro surprised2 at left3
    with move

    voice audio.hiro_v_shush2a
    hi "*covers Keitaro's mouth*"

    show hunter_camp_cap at right
    show hunter smile1 at right
    with dissolve

    voice audio.hunter_v_greeting2
    hu "Hey, guys! I’m back- "

    show hunter confused2 at right
    voice audio.hunter_v_doubt3
    hu "Um… What’s going on here?"

    hide hiro_camp
    hide hiro worry1
    show hiro2_camp at left3
    show hiro2 laugh1 at left3
    voice audio.hiro_v_laugh2
    hi "Haha! It’s nothing, Hunter! We were just talking about the… weather! "

    show hunter confused2 at right
    voice audio.hunter_v_agree3d2
    hu "A-Alright…"

    show hiro2_camp at left
    show hiro2 laugh1 at left
    with move

    hide hiro2_camp
    hide hiro2 laugh1
    show hiro_camp at left
    show hiro talking1 at left
    voice audio.hiro_v_conjunction1
    hi "Anyway! Why don’t we all start eating now? Keitaro here was waiting for you to come back before we started!"

    show hunter shy1 at right
    voice audio.hunter_v_sad1
    hu "Aww… You didn’t have to wait for me, Keitaro! You should’ve eaten before your food got cold."

    show keitaro talking1 at center
    voice audio.keitaro_v_compassion9
    k "It’s alright, Hunter. It’s a lot more fun when we eat together anyways!"

    show hiro talking2 at left
    voice audio.hiro_v_agree3d
    hi "Okay, okay! Less talking, more eating!"

    scene cg black with fade
    k "{i}It was so strange to hear Hiro bring up the topic of Hunter and me out of nowhere… Are we that obvious to everyone else?{/i}"
    k "{i}It got me thinking… were we really just waiting for us to confess to each other? {/i}"
    k "{i}But I guess this isn’t the time to be thinking about it. After all, we still have our main fundraising activity to do today.{/i}"
    k "{i}I'm sure I can do a lot today to make Hunter see that his art deserves all the attention it's gonna get.{/i}"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)
    k "{i}After finishing our breakfast, we headed over to the office to speak with Ms. Yuri about today’s activity.{/i}"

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
    play music camping_time loop
    play bgsound birds loop

    show goro_camp at p4_1
    show goro normal1 at p4_1
    show yuri_camp at p4_2
    show yuri normal1 at p4_2
    show keitaro_camp_camera at p4_3
    show keitaro talking1 at p4_3
    show hunter_camp_cap at p4_4
    show hunter normal1 at p4_4
    voice audio.keitaro_v_greeting5a
    k "Good morning, Ms. Yuri and Sir Goro!"

    show yuri talking1 at p4_2
    voice audio.yuri_v_greeting2
    yu "Hello, boys! You’re just in time~ I was just telling Dad here you were about to arrive at any moment."

    hide goro_camp
    hide goro normal1
    show goro2_camp at p4_1
    show goro2 talking3 at p4_1
    voice audio.goro_v_impressed2a
    g "I'm glad to see our scouts being so punctual. It's very responsible."

    show yuri grin1 at p4_2
    voice audio.yuri_v_goro11b
    yu "So, are you guys ready for our little adventure today? "
    yu "All our materials are ready! All we have to do is to go out and hang these posters outside!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_yesmaam1a
    k "You can count on us, Ms. Yuri! We’re all set for the day!"

    show hunter excited1 at p4_4
    voice audio.hunter_v_conjunction2b
    hu "We just got some breakfast too! So, we’ve got enough energy for today! "

    show yuri laugh1 at p4_2
    voice audio.yuri_v_surprised2b
    yu "That’s great! Now, we just have to bring all this stuff to the wagon we’ll be using while we paste the brochures!"

    show goro2 confident2 at p4_1
    voice audio.goro_v_conjunction1a
    g "I’ve brought the wagon out from the shed. It should be right outside the office door."

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_oh3
    k "Oh, Hunter and I can bring these posters outside! Please let us do the carrying."

    show hunter talking1 at p4_4
    voice audio.hunter_v_agree4c3
    hu "Ah, yes. I just remembered Sir Goro and Ms. Yuri were busy printing all night. "

    show yuri compassion3 at p4_2
    voice audio.yuri_v_sad2b
    yu "Aww! Now, aren’t you two just the sweetest?"

    hide hunter_camp_cap
    hide hunter talking1
    show hunter2_camp_cap at p4_4
    show hunter2 talking2 at p4_4
    voice audio.hunter_v_goro1d1
    hu "By the way, sir… I wanted to ask something… "
    hu "Can we really hang these posters outside Camp Buddy? Won’t we get in trouble if we posted them without asking anyone first? "

    show goro2 laugh2 at p4_1
    voice audio.goro_v_laugh2
    g "Haha, that’s a very good question, Mr. Springfield. But I assure you there’s nothing to worry about."
    g "I’ve asked permission from the local government to post our advertisements around the area."

    show yuri talking2 at p4_2
    voice audio.yuri_v_conjunction5a
    yu "My dad has been working so hard to make sure there won’t be any problems with anyone’s fundraising activities. Everything has to go smoothly for us today. "

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at p4_4
    show hunter smile2 at p4_4
    voice audio.hunter_v_isee1
    hu "Oh, I see…"

    show goro2 talking3 at p4_1
    voice audio.goro_v_conjunction3a
    g "I was also given a map of different areas around town where we’re allowed to hang our posters… "
    g "There are, of course, still rules we have to adhere to… but I’ve already discussed them with my daughter, so you won’t have to worry about them for now. "

    show yuri talking1 at p4_2
    voice audio.yuri_v_agree1c
    yu "That’s right~ I’m here to guide you guys while we’re out there~ So, let’s loosen up and have a bit of fun with this, shall we?"

    show keitaro excited1 at p4_3
    voice audio.keitaro_v_compliment1b
    k "That sounds like a plan!"

    show hunter talking4 at p4_4
    voice audio.hunter_v_agree5c1
    hu "Yes, we can do this~"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_rush1
    k "Come on, Hunter! Let’s get these flyers outside!"

    show hunter smile1 at p4_4
    voice audio.hunter_v_agree2b
    hu "Okay!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show hunter_camp_cap at left2
    show hunter talking1 at left2
    show keitaro_camp_camera at right2
    show keitaro normal1 at right2
    voice audio.hunter_v_keitaro1
    hu "Here’s the wagon, Keitaro! We can just load it all on this."

    show keitaro relief4 at right2
    voice audio.keitaro_v_relief4
    k "Ahh, right!~ Phew! There we go!"

    show hunter smile2 at left2
    voice audio.hunter_v_laugh2
    hu "I’m really excited to head out of the camp and paste all these posters!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_hunter4
    k "I’m sure everyone in town will love your work, Hunter."

    show hunter talking1 at left2
    voice audio.hunter_v_really1
    hu "You really think so, Keitaro? I just hope I can help the camp get the recruits it needs with some of my work."

    show keitaro talking2 at right2
    voice audio.keitaro_v_unsure3
    k "And who knows? Maybe your parents might see your work too!"

    hide hunter_camp_cap
    hide hunter talking1
    show hunter2_camp_cap at left2
    show hunter2 worry1 at left2
    voice audio.hunter_v_panic7a2
    hu "A-Ah… Now, I’m getting a little nervous…"

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "Well, don’t be! You know how great your posters turned out! Anyone who’d see them will be impressed!"

    hide hunter2_camp_cap
    hide hunter2 worry1
    show hunter_camp_cap at left2
    show hunter smile1 at left2
    voice audio.hunter_v_gratitude2
    hu "Thanks, Keitaro. I’m glad you think so."

    show keitaro talking3 at right2
    voice audio.keitaro_v_conjunction1b
    k "Anyway, I also brought my camera with me to take pictures along the way. It’s been a while since I last went outside of the camp grounds."

    show hunter amazed1 at left2
    voice audio.hunter_v_compliment2b2
    hu "I think that’s a great idea, Keitaro! This’ll be a great time to take some shots, after all."

    show keitaro_camp_camera at p5_2
    show keitaro surprised1 at p5_2
    show hunter_camp_cap at p5_1
    show hunter surprised1 at p5_1
    with move

    show felix_camp at p5_5
    show felix normal1 at p5_5
    with dissolve

    voice audio.hunter_v_surprised1
    hu "O-Oh, isn’t that Felix?"

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_agree1
    k "Oh, yeah. I haven’t seen him much since the fundraising activities started."

    show hunter confused2 at p5_1
    voice audio.hunter_v_thinking1
    hu "Maybe we should go and ask him what he’s been up to the past few days?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_sure1
    k "Oh, sure~"

    show hunter_camp_cap at left
    show hunter normal1 at left
    show keitaro_camp_camera at center
    show keitaro talking1 at center
    show felix_camp at right
    show felix normal1 at right
    with move

    voice audio.keitaro_v_greeting2
    k "Hello, Felix!"

    show felix talking1 at right
    voice audio.felix_v_greeting3b
    f "Oh. Hello, you two. "

    show hunter confused1 at left
    voice audio.hunter_v_doubt3
    hu "What are you doing here by yourself? Are you on your way to your activity for the campaign? "

    show felix talking1 at right
    voice audio.felix_v_oh3
    f "Oh… I’m afraid… I haven’t done anything for my activity yet…"

    show hunter confused3 at left
    voice audio.hunter_v_confused2
    hu "E-Eh? What do you mean?"

    show felix thinking1 at right
    voice audio.felix_v_thinking1b
    f "Hmm, well I’m not actually sure there’s one I can help with…"

    show felix sigh1 at right
    voice audio.felix_v_sigh1
    f "Seto was pretty excited for his video, but I didn’t think I’d be able to do much there."
    f "Besides, I’m not really sure I understand the situation anyways… Couldn’t the camp just reinvest its money into more profitable stocks?"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at center
    show keitaro2 thinking3 at center
    voice audio.keitaro_v_thinking1
    k "Ummm… I don’t think they have the money for that, Felix."

    show felix surprised4 at right
    voice audio.felix_v_question2
    f "What? You think the camp really doesn’t have its own diverse stock portfolio? I thought everyone had one! You two do, right?"

    show hunter confused2 at left
    voice audio.hunter_v_doubt2
    hu "Umm… I don’t think so…"

    hide keitaro2_camp_camera
    hide keitaro2 thinking3
    show keitaro_camp_camera at center
    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh2
    k "Ahaha… I think you’ve misunderstood, Felix. The camp isn’t really as well funded as you think. There isn’t really any way for them to do something risky like that."
    k "That’s why we have to do all these activities! So we can raise funds and promote the camp for next year!"

    show felix confused1 at right
    voice audio.felix_v_thinking1b
    f "Hmm… I see."

    show felix_camp at p4_4
    show felix confused1 at p4_4
    with move

    show keitaro confused3 at center
    voice audio.keitaro_v_surprised7
    k "Eh? Are you going somewhere, Felix?"

    show felix talking2 at p4_4
    voice audio.felix_v_sympathy1
    f "I think I might have an idea about how to help with the fundraiser now."

    show felix talking3 at p4_4
    voice audio.felix_v_gratitude1b
    f "Thank you guys for all your help!"

    hide felix_camp
    hide felix talking3
    with dissolve

    show hunter_camp_cap at left2
    show hunter confused2 at left2
    show keitaro_camp_camera at right2
    show keitaro thinking2 at right2
    with move

    voice audio.keitaro_v_thinking5a
    k "Hm, where do you think he’s going, Hunter?"

    hide hunter_camp_cap
    hide hunter thinking2
    show hunter2_camp_cap at left2
    show hunter2 thinking1 at left2
    voice audio.hunter_v_unsure3
    hu "I’m not sure, Keitaro… "
    hu "But at any rate, shouldn’t we call Ms. Yuri to tell her everything’s ready, Keitaro? "

    show keitaro panic2 at right2
    voice audio.keitaro_v_aah2
    k "Ah! Of course!"

    scene cg black with fade
    k "{i}After calling, Hunter, Ms. Yuri, and I went ahead and began hauling our wagon filled with Hunter’s posters out of Camp Buddy!{/i}"
    k "{i}It was safe to say we were ready to head out into town!{/i}"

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
    play bgsound birds loop

    show keitaro_camp_camera at left
    show keitaro pain1 at left
    show hunter_camp_cap at center
    show hunter normal1 at center
    show yuri_camp_cap at right
    show yuri normal1 at right
    voice audio.keitaro_v_annoyed3b
    k "Hngh! This cart is so heavy… "

    show hunter talking2 at center
    voice audio.hunter_v_keitaro2
    hu "Oh, do you need my help, Keitaro? "

    show keitaro laugh2 at left
    voice audio.keitaro_v_response4
    k "Haha, it’s fine, Hunter. I was just a little surprised by how much paper could weigh!"
    k "I just hope we’re able to hang all these up by the end of the day!"

    show yuri talking3 at right
    voice audio.yuri_v_counsel3a
    yu "Don’t worry, boys~ You’ll do just fine! Remember, be strong for each other! And for the camp!"

    show yuri fangirl7 at right
    voice audio.yuri_v_counsel6c
    yu "You’ll both be much more in tune with each other’s bodies through group activities like this, you know~"

    hide hunter_camp_cap
    hide hunter talking2
    show hunter2_camp_cap at center
    show hunter2 shy2 at center
    voice audio.hunter_v_err1b1
    hu "Er…"

    hide keitaro_camp_camera
    hide keitaro laugh2
    show keitaro2_camp_camera at left
    show keitaro2 talking2 at left
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway, Ms. Yuri, where should we start?"

    show yuri talking2 at right
    voice audio.yuri_v_conjunction5a
    yu "Well, fortunately there’s quite a lot of public spaces where we can place the posters, according to the map~ "
    yu "Dad had our route all planned out, so we can cover as much ground as possible through the day."

    show yuri talking1 at right
    voice audio.yuri_v_conjunction4
    yu "Actually, it’s big public spaces like malls or parks that have a bulletin board where you can post these kinds of things freely~"
    yu "So, right now, our first destination will be the grocery store down the road! Let’s see how many people we attract there."

    hide keitaro2_camp_camera
    hide keitaro2 talking2
    show keitaro_camp_camera at left
    show keitaro talking1 at left
    voice audio.keitaro_v_okay1
    k "Okay, Ms. Yuri! "

    scene bg_hunterfx
    show fx_hunterfr1 at fx_pos with dissolve
    play music adventure loop
    $ location = location_town

    voice audio.yuri_v_agree3d1
    yu "Alright! I guess we can start posting right around here~ "

    voice audio.keitaro_v_oh4
    k "Oh, there are a lot of other papers here as well. Hopefully, there’s some space left for us~"

    voice audio.hunter_v_keitaro1
    hu "Oh, over here, Keitaro~ Here’s a spot!"

    hide fx_hunterfr1
    show fx_hunterfr2 at fx_pos

    voice audio.keitaro_v_agree5d
    k "There we go! All posted and ready for the world to see!"

    voice audio.keitaro_v_thinking5a
    k "Now, let me just take a picture~"

    play sound camerashot
    voice audio.keitaro_v_laugh4
    k "Hehe! Our first poster~" with flash

    voice audio.hunter_v_agree4b2
    hu "Yeah, I can’t help but be a little proud. "

    voice audio.yuri_v_conjunction5a
    yu "Well, we still have a long day ahead of us, guys! We’ve gotta make sure these posters reach every corner in town! "
    yu "By the end of the day, everyone will know about Camp Buddy! "

    voice audio.yuri_v_thinking1
    yu "And continuing our streak… do I spy another blank spot over there? "

    voice audio.yuri_v_rush2b
    yu "Let’s go, boys!"

    voice audio.keitaro_v_okay1
    k "Okay, Ms. Yuri!"

    hide fx_hunterfr2
    show fx_hunterfr3 at fx_pos

    voice audio.yuri_v_agree3c1
    yu "Alright~ That should be the last one for this street!"
    yu "Are you guys ready for the next area?"

    voice audio.keitaro_v_yesmaam1b
    k "Yes, ma’am!"

    voice audio.hunter_v_doubt2
    hu "U-Umm…"

    voice audio.keitaro_v_hunter4
    k "Oh, what is it, Hunter?"

    voice audio.hunter_v_conjunction4b1
    hu "Well… it’s just… there’s an old lady who’s been following us for quite a while now…"

    hide fx_hunterfr3
    show fx_hunterfr4 at fx_pos

    voice audio.hunter_v_thinking1
    hu "I think she’s checking out our posters… Should we say something…?"

    voice audio.keitaro_v_unsure1
    k "I’m not sure… Maybe we should ask Ms. Yuri…?"

    voice audio.yuri_v_surprised1a
    yu "Ah~ I knew this would happen! She’s interested in the camp! "
    yu "And it’s part of our job to inform her about what we’re posting here!"

    voice audio.yuri_v_relief1
    yu "Thank goodness we brought the brochures! These’ll really help in informing potential recruits about the camp!"

    voice audio.keitaro_v_thinking3
    k "So, should we go and talk to her?"

    voice audio.yuri_v_conjunction6c1
    yu "Yes. The smallest hint of interest from someone could mean a lot out here. Even potential recruitment!"

    voice audio.hunter_v_yuri5
    hu "I… suddenly feel a little nervous, Ms. Yuri…"

    voice audio.yuri_v_confident4b
    yu "Don’t worry, boys. I’ll handle this one! "

    hide fx_hunterfr4
    show fx_hunterfr5 at fx_pos

    voice audio.yuri_v_greeting2
    yu "Why, hello there~ I couldn’t help but notice you looking at our poster here!"

    ol "Oh, please pardon me, I didn’t mean to intrude but… "
    ol "Are you all posting these for that “Boy Toys Musical” across the street?"

    voice audio.yuri_v_disagree4a3
    yu "N-No, ma’am! We’re out here advertising as volunteers from Camp Buddy, a summer-themed adventure camp near this town!"

    voice audio.yuri_v_thinking1
    yu "Would you like a brochure to know more about us?"
    ol "W-What? Summer camp? They still have those nowadays?"

    voice audio.yuri_v_agree1c
    yu "Yes, ma’am! As you can see, I am one of the dedicated scoutmasters in charge of the camp! "
    ol "W-Wait a minute… Camp Buddy…?!"

    voice audio.yuri_v_agree1a
    yu "Yes, ma’am! The wonderful and fun summer-themed adventure camp!"
    ol "Oh! Now, I remember! No wonder it sounded familiar!"

    hide fx_hunterfr5
    show fx_hunterfr6 at fx_pos

    ol "Your camp was all over the news last year! I saw on TV that it was quite the troublesome place."
    ol "I thought you’d closed by now!"

    voice audio.yuri_v_disagree3b2
    yu "Oh no, ma’am! It really wasn't as bad as they said!"

    voice audio.yuri_v_conjunction5a
    yu "As you can see, we’re actually thriving! We have plenty of kind, enthusiastic campers performing all kinds of activities!"

    voice audio.yuri_v_conjunction6c2
    yu "In fact, it was actually our campers who made the poster you’re looking at right now!"
    ol "So, you are an arts and crafts summer camp?"

    voice audio.yuri_v_thinking2
    yu "N-No… Umm…"
    yu "You might have a better idea of what we have to offer from our brochure here~ "

    voice audio.yuri_v_giggle2
    yu "And you might know someone who’s qualified for our camp program next summer as well! "
    ol "Well, I do have a son who is always doing nothing at home… *sigh* He’s always just sitting around the house on his BiPad, that lazy bum! "

    hide fx_hunterfr6
    show fx_hunterfr7 at fx_pos

    voice audio.yuri_v_agree3e2
    yu "Perfect! Being responsible and industrious are just some of the values we teach in our Home Economics Program! "
    yu "You can count on us and our programs to mold your son into being a dependable and resourceful part of the society~! "
    ol "Hmmm, that does sound nice… but how can I be sure your camp is as wonderful as you say it is? "

    voice audio.yuri_v_surprised1b
    yu "Why, if you don’t believe me, just take a look at two of our scouts here~! Working so hard together~ "

    voice audio.yuri_v_giggle1
    yu "Don’t they just look adorable?"
    ol "Oh, why they do~ And that camp uniform makes them look so disciplined and proper! "
    ol "Ah, I can just imagine my son wearing that~"
    ol "With your camp, I may not have to worry about him too much next summer."
    ol "May I ask for one those brochures? I just need some time to think about it."

    voice audio.yuri_v_hereyougo1
    yu "Of course~! Here you go, ma’am! And thank you for your consideration~!"

    hide fx_hunterfr7
    show fx_hunterfr8 at fx_pos

    voice audio.keitaro_v_amazed2
    k "That was great, Ms. Yuri! She sounded really interested!"

    voice audio.hunter_v_agree4c1
    hu "Yeah, Ms. Yuri! How did you do that? You were so persuasive!"

    voice audio.yuri_v_surprised1b
    yu "Oh, it’s really simple, boys! You just have to be polite, and pick up on any cues of the things they might be interested in!"
    yu "Once she mentioned her son not helping around, I already knew what to say to show her how our camp could help her out! "

    voice audio.keitaro_v_amazed1
    k "Wow! With Ms. Yuri taking the lead, we’re gonna get lots of new recruits for sure!"

    voice audio.yuri_v_insult3
    yu "Ah, ah, ah~ Don’t think I’m the one doing all the talking today! You two have to do your part as well!"
    yu "The next time we encounter a curious customer, you’ll be the ones to talk to them!"

    voice audio.hunter_v_panic7c
    hu "A-Ah… Now, I’m really nervous… "

    voice audio.hunter_v_yuri5
    hu "I’m not really used to talking to strangers… "

    voice audio.yuri_v_hunter5a
    yu "You never know until you try, Hunter~ I know that’s something you’ve learned firsthand in camp! "

    voice audio.yuri_v_rush2b
    yu "Let’s head over the next destination shall we, boys? There’s still lots of places to cover!"

    voice audio.keitaro_v_yesmaam1a
    k "Yes, ma’am!"

    hide fx_hunterfr8
    show fx_hunterfr9 at fx_pos

    voice audio.yuri_v_surprised1a
    yu "Ahh~ The national park! It’s been a while since I last visited this place!"

    voice audio.hunter_v_surprised1
    hu "Oh, I’ve never been to the city’s park before… It looks so lively!"

    voice audio.keitaro_v_agree4b
    k "Yeah, Hunter! The air feels so fresh out here too."

    voice audio.hunter_v_agree4e3
    hu "It almost feels like that one time we hiked to the fields."

    voice audio.yuri_v_conjunction5a
    yu "And just behind us are the bulletin boards~! We can freely place our ads here without vandalizing public property."

    voice audio.yuri_v_giggle2
    yu "You boys take care of this area, and I’ll be giving out brochures over here!"

    voice audio.keitaro_v_okay1
    k "Okay, Ms. Yuri! Hunter and I will try to post on all of the boards then~!"

    hide fx_hunterfr9
    show fx_hunterfr10 at fx_pos

    voice audio.keitaro_v_laugh4
    k "There we go! Our posters really stand out from the other stuff on the boards, huh?"

    voice audio.hunter_v_surprised2
    hu "Oh. It does kinda pop out because of the colors."

    voice audio.keitaro_v_laugh1
    k "Hehe! At this rate, I’m sure a lot of the park visitors are gonna notice this! "

    hide fx_hunterfr10
    show fx_hunterfr11 at fx_pos

    sb "Hmm, what do we have here~?"

    voice audio.keitaro_v_oh3
    k "Oh! Someone’s behind you, Hunter."

    hide fx_hunterfr11
    show fx_hunterfr12 at fx_pos

    voice audio.hunter_v_surprised1
    hu "O-Oh!"
    sb "Hey there, cutie! Whatcha doing?"

    voice audio.hunter_v_doubt1
    hu "Umm… I… uhh… "

    hide fx_hunterfr12
    show fx_hunterfr13 at fx_pos

    voice audio.hunter_v_keitaro4
    hu "K-Keitaro… H-Help! I don’t know what to say!"

    voice audio.keitaro_v_encourage1
    k "Just talk like you normally do! You can do it!"

    hide fx_hunterfr13
    show fx_hunterfr14 at fx_pos

    sb "You look nervous. Don’t be shy~ I don’t bite… most of the time."

    voice audio.hunter_v_conjunction4b1
    hu "Ah, right… Well… Umm… "
    hu "W-We’re putting up posters for our camp! Our adventure-themed summer camp!"

    voice audio.hunter_v_thinking2
    hu "Would you like a brochure?"
    sb "Oh, a summer camp? Sure. Those uniforms look kinda sexy anyway, so I’ll take a look."

    voice audio.hunter_v_err1a
    hu "Err... Here you go."

    hide fx_hunterfr14
    show fx_hunterfr15 at fx_pos
    sb "Huh… Camping, nature, and… What’s this? Did I just see the words ‘obstacle course’?! Haha, awesome!"

    voice audio.hunter_v_surprised2
    hu "O-Oh, you’re interested in the obstacle course, sir?"
    sb "Hell yes, I am! I love to show my parkour skills whenever I get the chance!"
    kn "And the name’s Knox, cutie~ You don’t need to call me sir. I’m not a daddy… yet."

    voice audio.hunter_v_greeting1
    hu "N-Nice to meet you, Knox! I’m Hunter!"
    kn "Hunter, nice! I gotta say, you guys are kinda rocking that scout look, and I always did love a man in uniform. "
    kn "Plus, these posters look really professional! You guys must be a pretty big deal~"

    voice audio.hunter_v_gratitude1
    hu "Oh, well thank you! We actually made the poster and the brochure at camp ourselves!"
    kn "Dang, cute and talented! You must have taken a ton of classes and stuff to have such skills!"

    voice audio.hunter_v_conjunction4b1
    hu "Well, umm… not really. I only just learned to explore my art in Camp Buddy. Everyone there really knows how to support each other's interests and hobbies!"
    kn "Oh, yeah? That’s pretty awesome! Sounds like your camp is a neat place!"

    voice audio.hunter_v_agree4b
    hu "It is! Would you be interested in joining next summer?"
    kn "You already had me at all-boys summer camp."
    kn "And y’know, I may be able to round up a handful of hotties who’d give your camp a go and have lots of ‘fun’ in it!"
    kn "With this poster and brochure, and some sweet talking, I’m sure you’ll have lots of dudes heading your way~ "
    kn "Mind if I take a few more of them?"

    voice audio.hunter_v_surprised1
    hu "Oh please do! Here, have a few more copies, so they can each have one of their own too!"
    kn "Sweet! Thanks, dude! I’ll look forward to seeing you again~"
    kn "Gonna go and practice some new tricks now~ Later!"

    voice audio.hunter_v_goodbye2
    hu "Bye!"

    hide fx_hunterfr15
    show fx_hunterfr16 at fx_pos

    voice audio.keitaro_v_amazed2
    k "Whoa, Hunter! You did really great!"

    voice audio.hunter_v_relief4a
    hu "Whew, I hope I wasn’t stuttering too much. I should've prepared more.."

    voice audio.keitaro_v_disagree2
    k "Of course not! That was the first stranger you've had to talk to all by yourself today, but you handled it well."

    hide fx_hunterfr16
    show fx_hunterfr17 at fx_pos

    voice audio.yuri_v_goro11c
    yu "Hey, boys! I saw Hunter talking to a potential recruit just now! How did it go?"

    voice audio.keitaro_v_oh3
    k "Oh, Hunter did really well, Ms. Yuri! The guy we were talking to was really interested in Hunter's work."
    k "He even told us he'd show the poster and brochure for Camp Buddy to a lot of people!"

    voice audio.yuri_v_surprised2b
    yu "Wow! Splendid work, Hunter! I knew you could do it!"

    voice audio.hunter_v_gratitude2
    hu "Thank you so much, Ms. Yuri!"

    voice audio.yuri_v_conjunction5a
    yu "Well, now that this area is over with. Let's head on over to the next one! "

    scene cg black with fade
    k "After hanging enough posters at the park, we wrapped things up and headed to our next destination! "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_day_to_sunset()

    scene bg_hunterfx with fade
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu
    show fx_hunterfr18 at fx_pos

    voice audio.yuri_v_agree3b1
    yu "Alright! I think we’re done with this area too~!"

    voice audio.keitaro_v_relief4
    k "Whew! We’ve been posting a lot! "

    voice audio.hunter_v_agree4a
    hu "Yeah… It looks like we ran out of posters too."

    voice audio.yuri_v_giggle1
    yu "Hihi~ Great job, boys! Just in time for us to get back to camp. It is getting rather late."

    hide fx_hunterfr18
    show fx_hunterfr19 at fx_pos

    hb "Ooh, look at what they’re doing, guys!"
    cb "H-Hey, Jirou! Don’t go pointing at people…! "

    voice audio.hunter_v_keitaro2
    hu "K-Keitaro, I think we have more interested people over there…"

    voice audio.hunter_v_thinking1
    hu "Should I call Ms. Yuri to help handle this?"

    voice audio.keitaro_v_aah1
    k "A-Ahh… maybe I should go and talk to them. I haven’t really spoken to a whole group of customers yet."

    hide fx_hunterfr19
    show fx_hunterfr20 at fx_pos

    voice audio.keitaro_v_greeting1
    k "Oh! Hello there! Are you guys interested in Camp Buddy?"
    hb "Camp what???"

    voice audio.keitaro_v_oh3
    k "Camp Buddy! It’s a scout-themed adventure camp! Would you like to hear more about it?"
    cb "*sigh* What did I tell you about talking with strangers, Jirou?"
    ji "But it looks cool, Avan! Look at those colorful posters they’re putting up!"
    nb "Oh, I know what you guys are talking about! You’re all boy scouts from that summer camp place, right?"
    ji "Boy scouts?! Oh! Does that mean you guys sell cookies? " with vpunch

    voice audio.keitaro_v_aah2
    k "A-Ah… we’re not really selling any of those right now… "
    ji "Aww, that’s too bad! I really wanted to eat something today."
    ha "*sigh*… Didn’t you just eat, like five minutes ago, Jirou?"

    voice audio.keitaro_v_conjunction2b
    k "If you guys want, we actually do have some of our own cookies at our camp! If you visit us, you can see for yourself what we have to offer!"

    voice audio.keitaro_v_laugh4
    k "We have some brochures here for you to check out too!"
    ha "Oh..! Thanks, I guess…"

    hide fx_hunterfr20
    show fx_hunterfr21 at fx_pos
    ji "Ooh! Lemme see! Lemme see!"
    nb "Huh… This brochure looks familiar…"
    nb "Wait. Isn’t Camp Buddy that place that was in the news last year?"
    ha "Yeah, Connor. That does sound familiar now that you mention it… "
    ji "Camp Buddy? What’s that?"
    fb "Oh, you mean ‘Camp Disaster’! The one from the news last year…"
    fb "Oh god! They’re probably forcing you to promote their evil camp against your will! "
    fb "Wah, don’t worry, we’ll save you from that pink-haired demon!"

    voice audio.yuri_v_thinking1
    yu "We won’t deny that our camp has gone through some tough times ever since the media blew an incident out of proportion. "

    voice audio.yuri_v_giggle1
    yu "But we can assure you, things have changed for Camp Buddy this year! It’s a more amazing place than ever before! "

    voice audio.keitaro_v_agree3
    k "Yes, that’s true! I’ve been having a lot of fun ever since I joined and met so many new friends. "
    co "He does look really happy! They must be having a great time in there!"
    fb "The crazy pink-haired lady must be forcing them to smile. Look at her face, she’s gotta be evil!"
    fb "Lemme look at this brochure to see what they’re plotting…"

    hide fx_hunterfr21
    show fx_hunterfr22 at fx_pos
    fb "Wait… what… this looks fun. Is that a volleyball court? Okay, sign me up!"
    ha "Whoa. You changed your mind that fast? We shouldn’t make rash decisions like this, you know."
    ji "Come on, Avan! We don’t have anything to do next summer! Besides, our previous club didn’t end on the best terms anyways…"
    co "Eh? You were in a club before?"
    ha "Ah, you can ignore Jirou! It’s nothing…"
    ha "I’m curious though, does your camp have swimming activities? If so, then I’m interested!"

    voice audio.hunter_v_agree4b
    hu "We do! Our swimming pool at the camp’s obstacle course is pretty big too! "
    fb "Pool? Hear that Avan?"
    fb "I can practice volleyball all day, and you can splash around or whatever!"

    voice audio.yuri_v_kyaa2
    yu "Kyaaaaa~ A swimmer and a volleyball player? I must be dreaming!"
    ha "Umm… Are there other athletes there that we can practice with?"

    voice audio.yuri_v_conjunction6c3
    yu "Of course! At Camp Buddy, we just want you to know that we welcome all sorts of scouts with different talents and passions. Everyone in our camp is a part of one big, colorful family."
    ha "Oh, that's great. Yuuto and I are-"

    voice audio.yuri_v_kyaa1
    yu "Kyaaa! Wait!! Before you go on, can I ask how long have you two known each other? "
    yu "Do you two help each other stretch and exercise a lot? Who’s the top and who’s the bottom between you both?"
    ha "W-Whoa…!"

    voice audio.hunter_v_apology6b2
    hu "Ah! We’re so sorry! Please excuse our scoutmaster."

    voice audio.keitaro_v_laugh2
    k "What our scoutmaster is trying to say is that… everyone in Camp Buddy is like a big family, and we accept everyone no matter what! "

    voice audio.keitaro_v_well1
    k "We’re trying our best to show the world that Camp Buddy is a great place to be!"
    k "That’s why we’re out here promoting! I really want to help the camp stay open so that new scouts can learn and have fun, just like I did!"
    yt "Avan and I sure know how to have ‘fun’! This is gonna be awesome!"
    ha "*sigh* Yuuto. I don’t think that was the kind of help they’re asking for."
    co "What can we do for your camp, anyway? "

    voice audio.hunter_v_conjunction4b1
    hu "Well, the camp is looking for potential recruits. That’s why we’re setting up posters so that we can spread the word. "

    yt "Well, we’re sold! Gimme a pen, and I’ll sign for all of us!"
    ha "Yuuto! Why are you deciding for everyone?"
    yt "Party pooper… Did you hear them say ‘pool’? All you ever wanna do is swim…"
    ha "Umm…"
    co "Hahaha! You’re both so predictable. I guess I might join in too."
    ji "Ooh! Ooh! If Connor’s joining then count me in too!"

    voice audio.keitaro_v_compliment1c
    k "Awesome! We’d love to have you guys in our camp~"

    voice audio.yuri_v_giggle2
    yu "I knew this might happen sooner or later! That’s actually why I have some pre-registration forms with me. You can fill these out to reserve yourselves a spot for the next year!"
    yt "Sweet! But I’m gonna keep an eye on you, pink hair…"
    co "Here are the forms, dude! "
    ha "We’ll be sure to drop by and see what it’s like too!"
    ji "Thanks so much for letting us join!"

    voice audio.yuri_v_goodbye1
    yu "The pleasure’s all ours! I’ll look forward to seeing you boys soon~"

    hide fx_hunterfr22
    show fx_hunterfr23 at fx_pos

    voice audio.hunter_v_amazed2
    hu "Wow, that was four recruits in one go!"

    voice audio.yuri_v_agree1c
    yu "Yes! We pushed way beyond our quota for today!"

    voice audio.yuri_v_giggle1
    yu "But that’s good! The more, the merrier, right?"

    voice audio.yuri_v_conjunction3
    yu "Anyway, I think we should call it a day to save our energy for now! We’ve still got the rest of the week to work, after all!"

    voice audio.hunter_v_agree4c3
    hu "Ah, that’d be great, Ms. Yuri! My legs are feeling kinda tired…"

    voice audio.keitaro_v_laugh1
    k "Haha, and I’m a little hungry too!"

    voice audio.yuri_v_ohdear3
    yu "Oh no, you poor boys! Let’s head back to camp then!"
    yu "You boys did a really great job today~ Hunter’s work for Camp Buddy is really getting around thanks to all this dedication!"

    voice audio.keitaro_v_laugh4
    k "And it really helps that it's so well done too! He got complimented on it a lot today!"

    voice audio.hunter_v_gratitude1
    hu "A-Ah, I really appreciate it, Keitaro, Ms. Yuri! Thank you!"

    voice audio.keitaro_v_ofcourse3
    k "Of course, Hunter! We’re not just helping the camp like this; we’re also helping you see that your art really is something special."
    k "At this rate, your parents might actually change their minds about letting you go to art school! "

    voice audio.hunter_v_laugh1
    hu "Haha, it really would be amazing if it did, Keitaro."

    voice audio.yuri_v_agree3b2
    yu "Alright, scouts! It’s good to hear that you’re fired up, ‘cuz we’re just getting started~"

    voice audio.yuri_v_giggle1
    yu "It’s gonna be a long week! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)


    $ persistent.sx_unlocked.append("Fundraiser Montage")
    play music greatest_memories_electric loop
    scene montage_bg with fade
    show fx_montage1hu with Dissolve(0.25)
    voice audio.keitaro_vsu9b_line1
    k "{i}Just like Ms. Yuri said, over the next few days we got busier than ever! {/i}"
    voice audio.keitaro_vsu9b_line2
    k "{i}The more posters we put up, the more people got curious about what we had to show. {/i}"
    voice audio.keitaro_vsu9b_line3
    k "{i}I was shocked to find out from Ms. Yuri just how many phone calls we were getting!{/i}"
    voice audio.keitaro_vsu9b_line4
    k "{i}I couldn’t believe what we were able to do for the camp in just a short amount of time! {/i}"

    show fx_montage2 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line5
    k "{i}Of course we weren’t the only ones busy during the week!{/i}"
    voice audio.keitaro_vsy10_line5
    k "{i}Hiro and Sir Aiden’s cookie booth was flooded with customers. They kept selling out cookies and kept baking new batches.{/i}"

    show fx_montage3 with Dissolve(0.25)
    voice audio.keitaro_vsy10_line7
    k "{i}Seeing how adorable the cookies were and how good they tasted, it’s no wonder they were a huge hit!{/i}"
    voice audio.keitaro_vsy10_line8
    k "{i}Who knew guys as manly as Hiro and Sir Aiden would be able to pull off something so cute and sweet a treat!{/i}"

    show fx_montage4hun with Dissolve(0.25)
    voice audio.keitaro_vsu9b_line5
    k "{i}Yoichi and Scoutmaster Yoshi really helped us out as well!{/i}"
    voice audio.keitaro_vsu9b_line6
    k "{i}They helped us hang our posters in out of the way areas and handed out brochures while they were going from door to door! {/i}"

    show fx_montage5hun with Dissolve(0.25)
    voice audio.keitaro_vsh10_line7
    k "{i}Apparently, Yoichi had a lot of trouble talking to strangers, which made Scoutmaster Yoshi’s job difficult.{/i}"
    voice audio.keitaro_vsh10_line8
    k "{i}But he eventually got the hang of it, and their door to door was a success too!{/i}"

    show fx_montage6 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line11b
    k "{i}Oh! We also got to watch the virtual tour Natsumi, Seto and Lee were making!{/i}"
    voice audio.keitaro_vsh10_line12
    k "{i}They posted it online, for all of Seto’s followers to see!{/i}"

    show fx_montage7 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line13
    k "{i}The video actually turned out to be hilarious… It wasn’t what I was expecting at all!{/i}"
    voice audio.keitaro_vsh10_line14
    k "{i}I couldn’t believe how popular Seto was online – because of his influence, the video went viral and was shared everywhere!{/i}"

    show fx_montage8 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line17
    k "{i}Sir Goro was genuinely happy – it was the first time I had ever seen him smile like that.{/i}"
    voice audio.keitaro_vsh10_line18
    k "{i}I think that look of pride in his own camp suits him a lot better!{/i}"

    show fx_montage9 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line15
    k "{i}After a week of hard work from all of us, we finally reached our goal!{/i}"
    voice audio.keitaro_vsh10_line16
    k "{i}Everyone was so happy! We all worked together and saved the camp!{/i}"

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
    $ time = timeline_timenight

    jump day30_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
