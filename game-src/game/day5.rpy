label day5:
    $ day = timeline_day05
    $ day_num = "Day 5"
    $ time = timeline_timeday
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_cabin_day with fade
    play music outdoors loop
    play bgsound birds loop

    show natsumi_sleep at p5_1
    show natsumi normal1 at p5_1
    voice audio.natsumi_v_greeting3b
    n "Good morning, everyone!"
    n "I assume you all had a good night’s rest?"

    show keitaro2_sleep at p5_2
    show keitaro2 tired3 at p5_2
    show yoichi_sleep at p5_3
    show yoichi tired1 at p5_3
    show hunter2_sleep at p5_4
    show hunter2 tired1 at p5_4
    show hiro2_sleep at p5_5
    show hiro2 serious1 at p5_5
    with dissolve

    voice audio.yoichi_v_disagree3
    yi "I didn’t."

    show yoichi tired3 at p5_3
    voice audio.yoichi_v_hiro5
    yi "Torch-head was snoring so loud. I could hear it in my sleep."

    show hiro2 tired1 at p5_5
    voice audio.hiro_v_ugh1
    hi "Not today, Wolfboy. I don’t want you ruining my morning. "

    show natsumi_sleep at p6_2
    show natsumi normal1 at p6_2
    show keitaro2_sleep at p6_3
    show keitaro2 tired3 at p6_3
    show yoichi_sleep at p6_4
    show yoichi tired3 at p6_4
    show hunter2_sleep at p6_5
    show hunter2 tired1 at p6_5
    show hiro2_sleep at p6_6
    show hiro2 tired1 at p6_6
    with move

    show yuri_camp_cap at p6_1
    show yuri talking1 at p6_1
    with dissolve

    voice audio.yuri_v_surprised1b
    yu "Oh! Seems like all of you are already awake over here!"

    show keitaro2 compassion3 at p6_3
    voice audio.keitaro_v_yuri1
    k "Good morning, Ms. Yuri."

    show yuri talking5 at p6_1
    voice audio.yuri_v_btw1
    yu "Scoutmaster Yoshinori will not be here today, so I will be taking charge in his place!"

    hide natsumi_sleep
    hide natsumi normal1
    show natsumi2_sleep at p6_2
    show natsumi2 confused2 at p6_2
    voice audio.natsumi_v_worry1
    n "May I ask why he’s absent today, Ms. Yuri?"

    show yuri talking2 at p6_1
    show keitaro2 awkward1 at p6_3
    voice audio.yuri_v_confident4b
    yu "He’s just handling very important matters regarding our camp as of now, but he will be back by tomorrow!"

    show yuri talking1 at p6_1
    voice audio.yuri_v_conjunction2
    yu "Anyway, he asked me to prepare some activities for you all. "
    yu "I want you all to get changed into your uniforms within the next thirty minutes."
    yu "Once everyone’s ready, we’ll have an assembly on the campgrounds."

    show yuri wink2 at p6_1
    voice audio.yuri_v_request2
    yu "Is that clear?"

    hide natsumi2_sleep
    hide matsumi2 confused2
    show natsumi_sleep at p6_2
    show natsumi laugh3 at p6_2
    voice audio.natsumi_v_agree1a
    n "Affirmative, Ms. Yuri!"

    voice audio.yuri_v_goodbye1
    yu "I want to see your cute faces neat and clean before we begin our activity, alright?"

    hide yuri_camp_cap
    hide yuri wink2
    with dissolve

    show natsumi talking2 at p6_2
    voice audio.natsumi_v_agree5a
    n "You heard Ms. Yuri! We have thirty minutes before the activity starts!"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    k "{i}It seems odd that Ms. Yuri would suddenly replace Scoutmaster Yoshi like that...{/i}"
    k "{i}I wonder if it has something to do with what I overheard yesterday...?{/i}"
    k "{i}Could what Taiga have said really been true? I hope not...{/i}"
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
    play music camping_time loop

    show yoichi2_camp at p6_1
    show yoichi2 normal1 at p6_1
    show natsumi_camp at p6_2
    show natsumi normal1 at p6_2
    show keitaro_camp_camera at p6_3
    show keitaro normal1 at p6_3
    show hiro_camp at p6_4
    show hiro normal1 at p6_4
    show hunter_camp_cap at p6_5
    show hunter normal1 at p6_5
    show yuri_camp_cap at p6_6
    show yuri talking1 at p6_6
    voice audio.yuri_v_assemble1
    yu "Is everybody here? Okay, good!"
    yu "Today is a very special day! Does anyone know why that is?"

    show yoichi2 thinking2 at p6_1
    show keitaro serious1 at p6_3
    show hiro serious2 at p6_4
    k "..."
    hi "..."
    yi "..."

    show natsumi confident1 at p6_2
    voice audio.natsumi_v_yuri1
    n "Today is ‘Nature Day’, Scoutmaster Yuri!"

    show yuri smile1 at p6_6
    voice audio.yuri_v_agree1c
    yu "That’s right! "

    hide hiro_camp
    hide hiro serious2
    show hiro2_camp at p6_4
    show hiro2 confused2 at p6_4
    voice audio.hiro_v_panic4
    hi "What the heck is ‘Nature Day’?"

    show yoichi2_camp at p6_1
    show yoichi2 annoyed1 at p6_1
    voice audio.yoichi_v_ignored6
    yi "Probably just some random event she made up as an excuse for an activity."

    show natsumi angry5 at p6_2
    voice audio.natsumi_v_disagree1
    n "Of course not, Yoichi! We celebrated it last summer too, remember?"

    hide hunter_camp_cap
    hide hunter normal1
    show hunter2_camp_cap at p6_5
    show hunter2 thinking1 at p6_5
    voice audio.hunter_v_boastful1
    hu "I think I’ve read it about it in some articles before…"

    show yuri talking1 at p6_6
    show natsumi normal1 at p6_2
    show hunter2 normal1 at p6_5
    voice audio.yuri_v_idea2
    yu "To show our support for ‘Nature Day’, we will be dedicating the next twenty-four hours to environmental-friendly activities!"
    yu "Ranging from maintaining the cleanliness of our surroundings to repopulating our forests!"

    show yuri laugh2 at p6_6
    voice audio.yuri_v_excited2
    yu "Now, isn’t that exciting?!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p6_1
    show yoichi annoyed5 at p6_1
    voice audio.yoichi_v_lame3
    yi "What? No way, I’m doing this! This is so lame!"

    show yoichi annoyed2 at p6_1
    voice audio.yoichi_v_goodbye2
    yi "Catch you all later! I’ma go back to the cabin to get some more sleep."

    show yuri talking5 at p6_6
    voice audio.yuri_v_insult3
    yu "Ah ah ah, Mr. Yukimura!"

    show yuri grin1 at p6_6
    voice audio.yuri_v_giggle1
    yu "I have locked all the cabin doors to make sure everyone equally contributes to this activity."

    hide yoichi_camp
    hide yoichi annoyed2
    show yoichi2_camp at p6_1
    show yoichi2 tired2 at p6_1
    voice audio.yoichi_v_sigh2
    yi "Ugghhh…"

    voice audio.yuri_v_unimpressed1
    yu "There are lots of things to do outdoors! Just use your imagination, Mr. Yukimura. "

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p6_4
    show hiro grin1 at p6_4
    voice audio.hiro_v_hey2
    hi "Hey, this actually sounds fun! We should go plant some seeds! I’ve done a bit of gardening before!"

    show natsumi laugh1 at p6_2
    voice audio.natsumi_v_reportingforduty2
    n "I’ll be in charge of cleaning duty, Ms. Yuri! I’ve been meaning to do a full clean-up of the campgrounds!"

    show yuri smile1 at p6_6
    voice audio.yuri_v_encourage1
    yu "Now that’s what I want to hear, Natsumi and Hiro! I’m glad you're both happy to take part in this activity!"
    yu "Everything related to our love for nature is encouraged in this activity!"

    show yoichi2 angry3 at p6_1
    voice audio.yoichi_v_agree2
    yi "Ugh! This is boring! I’ll just go and hug some trees or whatever!"

    hide yoichi2_camp
    hide yoichi2 angry3
    with dissolve

    show natsumi_camp at p5_1
    show natsumi laugh1 at p5_1
    show keitaro_camp_camera at p5_2
    show keitaro serious1 at p5_2
    show hiro_camp at p5_3
    show hiro grin1 at p5_3
    show hunter2_camp_cap at p5_4
    show hunter2 normal1 at p5_4
    show yuri_camp_cap at p5_5
    show yuri smile1 at p5_5
    with move

    show yuri talking1 at p5_5
    voice audio.yuri_v_keitaro5
    yu "How about you, Keitaro? Have you thought of any activities that may suit your skills or interests?"

    hide keitaro_camp_camera
    hide keitaro serious1
    show keitaro2_camp_camera at p5_2
    show keitaro2 thinking1 at p5_2
    voice audio.keitaro_v_thinking2
    k "Ummm… I want to…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Ummm… I want to…{fast}"
        "Plant seeds and grow a garden!":
            $ nature_hiro = True
            $ score_hiro += 1
            $ working = True
            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at p5_2
            show keitaro talking1 at p5_2
            voice audio.keitaro_v_unsure3
            k "Maybe I can help Hiro plant some seeds!"

            show hiro amazed1 at p5_3
            voice audio.hiro_v_amazed2
            hi "Wow! Really?!"

            show yuri laugh1 at p5_5
            voice audio.yuri_v_impressed1
            yu "Excellent choice, Keitaro!"

            show hiro excited2 at p5_3
            voice audio.hiro_v_idea5
            hi "We can start our own little garden patch here in Camp Buddy."

            hide hiro_camp
            hide hiro excited2
            show hiro2_camp at p5_3
            show hiro2 compassion2 at p5_3
            hi "Is that okay, Ms. Yuri?"

            hide hiro2_camp
            hide hiro2 compassion2
            show hiro_camp at p5_3
            show hiro smile1 at p5_3
            show yuri laugh2 at p5_5
            voice audio.yuri_v_response4b
            yu "Of course! There is nothing better than picking vegetables fresh out of your own garden."

            show yuri talking2 at p5_5
            yu "We have some produce seeds, as well as gardening tools in the shed."

            voice audio.yuri_v_wait2
            yu "Let me just fetch them to get you both started."

            show yuri smile1 at p5_5
            voice audio.yuri_v_goodbye2a
            yu "The rest of you are free to begin your own activity now!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 5.0)
            $ renpy.pause (3.0, hard=True)

            scene bg_campfence_day with fade
            $ time = timeline_timeday
            $ location = location_campsite
            show screen location
            show screen timeline
            show screen quick_menu

            play music autumn_racoon loop
            show hiro_camp at left2
            show hiro excited1 at left2
            show keitaro_camp_camera at right2
            show keitaro normal1 at right2
            voice audio.hiro_v_excited3
            hi "I’ve got the seeds, Keitaro! You ready?!"

            show keitaro compassion2 at right2
            voice audio.keitaro_v_laugh7
            k "You look super excited, Hiro!"

            show hiro amazed2 at left2
            voice audio.hiro_v_agree2e
            hi "Of course! It’s been so long since the last time we did something together! Just the two of us!"

            voice audio.hiro_v_rush3
            hi "Come on, come on! Let’s get started already!"

            show keitaro laugh2 at right2
            voice audio.keitaro_v_sure1
            k "Haha! Alright!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.pause (2.0, hard=True)
            scene cg hiro2_1 with fade
            $ location = location_campsite
            show screen location
            show screen timeline
            show screen quick_menu
            play music autumn_racoon_slow loop

            voice audio.hiro_vs12a_line1
            hi "Isn’t this fun, Keitaro?"

            voice audio.hiro_vs12a_line2
            hi "You and I get to go gardening, just like the good ol’ days."

            show cg hiro2_2 with Dissolve(0.25)
            voice audio.keitaro_vs12a_line1
            k "Oh yeah! We used to do this before! "

            show cg hiro2_3 with Dissolve(0.25)
            voice audio.hiro_vs12a_line3
            hi "I remember you used to pass by my place after school to give me and my mom a helping hand."

            voice audio.hiro_vs12a_line4
            hi "She was always so happy whenever you dropped by."

            show cg hiro2_4 with Dissolve(0.25)
            voice audio.keitaro_vs12a_line2
            k "I’ve always loved coming over to your place."

            voice audio.keitaro_vs12a_line3
            k "Your mom is so sweet and kind!"

            voice audio.keitaro_vs12a_line4
            k "She always served us snacks! Not to mention that she always gives me flowers from her garden."

            show cg hiro2_5 with Dissolve(0.25)
            voice audio.hiro_vs12a_line5
            hi "She always liked you, you know."

            voice audio.hiro_vs12a_line6
            hi "You were the only one that she lets me play with!"

            voice audio.keitaro_vs12a_line5
            k "Speaking of your mom, how is she doing?"

            voice audio.hiro_vs12a_line7
            hi "She’s sick as always. But don’t worry! She manages her health very well."

            show cg hiro2_6 with Dissolve(0.25)
            voice audio.keitaro_vs12a_line6
            k "I can’t help but worry sometimes about her, knowing that she has a condition."

            show cg hiro2_7 with Dissolve(0.25)
            voice audio.hiro_vs12a_line8
            hi "I told you, don’t worry about her! She’s strong enough that she even joined me on my way here to Camp Buddy before."

            show cg hiro2_8 with Dissolve(0.25)
            voice audio.keitaro_vs12a_line7
            k "Oh! So that’s why you didn’t get lost on your way here."

            voice audio.keitaro_vs12a_line8
            k "But in her condition, you shouldn’t have let your mom send you."

            voice audio.hiro_vs12a_line9
            hi "I know, I know. She was the one who insisted that she would go with me…"

            show cg hiro2_9 with Dissolve(0.25)
            voice audio.hiro_vs12a_line10
            hi "Too bad she couldn’t stay longer enough to meet you again…"

            show cg hiro2_10 with Dissolve(0.25)
            voice audio.keitaro_vs12a_line9
            k "I just realized… If you’re here in Camp Buddy, then who is taking care of her?"

            show cg hiro2_11 with Dissolve(0.25)
            voice audio.hiro_vs12a_line11
            hi "Well, I have my cousin, who is also a nurse, taking care of her for a while."

            show cg hiro2_10 with Dissolve(0.25)
            voice audio.keitaro_vs12a_line10
            k "Oh, I see…"

            voice audio.keitaro_vs12a_line11
            k "But, wouldn’t it be better if you were the one with her?"

            show cg hiro2_12 with Dissolve(0.25)
            voice audio.hiro_vs12a_line12
            hi "Then that would mean we won’t get to spend a nice vacation together."

            show cg hiro2_13 with Dissolve(0.25)
            voice audio.keitaro_vs12a_line12
            k "But I can always come over to your place!"

            show cg hiro2_12 with Dissolve(0.25)
            voice audio.hiro_vs12a_line13
            hi "I was very sad ever since you stopped dropping by."

            show cg hiro2_14 with Dissolve(0.25)
            voice audio.hiro_vs12a_line14
            hi "That’s why I’m really happy now that I get to spend time with you here."

            show cg hiro2_15 with Dissolve(0.25)
            voice audio.keitaro_vs12a_line13
            k "I’m sorry, Hiro… I wish I could somehow make up for it."

            show cg hiro2_16 with Dissolve(0.25)
            voice audio.hiro_vs12a_line15
            hi "Hmmm… How about this?!"

            show cg hiro2_17 with Dissolve(0.25)
            voice audio.hiro_vs12a_line16
            hi "Once we finish this summer camp, promise me you’ll spend time with me and my mom again, like we used to!"

            show cg hiro2_18 with Dissolve(0.25)
            voice audio.keitaro_vs12a_line14
            k "Oh… Hiro…"

            show cg_fade
            show fx_hiro2 at fx_pos with dissolve

            voice audio.keitaro_vs12a_line15
            k "Okay, I promise! "

            voice audio.hiro_vs12a_line18
            hi "Oh, boy! I’m sure mom will be so happy to know that."

            scene cg black with fade
            k "{i}Having that conversation with Hiro reminded me how much he’s been going through.{/i}"
            k "{i}Mrs. Akiba has been weak and sickly for as long as I can remember.{/i}"
            k "{i}Hiro was the only one who was constantly taking care of her…{/i}"
            k "{i}And to think he would ask me out to a summer vacation despite his mom’s condition must only mean that I’ve missed out on a lot of things I should’ve done for him as a friend.{/i}"
            k "{i}I guess he really does enjoy my company…{/i}"
            k "{i}I have to do my best to keep the promise I made to him.{/i}"
        "Take photos of nature.":
            $ nature_hunter = True
            $ score_hunter += 1
            $ working = True
            show keitaro2 confused2 at p5_2
            voice audio.keitaro_v_yuri3
            k "Ms. Yuri, is it okay walk around and take some photos of nature?"

            show yuri smile1 at p5_5
            voice audio.yuri_v_amazed1
            yu "What a creative idea, Keitaro!"

            show yuri talking5 at p5_5
            yu "Nature photography is a very fulfilling and amusing hobby!"

            show yuri relief1 at p5_5
            voice audio.yuri_v_encourage3
            yu "It’s only natural for you to capture or record the interesting things you find in nature, right?"

            hide keitaro2_camp_camera
            hide keitaro2 confused2
            show keitaro_camp_camera at p5_2
            show keitaro smile1 at p5_2
            voice audio.keitaro_v_agree1
            k "Yes, Ms. Yuri!"

            show yuri normal1 at p5_5
            voice audio.yuri_v_goodbye2a
            yu "Okay, run along now Keitaro, while it’s still sunny."

            show yuri compassion2 at p5_5
            voice audio.yuri_v_goodbye3a
            yu "Just be careful! Don’t wander off too far, okay?"

            voice audio.keitaro_v_gratitude1
            k "Thank you, Ms. Yuri!"

            show yuri talking1 at p5_5
            voice audio.yuri_v_goodbye1
            yu "The rest of you are free to begin the activity now!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.pause (2.0, hard=True)
            scene bg_forestday with fade
            $ location = location_forest
            show screen location
            show screen timeline
            show screen quick_menu
            play music outdoors loop

            show keitaro_camp_camera at center
            show keitaro wink2 at center
            voice audio.keitaro_v_saycheese3
            k "And..."

            show keitaro talking1 at center
            play sound camerashot
            with flash

            voice audio.keitaro_v_okay1
            k "There we go!"


            show keitaro confused2 at center
            voice audio.keitaro_v_letssee1
            k "Let’s see what else I can snap a shot of…"

            show keitaro surprised1 at center
            voice audio.keitaro_v_oh3
            k "Oh. Someone’s sitting by that tree over there…"

            show keitaro_camp_camera at p6_6
            show keitaro surprised1 at p6_6
            with move

            show hunter2_camp_cap at p6_1
            show hunter2 thinking1 at p6_1
            with dissolve

            hide keitaro_camp_camera
            hide keitaro surprised1
            show keitaro2_camp_camera at p6_6
            show keitaro2 confused2 at p6_6
            voice audio.keitaro_v_surprised5
            k "Wait... Is that…? Hunter?"
            k "He looks like he’s busy with something."

            hide keitaro2_camp_camera
            hide keitaro2 confused2
            show keitaro_camp_camera at p6_6
            show keitaro talking1 at p6_6
            voice audio.keitaro_v_unsure2
            k "Maybe I should go check out what he’s up to!"

            show hunter2_camp_cap at left2
            show hunter2 thinking1 at left2
            show keitaro_camp_camera at right2
            show keitaro smile1 at right2
            with move

            voice audio.keitaro_v_hunter2
            k "Hi, Hunter!"

            show hunter2 talking1 at left2
            voice audio.hunter_v_keitaro2
            hu "Oh, Keitaro?"

            hide keitaro_camp_camera
            hide keitaro smile1
            show keitaro2_camp_camera at right2
            show keitaro2 confused1 at right2
            voice audio.keitaro_v_thinking1
            k "What are you doing?"

            show hunter2 compassion2 at left2
            voice audio.hunter_v_conjunction2c
            hu "I-I’m doing our activity for ‘Nature Day’…"

            hide keitaro2_camp_camera
            hide keitaro2 confused1
            show keitaro_camp_camera at right2
            show keitaro surprised2 at right2
            voice audio.keitaro_v_oh8
            k "Really? What are you…? Oh!"

            scene cg hunter2_1 with fade
            play music fireside_fast loop
            voice audio.keitaro_vs12b_line1
            k "Wow! You drew that?! That looks amazing!"

            show cg hunter2_2 with Dissolve(0.25)
            voice audio.hunter_vs12b_line1
            hu "Really…? T-Thanks… But it’s just a sketch…"

            show cg hunter2_7 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line2
            k "A sketch? It looks complete to me already!"

            voice audio.keitaro_vs12b_line3
            k "That looks super cool! I didn’t know you could draw!"

            show cg hunter2_3 with Dissolve(0.25)
            voice audio.hunter_vs12b_line2
            hu "Well… Aside from reading, drawing is one of my favorite hobbies."

            show cg hunter2_4 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line4
            k "How come you didn’t tell me before that you draw?!"

            show cg hunter2_5 with Dissolve(0.25)
            voice audio.hunter_vs12b_line3
            hu "I wanted to show you my drawing last night."

            show cg hunter2_6 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line5
            k "Oh yeah! You suddenly disappeared last night!"

            show cg hunter2_8 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line6
            k "I knew I was forgetting something last night!"

            voice audio.keitaro_vs12b_line7
            k "I’m sorry about that! Everyone just suddenly barged in!"

            show cg hunter2_9 with Dissolve(0.25)
            voice audio.hunter_vs12b_line4
            hu "It’s alright. I wanted to show it to you privately anyway…"

            show cg hunter2_10 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line8
            k "Are you shy to show it to everyone?"

            voice audio.keitaro_vs12b_line9
            k "I mean it’s really amazing what you can do."

            show cg hunter2_11 with Dissolve(0.25)
            voice audio.hunter_vs12b_line5
            hu "I… don’t want to."

            voice audio.hunter_vs12b_line6
            hu "They might not be as interested as you are."

            show cg hunter2_12 with Dissolve(0.25)
            voice audio.hunter_vs12b_line7
            hu "But I knew you’d be interested since you like taking pictures."

            show cg hunter2_13 with Dissolve(0.25)
            voice audio.hunter_vs12b_line8
            hu "It’s almost the same thing, I think."

            show cg hunter2_14 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line10
            k "But drawing something with your own hands takes more skill than just taking pictures of things already there!"

            voice audio.keitaro_vs12b_line11
            k "You know, you might even earn a badge with that skill!"

            show cg hunter2_15 with Dissolve(0.25)
            voice audio.hunter_vs12b_line9
            hu "You really think so…?"

            show cg hunter2_16 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line12
            k "Yeah! I’m sure if everyone finds out how good you are at drawing, they’d be so impressed!"

            voice audio.keitaro_vs12b_line13
            k "Aww! I wish I knew how to draw like this too!"

            show cg_fade
            show fx_hunter2 at fx_pos
            with dissolve

            voice audio.hunter_vs12b_line10
            hu "I-It’s not that difficult, Keitaro...!"

            voice audio.hunter_vs12b_line11
            hu "If y-you want, I can teach you how...!"

            voice audio.hunter_vs12b_line12
            hu "A-And, I have more sketches to show you back at the cabin that you might like!"

            voice audio.hunter_vs12b_line13
            hu "Oh! And I can try drawing your face too if you’d like me to!"

            voice audio.hunter_vs12b_line14
            hu "It won’t take long!"

            voice audio.keitaro_vs12b_line14
            k "Hahaha! Take it easy, Hunter!"

            voice audio.hunter_vs12b_line15
            hu "Ah! I’m sorry! I just got really excited!"

            hide cg_fade
            hide fx_hunter2
            with dissolve

            show cg hunter2_17 with Dissolve(0.25)
            voice audio.hunter_vs12b_line16
            hu "It’s just that I really don’t know anyone who appreciates the things I can do..."

            show cg hunter2_18 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line15
            k "That’s why I’m here, Hunter!"

            show cg hunter2_19 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line16
            k "I’m your friend! Don’t forget that no matter what!"

            show cg hunter2_20 with Dissolve(0.25)
            voice audio.hunter_vs12b_line17
            hu "Ah...!"

            show cg hunter2_21 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line17
            k "Show me your drawings again when we get the chance, alright?"

            show cg hunter2_22 with Dissolve(0.25)
            voice audio.hunter_vs12b_line18
            hu "I promise I’ll draw a good portrait of you, one of these days!"

            show cg hunter2_23 with Dissolve(0.25)
            voice audio.keitaro_vs12b_line18
            k "Eh? You don’t have to! Hahaha!"

            scene cg black with fade
            k "{i}It was the first time I saw Hunter being that excited.{/i}"
            k "{i}He’s actually really fun to be with! {/i}"
            k "{i}Seeing his cheerful side is a lot cuter than I thought.{/i}"
            k "{i}I guess he really just needs some time to get to know people.{/i}"
            k "{i}I hope he learns to be open to everyone else as he was just now.{/i}"
        "Explore the woods!":
            $ nature_yoichi = True
            $ score_yoichi += 1
            $ working = True
            show keitaro2 confused2 at p5_2
            voice audio.keitaro_v_yuri3
            k "Ms. Yuri, is it okay if I explore the woods?"

            show yuri smile1 at p5_5
            voice audio.yuri_v_impressed3a
            yu "What an adventurous choice!"

            show yuri talking3 at p5_5
            voice audio.yuri_v_goodbye3a
            yu "I’ll let you explore as long as you make sure that you won’t wander off too far!"

            show yuri talking4 at p5_5
            voice audio.yuri_v_goodbye2b
            yu "You should catch up with Mr. Yukimura for some company as well!"

            hide keitaro2_camp_camera
            hide keitaro2 confused2
            show keitaro_camp_camera at p5_2
            show keitaro talking2 at p5_2
            voice audio.keitaro_v_agree1
            k "Yes, Ms. Yuri!"

            show yuri smile1 at p5_5
            voice audio.yuri_v_goodbye1
            yu "The rest of you are free to begin the activity now!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.pause (2.0, hard=True)
            scene bg_forestday with fade
            $ location = location_forest
            show screen location
            show screen timeline
            show screen quick_menu
            play music spring_bunny loop

            show keitaro2_camp_camera at center
            show keitaro2 confused1 at center
            voice audio.keitaro_v_thinking1
            k "Hmm... Now which way did Yoichi go?"

            show keitaro2 awkward1 at center
            k "I should be more careful. I don’t want to get lost like last time."

            play sound grassrustle
            mys "*rustle rustle*"

            hide keitaro2_camp_camera
            hide keitaro2 awkward1
            show keitaro_camp_camera at center
            show keitaro awkward2 at center
            voice audio.keitaro_v_surprised6
            k "Huh? Something is moving in that bush over there…"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            voice audio.keitaro_v_yoichi6
            k "Yoichi? Is that you?"

            show cg_fade
            show fx_yoichi2 at fx_pos
            with dissolve

            play music winter_wolf
            voice audio.yuki_v_growl1
            mys "Grrrrr!!"

            voice audio.keitaro_vs12c_line1
            k "W-Wah!!"

            voice audio.yuki_v_bark2
            mys "*bark* *bark*"

            voice audio.keitaro_vs12c_line2
            k "S-Stay calm, Keitaro. If you don’t move, it won’t bite you."

            voice audio.yuki_v_growl1
            mys "Grrr…"

            voice audio.keitaro_vs12c_line3
            k "G-Good dog, nice dog…"

            voice audio.keitaro_vs12c_line4
            k "D-Don’t hurt me, please."

            voice audio.keitaro_vs12c_line5
            k "I swear I'm not delicious!"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            play sound dogwhistle
            $ renpy.pause (1.0, hard=True)
            scene cg yoichi2_1 with fade
            play music fireside loop

            voice audio.yoichi_vs12c_line1
            yi "Aww, who’s a good girl? Who’s a good girl? Yes. You are!"

            voice audio.keitaro_vs12c_line6
            k "Y-Yoichi...?!"

            show cg yoichi2_2 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line2
            yi "Why the hell are you here?"

            show cg yoichi2_3 with Dissolve(0.25)
            voice audio.keitaro_vs12c_line7
            k "I was looking for you so we could explore together…"

            show cg yoichi2_4 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line3
            yi "It’s dangerous here."

            voice audio.yoichi_vs12c_line4
            yi "You should’ve told me before that you were gonna go here."

            show cg yoichi2_5 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line5
            yi "What if I weren’t here? This dog would’ve attacked you."

            show cg yoichi2_6 with Dissolve(0.25)
            voice audio.keitaro_vs12c_line8
            k "Yoichi… Are you…?"

            show cg yoichi2_7 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line6
            yi "Don’t get the wrong idea! I’m not worried about you!"

            show cg yoichi2_8 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line7
            yi "I’m worried that the scoutmasters will hurt my dog if she ever bites anyone."

            show cg yoichi2_9 with Dissolve(0.25)
            voice audio.keitaro_vs12c_line9
            k "That’s your dog?!"

            show cg yoichi2_10 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line8
            yi "Yeah, her name is Yuki. Pretty, isn’t she?"

            voice audio.keitaro_vs12c_line10
            k "Why isn’t she in the camp with us?"

            show cg yoichi2_11 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line9
            yi "That stupid Yoshinori wouldn’t allow me to keep Yuki there anymore just because she bit someone last year. "

            show cg yoichi2_12 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line10
            yi "She was just trying to protect me! Isn’t that right, Yuki?"

            show cg yoichi2_13 with Dissolve(0.25)
            voice audio.keitaro_vs12c_line11
            k "Well, she almost attacked me too…"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show cg yoichi2_14 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line11
            yi "She’s just not used to seeing new people, alright?!" with vpunch

            voice audio.yoichi_vs12c_line12
            yi "You don’t understand how hard it is to be alone!!!"

            play music winter_wolf_slow fadein 2.0 loop

            show cg yoichi2_15 with Dissolve(0.25)
            voice audio.keitaro_vs12c_line12
            k "I’m sorry, I didn’t mean to say that…"

            show cg yoichi2_16 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line13
            yi "*sigh*"

            voice audio.keitaro_vs12c_line13
            k "..."

            show cg yoichi2_17 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line14
            yi "I get why she’d attack people like that…"

            voice audio.yoichi_vs12c_line15
            yi "Hated by everyone... Feared by everyone… "

            show cg yoichi2_18 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line16
            yi "…Abandoned."

            show cg yoichi2_19 with Dissolve(0.25)
            voice audio.keitaro_vs12c_line14
            k "Yoichi...?"

            show cg yoichi2_20 with Dissolve(0.25)
            voice audio.yoichi_vs12c_line17
            yi "Psh! No one knows what Yuki has been through!!!"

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

            show keitaro2_camp_camera at left
            show keitaro2 sad1 at left
            show yuki_normal at center
            show yuki normal at center
            show yoichi_camp at right
            show yoichi normal1 at right

            voice audio.keitaro_vs12c_line15
            k "..."

            show keitaro2 sad2 at left
            voice audio.keitaro_vs12c_line16
            k "Yoichi… Was Yuki… a stray dog?"

            hide yoichi_camp
            hide yoichi normal1
            show yoichi2_camp at right
            show yoichi2 sigh1 at right
            voice audio.yoichi_vs12c_line18
            yi "*sigh*"

            hide yoichi2_camp
            hide yoichi2 sigh1
            show yoichi_camp at right
            show yoichi sad2 at right
            voice audio.yoichi_vs12c_line19
            yi "Go, Yuki. Scram, before someone else sees you! I’ll go back to you back as soon as I can, okay?"

            voice audio.yuki_v_bark1
            hide yuki_normal
            hide yuki normal
            with dissolve

            show keitaro2_camp_camera at left2
            show keitaro2 sad2 at left2
            show yoichi_camp at right2
            show yoichi sad2 at right2
            with move

            k "..."

            hide yoichi_camp
            hide yoichi sad2
            show yoichi2_camp at right2
            show yoichi2 awkward2 at right2
            show keitaro2 sad3 at left2
            voice audio.yoichi_vs12c_line20
            yi "I found her lying on the streets long ago."

            voice audio.yoichi_vs12c_line21
            yi "Cold, hungry, and alone."

            show yoichi2 angry2 at right2
            voice audio.yoichi_vs12c_line22
            yi "I could never forgive the person who made her feel like that."

            hide yoichi2_camp
            hide yoichi2 angry2
            show yoichi_camp at right2
            show yoichi angry1 at right2
            show keitaro2 sad1 at left2
            voice audio.yoichi_vs12c_line23
            yi "And you, Keitaro!"

            voice audio.yoichi_vs12c_line24
            yi "Don’t you dare tell anyone about Yuki and everything I just told you; or else I’m really gonna kick your butt!"

            hide keitaro2_camp_camera
            hide keitaro2 sad1
            show keitaro_camp_camera at left2
            show keitaro panic1 at left2
            voice audio.keitaro_vs12c_line17
            k "R-Right! I won’t tell a soul!"

            show yoichi talking4 at right2
            voice audio.yoichi_vs12c_line25
            yi "Good! Now come with me, and I’ll show you around."

            show yoichi talking5 at right2
            voice audio.yoichi_vs12c_line26
            yi "I know these parts of the woods like my own backyard."

            scene cg black with fade
            k "{i}I was surprised to see that Yoichi had a soft spot for animals.{/i}"
            k "{i}But I’m more surprised by how he defended Yuki… {/i}"
            k "{i}It seemed as if he wasn’t just talking about Yuki…{/i}"
        "Help in cleaning the environment!":
            $ nature_natsumi = True
            $ score_natsumi += 1
            $ working = True
            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at p5_2
            show keitaro surprised1 at p5_2
            voice audio.keitaro_v_oh3
            k "Oh! Can I help Natsumi with cleaning duty?"

            show yuri laugh1 at p5_5
            voice audio.yuri_v_compassion1a
            yu "Oooh! That’s very helpful of you, Keitaro!"

            show yuri normal1 at p5_5
            yu "You don’t mind, right, Mr. Hamasaki?"

            show natsumi talking1 at p5_1
            voice audio.natsumi_v_agree4a
            n "Of course! I’d love to have Keitaro as a helping hand!"

            show yuri relief2 at p5_5
            voice audio.yuri_v_encourage2
            yu "Cleanliness is a very important practice for a healthy environment."

            show yuri talking2 at p5_5
            yu "You know where our cleaning supplies are located, right, Natsumi?"

            voice audio.yuri_v_goodbye2b
            yu "You can ask Keitaro to help you bring them out then."

            show natsumi grin1 at p5_1
            voice audio.natsumi_v_agree1a
            n "Affirmative!"

            show yuri smile1 at p5_5
            voice audio.yuri_v_goodbye1
            yu "The rest of you are free to begin the activity now!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.pause (2.0, hard=True)
            scene bg_campsiteday with fade
            $ location = location_campsite
            show screen location
            show screen timeline
            show screen quick_menu
            play music summer_beetle loop

            show natsumi_camp at left2
            show natsumi normal1 at left2
            show keitaro_camp_camera at right2
            show keitaro normal1 at right2
            voice audio.natsumi_v_keitaro1
            n "Keitaro, here’s your broomstick. Let’s start sweeping the campgrounds."

            show keitaro smile1 at right2
            voice audio.keitaro_v_okay1
            k "Okay, Natsumi!"

            scene cg black with fade
            k "{i}Natsumi was so occupied with cleaning up that I didn’t get a chance to talk with him that much…{/i}"
            k "{i}I guess he really wanted to finish our task first.{/i}"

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
            show natsumi2_camp at left2
            show natsumi2 thinking1 at left2
            show keitaro_camp_camera at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_natsumi3
            k "Okay! That’s about all of it, Natsumi!"

            show keitaro compassion2 at right2
            k "The entire place is spotless!"

            show natsumi2 confused3 at left2
            hide keitaro_camp_camera
            hide keitaro compassion2
            show keitaro2_camp_camera at right2
            show keitaro2 awkward1 at right2
            voice audio.natsumi_v_doubt1
            n "I-Is it…?"

            show cg_fade
            show fx_natsumi21 at fx_pos
            with dissolve

            voice audio.natsumi_vs12d_line1
            n "Ah! There are plenty of fallen leaves over there!"

            play sound sweep
            voice audio.natsumi_vs12d_line2
            n "There we go! Good as new!"

            show fx_natsumi22 at fx_pos with dissolve
            voice audio.natsumi_vs12d_line3
            n "Ah! Somebody littered on the pathwalk!"

            play sound sweep
            n "*sweep* *sweep*"

            voice audio.natsumi_vs12d_line4
            n "There we go! NOW it’s good as new!"

            show fx_natsumi23 at fx_pos with dissolve
            voice audio.natsumi_vs12d_line5
            n "Where did all that dirt come from? I thought I cleaned that place already."

            play sound sweep
            n "*sweep* *sweep*"

            show fx_natsumi21 at fx_pos with dissolve
            voice audio.natsumi_vs12d_line6
            n "Ah! I missed a spot here!"

            voice audio.keitaro_vs12d_line1
            k "Umm…"

            voice audio.keitaro_vs12d_line2
            k "Natsumi, I think everything’s clean enough."

            voice audio.natsumi_vs12d_line7
            n "Oh, hmm... I guess you’re right! Time to segregate all this garbage!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.pause (1.0, hard=True)
            scene cg natsumi2_1 with fade
            $ location = location_campsite
            show screen location
            show screen timeline
            show screen quick_menu
            play music summer_beetle_slow loop

            voice audio.natsumi_vs12d_line8
            n "So the plastic materials go here…"

            show cg natsumi2_2 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line9
            n "Dried leaves over there…"

            show cg natsumi2_3 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line10
            n "I shouldn’t put paper and cans together in one bag…"

            show cg natsumi2_4 with Dissolve(0.25)
            voice audio.keitaro_vs12d_line3
            k "Natsumi? I think we should just separate it by biodegradation category."

            show cg natsumi2_5 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line11
            n "Oh! But wouldn’t the other materials be useful for recycling?"

            show cg natsumi2_6 with Dissolve(0.25)
            voice audio.keitaro_vs12d_line4
            k "{i}(Seems that Natsumi is used to organizing things in a more specific level.){/i}"

            show cg natsumi2_7 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line12
            n "There! Everything’s looking perfect!"

            show cg natsumi2_8 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line13
            n "Thanks for helping me out with cleaning duty, Keitaro."

            show cg natsumi2_9 with Dissolve(0.25)
            voice audio.keitaro_vs12d_line5
            k "No problem, Natsumi!"

            show cg natsumi2_10 with Dissolve(0.25)
            voice audio.keitaro_vs12d_line6
            k "Umm... Is it okay if I ask you something?"

            show cg natsumi2_11 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line14
            n "What is it, Keitaro?"

            show cg natsumi2_10 with Dissolve(0.25)
            voice audio.keitaro_vs12d_line7
            k "I just noticed that you usually try to make things as perfect as possible."

            show cg natsumi2_12 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line15
            n "Ah! It’s expected of me to perform my tasks with minimal mistakes!"

            show cg natsumi2_13 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line16
            n "I can’t let Scoutmaster Yoshi down; especially that he always calls me the ‘best’ in front of everyone."

            show cg natsumi2_14 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line17
            n "I still can’t forget how I failed the activity the other day."

            show cg natsumi2_15 with Dissolve(0.25)
            voice audio.keitaro_vs12d_line8
            k "Eh? But that wasn’t your fault!"

            show cg natsumi2_16 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line18
            n "The scoutmasters are expecting great things from me."

            voice audio.natsumi_vs12d_line19
            n "I have to do my best at all times and set a perfect example for the other scouts to follow!"

            show cg natsumi2_17 with Dissolve(0.25)
            voice audio.keitaro_vs12d_line9
            k "Aren’t you stressed with all that pressure put on to you?"

            show cg natsumi2_18 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line20
            n "Oh, don’t worry about me! I can handle it!"

            voice audio.natsumi_vs12d_line21
            n "It’s the least I can do for the recognition the scoutmasters have given me!"

            show cg natsumi2_19 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line22
            n "It feels so rewarding to get remarked for the good things that I do!"

            voice audio.natsumi_vs12d_line23
            n "And what’s more, I get to be useful to everyone! That’s a huge fulfilment in my part!"

            show cg natsumi2_20 with Dissolve(0.25)
            voice audio.keitaro_vs12d_line10
            k "But you don’t have to be so strict on yourself."

            voice audio.keitaro_vs12d_line11
            k "You need to take care of yourself too..."

            show cg natsumi2_21 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line24
            n "Awww… That’s really nice of you, Keitaro!"

            voice audio.natsumi_vs12d_line25
            n "I think that’s what makes you really adorable!"

            show cg natsumi2_22 with Dissolve(0.25)
            voice audio.keitaro_vs12d_line12
            k "A-Adorable...?"

            show cg natsumi2_23 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line26
            n "I appreciate your concern for me, Keitaro."

            show cg natsumi2_24 with Dissolve(0.25)
            voice audio.natsumi_vs12d_line27
            n "I promise you that I won’t overwork myself!"

            scene cg black with fade
            k "{i}It really bothered me how pressured Natsumi was into looking perfect in everybody’s eyes.{/i}"
            k "{i}I’m worried that the time will come where he can’t handle all the expectations set on him.{/i}"
            k "{i}But at least I’ve got the chance to spend time with him and know him better.{/i}"
            k "{i}He even called me adorable…{/i}"
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    k "{i}And with that, today’s activity reached its conclusion…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.pause (1.0, hard=True)
    $ time_transition_day_to_sunset()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsite_sunset
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show yuri_camp_cap at center
    show yuri talking1 at center
    voice audio.yuri_v_impressed3c
    yu "Congratulations, everyone! Our ‘Camp Buddy: Nature Day’ is a success! "

    voice audio.yuri_v_celebrate2
    yu "I’m so proud that all of you worked hard to take this activity seriously!"

    show yuri laugh1 at center
    voice audio.yuri_v_natsumi1
    yu "Mr. Hamasaki did a great job cleaning the campgrounds!"

    voice audio.yuri_v_hiro1
    yu "We also have a new vegetable garden patch right beside the cafeteria, thanks to Mr. Akiba!"

    voice audio.yuri_v_giggle2
    yu "I also have to give credit to our campers like Mr. Springfield and Mr. Yukimura who expressed their appreciation of nature through different ways!"

    show yuri normal1 at center
    voice audio.yuri_v_keitaro1
    yu "Mr. Nagame, you also did an excellent job as a helping hand for your friends!"

    show yuri laugh1 at center
    voice audio.yuri_v_relief1
    yu "I’m so glad to hear that you all had fun!"

    voice audio.yuri_v_goodbye2b
    yu "Now, all of you please go wash up then proceed to the mess hall for dinner, okay?"

    hide yuri_camp_cap
    hide yuri laugh1
    with dissolve

    show lee_camp at left
    show lee normal4 at left
    show taiga2_camp at center
    show taiga2 pout2 at center
    show eduard_camp at right
    show eduard angry1 at right
    with dissolve

    voice audio.taiga_v_sarcastic1
    t "Tch. She totally didn’t mention us."

    voice audio.eduard_v_agree1b
    e "Yeah! I plucked so many flowers just to make that assorted summer bloom circlet!"

    voice audio.lee_v_impatient3
    l "And the seventy-five pieces of paper I filled up with my thesis proposal for an efficient way to save the trees is just going to go to waste!"

    show taiga2 angry3 at center
    voice audio.taiga_v_angry5a
    t "Screw this! They’re clearly biased to that stupid Keitaro! Let’s go, guys!"

    hide lee_camp
    hide lee normal4
    hide taiga2_camp
    hide taiga2 angry3
    hide eduard_camp
    hide eduard angry1
    with dissolve

    show hiro_camp at p5_1
    show hiro hungry1 at p5_1
    show yoichi_camp at p5_2
    show yoichi normal1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal1 at p5_3
    show keitaro_camp_camera at p5_4
    show keitaro normal1 at p5_4
    show hunter_camp_cap at p5_5
    show hunter normal1 at p5_5
    with dissolve

    voice audio.hiro_v_hungry3
    hi "Finally! FOOD!!! I’m super hungry from all that fieldwork!"
    hi "I’ll go ahead, guys! Don’t blame me if they’re out of pizza by the time you get there!"

    hide hiro_camp
    hide hiro hungry1
    with moveoutleft

    show yoichi excited2 at p5_2
    voice audio.yoichi_v_hehe3
    yi "Not if I get there first! Hehehe!"

    hide yoichi_camp
    hide yoichi excited2
    with moveoutleft

    show natsumi_camp at left
    show natsumi normal1 at left
    show keitaro_camp_camera at center
    show keitaro normal1 at center
    show hunter_camp_cap at right
    show hunter normal1 at right
    with move

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at left
    show natsumi2 shy1 at left
    voice audio.natsumi_v_angry2b
    n "You two! At least take a bath first before you go to the mess hall!"

    hide hunter_camp_cap
    hide hunter normal1
    show hunter2_camp_cap at right
    show hunter2 shy4 at right
    voice audio.hunter_v_sad3
    hu "I’m hungry too…"

    hide hunter2_camp_cap
    hide hunter2 shy4
    with dissolve

    show natsumi2_camp at left2
    show natsumi2 sigh1 at left2
    show keitaro_camp_camera at right2
    show keitaro normal1 at right2
    with move

    voice audio.natsumi_v_sigh3
    n "*sigh* I guess there’s no cleaning up then."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at left2
    show natsumi compassion1 at left2
    voice audio.natsumi_v_keitaro2
    n "How about you Keitaro? Are you coming?"

    show keitaro compassion1 at right2
    voice audio.keitaro_v_thinking3
    k "I think I’ll go wash up back at the cabin first."

    show natsumi smile2 at left2
    voice audio.natsumi_v_agree6a
    n "That’s good, Keitaro. Meet us at the mess hall once you’re ready!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_okay1
    k "Okay, Natsumi!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_bathroom_sunset
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    show keitaro_camp at center
    show keitaro relief4 at center
    play sound tapwater
    voice audio.keitaro_v_satisfied4
    k "Aaah… Today was so fun!"

    hide keitaro_camp
    hide keitaro relief4
    show keitaro2_camp at center
    show keitaro2 talking1 at center
    k "I should probably update my journal later while I can still remember things clearly."

    voice audio.taiga_v_rush1a
    mys_taiga "Hey guys, they left the place open! Hurry up and get in!"

    hide keitaro2_camp
    hide keitaro2 talking1
    show keitaro_camp at center
    show keitaro surprised2 at center
    voice audio.keitaro_v_surprised7
    k "…! T-That voice!"

    show keitaro_camp at p6_6
    show keitaro surprised2 at p6_6
    with move

    show lee_camp at p6_1
    show lee normal1 at p6_1
    show taiga2_camp at p6_2
    show taiga2 normal2 at p6_2
    show eduard_camp at p6_3
    show eduard sigh2 at p6_3
    with dissolve

    voice audio.eduard_v_sigh2
    e "Ugh~ I wonder why our bathroom suddenly ran out of water?"

    voice audio.eduard_v_annoyed1
    e "Just when I needed to freshen up my face! Ugh! I feel so dirty!"

    show lee thinking2 at p6_1
    voice audio.lee_v_thinking2b
    l "The water bill probably wasn’t paid its respective dues in time."

    hide taiga2_camp
    hide taiga2 normal2
    show taiga_camp at p6_2
    show taiga annoyed4 at p6_2
    voice audio.taiga_v_donteventhink1
    t "Shush, you two! We’re only here to wash up a bit. I don’t want them seeing us using their bathroom."

    show lee worry2 at p6_1
    show eduard confused3 at p6_3
    hide taiga_camp
    hide taiga annoyed4
    show taiga2_camp at p6_2
    show taiga2 confused2 at p6_2
    voice audio.lee_v_taiga7
    l "Taiga… Someone’s behind you."

    hide keitaro_camp
    hide keitaro surprised2
    show keitaro2_camp at p6_6
    show keitaro2 shy1 at p6_6
    voice audio.keitaro_v_thinking1
    k "U-Umm…."

    play music foolish_trio loop
    show lee_camp at p4_1
    show lee worry2 at p4_1
    show taiga2_camp at p4_2
    show taiga2 confused2 at p4_2
    show eduard_camp at p4_3
    show eduard confused3 at p4_3
    show keitaro2_camp at p4_4
    show keitaro2 shy1 at p4_4
    with move

    hide taiga2_camp
    hide taiga2 confused2
    show taiga_camp at p4_2
    show taiga playful1 at p4_2
    voice audio.taiga_v_keitaro1h
    t "Hah! Look who’s here! If it isn’t our goody-two-shoes buddy, Keitaro!"

    show keitaro2 confused3 at p4_4
    voice audio.keitaro_v_question7
    k "W-What are you guys doing here?"

    show taiga confused3 at p4_2
    voice audio.taiga_v_annoyed4b
    t "Weren’t you listening?! We need to use this bathroom because ours is broken!"

    show lee talking3 at p4_1
    voice audio.lee_v_insult2a
    l "Did you not know that our room is just on the other side of this cabin?"
    l "So the facilities here are technically ours as well."

    show eduard confused2 at p4_3
    voice audio.eduard_v_sarcastic1
    e "Maybe he has no plans on sharing with us?"

    show keitaro2 compassion2 at p4_4
    voice audio.keitaro_v_compassion11
    k "It’s alright… You can use our bathroom however you like."

    hide keitaro2_camp
    hide keitaro2 compassion2
    show keitaro_camp at p4_4
    show keitaro surprised1 at p4_4

    voice audio.taiga_v_disagree3
    t "Shut up! I didn’t ask you to speak!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p4_4
    show keitaro2 worry3 at p4_4
    voice audio.keitaro_v_question5
    k "What is wrong with you guys? "

    hide keitaro2_camp
    hide keitaro2 worry3
    show keitaro_camp at p4_4
    show keitaro shy4 at p4_4
    voice audio.keitaro_v_rage1
    k "I never did anything to any of you…!"

    scene cg bullies1 with fade
    play music where_am_i loop
    voice audio.taiga_vs13_line1
    t "What?? You dare talk back to me now?!"

    voice audio.taiga_vs13_line2
    t "That’s it! You’re gonna get it this time!"

    show cg bullies2 with Dissolve(0.25)
    voice audio.eduard_vs13_line1
    e "That’s right. Show him who’s the boss here~"

    voice audio.lee_vs13_line1
    l "It's a wrong decision you've made, given the circumstance that we've got you outnumbered."

    show cg bullies3 with Dissolve(0.25)
    voice audio.taiga_vs13_line3
    t "No one is going to protect you this time! "

    show cg bullies4 with Dissolve(0.25)
    voice audio.taiga_vs13_line4
    t "I’ve been waiting for this moment ever since I saw your stupid face!"

    $ shuffle_menu()
    $ working = False
    menu:
        t "I’ve been waiting for this moment ever since I saw your stupid face!{fast}"
        "...":
            $ working = True
            show cg bullies5 with Dissolve(0.25)
            voice audio.keitaro_vs13_line1a1
            k "..."

            show cg bullies8 with Dissolve(0.25)
            voice audio.taiga_vs13_line5a1
            t "What’s the matter? Cat got your tongue?"
        "Back off!":
            $ working = True
            show cg bullies6 with Dissolve(0.25)
            voice audio.keitaro_vs13_line1b1
            k "Back off!"

            show cg bullies9 with Dissolve(0.25)
            voice audio.taiga_vs13_line5b1
            t "So you’re fighting back now, huh?"
        "Why are you doing this?":
            $ working = True
            show cg bullies7 with Dissolve(0.25)
            voice audio.keitaro_vs13_line1c1
            k "Why are you doing this to me?"

            show cg bullies10 with Dissolve(0.25)
            voice audio.taiga_vs13_line5c1
            t "Shut the fuck up!"
        "I'm sorry...":
            $ working = True
            $ score_taiga += 5
            show cg bullies5 with Dissolve(0.25)
            voice audio.keitaro_vs13_line1d1
            k "I’m sorry…"

            show cg bullies10 with Dissolve(0.25)
            voice audio.taiga_vs13_line5d1
            t "Your sorry won’t do anything!"
    show cg bullies11 with Dissolve(0.25)
    voice audio.taiga_vs13_line6
    t "You should know your place! Just because everyone treats you special, doesn’t mean they actually give a shit about you!"

    voice audio.taiga_vs13_line7
    t "Everything is just business here!"

    show cg bullies12 with Dissolve(0.25)
    voice audio.taiga_vs13_line8
    t "Everyone will pamper you at first - make sure everything's going perfect..."

    show cg bullies10 with Dissolve(0.25)
    voice audio.taiga_vs13_line9
    t "But the moment you screw up once, they’ll forget all the good you ever did!!!"

    show cg bullies13 with Dissolve(0.25)
    voice audio.keitaro_vs13_line2
    k "W-What are you saying? Why are you even mad at me about that?!"

    show cg bullies10 with Dissolve(0.25)
    voice audio.taiga_vs13_line10
    t "Why should I tell you, huh?"

    show cg bullies11 with Dissolve(0.25)
    voice audio.taiga_vs13_line11
    t "It was stupid of me to join again this year, thinking the people here were capable of giving another chance!"

    voice audio.taiga_vs13_line12
    t "They're all talking about teamwork and friendship… yeah, right!"

    show cg bullies14 with Dissolve(0.25)
    voice audio.taiga_vs13_line13
    t "The only thing they’re good at is ganging up on the wrong person without even knowing the truth!"

    show cg bullies15 with Dissolve(0.25)
    voice audio.keitaro_vs13_line3
    k "{i}(Taiga’s words burned into my head. Something surely happened before with him and everyone in Camp Buddy…){/i}"

    voice audio.keitaro_vs13_line4
    k "{i}(I can feel that his hate isn’t actually about me…){/i}"

    voice audio.keitaro_vs13_line5
    k "{i}(Could it be that he possibly trusts me to understand him and see through his words…?){/i}"

    voice audio.keitaro_vs13_line6
    k "{i}(What could’ve possibly happened for Taiga to be so full of hate like this…?){/i}"

    show cg bullies16 with Dissolve(0.25)
    voice audio.eduard_vs13_line2
    e "Agh! Look at him. He’s not even paying attention to what you’re saying, Taiga."

    voice audio.lee_vs13_line2
    l "He’s really just the same as everyone else. They think our opinions are not even worth listening to."

    show cg bullies17 with Dissolve(0.25)
    voice audio.taiga_vs13_line14
    t "Heh. Too scared to talk, eh?"

    voice audio.eduard_vs13_line3
    e "Maybe he’s just thirsty, Taiga?"

    voice audio.lee_vs13_line3
    l "Perfect timing. That toilet bowl over there appears to be loaded too!"

    show cg bullies3 with Dissolve(0.25)
    voice audio.taiga_vs13_line15
    t "Hahaha! It’s lunch time, Keitaro!!!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom_sunset with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu

    show eduard_camp at p5_1
    show eduard surprised3 at p5_1
    show taiga2_camp at p5_2
    show taiga2 awkward4 at p5_2
    show lee_camp at p5_3
    show lee surprised1 at p5_3
    show keitaro2_camp at p5_4
    show keitaro2 shy3 at p5_4
    show goro2_casual at p5_5
    show goro2 angry2 at p5_5

    voice audio.goro_vs13_line1
    g "What are you all doing?!" with vpunch

    voice audio.taiga_vs13_line16
    t "S-Shit…"

    show eduard compassion2 at p5_1
    voice audio.eduard_vs13_line4
    e "E-Eh! We were just playing around, sir!"

    show lee compassion2 at p5_3
    voice audio.lee_vs13_line4
    l "It’s true, sir! Taiga was just giving Keitaro a friendly embrace!"

    hide taiga2_camp
    hide taiga2 awkward4
    show taiga_camp at p5_2
    show taiga talking1 at p5_2
    voice audio.taiga_vs13_line17
    t "Tell him, Keitaro!"

    show keitaro2 sad5 at p5_4
    voice audio.keitaro_vs13_line7
    k "..."

    voice audio.lee_vs13_line5
    show lee awkward2 at p5_3
    l "Oh, wow! Look at the time! Shall we embark to the mess hall?"

    show eduard compassion3 at p5_1
    voice audio.eduard_vs13_line5
    e "Y-Yeah, I’m famished~"

    hide taiga_camp
    hide taiga talking1
    show taiga2_camp at p5_2
    show taiga2 shy7 at p5_2
    voice audio.taiga_vs13_line18
    t "See you later, Keitaro!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro2_camp at left2
    show keitaro2 sad5 at left2
    show goro2_casual at right2
    show goro2 angry2 at right2

    voice audio.keitaro_vs13_line8
    k "..."

    hide goro2_casual
    hide goro2 angry2
    show goro_casual at right2
    show goro angry7 at right2
    voice audio.goro_vs13_line2
    g "Hmph..."

    show goro talking1 at right2
    voice audio.goro_vs13_line3
    g "So you’re Keitaro Nagame, am I right?"

    show keitaro2 sad2 at left2
    voice audio.keitaro_vs13_line9
    k "Y-Yes, sir…"

    show goro confused4 at right2
    voice audio.goro_vs13_line4
    g "Are you stirring up some trouble with those three?"

    voice audio.keitaro_vs13_line10
    k "No..."

    show goro angry2 at right2
    voice audio.goro_vs13_line5
    g "Then why are you pretending to be friends with them?"

    show keitaro2 worry2 at left2
    voice audio.keitaro_vs13_line11
    k "T-They're my friends...!"

    hide goro_casual
    hide goro angry2
    show goro2_casual at right2
    show goro2 angry3 at right2
    voice audio.goro_vs13_line6
    g "Don’t lie to me!"

    voice audio.goro_vs13_line7
    g "How come you're calling them your friends despite what they've done to you?"

    show keitaro2 sad4 at left2
    voice audio.keitaro_vs13_line12
    k "I’m sure they’re good people… I just need to do my best to understand them so they can change for the better..."

    hide goro2_casual
    hide goro2 angry3
    show goro_casual at right2
    show goro angry7 at right2
    voice audio.goro_vs13_line8
    g "Big words, but your actions do not follow."

    hide goro_casual
    hide goro angry7
    show goro2_casual at right2
    show goro2 angry2 at right2
    voice audio.goro_vs13_line9
    g "I know someone who's as stubborn as you."

    show goro2 angry8 at right2
    voice audio.goro_vs13_line10
    g "There are just some things you can't change, boy."

    show keitaro2 sad3 at left2
    voice audio.keitaro_vs13_line13
    k "..."

    hide goro2_casual
    hide goro2 angry8
    show goro_casual at right2
    show goro confused3 at right2
    voice audio.goro_vs13_line11
    g "Tell me exactly… Why did you join this camp?"

    $ shuffle_menu()
    $ working = False
    menu:
        g "Tell me exactly… Why did you join this camp?{fast}"
        "Because I was invited here!":
            $ score_hiro += 1
            $ working = True
            show keitaro2 sad5 at left2
            voice audio.keitaro_vs13_line14a1
            k "{i}(Is my reason really that shallow...?){/i}"

            voice audio.keitaro_vs13_line14a2
            k "{i}(Why can’t I say that to him…?){/i}"
        "Umm...":
            $ score_hunter += 1
            $ working = True
            show keitaro2 sad5 at left2
            voice audio.keitaro_vs13_line14b1
            k "{i}(Why can’t I answer his question?!){/i}"

            voice audio.keitaro_vs13_line14b2
            k "{i}(This guy is so scary!!){/i}"
        "To get laid!":
            $ score_yoichi += 1
            $ working = True
            show keitaro2 sad5 at left2
            voice audio.keitaro_vs13_line14c1
            k "{i}(I… I can’t say that...!){/i}"

            voice audio.keitaro_vs13_line14c2
            k "{i}(This is no time to make a joke...!){/i}"
        "I want to be the very best! Like no one ever was!":
            $ score_natsumi += 1
            $ working = True
            show keitaro2 sad5 at left2
            voice audio.keitaro_vs13_line14d1
            k "{i}(Is my reason really that self-centered?){/i}"

            voice audio.keitaro_vs13_line14d2
            k "{i}(Why can’t I say that to him…?){/i}"
    show goro angry7 at right2
    voice audio.goro_vs13_line12
    g "Can’t answer my question, I see…"

    show goro angry2 at right2
    voice audio.goro_vs13_line13
    g "If you have no real purpose while you're here, then this place must have really lost its meaning."

    show keitaro2 sad3 at left2
    voice audio.keitaro_vs13_line15
    k "{i}(Is this why I heard from Sir Goro that he could be forced to close the camp?){/i}"

    voice audio.keitaro_vs13_line16
    k "{i}(Or was he just angry then, when he said those things to Scoutmaster Yoshi…?){/i}"

    show keitaro2 angry3 at left2
    voice audio.keitaro_vs13_line17
    k "{i}(I should at least give him an answer to change his mind!){/i}"

    show goro awkward1 at right2
    hide keitaro2_camp
    hide keitaro2 angry3
    show keitaro_camp at left2
    show keitaro angry1 at left2
    voice audio.keitaro_vs13_line18
    k "I… I want to make the greatest memories here with my friends! "

    show goro panic1 at right2
    voice audio.goro_vs13_line14
    g "This camp was meant to create greater things! Things that one will forever carry with him..."

    show goro angry9 at right2
    voice audio.goro_vs13_line15
    g "It’s more than just puny memories or friends that fleet by like nothing more than dust in the wind!"

    hide keitaro_camp
    hide keitaro angry1
    show keitaro2_camp at left2
    show keitaro2 sad2 at left2
    voice audio.keitaro_vs13_line19
    k "But…"

    hide goro_casual
    hide goro angry5
    show goro2_casual at right2
    show goro2 angry9 at right2
    voice audio.goro_vs13_line16
    g "Stop! I have heard enough to know how well you understand the essence of this place."

    show goro2 annoyed2 at right2
    voice audio.goro_vs13_line17
    g "Now go ahead. I don’t want to see you getting in trouble with your so-called friends ever again."

    show keitaro2 sigh1 at left2
    voice audio.keitaro_vs13_line20
    k "Yes… sir…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide keitaro2_camp
    hide keitaro2 sigh1
    with dissolve

    show goro2_casual at center
    show goro2 annoyed2 at center
    with move

    hide goro2_casual
    hide goro2 annoyed2
    show goro_casual at center
    show goro angry9 at center
    voice audio.goro_vs13_line18
    g "Tch! Memories, huh?"

    show goro confused2 at center
    voice audio.goro_vs13_line19
    g "Is that what you saw in him…?"

    scene cg black with fade
    k "{i}I don’t know which terrified me more…{/i}"
    k "{i}The fact that I almost got hurt by Taiga, or that conversation I had with Sir Goro?{/i}"
    k "{i}What they’d said confirmed everything I’d felt about an event in the past causing trouble for Camp Buddy to this day.{/i}"
    k "{i}...{/i}"
    k "{i}I should take my mind off of it for now. Everyone’s waiting for me at the mess hall.{/i}"
    k "{i}I should just keep this to myself… I don’t want them to worry about me.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_night with fade
    $ location = location_messhall
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show keitaro2_camp_camera at p6_1
    show keitaro2 sad1 at p6_1

    show yoichi2_camp at p5_2
    show yoichi2 normal1 at p5_2
    show hiro_camp at p5_3
    show hiro surprised3 at p5_3
    show hunter2_camp at p5_4
    show hunter2 normal1 at p5_4
    show natsumi2_camp at p5_5
    show natsumi2 normal1 at p5_5
    voice audio.hiro_v_keitaro1
    hi "Oh, guys! There’s Keitaro!"

    show keitaro2_camp_camera at p5_3
    show keitaro2 compassion2 at p5_3
    show yoichi2_camp at p5_1
    show yoichi2 normal1 at p5_1
    show hiro_camp at p5_2
    show hiro surprised3 at p5_2
    show hunter2_camp at p5_4
    show hunter2 normal1 at p5_4
    show natsumi2_camp at p5_5
    show natsumi2 normal1 at p5_5
    with move

    voice audio.keitaro_v_apology2
    k "Sorry I’m late, everyone."

    hide hiro_camp
    hide hiro surprised3
    show hiro2_camp at p5_2
    show hiro2 confused2 at p5_2
    voice audio.hiro_v_impatient1
    hi "What took you so long?! We were all waiting for you!"

    show yoichi2 confused3 at p5_1
    voice audio.yoichi_v_unsure1
    yi "Oh, really? Weren’t you the one who couldn’t wait to dig in?"

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p5_2
    show hiro annoyed3 at p5_2
    voice audio.hiro_v_yoichi1
    hi "Shush, Wolfboy!"

    show natsumi2 confused2 at p5_5
    voice audio.natsumi_v_keitaroalright1
    n "Were you able to wash up, Keitaro? You look exhausted."

    hide hunter2_camp
    hide hunter2 normal1
    show hunter_camp at p5_4
    show hunter shy2 at p5_4
    voice audio.hunter_v_worry3
    hu "He must be hungry…"

    hide hunter_camp
    hide hunter shy2
    show hunter2_camp at p5_4
    show hunter2 compassion3 at p5_4
    voice audio.hunter_v_keitaro2
    hu "Here, Keitaro. We’ve saved some for you."

    show keitaro2 compassion3 at p5_3
    voice audio.keitaro_v_aah3
    k "A-Ah… Thank you…"

    show yoichi2 confused3 at p5_1
    voice audio.yoichi_v_response1
    yi "Heh! You’re lucky there’s still some left! This place was jam-packed earlier!"

    hide hiro_camp
    hide hiro annoyed3
    show hiro2_camp at p5_2
    show hiro2 confused2 at p5_2
    voice audio.hiro_v_suspicious1
    hi "Hmm… You’re acting a bit weird, Keitaro! Did something happen?"

    show keitaro2 laugh2 at p5_3
    voice audio.keitaro_v_denial4
    k "Ah! No, no! I’m fine! I’m just hungry!"

    show hiro2 serious1 at p5_2
    voice audio.hiro_v_hmph1
    hi "Hmph. You’re not fooling me."

    show keitaro2 talking1 at p5_3
    voice audio.keitaro_v_conjunction2c
    k "I-I… I was just trying to recall what happened in the past few days for my journal entry for tonight…"

    show hiro2 surprised1 at p5_2
    voice audio.hiro_v_surprised1b
    hi "Oh? Why didn’t you say so?"

    hide hiro2_camp
    hide hiro2 surprised1
    show hiro_camp at p5_2
    show hiro talking2 at p5_2
    voice audio.hiro_v_letsdo1
    hi "Hey, guys! How about we help Keitaro complete his journal entry right now?"

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p5_5
    show natsumi talking1 at p5_5
    voice audio.natsumi_v_excited1
    n "That sounds splendid!"

    show keitaro2 sad2 at p5_3
    voice audio.keitaro_v_but1
    k "B-But… My journal is back at the cabin."

    show hiro grin1 at p5_2
    voice audio.hiro_v_scheming1
    hi "I’ve got it right here!"

    show cg_fade
    show fx_journal at fx_pos with dissolve

    voice audio.keitaro_v_oh1
    k "T-That’s my journal! Since when have you had it, Hiro?"

    voice audio.hiro_v_response2
    hi "Heh! I’m always prepared when it comes to you, Keitaro!"

    voice audio.yoichi_v_thinking2
    yi "Oh, so you guys were talking about that stupid notebook."

    hide cg_fade
    hide fx_journal
    with dissolve

    show natsumi normal1 at p5_5
    hide keitaro2_camp_camera
    hide keitaro2 sad2
    show keitaro_camp_camera at p5_3
    show keitaro normal1 at p5_3
    show hunter2 normal1 at p5_4
    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p5_1
    show yoichi confused1 at p5_1
    voice audio.hiro_v_hey3
    hi "Hey! Don’t act like you don’t care! You’ve been yapping all day about whether you’re in his journal or not!"

    show hiro pout2 at p5_2
    voice audio.hiro_v_hmph2
    hi "I bet you’ve already sneaked a peek at it!"

    show yoichi annoyed4 at p5_1
    voice audio.yoichi_v_hey2
    yi "Hey! You’re one to talk! I’m not the one who secretly stole it from Keitaro!!"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p5_1
    show yoichi2 talking4 at p5_1

    yi "And besides, I bet I’m not even in that stupid journal!"

    show keitaro smile2 at p5_3
    hide yoichi2_camp
    hide yoichi2 talking4
    show yoichi_camp at p5_1
    show yoichi normal2 at p5_1
    voice audio.keitaro_v_dontworry1
    k "I’ve actually put you in already, Yoichi."

    show natsumi laugh1 at p5_5
    voice audio.natsumi_v_laugh2
    n "I’m pretty sure all of us are included in the journal! Right, Keitaro?"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree3
    k "Yes, Natsumi! That's right!"

    hide hunter2_camp
    hide hunter2 normal1
    show hunter_camp at p5_4
    show hunter surprised4 at p5_4
    voice audio.hunter_v_really1
    hu "E-Even me...?"

    show keitaro smile1 at p5_3
    voice audio.keitaro_v_ofcourse3
    k "Definitely, Hunter!"

    show hiro confident3 at p5_2
    voice audio.hiro_v_mykeitaro1
    hi "I must be the one with the most exposure so far! I’m his best friend after all! Hahaha!"

    show natsumi talking1 at p5_5
    voice audio.natsumi_v_comeon1
    n "Let’s get started, shall we?"
    n "What was your last entry, Keitaro?"

    hide keitaro_camp_camera
    hide keitaro smile1
    show keitaro2_camp_camera at p5_3
    show keitaro2 thinking1 at p5_3
    voice audio.keitaro_v_thinking1
    k "The last one I wrote was for the second day, the day we prepared for the trip."

    show natsumi surprised2 at p5_5
    voice audio.natsumi_v_surprised1
    n "Oh! Then you’ll have fun writing up the next one! It was your first outdoor camping trip after all!"

    voice audio.natsumi_v_unsure1
    n "What part do you remember the most about that day?"

    $ shuffle_menu()
    $ working = False
    menu:
        n "What part do you remember the most about that day?{fast}"
        "The tent!":
            $ score_hunter += 1
            $ working = True
            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at p5_3
            show keitaro laugh1 at p5_3
            voice audio.keitaro_v_idea1
            k "I remember helping Hunter set up our tent!"

            hide hiro_camp
            hide hiro confident3
            show hiro2_camp at p5_2
            show hiro2 confused1 at p5_2
            voice audio.hiro_v_question5
            hi "Eh? I didn’t know that."

            show hunter smile2 at p5_4
            voice audio.hunter_v_agree1b
            hu "I was really glad Keitaro offered to help me that time."

            show hunter compassion3 at p5_4
            voice audio.hunter_v_confident2
            hu "I couldn’t have possibly done it without his help. He made it look so easy."

            show hunter compassion1 at p5_4
            voice audio.hunter_v_gratitude2
            hu "I’ve been wanting to thank you again for that."

            show keitaro grin2 at p5_3
            voice audio.keitaro_v_response2
            k "Ah! It was no problem at all, Hunter! "
        "The marshmallows!":
            $ score_yoichi += 1
            $ working = True
            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at p5_3
            show keitaro yummy1 at p5_3
            voice audio.keitaro_v_idea1
            k "I remember how we roasted marshmallows together over the campfire!"

            show yoichi confident2 at p5_1
            voice audio.yoichi_v_confident4
            yi "It was all thanks to me that we had extra marshmallows to eat that night!"

            show natsumi laugh3 at p5_5
            voice audio.natsumi_v_theresmore2
            n "Hiro’s idea to add chocolate and crackers to the marshmallows made it a lot tastier!"

            show yoichi grin2 at p5_1
            voice audio.yoichi_v_yeah3
            yi "Oh yeah! Who ever thought that marshmallows could taste so good?"

            hide hiro_camp
            hide hiro confident3
            show hiro2_camp at p5_2
            show hiro2 playful1 at p5_2
            voice audio.hiro_v_sarcastic3
            hi "Oh really, Yoichi? You like my cooking?"

            hide yoichi_camp
            hide yoichi grin2
            show yoichi2_camp at p5_1
            show yoichi2 playful2 at p5_1
            voice audio.yoichi_v_apology1
            yi "Don’t get so full of yourself. I was talking about the marshmallows."
        "The campfire!":
            $ score_natsumi += 1
            $ working = True
            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at p5_3
            show keitaro laugh1 at p5_3
            voice audio.keitaro_v_idea1
            k "I remember how Natsumi taught me how to make a campfire!"

            show natsumi grin1 at p5_5
            voice audio.natsumi_v_agree3a
            n "You’re quite a fast learner, I must say!"

            show keitaro talking1 at p5_3
            voice audio.keitaro_v_impressed1
            k "Natsumi sure knows a lot of stuff about survival!"

            hide yoichi_camp
            hide yoichi normal2
            show yoichi2_camp at p5_1
            show yoichi2 thinking1 at p5_1
            voice audio.yoichi_v_annoyed1
            yi "Pssh! If they ever threw him out there in the real wild, he wouldn’t even last a day."

            show natsumi confident1 at p5_5
            voice audio.natsumi_v_satisfied2
            n "I’ve learned a lot about camping and survival thanks to Camp Buddy. I’m confident I’ve learned enough for me to survive on my own!"

            show yoichi2 playful2 at p5_1
            voice audio.yoichi_v_whatever2
            yi "Whatever."
        "The dinner!":
            $ score_hiro += 1
            $ working = True
            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at p5_3
            show keitaro yummy1 at p5_3
            voice audio.keitaro_v_idea1
            k "I remember having delicious pumpkin pasta for dinner!"

            hide natsumi_camp
            hide natsumi surprised2
            show natsumi2_camp at p5_5
            show natsumi2 confused4 at p5_5
            voice audio.natsumi_v_confused1b
            n "Pumpkin pasta? But we had marshmallows for dinner, right?"

            hide yoichi_camp
            hide yoichi normal2
            show yoichi2_camp at p5_1
            show yoichi2 playful2 at p5_1
            voice audio.yoichi_v_unimpressed3
            yi "That’s what you all thought."
            yi "Those two snuck in their own dinner and ate it without even inviting us!"

            show hiro angry1 at p5_2
            voice audio.hiro_v_hey2
            hi "Heeey! I made it special for Keitaro only! "

            show hiro annoyed2 at p5_2
            voice audio.hiro_v_conjunction2
            hi "Besides, it wouldn’t have been enough for all of us if we did share!"

            hide natsumi2_camp
            hide natsumi2 confused4
            show natsumi_camp at p5_5
            show natsumi compassion5 at p5_5
            voice audio.natsumi_v_worry2b
            n "Now, now! We’re here to help Keitaro out with his journal, not argue!"
    show natsumi talking1 at p5_5
    voice audio.natsumi_v_conjunction1
    n "Now that we’ve recalled the one important moment of Keitaro’s day, I think he can start writing his entry!"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day5_afterjournal"
    $ journal_day = 1
    jump journal_start

    label day5_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu
        scene messhall_night_lightsoff with fade
        play music time_to_get_some_rest loop
        play bgsound night loop

        show yoichi_camp at p5_1
        show yoichi normal1 at p5_1
        show hiro_camp at p5_2
        show hiro normal1 at p5_2
        show keitaro_camp_camera at p5_3
        show keitaro relief1 at p5_3
        show hunter2_camp at p5_4
        show hunter2 normal2 at p5_4
        show natsumi_camp at p5_5
        show natsumi normal1 at p5_5
        voice audio.keitaro_v_relief1
        k "Phew! I think that’s it for today!"

        show keitaro normal1 at p5_3
        voice audio.hunter_v_relief3
        hu "Good thing we finished just before the scoutmasters turned off the lights."

        hide hiro_camp
        hide hiro normal1
        show hiro2_camp at p5_2
        show hiro2 awkward2 at p5_2
        voice audio.hiro_v_thinking1
        hi "Wow... We stayed here for a long time!"

        show natsumi laugh1 at p5_5
        voice audio.natsumi_v_laugh1
        n "That was fun, wasn’t it?"

        hide natsumi_camp
        hide natsumi laugh1
        show natsumi2_camp at p5_5
        show natsumi2 talking1 at p5_5
        n "I have to say, I’m surprised Yoichi stayed until we finished."

        hide yoichi_camp
        hide yoichi normal1
        show yoichi2_camp at p5_1
        show yoichi2 angry3 at p5_1
        voice audio.yoichi_v_doubt2
        yi "Don’t get me wrong. I just had nothing else going on for tonight, anyway."

        hide natsumi2_camp
        hide natsumi2 talking1
        show natsumi_camp at p5_5
        show natsumi talking1 at p5_5
        voice audio.natsumi_v_conjunction1
        n "Now that everything’s done, let’s all call it a day! It’s closing time anyway."

        voice audio.natsumi_v_rush3
        n "Let’s head back to our cabin and get some rest."

        show hunter2 smile1 at p5_4
        show yoichi2 smile1 at p5_1
        show keitaro grin1 at p5_3
        voice audio.keitaro_v_gratitude1
        k "Thank you again for helping me fill my journal up tonight, everyone!"

        show hiro2 compassion2 at p5_2
        voice audio.hiro_v_sad3
        hi "Aww! Don’t mention it, Keitaro!"

        voice audio.natsumi_v_compassion1
        n "Just tell us if you ever need someone to help you recall events of the day."

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        k "{i}I was thankful I was able to spend time with everyone tonight.{/i}"
        k "{i}I thought I would stay upset over that incident with Sir Goro and Taiga...{/i}"
        k "{i}But I’m lucky that I have my friends by my side to cheer me up!{/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)
        play sound sleeping_time
        $ time_transition_night_to_day()
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        jump day6
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
