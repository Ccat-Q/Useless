label day31_hunter:
    $ day = timeline_day31
    $ day_num = "Day 31"
    $ time = timeline_timeday
    $ location = location_messhall
    scene bg_messhall_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro_costume at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_mnn1b
    k "Hnn… Where am I…?"

    show keitaro panic2 at center
    voice audio.keitaro_v_panic3
    k "W-Wah! We’re still in the mess hall?!"

    show keitaro panic1 at center
    voice audio.keitaro_v_hunter4
    k "H-Hunter! Wake up!"

    show keitaro_costume at left2
    show keitaro panic1 at left2
    with move

    show hunter_costume at right2
    show hunter sigh3 at right2
    with dissolve

    voice audio.hunter_v_mnn1d
    hu "M-Mnn… What is it, Keitaro…?"

    show keitaro shy2 at left2
    voice audio.keitaro_v_sigh4
    k "W-We fell asleep in the mess hall! And we’re still in our costumes too!"

    show hunter worry2 at right2
    voice audio.hunter_v_panic2
    hu "Oh, no! And it’s almost noon! How could we have slept in so late?!"

    show keitaro worry2 at left2
    voice audio.keitaro_v_thinking4a
    k "I don’t know… But I don’t see anyone else in here… "

    show keitaro confused3 at left2

    k "It looks like nobody came in this morning either… All the stuff from the party last night is still here!"

    show hunter sigh1 at right2
    voice audio.hunter_v_relief4a1
    hu "Phew… I guess everyone else is sleeping. We all did stay up really late…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_rush1
    k "S-Still we should hurry and get changed before someone else notices us!"

    show keitaro_costume at p5_1
    show keitaro panic1 at p5_1
    show hunter_costume at p5_2
    show hunter worry1 at p5_2
    with move

    show aiden_camp at p5_5
    show aiden pout1 at p5_5
    with dissolve


    a "*whistling*"

    show aiden_camp at center
    show aiden talking2 at center
    with move

    voice audio.aiden_v_surprised2b
    a "Whoa, Keitaro, Hunter! You two are up early!"

    show keitaro_costume at left
    show keitaro panic1 at left
    show hunter_costume at center
    show hunter worry2 at center
    show aiden_camp at right
    show aiden normal2 at right
    with move

    voice audio.hunter_v_panic7a
    hu "Wah! Sir Aiden!"

    show aiden confused2 at right
    voice audio.aiden_v_confused2a
    a "Eh? Why are you two still in costume? Did you two sleep here the entire night?!"
    a "Geez, you two must’ve had a wild afterparty after the cleanup last night, huh…?"

    show keitaro worry1 at left
    voice audio.keitaro_v_aah2
    k "A-Ah…! Well…"

    hide aiden_camp
    hide aiden normal2
    show aiden2_camp at right
    show aiden2 compassion2 at right
    voice audio.aiden_v_compassion1a
    a "It’s alright! Don’t look so embarrassed. I guess we all had a crazy time, haha! "
    a "As expected, looks like no one’s up yet! With how nuts everything turned out last night, I’m sure everyone’s still sleeping."

    hide aiden2_camp
    hide aiden2 compassion2
    show aiden_camp at right
    show aiden thinking1 at right
    voice audio.aiden_v_thinking1
    a "And I think it's about time I prep some lunch."
    a "You two should get back in your cabin and get changed! After all, you guys are still in costume!"

    show aiden playful2 at right
    voice audio.aiden_v_scheming2
    a "Luckily, everyone’s still asleep! You should be able to make it back before they notice!"

    show keitaro talking1 at left
    show keitaro_sweat1 at left
    voice audio.keitaro_v_gratitude2
    k "R-Right! Thank you, Sir Aiden!"

    hide aiden_camp
    hide aiden thinking1
    show aiden2_camp at right
    show aiden2 confident2 at right
    voice audio.aiden_v_response1
    a "Hehe, don’t mention it~"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show keitaro2_sleep at left2
    show keitaro2 sigh3 at left2
    show hunter_sleep at right2
    show hunter normal1 at right2
    voice audio.keitaro_v_sigh5
    k "Wah… I can’t believe Sir Aiden saw us…"

    show hunter worry2 at right2
    voice audio.hunter_v_relief3
    hu "W-We’re lucky he let that slide…"

    hide keitaro2_sleep
    hide keitaro2 sigh3
    show keitaro_sleep at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah, and thank goodness no one else saw us on the way out either! "

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "It looks like he was right, though. Everyone here is still asleep… Even Natsumi…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_amazed2
    k "Wow, this is so unusual… Usually Natsumi and Hiro are the first ones awake…"

    show hunter smile2 at right2
    voice audio.hunter_v_laugh2
    hu "The party really tired them out last night too, I guess…"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh2
    k "Haha, you can say that again."

    show keitaro_sleep at center
    show keitaro laugh2 at center
    show hunter_sleep at right
    show hunter smile2 at right
    with move

    show hiro2_sleep at left
    show hiro2 tired2 at left
    with dissolve

    voice audio.hiro_v_yawn1d
    hi "*yawn* Could you guys keep it down a little? "

    show keitaro talking2 at center
    voice audio.keitaro_v_hiro9
    k "Oh, Hiro! You’re up!"

    show hiro2 confused1 at left
    voice audio.hiro_v_question2
    hi "How are you two already awake? After last night’s party, shouldn’t you two be super tired like the rest of us? "

    show keitaro panic2 at center
    voice audio.keitaro_v_well2
    k "A-Ah… Well, I guess Hunter and I have just been a little restless after celebrating so much…"

    show hiro2 tired3 at left
    voice audio.hiro_v_thinking3a
    hi "Hmm… if you guys say so. "

    hide keitaro_sleep
    hide keitaro panic2
    show keitaro2_sleep at center
    show keitaro2 talking2 at center
    voice audio.keitaro_v_conjunction2b
    k "And besides, it’s already afternoon…"

    show hiro2_sleep at p4_1
    show hiro2 tired3 at p4_1
    show keitaro2_sleep at p4_2
    show keitaro2 normal2 at p4_2
    show hunter_sleep at p4_3
    show hunter normal1 at p4_3
    with move

    show natsumi_sleep at p4_4
    show natsumi surprised3 at p4_4
    with dissolve

    voice audio.natsumi_v_question3a
    n "W-Wait! What?! "
    n "It’s almost lunchtime?! I’m late for my chores!"

    show natsumi sad5 at p4_4
    voice audio.natsumi_v_panic1
    n "Why didn’t my alarm wake me up?! I set up five of them just to be sure!!"

    show hiro2 awkward3 at p4_1
    voice audio.hiro_v_relief3
    hi "Chill, Natsumi! I think we all woke up really late… "
    hi "I probably missed out on preparing breakfast with Bro-Aiden too."

    show natsumi awkward4 at p4_4
    voice audio.natsumi_v_worry4d
    n "Oh, no! The laundry! "
    n "I forgot to take out the sheets from the washing machine! I can’t let Scoutmaster Yoshi see that!"

    show hiro2_sleep at p5_1
    show hiro2 awkward3 at p5_1
    show keitaro2_sleep at p5_2
    show keitaro2 normal2 at p5_2
    show hunter_sleep at p5_3
    show hunter normal1 at p5_3
    show natsumi_sleep at p5_4
    show natsumi awkward4 at p5_4
    with move

    show yoichi_sleep at p5_5
    show yoichi angry1 at p5_5
    with dissolve

    voice audio.yoichi_v_hey2
    yi "Would you stop being such a nag first thing in the morning, Mr. Perfect?!"

    show yoichi angry4 at p5_5
    voice audio.yoichi_v_grr1
    yi "I’m trying to sleep here!"
    yi "I still have a headache from all the partying last night. And you screaming in the morning is only making it worse!"

    show natsumi talking4 at p5_4
    voice audio.natsumi_v_yoichi2
    n "I can’t help it, Yoichi! This is not the way Scoutmaster Yoshi trained me to do things!"

    hide yoichi_sleep
    hide yoichi angry4
    show yoichi2_sleep at p5_5
    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh, you’re hopeless."

    hide natsumi_sleep
    hide natsumi talking4
    show natsumi2_sleep at p5_4
    show natsumi2 talking2 at p5_4
    voice audio.natsumi_v_confused3a
    n "H-Huh…?"

    show natsumi2_sleep at p9_9
    show natsumi2 talking2 at p9_9
    with move

    hide yoichi2_sleep
    hide yoichi2 annoyed1
    show yoichi_sleep at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_natsumi8
    yi "Hey, Mr. Perfect! We’re not done talking!"

    hide natsumi2_sleep
    hide natsumi2 talking2
    show natsumi_sleep at p9_9
    show natsumi thinking1 at p9_9
    voice audio.natsumi_v_thinking3a
    n "I didn’t know we were having guests today…"

    hide hiro2_sleep
    hide hiro2 awkward3
    show hiro_sleep at p5_1
    show hiro talking1 at p5_1
    voice audio.hiro_v_doubt1
    hi "Huh? Guests? What do you mean, Natsumi?"

    show natsumi thinking2 at p9_9
    voice audio.natsumi_v_unsure1
    n "I could’ve sworn I just saw Ms. Yuri walking with a strange couple around the campgrounds."

    show hiro confused1 at p5_1
    voice audio.hiro_v_question1
    hi "A strange couple? "

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p5_5
    show yoichi2 thinking1 at p5_5
    voice audio.yoichi_v_thinking1
    yi "I don’t see anyone! You sure you’re not just hungover, Mr. Perfect? "

    show hiro pout1 at p5_1
    voice audio.hiro_v_hmph2
    hi "If there’s anyone who got drunk last night, it’s you, Wolfboy!"

    show natsumi_sleep at p5_4
    show natsumi sigh3 at p5_4
    with move

    voice audio.natsumi_v_sigh1
    n "*sigh* Yeah… Hiro and I had to join forces after you passed out last night just to move you to your bed."

    show natsumi tired1 at p5_4
    voice audio.natsumi_v_sigh4
    n "I even had to clean up after all your vomit here in the cabin."

    hide hiro_sleep
    hide hiro angry2
    show hiro2_sleep at p5_1
    show hiro2 angry1 at p5_1
    voice audio.hiro_v_annoyed1
    hi "Eew! Just remembering it is grossing me out!"

    hide yoichi2_sleep
    hide yoichi2 thinking1
    show yoichi_sleep at p5_5
    show yoichi surprised2 at p5_5
    voice audio.yoichi_v_what3
    yi "W-Wha! It wasn’t that bad!!"

    show natsumi talking2 at p5_4
    voice audio.natsumi_v_yoichi5
    n "But seriously, Yoichi. I really did see a couple out there! They both had blonde hair, and they looked really prim and proper!"

    hide hiro2_sleep
    hide hiro2 angry1
    show hiro_sleep at p5_1
    show hiro talking2 at p5_1
    voice audio.hiro_v_conjunction2c
    hi "Sir Goro probably found some fancy people to sponsor the camp ‘cuz of all the attention it’s been getting! "

    show natsumi thinking1 at p5_4
    voice audio.natsumi_v_thinking3a
    n "Hmm, you’re probably right…"

    show yoichi_sleep at p5_4
    show yoichi annoyed3 at p5_4
    with move

    show yoichi_sleep at p5_5
    show yoichi annoyed3 at p5_5
    with move

    yi "*punches Natsumi’s arm*"

    hide natsumi_sleep
    hide natsumi thinking1
    show natsumi2_sleep at p5_4
    show natsumi2 angry1 at p5_4
    voice audio.natsumi_v_pain1
    n "O-Ow! Yoichi! What was that for!?"

    hide yoichi_sleep
    hide yoichi annoyed3
    show yoichi2_sleep at p5_5
    show yoichi2 angry2 at p5_5
    voice audio.yoichi_v_apology2
    yi "That’s for making fun of me for last night. Even when I didn't do anything!"

    hide natsumi2_sleep
    hide natsumi2 angry1
    show natsumi_sleep at p5_4
    show natsumi talking4 at p5_4
    voice audio.natsumi_v_but2
    n "But you did! We were just telling you about what really happened! "

    show yoichi2 talking3 at p5_5
    voice audio.yoichi_v_conjunction1a1
    yi "Y-Yeah, well… you didn’t have to be so freakin’ naggy about it! "

    hide natsumi_sleep
    hide natsumi talking4
    show natsumi2_sleep at p5_4
    show natsumi2 sigh1 at p5_4
    voice audio.natsumi_v_sigh1
    n "*sigh* There’s really no use arguing with you…"

    show natsumi2 talking4 at p5_4
    voice audio.natsumi_v_conjunction1
    n "If you need me, I’ll be out helping Sir Aiden with the chores!"

    show hiro talking2 at p5_1
    voice audio.hiro_v_natsumi1
    hi "A-Ah, I’ll go too, Natsumi! I’m already late for lunch prep! "

    hide natsumi2_sleep
    hide natsumi2 talking4
    show natsumi_sleep at p5_4
    show natsumi talking1 at p5_4
    voice audio.natsumi_v_goodbye1
    n "See you guys later!"

    hide natsumi_sleep
    hide natsumi talking1
    hide hiro_sleep
    hide hiro talking2
    with dissolve

    show keitaro2_sleep at left
    show keitaro2 thinking1 at left
    show hunter_sleep at center
    show hunter normal1 at center
    show yoichi2_sleep at right
    show yoichi2 normal1 at right
    with move

    voice audio.keitaro_v_yoichi9
    k "What about you, Yoichi?"

    show yoichi2 annoyed2 at right
    voice audio.yoichi_v_annoyed2
    yi "Psh. I’m busy and I got stuff to do outside too. Catch you dorks later! "

    hide yoichi2_sleep
    hide yoichi2 annoyed2
    with dissolve

    show keitaro2_sleep at left2
    show keitaro2 thinking1 at left2
    show hunter_sleep at right2
    show hunter normal1 at right2
    with move

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "I guess it’s back to just us again, Hunter."

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at right2
    show hunter2 thinking2 at right2
    hu "..."

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_hunter4
    k "Hmm? Hunter?"

    hide hunter2_sleep
    hide hunter2 thinking1
    show hunter_sleep at right2
    show hunter surprised2 at right2
    voice audio.hunter_v_panic7a
    hu "A-Ah…! Did you say something, Keitaro?"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at left2
    show keitaro sad1 at left2
    voice audio.keitaro_v_thinking4c
    k "You looked like you were lost in thought, Hunter. Something on your mind?"

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b
    hu "O-Oh, well… I was just wondering who the guests Natsumi was talking about were… "

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Well… they might just be sponsors for the camp like Hiro said. Sir Goro has been looking for some ever since the fundraising campaign."

    show hunter talking3 at right2
    voice audio.hunter_v_agree4e
    hu "Ah… Yeah, Keitaro. That’s probably it… "

    show keitaro worry1 at left2
    k "{i}(Hunter is definitely worrying about something… Maybe there’s something I can do to take his mind off of it.){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Hunter is definitely worrying about something… Maybe there’s something I can do to take his mind off of it.){fast}{/i}"
        "Shouldn't we be doing something important?":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_sleep
            hide keitaro worry1
            show keitaro2_sleep at left2
            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking2
            k "Umm… Hunter…? Shouldn’t we be doing something important?"

            show hunter surprised3 at right2
            voice audio.hunter_v_surprised2
            hu "Oh, right…! I was actually thinking of giving my parents a call today and talking to them about my art school application."
            hu "It’s the weekend starting today. My parents should have some free time to talk now."

            hide keitaro2_sleep
            hide keitaro2 thinking1
            show keitaro_sleep at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_thinking1
            k "Wanna head over to the office and call them? "

            hide hunter_sleep
            hide hunter surprised3
            show hunter2_sleep at right2
            show hunter2 talking2 at right2
            voice audio.hunter_v_conjunction4b1
            hu "Well, maybe I was just a little nervous. I do think I’ll be okay this time, Keitaro."

            show keitaro smile1 at left2
            voice audio.keitaro_v_laugh4
            k "That’s good to hear, Hunter! "

            show keitaro talking1 at left2
            voice audio.keitaro_v_rush1
            k "Now, come on. Let’s go and have that talk!"

            hide hunter2_sleep
            hide hunter2 talking2
            show hunter_sleep at right2
            show hunter talking1 at right2
            voice audio.hunter_v_agree3a
            hu "O-Okay, Keitaro…!"
        "The camp term is ending soon.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_sleep
            hide keitaro worry1
            show keitaro2_sleep at left2
            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking1
            k "Umm… Hunter...? Since the fundraising and the party are over, I think the camp term may really be ending soon…"

            hide keitaro2_sleep
            hide keitaro2 thinking1
            show keitaro_sleep at left2
            show keitaro talking3 at left2
            voice audio.keitaro_v_unsure1
            k "Maybe it’s time to give your parents a call and talk to them about your art school application?"

            show hunter surprised3 at right2
            voice audio.hunter_v_surprised2
            hu "Ah, of course… I was just thinking about that too."

            show hunter talking2 at right2
            hu "It’s the weekend, starting today. My parents should have some free time now to talk."

            show keitaro talking2 at left2
            voice audio.keitaro_v_thinking1
            k "Wanna head over to the office and call them? "

            hide hunter_sleep
            hide hunter talking2
            show hunter2_sleep at right2
            show hunter2 talking2 at right2
            voice audio.hunter_v_conjunction4b1
            hu "Well, maybe I was just a little nervous. I do think I’ll be okay this time, Keitaro."

            show keitaro smile1 at left2
            voice audio.keitaro_v_laugh4
            k "That’s good to hear, Hunter! "

            show keitaro talking1 at left2
            voice audio.keitaro_v_rush1
            k "Now, come on. Let’s go and have that talk!"

            hide hunter2_sleep
            hide hunter2 talking2
            show hunter_sleep at right2
            show hunter talking1 at right2
            voice audio.hunter_v_agree3a
            hu "O-Okay, Keitaro…!"
        "Should we call your parents today?":
            $ working = True
            $ score_hunter += 1
            show keitaro surprised1 at left2
            voice audio.keitaro_v_oh3
            k "Oh! Speaking of guests… Aren’t we supposed to call your parents today, Hunter?"

            show hunter surprised3 at right2
            voice audio.hunter_v_surprised2
            hu "Oh, Keitaro, I was just thinking about that too."

            show hunter talking2 at right2
            voice audio.hunter_v_conjunction4b1
            hu "It’s the weekend starting today. My parents should have some free time now to talk."

            show keitaro talking2 at left2
            voice audio.keitaro_v_thinking1
            k "Wanna head over to the office and call them? "

            hide hunter_sleep
            hide hunter talking2
            show hunter2_sleep at right2
            show hunter2 talking2 at right2
            voice audio.hunter_v_conjunction4b1
            hu "Well, maybe I was just a little nervous. I do think I’ll be okay this time, Keitaro."

            show keitaro smile1 at left2
            voice audio.keitaro_v_laugh4
            k "That’s good to hear, Hunter! "

            show keitaro talking1 at left2
            voice audio.keitaro_v_rush1
            k "Now, come on. Let’s go and have that talk!"

            hide hunter2_sleep
            hide hunter2 talking2
            show hunter_sleep at right2
            show hunter talking1 at right2
            voice audio.hunter_v_agree2a
            hu "O-Okay, Keitaro…!"
        "Let's get an update about your art school application.":
            $ working = True
            $ score_hunter += 2
            show keitaro talking2 at left2
            voice audio.keitaro_v_hunter4
            k "Ah, Hunter! Since the fundraising and the party are over, maybe this is the best time to update the progress on your art school application!"

            show hunter surprised3 at right2
            voice audio.hunter_v_surprised2
            hu "Oh, Keitaro, I was just thinking about that too."

            show hunter talking2 at right2
            hu "It’s the weekend starting today. My parents should have some free time now to talk."

            show keitaro talking1 at left2
            voice audio.keitaro_v_rush1
            k "Let’s head over to the office and give them a call!"

            show keitaro compassion3 at left2
            voice audio.keitaro_v_dontworry1
            k "And don’t worry, Hunter. I’ll be right there beside you. "

            show hunter smile1 at right2
            voice audio.hunter_v_agree2a
            hu "Okay, Keitaro…!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_office_day with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside_fast loop
    play bgsound birds loop

    show yuri_camp at left
    show yuri normal1 at left
    show hunter_camp_cap at center
    show hunter talking1 at center
    show keitaro_camp at right
    show keitaro normal1 at right
    voice audio.hunter_v_greeting1
    hu "Hello, Ms. Yuri. Is it okay if we use the phone to—"

    show yuri surprised1 at left
    voice audio.yuri_v_surprised1a
    yu "Oh! Hunter! Just in time! "

    show yuri laugh1 at left
    voice audio.yuri_v_giggle2
    yu "Look who came by to visit you!"

    show yuri_camp at p5_1
    show yuri normal1 at p5_1
    show hunter_camp_cap at p5_4
    show hunter surprised1 at p5_4
    show keitaro_camp at p5_5
    show keitaro surprised1 at p5_5
    with move

    show archer_casual at p5_2
    show archer normal1 at p5_2
    show heather_casual at p5_3
    show heather talking3 at p5_3
    with dissolve

    voice audio.heather_v_greeting1a
    he "Hi, sweetie~"

    show hunter surprised2 at p5_4
    voice audio.hunter_v_mom4
    hu "M-Mom! Dad! W-What…? When did you!?" with vpunch

    show archer talking1 at p5_2
    voice audio.archer_v_conjunction2c
    ar "We got your call last night… I’m sorry we couldn’t pick up, Hunter. We were still in a meeting that time."

    show heather compassion1 at p5_3
    voice audio.heather_v_thinking2b
    he "We wanted to call back, but your father and I decided to visit you instead! "

    show archer laugh2 at p5_2
    voice audio.archer_v_laugh1a
    ar "It’s just been so long, and we missed our son so bad!"

    show yuri talking1 at p5_1
    voice audio.yuri_v_conjunction6c1
    yu "Mr. Archer and Mrs. Heather Springfield left a message last night saying they were going to come by, actually."
    yu "I was supposed to inform you about it, Hunter, but it was so late at the time, I figured you were already asleep in the cabin! "

    show archer surprised1 at p5_2
    voice audio.archer_v_surprised1a
    ar "Oh? And who might this be next to you, Hunter? Is he your friend? "

    show hunter talking1 at p5_4
    voice audio.hunter_v_agree4c2
    hu "A-Ah…! Yes, Dad. This is Keitaro!"

    show keitaro talking1 at p5_5
    voice audio.keitaro_v_greeting1
    k "It’s a pleasure to meet you, Mr. And Mrs. Springfield!"

    show archer laugh2 at p5_2
    voice audio.archer_v_gratitude1b
    ar "The pleasure’s all mine, Keitaro. "

    show archer talking3 at p5_2
    ar "Thank you for being so friendly to our son! "

    show heather excited1 at p5_3
    voice audio.heather_v_agree1a
    he "Yes! It’s such a delight to see you were patient enough to befriend our little Hunter here! "

    show hunter angry3 at p5_4
    voice audio.hunter_v_mom3
    hu "M-Mom!"

    show heather laugh2 at p5_3
    voice audio.heather_v_laugh1a
    he "Haha, of course I’m just teasing, dear~"

    show hunter talking2 at p5_4
    voice audio.hunter_v_apology6b1
    hu "I’m sorry. I’m just surprised. I really didn’t expect you guys to visit. "

    show archer amazed1 at p5_2
    voice audio.archer_v_conjunction2a
    ar "Well, I’m really impressed, Hunter! "
    ar "You were always so shy and quiet; I’m so relieved you were able to make some friends of your own!"

    show archer talking4 at p5_2
    voice audio.archer_v_proud1a
    ar "It looks like this camp’s teaching you a lot of new social skills, Hunter! I guess we owe a lot to your teachers here!"

    show yuri talking2 at p5_1
    voice audio.yuri_v_surprised1a
    yu "Oh, there's really no need to thank us. Hunter here learned to open up all on his own! We were just his guides!"

    show heather smile1 at p5_3
    voice audio.heather_v_gratitude1a
    he "We are grateful nonetheless. "

    show archer talking1 at p5_2
    voice audio.archer_v_hunter1
    ar "By the way, Hunter! Tell us about how you’ve been doing during your stay here!"

    show archer talking2 at p5_2

    ar "We’ve really wanted to catch up with you, you know!"

    show heather talking1 at p5_3
    voice audio.heather_v_conjunction1a
    he "And, if it’s okay with the scoutmasters, maybe we could even have a little tour of the facilities!"

    show yuri talking1 at p5_1
    voice audio.yuri_v_agree1b
    yu "But of course! If you and Mr. Springfield would like, I could give you both a tour of the camp and introduce you to all the amenities and activities our campers partake in."

    show archer laugh1 at p5_2
    voice audio.archer_v_laugh1a
    ar "You don’t have to worry about that, really. "

    show archer talking1 at p5_2
    voice audio.archer_v_conjunction1a
    ar "We want to spend our time with our son~ And I’m sure he’s more than capable of doing that for us now. "

    show yuri talking2 at p5_1
    voice audio.yuri_v_hunter5b
    yu "Oh, sure! Is that alright with you, Hunter?"

    show hunter smile1 at p5_4
    voice audio.hunter_v_agree2b
    hu "It’s okay, Ms. Yuri. I’d be happy to give them a tour. "

    show heather smile1 at p5_3
    voice audio.heather_v_rush1a
    he "Splendid! Shall we go, dear?"

    show archer laugh1 at p5_2
    voice audio.archer_v_hunter2
    ar "Haha! Lead the way, Hunter. "

    show hunter talking2 at p5_4
    voice audio.hunter_v_dad3
    hu "H-Here, Mom and Dad. Just follow me."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}Hunter went on to give his parents a tour of all the campgrounds.{/i}"
    k "{i}I’m sure it was the perfect opportunity for him to talk about his plans for going to art school.{/i}"
    k "{i}Hunter’s parents did seem really nice, after all! I knew I could trust Hunter to open things up and talk to them seriously. {/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop

    show keitaro_camp at center
    show keitaro relief4 at center
    voice audio.keitaro_v_relief4
    k "Phew, finally updated my journal~!"

    show keitaro confused1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… Looks like Hunter is really taking his time on the tour with his parents. "
    k "I bet they’re really impressed with the camp. And they’ve probably noticed just how much Hunter has grown past his old shy self too!"

    show keitaro_camp at p5_5
    show keitaro confused1 at p5_5
    with move

    show hiro2_camp at p5_1
    show hiro2 angry3 at p5_1
    show natsumi_camp at p5_2
    show natsumi normal1 at p5_2
    with dissolve

    voice audio.hiro_v_ugh2
    hi "Ugh… I can’t believe how many chores we had to do just after getting up! I’m so tired!"

    show natsumi laugh1 at p5_2
    voice audio.natsumi_v_laugh2
    n "Haha! Trust me, Hiro. Your body will get used to it soon."

    show natsumi surprised2 at p5_2
    voice audio.natsumi_v_surprised1
    n "Oh, Keitaro. I didn’t know you were here."

    show keitaro talking2 at p5_5
    voice audio.keitaro_v_greeting1
    k "Ah, hi, guys~"

    show hiro2_camp at left
    show hiro2 confused2 at left
    show natsumi_camp at center
    show natsumi normal1 at center
    show keitaro_camp at right
    show keitaro normal1 at right
    with move

    voice audio.hiro_v_thinking3a
    hi "Hmm..."

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at right
    show keitaro2 confused1 at right
    voice audio.keitaro_v_hiro7
    k "W-What’s wrong, Hiro…?"

    show hiro2 talking1 at left
    voice audio.hiro_v_conjunction2c
    hi "It’s just so weird seeing you without Hunter, Keitaro."

    show natsumi talking2 at center
    voice audio.natsumi_v_agree3a
    n "Oh, right! I knew there was something missing! It was Hunter!"

    show keitaro2 thinking1 at right
    voice audio.keitaro_v_guys1e1
    k "G-Guys, you know Hunter can have his own time alone too, right?"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at left
    show hiro laugh2 at left
    voice audio.hiro_v_laugh1
    hi "Haha, we know! But every time we see you or Hunter, it’s always a bundle!"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at right
    show keitaro talking2 at right
    voice audio.keitaro_v_well1
    k "Well, Hunter’s busy with his parents at the moment."

    show hiro confused1 at left
    voice audio.hiro_v_question2
    hi "With his parents?"

    show keitaro talking1 at right
    voice audio.keitaro_v_agree2
    k "Yeah, turns out the couple Natsumi saw earlier were actually Hunter’s parents!"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at center
    show natsumi2 talking4 at center
    voice audio.natsumi_v_surprised1
    n "Oh! That makes sense! They looked so much like Hunter, now that I think about it!"
    n "Were you able to meet them yet, Keitaro? What are they like?"

    show hiro talking1 at left
    voice audio.hiro_v_agree4c
    hi "Yeah, judging by Hunter’s stories, they seem pretty scary and strict."

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at right
    show keitaro2 talking1 at right
    voice audio.keitaro_v_conjunction2b
    k "Actually… they were really sweet and kind. I was expecting them to be strict because of how scared Hunter was of telling them about his plans."

    show hiro confused2 at left
    voice audio.hiro_v_conjunction2a
    hi "Maybe Hunter was just exaggerating. He always sounds a little scared and nervous whenever he talks anyway."

    show hiro_camp at p4_2
    show hiro confused2 at p4_2
    show natsumi2_camp at p4_3
    show natsumi2 normal1 at p4_3
    show keitaro2_camp at p4_4
    show keitaro2 normal1 at p4_4
    with move

    show yoichi2_camp at p4_1
    show yoichi2 thinking1 at p4_1
    with dissolve

    voice audio.yoichi_v_thinking1
    yi "So, those are Twinkerbell’s folks, huh?"
    yi "I’ve been picking their scent up all day long. They all smell exactly the same."

    show natsumi2 talking3 at p4_3
    voice audio.natsumi_v_doubt3
    n "Maybe it’s best if we ask Yoichi about it. His gut feeling is usually right after all."

    show yoichi2 confused1 at p4_1
    voice audio.yoichi_v_confused1
    yi "What are you blabbering on about, Mr. Perfect?"

    hide natsumi2_camp
    hide natsumi2 talking3
    show natsumi_camp at p4_3
    show natsumi talking2 at p4_3
    voice audio.natsumi_v_unsure1
    n "We were just wondering what Hunter’s parents are like. Do you have any ideas?"

    show yoichi2 talking1 at p4_1
    voice audio.yoichi_v_unsure1
    yi "Beats me. I can’t sniff out personalities, stupid. "

    show hiro laugh2 at p4_2
    voice audio.hiro_v_laugh2
    hi "Haha, Wolfboy has a point. We honestly won’t know ‘til we actually meet them."

    show natsumi talking1 at p4_3
    voice audio.natsumi_v_unsure2
    n "Well, if Keitaro says that they were nice and sweet, then I believe him~"

    hide keitaro2_camp
    hide keitaro2 normal1
    show keitaro_camp at p4_4
    show keitaro smile2 at p4_4
    voice audio.keitaro_v_laugh4
    k "At least, Hunter can have enough private time with them to talk about going to art school now!"

    voice audio.natsumi_v_agree3a
    n "Yeah, you’re right, Keitaro. I do hope it goes well for him. "
    n "It feels as if all Hunter needs now is their approval to pursue his dreams."

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p4_1
    show yoichi talking1 at p4_1
    voice audio.yoichi_v_hey1
    yi "Hey, I smell a bunch of Twinkerbells. They’re headed over here. "

    show yoichi_camp at p7_1d
    show yoichi normal1 at p7_1d
    show hiro_camp at p7_2d
    show hiro normal1 at p7_2d
    show natsumi_camp at p7_3d
    show natsumi normal1 at p7_3d
    show keitaro_camp at p7_4d
    show keitaro normal1 at p7_4d
    with move

    show hunter_camp_cap at p7_5d
    show hunter talking2 at p7_5d
    show archer_casual at p7_6d
    show archer normal1 at p7_6d
    show heather_casual at p7_7d
    show heather normal1 at p7_7d
    with dissolve

    voice audio.hunter_v_soo1c
    hu "And this is our cabin, where we usually sleep. "

    show heather surprised1 at p7_7d
    voice audio.heather_v_surprised1a
    he "Oh my~ Looks like it's occupied! Sorry for the intrusion, boys."

    show hunter smile1 at p7_5d
    voice audio.hunter_v_disagree1
    hu "No, it’s alright, these guys are my friends. "

    show archer surprised1 at p7_6d
    voice audio.archer_v_question1c2
    ar "What? All of them? "

    hide hunter_camp_cap
    hide hunter smile1
    show hunter2_camp_cap at p7_5d
    show hunter2 talking2 at p7_5d
    voice audio.hunter_v_agree5d
    hu "Y-Yes…?"

    show hiro talking2 at p7_2d
    voice audio.hiro_v_greeting1
    hi "Hi! You guys must be Hunter’s parents~ "

    show hiro laugh1 at p7_2d
    voice audio.hiro_v_laugh2
    hi "I’m Hiro. And this little runt over here is Yoichi! We’re both close friends with Hunter, actually."

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p7_1d
    show yoichi2 angry1 at p7_1d
    voice audio.yoichi_v_hey1
    yi "H-Hey, don’t stand so close! Haven’t you ever heard of personal space?!"

    show heather talking2 at p7_7d
    voice audio.heather_v_surprised1b
    he "My, aren’t you two an active pair?"

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at p7_5d
    show hunter excited1 at p7_5d
    voice audio.hunter_v_mom7
    hu "Mom, Dad. Hiro is the guy I told you about. He’s the one who taught me a few things about cooking in his second week of camp!"

    show heather talking3 at p7_7d
    voice audio.heather_v_gratitude1e
    he "Oh, goodness~ Thank you so much for teaching our son how to cook!"
    he "I still remember the days when he was too afraid to even turn on the stove in the kitchen!"

    show archer laugh1 at p7_6d
    voice audio.archer_v_laugh1a
    ar "Haha! Hunter never has been the type of guy to try new things."

    show hiro talking1 at p7_2d
    voice audio.hiro_v_surprised1a
    hi "Oh, he isn’t like that with us! He’s actually been excited to learn all sorts of new stuff here in camp! "

    show archer talking2 at p7_6d
    voice audio.archer_v_conjunction2a
    ar "I see my boy here has learned to be a little braver too!"

    hide yoichi2_camp
    hide yoichi2 angry1
    show yoichi_camp at p7_1d
    show yoichi confident3 at p7_1d
    voice audio.yoichi_v_hah1
    yi "Ha! You folks should’ve seen him snatch a win for us in that rock-climbing race at the sportsfest!"

    show archer surprised5 at p7_6d
    voice audio.archer_v_question1d3
    ar "Rock-climbing?! Sportsfest?! Now that’s a whole different kind of brave!"

    show heather talking2 at p7_7d
    voice audio.heather_v_surprised1a
    he "Oh my, what a surprise! I can’t believe you tried something as daring and strenuous as that, dear!"

    show hunter smile1 at p7_5d
    voice audio.hunter_v_conjunction4c
    hu "W-Well, it wasn’t really that scary since everyone was cheering for me…"

    show yoichi playful1 at p7_1d
    voice audio.yoichi_v_hah2
    yi "Ha! Go tell ‘em, Twinkerbell!"

    show heather confused1 at p7_7d
    voice audio.heather_v_thinking1a
    he "T-Twinkerbell…?"

    show yoichi talking2 at p7_1d
    voice audio.yoichi_v_agree9a1
    yi "I’m telling y’all, we would’ve been laughing stocks if he didn’t win that race back then!"

    show archer talking2 at p7_6d
    voice audio.archer_v_conjunction1b
    ar "Our Hunter here always has been a little frail. Knowing he would join something like a sportsfest – and help win it for you – is just the biggest shock to us."

    show natsumi talking1 at p7_3d
    voice audio.natsumi_v_agree3a
    n "Yes, indeed! It’s safe to say Hunter has learned so much from his stay here at Camp Buddy~ "

    show natsumi surprised1 at p7_3d
    voice audio.natsumi_v_apology2a
    n "And ah! I apologize for uncourteous behavior. "

    show natsumi grin1 at p7_3d
    voice audio.natsumi_v_reportingforduty2
    n "My name is Natsumi Hamasaki, I am the leader of this cabin! "
    n "I’m a friend of Hunter’s as well! It’s a pleasure to finally meet you both!"

    show heather amazed1 at p7_7d
    voice audio.heather_v_surprised1a
    he "Oh, goodness! Would you look at all those badges?"

    show archer talking3 at p7_6d
    voice audio.archer_v_amazed1a
    ar "You seem like quite the hardworking camper here with all of those achievements, Natsumi."
    ar "I’m sure a scout like you has been a real role model for our son here. "

    show natsumi compassion2 at p7_3d
    voice audio.natsumi_v_aww1
    n "Aww, you’re too kind. "

    show natsumi talking2 at p7_3d
    voice audio.natsumi_v_but4
    n "But Hunter here earned some badges of his own as well! "

    show archer talking2 at p7_6d
    voice audio.archer_v_doubt1b
    ar "Oh, really? What kind of badges, Hunter?"

    show hunter talking2 at p7_5d
    voice audio.hunter_v_conjunction4b1
    hu "Well, I earned the ‘Bookworm Badge’ and ‘Well-Behaved Badge’ at the earlier part of the term."

    show heather laugh2 at p7_7d
    voice audio.heather_v_laugh1a
    he "Haha! Now, that sounds more like our boy."

    show hiro surprised1 at p7_2d
    voice audio.hiro_v_hunter5
    hi "But hey, Hunter! You got the ‘Nursing Badge’ one time you took care of Keitaro when he was sick!"

    show yoichi confident2 at p7_1d
    voice audio.yoichi_v_agree9a1
    yi "And that ‘Rock-Climbing Badge' back at the sportsfest too."

    show archer laugh2 at p7_6d
    voice audio.archer_v_laugh1a
    ar "I guess our son isn’t as shy or quiet as we thought!"

    show heather excited1 at p7_7d
    voice audio.heather_v_hunter2
    he "You keep surprising us by the minute, sweetie!"

    show archer talking1 at p7_6d
    voice audio.archer_v_thinking1a
    ar "Is there anything else we haven’t heard?~"

    $ shuffle_menu()
    $ working = False
    menu:
        ar "Is there anything else we haven’t heard?~{fast}"
        "Hunter earned a 'Photography Badge.'":
            $ working = True
            $ score_hunter -= 1
            show keitaro talking2 at p7_4d
            voice audio.keitaro_v_well1
            k "Hunter was able to get his Photography Badge too, Mr. and Mrs. Springfield!"

            show heather amazed1 at p7_7d
            voice audio.heather_v_surprised1a
            he "Oh, I didn’t know you were a photographer too, sweetie! "

            show hunter talking2 at p7_5d
            voice audio.hunter_v_conjunction2a
            hu "Actually, Mom, I think what Keitaro meant to say was that I earned my Art Badge."

            show keitaro_sweat1 at p7_4d
            voice audio.keitaro_v_agree2
            k "...R-Right!"
        "I'm his boyfriend now.":
            $ working = True
            $ score_hunter -= 1
            show keitaro thinking2 at p7_4d
            k "{i}(Well, I could tell them that Hunter and I are a couple now--){/i}"
            k "{i}(Ugh, no. It's not the time. Why would I even think of saying that?!){/i}"

            hide hunter_camp_cap
            hide hunter talking2
            show hunter2_camp_cap at p7_5d
            show hunter2 smile1 at p7_5d
            voice audio.hunter_v_doubt2
            hu "U-Umm... well, Mom and Dad. I don't know if you've heard, but I did manage to get an Art Badge too!"
        "Hunter, tell them your favorite badge!":
            $ working = True
            $ score_hunter += 1
            show keitaro talking2 at p7_4d
            voice audio.keitaro_v_hunter1
            k "Oh, Hunter! Why don’t you tell them your most favorite badge you got?"

            show hunter surprised1 at p7_5d
            voice audio.hunter_v_surprised1
            hu "Oh! Right! My 'Art Badge’!"
            hu "I forgot to tell you guys! I’ve been working hard on improving my drawing skills here in camp!"

            show hunter talking1 at p7_5d
            voice audio.hunter_v_conjunction4b1
            hu "My scoutmasters and my friends actually tell me I’ve been getting better at it each day!"
        "Hunter earned an 'Art Badge!'":
            $ working = True
            $ score_hunter += 2
            show keitaro talking1 at p7_4d
            show heather surprised3 at p7_7d
            voice audio.keitaro_v_conjunction2a
            k "Actually, Hunter here earned his 'Art Badge' too!"
            k "He's been working really hard on improving his drawing skill here in camp. "

            show keitaro smile2 at p7_4d
            voice audio.keitaro_v_laugh4
            k "And we’ve gotta say he's made so much progress! "

    show archer surprised1 at p7_6d
    voice audio.archer_v_surprised1a
    ar "Oh?"

    show keitaro talking1 at p7_4d
    voice audio.keitaro_v_conjunction2b
    k "Hunter here is an incredible artist! He’s done so much for the camp lately with just his work too! "

    show natsumi talking1 at p7_3d
    voice audio.natsumi_v_agree3a
    n "Keitaro’s right, Mr. and Mrs. Springfield. Hunter here is one of the most promising scouts the camp has ever had."

    show yoichi talking2 at p7_1d
    voice audio.yoichi_v_agree9a1
    yi "Yeah, Twinkerbell’s good with artsy stuff. He’ll probably do alright if he just keeps doing what he’s doing."

    show hiro talking1 at p7_2d
    voice audio.hiro_v_hey2
    hi "Hey, Hunter! I just remembered, you still owe us a group drawing! "

    hide hunter2_camp_cap
    hide hunter2 smile1
    show hunter_camp_cap at p7_5d
    show hunter surprised2 at p7_5d
    voice audio.hunter_v_surprised2
    hu "O-Oh, yeah. I almost forgot! Once I get the chance, I’ll get to sketching it! "

    show archer surprised3 at p7_6d
    show heather surprised3 at p7_7d
    ar "..."

    show heather talking1 at p7_7d
    voice audio.heather_v_thinking2a
    he "W-Well, Hunter has been quite interested in art ever since he was young."

    show archer compassion1 at p7_6d
    voice audio.archer_v_agreed2b
    ar "I do suppose it’s a good, little hobby of his~ "

    show heather talking3 at p7_7d
    voice audio.heather_v_hunter1g
    he "Anyway, we’re so surprised that you made so many friends, Hunter!"

    show archer laugh1 at p7_6d
    voice audio.archer_v_laugh1a
    ar "And here I thought you’d have a hard time making even one! You just keep surprising me and your mom, Hunter! "
    ar "Seeing you so able to talk and interact with everyone makes me so proud! "

    show archer amazed1 at p7_6d
    voice audio.archer_v_proud1a
    ar "And that’s not to mention all the new skills you’ve learned as well!"

    show heather laugh1 at p7_7d
    voice audio.heather_v_laugh1a
    he "Now we know we don’t have to worry about your future! "

    show archer compassion2 at p7_6d
    show hunter shy2 at p7_5d
    voice audio.archer_v_son1
    ar "I can’t see anyone else more fitting to be the heir of our business now than my own son! "
    ar "Sending you here really was a great idea in the end!"

    hide hunter_camp_cap
    hide hunter shy2
    show hunter2_camp_cap at p7_5d
    show hunter2 thinking1 at p7_5d
    voice audio.hunter_v_agree4c
    hu "Ah… R-Right…"

    show heather talking2 at p7_7d
    voice audio.heather_v_rush1c
    he "Alright, then! Shall we continue the tour, dear?"

    show hunter2 talking2 at p7_5d
    voice audio.hunter_v_thinking1
    hu "B-But that’s about all there is to see…"

    show archer talking2 at p7_6d
    voice audio.archer_v_surprised1a
    ar "Oh, we’re done? Perfect timing, then~ It was getting pretty late."

    show heather compassion1 at p7_7d
    voice audio.heather_v_thinking2b
    he "You think we should go ahead, honey?"

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at p7_5d
    show hunter talking1 at p7_5d
    voice audio.hunter_v_surprised1
    hu "O-Oh…! Will you guys at least stay for dinner? I kind of wanted to talk to you about something too!"

    show heather compassion2 at p7_7d
    voice audio.heather_v_hunter2
    he "Aww, our son really misses us so much!"

    show archer talking3 at p7_6d
    voice audio.archer_v_conjunction2c
    ar "Well, it has been a while. I guess staying a little longer for dinner isn’t such a bad idea."
    ar "I am curious about what the food here is like too!"

    show heather talking1 at p7_7d
    voice audio.heather_v_agree1a
    he "Alright, Hunter! You heard your father! We’re having dinner here!"

    show archer talking2 at p7_6d
    voice audio.archer_v_agree1a
    ar "That’s right, dear! Now, if you boys will excuse us…"

    show heather relief3 at p7_7d
    voice audio.heather_v_hunter1a
    he "Could you lead us to the dining area again, Hunter?"

    show hunter smile1 at p7_5d
    voice audio.hunter_v_mom7
    hu "Ah! This way, Mom, Dad!"

    hide archer_casual
    hide archer talking3
    hide heather_casual
    hide heather relief3
    hide hunter_camp_cap
    hide hunter smile1
    with dissolve

    show yoichi_camp at p4_1
    show yoichi normal1 at p4_1
    show hiro_camp at p4_2
    show hiro normal2 at p4_2
    show natsumi_camp at p4_3
    show natsumi normal2 at p4_3
    show keitaro_camp at p4_4
    show keitaro normal2 at p4_4
    with move

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p4_1
    show yoichi2 angry3 at p4_1
    voice audio.yoichi_v_conjunction1e
    yi "Well, that was… lame. "

    show natsumi confused2 at p4_3
    voice audio.natsumi_v_confused3a
    n "Huh? What do you mean, Yoichi? "
    n "I honestly thought Hunter’s parents were really impressed by how much Hunter has learned!"

    hide hiro_camp
    hide hiro normal2
    show hiro2_camp at p4_2
    show hiro2 talking2 at p4_2
    voice audio.hiro_v_agree1
    hi "I think so too. But maybe we went a little overboard with the compliments, hehe. "

    show natsumi thinking1 at p4_3
    voice audio.natsumi_v_thinking3a
    n "I have to admit, though. Hunter has done a lot to earn them the past few weeks."

    show keitaro thinking2 at p4_4
    voice audio.keitaro_v_unsure2
    k "Maybe Hunter’s parents just aren’t used to it. But I think, deep down, they’re just happy that Hunter's made some new friends."

    show yoichi2 annoyed1 at p4_1
    voice audio.yoichi_v_rush4c
    yi "Oh, come on. You just wanted to suck up to his parents so that you could score some brownie points with your boyfriend!"

    show keitaro surprised1 at p4_4
    voice audio.keitaro_v_yoichi1
    k "Y-Yoichi! W-What are you talking about?!"

    show natsumi laugh1 at p4_3
    voice audio.natsumi_v_laugh1
    n "Haha, speaking of… Keitaro, aren’t you joining them for dinner?"

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at p4_2
    show hiro talking1 at p4_2
    voice audio.hiro_v_agree4c
    hi "Yeah, you were really quiet around them a while ago! I think now's your chance to get to know them better!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p4_4
    show keitaro2 thinking1 at p4_4
    voice audio.keitaro_v_thinking2
    k "What about you guys?"

    show natsumi talking1 at p4_3
    voice audio.natsumi_v_dontworry1
    n "Don’t worry we can join in later~ I still have a few tasks left to do."

    show hiro talking2 at p4_2
    voice audio.hiro_v_compassion2
    hi "Yeah, you can go ahead. I haven’t really rested since this morning either."

    show yoichi2 angry2 at p4_1
    voice audio.yoichi_v_apology2
    yi "Just go and spend time with your boyfriend, dummy."

    show keitaro2 sigh2 at p4_4
    voice audio.keitaro_v_sigh5
    k "*sigh* You guys are really pushing this, aren't you?"

    show hiro laugh1 at p4_2
    voice audio.hiro_v_laugh2
    hi "Hehe~! We pretty much know everything about you two, anyway."

    show yoichi2 annoyed1 at p4_1
    voice audio.yoichi_v_annoyed2
    yi "Psh. They’re not even trying to hide anything at this point."

    show natsumi laugh1 at p4_3
    voice audio.natsumi_v_yeah1
    n "Yeah, Keitaro! We really just want you to take this chance to be there for Hunter while his parents are still with him in camp. "

    hide keitaro2_camp
    hide keitaro2 sigh2
    show keitaro_camp at p4_4
    show keitaro talking1 at p4_4
    voice audio.keitaro_v_agree5a
    k "Well… alright, guys!"

    show keitaro talking2 at p4_4
    voice audio.keitaro_v_goodbye1
    k "I’ll be back soon!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop

    show keitaro2_camp at center
    show keitaro2 worry1 at center
    voice audio.keitaro_v_relief4
    k "Man, those guys keep teasing me about Hunter… "

    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh5
    k "I guess they all already know how I feel…"

    show keitaro2_camp at left2
    show keitaro2 sigh2 at left2
    with move

    show hunter_camp_cap at right2
    show hunter confused1 at right2
    with dissolve

    voice audio.hunter_v_keitaro2
    hu "How you feel about what, Keitaro? "

    hide keitaro2_camp
    hide keitaro2 sigh2
    show keitaro_camp at left2
    show keitaro panic2 at left2
    voice audio.keitaro_v_panic3
    k "G-Gahh!! H-Hunter! You shocked me…!"

    show hunter talking1 at right2
    voice audio.hunter_v_surprised2
    hu "Oh, wow. It's been a while since I caught you off guard like that."

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway…! I thought you were having dinner with your parents?"

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Ah, they’re eating at the mess hall right now…"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "Why are you out here then? I was just about to go there too."

    hide hunter_camp_cap
    hide hunter talking2
    show hunter2_camp_cap at right2
    show hunter2 thinking1 at right2
    voice audio.hunter_v_conjunction2a
    hu "O-Oh… I was actually thinking of a way to tell them about art school…"
    hu "I haven’t told them yet, and I really just don’t know how to bring it up…"

    show keitaro talking1 at left2
    voice audio.keitaro_v_compassion10
    k "It’s alright. A topic like that needs some timing, after all. "

    hide hunter2_camp_cap
    hide hunter2 thinking1
    show hunter_camp_cap at right2
    show hunter shy3 at right2
    voice audio.hunter_v_i1
    hu "I actually came out here to ask for your help… I get so tongue-tied whenever I even think about mentioning it to them… "

    show hunter shy3 at right2
    voice audio.hunter_v_keitaro5a
    hu "How do you think I should start convincing them to agree, Keitaro? "

    $ shuffle_menu()
    $ working = False
    menu:
        hu "How do you think I should start convincing them to agree, Keitaro? {fast} "
        "Just tell them straight up.":
            $ working = True
            $ score_hunter -= 1
            show keitaro talking2 at left2
            voice audio.keitaro_v_hunter1b
            k "Just tell them straight up about your plans of going to art school, Hunter! No need to think so much!"

            show hunter talking1 at right2
            voice audio.hunter_v_surprised1
            hu "O-Oh… I was just thinking that, maybe I should bring some of my works to show them how much I’ve improved here in camp…"
            hu "I want to show them just how serious I am with my art."

            show keitaro confused1 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm… That does sound like it would help a lot to convince them!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_rush1
            k "Alright! Let’s go get your works and show them together!"
        "You need to speak from your heart.":
            $ working = True
            show keitaro compassion1 at left2
            voice audio.keitaro_v_hunter3a
            k "Hunter, I think you just need to speak from your heart."
            k "They're your parents, and they're really enjoying what they've seen from you so far. You should believe in what you have to say to them too."

            show hunter talking1 at right2
            voice audio.hunter_v_surprised1
            hu "O-Oh… I was just thinking that, maybe I should bring some of my works to show them how much I’ve improved here in camp…"
            hu "I want to show them just how serious I am with my art."

            show keitaro confused1 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm… That does sound like it would help a lot to convince them!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_rush1
            k "Alright! Let’s go get your works and show them together!"
        "Show them the poster you made.":
            $ working = True
            $ score_hunter += 1
            show keitaro talking1 at left2
            voice audio.keitaro_v_idea1
            k "How about showing them the campaign poster you made? "
            k "That’ll help convince your parents for sure! "

            show hunter smile1 at right2
            voice audio.hunter_v_agree4c
            hu "O-Oh yeah… I remember you telling me to do that before! "
            hu "Maybe I should show them all the other works I’ve done here in camp too! "

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh2
            k "That’s much better! Once they see just how much you’ve worked on your art here in camp, they’ll see just how serious you really are!"

            show hunter smile1 at right2
            voice audio.hunter_v_agree4b
            hu "Y-Yeah! I think we still have some spare copies of the posters in the scoutmaster’s office! I’ll go get my sketchbooks as well!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_rush1
            k "I’ll help you. Let’s show them together!"
        "Show them all your works so far.":
            $ working = True
            $ score_hunter += 2
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh! Didn’t I once say something about showing them all the works you’ve done so far?"
            k "I’m sure that’ll really help convince your parents once you tell them about art school! "

            show keitaro grin1 at left2
            voice audio.keitaro_v_well1
            k "Not only will they see how much you’ve worked here at camp, they’ll also see just how serious you are with art!"

            show hunter amazed1 at right2
            voice audio.hunter_v_compliment2b2
            hu "T-That’s a great idea, Keitaro! I could show them the posters, brochures, my sketchbook and even your journal!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree2
            k "You definitely should! In fact, let me help you gather them. We’ll show them all to your parents together!"

    show hunter smile1 at right2
    voice audio.hunter_v_agree3b1
    hu "Alright, Keitaro!"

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
    play music time_to_get_some_rest loop

    show heather_casual at center
    show heather talking2 at center
    show archer_casual at right
    show archer normal1 at right
    show hunter2_camp_cap at left
    show hunter2 normal1 at left
    voice audio.heather_v_surprised1a
    he "Oh, there you are, dear~ The food here is delicious! "

    show archer laugh1 at right
    voice audio.archer_v_laugh1a
    ar "Haha! The camp chef must be world-class!"

    show hunter2 compassion2 at left
    voice audio.hunter_v_disagree2
    hu "A-Ah, no, Mom and Dad. The food here is actually just prepared by one of our scoutmasters and my friend, Hiro."

    show archer laugh2 at right
    voice audio.archer_v_laugh1c
    ar "Haha! I forgot which of your friends that is! You’ve just made so many of them I’ve actually lost count!"

    show heather talking3 at center
    voice audio.heather_v_hunter1a
    he "Won’t you come join us, sweetie?"

    show hunter2 worry2 at left
    voice audio.hunter_v_thinking4
    hu "A-Ah… about that… I kinda wanted to show you guys something before I do…"

    show heather confused1 at center
    voice audio.heather_v_thinking2c
    he "Hmm? What is it, dear?"

    hide hunter2_camp_cap
    hide hunter2 worry2
    show hunter_camp_cap at left
    show hunter sigh1 at left
    hu "*inhales deeply*"

    show hunter talking2 at left
    voice audio.hunter_v_keitaro2
    hu "Y-You can come in now, Keitaro…"

    show hunter_camp_cap at p4_2
    show hunter normal1 at p4_2
    show heather_casual at p4_3
    show heather talking3 at p4_3
    show archer_casual at p4_4
    show archer normal1 at p4_4
    with move

    show keitaro_camp at p4_1
    show keitaro normal1 at p4_1
    with dissolve

    voice audio.heather_v_surprised1b
    he "O-Oh, it’s your friend. What's all that he’s carrying, though?"

    hide hunter_camp_cap
    hide hunter normal1
    show hunter2_camp_cap at p4_2
    show hunter2 talking2 at p4_2
    voice audio.hunter_v_conjunction4d1
    hu "W-Well…"
    hu "As you guys might know, I’ve been keeping myself really busy with my art here in camp. I’ve been practicing so much and doing a lot of projects of my own!"

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at p4_2
    show hunter smile1 at p4_2
    voice audio.hunter_v_conjunction2b
    hu "My friends already mentioned this a while ago but… I wanted to show you guys one of them right here…"
    hu "H-Here’s the first one!"

    show cg_fade at truecenter
    show fx_hunter3b at fx_pos with dissolve

    voice audio.hunter_vsu10_line1
    hu "Here’s a sketch of Keitaro I drew in my free time! I-It’s a little crumpled, but it was my best attempt yet at drawing from a real-life face!"

    voice audio.hunter_vsu10_line2
    hu "B-But I know how you guys prefer scenery more… So, maybe I should show the landscape sketch of the fields I made for our Nature Day activity…!"

    voice audio.hunter_vsu10_line3
    hu "O-Or even better! I actually watched a meteor shower while I was here in camp! You guys wouldn’t believe it…! "

    hide fx_hunter3b
    show fx_hunter6b at fx_pos with dissolve

    voice audio.hunter_vsu10_line4
    hu "H-Here! I was able to draw it with just the pencils I took with me to camp!"

    voice audio.keitaro_vsu10_line1
    k "O-Oh, Hunter! You should show them the scribbles we made in the journal too!"

    voice audio.hunter_vsu10_line5
    hu "Oh, right! I’ve been helping Keitaro decorate his journal as well! Come take a look!"

    hide cg_fade
    hide fx_hunter6b
    with dissolve

    show archer thinking1 at p4_4
    show heather thinking2 at p4_3
    he "..."
    ar "..."

    show archer talking1 at p4_4
    voice audio.archer_vsu10_line1
    ar "J-Just hold on a minute there... okay?"

    show archer confused2 at p4_4
    voice audio.archer_vsu10_line2
    ar "Why are you showing all this to us, son?"

    show archer talking1 at p4_4
    voice audio.archer_vsu10_line3
    ar "We already know it's nice that you have a hobby like this, but... it seems like you’re trying to convince us of something."

    hide hunter_camp_cap
    hide hunter smile1
    show hunter2_camp_cap at p4_2
    show hunter2 thinking1 at p4_2
    voice audio.hunter_vsu10_line6
    hu "Ah… w-well… about that…"

    show hunter2 talking2 at p4_2
    voice audio.hunter_vsu10_line7
    hu "I… I wanted to ask for your approval on s-something…"

    show heather talking1 at p4_3
    voice audio.heather_vsu10_line1
    he "What is it, dear?"

    show hunter2 talking3 at p4_2
    voice audio.hunter_vsu10_line8
    hu "W-Well, I feel like… I’d be really successful… if I could turn my hobby into a profession."

    show archer confused2 at p4_4
    voice audio.archer_vsu10_line4
    ar "Your hobby into a… profession? What do you mean?"

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at p4_2
    show hunter talking1 at p4_2
    voice audio.hunter_vsu10_line9
    hu "I really like drawing… In fact, it’s a passion I really want to pursue!"

    hide hunter_camp_cap
    hide hunter talking1
    show hunter2_camp_cap at p4_2
    show hunter2 talking2 at p4_2
    voice audio.hunter_vsu10_line10
    hu "Mom… Dad…"

    show hunter2 talking3 at p4_2
    voice audio.hunter_vsu10_line11
    hu "I… "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide hunter2_camp_cap
    hide hunter2 talking3
    show hunter_camp_cap at p4_2
    show hunter talking1 at p4_2
    show archer sad1 at p4_4
    show heather sad1 at p4_3
    voice audio.hunter_vsu10_line12
    hu "…I want to enroll in an art school!"

    show hunter smile1 at p4_2
    voice audio.hunter_vsu10_line13
    hu "I-I’ve been polishing and improving my art skills ever since I got here!"

    voice audio.hunter_vsu10_line14
    hu "I’m sure I can really thrive in it too! My friends and my scoutmaster told me so…! "

    show hunter thinking2 at p4_2
    voice audio.hunter_vsu10_line15
    hu "I-I know you guys must think it's risky to decide on art school for now, and that you guys will have to invest in my education there for a while…"

    show hunter talking2 at p4_2
    voice audio.hunter_vsu10_line16
    hu "B-But I know I've got a great start! Our camp president even vouched for me to be accepted in a prestigious art school he has connections with…!"

    show hunter smile1 at p4_2
    voice audio.hunter_vsu10_line17
    hu "And if I work hard enough, I may even get a scholarship, which means you guys may not have to worry about the expense either!"

    show hunter talking1 at p4_2
    voice audio.hunter_vsu10_line18
    hu "I’ve already gotten my head start here in camp. All I need now is-"

    play music spring_bunny_slow loop
    show archer sad2 at p4_4
    show keitaro awkward1 at p4_1
    voice audio.archer_vsu10_line5
    ar "Hunter... Haven’t we discussed this before?"

    show heather worry1 at p4_3
    voice audio.heather_vsu10_line2
    he "Your father's right, dear... How are you so sure that this is the right path to take?"

    show archer talking4 at p4_4
    voice audio.archer_vsu10_line6
    ar "That's right. We've still got our family business, after all. If you pursue an art career, what's going to happen to that?"

    show keitaro sad1 at p4_1
    show hunter worry1 at p4_2
    voice audio.hunter_vsu10_line19
    hu "A-Ah… "

    show hunter sad2 at p4_2
    voice audio.hunter_vsu10_line20
    hu "W-Well, I was just hoping that after you saw how much I wanted this, you guys would consider it at least."

    show hunter talking3 at p4_2
    voice audio.hunter_vsu10_line21
    hu "I know that if I work hard enough and always do my best… I'd make you guys proud. "

    show hunter talking1 at p4_2
    voice audio.hunter_vsu10_line22
    hu "I realize that you guys are worried about my future, but my friends and scoutmasters all believe I can really make it big out there…!"

    show heather thinking1 at p4_3
    he "..."

    show archer thinking1 at p4_4
    ar "..."

    show archer talking1 at p4_4
    voice audio.archer_vsu10_line7
    ar "You said it was a scoutmaster who offered you a part in this art school, right son?"

    hide hunter_camp_cap
    hide hunter talking1
    show hunter2_camp_cap at p4_2
    show hunter2 talking2 at p4_2
    voice audio.hunter_vsu10_line23
    hu "Y-Yes, his daughter went to an art school as well. It’s why he was so interested and found connections of his own! "

    show archer confused2 at p4_4
    voice audio.archer_vsu10_line8
    ar "And how did things turn out for his daughter?"

    show hunter2 thinking1 at p4_2
    voice audio.hunter_vsu10_line24
    hu "W-Well… she’s kind of our scoutmaster too. The one who welcomed you into the camp, Ms. Yuri."

    show archer talking6 at p4_4
    voice audio.archer_vsu10_line9
    ar "I see…"

    hide hunter2_camp_cap
    hide hunter2 thinking1
    show hunter_camp_cap at p4_2
    show hunter talking1 at p4_2
    voice audio.hunter_vsu10_line25
    hu "Y-You don’t have to answer right away, Dad! I know this is something different than what you guys planned for me…"

    show hunter talking2 at p4_2
    voice audio.hunter_vsu10_line26
    hu "I just want you guys to consider it… That’s all…"

    show heather compassion4 at p4_3
    voice audio.heather_vsu10_line3
    he "A-Ah, of course, my dear! We’ll definitely think about it!"

    show archer talking2 at p4_4
    voice audio.archer_vsu10_line10
    ar "Y-Yeah… Absolutely! "

    show archer talking1 at p4_4
    voice audio.archer_vsu10_line11
    ar "A-Anyway, Hunter! I believe we’ve finished with our food here; it might be best if your mother and I head out now."

    show archer talking3 at p4_4
    voice audio.archer_vsu10_line12
    ar "It's quite the long drive, and we still have some work to finish first thing tomorrow."

    show archer talking6 at p4_4
    voice audio.archer_vsu10_line13
    ar "Right, honey?"

    show heather talking3 at p4_3
    voice audio.heather_vsu10_line4
    he "A-Ah, that’s right! "

    show heather talking4 at p4_3
    voice audio.heather_vsu10_line5
    he "Thank you for showing us around today, Hunter!"

    show hunter shy2 at p4_2
    voice audio.hunter_vsu10_line27
    hu "U-Umm... S-Sure... "

    show heather compassion2 at p4_3
    voice audio.heather_vsu10_line6
    he "We appreciated everything, dear. Really. And we’re glad you’ve made some very… persuasive friends…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Judging from how Hunter’s parents reacted, it was still so unclear whether or not they were going to let Hunter enroll in his art school…{/i}"
    k "{i}Even though they saw how much Hunter wanted to pursue his hobby… I did feel a lot of doubt from them in the end.{/i}"
    k "{i}I finally understood why Hunter needed to ask me for help to convince his parents of his dreams.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_entrance_night with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    play bgsound night loop

    show archer_casual at left
    show archer normal1 at left
    show heather_casual at center
    show heather normal1 at center
    show hunter_camp_cap at right
    show hunter shy2 at right
    voice audio.hunter_v_thinking1
    hu "Are you guys sure you don't want to stick around a bit longer?"

    show heather surprised1 at center
    voice audio.heather_v_surprised1a
    he "Oh no, dear! Your father and I still have quite a lot of unfinished business to take care of, as usual!"

    show heather compassion2 at center
    voice audio.heather_v_compassion1a
    he "But don’t worry. We’ll see you again very soon."

    hide hunter_camp_cap
    hide hunter thinking2
    show hunter2_camp_cap at right
    show hunter2 talking1 at right
    voice audio.hunter_v_agree3d1
    hu "R-Right... Take care on your way home…"

    show archer talking3 at left
    voice audio.archer_v_son1
    ar "Of course, son…"

    show heather talking2 at center
    voice audio.heather_v_hunter1a
    he "Stay safe here, dear."

    hide archer_casual
    hide archer talking3
    hide heather_casual
    hide heather talking2
    with dissolve

    show hunter2_camp_cap at center
    show hunter2 thinking1 at center
    with move

    hu "..."

    play sound cardriveaway

    $ renpy.pause (2.0, hard=True)

    show hunter2_camp_cap at left2
    show hunter2 thinking1 at left2
    with move

    show keitaro_camp at right2
    show keitaro confused3 at right2
    with dissolve

    voice audio.keitaro_v_hunter4
    k "S-So…? How did it go? Did they tell you anything before they left?"

    show hunter2 sad6 at left2
    voice audio.hunter_v_disagree4
    hu "N-No… I really tried to bring it back up, but it seemed like they really wanted to avoid the topic…"

    hide keitaro_camp
    hide keitaro confused3
    show keitaro2_camp at right2
    show keitaro2 awkward2 at right2
    voice audio.keitaro_v_well2
    k "W-Well, maybe they just need some time to think about it."
    k "It is really big news to them after all."

    hide hunter2_camp_cap
    hide hunter2 sad6
    show hunter_camp_cap at left2
    show hunter sad2 at left2
    voice audio.hunter_v_agree4e
    hu "Yeah… You’re probably right, Keitaro…"

    show hunter sigh3 at left2
    hu "..."

    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking5a
    k "H-How about we rest for tonight, Hunter?"
    k "If it helps, I’m sure it was nice for your parents to be able to see you again at least. "

    show hunter sigh2 at left2
    voice audio.hunter_v_sigh4
    hu "*sigh*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}In the end, we weren't sure whether or not Hunter’s parents had made a decision even after showing them all of his work here in camp...{/i}"
    k "{i}After saying goodbye to his parents, Hunter and I decided to head to bed. Once we were both rested, we knew we could talk about everything in the morning...{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day32_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
