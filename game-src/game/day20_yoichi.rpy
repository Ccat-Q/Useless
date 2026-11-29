label day20_yoichi:
    $ day = timeline_day20
    $ day_num = "Day 20"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop

    show keitaro_sleep at center
    show keitaro sigh1 at center

    k "*yawn*"

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking4a
    k "I can’t believe I’m awake this early, even after staying up so late…"

    hide keitaro_sleep
    hide keitaro thinking2
    show keitaro2_sleep at center
    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* The meeting with Taiga got really intense last night, though…"

    show keitaro2 worry1 at center
    k "I didn’t even get to tell Yoichi and the others about it… I guess I’ll just wait for them to wake up first."
    k "..."

    show keitaro2 confused3 at center
    voice audio.keitaro_v_thinking5b
    k "Hmm… Where’s Yoichi…?"

    hide keitaro2_sleep
    hide keitaro2 confused3
    show keitaro_sleep at center
    show keitaro thinking2 at center
    voice audio.keitaro_v_surprised6
    k "That’s odd… I guess he woke up before me… "

    show keitaro talking2 at center
    k "Better go out and look for him… "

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
    play music adventure loop

    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm, let’s see… Now, if I were Yoichi… where would I be—"

    show keitaro2_sleep at left2
    show keitaro2 thinking1 at left2
    with move

    show yoshinori_camp at right2
    show yoshinori surprised1 at right2
    with dissolve

    voice audio.yoshinori_v_surprised4a
    yo "Oh! Keitaro! You’re up early!"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_yoshinori1
    k "Ah! Good morning, Scoutmaster Yoshi! "

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Y-Yeah, I’m surprised that I woke up so early as well… "

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_conjunction8e
    yo "Well, that’s good! Getting up early is a good thing - it helps you make your day more productive. "

    show yoshinori confused3 at right2
    voice audio.yoshinori_v_but2
    yo "But you still have to make sure you’re getting enough sleep!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh5
    k "Haha, I guess I slept enough when I was sick. I think I’m all caught up!"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, it’s still too early for any activities. Were you heading somewhere?"

    show keitaro confused3 at left2
    voice audio.keitaro_v_well2
    k "Oh, well… I was kinda looking for Yoichi. He’s not in his bed."

    show yoshinori relief4 at right2
    voice audio.yoshinori_v_relief2
    yo "You and Yoichi really get along so well. It makes me wonder if you two are starting to become more than friends…?"

    hide keitaro_sleep
    hide keitaro confused3
    show keitaro_sleep_blush1 at left2
    show keitaro panic1 at left2
    k "...!"

    show yoshinori laugh1 at right2
    voice audio.yoshinori_v_laugh1
    yo "Haha, forget about it. It was a silly thing to say."
    yo "Anyway, if he’s not around here, there’s only one place he could be. He’s probably out in the nearby woods with Yuki."

    hide keitaro_sleep_blush1
    hide keitaro panic1
    show keitaro_sleep at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh3
    k "Oh, that makes sense!"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_conjunction8a
    yo "You can come with me if you want! I’m headed there now to bring Yuki some food, after all."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Yes please, Scoutmaster Yoshi!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop

    show yuki_normal at p6_1
    show yuki angry at p6_1
    show yoichi_sleep at p6_2
    show yoichi angry1 at p6_2
    show keitaro_sleep at p6_5
    show keitaro surprised1 at p6_5
    show yoshinori_camp at p6_6
    show yoshinori surprised1 at p6_6
    voice audio.yuki_v_growl1
    y "*growls*"

    voice audio.yoichi_v_rush4c
    yi "Oh, come on! What’s wrong with you, girl?!"

    show yuki_normal at p4_1
    show yuki angry at p4_1
    show yoichi_sleep at p4_2
    show yoichi angry1 at p4_2
    show keitaro_sleep at p4_3
    show keitaro surprised1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori surprised1 at p4_4
    with move

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at p4_3
    show keitaro2 talking2 at p4_3
    voice audio.keitaro_v_yoichi2
    k "Yoichi, is everything alright?"

    show yoichi surprised1 at p4_2
    voice audio.yoichi_v_keitaro3
    yi "Oh… Keitaro and…"

    hide yoichi_sleep
    hide yoichi surprised1
    show yoichi2_sleep at p4_2
    show yoichi2 angry2 at p4_2

    yi "…You. What do you want?"

    show yoichi2 confused2 at p4_2
    voice audio.yoichi_v_thinking1
    yi "And wait... what are you carrying? Is that dog food…?"

    hide yoichi2_sleep
    hide yoichi2 confused3
    show yoichi_sleep at p4_2
    show yoichi confused3 at p4_2
    voice audio.yoichi_v_confused1
    yi "Since when do you feed Yuki?!"

    hide yoshinori_camp
    hide yoshinori surprised1
    show yoshinori2_camp at p4_4
    show yoshinori2 sigh1 at p4_4
    voice audio.yoshinori_v_sigh1
    yo "A-Ah… I guess you caught me red-handed this time… "

    show yoshinori2 talking6 at p4_4
    voice audio.yoshinori_v_conjunction8a
    yo "Actually, I've been bringing her dog food every morning for as long as I can remember now..."

    show yoichi angry1 at p4_2
    voice audio.yoichi_v_unsure1
    yi "Seriously?! No wonder she never eats the leftovers I bring her! "

    voice audio.yoichi_v_annoyed2
    yi "And that explains why she's so friendly with you..."

    show yoshinori2 worry1 at p4_4
    voice audio.yoshinori_v_apology1
    yo "I-I'm sorry for not telling you, Yoichi... I thought you'd be angry if you found out..."

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p4_2
    show yoichi2 angry3 at p4_2
    voice audio.yoichi_v_apology2
    yi "Hmph… Why would I be angry at you for taking care of her, you dummy..."

    hide yoshinori2_camp
    hide yoshinori2 worry1
    show yoshinori_camp at p4_4
    show yoshinori compassion3 at p4_4
    voice audio.yoshinori_v_yoichi4
    yo "Yoichi…"

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_conjunction7a
    yo "A-Anyway…! I happened to pass by Keitaro here looking for you."

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p4_4
    show yoshinori2 talking1 at p4_4
    yo "I thought I’d take him here, and I just so happened to have some food for Yuki anyway!"

    show yoshinori2 talking2 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "Here! Let me try!"

    show yoshinori2_camp at p4_2
    show yoshinori2 talking1 at p4_2
    show yoichi2_sleep at p4_3
    show yoichi2 angry3 at p4_3
    show keitaro2_sleep at p4_4
    show keitaro2 worry1 at p4_4
    with move

    voice audio.yoshinori_v_greeting3a
    yo "Yuki! I brought you some treats—"

    voice audio.yuki_v_angry2
    y "*growl* *violent barking*" with vpunch

    show yoshinori2 surprised2 at p4_2
    voice audio.yoshinori_v_surprised1a
    yo "W-Whoa! Y-Yuki...! "

    show yoichi2 worry2 at p4_3
    voice audio.yoichi_v_thinking1
    yi "She’s pretty grumpy today. I wouldn’t try to get near her if I were you."

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at p4_4
    show keitaro worry1 at p4_4
    voice audio.keitaro_v_surprised3
    k "E-Ehh? What’s wrong with her, Yoichi?"

    show yoichi2 talking3 at p4_3
    voice audio.yoichi_v_annoyed5b1
    yi "I dunno. She probably woke up on the wrong side of the bed or something…"

    hide yoshinori2_camp
    hide yoshinori2 surprised2
    show yoshinori_camp at p4_2
    show yoshinori talking5 at p4_2
    voice audio.yoshinori_v_thinking1
    yo "I’ll just leave her food here, in case she gets hungry."

    show yoichi2 angry1 at p4_3
    voice audio.yoichi_v_annoyed1
    yi "Tch. I was surprised, actually. She almost bit me earlier…"

    show yoshinori sigh2 at p4_2
    voice audio.yoshinori_v_sigh1
    yo "Do you think she’s angry about the beach still?"

    show yoichi2 sigh1 at p4_3
    voice audio.yoichi_v_disagree4
    yi "I don’t think so. Besides, she was scared of you at the beach, not mad."

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_agree1b
    yo "R-Right… "

    show yoichi2 talking5 at p4_3
    voice audio.yoichi_v_conjunction1a1
    yi "Well, I’m betting that she’s just cranky. Let’s just leave her for now and head back to camp."

    show yoichi2_sleep at p5_4
    show yoichi2 normal1 at p5_4
    with move

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p4_2
    show yoshinori2 talking2 at p4_2
    voice audio.yoshinori_v_request3a
    yo "W-Wait…! Since we’re here, I really wanted to tell you two something... "

    voice audio.yoshinori_v_conjunction8a
    yo "I haven’t got the chance to talk to the two of you together since the incident at the beach…"

    show yoshinori2 talking4 at p4_2
    voice audio.yoshinori_v_agree6b
    yo "First of all, I really want to apologize to you, Yoichi, for not giving you a chance to explain why you had to do those things… "
    yo "Everything you did was out of care for Yuki, and more importantly, your friend…"

    show yoichi2_sleep at p4_3
    show yoichi2 thinking1 at p4_3
    with move

    yi "..."

    hide yoshinori2_camp
    hide yoshinori2 talking5
    show yoshinori_camp at p4_2
    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_conjunction6a
    yo "And Keitaro, I wanted to apologize to you too for assuming that it was you who took that picture in the first place."

    show yoshinori talking6 at p4_2
    voice audio.yoshinori_v_but1
    yo "Taiga had just been so inconspicuous at the time, I never realized that he could have been the one responsible for it."

    show yoshinori sad1 at p4_2
    voice audio.yoshinori_v_compassion2a
    yo "I promise to be more careful next time."

    show keitaro worry1 at p4_4
    voice audio.keitaro_v_yoshinori4
    k "Scoutmaster Yoshi…"

    show yoichi2 annoyed1 at p4_3
    voice audio.yoichi_v_annoyed2
    yi "Psh. Don’t waste your breath, Sheriff Brokeback. Keitaro and I aren’t the kind of people who would hold a grudge for that."

    show yoichi2 angry3 at p4_3
    voice audio.yoichi_v_apology5
    yi "As if getting in trouble is new to me, anyways."

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_whatmatters1
    yo "B-But, more importantly, I want to thank you both for everything you’ve done and endured throughout that misunderstanding… "

    $ shuffle_menu()
    $ working = False
    menu:
        yo "B-But, more importantly, I want to thank you both for everything you’ve done and endured throughout that misunderstanding… {fast}"
        "It's all thanks to Yoichi.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro talking2 at p4_4
            voice audio.keitaro_v_gratitude3c
            k "It’s all thanks to Yoichi! If it weren’t for him, we wouldn’t have solved this problem."

            show yoichi2 annoyed1 at p4_3
            voice audio.yoichi_v_disagree3
            yi "You know that's not true, Keitaro. Both of us screwed up, so Sheriff Brokeback had to do his job."

            show yoshinori compassion1 at p4_2
            voice audio.yoshinori_v_impressed3
            yo "That’s very kind of you to say, Yoichi..."

            show yoichi2 annoyed2 at p4_3
            voice audio.yoichi_v_annoyed2
            yi "Tch…"
        "We made mistakes as well.":
            $ working = True
            show keitaro talking2 at p4_4
            voice audio.keitaro_v_compassion11
            k "I-It’s really alright, Scoutmaster Yoshi. Both of us have our fair share of mistakes as well. "

            show keitaro smile1 at p4_4
            voice audio.keitaro_v_laugh4
            k "I’m just glad everything is back to normal now."

            show yoshinori compassion1 at p4_2
            voice audio.yoshinori_v_gratitude2
            yo "That’s very kind of you to say, Keitaro."
        "You don't have to carry all the burden.":
            $ working = True
            $ score_yoichi += 1
            show keitaro talking2 at p4_4
            voice audio.keitaro_v_compassion11
            k "I-It’s alright, Scoutmaster Yoshi. You really don’t have to carry all the burden by yourself!"

            show keitaro smile1 at p4_4
            voice audio.keitaro_v_laugh4
            k "I’m just glad everything is back to normal now."

            show yoshinori compassion1 at p4_2
            voice audio.yoshinori_v_gratitude2
            yo "That’s very kind of you to say, Keitaro."
        "You were only doing your job as our scoutmaster.":
            $ working = True
            $ score_yoichi += 1
            show keitaro talking1 at p4_4
            voice audio.keitaro_v_compassion10
            k "You were only doing your job as our scoutmaster, and we all understand that!"

            show keitaro smile1 at p4_4
            voice audio.keitaro_v_laugh4
            k "I’m just glad everything is back to normal now."

            show yoshinori compassion1 at p4_2
            voice audio.yoshinori_v_gratitude2
            yo "That’s very kind of you to say, Keitaro."
    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_conjunction7b
    yo "Either way, I just wanted to express how grateful I am to the two of you!"

    hide yoichi2_sleep
    hide yoichi2 angry3
    hide yoichi2 annoyed2
    show yoichi_sleep at p4_3
    show yoichi playful1 at p4_3
    voice audio.yoichi_v_hah2
    yi "Hah! If you really wanna make it up to me, then give me all the marshmallows I want!"

    show yoshinori panic2 at p4_2
    voice audio.yoshinori_v_panic2a
    yo "A-Ahh… W-Well… Alright… I guess I can give you three bags, if that’s what you want! But don’t tell anyone!"

    hide yoichi_sleep
    hide yoichi playful1
    show yoichi2_sleep at p4_3
    show yoichi2 pout1 at p4_3
    voice audio.yoichi_v_apology5
    yi "What a cheapskate…"

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, that’s all I had to say… Why don’t you two go and wake up your friends, and start getting ready?"

    show yoshinori excited1 at p4_2
    voice audio.yoshinori_v_excited2
    yo "We’ll be having an activity soon! It’ll be the first one since we’ve returned from the beach!"

    show yoichi2 annoyed1 at p4_3
    voice audio.yoichi_v_agree3b
    yi "Fine. Let’s go back then, Keitaro."

    hide keitaro_sleep
    hide keitaro smile1
    hide keitaro talking2
    show keitaro2_sleep at p4_4
    show keitaro2 thinking1 at p4_4
    voice audio.keitaro_v_thinking5a
    k "D-Don’t you wanna say goodbye to Yuki…?"

    show yoichi2 talking1 at p4_3
    voice audio.yoichi_v_conjunction1a1
    yi "S-She’s still pretty angry for some reason. I might just startle her if I get close."

    show yoichi2 annoyed4 at p4_3
    yi "Let’s just leave her alone for now."

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at p4_4
    show keitaro talking2 at p4_4
    voice audio.keitaro_v_oh4
    k "Oh, okay."

    hide keitaro_sleep
    hide keitaro talking2
    hide yoichi2_sleep
    hide yoichi2 annoyed4
    with dissolve

    show yuki_normal at left2
    show yuki angry at left2
    show yoshinori_camp at right2
    show yoshinori thinking1 at right2
    with move

    voice audio.yoshinori_v_thinking1
    yo "Hmm…"

    show yoshinori_camp at right3
    show yoshinori thinking1 at right3
    with move

    y "*growl*"

    show yoshinori_camp at right2
    show yoshinori surprised2 at right2
    with move

    yo "..."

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
    play bgsound birds loop
    play music warm_touch loop

    show yoichi2_sleep at left2
    show yoichi2 tired3 at left2
    show keitaro2_sleep at right2
    show keitaro2 confused3 at right2
    voice audio.yoichi_v_sigh2
    yi "*yawn* I think I’m gonna hit the hay again."

    voice audio.keitaro_v_yoichi5
    k "What? Yoichi… Scoutmaster Yoshi said we have an activity soon… Aren’t you gonna come too?"

    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_conjunction1a2
    yi "Well, do you want me to?"

    show keitaro2 confused2 at right2
    voice audio.keitaro_v_agree4b
    k "O-Of course… "

    hide yoichi2_sleep
    hide yoichi2 annoyed1
    show yoichi_sleep at left2
    show yoichi confident3 at left2
    voice audio.yoichi_v_hah2
    yi "Well, I know you can’t stand it when I’m not around! That’s probably why you woke up this morning too. You were just longing for me!"

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_well2
    k "Well, you’re right about that…"

    hide yoichi_sleep
    hide yoichi confident3
    show yoichi_sleep_blush1 at left2
    show yoichi panic1 at left2
    voice audio.yoichi_v_what3
    yi "You’re not supposed to agree! I was just kidding!"

    hide keitaro2_sleep
    hide keitaro2 sad2
    show keitaro_sleep at right2
    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh3
    k "Oh… Haha… "

    hide yoichi_sleep_blush1
    hide yoichi panic1
    hide keitaro_sleep
    hide keitaro laugh1
    show yoichi2_sleep at left2
    show yoichi2 tired1 at left2
    show keitaro2_sleep at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_conjunction1c
    k "Anyway, I think we have to wake up everyone now… "

    show yoichi2 playful2 at left2
    voice audio.yoichi_v_annoyed2
    yi "Psh. Easy."

    hide yoichi2_sleep
    hide yoichi2 playful2
    show yoichi_sleep at left2
    show yoichi playful3 at left2
    voice audio.yoichi_v_happy2
    yi "Haha~ Watch this."

    show yoichi angry6 at left2
    voice audio.yoichi_v_natsumi8
    yi "MR. PERFECT, WAKE UP!!! YOU’RE LATEEE!!!" with vpunch

    show yoichi_sleep at left
    show yoichi angry6 at left
    show keitaro2_sleep at center
    show keitaro2 worry1 at center
    with move

    show natsumi_sleep at right
    show natsumi surprised3 at right
    with dissolve

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at center
    show keitaro surprised1 at center
    voice audio.natsumi_v_surprised4a
    n "G-GAH!!! Y-Yoichi, why are you shouting?! "

    show yoichi annoyed2 at left
    voice audio.yoichi_v_rush3
    yi "You know why I’m shouting? It’s because we’re late for an activity!"

    show natsumi surprised2 at right
    voice audio.natsumi_v_question3a
    n "Y-You can’t be serious! My watch says-"

    show yoichi playful3 at left
    voice audio.yoichi_v_hah2
    yi "Everyone’s already outside halfway done with the activity, and you’re here slacking off! Sheriff told us he’ll be confiscating badges from everyone who’s late!"

    show natsumi surprised3 at right
    voice audio.natsumi_v_confused3d
    n "WHAAAATT???!!!!! Oh, no! Oh, no!!! I gotta get ready!!!" with vpunch

    hide natsumi_sleep
    hide natsumi surprised3
    with dissolve

    show yoichi laugh3 at left
    voice audio.yoichi_v_happy5
    yi "HAHAHAHAH!!!"

    show keitaro angry1 at center
    voice audio.keitaro_v_yoichi6
    k "Yoichi…!"

    show hunter2_sleep at right
    show hunter2 confused3 at right
    with dissolve

    voice audio.hunter_v_doubt2
    hu "What is Natsumi panicking over this early…?"
    hu "It’s only 6:00 AM… Activities don’t start for two more hours..."

    show yoichi_sleep at p4_1
    show yoichi laugh3 at p4_1
    show keitaro_sleep at p4_2
    show keitaro angry1 at p4_2
    show hunter2_sleep at p4_3
    show hunter2 confused3 at p4_3
    with move

    show natsumi_sleep at p4_4
    show natsumi annoyed2 at p4_4
    n "..."

    voice audio.yoichi_v_happy5
    yi "Gahahaha!!! Look at his face! This is so classic! "

    show natsumi angry2 at p4_4
    voice audio.natsumi_v_yoichi2
    n "T-That’s not very nice, Yoichi! You made my heart race so fast! You could’ve given me a heart attack!"

    show yoichi talking1 at p4_1
    voice audio.yoichi_v_rage4
    yi "Shut up, Mr. Perfec—"

    show yoichi surprised1 at p4_1
    yi "PFFTFHG!"

    show yoichi_sleep at p5_1
    show yoichi surprised1 at p5_1
    show keitaro_sleep at p5_2
    show keitaro surprised1 at p5_2
    show hunter2_sleep at p5_3
    show hunter2 surprised1 at p5_3
    show natsumi_sleep at p5_4
    show natsumi surprised1 at p5_4
    with move

    show hiro_sleep at p5_5
    show hiro angry3 at p5_5
    with dissolve

    voice audio.hiro_v_annoyed2
    hi "Would you frikking keep it down, you wild animal!"

    show yoichi angry1 at p5_1
    voice audio.yoichi_v_hiro9
    yi "Can it, Torch-head! "

    show hiro tired1 at p5_5
    hi "..."

    show hiro angry6 at p5_5
    voice audio.hiro_v_angry3
    hi "ARGH!! You’re gonna get it this time, Wolfboy!"

    show yoichi playful3 at p5_1
    voice audio.yoichi_v_hah2
    yi "Catch me if you can, LOSER!"

    hide yoichi_sleep
    hide yoichi playful3
    with moveoutleft

    show hiro angry4 at p5_5
    voice audio.hiro_v_angry1
    hi "Grr!!! Come back here!!!"

    hide hiro_sleep
    hide hiro angry4
    with moveoutleft

    show keitaro_sleep at left
    show keitaro laugh1 at left
    show hunter2_sleep at center
    show hunter2 tired1 at center
    show natsumi_sleep at right
    show natsumi sigh2 at right
    with move

    voice audio.natsumi_v_sigh4
    n "Ugh… Those two are giving me a headache so early in the morning…"

    show keitaro talking1 at left
    voice audio.keitaro_v_well1
    k "Well, neither of them really run out of energy…"

    hide hunter2_sleep
    hide hunter2 tired1
    show hunter_sleep at center
    show hunter smile2 at center
    voice audio.hunter_v_laugh2
    hu "At least everything seems to be back to normal. "

    voice audio.keitaro_v_agree2
    k "Yeah! It’s just like our first few nights together!"

    show natsumi sigh1 at right
    voice audio.natsumi_v_sigh1
    n "*sigh* I can’t believe I let myself get tricked by Yoichi like that again. I got so worked up for no reason."

    show keitaro talking3 at left
    voice audio.keitaro_v_thinking5a
    k "Yoichi wasn’t entirely joking about the activity, though. We were ordered by Scoutmaster Yoshi to wake you guys up!"

    show natsumi talking2 at right
    voice audio.natsumi_v_surprised1
    n "Oh! Then we really should go prepare ourselves! "

    voice audio.natsumi_v_rush2
    n "You two go ahead and get dressed while I fetch those two back!"

    show keitaro talking1 at left
    voice audio.keitaro_v_agree5a
    k "Alright, Natsumi!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music adventure loop

    show natsumi_camp at p5_1
    show natsumi talking1 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show yoichi2_camp at p5_4
    show yoichi2 annoyed1 at p5_4
    show hiro_camp at p5_5
    show hiro normal1 at p5_5
    voice audio.natsumi_v_agree5a
    n "Alright! Now that we’re presentable, we just have to wait for the scoutmasters to call us!"

    voice audio.yoichi_v_annoyed2
    yi "Tch… You almost strangled me into changing my clothes, Mr. Perfect."

    show hunter talking1 at p5_2
    voice audio.hunter_v_agree1a
    hu "Oh, yeah… I didn’t know Natsumi was strong enough to pin Yoichi down like that…"

    show hunter talking2 at p5_2
    voice audio.hunter_v_natsumi2
    hu "Sounds like you’re excited for today’s activity, Natsumi."

    show yoichi2 playful3 at p5_4
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh. When isn’t he?"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree4a
    n "Of course! It’s been so long since we last had an activity! I honestly didn’t think that we’d be having one again this soon, considering how the past few days have been!"

    show hunter talking1 at p5_2
    voice audio.hunter_v_surprised2
    hu "Oh. Speaking of which… Keitaro, what happened last night? You never filled us in."

    show hiro talking1 at p5_5
    voice audio.hiro_v_surprised1a
    hi "Oh, right! You were off with Sir Goro for so long that we all fell asleep!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_1
    show natsumi2 talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "Yeah, we were really worried… Maybe you can tell us what happened?"

    show keitaro surprised1 at p5_3
    voice audio.keitaro_v_aah2
    k "A-Ahh…"

    show yoichi2 annoyed1 at p5_4
    voice audio.yoichi_v_unsure1
    yi "Seriously, guys? Keitaro just got away from all that drama, and now you’re bringing it up again?"

    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_apology2a
    n "O-Oh, right… I apologize."

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_compassion9
    k "It’s really alright… I was planning on telling you guys, anyway!"

    voice audio.keitaro_v_laugh4
    k "The great news is: Sir Goro has finally lifted my expulsion too, so I don’t have to leave anymore!"

    show keitaro talking3 at p5_3
    voice audio.keitaro_v_thinking5a
    k "He and Scoutmaster Yoshi also apologized for making that assumption about the photo, but they told me I should be more responsible with my belongings…"

    show hiro annoyed3 at p5_5
    voice audio.hiro_v_hmph2
    hi "Typical scoutmasters… they always find something to scold you for."

    hide keitaro_camp
    hide keitaro talking3
    show keitaro2_camp at p5_3
    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_well1
    k "Well, they didn’t really fuss at me much… Taiga was the one who really got yelled at…"

    show keitaro2 sad5 at p5_3
    voice audio.keitaro_v_thinking4b
    k "He’s getting blamed for everything now. Poor guy…"

    show hiro angry1 at p5_5
    voice audio.hiro_v_disagree1
    hi "Poor guy!!? That little runt almost got you expelled, and you still feel bad for him?!"

    show hiro confused1 at p5_5
    voice audio.hiro_v_thinking3d
    hi "What did they say about him, though? I’m guessing he’s gonna be the one to be expelled now, right?"

    show keitaro2 thinking1 at p5_3
    voice audio.keitaro_v_well1
    k "Well… about that… Scoutmaster Yoshi and I asked Sir Goro to let him stay in the camp…"

    show hiro angry1 at p5_5
    voice audio.hiro_v_panic1
    hi "What?! Why would you do that?! After all he’s put all of us through?!"

    show keitaro2 awkward1 at p5_3
    voice audio.keitaro_v_well2
    k "W-Well, I just think he deserves another chance."

    show hiro angry3 at p5_5
    voice audio.hiro_v_ugh2
    hi "You already gave him plenty of chances back at the sportsfest AND the beach! How much more do you think he deserves?!"

    show keitaro2 worry1 at p5_3
    voice audio.keitaro_v_thinking5a
    k "I know you guys might think this is unfair, especially after all he’s done to us…"

    show keitaro2 compassion3 at p5_3
    voice audio.keitaro_v_but1
    k "But I believe Taiga deserves another chance. Just like how the scoutmasters listened to all of us about the whole situation."

    show keitaro2 talking3 at p5_3
    voice audio.keitaro_v_unsure1
    k "We have to try and forgive him. Who knows, maybe one day we’ll be able to understand why he did this in the first place."

    show keitaro2 sad1 at p5_3
    k "If we let him get kicked out, he’ll never learn from his mistakes…"

    show keitaro2 compassion2 at p5_3
    voice audio.keitaro_v_thinking5a
    k "I still haven’t given up on really being friends with him."

    show hunter confused1 at p5_2
    voice audio.hunter_v_confused3
    hu "Even after everything, you really still want to be friends with him? "

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_1
    show natsumi talking2 at p5_1
    voice audio.natsumi_v_unsure2
    n "Well, it’s not like I’m opposed to the idea of forgiving Taiga, but he should still be reprimanded for his actions…"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_4
    show yoichi angry1 at p5_4
    voice audio.yoichi_v_unimpressed2
    yi "Quit whining, idiots! Keitaro was the one there, and he made the decision he thought was best!"
    yi "As much as I hate the guy, if that’s Keitaro’s decision, then that means that it’s what he thinks is the right thing to do."

    hide hiro_camp
    hide hiro angry3
    show hiro2_camp at p5_5
    show hiro2 sigh3 at p5_5
    voice audio.hiro_v_sigh1
    hi "*sigh* I knew he’d say something like this… And you know I can’t do anything about it either. "

    show hunter talking2 at p5_2
    voice audio.hunter_v_agree1b
    hu "I guess you’re right… We just have to trust Keitaro, just like how we did back then! He knows what’s best for everyone after all."

    show hiro2 worry1 at p5_5
    voice audio.hiro_v_thinking3a
    hi "I just don’t want him coming after you again, Keitaro…"

    show yoichi playful1 at p5_4
    voice audio.yoichi_v_compassion1c
    yi "You don’t have to worry about that, Torch-head! I’m just as pissed at the guy as you are."

    show yoichi confident3 at p5_4
    voice audio.yoichi_v_hah1
    yi "If he tries to hurt Keitaro again, I won’t hold back – I’ll kick his ass for real!"

    show natsumi_camp at p6_1
    show natsumi surprised1 at p6_1
    show hunter_camp at p6_2
    show hunter surprised1 at p6_2
    show keitaro2_camp at p6_3
    show keitaro2 compassion3 at p6_3
    show hiro2_camp at p6_5
    show hiro2 normal1 at p6_5
    show yoichi_camp at p6_4
    show yoichi normal1 at p6_4
    with move

    show yoshinori_camp at p6_6
    show yoshinori talking1 at p6_6
    with dissolve

    hide keitaro2_camp
    hide keitaro2 surprised1
    hide hiro2_camp
    hide hiro2 normal1
    show keitaro_camp at p6_3
    show keitaro surprised1 at p6_3
    show hiro_camp at p6_5
    show hiro surprised1 at p6_5
    voice audio.yoshinori_v_surprised4a
    yo "Oh, great! You guys are all geared up! I want you all to assemble at the obstacle course for today’s activity! "

    show yoshinori excited1 at p6_6
    voice audio.yoshinori_v_laugh1
    yo "I have big news for everyone!"

    hide yoshinori_camp
    hide yoshinori excited1
    with dissolve

    show natsumi talking1 at p6_1
    voice audio.natsumi_v_rush2
    n "That’s our cue. Let’s go, guys!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music camping_time loop

    show hunter_camp at p7_1d
    show hunter normal1 at p7_1d
    show yoichi_camp at p7_2d
    show yoichi normal1 at p7_2d
    show keitaro_camp at p7_3d
    show keitaro normal1 at p7_3d
    show natsumi_camp at p7_4d
    show natsumi normal1 at p7_4d
    show hiro_camp at p7_5d
    show hiro normal1 at p7_5d
    show seto_camp at p7_6d
    show seto talking3 at p7_6d
    show felix_camp at p7_7d
    show felix normal2 at p7_7d
    voice audio.seto_v_greeting1c
    s "Oh hey, guys! Excited for the new activity? "

    show keitaro talking1 at p7_3d
    voice audio.keitaro_v_greeting3
    k "Hi, Seto and Felix! Yeah, we’re really curious to find out what it is."

    show natsumi amazed1 at p7_4d
    voice audio.natsumi_v_unsure1
    n "Well, since we’re all here at the obstacle course, I guess it’ll be something physical!"

    show yoichi annoyed1 at p7_2d
    voice audio.yoichi_v_annoyed5b1
    yi "Thank God. That’s actually a lot better than lame arts and crafts."

    show felix talking3 at p7_7d
    voice audio.felix_v_oh2
    f "By the way, Keitaro, we heard the news. We’re so glad that you and Yoichi are safe from expulsion now…"

    voice audio.seto_v_agree3b
    s "Oh, yeah… Who knew it was Taiga all along…?"

    show seto thinking3 at p7_6d
    voice audio.seto_v_conjunction3c
    s "Although, thinking about it, he’s kind of an ass, so it’s not that surprising."

    show felix worry2 at p7_7d
    voice audio.felix_v_relief2c
    f "I was really sad for a while… I thought Keitaro was going to be expelled. I thought one of my new friends was going away…"

    show felix talking3 at p7_7d
    voice audio.felix_v_laugh1a
    f "It’s such a relief to know you’re staying!"

    show seto talking5 at p7_6d
    voice audio.seto_v_celebrate4
    s "I guess your investigation really paid off, huh?"

    show keitaro awkward1 at p7_3d
    voice audio.keitaro_v_well1
    k "Well, I have to admit that what these guys did was really reckless, but I’m really grateful at the same time."

    show yoichi annoyed1 at p7_2d
    voice audio.yoichi_v_rush4f1
    yi "Come on. I know you’re just mad because we did all the fun stuff without you."

    show hiro laugh1 at p7_5d
    voice audio.hiro_v_laugh1
    hi "Haha! We couldn’t have had him with us even if we wanted to! Keitaro was too sick to move after all!"

    voice audio.yoshinori_v_greeting1
    yo "Attention!"

    show natsumi surprised1 at p7_4d
    voice audio.natsumi_v_surprised1
    n "Oh! I think the scoutmaster is about to announce something now!"

    hide natsumi_camp
    hide natsumi surprised1
    hide yoichi_camp
    hide yoichi annoyed1
    hide keitaro_camp
    hide keitaro awkward3
    hide hunter_camp
    hide hunter normal1
    hide hiro_camp
    hide hiro laugh1
    hide seto_camp
    hide seto talking5
    hide felix_camp
    hide felix talking3
    with dissolve

    show yoshinori_camp at left2
    show yoshinori talking2 at left2
    show aiden_camp at right2
    show aiden normal2 at right2
    with dissolve

    voice audio.yoshinori_v_goodmorning1a
    yo "Good morning, scouts! "
    yo "Since it’s a beautiful day today, we’ve decided this is the best time to have our weekly physical activity with Scoutmaster Aiden as your guide!"
    yo "And you heard that right! Sir Aiden here has been promoted to an official scoutmaster! I expect you all to give him the respect he deserves!"

    show aiden talking1 at right2
    voice audio.aiden_v_atyourservice1
    a "I-It’s my pleasure to finally be a scoutmaster to all of you! Please take care of me!"

    show yoshinori laugh1 at left2
    voice audio.yoshinori_v_laugh3
    yo "Haha, Aiden! I think it’s supposed to be the other way around!"

    show aiden talking2 at right2
    voice audio.aiden_v_hey1
    a "Hey, I’m still new to this, so take it easy on me, Yoshi!"

    show yoshinori talking1 at left2
    voice audio.Yoshinori_v_conjunction1a
    yo "As I was saying, I’m expecting everyone here to follow his orders and most importantly, not to forget to have fun in this activity!"
    yo "Take it from here, Aiden!"

    show aiden grin1 at right2
    voice audio.aiden_v_gratitude1
    a "Thanks, Yoshi!"

    show aiden talking2 at right2
    voice audio.aiden_v_agree3m
    a "Alright, campers! Like Yoshi said, we’re gonna have our weekly physical activity!"
    a "Our obstacle course has a lot of things to offer that will get your blood pumping."

    voice audio.aiden_v_gottawork1
    a "You can choose any activity you like as long as you finish the quota I prepared for each sport activity!"
    a "You can do this alone or with a friend. Just approach me for any details you might need, alright?"

    voice audio.aiden_v_thinking1
    a "But before anything else, I want you guys to change into something appropriate for your activity."

    show aiden talking1 at right2
    voice audio.aiden_v_needtodo1
    a "We’ve prepared some P.E. uniforms in the locker rooms for you to change into! If you’d rather participate in one of the swimming activities, make sure to grab your suit!"

    show aiden grin1 at right2

    a "That will be all!"

    hide yoshinori_camp
    hide yoshinori talking1
    hide aiden_camp
    hide aiden grin1
    with dissolve

    show hunter_camp at p7_1d
    show hunter normal1 at p7_1d
    show yoichi_camp at p7_2d
    show yoichi normal1 at p7_2d
    show keitaro_camp at p7_3d
    show keitaro excited2 at p7_3d
    show natsumi_camp at p7_4d
    show natsumi normal1 at p7_4d
    show hiro_camp at p7_5d
    show hiro normal1 at p7_5d
    show seto_camp at p7_6d
    show seto excited2 at p7_6d
    show felix_camp at p7_7d
    show felix normal2 at p7_7d
    with dissolve

    voice audio.keitaro_v_excited4a
    k "Oh, this sounds like fun! "

    show natsumi talking1 at p7_4d
    voice audio.natsumi_v_excited1
    n "This will be especially good for you, Keitaro! You’ve been in bed sick the last few days, and I’m sure your body could use the extra exercise!"

    show hunter_camp at p10_1a
    show hunter talking1 at p10_1a
    show yoichi_camp at p10_2a
    show yoichi normal1 at p10_2a
    show keitaro_camp at p10_3a
    show keitaro excited2 at p10_3a
    show natsumi_camp at p10_4a
    show natsumi talking1 at p10_4a
    show hiro_camp at p10_5a
    show hiro normal1 at p10_5a
    show seto_camp at p10_6a
    show seto excited2 at p10_6a
    show felix_camp at p10_7a
    show felix normal2 at p10_7a
    with move

    show eduard_camp at p10_9a
    show eduard sad4 at p10_9a
    show lee_camp at p10_10a
    show lee sad3 at p10_10a
    with dissolve

    voice audio.hunter_v_surprised1
    hu "Oh, there’s Eduard and Lee… Huh. Looks like Taiga’s not with them this time."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p10_4a
    show natsumi2 thinking1 at p10_4a
    voice audio.natsumi_v_thinking1
    n "Hmm… And judging from their faces, they don’t seem like they’re having a good day."

    show hiro playful2 at p10_5a
    voice audio.hiro_v_boastful3b
    hi "Heh. They’re probably down because their great overlord got busted. "

    show keitaro worry1 at p10_3a
    voice audio.keitaro_v_hiro5
    k "H-Hiro, don’t say that… Eduard and Lee didn’t do anything to help Taiga frame me… They didn’t even try to cover for him."

    voice audio.keitaro_v_unsure1
    k "M-Maybe we should go talk to them and invite them to our group?"

    show seto talking3 at p10_6a
    voice audio.seto_v_thinking2a
    s "I wouldn’t do that if I were you… I heard Taiga screaming at them from the cabin next door, even with my music on."

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at p10_3a
    show keitaro2 worry3 at p10_3a
    voice audio.keitaro_v_doubt1
    k "R-Really? W-Well… That does sound like something Taiga would do…"

    show keitaro2 confused3 at p10_3a
    voice audio.keitaro_v_confused2
    k "Did you hear what Taiga was angry about? "

    show seto talking5 at p10_6a
    voice audio.seto_v_disagree1b
    s "Beats me. The second he started screaming, I bolted out of there."

    show keitaro2 sad1 at p10_3a
    voice audio.keitaro_v_isee2
    k "I see… I hope they settle things with Taiga soon…"

    show felix talking1 at p10_7a
    voice audio.felix_v_thinking1d
    f "Even after all the things Taiga did to you, you’re still worried about him… "

    show hiro talking2 at p10_5a
    voice audio.hiro_v_agree4c
    hi "Yeah, that’s what we told him after we figured out he decided to give Taiga a second chance."

    show seto annoyed2 at p10_6a

    s "I got to hand it to you, Keitaro. If I were in your shoes, I would’ve asked the Scoutmasters to kick him out by now!"

    show felix talking4 at p10_7a
    voice audio.felix_v_agree7b
    f "Me too… "

    show keitaro2 panic1 at p10_3a
    voice audio.keitaro_v_aah2
    k "Ah…"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p10_4a
    show natsumi talking1 at p10_4a
    voice audio.natsumi_v_conjunction1
    n "A-Anyway! We should go ahead and change into our uniforms! Scoutmaster Aiden is waiting for us."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Taiga wasn’t with us during the assembly…{/i}"
    k "{i}He’s still probably too upset to come out after all that’s happened…{/i}"
    k "{i}And for him to lash out at Eduard and Lee like that… it’s no wonder they were upset… I hope everything turns out alright for them...{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music camping_time loop

    show seto_swim at p7_1d
    show seto normal1 at p7_1d
    show natsumi_swim at p7_2d
    show natsumi talking1 at p7_2d
    show hiro_pe at p7_3d
    show hiro normal2 at p7_3d
    show keitaro_pe at p7_4d
    show keitaro normal1 at p7_4d
    show yoichi_pe at p7_5d
    show yoichi normal1 at p7_5d
    show hunter2_pe at p7_6d
    show hunter2 normal1 at p7_6d
    show felix_pe at p7_7d
    show felix normal1 at p7_7d

    n "Alright! We’re good to go!"

    show keitaro surprised1 at p7_4d
    voice audio.keitaro_v_oh3
    k "Oh! It looks like you and Seto are going swimming?"

    voice audio.natsumi_v_agree3a
    n "Exactly, Keitaro! It’s our favorite exercise, after all!"

    show seto talking3 at p7_1d
    voice audio.seto_v_agree1c
    s "Haha! Yup~! Natsumi here is my only swimming buddy around here!"

    voice audio.seto_v_confused1c
    s "How about you, guys? What are you all gonna do?"

    show hunter2 thinking2 at p7_6d
    voice audio.hunter_v_thinking2
    hu "Hmm… I’m not really good at intensive sports like that… "

    show felix talking2 at p7_7d
    voice audio.felix_v_sympathy4
    f "Me neither… "

    show natsumi surprised2 at p7_2d
    voice audio.natsumi_v_surprised1
    n "Oh, I know, Hunter! How about you and Felix go for a jog around the track? You can take your time and go as slow as you like!"

    show felix talking2 at p7_7d
    voice audio.felix_v_oh4
    f "Oh… Brisk walking sounds nice."

    hide hunter2_pe
    hide hunter2 thinking2
    show hunter_pe at p7_6d
    show hunter talking2 at p7_6d
    voice audio.hunter_v_agree2a
    hu "Yeah! I think we can manage to do some light jogging!"

    hide yoichi_pe
    hide yoichi normal1
    show yoichi2_pe at p7_5d
    show yoichi2 annoyed1 at p7_5d
    voice audio.yoichi_v_confused1
    yi "Swimming? Jogging? What is this, some kind of cardio-zumba class?"

    show yoichi2 playful1 at p7_5d
    voice audio.yoichi_v_annoyed2
    yi "If you guys want real exercise, you should take it up a notch! I’m talking about wrestling, weightlifting, boxing! You know? Real sports!"

    show hiro angry1 at p7_3d
    voice audio.hiro_v_shush1
    hi "Shut up, Wolfboy! Not everyone is a meathead like you. "

    show yoichi2 playful3 at p7_5d
    voice audio.yoichi_v_hah2
    yi "Hah! You’re all skin and bones!"

    show yoichi2 confused1 at p7_5d
    voice audio.yoichi_v_keitaro9
    yi "Don’t you think Torch-head would be a lot hotter with muscles, Keitaro?"

    hide keitaro_pe
    hide keitaro surprised1
    show keitaro2_pe at p7_4d
    show keitaro2 thinking1 at p7_4d
    voice audio.keitaro_v_well2
    k "W-Well…"

    voice audio.hiro_v_hey2
    hi "That’s not fair! You already have a huge lead when it comes to muscles, Wolfboy!"

    show yoichi2 annoyed1 at p7_5d
    voice audio.yoichi_v_annoyed2
    yi "Psh! What a lame excuse. Just admit that you’re a weakling compared to me!"

    show hiro worry1 at p7_3d
    voice audio.hiro_v_disagree2
    hi "No, I’m not!"

    show yoichi2 playful3 at p7_5d
    voice audio.yoichi_v_hah1
    yi "Yes, you are."

    show hiro angry5 at p7_3d
    voice audio.hiro_v_disagree1
    hi "No, I’m not!!!"

    show yoichi2 playful1 at p7_5d
    voice audio.yoichi_v_lame2
    yi "You’re weak. W-E-A-K."

    show seto thinking3 at p7_1d
    voice audio.seto_v_thinking3a
    s "Hmm… I guess I’m already used to seeing them like this~"

    show hunter talking2 at p7_6d
    voice audio.hunter_v_conjunction2c
    hu "And it doesn’t look like they’re gonna stop bickering anytime soon… "

    show felix talking1 at p7_7d
    voice audio.felix_v_thinking1b
    f "Umm… Maybe we should go ahead with our activities?"

    hide keitaro2_pe
    hide keitaro2 thinking1
    show keitaro_pe at p7_4d
    show keitaro talking3 at p7_4d
    voice audio.keitaro_v_well1
    k "Well, yeah… Please go ahead, guys – we’ll catch up to you, hehe."

    show natsumi laugh1 at p7_2d
    voice audio.natsumi_v_laugh2
    n "Haha! Good luck handling those two, Keitaro!"

    hide seto_swim
    hide seto thinking3
    hide natsumi_swim
    hide natsumi laugh1
    hide hunter_pe
    hide hunter talking2
    hide felix_pe
    hide felix talking1
    with dissolve

    show hiro_pe at left
    show hiro angry4 at left
    show keitaro_pe at center
    show keitaro awkward1 at center
    show yoichi2_pe at right
    show yoichi2 playful1 at right
    with move

    voice audio.hiro_v_angry3
    hi "How many times do I have to tell you?! I’m not a weakling!"

    voice audio.yoichi_v_hah1
    yi "You have a fireball as a head and a stick for a body. Be grateful I call you Torch-head rather than Matchstick-boy."

    show hiro talking3 at left
    voice audio.hiro_v_insult1
    hi "You stupid…!"

    hide keitaro_pe
    hide keitaro awkward1
    show keitaro2_pe at center
    show keitaro2 worry1 at center
    voice audio.keitaro_v_stopit1
    k "G-Guys, cut it out. The others have already decided what they wanted to do for the activity, and you two are still arguing…"

    show hiro annoyed1 at left
    voice audio.hiro_v_hmph2
    hi "It’s all this Wolfboy’s fault! He started it!"

    hide yoichi2_pe
    hide yoichi2 playful1
    show yoichi_pe at right
    show yoichi talking5 at right
    voice audio.yoichi_v_hey2
    yi "Hey! You’re the one who called me a meathead first!"

    show yoichi talking1 at right
    voice audio.yoichi_v_apology5
    yi "Since you’re being so stubborn, why don’t you just join me and Keitaro for our activity?"
    yi "I’m sure Keitaro is strong enough to keep up with me, but I’m not so sure about you!"

    show keitaro2 panic1 at center
    voice audio.keitaro_v_surprised2
    k "E-Eh? Since when did I—"

    show hiro angry4 at left
    voice audio.hiro_v_angry3
    hi "Grrr! If you want a challenge, then fine! I’ll show you that I’m just as tough as you! "

    show yoichi laugh3 at right
    voice audio.yoichi_v_happy2
    yi "Gahahaha!!! Now, that’s more like it! "

    show hiro talking1 at left
    voice audio.hiro_v_keitaro1
    hi "Keitaro! You’ll be our judge! "

    hide yoichi_pe
    hide yoichi laugh3
    show yoichi2_pe at right
    show yoichi2 playful3 at right
    voice audio.yoichi_v_hah2
    yi "Heh! Judge? All he’ll be doing is watch you eat my dust~"

    show hiro angry1 at left
    voice audio.hiro_v_angry2
    hi "ARGH! We’ll see about that, Wolfboy! "

    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh4
    k "*sigh* Here we go again…"

    show keitaro2_pe at left
    show keitaro2 confused3 at left
    show hiro_pe at right3
    show hiro angry1 at right3
    with move

    hide yoichi2_pe
    hide yoichi2 playful3
    show yoichi_pe at right
    show yoichi angry1 at right
    voice audio.keitaro_v_thinking2
    k "Umm… Aren’t you guys taking this too seriously…?"

    voice audio.yoichi_v_disagree2
    yi "No!"

    hide keitaro2_pe
    hide keitaro2 confused3
    show keitaro_pe at left
    show keitaro sigh3 at left
    voice audio.keitaro_v_agree5c
    k "A-Alright… I’ll read these instructions from Sir Aiden…"

    show keitaro talking1 at left
    k "Since you two kept arguing about what workout to do, he just gave me a generic heavy workout routine."

    voice audio.keitaro_v_thinking1
    k "Umm… Let’s see…"
    k "“First step. Examine which part of the body needs to be worked on. The exercise should be based on what part you want to shape.”"

    show yoichi playful3 at right
    voice audio.yoichi_v_hah1
    yi "Ha! Every inch of my body is already rock hard! Torch-head’s the one with the stick body after all!"

    hide yoichi_pe
    hide yoichi playful3
    show yoichi2_pe at right
    show yoichi2 thinking2 at right
    voice audio.yoichi_v_thinking1
    yi "Hmm… let’s see which part of your body needs working on… Oh, wait. EVERYTHING."

    show hiro angry5 at right3
    voice audio.hiro_v_angry3
    hi "Why you…! "

    hide yoichi2_pe
    hide yoichi2 thinking2
    show yoichi_pe at right
    show yoichi annoyed1 at right
    voice audio.yoichi_v_annoyed2
    yi "You have small arms, no chest, no abs, nothing!"

    show hiro angry6 at right3
    voice audio.hiro_v_hmph2
    hi "Hmph. You’re all talk. I bet all those muscles you’re so proud of is just fat misplaced all over your body!"

    show yoichi confident3 at right
    voice audio.yoichi_v_apology5
    yi "Why don’t you go ahead and touch them? They’re legit."

    hide hiro_pe
    hide hiro angry6
    show hiro2_pe at right3
    show hiro2 pout2 at right3
    hi "..."

    show yoichi playful1 at right
    voice audio.yoichi_v_conjunction1d
    yi "Well…? "

    show hiro2 angry3 at right3
    voice audio.hiro_v_hmph2
    hi "Hmph! Showoff!"

    hide hiro2_pe
    hide hiro2 angry3
    show hiro_pe at right3
    show hiro talking1 at right3
    voice audio.hiro_v_keitaro1
    hi "Keitaro! What kind of workout there involves the entire body?"

    show keitaro worry1 at left
    voice audio.keitaro_v_hiro4
    k "H-Hiro, are you sure…? You shouldn’t try and strain yourself too much. Muscles aren’t gained overnight, after all…"

    show hiro angry1 at right3
    voice audio.hiro_v_ugh2
    hi "It’s not about that! I’m just here to prove to this meathead that you don’t need muscles to be strong!"

    show keitaro talking2 at left
    voice audio.keitaro_v_agree5c
    k "A-Alright… Well…"

    show keitaro thinking2 at left
    voice audio.keitaro_v_thinking1
    k "It says here workouts that can train your entire body are swimming, wrestling, bouldering… "

    show yoichi confused3 at right
    voice audio.yoichi_v_confused1
    yi "What the hell is bouldering? "

    show hiro annoyed2 at right3
    voice audio.hiro_v_unimpressed2
    hi "You seriously don’t know? It’s rock climbing, dummy!"

    show yoichi confident3 at right
    voice audio.yoichi_v_whatever3
    yi "Whatever. Wrestling sounds nice! It gives me a chance to beat up Torch-head without getting in trouble."

    show hiro confident3 at right3
    voice audio.hiro_v_boastful3a
    hi "Heh. Sounds good to me! I’ve been wanting to give you a beating ever since I saw your annoying face!"

    show yoichi playful1 at right
    voice audio.yoichi_v_hah1
    yi "Heh~ Is that a threat?"

    show hiro talking2 at right3
    voice audio.hiro_v_agree4c
    hi "You bet it is!"

    show yoichi confident3 at right
    voice audio.yoichi_v_teasing1
    yi "Fine then. Show me what you’ve got!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound wrestling
    $ renpy.pause (1.0, hard=True)

    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play sound bonecrack
    voice audio.hiro_v_pain4a2
    hi "OW! Ow! Ow! I give up! I give up!"

    voice audio.yoichi_v_happy3
    yi "Gahahahaha!!! "

    scene bg_obstacle_day with fade
    play bgsound birds loop
    play music camping_time loop

    show keitaro_pe at left
    show keitaro sigh1 at left
    show hiro_pe at right3
    show hiro pain1 at right3
    show yoichi_pe at right
    show yoichi laugh1 at right


    voice audio.yoichi_v_happy2
    yi "Haha! I kicked your ass! It should be obvious by now that I’m way better than you at everything you can throw at me!"

    show hiro angry1 at right3
    voice audio.hiro_v_angry3
    hi "No fair! You cheated! "

    show yoichi confused3 at right
    voice audio.yoichi_v_insult3
    yi "Are you that stupid?! How can I cheat in something like wrestling?! "
    yi "Besides, why would I need to? I know I can win with just my muscles!"

    show yoichi confident3 at right
    voice audio.yoichi_v_hah2
    yi "Go ask Keitaro if I cheated! He was watching the whole time!"

    show keitaro sad1 at left
    voice audio.keitaro_v_well2
    k "W-Well… I don’t think Yoichi used any dirty tricks, Hiro…"

    hide yoichi_pe
    hide yoichi confident3
    show yoichi2_pe at right
    show yoichi2 annoyed1 at right
    voice audio.yoichi_v_annoyed2
    yi "And there you go. Fair and square."

    show hiro angry4 at right3
    voice audio.hiro_v_angry3
    hi "Grr…! I want a rematch!"

    show yoichi2 confident2 at right
    voice audio.yoichi_v_unsure1
    yi "Oh~? Are you sure you want to lose again?"

    show hiro angry1 at right3
    voice audio.hiro_v_yoichi1
    hi "Don’t get cocky, Wolfboy! You’re just lucky I toyed around with you earlier!"

    show yoichi2 annoyed1 at right
    voice audio.yoichi_v_rush4c
    yi "Oh, come on, I barely broke a sweat with you. I wouldn’t even call it working out since pinning you down is as easy as pinning a baby."

    show hiro angry3 at right3
    voice audio.hiro_v_boastful3b
    hi "You’re just scared that I might get you this time."

    show yoichi2 annoyed4 at right
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh, you’re hopeless… "

    hide yoichi2_pe
    hide yoichi2 annoyed4
    show yoichi_pe at right
    show yoichi talking1 at right
    voice audio.yoichi_v_keitaro11
    yi "Keitaro! How long should we be wrestling like this? This is starting to get boring! I need some kind of challenge!"

    hide keitaro_pe
    hide keitaro sad1
    show keitaro2_pe at left
    show keitaro2 talking2 at left
    voice audio.keitaro_v_well2
    k "W-Well, it says here that one session is enough and should take around thirty minutes…"

    show keitaro2 thinking1 at left
    voice audio.keitaro_v_thinking5a
    k "But with how it turned out… it barely lasted a minute or two…"

    hide keitaro2_pe
    hide keitaro2 thinking1
    show keitaro_pe at left
    show keitaro confused3 at left
    voice audio.keitaro_v_unsure2
    k "Maybe we should keep doing it until thirty minutes is up, I guess? "

    show hiro angry6 at right3
    voice audio.hiro_v_hmph2
    hi "Hmph! I won’t stop until I’ve beaten this meathead!"

    show yoichi angry1 at right
    voice audio.yoichi_v_grr2
    yi "Bring it on then!!!"

    hide keitaro_pe
    hide keitaero confused3
    show keitaro2_pe at left
    show keitaro2 sigh3 at left
    voice audio.keitaro_v_sigh5
    k "This is gonna be a long day…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)
    $ time_transition_day_to_sunset()

    scene bg_obstacle_sunset with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show keitaro2_pe at left
    show keitaro2 worry1 at left
    show hiro_pe at center
    show hiro angry1 at center
    show yoichi2_pe at right
    show yoichi2 annoyed4 at right
    voice audio.keitaro_v_stopit1
    k "G-Guys… You’ve been brawling for hours… Don’t you think it’s enough?"

    voice audio.yoichi_v_apology5
    yi "Hmph! Tell that to Torch-head. He just won’t quit!"

    voice audio.hiro_v_angry3
    hi "I-I’m not done with you yet!"

    hide keitaro2_pe
    hide keitaro2 worry1
    show keitaro_pe at left
    show keitaro angry1 at left
    voice audio.keitaro_v_hiro4
    k "Hiro, look at you… You’re all beaten up… I think we should call it a day…"

    hide yoichi2_pe
    hide yoichi2 annoyed4
    show yoichi_pe at right
    show yoichi confident3 at right
    voice audio.yoichi_v_agree9a1
    yi "Yeah, Keitaro’s right~! I guess a 0-23 score should prove who’s the alpha male!"

    show keitaro worry2 at left
    voice audio.keitaro_v_thinking1
    k "I-If it makes you feel better… I managed to beat Yoichi once! "

    show yoichi relief4 at right
    voice audio.yoichi_v_agree9b
    yi "Yeahhh…. Keitaro is such a strong guy~ He put up such a fight against me!"

    show hiro angry3 at center
    voice audio.hiro_v_insult2
    hi "That’s because you obviously let him win, you douchebag!"

    hide keitaro_pe
    hide keitaro worry2
    show keitaro2_pe at left
    show keitaro2 shy1 at left
    voice audio.keitaro_v_hiro7
    k "E-Either way, Hiro… it’s getting late and I think it’s time we turn in our physical activity report to Sir Aiden."

    show yoichi laugh3 at right
    voice audio.yoichi_v_happy3
    yi "Pfft. I can’t wait to see the look on Buttcheeks' face when he sees that scoreboard. You’ve lost by a landslide! Hahaha!!"

    show yoichi confident2 at right
    voice audio.yoichi_v_compassion1c
    yi "But I’ll give you credit – you’ve got guts to keep getting back up after getting your ass beat over and over!"

    show hiro angry2 at center
    voice audio.hiro_v_hmph2
    hi "Hmph! Just you wait! I’ll duel you again in a different match! And I’ll show you that I can beat you!"

    show keitaro2 sigh3 at left
    voice audio.keitaro_v_sigh5
    k "*sigh* You guys aren’t gonna stop until someone gets hurt, are you?"

    show keitaro2_pe at p5_3
    show keitaro2 sigh3 at p5_3
    show hiro_pe at p5_4
    show hiro angry1 at p5_4
    show yoichi_pe at p5_5
    show yoichi confident2 at p5_5
    with move

    show hunter_pe at p5_1
    show hunter normal2 at p5_1
    show natsumi_swim at p5_2
    show natsumi talking1 at p5_2
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Hey, guys! "

    hide keitaro2_pe
    hide keitaro2 sigh3
    show keitaro_pe at p5_3
    show keitaro talking1 at p5_3
    voice audio.keitaro_v_greeting3
    k "Oh, hey! Are you guys done with your activities too?"

    voice audio.natsumi_v_agree4a
    n "Yup! We just finished submitting our activity reports to Sir Aiden."

    show hunter talking2 at p5_1
    voice audio.hunter_v_suspicious2
    hu "How about you, guys? What did you guys decide to do?"

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_oh4
    k "Ah… We decided to do wrestling…"

    show hunter talking1 at p5_1
    voice audio.hunter_v_surprised2
    hu "Oh! So, that’s why I kept seeing Hiro pinned to the ground whenever I passed by!"

    show hiro annoyed1 at p5_4
    voice audio.hiro_v_hmph2
    hi "Hmph. Thanks for pointing that out, Hunter."

    hide natsumi_swim
    hide natsumi talking1
    show natsumi2_swim at p5_2
    show natsumi2 confused2 at p5_2

    n "W-Wrestling…? Isn’t that too much for you, Keitaro? You just recovered from being sick! The last thing you need is to get beat up by Yoichi!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_hey1
    yi "Hey! Believe it or not, Keitaro is actually pretty good at fighting. He managed to pin me down a few times!"

    show natsumi2 surprised1 at p5_2
    voice audio.natsumi_v_doubt1
    n "R-Really…? That’s sounds so… unexpected."

    show hiro angry3 at p5_4
    voice audio.hiro_v_unimpressed2
    hi "Of course it does! Wolfboy is letting Keitaro win on purpose!"

    show hiro playful2 at p5_4
    voice audio.hiro_v_boastful3a
    hi "He probably likes it when Keitaro dominates him like that anyway~"

    show yoichi angry6 at p5_5
    voice audio.yoichi_v_hey2
    yi "H-Hey! Take that back, Torch-head!!"

    show hunter laugh1 at p5_1
    voice audio.hunter_v_laugh2
    hu "It looks like Keitaro is a lot stronger than we thought…"

    hide natsumi2_swim
    hide natsumi2 surprised1
    show natsumi_swim at p5_2
    show natsumi talking1 at p5_2
    voice audio.natsumi_v_conjunction1
    n "Anyway, I’m still soaking wet! Anyone want to join me in the showers?"

    show hunter surprised3 at p5_1
    voice audio.hunter_v_surprised2
    hu "Ah! I do, Natsumi! I’m all sweaty from my jog…"

    show natsumi talking4 at p5_2
    voice audio.natsumi_v_surprised2
    n "And you three look like you could use it as well! You’re all dirty from all that wrestling on the ground!"

    show hiro tired2 at p5_4
    voice audio.hiro_v_annoyed1
    hi "You can say that again! I smell like Yoichi, and that’s disgusting!"

    show keitaro talking3 at p5_3
    voice audio.keitaro_v_aah2
    k "A-Ah you guys go ahead, I still need to submit this form to Sir Aiden. "

    show yoichi talking2 at p5_5
    voice audio.yoichi_v_thinking1
    yi "I’ll come along with you. I don’t wanna take a bath anyway!"

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_yoichi4
    k "Yoichi, you need to take a bath! You’re covered in dirt and grime!"
    k "You don’t want to get that all over your bed, do you?"

    hide yoichi_pe
    hide yoichi talking2
    show yoichi2_pe at p5_5
    show yoichi2 sigh1 at p5_5
    voice audio.yoichi_v_agree3c
    yi "Fine. If you say so."

    show natsumi amazed1 at p5_2
    voice audio.natsumi_v_amazed2
    n "Wow, Keitaro! I’m really surprised you can convince Yoichi to take a bath just like that!"

    show yoichi2 angry1 at p5_5
    voice audio.yoichi_v_rage3
    yi "Shut up, Mr. Perfect."

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_keitaro10
    yi "And Keitaro, you better catch up with me in the showers! Got it?"

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh3
    k "Haha! Don’t worry, I will!"

    show natsumi talking1 at p5_2
    voice audio.natsumi_v_agree5a
    n "Alright then! Let’s see each other in the cabin later!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_bathroom_sunset with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound sfxloop_shower loop

    show natsumi_naked at p4_1
    show natsumi relief4 at p4_1
    show hunter_naked at p4_2
    show hunter sigh1 at p4_2
    show hiro_naked at p4_3
    show hiro normal2 at p4_3
    show yoichi_naked at p4_4
    show yoichi normal1 at p4_4
    voice audio.natsumi_v_relief2
    n "Ahh~ That was really nice~ A bath is so relaxing after a good workout!"

    voice audio.hunter_v_yawn1b3
    hu "*yawn* Yeah… I could really use a nap right about now…"

    show natsumi laugh1 at p4_1
    voice audio.natsumi_v_laugh2
    n "Haha! Me too, Hunter! But I’ll probably finish up my chores for the day first."

    show hunter talking1 at p4_2
    voice audio.hunter_v_natsumi2
    hu "You need to take a break sometimes too, you know…"

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_dontworry1
    n "It’s alright! I’m not out of energy just yet, after all!"
    n "Anyway, we should go ahead and change now."

    show hunter talking2 at p4_2
    voice audio.hunter_v_surprised2
    hu "Oh, alright. I left my clothes outside. I can just change there."

    show natsumi talking4 at p4_1
    voice audio.natsumi_v_guys1a
    n "Hiro, Yoichi, we’re headed out!"
    n "Make sure to turn off the heater when you come out, alright?"

    hide yoichi_naked
    hide yoichi normal1
    show yoichi2_naked at p4_4
    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_agree3
    yi "Yeah, sure. Whatever."

    hide natsumi_naked
    hide natsumi talking4
    hide hunter_naked
    hide hunter talking2
    with dissolve

    show hiro_naked at left2
    show hiro angry1 at left2
    show yoichi2_naked at right2
    show yoichi2 annoyed1 at right2
    with move

    voice audio.hiro_v_hey2
    hi "Hey! Wolfboy! Are you done with the soap yet?! What’s taking you so long with that—"

    hide yoichi2_naked
    hide yoichi2 annoyed1
    show yoichi_naked at right2
    show yoichi angry5 at right2
    voice audio.yoichi_v_apology3
    yi "There. Stop complaining." with vpunch

    show hiro angry4 at left2
    voice audio.hiro_v_ugh2
    hi "Ugh! Why do you always have to throw stuff at me?!"

    show yoichi angry1 at right2
    voice audio.yoichi_v_grr2
    yi "I already hate taking baths, and now you’re making it worse with all your whining!"

    voice audio.yoichi_v_ignored2
    yi "I know you’re still mad because I owned you in that wrestling competition, but can’t you give me a break for now at least?!"

    show hiro annoyed4 at left2
    voice audio.hiro_v_nah2
    hi "Psh! Of course you would win that, being a meathead is your specialty after all! Try competing with me at cooking and see if you stand a chance!"

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_apology5
    yi "Hmph. Cooking isn’t that hard. And why should I even bother? As if Keitaro cares about that!"

    show hiro playful3 at left2
    voice audio.hiro_v_sooo1
    hi "Oh, so you wanna play the comparing game now, huh? Alright then!"

    show hiro confident3 at left2
    voice audio.hiro_v_boastful3a
    hi "I can cook, clean and more importantly, I’ve known Keitaro for much longer! I’m basically a perfect partner for him! "

    show hiro confused1 at left2
    voice audio.hiro_v_question4
    hi "And what can you do? Flex in front of him the whole day?"
    hi "You’re all talk, but you really can’t give anything to Keitaro besides those muscles of yours."

    hide yoichi_naked
    hide yoichi annoyed1
    show yoichi2_naked at right2
    show yoichi2 playful1 at right2
    voice audio.yoichi_v_yeah3
    yi "Yeah, yeah, alright. You can do all of those things. But can you protect him? No."

    show yoichi2 confident3 at right2
    voice audio.yoichi_v_hah2
    yi "You’d probably pee your pants and run away, leaving him at the first sign of trouble! I don't remember you backing him up when the old man yelled at him."

    show hiro angry3 at left2
    voice audio.hiro_v_annoyed2
    hi "Ugh. You know what? There’s really no use arguing with you anymore."

    show hiro confident2 at left2
    voice audio.hiro_v_boastful3b
    hi "It’s all about skill after all!"

    show yoichi2 confused3 at right2
    voice audio.yoichi_v_confused1
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    yi "Huh?"

    play music opposites_attract loop
    show hiro talking3 at left2
    voice audio.hiro_v_well1
    hi "All I’m saying is that none of those things will matter if you don’t know how to make Keitaro happy!"

    voice audio.hiro_v_agree4c
    hi "Yeah, sure you have that body. But that’s not gonna last forever, and Keitaro will get tired of it eventually… Unless you have the 'skill' to make it last."

    hide hiro_naked
    hide hiro talking3
    show hiro2_naked at left2
    show hiro2 confident2 at left2
    voice audio.hiro_v_sigh1
    hi "But what should Keitaro expect from you anyway? You’re a meathead after all~"

    show yoichi2 angry1 at right2
    voice audio.yoichi_v_doubt1
    yi "What the hell are you trying to say? You don’t think I’m good at handling him?!"

    show yoichi2 confident3 at right2
    voice audio.yoichi_v_confident2
    yi "I’ll have you know that Keitaro loves it so much that he keeps coming back for more!"

    show hiro2 playful1 at left2
    voice audio.hiro_v_scheming2
    hi "Hehe, maybe he just feels bad for you~"

    hide yoichi2_naked
    hide yoichi2 confident3
    show yoichi_naked at right2
    show yoichi talking5 at right2
    voice audio.yoichi_v_what3
    yi "What?! No way! I know he loves it!"

    show yoichi playful3 at right2
    voice audio.yoichi_v_unimpressed4
    yi "I’m way more skilled in stuff like this than you!"

    show hiro2 playful2 at left2
    voice audio.hiro_v_sarcastic3
    hi "Oh yeah? Prove it. "

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Oh yeah? Prove it.{fast} "
        "Fine!" if score_yoichi >= 0:
            $ working = True
            $ score_yoichi -= 2
            hide yoichi_naked
            hide yoichi playful3
            show yoichi2_naked at right2
            show yoichi2 angry1 at right2
            voice audio.yoichi_v_agree3a
            yi "You want me to prove it to you, huh?! Fine then!"

            hide yoichi2_naked
            hide yoichi2 angry1
            show yoichi_naked at right2
            show yoichi angry1 at right2
            voice audio.yoichi_v_loadof7
            yi "I’ll show you how much I can handle Keitaro! You’re gonna regret asking for this! "

            show yoichi_naked at center
            show yoichi angry1 at center
            with move

            hide hiro2_naked
            hide hiro2 playful1
            show hiro_naked at left2
            show hiro panic2 at left2
            voice audio.hiro_v_wait1
            hi "W-Wait, what the hell do you think you’re doing?!"

            show hiro angry1 at left2
            voice audio.hiro_v_ugh2
            hi "Get away from me, you creep!"

            show yoichi_naked at right2
            show yoichi confused3 at right2
            with move

            voice audio.yoichi_v_insult2
            yi "You told me to prove it, didn’t you?! I’m just doing what you asked for!"

            show hiro talking2 at left2
            voice audio.hiro_v_laugh2
            hi "Were you seriously thinking I was talking about that?!"

            show hiro talking1 at left2
            voice audio.hiro_v_insult1
            hi "When I said making Keitaro happy, I meant making him laugh you moron!"

            show hiro laugh2 at left2
            voice audio.hiro_v_laugh1
            hi "HAHA! You really are a perverted dog!"

            show yoichi angry1 at right2
            voice audio.yoichi_v_rage4
            yi "S-Shut up! It’s not my fault I took it that way! You’re the one who made it sound perverted in the first place!"

            voice audio.hiro_v_laugh1
            hi "Hahaha! I finally got even with you!"

            show hiro laugh3 at left2
            voice audio.hiro_v_boastful3a
            hi "This is so classic! You should’ve seen your face! "

            show yoichi angry5 at right2
            voice audio.yoichi_v_rage1
            yi "I-I said SHUT UP!!" with vpunch

            show hiro laugh3 at left2
            voice audio.hiro_v_laugh1
            hi "Hahaha! You totally cracked me up, Wolfboy! Thanks for making my day~!"

            hide hiro_naked
            hide hiro laugh3
            show hiro2_naked at left2
            show hiro2 playful1 at left2
            voice audio.hiro_v_conjunction3
            hi "Anyway~ Since you’re obviously in so much heat, I’ll give you some privacy~"

            show hiro2 talking2 at left2
            voice audio.hiro_v_goodbye1
            hi "Just don’t clog up the drain too much with your stuff, alright? Seeya~!"

            hide hiro2_naked
            hide hiro2 talking2
            with dissolve

            hide yoichi_naked
            hide yoichi angry5
            show yoichi2_naked at right2
            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_grr3
            yi "That’s stupid little…"
        "Maybe I will!" if score_yoichi >= 0:
            $ working = True
            $ score_yoichi -= 1
            hide yoichi_naked
            hide yoichi playful3
            show yoichi2_naked at right2
            show yoichi2 talking4 at right2
            voice audio.yoichi_v_annoyed2
            yi "Maybe I will!"

            hide yoichi2_naked
            hide yoichi2 talking4
            show yoichi_naked at right2
            show yoichi angry1 at right2
            voice audio.yoichi_v_loadof7
            yi "I’ll show you how much I can handle Keitaro! You’re gonna regret asking for this! "

            show yoichi_naked at center
            show yoichi angry1 at center
            with move

            hide hiro2_naked
            hide hiro2 playful1
            show hiro_naked at left2
            show hiro panic2 at left2
            voice audio.hiro_v_wait1
            hi "W-Wait, what the hell do you think you’re doing?!"

            show hiro angry1 at left2
            voice audio.hiro_v_ugh2
            hi "Get away from me, you creep!"

            show yoichi_naked at right2
            show yoichi confused3 at right2
            with move

            voice audio.yoichi_v_insult2
            yi "You said that I should prove it, didn’t you?! I’m just doing what you asked for, you airhead!"

            show hiro talking2 at left2
            voice audio.hiro_v_laugh2
            hi "Were you seriously thinking I was talking about that?!"

            show hiro talking1 at left2
            voice audio.hiro_v_insult1
            hi "When I said making Keitaro happy, I meant making him laugh you moron!"

            show hiro laugh2 at left2
            voice audio.hiro_v_laugh1
            hi "HAHA! You really are a perverted dog!"

            show yoichi angry1 at right2
            voice audio.yoichi_v_rage4
            yi "S-Shut up! It’s not my fault I took it that way! You’re the one who made it sound perverted in the first place!"

            voice audio.hiro_v_laugh1
            hi "Hahaha! I finally got even with you!"

            show hiro laugh3 at left2
            voice audio.hiro_v_boastful3a
            hi "This is so classic! You should’ve seen your face! "

            show yoichi angry5 at right2
            voice audio.yoichi_v_rage1
            yi "I-I said SHUT UP!!" with vpunch

            show hiro laugh3 at left2
            voice audio.hiro_v_laugh1
            hi "Hahaha! You totally cracked me up, Wolfboy! Thanks for making my day~!"

            hide hiro_naked
            hide hiro laugh3
            show hiro2_naked at left2
            show hiro2 playful1 at left2
            voice audio.hiro_v_conjunction3
            hi "Anyway~ Since you’re obviously in so much heat, I’ll give you some privacy~"

            show hiro2 talking2 at left2
            voice audio.hiro_v_goodbye1
            hi "Just don’t clog up the drain too much with your stuff, alright? Seeya~!"

            hide hiro2_naked
            hide hiro2 talking2
            with dissolve

            hide yoichi_naked
            hide yoichi angry5
            show yoichi2_naked at right2
            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_grr3
            yi "That’s stupid little…"
        "As if!":
            $ working = True
            $ score_yoichi += 1
            show yoichi playful3 at right2
            voice audio.yoichi_v_hah2
            yi "As if! I don’t want to waste my time with you!"

            show yoichi angry1 at right2
            voice audio.yoichi_v_hah1
            yi "You’re not even worth pleasing, unlike Keitaro!"

            show yoichi confident2 at right2
            voice audio.yoichi_v_hah2
            yi "Besides, my sausage is way too big. I doubt you’d be able to handle it anyway!"

            show hiro2 confused1 at left2
            voice audio.hiro_v_question2
            hi "S-Sausage?"

            hide hiro2_naked
            hide hiro2 confused1
            show hiro_naked at left2
            show hiro laugh3 at left2
            voice audio.hiro_v_laugh1
            hi "BAHAHAHAH!!!!"

            show hiro talking2 at left2
            voice audio.hiro_v_laugh2
            hi "Were you seriously thinking I was talking about that?!"

            show hiro talking1 at left2
            voice audio.hiro_v_insult1
            hi "When I said making Keitaro happy, I meant making him laugh you moron!"

            show hiro laugh2 at left2
            voice audio.hiro_v_laugh1
            hi "HAHA! You really are a perverted dog!"

            show yoichi angry1 at right2
            voice audio.yoichi_v_rage4
            yi "S-Shut up! It’s not my fault I took it that way! You’re the one who made it sound perverted in the first place!"

            voice audio.hiro_v_laugh1
            hi "Hahaha! I finally got even with you!"

            show hiro laugh3 at left2
            voice audio.hiro_v_boastful3a
            hi "This is so classic! You should’ve seen your face! "

            show yoichi angry5 at right2
            voice audio.yoichi_v_rage1
            yi "I-I said SHUT UP!!" with vpunch

            show hiro laugh3 at left2
            voice audio.hiro_v_laugh1
            hi "Hahaha! You totally cracked me up, Wolfboy! Thanks for making my day~!"

            hide hiro_naked
            hide hiro laugh3
            show hiro2_naked at left2
            show hiro2 playful1 at left2
            voice audio.hiro_v_conjunction3
            hi "Anyway~ Since you’re obviously in so much heat, I’ll give you some privacy~"

            show hiro2 talking2 at left2
            voice audio.hiro_v_goodbye1
            hi "Just don’t clog up the drain too much with your stuff, alright? Seeya~!"

            hide hiro2_naked
            hide hiro2 talking2
            with dissolve

            hide yoichi_naked
            hide yoichi angry5
            show yoichi2_naked at right2
            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_grr3
            yi "That’s stupid little…"
        "No freaking way!":
            $ working = True
            $ score_yoichi += 2
            show yoichi angry1 at right2
            voice audio.yoichi_v_what3
            yi "What?! No freaking way! Why would I ever wanna do it with you?! "

            show yoichi angry1 at right2
            voice audio.yoichi_v_hah1
            yi "You’re not even worth pleasing, unlike Keitaro!"

            show yoichi confident2 at right2
            voice audio.yoichi_v_hah2
            yi "Besides, my sausage is way too big. I doubt you’d be able to handle it anyway!"

            show hiro2 confused1 at left2
            voice audio.hiro_v_question2
            hi "S-Sausage?"

            hide hiro2_naked
            hide hiro2 confused1
            show hiro_naked at left2
            show hiro laugh3 at left2
            voice audio.hiro_v_laugh1
            hi "BAHAHAHAH!!!!"

            show hiro talking2 at left2
            voice audio.hiro_v_laugh2
            hi "Were you seriously thinking I was talking about that?!"

            show hiro talking1 at left2
            voice audio.hiro_v_insult1
            hi "When I said making Keitaro happy, I meant making him laugh you moron!"

            show hiro laugh2 at left2
            voice audio.hiro_v_laugh1
            hi "HAHA! You really are a perverted dog!"

            show yoichi angry1 at right2
            voice audio.yoichi_v_rage4
            yi "S-Shut up! It’s not my fault I took it that way! You’re the one who made it sound perverted in the first place!"

            voice audio.hiro_v_laugh1
            hi "Hahaha! I finally got even with you!"

            show hiro laugh3 at left2
            voice audio.hiro_v_boastful3a
            hi "This is so classic! You should’ve seen your face! "

            show yoichi angry5 at right2
            voice audio.yoichi_v_rage1
            yi "I-I said SHUT UP!!" with vpunch

            show hiro laugh3 at left2
            voice audio.hiro_v_laugh1
            hi "Hahaha! You totally cracked me up, Wolfboy! Thanks for making my day~!"

            hide hiro_naked
            hide hiro laugh3
            show hiro2_naked at left2
            show hiro2 playful1 at left2
            voice audio.hiro_v_conjunction3
            hi "Anyway~ Since you’re obviously in so much heat, I’ll give you some privacy~"

            show hiro2 talking2 at left2
            voice audio.hiro_v_goodbye1
            hi "Just don’t clog up the drain too much with your stuff, alright? Seeya~!"

            hide hiro2_naked
            hide hiro2 talking2
            with dissolve

            hide yoichi_naked
            hide yoichi angry5
            show yoichi2_naked at right2
            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_grr3
            yi "That’s stupid little…"
        "You asked for it." if score_yoichi < 0:
            $ working = True
            $ score_yoichi -= 20
            show yoichi angry1 at right2
            voice audio.yoichi_v_agree3a
            yi "You want me to prove it to you, huh?! Fine then!"

            show yoichi_naked at center
            show yoichi angry1 at center
            with move


            yi "Come here, you! "

            show hiro2 confused1 at left2

            hi "W-What do you think you’re doi—"
            yi "*touches Hiro’s crotch*"

            hide hiro2_naked
            hide hiro2 confused1
            show hiro2_naked_blush2_hard at left2
            show hiro2 panic2 at left2

            hi "A-Ahh…"

            show yoichi playful3 at center
            voice audio.yoichi_v_hah1
            yi "Heh! You’re so easy."

            show hiro2 angry3 at left2

            hi "You’re not really proving anything…"

            show hiro2 pout1 at left2

            hi "Is this the ‘skill’ you’re so proud of?"

            hide hiro2_naked_blush2_hard
            hide hiro2 pout1
            show hiro_naked_blush2_hard at left2
            show hiro angry1 at left2

            hi "As if Keitaro would be satisfied with something like this."

            show yoichi angry1 at center
            voice audio.yoichi_v_grr3
            yi "You’re really trying to piss me off, aren’t you?"

            show yoichi playful1 at center
            voice audio.yoichi_v_agree3a
            yi "Fine! I’ll show you how much I can handle Keitaro!"

            show yoichi playful3 at center
            voice audio.yoichi_v_agree2a
            yi "You’re gonna regret asking for this! "

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene sx crack_yoichixhiro_y1 with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music opposites_attract loop
            play bgsound sfxloop_shower loop

            voice audio.hiro_vsxy0_line1
            hi "Hehe, you just couldn’t resist, huh Wolfboy? I knew you wouldn’t back down from a challenge."

            voice audio.yoichi_vsxy0_line1
            yi "S-Shut up, Torch-head! Just shut up!"

            voice audio.hiro_vsxy0_line2
            hi "Why don’t you try and make me? Come on. Your dick looks like it wants something when it's trying to show off like that~"

            voice audio.hiro_vsxy0_line3
            hi "That thing may look big! But if that’s all you can give to Keitaro, how long do you expect him to stay with you, huh?!"

            voice audio.yoichi_vsxy0_line2
            yi "Graaah!!! That’s it, Torch-head! You asked for this!"

            show sx crack_yoichixhiro_y2 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line4
            hi "Hnnnnh!"

            voice audio.yoichi_vsxy0_line3
            yi "Hah! See that?! You can’t even take my dick without that annoying face of yours scrunching up like that."

            voice audio.yoichi_vsxy0_line4
            yi "What now, Torch-head?! Ready to admit I’m the best around here?!"

            show sx crack_yoichixhiro_y3 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line5
            hi "Y-You’re kidding, right? You might wave that thing of yours like an elephant, but it’s nothing I can’t handle!"

            voice audio.yoichi_vsxy0_line5
            yi "Grrr, Torch-head! You’re really gonna get it now!"

            show sx crack_yoichixhiro_y4 with Dissolve(0.25)
            voice audio.yoichi_vsxy0_line6
            yi "Hrrrrgh! Take this then! See how long you last doing it with me this rough!"

            voice audio.hiro_vsxy0_line6
            hi "A-Ahhh…!"

            voice audio.yoichi_vsxy0_line7
            yi "Shit, you’re fucking tight, Torch-head! Just wait and see. I’ll make you take back every word!"

            voice audio.hiro_vsxy0_line7
            hi "Hah… Hahhhh…"

            show sx crack_yoichixhiro_y5 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line8
            hi "Oh come on, Wolfboy! That can't be the best you got. If you would stop ramming your hips into me like some wild dog, maybe you’d figure it out…"

            voice audio.hiro_vsxy0_line9
            hi "I’m actually… hah…. laughing! Is this really all you can do? You obviously have no idea how to use that big thing of yours!"

            voice audio.yoichi_vsxy0_line8
            yi "Grrrr! You just won’t shut up, will you!?"

            show sx crack_yoichixhiro_y6 with Dissolve(0.25)
            voice audio.yoichi_vsxy0_line9
            yi "If you think this is all I’ve got then you’ve got another thing coming for ya, Torch-head!"

            voice audio.hiro_vsxy0_line10
            hi "Haha! Good. I was just about to start falling asleep!"

            voice audio.yoichi_vsxy0_line10
            yi "Oh, you’re gonna fucking regret this."

            show sx crack_yoichixhiro_y7 with Dissolve(0.25)
            voice audio.yoichi_vsxy0_line11
            yi "Get a load of this!!"

            voice audio.hiro_vsxy0_line11
            hi "Hahhhh….!"

            voice audio.yoichi_vsxy0_line12
            yi "Man, Torch-head. When I’m done with you, you’re not even gonna be able to walk!"

            show sx crack_yoichixhiro_y8 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line12
            hi "Nnngh! Hnnnn!"

            voice audio.hiro_vsxy0_line13
            hi "Hnngh! Hnnnnnnh!"

            show sx crack_yoichixhiro_y9 with Dissolve(0.25)
            voice audio.yoichi_vsxy0_line13
            yi "What? Finally had enough? If I’m being too rough on you, spit it out already! 'Cuz I’m gonna cum and fill that ass of yours!"

            voice audio.hiro_vsxy0_line14
            hi "Hahhh... Hah… Haha…"

            voice audio.hiro_vsxy0_line15
            hi "M-Me too…!"

            show sx crack_yoichixhiro_y10 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line16
            hi "Ah! Ahhhh!"

            voice audio.yoichi_vsxy0_line14
            yi "Gnngh! "

            show sx crack_yoichixhiro_y11 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line17
            hi "Hnnn… You… You got it all over the place. You’re so messy, Wolfboy."

            voice audio.yoichi_vsxy0_line15
            yi "Sh-Shut up, Torch-head. I made you cum too, didn’t I?"

            show sx crack_yoichixhiro_y12 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line18
            hi "W-Well, yeah, but…"

            voice audio.yoichi_vsxy0_line16
            yi "Would you just admit it already?! That was the best fucking you’ve ever had, and you know it!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_bathroom_sunset with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop

            show hiro2_naked_blush1 at left2
            show hiro2 normal2 at left2
            show yoichi2_naked_blush1 at right2
            show yoichi2 annoyed1 at right2
            hi "..."

            show yoichi2 talking1 at right2
            voice audio.yoichi_v_thinking1
            yi "So, does that prove it?"

            show hiro2 awkward3 at left2
            voice audio.hiro_v_conjunction2a
            hi "W-Well…"

            show yoichi2 confident3 at right2
            voice audio.yoichi_v_confident2
            yi "Just admit it already, I’m better than you at everything."

            show hiro2 angry6 at left2
            voice audio.hiro_v_hmph2
            hi "…Hmph."

            show hiro2 sigh3 at left2
            voice audio.hiro_v_sigh2
            hi "Fine. You win this time..."

            hide hiro2_naked_blush1
            hide hiro2 sigh3
            show hiro_naked at left2
            show hiro angry1 at left2
            voice audio.hiro_v_angry3
            hi "But I’ll get back at you someday!"

            hi "*throws soap at Yoichi*"

            show hiro talking1 at left2
            hi "That’s for throwing the soap at my face a while ago!"

            hide hiro_naked
            hide hiro talking1
            with dissolve

            hide yoichi2_naked_blush1
            hide yoichi2 confident3
            show yoichi_naked at right2
            show yoichi angry1 at right2
            voice audio.yoichi_v_grr3
            yi "Why you?! Get back here!"
        "*kiss*" if score_yoichi < 0:
            $ working = True
            $ score_yoichi -= 20
            show yoichi_naked at center
            show yoichi pout1 at center
            yi "*kisses Hiro on the lips* "

            hide hiro2_naked
            hide hiro2 playful2
            show hiro_naked_blush1_hard at left2
            show hiro surprised1 at left2
            hi "!!!"
            yi "*uses his tongue*"

            hide hiro_naked_blush1_hard
            hide hiro surprised1
            show hiro2_naked_blush1_hard at left2
            show hiro2 awkward3 at left2

            hi "A-Ahh…"

            hide yoichi_naked
            hide yoichi pout1
            show yoichi2_naked_blush1 at center
            show yoichi2 talking3 at center
            voice audio.yoichi_v_thinking1
            yi "There… Happy?"

            show hiro2 angry6 at left2
            voice audio.hiro_v_hmph2
            hi "I-I w-was only joking… I didn’t think you’d actually do it…"

            show yoichi2 angry1 at center
            voice audio.yoichi_v_annoyed2
            yi "This is your fault anyway! You’re the one who pushed me to do it!"

            show yoichi2 talking3 at center
            voice audio.yoichi_v_goodbye3
            yi "I’m outta here."

            hide hiro2_naked_blush1_hard
            hide hiro2 angry6
            show hiro_naked_blush1_hard at left2
            show hiro panic2 at left2
            voice audio.hiro_v_wait1
            hi "W-Wait! T-That doesn’t p-prove anything!"

            show yoichi2 confused3 at center
            voice audio.yoichi_v_confused1
            yi "Huh?! Would you look at yourself?! You’re as red as a tomato!"

            show hiro talking3 at left2
            voice audio.hiro_v_question3
            hi "That’s it? Just a kiss? Keitaro isn’t that shallow! As if he’d be turned on by something like that!"

            hide yoichi2_naked_blush1
            hide yoichi2 confused3
            show yoichi_naked at center
            show yoichi angry1 at center
            voice audio.yoichi_v_grr3
            yi "You’re really trying to piss me off, aren’t you?"

            show yoichi playful1 at center
            voice audio.yoichi_v_agree3a
            yi "Fine! I’ll show you how much I can handle Keitaro!"

            show yoichi playful3 at center
            voice audio.yoichi_v_agree2a
            yi "You’re gonna regret asking for this! "

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene sx crack_yoichixhiro_y1 with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music opposites_attract loop
            play bgsound sfxloop_shower loop

            voice audio.hiro_vsxy0_line1
            hi "Hehe, you just couldn’t resist, huh Wolfboy? I knew you wouldn’t back down from a challenge."

            voice audio.yoichi_vsxy0_line1
            yi "S-Shut up, Torch-head! Just shut up!"

            voice audio.hiro_vsxy0_line2
            hi "Why don’t you try and make me? Come on. Your dick looks like it wants something when it's trying to show off like that~"

            voice audio.hiro_vsxy0_line3
            hi "That thing may look big! But if that’s all you can give to Keitaro, how long do you expect him to stay with you, huh?!"

            voice audio.yoichi_vsxy0_line2
            yi "Graaah!!! That’s it, Torch-head! You asked for this!"

            show sx crack_yoichixhiro_y2 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line4
            hi "Hnnnnh!"

            voice audio.yoichi_vsxy0_line3
            yi "Hah! See that?! You can’t even take my dick without that annoying face of yours scrunching up like that."

            voice audio.yoichi_vsxy0_line4
            yi "What now, Torch-head?! Ready to admit I’m the best around here?!"

            show sx crack_yoichixhiro_y3 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line5
            hi "Y-You’re kidding, right? You might wave that thing of yours like an elephant, but it’s nothing I can’t handle!"

            voice audio.yoichi_vsxy0_line5
            yi "Grrr, Torch-head! You’re really gonna get it now!"

            show sx crack_yoichixhiro_y4 with Dissolve(0.25)
            voice audio.yoichi_vsxy0_line6
            yi "Hrrrrgh! Take this then! See how long you last with doing it with me this rough!"

            voice audio.hiro_vsxy0_line6
            hi "A-Ahhh…!"

            voice audio.yoichi_vsxy0_line7
            yi "Shit, you’re fucking tight, Torch-head! Just wait and see. I’ll make you take back every word!"

            voice audio.hiro_vsxy0_line7
            hi "Hah… Hahhhh…"

            show sx crack_yoichixhiro_y5 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line8
            hi "Oh come on, Wolfboy! That can't be the best you got. If you would stop ramming your hips into me like some wild dog, maybe you’d figure it out…"

            voice audio.hiro_vsxy0_line9
            hi "I’m actually… hah…. laughing! Is this really all you can do? You obviously have no idea how to use that big thing of yours!"

            voice audio.yoichi_vsxy0_line8
            yi "Grrrr! You just won’t shut up, will you!?"

            show sx crack_yoichixhiro_y6 with Dissolve(0.25)
            voice audio.yoichi_vsxy0_line9
            yi "If you think this is all I’ve got then you’ve got another thing coming for ya, Torch-head!"

            voice audio.hiro_vsxy0_line10
            hi "Haha! Good. I was just about to start falling asleep!"

            voice audio.yoichi_vsxy0_line10
            yi "Oh, you’re gonna fucking regret this."

            show sx crack_yoichixhiro_y7 with Dissolve(0.25)
            voice audio.yoichi_vsxy0_line11
            yi "Get a load of this!!"

            voice audio.hiro_vsxy0_line11
            hi "Hahhhh….!"

            voice audio.yoichi_vsxy0_line12
            yi "Man, Torch-head. When I’m done with you, you’re not even gonna be able to walk!"

            show sx crack_yoichixhiro_y8 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line12
            hi "Nnngh! Hnnnn!"

            voice audio.hiro_vsxy0_line13
            hi "Hnngh! Hnnnnnnh!"

            show sx crack_yoichixhiro_y9 with Dissolve(0.25)
            voice audio.yoichi_vsxy0_line13
            yi "What? Finally had enough? If I’m being too rough on you, spit it out already! 'Cuz I’m gonna cum and fill that ass of yours!"

            voice audio.hiro_vsxy0_line14
            hi "Hahhh... Hah… Haha…"

            voice audio.hiro_vsxy0_line15
            hi "M-Me too…!"

            show sx crack_yoichixhiro_y10 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line16
            hi "Ah! Ahhhh!"

            voice audio.yoichi_vsxy0_line14
            yi "Gnngh! "

            show sx crack_yoichixhiro_y11 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line17
            hi "Hnnn… You… You got it all over the place. You’re so messy, Wolfboy."

            voice audio.yoichi_vsxy0_line15
            yi "Sh-Shut up, Torch-head. I made you cum too, didn’t I?"

            show sx crack_yoichixhiro_y12 with Dissolve(0.25)
            voice audio.hiro_vsxy0_line18
            hi "W-Well, yeah, but…"

            voice audio.yoichi_vsxy0_line16
            yi "Would you just admit it already?! That was the best fucking you’ve ever had, and you know it!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_bathroom_sunset with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop

            show hiro2_naked_blush1 at left2
            show hiro2 normal2 at left2
            show yoichi2_naked_blush1 at right2
            show yoichi2 annoyed1 at right2
            hi "..."

            show yoichi2 talking1 at right2
            voice audio.yoichi_v_thinking1
            yi "So, does that prove it?"

            show hiro2 awkward3 at left2
            voice audio.hiro_v_conjunction2a
            hi "W-Well…"

            show yoichi2 confident3 at right2
            voice audio.yoichi_v_confident2
            yi "Just admit it already, I’m better than you at everything."

            show hiro2 angry6 at left2
            voice audio.hiro_v_hmph2
            hi "…Hmph."

            show hiro2 sigh3 at left2
            voice audio.hiro_v_sigh2
            hi "Fine. You win this time..."

            hide hiro2_naked_blush1
            hide hiro2 sigh3
            show hiro_naked at left2
            show hiro angry1 at left2
            voice audio.hiro_v_angry3
            hi "But I’ll get back at you someday!"

            hi "*throws soap at Yoichi*"

            show hiro talking1 at left2
            hi "That’s for throwing the soap at my face a while ago!"

            hide hiro_naked
            hide hiro talking1
            with dissolve

            hide yoichi2_naked_blush1
            hide yoichi2 confident3
            show yoichi_naked at right2
            show yoichi angry1 at right2
            voice audio.yoichi_v_grr3
            yi "Why you?! Get back here!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show natsumi_camp at left2
    show natsumi talking1 at left2
    show hunter2_camp at right2
    show hunter2 smile1 at right2
    voice audio.natsumi_v_agree5a
    n "Alright~ I’m all geared up for my chores now!"

    show natsumi relief1 at left2
    n "Ah~ I just love the feeling of coming out of the bath~ It’s just so refreshing."

    show hunter2 thinking1 at right2
    voice audio.hunter_v_thinking3
    hu "Hmm… What’s taking those two so long…? Shouldn’t they be done by no—"

    show natsumi_camp at p4_1
    show natsumi surprised1 at p4_1
    show hunter2_camp at p4_2
    show hunter2 surprised1 at p4_2
    with move

    show hiro_naked at p4_3
    show hiro talking2 at p4_3
    with moveinright

    voice audio.hiro_v_playful1a
    hi "Beep, beep! Coming through!"

    show yoichi_naked at p4_4
    show yoichi angry1 at p4_4
    with moveinright

    voice audio.yoichi_v_grr3
    yi "Come back here, you little runt! "

    show hiro_naked at p4_1
    show hiro laugh2 at p4_1
    show natsumi_camp at p4_2
    show natsumi surprised1 at p4_2
    show hunter2_camp at p4_3
    show hunter2 surprised1 at p4_3
    with move

    voice audio.hiro_v_laugh1
    hi "You can’t catch me! Bleehh!"

    hide hiro_naked
    hide hiro laugh2
    hide yoichi_naked
    hide yoichi angry1
    with moveoutleft

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p4_2
    show natsumi2 sigh1 at p4_2
    voice audio.natsumi_v_sigh3
    n "…You just had to ask, Hunter."

    show natsumi2_camp at left
    show natsumi2 sigh1 at left
    show hunter2_camp at right
    show hunter2 surprised1 at right
    with move

    show keitaro_pe at center
    show keitaro talking1 at center
    with dissolve

    voice audio.keitaro_v_greeting1
    k "Hey, guys. I’m back! "
    k "Sorry it took me so long! Sir Aiden was asking me a bunch of questions about the activity!"

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at left
    show natsumi talking4 at left
    voice audio.natsumi_v_surprised1
    n "Oh! No problem, Keitaro! We already finished taking a bath, though… "

    show keitaro talking2 at center
    voice audio.keitaro_v_oh5
    k "So, that explains why Yoichi and Hiro were running around in their towels."

    show natsumi thinking2 at left
    voice audio.natsumi_v_unsure1
    n "Well, yeah… I’ve been telling them to get dressed since it’s almost time for dinner."

    show keitaro talking2 at center
    voice audio.keitaro_v_oh3
    k "Oh, that’s right! I should hurry up and take a bath too! "

    voice audio.natsumi_v_agree5a
    n "I’ll go ahead to the mess hall and see if I can do some chores for the night!"

    hide hunter2_camp
    hide hunter2 surprised1
    show hunter_camp at right
    show hunter sigh2 at right
    voice audio.hunter_v_sigh5a1
    hu "*sigh* You really don’t want to give up on those chores, do you, Natsumi? I guess I’ll tag along with you and make sure you don’t overwork yourself. "

    show hunter talking2 at right
    voice audio.hunter_v_keitaro2
    hu "Keitaro, let’s meet up at the mess hall after your bath! "

    show keitaro talking1 at center
    voice audio.keitaro_v_goodbye3
    k "Ahh, right! I’ll finish quick so I can catch up this time!"

    hide keitaro_pe
    hide keitaro talking1
    with dissolve

    show natsumi_camp at left2
    show natsumi thinking2 at left2
    show hunter_camp at right2
    show hunter thinking2 at right2
    with move

    voice audio.hunter_v_thinking2
    hu "Now, what about those two…?"

    show natsumi talking2 at left2
    voice audio.natsumi_v_surprised1
    n "Ah…! Right!"

    show natsumi angry1 at left2

    n "Yoichi! Hiro! Quit fooling around and put some clothes on already!"

    show natsumi angry4 at left2
    voice audio.natsumi_v_angry2b
    n "And stop messing up the bed sheets! I just cleaned those!"

    voice audio.yoichi_v_whatever3
    yi "Whatever, Mom!"

    show natsumi sigh1 at left2
    voice audio.natsumi_v_sigh3
    n "*sigh*"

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

    scene bg_messhall_night_crowd with fade
    $ location = location_messhall
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound messhall loop
    play music warm_touch loop

    show hiro_camp at p4_1
    show hiro angry3 at p4_1
    show hunter_camp at p4_2
    show hunter normal2 at p4_2
    show natsumi_camp at p4_3
    show natsumi normal1 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 normal1 at p4_4
    voice audio.hiro_v_ugh2
    hi "Ugh… I can’t believe we didn’t make it to the first dinner serving… Now we have to wait for the next one..."

    show natsumi talking2 at p4_3
    voice audio.natsumi_v_unsure2
    n "Well, I hate to say this but I told you and Yoichi to stop playing around. We could’ve made it here earlier."

    show yoichi2 angry1 at p4_4
    voice audio.yoichi_v_confused1
    yi "Did you just seriously ‘in-your-face’ us, Mr. Perfect?"

    show natsumi panic2 at p4_3
    voice audio.natsumi_v_panic2
    n "A-Ah! I didn’t mean it like that…!"

    show natsumi talking1 at p4_3
    voice audio.natsumi_v_conjunction1
    n "A-Anyway, maybe I can help Sir Aiden with kitchen work. That should speed things up a little!"

    show hunter sigh1 at p4_2
    voice audio.hunter_v_sigh5a1
    hu "There you go again, Natsumi… Give yourself a break at least for today."

    hide hiro_camp
    hide hiro angry3
    show hiro2_camp at p4_1
    show hiro2 talking1 at p4_1
    voice audio.hiro_v_conjunction2
    hi "Anyway, what’s taking Keitaro so long again…?"

    show yoichi2 playful1 at p4_4
    voice audio.yoichi_v_hehe1
    yi "Hehe~! I know exactly why! He must be fa-"

    show hiro2_camp at p5_1
    show hiro2 talking1 at p5_1
    show hunter_camp at p5_3
    show hunter normal1 at p5_3
    show natsumi_camp at p5_4
    show natsumi talking1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 playful1 at p5_5
    with move

    show keitaro_camp at p5_2
    show keitaro angry1 at p5_2
    with dissolve

    voice audio.keitaro_v_disagree3b
    k "I know what you’re about to say, Yoichi. And that’s not it!"

    show yoichi2 talking2 at p5_5
    voice audio.yoichi_v_hey1
    yi "Oh, hey! Here he is!"

    show yoichi2 playful3 at p5_5
    voice audio.yoichi_v_hehe3
    yi "So, what parts of me did you think about in the shower?"

    show hiro2 annoyed2 at p5_1
    voice audio.hiro_v_amazed4
    hi "Wow, Wolfboy. Talk about conceited."

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_conjunction1b
    k "A-Anyway, I’m sorry I’m late again! I was really dirty from all that wrestling!"

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_dontworry1
    n "No worries, Keitaro! Dinner isn’t ready, anyways! We’re just waiting here!"

    show keitaro relief2 at p5_2
    voice audio.keitaro_v_relief2
    k "That’s a relief! Though, I have to admit, I’m feeling really hungry… "

    show hiro2_camp at p7_3c
    show hiro2 talking1 at p7_3c
    show keitaro_camp at p7_4c
    show keitaro surprised1 at p7_4c
    show hunter_camp at p7_5c
    show hunter surprised1 at p7_5c
    show natsumi_camp at p7_6c
    show natsumi surprised1 at p7_6c
    show yoichi2_camp at p7_7c
    show yoichi2 annoyed1 at p7_7c
    with move

    show lee_camp at p7_1c
    show lee normal2 at p7_1c
    show eduard_camp at p7_2c
    show eduard shy4 at p7_2c
    with dissolve

    voice audio.eduard_v_thinking2c
    e "Ummm… Hello."

    show yoichi2 confused3 at p7_7c
    voice audio.yoichi_v_confused1
    yi "Huh? What are you idiots doing here?"

    show eduard thinking1 at p7_2c
    voice audio.eduard_v_thinking2a
    e "Umm… We just want to talk with Keitaro…"

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p7_7c
    show yoichi angry1 at p7_7c
    voice audio.yoichi_v_doubt1
    yi "If you dorks are here again to cause trouble for Keitaro, then back off!"

    show eduard worry1 at p7_2c
    voice audio.eduard_v_disagree3
    e "N-No, nothing like that!"

    show lee talking3 at p7_1c
    voice audio.lee_v_agree1c
    l "We assure you, our intentions are completely free of hostility!"
    l "If anything, we’re here to request a peace treaty with you people."

    show hiro2 annoyed2 at p7_3c
    voice audio.hiro_v_unimpressed2
    hi "You think we’d believe you guys after everything that’s happened? I bet you’re just accomplices to whatever Taiga is scheming right now."

    show eduard worry2 at p7_2c
    voice audio.eduard_v_comeon
    e "Come on, guys! We helped you out in your little investigation!"

    hide hunter_camp
    hide hunter surprised1
    show hunter2_camp at p7_5c
    show hunter2 talking2 at p7_5c
    voice audio.hunter_v_suspicious2
    hu "Hmmm… They did tell us the truth the other day…"

    show hiro2 talking1 at p7_3c
    voice audio.hiro_v_thinking1
    hi "But Wolfboy is right! How can we be sure that you guys aren’t doing Taiga’s bidding as we speak?!"

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_question1
    e "Hello? How can we be scheming with Taiga if he locked us out of our cabin?"

    show keitaro talking2 at p7_4c
    voice audio.keitaro_v_confused2
    k "What…? Taiga locked you out of your cabin…? Is that why you guys looked so upset during the activity?"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p7_5c
    show hunter talking2 at p7_5c
    voice audio.hunter_v_conjunction4d2
    hu "Well… Seto did say that he heard them arguing before…"

    show eduard worry2 at p7_2c
    voice audio.eduard_v_annoyed5a
    e "That’s why we’re hoping you guys would listen to us so we can explain better!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p7_4c
    show keitaro2 thinking2 at p7_4c
    voice audio.keitaro_v_agree5c
    k "A-Alright… I guess it won’t hurt to hear what you guys have to say…"

    show yoichi annoyed1 at p7_7c
    voice audio.yoichi_v_teasing3
    yi "I’m watching you two closely. You got that?! One wrong move and I’ll beat you two to a pulp!"

    show lee talking2 at p7_1c
    voice audio.lee_v_gratitude2
    l "T-Thank you. We guarantee you our motives are benevolent."

    show lee_camp at p7_1d
    show lee talking2 at p7_1d
    show hiro2_camp at p7_3d
    show hiro2 talking1 at p7_3d
    show eduard_camp at p7_2d
    show eduard shy2 at p7_2d
    show keitaro2_camp at p7_4d
    show keitaro2 thinking2 at p7_4d
    show hunter_camp at p7_5d
    show hunter talking2 at p7_5d
    show natsumi_camp at p7_6d
    show natsumi normal1 at p7_6d
    show yoichi_camp at p7_7d
    show yoichi annoyed1 at p7_7d
    with move

    voice audio.eduard_v_conjunction2b
    e "So yeah~ You see… we’re actually here to ask you guys a favor…"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p7_7d
    show yoichi2 annoyed1 at p7_7d
    voice audio.yoichi_v_confused1
    yi "Huh? After all the trouble your sad excuse of a leader got us in, you’d dare to ask us a favor?"

    show eduard sad4 at p7_2d
    voice audio.eduard_v_agree2a
    e "I get that you’re all still mad about that… But we’re telling you, we’re just as disappointed..!"

    show lee sad3 at p7_1d
    voice audio.lee_v_thinking2b
    l "Taiga was distressed that we’ve spread information about Sir Goro’s photograph to all of you…"

    show eduard sad4 at p7_2d
    voice audio.eduard_v_denial2
    e "He said that we helped you bust him for that camera issue thingy!"
    e "I mean, like, we didn’t sell him out!"

    show eduard sigh1 at p7_2d
    voice audio.eduard_v_sigh2
    e "We didn’t even know what he was doing in the first place! If we did, we’d even try and cover for him..!"
    e "When he found out about that… he locked us out of our cabin…"

    show eduard sad2 at p7_2d
    voice audio.eduard_v_annoyed4a
    e "And what’s more is, he’s saying we aren’t friends anymore…"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p7_3d
    show hiro angry1 at p7_3d
    voice audio.hiro_v_thinking3a
    hi "Why are you even friends with him in the first place? You guys deserve better!"

    show eduard sad4 at p7_2d
    voice audio.eduard_v_conjunction1c
    e "He wasn’t like this at all when we first met him…"

    show lee sad4 at p7_1d
    voice audio.lee_v_confident3a3
    l "Something about him has changed. He’s no longer the same Taiga that we’ve adored and respected..."
    l "It’s quite the complex narrative, really… It might take a while to properly explain."

    hide keitaro2_camp
    hide keitaro2 thinking2
    show keitaro_camp at p7_4d
    show keitaro talking1 at p7_4d
    voice audio.keitaro_v_dontworry1
    k "Don’t worry. We’re here to listen!"

    show eduard compassion1 at p7_2d
    e "..."

    show lee compassion1 at p7_1d
    l "..."

    show eduard talking1 at p7_2d
    voice audio.eduard_v_conjunction1c
    e "Well, alright then! I guess I can tell you the fabulous story of how I came to grace this camp with my presence!"
    e "When I first started, I was in the same group of campers as Taiga and Lee, so like, obviously we had to stick together. Hashtag besties."

    show eduard confident2 at p7_2d
    voice audio.eduard_v_boastful1
    e "My entrance into camp was so fabulous! As I walked through the arch, everyone was like, in awe with my OOTD!"

    show yoichi2 angry5 at p7_7d
    voice audio.yoichi_v_doubt1
    yi "What the hell is an OOTD? "

    show eduard annoyed1 at p7_2d
    voice audio.eduard_v_response1
    e "Eew~! You people really don’t have any fashion sense at all! It means 'Outfit Of The Day,' doofus!"
    e "As I was saying! I pulled off my best look that day for my grand entrance! I even posted it on Instaglam!~ It got over 5 million likes!"

    show eduard laugh6 at p7_2d
    voice audio.eduard_v_laugh2
    e "I was beautiful! I was perfect! I looked like Lindsey Evangelista! I was a model!"

    show eduard playful5 at p7_2d
    voice audio.eduard_v_hashtag2c
    e "And the paparazzi couldn’t stop taking pictures of me, since I was like, the most elegant being they had ever seen! They were all like: “Eduard Fitzpatrick, your smile is beautiful~”"

    show keitaro serious1 at p7_4d
    show hiro serious1 at p7_3d
    show natsumi serious1 at p7_6d
    all "..."

    show lee talking3 at p7_1d
    voice audio.lee_v_eduard13
    l "Eduard… that story is absolutely fabricated. You tripped into a mud puddle when you first entered the camp."
    l "In addition, it does not have any relevance to their current inquiry."

    show eduard angry6 at p7_2d
    voice audio.eduard_v_annoyed5a
    e "Ughhhh Leeeee! Puhhhlease! I was trying to have a moment here!"
    e "Besides, that’s like, how I choose to remember it after all."

    show lee talking2 at p7_1d
    voice audio.lee_v_sigh2
    l "Just explain the factual occurrences please."

    show eduard sigh1 at p7_2d
    voice audio.eduard_v_agree3a
    e "Fiiiiiiiiine…. But it’s like, not so fabulous at all. It’s actually like, a total let down."
    e "At first, everything was alright, but then like, I tried to make some new friends. Like any new camper would normally do!"

    show eduard sad2 at p7_2d
    voice audio.eduard_v_thinking2a
    e "So one time at lunch, I tried to sit with a group, but like, as I sat down they totally got up and left!"
    e "I thought they had maybe just finished eating, and didn’t think about it too much! But then while I was eating, someone threw yogurt in my hair!"

    show eduard sad4 at p7_2d
    voice audio.eduard_v_omg1
    e "They started calling me names like ‘McSissyPants’ and ‘PansyNancy’. I didn’t even know them! And more importantly, they didn’t even know me!"

    hide keitaro_camp
    hide keitaro serious1
    show keitaro2_camp at p7_4d
    show keitaro2 worry1 at p7_4d
    voice audio.keitaro_v_sympathy3
    k "That… sounds horrible…"

    show eduard sigh2 at p7_2d
    voice audio.eduard_v_sigh2
    e "*sigh* I know, right? How could they be so rude, to someone so fab-"

    show lee angry2 at p7_1d

    l "Ed! Please proceed to the point already!"

    show eduard angry4 at p7_2d
    voice audio.eduard_v_annoyed6b
    e "I am! I am! Sheesh! So yeah, one time the scoutmasters made us do an activity."
    e "It was a physical activity, and you know me, I’m really not that sporty… So I was at the bottom of the list."

    show eduard angry5 at p7_2d
    voice audio.eduard_v_hashtag1b
    e "Nobody wanted me on their team just because I couldn’t throw a stupid ball into a basket!"
    e "The campers started mocking me, saying stuff like, \"Go back to playing with your Varvie dolls,\" which really hurt my feelings!"

    show eduard sad2 at p7_2d
    voice audio.eduard_v_sad1
    e "Not that I hate playing with those, but they make it sound like it’s the wrong thing to like!"
    e "I didn’t think it could get any worse, but then some of the boys dragged me into a hidden corner and started beating me up while calling me names!"

    show hiro talking1 at p7_3d
    voice audio.hiro_v_panic3
    hi "That really happened?! Why didn’t a scoutmaster stop them?"

    show eduard talking2 at p7_2d
    voice audio.eduard_v_conjunction1c
    e "There wasn’t anyone there at the time… And they said they’d make it worse if I called for help…"
    e "I was about to start crying when a miracle happened! My knight in shining armor, my hero – Taiga – arrived!"

    show eduard confident2 at p7_2d
    voice audio.eduard_v_celebrate10c
    e "He came in and beat the snot out of those bullies like it was nothing!"
    e "And I’ll never forget the words that he said: “How dare you bully someone just because of who they are?!”"

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p7_5d
    show hunter2 talking3 at p7_5d
    voice audio.hunter_v_suspicious2
    hu "That doesn’t exactly sound like the Taiga we know…"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p7_3d
    show hiro2 confused1 at p7_3d
    hide eduard_camp
    hide eduard confident2
    show eduard_camp at p7_2d
    show eduard confident2 at p7_2d
    voice audio.hiro_v_agree4c
    hi "Yeah… What the heck happened to him?!"

    show eduard confident1 at p7_2d
    voice audio.eduard_v_conjunction3c
    e "Actually… When Taiga joined, he wasn’t anything like he is now…"
    e "He was kind of like you, Keitaro."

    show keitaro2 confused3 at p7_4d
    voice audio.keitaro_v_surprised7
    k "Eh? He was like me…? What do you mean?"

    show eduard talking1 at p7_2d
    voice audio.eduard_v_conjunction1b
    e "Well, he was just really friendly and kind… Even cheerful most of the time!"
    e "I thought Natsumi and Yoichi would have told you this! They used to be roommates, after all!"

    hide natsumi_camp
    hide natsumi serious1
    show natsumi2_camp at p7_6d
    show natsumi2 thinking1 at p7_6d
    voice audio.natsumi_v_thinking1
    n "We did tell them what we knew about Taiga… But to be honest, I didn’t get to know Taiga well enough to understand why he’d end up doing these things…"

    show natsumi2 talking2 at p7_6d
    n "Over the last few years, I’ve only been focusing on helping the scoutmasters however I could. I didn’t really make friends with the other campers till this year."

    show yoichi2 talking3 at p7_7d
    voice audio.yoichi_v_agree9c
    yi "Yeah. It was pretty much like that for me too… except for the helping part."
    yi "It was only when Frogboy joined the camp that I started really getting to know people around me."

    show eduard relief3 at p7_2d
    voice audio.eduard_v_agree6c
    e "Well, you guys obviously missed out on a lot about Taiga. After he defended me from those bullies, Taiga became my hero."
    e "But that made him some enemies too… Which led to that dreadful event last year…"

    show keitaro2 sad2 at p7_4d
    voice audio.keitaro_v_well1
    k "Well… I’ve heard the story from Natsumi and Yoichi... "
    k "I remember Natsumi told us that Taiga was exposed as a cheater during last year’s event which ended up in a serious fistfight… "

    show natsumi2 confused2 at p7_6d
    voice audio.natsumi_v_confused2b
    n "I still don’t understand what Taiga’s motives were for doing that… It doesn’t make sense that he’d go that far just for our team to win that prize…"

    show yoichi2 talking1 at p7_7d
    voice audio.yoichi_v_thinking3
    yi "It makes sense now that Taiga had made some enemies even before that event."

    show keitaro2 confused1 at p7_4d
    k "I really want to know what happened from Taiga’s point of view."

    show keitaro2 thinking3 at p7_4d
    voice audio.keitaro_v_thinking2
    k "It’s not fair to just listen to what one side has to say."

    show eduard talking3 at p7_2d
    voice audio.eduard_v_conjunction1a
    e "Lee and I promised Taiga that we wouldn’t let anyone know about it…but I think it would help him if you guys did."
    e "He just wants to be understood and accepted after all…"

    show hiro2 confused2 at p7_3d
    voice audio.hiro_v_thinking3a
    hi "Is there something we still don’t know about Taiga?"

    show eduard talking2 at p7_2d
    voice audio.eduard_v_conjunction3c
    e "Well… Taiga was really just a victim. At least if we’re talking about what happened last year."

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p7_6d
    show natsumi confused3 at p7_6d
    voice audio.natsumi_v_confused1b
    n "How is that so...? All of the campers were convinced of Taiga’s mishaps back then…"

    show lee thinking2 at p7_1d
    voice audio.lee_v_conjunction2a
    l "Well… if you think about it, why did Scoutmaster Yoshi not take direct action to rebuke Taiga last year if he really was responsible for that scandal?"

    hide natsumi_camp
    hide natsumi confused3
    show natsumi2_camp at p7_6d
    show natsumi2 talking4 at p7_6d
    voice audio.natsumi_v_thinking1
    n "Now that you mention it… If Taiga really was the one making trouble in the camp, Scoutmaster Yoshi would’ve done something about him…"

    show eduard compassion2 at p7_2d
    voice audio.eduard_v_conjunction2a
    e "As I’ve said before, Taiga had made some enemies while defending Lee and I from our bullies…"
    e "And that brings us to the time of the first sports competition. Remember how the five of us were in a group, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at p7_6d
    show natsumi talking4 at p7_6d
    voice audio.natsumi_v_agree3a
    n "Yeah. We were teammates with Taiga, Yoichi, and Lee. Taiga wanted our team to win so much, but then we didn’t even get to compete because we won by default..."

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p7_7d
    show yoichi playful3 at p7_7d
    voice audio.yoichi_v_hah1
    yi "Heh. Then it turned out that the guy actually threatened and even beat up one of the members of the team we were up against. "

    show lee tired2 at p7_1d
    voice audio.lee_v_disagree3b
    l "That’s where everyone was wrong…"
    l "While it’s correct that Taiga did want to win the prize, he did not perpetrate the crimes he was accused of."

    show natsumi confused4 at p7_6d
    voice audio.natsumi_v_doubt1
    n "R-Really? But everyone was so sure it was Taiga…"

    show eduard angry3 at p7_2d
    voice audio.eduard_v_annoyed5a
    e "That’s just it! They were so mean! They convinced everyone that it was Taiga, when he didn’t do anything wrong!"
    e "Those jerks even beat up their own teammate, and made it look like Taiga was the one who did it by forcing that poor guy to lie!"

    show hiro2 confused1 at p7_3d
    voice audio.hiro_v_doubt4
    hi "Are you sure it really wasn’t Taiga? It seems like something he would do…"

    show eduard annoyed3 at p7_2d
    voice audio.eduard_v_annoyed5a
    e "Ugh, no way! He would never hurt someone who didn’t deserve it! Back then, at least…"

    show lee angry2 at p7_1d
    voice audio.lee_v_conjunction1b
    l "Anyways! To continue our story, everyone assumed that Taiga had cheated to win, and his enemies used that as yet another excuse to physically assault Taiga."
    l "We tried to defend Taiga back then, but unfortunately, they overpowered us with their brute strength."

    hide hunter2_camp
    hide hunter2 talking3
    show hunter_camp at p7_5d
    show hunter surprised2 at p7_5d
    voice audio.hunter_v_question3a1
    hu "They attacked you both too?! That’s awful..!"

    show eduard sigh2 at p7_2d
    voice audio.eduard_v_agree6c
    e "I know, right?! And then Taiga - bless him - tried to fight back, but that just made it worse. He accidentally really hurt one of those jerks!"

    show eduard angry2 at p7_2d
    e "They deserved it, but it was too late for Taiga at that point. Sir Goro was there and oh my god, did he start flipping out!"

    show yoichi confused1 at p7_7d
    voice audio.yoichi_v_agree9c
    yi "Oh, yeah… I kinda remember the old man raging and yelling that day. It was way worse than he was at the beach, too."

    show lee talking3 at p7_1d
    voice audio.lee_v_agree1c
    l "Indeed. And to make matters worse, Sir Goro was hosting some visitors from the surrounding city, who were quick to spread the incident throughout the town."

    show eduard annoyed2 at p7_2d
    voice audio.eduard_v_sad3
    e "Before we knew it, people were leaving the camp left and right…"

    show eduard angry4 at p7_2d
    e "And then it seemed like the ones who were left blamed every bad thing that happened on Taiga! Like he was the one who messed everything up!"

    show lee sigh2 at p7_1d
    voice audio.lee_v_sigh2
    l "We would constantly discover Taiga bandaged up and beaten, his body covered in marks and wounds.... "

    show lee sad3 at p7_1d
    l "We were certain that those bullies were assaulting him clandestinely, but he refused to allow us to inform the scoutmasters..."

    hide hunter_camp
    hide hunter surprised2
    show hunter2_camp at p7_5d
    show hunter2 sad6 at p7_5d
    voice audio.hunter_v_sad3
    hu "Poor Taiga… I had no idea that had all happened…"

    show keitaro2 thinking2 at p7_4d
    voice audio.keitaro_v_sympathy2
    k "Did nobody do anything to help him…?"

    show lee tired4 at p7_1d
    voice audio.lee_v_sad3a2
    l "Unfortunately, these antagonists were quite clever. They were rarely present at the same time as the scoutmasters, and therefore were never caught."
    l "One time, finally, when we were attacked alongside Taiga, Scoutmaster Yoshinori was able to finally witness the assault."

    show lee talking3 at p7_1d
    voice audio.lee_v_thinking2
    l "He immediately evicted the perpetrators, and apologized to Taiga for believing him to have committed the prior crimes."

    hide hunter2_camp
    hide hunter2 sad6
    show hunter_camp at p7_5d
    show hunter surprised3 at p7_5d
    voice audio.hunter_v_surprised1
    hu "So that’s why Scoutmaster Yoshi is so lenient with Taiga… He knew the truth?"

    show eduard talking2 at p7_2d
    voice audio.eduard_v_agree2b
    e "Yeah! We were there when he encouraged Taiga to get up and move past his bullies. Scoutmaster Yoshi saw that Taiga sincerely wanted to be a better person…"

    show lee talking1 at p7_1d
    voice audio.lee_v_conjunction2c
    l "It seemed that Scoutmaster Yoshinori would not allow Taiga to continue staying in the camp."
    l "He even forbade him from joining again at first, in order to spare him from the threat of the aggressors for his own good."

    show eduard sigh1 at p7_2d
    voice audio.eduard_v_agree5b
    e "But Taiga begged Scoutmaster Yoshi for one more chance, begging to let him enlist again for the next summer…"

    show lee compassion1 at p7_1d
    voice audio.lee_v_compassion2b
    l "We promised to come with him and help however we could…"

    show eduard sigh2 at p7_2d
    voice audio.eduard_v_sigh2
    e "I thought this year would be different, and Taiga would get a fresh start, but things turned out so differently… "
    e "Taiga’s behavior started to change, and he became who he is now…"
    e "And now, seeing Taiga like this… We can't help but worry about him…"

    show eduard worry1 at p7_2d
    voice audio.eduard_v_scared5
    e "I’m afraid that now that he’s pushed even Lee and I away, he might do something stupid to hurt himself..!"
    e "No matter what we say, he just won’t listen to us."

    show eduard sad2 at p7_2d
    voice audio.eduard_v_request1b
    e "I know it's selfish to ask you for help, especially after all the harm Taiga has caused you and your friends... But we don't know who else to turn to…"
    e "We’re hoping that you can talk some sense into Taiga… "

    show lee sad2 at p7_1d
    voice audio.lee_v_thinking3a5
    l "We genuinely just want to get along with everyone else too… We’re tired of going along with Taiga’s whims. We don’t want him to destroy himself and let everyone hate him like this…"

    show eduard thinking1 at p7_2d
    voice audio.eduard_v_thinking2a
    e "He’s our dear friend, and I’m sure all of you can understand how it feels to see a friend struggling this hard…"

    show keitaro2 sad2 at p7_4d
    voice audio.keitaro_v_compassion7
    k "I understand... But as much as I want to help Taiga, I’m not sure if there’s anything I can do…"
    k "He hates me so much… I’m afraid he won’t listen, or worse, he’ll try and do something to hurt me too…"

    show eduard sigh1 at p7_2d
    voice audio.eduard_v_agree1d
    e "I can totally get that… After all the things he did and said to you, it’s only natural you’d feel that way after all…"

    show lee talking1 at p7_1d
    voice audio.lee_v_but1a3
    l "But when we were informed that Taiga’s expulsion was lifted due to your request, we knew you sought to aid Taiga as much as we do!"

    show keitaro2 thinking1 at p7_4d
    voice audio.keitaro_v_thinking4b
    k "If somebody had tried to understand Taiga after last year’s incident, he wouldn’t be the way he is now…"
    k "I think Taiga enrolled at Camp Buddy again for a reason… Maybe he wanted to redeem himself and hoped everyone would accept him… But he just doesn’t know how to make it happen…"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p7_4d
    show keitaro talking2 at p7_4d
    voice audio.keitaro_v_confident1
    k "But I can promise you that I will try to talk to him about all of this."

    show eduard compassion2 at p7_2d
    voice audio.eduard_v_gratitude4b
    e "T-Thank you, Keitaro! That means a lot to us...!"

    show lee shy2 at p7_1d
    voice audio.lee_v_apology3
    l "We were wrong from the start to have judged you so negatively!"

    show hiro2 annoyed4 at p7_3d
    voice audio.hiro_v_confused1
    hi "I’m not sure about all of this… "

    show eduard relief4 at p7_2d
    voice audio.eduard_v_agree4a
    e "T-That’s okay. We can wait...! For now, we’ll be patient and let Taiga have time to think about what he’s done too..!"

    show keitaro compassion1 at p7_4d
    voice audio.keitaro_v_dontworry1
    k "I’m sure he’ll realize one day that all of us still care for him, despite everything he’s done!"

    show eduard compassion4 at p7_2d
    voice audio.eduard_v_celebrate6b
    e "How I wish that would happen!"

    show lee talking1 at p7_1d
    voice audio.lee_v_gratitude2
    l "Thank you for hearing our concerns, Keitaro. We'll let you guys indulge in your meal now! We apologize for imposing on you!"

    show keitaro compassion3 at p7_4d
    voice audio.keitaro_v_compassion9
    k "It’s alright, Eduard, Lee. I’m glad that you both trusted us with this."

    show eduard compassion4 at p7_2d
    voice audio.eduard_v_gratitude4b
    e "Thank you again, Keitaro!"

    hide lee_camp
    hide lee talking1
    hide eduard_camp
    hide eduard compassion4
    with dissolve

    show hiro2_camp at p5_1
    show hiro2 normal2 at p5_1
    show keitaro_camp at p5_2
    show keitaro compassion3 at p5_2
    show hunter_camp at p5_3
    show hunter surprised3 at p5_3
    show natsumi_camp at p5_4
    show natsumi confused4 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    with move


    hu "I can’t believe that just happened…"

    hide natsumi_camp
    hide natsumi confused4
    show natsumi2_camp at p5_4
    show natsumi2 surprised2 at p5_4
    voice audio.natsumi_v_agree8d
    n "Yeah...! To think that Eduard and Lee would approach us for help!"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_5
    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_insult4
    yi "I guess, now that they finally figured things out, those two aren’t completely stupid. I just wish they had realized this stuff sooner so things wouldn’t be so messed up in the first place."

    show hiro2 angry3 at p5_1
    voice audio.hiro_v_nah2
    hi "Getting all sentimental like that doesn’t suit you at all, Wolfboy."

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_hey2
    yi "Hey! I’m not trying to be all cheesy or anything! All I’m saying is that this is what probably needed to happen for them to see that Keitaro really is in the right here!"

    hide hunter_camp
    hide hunter surprised3
    show hunter2_camp at p5_3
    show hunter2 thinking2 at p5_3
    voice audio.hunter_v_suspicious3
    hu "But that still doesn’t change the fact that Taiga has caused so many problems for all of us; especially for you two."

    hide natsumi2_camp
    hide natsumi2 surprised2
    show natsumi_camp at p5_4
    show natsumi sad2 at p5_4
    voice audio.natsumi_v_compassion7a
    n "That’s over now, Hunter. No one is going to be kicked out of the camp! Besides, isn’t this what Keitaro wanted for all of us?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree3
    k "You’re right, Natsumi! We’re finally starting to really get along with everyone! All that’s left is Taiga!"

    show keitaro smile1 at p5_2
    k "I guess it’s worth a shot if it means we can all have fun together for the rest of the summer!"

    play sound stomachgrowl
    show hiro2 craving1 at p5_1
    voice audio.hiro_v_ugh2
    hi "Ugh… There goes my tummy again… Can we go and have dinner now…? I’m starving…"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at p5_4
    show natsumi2 talking1 at p5_4
    voice audio.natsumi_v_rush3
    n "Ah, that’s right! Sir Aiden must have finished cooking the second batch of food! Let’s go. We can continue this talk while we eat!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_office_night_lightson with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop

    show goro_camp at center
    show goro talking1 at center
    play sound doorknock
    $ renpy.pause (1.0, hard=True)
    voice audio.goro_v_comein1
    g "Come in."

    show goro_camp at right2
    show goro talking1 at right2
    with move

    show yoshinori_camp at left2
    show yoshinori talking1 at left2
    with dissolve

    voice audio.yoshinori_v_goro9b
    yo "Excuse me, sir? Yuri told me to report to your office. "

    show goro talking2 at right2
    voice audio.goro_v_agree6
    g "Yes, I want to conduct a meeting with you all. Where are the others?"

    show yoshinori talking3 at left2
    voice audio.yoshinori_v_conjunction4a
    yo "They said that they'll catch up soon, sir. Yuri needed Aiden’s help with one of her collections."

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, is the meeting about the camp’s current bills? If so, I have them here. They just came in the mail today."

    show goro sigh2 at right2
    voice audio.goro_v_sigh3
    g "Great, another problem to deal with…"
    g "Let’s just wait for the other scoutmasters before we start the meeting."

    show yoshinori thinking1 at left2
    voice audio.yoshinori_v_goro1
    yo "Sir… I don’t mean to intrude but… is there something wrong? You seem like you’re upset. "
    yo "Are you still worried about what happened the past few days?"

    show goro talking7 at right2
    voice audio.goro_v_disagree2c
    g "No, this is about a separate matter."
    g "I’m just concerned with the state of the camp right now. If we don’t get more campers for the next summer season, this place is going to close."

    show yoshinori surprised1 at left2
    voice audio.yoshinori_v_surprised1b
    yo "Next summer season?! Does that mean-"

    show goro talking8 at right2
    voice audio.goro_v_agree6
    g "Yes, Yoshinori. I’ve decided to continue Camp Buddy for the foreseeable future. Therefore, this year will not be the last batch."

    hide yoshinori_camp
    hide yoshinori surprised1
    show yoshinori2_camp at left2
    show yoshinori2 excited1 at left2
    voice audio.yoshinori_v_goro9a1
    yo "S-Sir Goro!!!"

    show yoshinori2_camp at center
    show yoshinori2 smile1 at center
    with move
    yo "*hugs Goro tight*"

    hide goro_camp
    hide goro talking8
    show goro2_camp at right2
    show goro2 annoyed3 at right2
    voice audio.goro_v_calling4
    g "H-Hey…"

    hide yoshinori2_camp
    hide yoshinori2 smile1
    show yoshinori_camp at center
    show yoshinori compassion3 at center
    voice audio.yoshinori_v_gratitude3d
    yo "You don’t know how happy I am…!"

    show yuri_camp at p5_1
    show yuri normal1 at p5_1
    show aiden2_camp at p5_2
    show aiden2 normal1 at p5_2
    with dissolve

    voice audio.aiden_v_goro9
    a "Hey Gramps! We’re here for the meeti- "

    show aiden2 surprised2 at p5_2
    show yuri surprised1 at p5_1
    voice audio.aiden_v_woah1
    a "WHOA!" with vpunch

    voice audio.yuri_v_surprised1b
    yu "Oh my! Are we interrupting something?"

    show yoshinori surprised4 at center

    yo "Yuri! Aiden..!"

    show yoshinori_camp at left3
    show yoshinori surprised4 at left3
    with move

    hide yoshinori_camp
    hide yoshinori surprised4
    show yoshinori2_camp at left3
    show yoshinori2 excited1 at left3
    voice audio.yoshinori_v_excited2
    yo "You guys aren’t gonna believe this! Sir Goro said he’ll keep the camp open for as long as he can!"

    show yuri grin1 at p5_1
    voice audio.yuri_v_giggle2
    yu "So you told him already, huh Dad?"

    show yuri_camp at p4_1
    show yuri grin1 at p4_1
    show aiden2_camp at p4_2
    show aiden2 surprised2 at p4_2
    show yoshinori2_camp at p4_3
    show yoshinori2 excited1 at p4_3
    show goro2_camp at p4_4
    show goro2 annoyed3 at p4_4
    with move

    voice audio.yoshinori_v_yuri2
    yo "Yuri? You knew about this?"

    show yuri smile2 at p4_1
    voice audio.yuri_v_agree1a
    yu "Yes. Dad and I talked about it last night."

    hide yoshinori2_camp
    hide yoshinori2 excited1
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "What happened, sir? What made you change your mind?"

    show goro2 talking9 at p4_4
    voice audio.goro_v_conjunction4a
    g "I believe you can answer that yourself, Yoshinori."
    g "Your performance as a scoutmaster these past few weeks has been nothing less than exceptional. You have more than redeemed yourself."

    hide goro2_camp
    hide goro2 talking9
    show goro_camp at p4_4
    show goro talking3 at p4_4
    voice audio.goro_v_compliment4
    g "Not only have you actively guided the scouts and taught them valuable lessons of companionship, but you’ve also had the courage to stand up to me and prove just how deserving you are of your position."
    g "You’ve truly carried on the legacy, and I’m depending on you to pass it on for many generations to come."

    show yoshinori compassion1 at p4_3
    voice audio.yoshinori_v_goro4
    yo "Sir Goro…"
    yo "*bows down*"

    hide yoshinori_camp
    hide yoshinori compassion1
    show yoshinori2_camp at p4_3
    show yoshinori2 compassion2 at p4_3
    voice audio.yoshinori_v_gratitude3a
    yo "Thank you so much!!!"

    hide aiden2_camp
    hide aiden2 surprised2
    show aiden_camp at p4_2
    show aiden laugh1 at p4_2
    voice audio.aiden_v_celebrate3a
    a "Congrats, Yoshi! Looks like all your hard work finally paid off, huh?"

    hide yoshinori2_camp
    hide yoshinori2 compassion2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_gratitude2
    yo "It’s all thanks to you and Yuri too! It wouldn’t have been possible without your help!"

    show yuri compassion3 at p4_1
    voice audio.yuri_v_sad2c
    yu "Aww~ Don’t mention it, Yoshi. You know we’re always here for you~"

    hide goro_camp
    hide goro talking3
    show goro2_camp at p4_4
    show goro2 angry7 at p4_4
    voice audio.goro_v_ignored1
    g "Ehem…"

    hide aiden_camp
    hide aiden laugh1
    show aiden2_camp at p4_2
    show aiden2 talking1 at p4_2

    a "Sup, Gramps? Wanna join the group hug?"

    hide goro2_camp
    hide goro2 angry7
    show goro_camp at p4_4
    show goro talking2 at p4_4
    voice audio.goro_v_conjunction1b
    g "I’ve gathered you all here for more than just this good news."
    g "There’s something Yuri and I have not told you yet."

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_4
    show goro2 talking7 at p4_4
    voice audio.goro_v_conjunction1a
    g "After some consideration, I’ve decided to be upfront with you all. So listen up."
    g "This camp is in a dire financial situation. The fact of the matter is that we have lost too many scouts and our reputation has plummeted too far down for us to reasonably expect to get more."

    show yoshinori confused4 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "Is this because of the incident last year..?"

    hide goro2_camp
    hide goro2 talking7
    show goro_camp at p4_4
    show goro sigh2 at p4_4
    voice audio.goro_v_sigh3
    g "Believe it or not, that only played a small part in the current situation."
    g "As you may know, we have at least three branches of Camp Buddy including this one, with the other two managed by me and my business partners."

    hide goro_camp
    hide goro sigh2
    show goro2_camp at p4_4
    show goro2 talking4 at p4_4
    voice audio.goro_v_conjunction2a
    g "But those two other branches did not open for this year’s summer season."
    g "Our stockholders and sponsors have decided to end the contract, and any possibility of renewal."

    show yoshinori surprised3 at p4_3
    voice audio.yoshinori_v_confused1
    yo "W-What happened, sir?! I thought the other branches had been doing well all these years?!"

    show yuri talking2 at p4_1
    voice audio.yuri_v_conjunction5b
    yu "That’s not true, Yoshi… It’s the reason why Dad let me help you out here in the first place. It’s because the other branches have already closed down, including the one I used to work in."

    show aiden2 surprised2 at p4_2
    voice audio.aiden_v_surprised1b
    a "What? And all this time it sounded like this place was the worst-performing one… Just what the heck happened?!"

    hide goro2_camp
    hide goro2 talking4
    show goro_camp at p4_4
    show goro sigh1 at p4_4
    voice audio.goro_v_sigh3
    g "As shameful as it is to admit, it is due to my own mismanagement. I was not able to oversee these camps properly."
    g "It seems that my business partners did not share the same vision I had for Camp Buddy. And another part of the problem is that I wasn’t as enthusiastic as I used to be."

    show goro talking1 at p4_4
    voice audio.goro_v_thinking2b
    g "The lack of passion from the leaders and scoutmasters affected the camps' performances, delivering an underwhelming experience for the campers."
    g "And this chain of negligence continued until our campers lost their interest, resulting in fewer and fewer recruits as the years went by."

    show goro talking1 at p4_4
    voice audio.goro_v_conjunction3d
    g "Last year was the last batch for the two other branches. Continuing to host those camps was no longer feasible."
    g "The main reason we had so many visitors last year at the event that you organized was because I was trying to convince our sponsors to help us continue our cause."

    show yoshinori sad2 at p4_3
    voice audio.yoshinori_v_conjunction6a
    yo "I failed at that moment and disappointed everyone…"

    hide goro_camp
    hide goro talking1
    show goro2_camp at p4_4
    show goro2 talking8 at p4_4
    voice audio.goro_v_yoshinori5
    g "We’ve already talked about this, Yoshinori. You did the best you could, even without my guidance!"
    g "What happened last year is not just your shortcoming. It’s mine as well. All of us are responsible for it."

    show yuri sad2 at p4_1
    voice audio.yuri_v_agree2a
    yu "That’s true… When Dad told me he was about to close down this branch as well, I just couldn’t let it end like that..!"
    yu "I knew I had to convince him not to give up on this dream."

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at p4_3
    show yoshinori2 talking2 at p4_3
    voice audio.yoshinori_v_sir1a1
    yo "Camp Buddy isn’t just your own dream anymore, sir! It’s ours too!"

    hide aiden2_camp
    hide aiden2 surprised2
    show aiden_camp at p4_2
    show aiden talking1 at p4_2
    voice audio.aiden_v_agree5d
    a "Right! And this place isn’t just our dream… It’s our home too!"

    voice audio.yoshinori_v_agree1b
    yo "We’re a family here… Nothing can take away our home from us!"

    hide goro2_camp
    hide goro2 talking8
    show goro_camp at p4_4
    show goro normal1 at p4_4
    g "..."

    hide goro_camp
    hide goro normal1
    show goro2_camp at p4_4
    show goro2 relief2 at p4_4
    voice audio.goro_v_impressed1b
    g "I have no words to describe how proud I am of all of you."

    show yuri compassion2 at p4_1
    voice audio.yuri_v_goro3c
    yu "Dad…"

    show goro2 talking2 at p4_4
    voice audio.goro_v_agree3b
    g "Alright! Listen up!"
    g "I’ve already made up my mind to continue Camp Buddy, and I’ve gathered you here for that reason!"

    show goro2 confident2 at p4_4
    voice audio.goro_v_expectation3
    g "We’re going to do whatever it takes to keep our home and make this family as big as we can!"
    g "We’ll have a comprehensive meeting first thing in the morning! I need all of you to have a clear mindset to come up with fresh ideas and a solid plan to achieve our goal! "

    show goro2 talking2 at p4_4
    voice audio.goro_v_question4
    g "Is that clear, my scoutmasters?!"

    show yoshinori2 talking2 at p4_3
    show yuri talking4 at p4_1
    show aiden talking2 at p4_2
    all "Yes, sir!"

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
    play music time_to_get_some_rest loop
    play bgsound night loop

    show hiro_camp at p5_1
    show hiro relief4 at p5_1
    show yoichi_camp at p5_2
    show yoichi normal2 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show natsumi_camp at p5_4
    show natsumi normal1 at p5_4
    show hunter_camp at p5_5
    show hunter smile1 at p5_5
    voice audio.hiro_v_relief4
    hi "*buuuuurp* Fwaaaah! I’m so full!"
    hi "I don’t think I could eat anything else even if I tried!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_well1
    k "Well, you do always eat more than you should, Hiro."

    show hiro sigh3 at p5_1

    hi "I can’t help it! You know how good Bro-Aiden’s cooking is!"
    hu "We've had quite a long day again today, haven’t we?"

    show natsumi talking1 at p5_4
    n "Want to call it a night, Keitaro?"

    $ shuffle_menu()
    $ working = False
    menu:
        n "Want to call it a night, Keitaro?{fast}"
        "I want to visit Yuki.":
            $ working = True
            $ score_yoichi += 1
            show keitaro talking1 at p5_3
            voice audio.keitaro_v_thinking5a
            k "You guys go ahead; I’ll just check up on Yuki real quick."

            show yoichi annoyed1 at p5_2
            voice audio.yoichi_v_disagree2
            yi "You’re not going there without me."

            show natsumi talking1 at p5_4
            voice audio.natsumi_v_agree5a
            n "Alright, you two! We’ll wait for you back at the cabin!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_campsite_night_lightson with fade
            $ location = location_campsite
            show screen location
            show screen timeline
            show screen quick_menu
            play music time_to_get_some_rest loop
            play bgsound night loop

            show keitaro_camp at left2
            show keitaro normal1 at left2
            show yoichi_camp at right2
            show yoichi talking1 at right2
            voice audio.yoichi_v_hey1
            yi "Hey, are you sure you want to visit Yuki? She might still be in a bad mood like earlier."

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree1
            k "Yeah, I don’t mind, Yoichi! I just want to make sure she’s doing fine before we go to sleep!"

            hide yoichi_camp
            hide yoichi talking1
            show yoichi2_camp at right2
            show yoichi2 sigh1 at right2
            voice audio.yoichi_v_sigh2
            yi "*sigh* Alright. I warned you, though. Don’t blame me if she acts up again with you."

            show keitaro compassion3 at left2
            voice audio.keitaro_v_dontworry1
            k "Don’t worry! It’ll be fine!"

            hide yoichi2_camp
            hide yoichi2 sigh1
            show yoichi_camp at right2
            show yoichi talking1 at right2

            yi "Let’s go then."

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_forest_night with fade
            $ location = location_forest
            show screen location
            show screen timeline
            show screen quick_menu
            play music time_to_get_some_rest loop
            play bgsound night loop

            show yoichi_camp at left2
            show yoichi normal2 at left2
            show keitaro_camp at right2
            show keitaro talking1 at right2
            show yuki_normal at p5_1
            show yuki normal at p5_1
            voice audio.keitaro_v_oh3
            k "Ah! There she is!"

            voice audio.yuki_v_bark3
            y "*bark*"

            show yoichi_camp at center
            show yoichi talking2 at center
            show keitaro_camp at right
            show keitaro talking1 at right
            show yuki_normal at left
            show yuki normal at left
            with move

            voice audio.yoichi_v_hah1
            yi "Oh? Not that cranky tonight, are you?"

            show yuki whimper at left
            voice audio.yuki_v_whimper1
            y "*whimper*"

            show keitaro compassion3 at right
            voice audio.keitaro_v_aww2
            k "Aww~ She’s so cute! Can I pet her, Yoichi?"

            hide yoichi_camp
            hide yoichi talking2
            show yoichi2_camp at center
            show yoichi2 thinking1 at center
            voice audio.yoichi_v_thinking1
            yi "Hmm… Sure."

            hide yoichi2_camp
            hide yoichi2 thinking1
            show yoichi_camp at center
            show yoichi talking1 at center
            voice audio.yoichi_v_yuki1b
            yi "Now, be nice to Keitaro. Alright, Yuki?"

            show yoichi_camp at right
            show yoichi talking1 at right
            show keitaro_camp at center
            show keitaro smile1 at center
            with move

            voice audio.keitaro_v_yuki3
            k "There, there, Yuki."

            show yuki lick at left
            voice audio.yuki_v_barkwhimper1
            y "*licks*"

            show keitaro thinking2 at center
            voice audio.keitaro_v_thinking5a
            k "Hmm…? What’s this?"

            show keitaro talking2 at center
            voice audio.keitaro_v_surprised6
            k "I just noticed she has a key attached to her collar."

            hide yoichi_camp
            hide yoichi talking1
            show yoichi2_camp at right
            show yoichi2 talking1 at right
            voice audio.yoichi_v_yeah1
            yi "Oh, that’s the key you can use to open this padlock thingy on my choker."

            show keitaro talking2 at center
            voice audio.keitaro_v_oh3
            k "Oh! I’ve always wondered why you had a lock on your necklace, Yoichi."
            k "For you to attach its key on Yuki’s collar… it must be really important to you!"

            show yoichi2 confused3 at right
            voice audio.yoichi_v_thinking1
            yi "Hmm… I wouldn’t say it’s that important."

            show yoichi2 annoyed1 at right
            voice audio.yoichi_v_annoyed2
            yi "My mom threw that lockset away because she said it belonged to my father."
            yi "I just thought it looked cool, so I scavenged the trash and decided to wear it on me all the time."
            k "{i}(For some reason… I get the feeling that Yoichi really wishes he met his father…){/i}"

            show yoichi2 thinking1 at right
            voice audio.yoichi_v_sigh1
            yi "I know what you’re thinking, dummy."
            yi "And no. I don’t care about my parents at all. Not anymore."

            show yoichi2 annoyed4 at right
            voice audio.yoichi_v_soo1c
            yi "So, don’t you dare try to do anything stupid because I’m telling you: I’m okay with what I’ve got now."
            yi "I have you, Yuki, and Camp Buddy. That’s more than I ever hoped to have."

            show keitaro laugh2 at center
            voice audio.keitaro_v_laugh4
            k "Haha… You saw right through me, Yoichi."

            show yuki yawn at left
            y "*yawn*"

            hide yoichi2_camp
            hide yoichi2 annoyed4
            show yoichi_camp at right
            show yoichi talking1 at right
            voice audio.yoichi_v_thinking1
            yi "Looks like Yuki wants to sleep now."

            show keitaro talking2 at center
            voice audio.keitaro_v_oh3
            k "Ah! Of course! Sorry for keeping you up, Yuki. We’ll go ahead now."

            show yoichi talking4 at right
            voice audio.yoichi_v_rush4d
            yi "Let’s go back to the cabin. They’re probably waiting for us."

            show keitaro talking1 at center
            voice audio.keitaro_v_agree5a
            k "Right!"

            scene cg black with fade
            k "{i}Hearing Yoichi say those things really reassured me…{/i}"
            k "{i}I now knew some of the things Yoichi has gone through, and realized how hard it must have been for him.{/i}"
            k "{i}But hearing Yoichi content with how things were showed me proof of how strong of a person he really was.{/i}"
        "I want to relax here for a while." if sidequest_yoshinori == False:
            $ working = True
            $ sidequest_yoshinori = True
            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at p5_3
            show keitaro2 thinking1 at p5_3
            voice audio.keitaro_v_thinking5a
            k "Hmm… I guess I’ll stay here for a while and relax."

            show natsumi talking1 at p5_4
            voice audio.natsumi_v_agree3a
            n "That’s good, Keitaro! Heading to bed right away after a meal might give you nightmares, after all!"

            hide hiro_camp
            hide hiro sigh3
            show hiro2_camp at p5_1
            show hiro2 talking3 at p5_1
            voice audio.hiro_v_goodbye1
            hi "Not me~! Good night, guys!"

            hide hiro2_camp
            hide hiro2 talking3
            with dissolve

            show natsumi angry2 at p5_4
            voice audio.natsumi_v_hiro6
            n "Hiro! Didn’t you listen to what I just said? Come back here!"

            show natsumi talking2 at p5_4
            voice audio.natsumi_v_hunter1
            n "Hunter! Come help me chase Hiro!"

            show hunter talking2 at p5_5
            voice audio.hunter_v_agree2a
            hu "O-Okay..!"

            hide natsumi_camp
            hide natsumi talking2
            hide hunter_camp
            hide hunter talking2
            with dissolve

            show yoichi_camp at left2
            show yoichi normal2 at left2
            show keitaro2_camp at right2
            show keitaro2 relief4 at right2
            with move

            voice audio.keitaro_v_yoichi5
            k "Guess that leaves the two of us here then, Yoichi."

            show yoichi playful1 at left2
            voice audio.yoichi_v_hah1
            yi "Heh, yeah. It’s about time we could just sit around without getting yelled at."

            hide keitaro2_camp
            hide keitaro2 relief4
            show keitaro_camp at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_agree3
            k "You’re right… I guess this is the first evening after all the drama has finally calmed down! "

            show keitaro_camp at center
            show keitaro talking1 at center
            with move

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at center
            show keitaro2 compassion3 at center
            voice audio.keitaro_v_gratitude1
            k "Thank you again for everything you did to prove I was innocent, Yoichi~"
            k "I knew I could rely on you!"

            hide yoichi_camp
            hide yoichi playful1
            show yoichi_camp_blush1 at left2
            show yoichi surprised1 at left2
            voice audio.yoichi_v_cringe1b2
            yi "Kkh! I didn’t stay here so you could pull more of that mushy shit on me!"

            show yoshinori_camp at right
            show yoshinori tired1 at right
            with dissolve

            voice audio.yoshinori_v_panic1
            yo "*ahem* Am I interrupting?"

            show yoichi_camp_blush1 at left
            show yoichi surprised1 at left
            show keitaro2_camp at center
            show keitaro2 compassion3 at center
            with move

            hide keitaro2_camp
            hide keitaro2 compassion3
            show keitaro_camp at center
            show keitaro panic2 at center
            voice audio.keitaro_v_aah2
            k "A-Ah! N-No, Scoutmaster Yoshi! We were just chatting, is all!"

            hide yoichi_camp_blush1
            hide yoichi surprised1
            show yoichi_camp at left
            show yoichi confused3 at left
            voice audio.yoichi_v_doubt1
            yi "What the hell are you here for, Sheriff?"

            show yoshinori talking2 at right
            voice audio.yoshinori_v_surprised4a
            yo "Oh! I was just looking for someone! And I happened to pass by you two!"

            show yoshinori talking1 at right

            yo "It’s quite nice to see you boys hanging out with each other like this. Especially you, Yoichi."

            hide yoichi_camp
            hide yoichi confused3
            show yoichi2_camp at left
            show yoichi2 annoyed1 at left
            voice audio.yoichi_v_annoyed5b1
            yi "Ugh. Are you here to just ruin the mood?"

            show yoshinori angry2 at right
            voice audio.yoshinori_v_yoichi5
            yo "No, Yoichi! It’s just that, I noticed over the past few weeks, the two of you have been spending more and more time together, reinforcing your bond!"

            show yoshinori talking2 at right
            voice audio.yoshinori_v_thinking1
            yo "After observing you both, I think it’s safe to say that this bond isn’t just that of friendship! "

            show keitaro talking1 at center
            voice audio.keitaro_v_laugh4
            k "For a second there, Scoutmaster Yoshi sounded like Ms. Yuri…"

            show yoichi2 annoyed1 at left

            yi "Look, Sheriff. We don’t need to hear all this romantic crap from you!"

            show yoshinori angry2 at right
            voice audio.yoshinori_v_disagree1
            yo "I disagree! It’s important that the two of you understand the foundations of a relationship if you’re going to be forming one soon!"

            show yoshinori talking2 at right
            voice audio.yoshinori_v_conjunction3a
            yo "There are many factors in a relationship, but the two most important are emotional and physical attraction!"

            hide yoichi2_camp
            hide yoichi2 annoyed1
            show yoichi_camp at left
            show yoichi confused3 at left
            voice audio.yoichi_v_question1c1
            yi "Who said anything about a relationship?! "

            show yoichi playful3 at left
            voice audio.yoichi_v_hah1
            yi "If anything, aren’t you the one in a relationship here?!"

            show keitaro talking2 at center
            voice audio.keitaro_v_surprised3
            k "Ehh?! Scoutmaster Yoshi, is that true…?"

            hide yoichi_camp
            hide yoichi playful3
            show yoichi2_camp at left
            show yoichi2 angry3 at left
            voice audio.yoichi_v_sarcastic2
            yi "Duh! I can tell just by catching ‘his’ scent on you all the time!"

            hide yoshinori_camp
            hide yoshinori talking2
            show yoshinori2_camp at right
            show yoshinori2 panic1 at right
            voice audio.yoshinori_v_panic2b
            yo "A-Ah…! Maybe that’s because-"

            hide yoichi2_camp
            hide yoichi2 angry3
            show yoichi_camp at left
            show yoichi annoyed1 at left
            voice audio.yoichi_v_annoyed2
            yi "Don’t even try to deny it! You two must be getting it on here at camp pretty often for you to smell so alike!"

            show keitaro panic2 at center
            voice audio.keitaro_v_panic3
            k "Wahh… I didn’t think Scoutmaster Yoshi was-"

            show yoichi laugh3 at left
            voice audio.yoichi_v_happy3
            yi "-SEXUALLY ACTIVE! I know! Hahaha!"

            hide yoshinori2_camp
            hide yoshinori2 panic1
            show yoshinori_camp at right
            show yoshinori talking2 at right
            voice audio.yoshinori_v_conjunction4a
            yo "For your information, it’s only normal for adults to get involved in such activities! "

            show yoichi playful3 at left
            voice audio.yoichi_v_hah2
            yi "HAH! You just freaking admitted it!"

            show keitaro panic2 at center
            voice audio.keitaro_v_panic3
            k "Wah… I can’t imagine Scoutmaster Yoshi actually doing that with someone…"

            hide yoshinori_camp
            hide yoshinori talking2
            show yoshinori2_camp at right
            show yoshinori2 panic2 at right
            voice audio.yoshinori_v_surprised1a
            yo "W-Wait…! I can explain!"

            hide yoichi_camp
            hide yoichi playful3
            show yoichi2_camp at left
            show yoichi2 playful1 at left
            voice audio.yoichi_v_soo1e
            yi "So tell us? Are you a top or bottom? You look pretty versatile to me!"

            show yoshinori2 talking4 at right
            voice audio.yoshinori_v_disagree1
            yo "I don’t think this is an appropriate topic for a scoutmaster and his scouts to talk about."

            hide keitaro_camp
            hide keitaro panic2
            show keitaro2_camp at center
            show keitaro2 talking2 at center
            voice audio.keitaro_v_agree3
            k "Y-Yeah, Yoichi… This is probably Scoutmaster Yoshi’s own private matter…"

            show yoichi2 sigh1 at left
            voice audio.yoichi_v_conjunction1a1
            yi "That’s too bad then. He actually had my attention for once."

            hide yoshinori2_camp
            hide yoshinori2 talking4
            show yoshinori_camp at right
            show yoshinori surprised1 at right
            voice audio.yoshinori_v_surprised4a
            yo "O-Oh…!"

            show yoshinori confident1 at right
            voice audio.yoshinori_v_conjunction2c
            yo "If that’s the case, then maybe I can give some insights about being involved in a relationship…!"

            show yoshinori talking4 at right
            voice audio.yoshinori_v_request1
            yo "As you two might know, it’s only normal for people who share a close bond to get intimate with one another!"

            show yoshinori talking3 at right
            voice audio.yoshinori_v_conjunction3a
            yo "When that happens, you both need to know how to be safe and please each other properly!"

            show yoshinori talking4 at right
            voice audio.yoshinori_v_thinking1
            yo "But please bear in mind that such an activity shouldn’t be taken lightly."
            yo "I personally believe that, before a person engage in such activity, there should be a solid emotional connection with his partner."

            show yoshinori talking2 at right
            voice audio.yoshinori_v_conjunction4a
            yo "However, sex is only one of the many things that contribute to a healthy relationship!"

            show keitaro2 awkward1 at center
            k "..."

            hide yoichi2_camp
            hide yoichi2 sigh1
            show yoichi_camp at left
            show yoichi annoyed1 at left
            voice audio.yoichi_v_annoyed5a2
            yi "Congrats, Sheriff. I don’t know how you did it, but you managed to turn something I was really interested in into another lecture that’s boring me out of my skull."

            show yoshinori surprised1 at right
            voice audio.yoshinori_v_surprised3a
            yo "Eh? I thought I did well this time. I even said the word ‘sex’."

            hide keitaro2_camp
            hide keitaro2 awkward1
            show keitaro_camp at center
            show keitaro surprised1 at center
            voice audio.keitaro_v_amazed5
            k "I can’t get over the fact that I heard all of that from you, Scoutmaster Yoshi…"

            show yoshinori talking3 at right

            yo "There’s nothing to be embarrassed about, Keitaro! It’s all a natural part of life after all!"

            voice audio.aiden_v_yoshinori7
            a "Yoshi! What’s taking you so long? I’m ready!"

            show yoshinori surprised1 at right
            voice audio.yoshinori_v_surprised3a
            yo "Ah…! There he is! I would love to talk more but I guess I have to leave now! Good night, you two!"

            hide yoshinori_camp
            hide yoshinori surprised1
            with dissolve

            show yoichi_camp at left2
            show yoichi playful3 at left2
            show keitaro_camp at right2
            show keitaro surprised1 at right2
            with move

            voice audio.yoichi_v_hah2
            yi "Hah. Must be his booty call."

            show keitaro relief4 at right2
            voice audio.keitaro_v_relief3
            k "Phew… Hearing all that from Scoutmaster Yoshi sure felt awkward…"

            hide yoichi_camp
            hide yoichi playful3
            show yoichi2_camp at left2
            show yoichi2 confused3 at left2
            voice audio.yoichi_v_confused1
            yi "Shouldn’t you be used to him by now?"

            hide keitaro_camp
            hide keitaro relief4
            show keitaro2_camp at right2
            show keitaro2 worry3 at right2
            voice audio.keitaro_v_well2
            k "W-Well, yeah… But he made a good point, actually…"

            show keitaro2 talking2 at right2
            k "We used to do stuff like that together just for fun, didn’t we…? But look at us now…"

            hide yoichi2_camp
            hide yoichi2 confused3
            show yoichi_camp_blush1 at left2
            show yoichi surprised1 at left2
            voice audio.yoichi_v_what3
            yi "WHAT?! You seriously bought all of his mooshy smoochy crap?!"

            show yoichi annoyed1 at left2
            voice audio.yoichi_v_agree8d2
            yi "That’s it! I’m going to sleep!"

            hide yoichi_camp_blush1
            hide yoichi annoyed1
            with dissolve

            hide keitaro2_camp
            hide keitaro2 talking2
            show keitaro_camp at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_yoichi1
            k "Y-Yoichi! Wait for me!"
        "I'm feeling thirsty." if sidequest_aiden == False:
            $ working = True
            $ sidequest_aiden = True
            show hiro grin2 at p5_1
            voice audio.hiro_v_conjunction2c
            hi "Oh well~! Time for bed now!"

            hide hiro_camp
            hide hiro grin2
            with dissolve

            show natsumi angry2 at p5_4
            voice audio.natsumi_v_angry2
            n "Hiro! You’ll get nightmares if you sleep right after you eat! Come back here!"

            hide natsumi_camp
            hide natsumi angry2
            with dissolve

            show yoichi_camp at left
            show yoichi normal2 at left
            show keitaro_camp at center
            show keitaro laugh1 at center
            show hunter_camp at right
            show hunter talking2 at right
            with move

            voice audio.hunter_v_rush2
            hu "I guess we should go too?"

            show keitaro talking2 at center
            voice audio.keitaro_v_oh3
            k "Oh! You guys can go ahead! I’m actually feeling a little thirsty; I’ll get something to drink first!"

            hide yoichi_camp
            hide yoichi normal2
            show yoichi2_camp at left
            show yoichi2 talking3 at left
            voice audio.yoichi_v_apology5
            yi "I’ll stay too, I guess."

            show hunter smile1 at right
            voice audio.hunter_v_agree2b
            hu "Alright then. I’ll see you two in the cabin then!"

            hide hunter_camp
            hide hunter smile1
            with dissolve

            show yoichi2_camp at left2
            show yoichi2 playful3 at left2
            show keitaro_camp at right2
            show keitaro normal1 at right2
            with move

            voice audio.yoichi_v_hah1
            yi "Heh~ Feeling ‘thirsty’ again, Keitaro? I thought you already got off from thinking about me back in the showers earlier?"

            show keitaro panic2 at right2
            voice audio.keitaro_v_yoichi6
            k "Y-Yoichi, that’s not what I meant..! I’m literally thirsty for water! "

            show yoichi2 talking2 at left2
            voice audio.yoichi_v_agree1
            yi "Sure you are."

            show keitaro talking1 at right2
            voice audio.keitaro_v_conjunction1c
            k "A-Anyway! I’ll go get something to drink from the kitchen!"

            show yoichi2 playful3 at left2
            voice audio.yoichi_v_wanttodoit3
            yi "Hehehe~ So you want to do it there, huh?"

            show keitaro panic2 at right2
            voice audio.keitaro_v_aah2
            k "Aaaah…. Come on, Yoichi…! I’m serious!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_kitchen_night_lightson with fade
            $ location = location_kitchen
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound night loop

            show yoichi_camp at left2
            show yoichi talking2 at left2
            show keitaro_camp at right2
            show keitaro sigh1 at right2
            voice audio.yoichi_v_agree8e
            yi "Alright, Keitaro! You can kneel down, and I’ll quench that thirst of yours!"

            voice audio.keitaro_v_sigh1
            k "*sigh* "

            play sound blender
            show keitaro surprised3 at right2
            voice audio.keitaro_v_panic2
            k "Wah! What’s that sound?"

            hide yoichi_camp
            hide yoichi talking2
            show yoichi2_camp at left2
            show yoichi2 talking1 at left2
            voice audio.yoichi_v_compassion1c
            yi "Oh. It’s just Buttcheeks over there."

            show aiden_camp at p9_1
            show aiden normal1 at p9_1
            with dissolve

            show keitaro panic2 at right2
            voice audio.keitaro_v_question5
            k "What?! You knew Sir Aiden was here, and you still asked me to get down on my knees?"

            show yoichi2 confident3 at left2
            voice audio.yoichi_v_hah1
            yi "Don’t see why not."

            show aiden_camp at left
            show aiden talking1 at left
            show yoichi2_camp at center
            show yoichi2 confident3 at center
            show keitaro_camp at right
            show keitaro panic2 at right
            with move

            voice audio.aiden_v_agree5f
            a "Yeah, Keitaro! What’s wrong with that?"

            hide keitaro_camp
            hide keitaro panic2
            show keitaro_camp_blush1 at right
            show keitaro panic2 at right
            voice audio.keitaro_v_panic2
            k "Wah! Sir Aiden! You heard all of that?!"

            show aiden laugh1 at left
            voice audio.aiden_v_laugh2
            a "Yup! Hahaha!"

            show aiden thinking1 at left
            voice audio.aiden_v_conjunction5c
            a "I didn’t know you two were active in that kind of stuff! Well, Yoichi, yeah, but Keitaro…"

            voice audio.keitaro_v_aah2
            k "AH! Sir Aiden, you’ve got it all wrong! I was just looking for something to drink!"

            play sound unzip
            hide yoichi2_camp
            hide yoichi2 confident3
            show yoichi_camp at center
            show yoichi playful1 at center
            yi "*unzips his pants*"

            show keitaro angry1 at right
            voice audio.keitaro_v_yoichi7
            k "Yoichi! Stop it already!!"

            show aiden laugh2 at left
            voice audio.aiden_v_laugh1
            a "Hahaha!!!"

            hide aiden_camp
            hide aiden laugh2
            show aiden2_camp at left
            show aiden2 talking2 at left
            voice audio.aiden_v_conjunction2a
            a "Well, I think you guys came at just the right time! I just finished making some protein shakes~!"

            show yoichi grin1 at center
            voice audio.yoichi_v_buns3
            yi "That looks good, Buttcheeks. Can I have some?"

            show aiden2 talking1 at left
            voice audio.aiden_v_agree2b
            a "Sure thing, buddy!"
            yi "*gulp* *gulp*"

            show aiden2 surprised2 at left
            voice audio.aiden_v_woah1
            a "Whoa, whoa! Don’t drink it all…! That’s-"

            show yoichi relief1 at center
            voice audio.yoichi_v_thinking1
            yi "Haaa! That tastes funny. Maybe if you tossed in some marshmallows, it’d actually go down better."

            show aiden2 talking2 at left
            voice audio.aiden_v_conjunction2a
            a "Well, it does have a bunch of vitamins in it! It’s my post-workout drink!"

            show yoichi confused3 at center
            voice audio.yoichi_v_confused1
            yi "Why would you even need this? You’re already buff as hell."

            hide aiden2_camp
            hide aiden2 talking2
            show aiden_camp at left
            show aiden talking1 at left
            voice audio.aiden_v_conjunction2b
            a "Well, it helps me rebuild my muscles after a long day of working out!"

            show aiden playful1 at left
            voice audio.aiden_v_scheming2
            a "And I should say, you’re pretty ripped too, buddy! Seeing you maintain your shape, I bet you’re trying to impress someone, huh?"

            show yoichi talking2 at center
            voice audio.yoichi_v_conjunction1a1
            yi "Well… Keitaro here always tells me how he likes big muscles, so…"

            show keitaro surprised1 at right
            voice audio.keitaro_v_yoichi7
            k "Y-Yoichi..!!"

            show aiden grin1 at left
            voice audio.aiden_v_impressed3b
            a "You’re pretty lucky to have a guy with such a good body! It really spices things up in bed~!"

            show keitaro surprised2 at right
            voice audio.keitaro_v_aiden5
            k "Wahh..!! Sir Aiden…!!"

            show aiden talking3 at left
            voice audio.aiden_v_scheming2
            a "Don’t be shy, Keitaro! Doing those kinds of things is normal!"

            show yoichi playful1 at center
            voice audio.yoichi_v_hah1
            yi "Heh! I bet Buttcheeks is pretty active with that stuff too! Isn’t that right?"

            hide aiden_camp
            hide aiden talking2
            show aiden2_camp at left
            show aiden2 talking1 at left
            voice audio.aiden_v_conjunction2a
            a "Well… I wouldn’t say I’m not~"

            show yoichi playful1 at center
            voice audio.yoichi_v_hah2
            yi "I knew it! So tell me, is it Sheriff Brokeback?! I can always smell his scent from you, you can’t deny it!"

            show aiden2 wink1 at left
            voice audio.aiden_v_surprised2a
            a "That’s confidential, bro~!"

            show keitaro sigh1 at right
            voice audio.keitaro_v_sigh5
            k "*sigh* I can’t believe we’re talking about this…"

            hide aiden2_camp
            hide aiden2 wink1
            show aiden_camp at left
            show aiden talking5 at left
            voice audio.aiden_v_conjunction1b
            a "Anyway, Yoichi! Are you feeling a little hotter now?"

            hide yoichi_camp
            hide yoichi playful1
            show yoichi2_camp at center
            show yoichi2 confused3 at center
            voice audio.yoichi_v_confused1
            yi "Huh? Why’d you ask that?"

            show aiden talking3 at left
            voice audio.aiden_v_conjunction2a
            a "Well… I kinda put something in that drink you gulped down a while ago…"

            show aiden playful4 at left
            voice audio.aiden_v_scheming2
            a "It's a little formula I brewed up to increase my libido, if you know what I mean."

            hide yoichi2_camp
            hide yoichi2 confused3
            show yoichi_camp at center
            show yoichi surprised2 at center
            voice audio.yoichi_v_what3
            yi "What the hell?! You poisoned me!"

            hide aiden_camp
            hide aiden playful4
            show aiden2_camp at left
            show aiden2 thinking5 at left
            voice audio.aiden_v_hey1
            a "Hey, hey, hey! Not my fault that you drank all of that! You were just supposed to take a sip of it, after all!"
            a "And I wouldn’t say it’s poison either! Just a very potent stimulant!"

            show yoichi angry1 at center
            voice audio.yoichi_v_surprised2a
            yi "Gah…!"

            hide aiden_camp
            hide aiden thinking5
            show aiden2_camp at left
            show aiden2 grin2 at left
            voice audio.aiden_v_oops1e
            a "Whoops! Speaking of which, looks like it’s kicking in now~"

            hide keitaro_camp_blush1
            hide keitaro sigh1
            show keitaro_camp at right
            show keitaro worry1 at right
            voice audio.keitaro_v_aiden5
            k "Wah! Sir Aiden! Is Yoichi alright?!"

            show yoichi_camp at right3
            show yoichi rage2 at right3
            with move

            voice audio.yoichi_v_grr4
            yi "Haa… Gimme that ass of yours. I’m gonna fill you up like crazy…."

            show keitaro surprised2 at right
            voice audio.keitaro_v_panic2
            k "Whaaa!!"

            show aiden2 thinking5 at left
            voice audio.aiden_v_worry3a
            a "Uh-oh! I almost forgot, Yoshi is waiting for me outside! See you guys tomorrow~!"

            show keitaro surprised1 at right
            voice audio.keitaro_v_aiden2
            k "S-Sir Aiden! What do I do?! Don’t leave me!!"

            show aiden2 talking1 at left
            voice audio.aiden_v_encourage3
            a "You can do it, Keitaro! Good luck~!"

            hide aiden2_camp
            hide aiden2 talking1
            with dissolve

            show keitaro surprised3 at right
            voice audio.keitaro_v_panic2
            k "Whaa! Sir Aiden, wait…!"

            show keitaro worry1 at right
            voice audio.keitaro_v_worry1b
            k "Y-Yoichi…! Calm down, we can’t do-"

            show yoichi angry4 at right3
            voice audio.yoichi_v_argh4
            yi "GRAGGHH!!!"

            show yoichi_camp at right
            show yoichi angry4 at right
            with vpunch

            scene cg black with vpunch

            k "{i}Sir Aiden sure did leave me in a pinch…{/i}"
            k "{i}It’s a good thing I knew exactly what to do to calm Yoichi down…{/i}"
            k "{i}I didn’t expect him and Sir Aiden to be so upfront with that kind of topic.{/i}"
            k "{i}But at the same time, I’m really glad to see them open up to each other like that!{/i}"
            k "{i}That was one crazy way to end the day!{/i}"
        "What about dessert?" if sidequest_hiro == False:
            $ working = True
            $ sidequest_hiro = True
            show keitaro thinking2 at p5_3
            voice audio.keitaro_v_thinking2
            k "What about dessert?"

            show natsumi talking1 at p5_4
            voice audio.natsumi_v_laugh2
            n "I’m surprised you still want dessert after a dinner like that, Keitaro!"

            show hunter thinking2 at p5_5
            voice audio.hunter_v_denial5
            hu "But I don’t see any sweets served on the dinner counter tonight…"

            show hiro talking1 at p5_1
            voice audio.hiro_v_keitaro1
            hi "I know, Keitaro! We can head over to the kitchen and I can whip something up for you!"

            show natsumi surprised1 at p5_4

            n "Oh! If you guys are going to get busy, I guess I’ll go do some chores before heading to bed tonight…! Let me head out and finish them!"

            hide natsumi_camp
            hide natsumi surprised1
            with dissolve

            show hiro_camp at p4_1
            show hiro talking1 at p4_1
            show yoichi_camp at p4_2
            show yoichi normal2 at p4_2
            show keitaro_camp at p4_3
            show keitaro thinking2 at p4_3
            show hunter_camp at p4_4
            show hunter smile1 at p4_4
            with move

            hide hunter_camp
            hide hunter smile1
            show hunter2_camp at p4_4
            show hunter2 sigh2 at p4_4
            voice audio.hunter_v_sigh5a1
            hu "*sigh* There he goes overworking himself again…"

            hide yoichi_camp
            hide yoichi normal2
            show yoichi2_camp at p4_2
            show yoichi2 annoyed1 at p4_2
            voice audio.yoichi_v_annoyed2
            yi "There’s really no stopping that workaholic."

            hide hunter2_camp
            hide hunter2 sigh2
            show hunter_camp at p4_4
            show hunter talking2 at p4_4
            voice audio.hunter_v_laugh2
            hu "I’ll go follow Natsumi and try to help him get his chores done, so he can go get some rest sooner."

            voice audio.hunter_v_goodbye2
            hu "Bye, guys. We’ll see you later!"

            hide hunter_camp
            hide hunter talking2
            with dissolve

            show hiro_camp at left
            show hiro talking1 at left
            show yoichi2_camp at center
            show yoichi2 annoyed1 at center
            show keitaro_camp at right
            show keitaro thinking2 at right
            with move

            hide hiro_camp
            hide hiro talking1
            show hiro2_camp at left
            show hiro2 talking1 at left
            voice audio.hiro_v_keitaro9
            hi "Now, how about we work on that dessert of yours, Keitaro?"

            show keitaro worry1 at right
            voice audio.keitaro_v_hiro7
            k "You don’t have to do that, Hiro! Besides, I thought you were too full to move?"

            show hiro2 annoyed4 at left
            voice audio.hiro_v_nah2
            hi "Nah, this is different! I wanna show off my culinary skills. I’m way better at that than anyone else here!"

            hide hiro2_camp
            hide hiro2 annoyed4
            show hiro_camp at left
            show hiro angry1 at left
            voice audio.hiro_v_yoichi1
            hi "Especially YOU, Wolfboy!"

            show yoichi2 annoyed1 at center
            voice audio.yoichi_v_unsure1
            yi "Seriously, Torch-head? You must be feeling super sore from your loss earlier if you’re picking a fight again already."

            show hiro angry6 at left
            voice audio.hiro_v_hmph2
            hi "Hmph! That’s not it at all! I just know that I totally outclass you when it comes to cooking!"

            hide keitaro_camp
            hide keitaro worry1
            show keitaro2_camp at right
            show keitaro2 sigh3 at right
            voice audio.keitaro_v_sigh5
            k "*sigh* Here we go again…"

            hide yoichi2_camp
            hide yoichi2 annoyed1
            show yoichi_camp at center
            show yoichi playful3 at center
            voice audio.yoichi_v_hah2
            yi "Oh, yeah?! You make it sound like it’s such a big deal, but I bet it’s not that hard to do at all!"

            show yoichi playful1 at center
            voice audio.yoichi_v_confident1
            yi "I bet I could make something way better for Keitaro right now than anything you can even come up with!"

            show hiro playful1 at left
            voice audio.hiro_v_boastful3a
            hi "Hah! You really don’t have a clue how the kitchen works if that’s what you think, Wolfboy! "

            show yoichi confident3 at center
            voice audio.yoichi_v_agree3a
            yi "Fine! Then let’s test it! We’ll both make a dessert for Keitaro, and he can decide whose is better!"

            show keitaro2 worry3 at right
            voice audio.keitaro_v_stopit1
            k "G-Guys, I’m not sure if-"

            show hiro confident3 at left
            voice audio.hiro_v_rush3
            hi "You’re on! I’ll make something that’ll blow both of you away! "

            show yoichi playful1 at center
            voice audio.yoichi_v_hiro9
            yi "Bring it on, Torch-head!"

            show keitaro2 panic1 at right

            k "W-Wait, guys-"

            hide hiro_camp
            hide hiro confident3
            hide yoichi_camp
            hide yoichi playful1
            hide keitaro2_camp
            hide keitaro2 panic1
            with moveoutright

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_kitchen_night_lightson with fade
            $ location = location_kitchen
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound night loop

            show yoichi2_camp at left
            show yoichi2 angry1 at left
            show keitaro2_camp at center
            show keitaro2 tired1 at center
            show hiro_camp at right
            show hiro talking1 at right
            voice audio.hiro_v_celebrate2
            hi "Here we are! Grab whatever ingredients you want out of the fridge, and let’s get started, Wolfboy!"

            show hiro angry1 at right

            hi "Don’t you dare ask Keitaro for help either, or that’s cheating!"

            show yoichi2 confused3 at left
            voice audio.yoichi_v_confused1
            yi "How am I supposed to cook if I don’t know what his favorite dessert is?!"

            show hiro annoyed1 at right
            voice audio.hiro_v_hmph2
            hi "Hmph! If you really knew Keitaro, then you’d know the answer to that! Good luck~"

            show hiro_camp at p5_5
            show hiro craving1 at p5_5
            with move

            show yoichi2 talking5 at left
            voice audio.yoichi_v_hiro7
            yi "Stupid Torch-head… I’ll show him that I can cook just fine…"

            show keitaro2 thinking1 at center
            voice audio.keitaro_v_thinking2
            k "U-Umm, Yoichi… You really don’t have to do this…"

            hide yoichi2_camp
            hide yoichi2 talking5
            show yoichi_camp at left
            show yoichi angry1 at left
            voice audio.yoichi_v_what3
            yi "I can’t back out now! Torch-head already started this, so now I have to finish it!"

            show yoichi confident2 at left
            voice audio.yoichi_v_hah1
            yi "Besides, how hard can it be?! I’ll make you something you’ll eat right up. You’ll see!"

            show keitaro2 sad1 at center
            voice audio.keitaro_v_agree5c
            k "O-Okay…"

            play bgsound simmer loop
            scene cg black with fade
            voice audio.yoichi_v_thinking1
            yi "Let’s see… I need bread… This garlic bread oughta do…"
            yi "And there’s no chocolate… but it looks like there’s some peanut butter over here… That’s close enough, right?"

            voice audio.yoichi_v_relief4
            yi "Finally... Marshmallows! There! Now, it just needs to cook… I guess I should boil it?"
            yi "There we go! Now, I just gotta wait a minute…"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            play sound ovending
            $ renpy.pause (1.0, hard=True)

            scene bg_kitchen_night_lightson with fade
            $ location = location_kitchen
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound night loop

            show yoichi_camp at left
            show yoichi talking2 at left
            show keitaro2_camp at center
            show keitaro2 worry1 at center
            show hiro_camp at right
            show hiro annoyed1 at right
            voice audio.yoichi_v_keitaro5
            yi "Done! It’s all ready for you, Keitaro!"

            show hiro angry1 at right
            voice audio.hiro_v_ugh2
            hi "Mine is too! But… what is that god-awful smell?!"

            show yoichi confused2 at left
            voice audio.yoichi_v_confused1
            yi "What are you talking about? I don’t smell anything!"

            show keitaro2 angry2 at center
            voice audio.keitaro_v_sniff1b
            k "*sniff* *sniff* I smell it too… It smells like someone burnt something really bad…"

            show hiro talking1 at right
            voice audio.hiro_v_yoichi1
            hi "Listen, Wolfboy. On the count of three, we’ll serve our cooking to Keitaro, alright?"

            hide yoichi_camp
            hide yoichi confused2
            show yoichi2_camp at left
            show yoichi2 talking4 at left
            voice audio.yoichi_v_agree2a
            yi "Yeah, sure, whatever. Get ready to have your ass whooped, Torch-head~"

            show hiro talking2 at right
            voice audio.hiro_v_boastful3a
            hi "One… Two…"
            hi "…THREE!"

            show cg_fade at truecenter
            show fx_sidequest_hiro at fx_pos with dissolve

            hi "GWAAHH!!! WHAT THE HELL IS THAT?!!"
            yi "Duh! It’s s’mores! What do you think it is?"
            k "Mnngkk…!"
            hi "That looks nothing like s’mores!"
            hi "…And is that garlic bread and peanut butter I’m seeing?! Why didn’t you use chocolate and graham crackers instead?!"
            yi "How should I know?!"

            hide cg_fade
            hide fx_sidequest_hiro
            with dissolve

            show hiro laugh2 at right
            voice audio.hiro_v_laugh1
            hi "HAHAHA! I can’t believe you’re seriously this bad at this!"

            hide yoichi2_camp
            hide yoichi2 talking4
            show yoichi_camp at left
            show yoichi angry1 at left
            voice audio.yoichi_v_hey2
            yi "H-Hey! It’s not as bad as you think! I’m sure it tastes fine! Come on, Keitaro. Try it!"

            hide hiro_camp
            hide hiro laugh2
            show hiro2_camp at right
            show hiro2 talking1 at right
            voice audio.hiro_v_confident3a
            hi "Are you trying to poison Keitaro?!"

            hide keitaro2_camp
            hide keitaro2 angry2
            show keitaro_camp at center
            show keitaro panic2 at center
            voice audio.keitaro_v_aah2
            k "A-Ah… It’s alright, Hiro. We can’t really know how it tastes unless I try."

            show yoichi confident2 at left

            yi "Yeah! Here, have a bite~!"

            show keitaro_camp at left
            show keitaro thinking2 at left
            with move

            show keitaro_camp at center
            show keitaro thinking2 at center
            with move

            k "*munch*"

            hide yoichi_camp
            hide yoichi confident2
            show yoichi2_camp at left
            show yoichi2 confused1 at left
            voice audio.yoichi_v_soo1a
            yi "So, how is it…?"

            hide keitaro_camp
            hide keitaro thinking2
            show keitaro2_camp at center
            show keitaro2 awkward1 at center
            k "..."

            voice audio.keitaro_v_thinking3
            k "I-It’s… really… good…?"

            show hiro2 angry1 at right
            voice audio.hiro_v_rush4
            hi "Come on, Keitaro. Don’t lie to him! You look like you’re gonna puke from just that one bite!"

            hide hiro2_camp
            hide hiro2 angry1
            show hiro_camp at right
            show hiro confident2 at right
            voice audio.hiro_v_rush3
            hi "Here, try mine! I made you pistachio ice cream~!"

            hide keitaro2_camp
            hide keitaro2 awkward3
            show keitaro_camp at center
            show keitaro panic1 at center
            voice audio.keitaro_v_panic3
            k "Wah!"

            show keitaro_camp at right3
            show keitaro amazed1 at right3
            with move

            voice audio.keitaro_v_amazed2
            k "How did you make this, Hiro?! It even has frog-shaped chocolate chips!"

            show hiro confident3 at right
            voice audio.hiro_v_conjunction2c
            hi "It was easy~! The camp’s fridge can freeze stuff real fast, and that helped a lot!"

            show keitaro amazed2 at right3
            voice audio.keitaro_v_impressed2
            k "Mmm… It’s so good! This is amazing, Hiro!"

            show yoichi2 annoyed3 at left
            voice audio.yoichi_v_apology5
            yi "Hmph. What’s so good about it? All ice cream just tastes the same."

            hide hiro_camp
            hide hiro confident3
            show hiro2_camp at right
            show hiro2 annoyed2 at right
            voice audio.hiro_v_sarcastic1
            hi "Oh yeah, Wolfboy? Here, I made one for you to try too!"

            show yoichi2 angry3 at left
            voice audio.yoichi_v_annoyed2
            yi "Tch. Fine! Doubt I’ll be impressed, though."

            show yoichi2_camp at right
            show yoichi2 angry3 at right
            with move

            show yoichi2_camp at left
            show yoichi2 pout1 at left
            with move

            yi "..."
            yi "..."
            yi "..."

            hide hiro2_camp
            hide hiro2 annoyed2
            show hiro_camp at right
            show hiro confused1 at right
            voice audio.hiro_v_sooo3
            hi "Well~? Say something!"

            show yoichi2 angry1 at left
            voice audio.yoichi_v_agree3b
            yi "You win…"

            show hiro playful1 at right
            voice audio.hiro_v_question3
            hi "What was that~? I couldn’t quite hear you~"

            hide yoichi2_camp
            hide yoichi2 angry1
            show yoichi_camp at left
            show yoichi rage1 at left
            voice audio.yoichi_v_argh1
            yi "I SAID YOU WIN! But that just means we’re even today!"

            show yoichi annoyed1 at left
            voice audio.yoichi_v_annoyed2
            yi "Don’t go thinking you’re better than me, you stupid Torch-head!"

            show yoichi_camp at center
            show yoichi angry1 at center
            with move


            yi "Come on, Keitaro! Let’s go to bed!"

            show yoichi_camp at p5_1
            show yoichi angry1 at p5_1
            show keitaro_camp at p5_2
            show keitaro talking2 at p5_2
            with move

            voice audio.keitaro_v_wait1
            k "W-Wait! I’m not done with my dessert-"

            show keitaro surprised1 at p5_2
            voice audio.keitaro_v_panic2
            k "Wahhh!"

            hide yoichi_camp
            hide yoichi angry1
            hide keitaro_camp
            hide keitaro surprised1
            with moveoutleft

            scene cg black with fade
            k "{i}It seemed like Hiro and Yoichi were always competing with each other.{/i}"
            k "{i}But I think I realized that their little competitions were really just their way of being friendly with each other…{/i}"
            k "{i}Deep down, I hoped the two of them could stay close. Even after camp!{/i}"
        "I want to go outside for a walk." if sidequest_felix == False:
            $ working = True
            $ sidequest_felix = True
            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at p5_3
            show keitaro2 thinking1 at p5_3
            voice audio.keitaro_v_thinking5a
            k "Hmm... I’m thinking of going outside for a walk."

            show natsumi amazed1 at p5_4

            n "That’s a good idea, Keitaro! We can’t really go to sleep just yet anyway! Especially after a heavy meal!"

            show hiro tired1 at p5_1

            hi "Not me~! I’m pretty sleepy, so I’m gonna go ahead!"

            hide hiro_camp
            hide hiro tired1
            with dissolve

            show natsumi angry2 at p5_4
            voice audio.natsumi_v_hiro6
            n "Hiro! You’ll get nightmares if you sleep right after you eat! Come back here!"

            show natsumi talking2 at p5_4
            voice audio.natsumi_v_hunter1
            n "Hunter! Come help me go after Hiro!"

            show hunter talking2 at p5_5
            voice audio.hunter_v_agree2b
            hu "O-Okay..!"

            hide natsumi_camp
            hide natsumi talking2
            hide hunter_camp
            hide hunter talking2
            with dissolve

            show yoichi_camp at left2
            show yoichi normal1 at left2
            show keitaro2_camp at right2
            show keitaro2 thinking1 at right2
            with move

            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_yoichi5
            k "Guess that leaves the two of us here then, Yoichi."

            hide yoichi_camp
            hide yoichi normal1
            show yoichi2_camp at left2
            show yoichi2 talking1 at left2
            voice audio.yoichi_v_thinking1
            yi "You said you wanna go out for a walk, right? "

            show yoichi2 confused2 at left2
            voice audio.yoichi_v_soo1c
            yi "Want me to come with you? I’m not ready for bed either."

            show keitaro smile1 at right2
            voice audio.keitaro_v_agree5a
            k "Sure! I’d love the company~"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_campsite_night_lightson with fade
            $ location = location_campsite
            show screen location
            show screen timeline
            show screen quick_menu
            play music time_to_get_some_rest loop
            play bgsound night loop

            show keitaro_camp at left2
            show keitaro relief4 at left2
            show yoichi_camp at right2
            show yoichi normal2 at right2
            voice audio.keitaro_v_relief3
            k "Fwahhh… The night air feels really nice!"

            show yoichi talking2 at right2

            yi "Heh, yeah. Plus, it’s about time we were able to walk around the camp again without getting yelled at."

            show keitaro talking2 at left2
            voice audio.keitaro_v_agree3
            k "You’re right… I guess this is the first evening after the entire incident with Taiga has settled."

            show keitaro_camp at center
            show keitaro compassion3 at center
            with move

            voice audio.keitaro_v_gratitude1
            k "Thank you again for everything you did to prove I was innocent, Yoichi~"

            show keitaro grin2 at center
            k "I knew I could rely on you!"

            hide yoichi_camp
            hide yoichi talking2
            show yoichi_camp_blush1 at right2
            show yoichi surprised1 at right2
            voice audio.yoichi_v_surprised2
            yi "Ghhh! Did you just get me out here to try and pull more of that romantic shit?! "

            show keitaro laugh1 at center
            voice audio.keitaro_v_laugh2
            k "Haha, no, no I was just-"

            voice audio.yuri_v_giggle1
            yu "*giggling*"

            hide keitaro_camp
            hide keitaro laugh1
            show keitaro2_camp at center
            show keitaro2 confused3 at center
            voice audio.keitaro_v_surprised4
            k "Huh. Did you hear that?"

            hide yoichi_camp_blush1
            hide yoichi surprised1
            show yoichi2_camp at right2
            show yoichi2 confused1 at right2
            voice audio.yoichi_v_what1
            yi "Hear what?"

            voice audio.yuri_v_agree1a
            yu "That’s it, Felix! You look adorable~!"

            voice audio.felix_v_yuri3
            f "A-Are you sure, Ms. Yuri? I feel a little weird…"

            show keitaro2 confused1 at center

            k "T-That sounds like Felix and Ms. Yuri… Are they in the office?"

            hide yoichi2_camp
            hide yoichi2 confused1
            show yoichi_camp at right2
            show yoichi annoyed1 at right2
            voice audio.yoichi_v_annoyed2
            yi "Tch, I bet she’s doing something creepy to Snowball! Come on! Let’s go save him."

            hide yoichi_camp
            hide yoichi annoyed1
            with moveoutright

            hide keitaro2_camp
            hide keitaro2 confused1
            show keitaro_camp at center
            show keitaro surprised1 at center
            voice audio.keitaro_v_wait3
            k "Y-Yoichi, wait!"

            hide keitaro_camp
            hide keitaro surprised1
            with moveoutright

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_office_night_lightson with fade
            $ location = location_office
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound night loop

            show keitaro2_camp at left
            show keitaro2 confused1 at left
            show yoichi_camp at center
            show yoichi angry1 at center
            show yuri_camp at right
            show yuri surprised1 at right
            voice audio.yoichi_v_yuri3
            yi "HEY! Crazy lady!"

            voice audio.yuri_v_surprised1b
            yu "O-Oh, my! What are you two doing here at this hour?"

            show keitaro2 thinking1 at left
            voice audio.keitaro_v_well2
            k "W-Well, we thought we heard you and Felix in here…"


            k "W-We were wondering what you two were doing…?"

            show yuri panic1 at right
            voice audio.yuri_v_confused2
            yu "F-Felix? Why would he be in here? I-It’s just me, doing boring old scoutmaster work!"

            show yoichi angry1 at center
            voice audio.yoichi_v_unsure1
            yi "Cut the crap! What did you do to him, you weirdo!?"

            voice audio.felix_v_thinking2c
            f "U-Umm… Is that you, Yoichi?"

            show yoichi angry5 at center
            voice audio.yoichi_v_felix2
            yi "Snowball! Does she have you locked in her closet or something?!"

            voice audio.felix_v_thinking2a
            f "U-Umm… N-No, it’s not like that exactly…"

            hide yoichi_camp
            hide yoichi angry5
            show yoichi2_camp at center
            show yoichi2 confused3 at center
            voice audio.yoichi_v_confused1
            yi "Huh? What’s going on then?"

            voice audio.felix_v_conjunction2c
            f "W-Well…"

            play music winter_wolf loop
            show cg_fade at truecenter
            show fx_sidequest_felix1 at fx_pos with dissolve

            voice audio.keitaro_v_felix4
            k "F-Felix!"

            voice audio.yoichi_v_question1c3
            yi "What the hell are you wearing, Snowball?!"

            voice audio.felix_v_conjunction2a
            f "W-Well, Ms. Yuri asked me to help her try on some old clothes…"

            voice audio.yuri_v_kyaa3
            yu "KYAAHHH! Doesn’t he just look adorable in that skirt?!"
            yu "This is truly what fantasies are made of!!"

            voice audio.yoichi_v_annoyed5b1
            yi "You’ve really gone off the deep end this time, crazy lady!"
            yi "You can’t let her abuse you like this, Snowball!"

            voice audio.felix_v_confused1
            f "H-Huh? B-But I thought I was just doing Ms. Yuri a favor…?"

            voice audio.yoichi_v_unsure1
            yi "Are you freaking kidding me?! Does this look like a ‘favor’ to you?"

            voice audio.keitaro_v_laugh4
            k "I-It is a bit strange, Felix…"

            voice audio.felix_v_thinking2b
            f "O-Oh… I didn’t realize…"

            voice audio.yoichi_v_rush4c
            yi "Come on. Get out of that crap! You don’t have to play her games!"

            voice audio.felix_v_yoichi5
            f "W-Wait, Yoichi-"

            hide cg_fade
            hide fx_sidequest_felix1
            with dissolve

            show keitaro2_camp at p4_1
            show keitaro2 worry1 at p4_1
            show yoichi2_camp at p4_2
            show yoichi2 annoyed1 at p4_2
            show felix_undie at p4_3
            show felix surprised1 at p4_3
            show yuri_camp at p4_4
            show yuri surprised1 at p4_4
            with move

            hide yuri_camp
            hide yuri surprised1
            show yuri2_camp at p4_4
            show yuri2 fangirl10 at p4_4
            voice audio.yuri_v_kyaa3
            yu "KYAHHH! Now, they’re stripping each other!!"

            show yuri2 fangirl9 at p4_4
            voice audio.yuri_v_toocute2
            yu "Where will this scene lead to now?!"

            hide yoichi2_camp
            hide yoichi2 annoyed1
            show yoichi_camp at p4_2
            show yoichi surprised1 at p4_2
            voice audio.yoichi_v_surprised2
            yi "Ghhh! We gotta get out of here! Come on, Snowball!"

            show felix worry1 at p4_3
            voice audio.felix_v_wait2
            f "W-Wait, m-my clothes-"

            show yoichi angry1 at p4_2
            voice audio.yoichi_v_keitaro2
            yi "Grab ‘em, Keitaro! I’m taking Snowball!"

            hide felix_undie
            hide felix worry1
            hide yoichi_camp
            hide yoichi angry1
            with dissolve

            show yuri2 fangirl1 at p4_4
            voice audio.yuri_v_takenaway5
            yu "Noooo, don’t go! You don’t have to be shy; you can do it in here! I won’t stop you!"

            show keitaro2 thinking2 at p4_1
            voice audio.keitaro_v_thinking2
            k "U-Umm… I’ll just grab these and leave too…"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_campsite_night_lightson with fade
            $ location = location_campsite
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop
            play bgsound night loop

            show keitaro_camp at left
            show keitaro worry1 at left
            show yoichi2_camp at center
            show yoichi2 annoyed1 at center
            show felix_camp at right
            show felix relief4 at right
            voice audio.felix_v_relief1d
            f "*phew* Thanks for getting my clothes, Keitaro… I thought I was going to have to walk back to my cabin like that…"

            show keitaro talking1 at left
            voice audio.keitaro_v_aah2
            k "A-Ah, don’t mention it, Felix…"

            play sound headbonk
            show felix pain1 at right
            voice audio.felix_v_pain1c
            f "O-Oww! Yoichi!" with vpunch

            hide yoichi2_camp
            hide yoichi2 annoyed1
            show yoichi_camp at center
            show yoichi angry1 at center
            voice audio.yoichi_v_apology3
            yi "That’s for being too gullible, you dummy!"

            show felix confused3 at right
            voice audio.felix_v_confused1
            f "W-What are you talking about?"

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at center
            show yoichi2 angry1 at center
            voice audio.yoichi_v_unimpressed2
            yi "You can’t just agree to what other people say without thinking!"
            yi "You’re gonna get yourself into another nasty situation if you do! Trust me!"

            show yoichi2 angry2 at center
            voice audio.yoichi_v_apology6
            yi "You’re lucky we came in when we did. There’s no telling what else the crazy lady would have made you do!"

            show felix worry2 at right
            voice audio.felix_v_apology3
            f "I-I’m sorry, Yoichi… I didn’t realize…"

            show yoichi2 annoyed2 at center
            voice audio.yoichi_v_annoyed2
            yi "Tch. Well, pay more attention next time."
            yi "You need to learn to look out for yourself. People like me won’t always be around, you know."

            show felix talking2 at right
            voice audio.felix_v_gratitude1b
            f "R-Right… W-Well, thank you both."

            show felix compassion2 at right
            f "Especially you, Yoichi. I guess, even after all this time, you’ve still got something to teach me."

            hide yoichi2_camp
            hide yoichi2 annoyed2
            show yoichi_camp at center
            show yoichi annoyed1 at center
            voice audio.yoichi_v_rage3
            yi "S-Shut it. Just get back to your cabin before she comes after you again."

            show yoichi confident3 at center
            voice audio.yoichi_v_compassion1a2
            yi "And don’t worry, we won’t tell anyone about this. No reason for them to know. Right, Keitaro?"

            show keitaro talking1 at left
            voice audio.keitaro_v_agree3
            k "O-Oh, right!"

            show felix talking3 at right
            voice audio.felix_v_gratitude2a
            f "Thanks, guys… I guess I’ll head back then!"

            voice audio.felix_v_goodbye2a
            f "Goodnight!"

            hide felix_camp
            hide felix talking3
            with dissolve

            show keitaro_camp at left2
            show keitaro playful1 at left2
            show yoichi_camp at right2
            show yoichi confident3 at right2
            with move

            voice audio.keitaro_v_laugh4
            k "Hehe~"

            hide yoichi_camp
            hide yoichi confident3
            show yoichi2_camp at right2
            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_what2
            yi "What? You’ve got that annoying look again…"

            show keitaro talking1 at left2
            voice audio.keitaro_v_well1
            k "It’s just really sweet how you care about Felix like this~"

            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "He really looks up to you, you know."

            show yoichi2 annoyed2 at right2
            voice audio.yoichi_v_annoyed2
            yi "Tch! W-Whatever! I’m only trying to make sure he doesn’t get screwed over in life!"

            show yoichi2 talking1 at right2
            voice audio.yoichi_v_annoyed5b1
            yi "Believe me. He has no clue how to handle himself the way he is now, so I can’t help but toughen him up!"

            show keitaro laugh2 at left2
            voice audio.keitaro_v_laugh1
            k "Haha, alright, Yoichi. Whatever you say~"

            show keitaro talking2 at left2
            voice audio.keitaro_v_rush1
            k "Come on. It’s getting late – we can head to bed now!"

            scene cg black with fade
            k "{i}Yoichi may seem mean to Felix on the surface but I can tell how much he really does care…{/i}"
            k "{i}I think that Felix can tell too, and he takes all of Yoichi’s advice to heart…{/i}"
            k "{i}Hopefully those two can both continue to learn from each other! {/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day21_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
