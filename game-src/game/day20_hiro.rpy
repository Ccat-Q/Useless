label day20_hiro:
    $ day = timeline_day20
    $ day_num = "Day 20"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop

    show hiro2_sleep at center
    show hiro2 tired1 at center
    voice audio.hiro_v_yawn1d
    hi "*yawn* Oh man… I seriously needed that rest."

    show hiro2 tired2 at center
    voice audio.hiro_v_thinking3a
    hi "All that work yesterday really wore me out!"
    hi "Poor Keitaro must be even more drained than I am, though. I haven’t heard from him since last night… I hope nothing bad happened…"

    show hiro2 annoyed1 at center
    voice audio.hiro_v_nah2
    hi "Nah… I’ll bet they’re going to expel that stupid Taiga now that Keitaro’s been proven innocent!"

    show hiro2 relief4 at center
    voice audio.hiro_v_relief4
    hi "Fwah! I’m just happy everything’s going to be back to normal from now on! Me and Keitaro can go back to enjoying the rest of the summer!"
    hi "And speaking of which, I wonder what we’ll be doing today...?"

    hide hiro2_sleep
    hide hiro2 relief4
    show hiro_sleep at center
    show hiro playful2 at center
    voice audio.hiro_v_scheming1
    hi "Hehe, I should go give Keitaro a morning surprise~ "

    play sound clotheschanging
    hide hiro_sleep
    hide hiro playful2
    show hiro2_sleep at center
    show hiro2 surprised2 at center
    voice audio.hiro_v_keitaro4
    hi "Keitaro— Huh? He’s not here!"
    hi "He already woke up? That’s weird."

    mys_k "I think I’m done cleaning over here, Natsumi!"

    hide hiro2_sleep
    hide hiro2 surprised2
    show hiro_sleep at center
    show hiro surprised1 at center
    voice audio.hiro_v_surprised1a
    hi "Oh? That’s Keitaro’s voice! He’s outside cleaning with Natsumi…?"

    show hiro pout1 at center
    voice audio.hiro_v_thinking3a
    hi "Hnnn… He should’ve woken me up if he wanted to do chores together."
    hi "I better go catch up with him!"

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

    show keitaro_camp at left2
    show keitaro sigh1 at left2
    show natsumi_camp at right2
    show natsumi normal1 at right2
    voice audio.keitaro_v_relief2
    k "Whew! All this cleaning is really tiring, Natsumi!"
    k "I'm always impressed that you do this on your own every day! You're such a hard worker."

    show natsumi compassion2 at right2
    voice audio.natsumi_v_aww1
    n "Aww~ That’s sweet, Keitaro!"
    n "I never really get that much credit for most of the things I do here."

    show natsumi talking2 at right2
    voice audio.natsumi_v_but3
    n "But I really don’t mind doing chores if it means I can see the camp nice and clean!"
    n "On top of that, it’s a really great morning exercise!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh6
    k "Haha! I guess you’re right, Natsumi."

    hide keitaro_camp
    hide keitaro laugh1
    show keitaro2_camp at left2
    show keitaro2 talking1 at left2
    voice audio.keitaro_v_thinking4a
    k "I don't think I'm used to the morning work yet... I’m all sweaty and out of breath! "

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at right2
    show natsumi2 talking3 at right2
    voice audio.natsumi_v_thinking1
    n "It's probably because it's summer! It gets hot and humid so quickly around here."
    n "Here, have some water! It will help you cool down."

    hide keitaro2_camp
    hide keitaro2 talking1
    show keitaro_camp at left2
    show keitaro smile1 at left2
    voice audio.keitaro_v_gratitude1
    k "Thanks, Natsumi! "
    n "Thank you too for helping me out here, Keitaro! I think we cut the time it would normally take me to do this in half!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_sure2
    k "Of course! Feel free to ask me anytime you need help, Natsumi!"

    show keitaro_camp at center
    show keitaro talking1 at center
    show natsumi2_camp at right
    show natsumi2 talking3 at right
    with move

    show hiro_camp at left
    show hiro talking2 at left
    with dissolve

    voice audio.hiro_v_greeting1
    hi "Hey guys! What are you two doing out here?"

    show keitaro surprised1 at center
    voice audio.keitaro_v_hiro2
    k "Oh! Good morning, Hiro!"

    show hiro laugh1 at left
    voice audio.hiro_v_laugh1
    hi "This is a rare sight, Keitaro. You’re usually the last one to wake up."

    show keitaro talking2 at center
    voice audio.keitaro_v_agree2
    k "Oh yeah..! Well, Natsumi actually woke me up to help him clean outside before the activities begin today."
    k "I was able to get some extra rest yesterday, so I didn’t mind getting up a little earlier to help him out!"

    hide hiro_camp
    hide hiro laugh1
    show hiro2_camp at left
    show hiro2 confused1 at left
    voice audio.hiro_v_thinking1
    hi "Ehh… Why didn’t you wake me up to come with you?"
    hi "You know I would’ve been happy to help you too…"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_well1
    k "Well, you were still sleeping… And I didn’t think you had a good chance to rest the day before, so I decided to just let you snooze."

    show hiro2 normal2 at left
    voice audio.hiro_v_agree3g
    hi "Oh… I see…"

    show hiro2 talking1 at left
    voice audio.hiro_v_conjunction2
    hi "A-Anyway! What else did you guys do while I was sleeping?"

    show keitaro2 talking3 at center
    voice audio.keitaro_v_well1
    k "Ah, well… We had a little chat about what happened at the scoutmaster’s office last night."

    show hiro2 awkward3 at left
    voice audio.hiro_v_aww1e1
    hi "Aww! I wanted to know what happened too!"
    hi "I've been worried sick since last night thinking about what Sir Goro said to you..."

    show keitaro2 normal2 at center
    voice audio.keitaro_v_well2
    k "W-Well, like I said, you were still asleep…"

    hide natsumi2_camp
    hide natsumi2 talking3
    show natsumi_camp at right
    show natsumi panic1 at right
    voice audio.natsumi_v_panic1
    n "A-Ah..! I was just worried about what happened to Keitaro last night, so I asked him first thing in the morning."

    hide hiro2_camp
    hide hiro2 awkward3
    show hiro_camp at left
    show hiro annoyed3 at left
    voice audio.hiro_v_hey2
    hi "H-Hey...! I was really worried too! I wanted to ask you about it but you weren’t in the cabin when I woke up…"

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at center
    show keitaro talking1 at center
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Hiro! The good news is that our expulsion has been lifted!"

    show hiro talking2 at left
    voice audio.hiro_v_surprised1a
    hi "Oh, that’s great! All our hard work really paid off!"
    hi "What about Taiga, though? I’m guessing he’ll be the one expelled now, right?"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_well1
    k "Well… about that… Scoutmaster Yoshi and I asked Sir Goro to let him stay in the camp…"

    show hiro angry1 at left
    voice audio.hiro_v_panic1
    hi "What?! Why would you do that?! After all he’s put you and me through?!"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "What?! Why would you do that?! After all he’s put you and me through?!{fast}"
        "I appreciate all your effort, but...":
            $ working = True
            show keitaro2 compassion1 at center
            voice audio.keitaro_v_thinking1
            k "I appreciate all the effort you’ve put into this, Hiro…"
            k "…And I know you might think this is unfair, especially after all he’s done to us, but…"
        "It's for the best.":
            $ working = True
            $ score_hiro += 1
            show keitaro2 talking2 at center
            voice audio.keitaro_v_thinking1
            k "Letting Taiga stay here in Camp Buddy is for the best, Hiro."
        "Please don't be like that.":
            $ working = True
            $ score_hiro -= 1
            show keitaro2 sad1 at center
            voice audio.keitaro_v_hiro4
            k "Please don’t be like that, Hiro."
        "He deserves another chance...":
            $ working = True
            $ score_hiro += 2
            show keitaro2 talking2 at center
            voice audio.keitaro_v_thinking1
            k "I know you might think this is unfair, especially after all he’s done to us…"

            show keitaro2 compassion1 at center
            voice audio.keitaro_v_but2
            k "But I believe Taiga deserves another chance. The same way the scoutmasters listened to all of us about the whole situation."

    show keitaro2 talking3 at center
    voice audio.keitaro_v_unsure1
    k "We have to try and forgive him. Who knows? Maybe one day we’ll be able to understand why he did this in the first place."
    k "If we let him get kicked out, he’ll never learn from his mistakes…"

    show keitaro2 compassion2 at center
    voice audio.keitaro_v_thinking5a
    k "I still haven’t given up on genuinely becoming friends with him."

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at left
    show hiro2 sigh3 at left
    voice audio.hiro_v_sigh1
    hi "*sigh* I knew you’d say something like this… And you know I can’t do anything about it either. You’ve always known the right thing to do."

    show natsumi talking2 at right
    voice audio.natsumi_v_agree3a
    n "That’s right, Hiro! We just have to trust Keitaro! He knows what’s best for everyone, after all."

    show hiro2 annoyed2 at left
    voice audio.hiro_v_hmph1
    hi "I… I already know that…"

    hide keitaro2_camp
    hide keitaro2 compassion2
    show keitaro_camp at center
    show keitaro talking1 at center
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway! How about we have some breakfast first? We have to get some energy for today’s activities! "

    show hiro2 talking1 at left
    voice audio.hiro_v_surprised1a
    hi "Oh. You guys are already finished cleaning here?"

    voice audio.keitaro_v_agree1
    k "Yeah, we just finished right before you came by."

    show hiro2 surprised2 at left
    voice audio.hiro_v_agree3g
    hi "O-Oh… I see. "

    show keitaro talking2 at center
    voice audio.keitaro_v_rush2
    k "Let’s go, I’m starving!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound messhall loop

    show hiro2_camp at left
    show hiro2 serious2 at left
    show keitaro_camp at center
    show keitaro normal1 at center
    show natsumi_camp at right
    show natsumi normal2 at right
    hi "..."

    show keitaro confused1 at center
    voice audio.keitaro_v_hiro9
    k "H-Hiro? Aren’t you hungry? You haven’t touched your food yet."

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at right
    show natsumi2 serious1 at right
    voice audio.natsumi_v_compassion4
    n "Hiro, are you alright? I’ve never seen you lose your appetite like this."

    show hiro2 awkward1 at left
    voice audio.hiro_v_apology1
    hi "O-Oh..! S-Sorry, I guess I was just thinking about something."

    hide keitaro_camp
    hide keitaro confused1
    show keitaro2_camp at center
    show keitaro2 talking2 at center
    voice audio.keitaro_v_thinking5a
    k "What are you thinking ab—"

    show hiro2_camp at p5_1
    show hiro2 awkward1 at p5_1
    show keitaro2_camp at p5_2
    show keitaro2 talking2 at p5_2
    show natsumi2_camp at p5_3
    show natsumi2 serious1 at p5_3
    with move

    show yoichi_camp at p5_4
    show yoichi angry1 at p5_4
    show hunter_camp at p5_5
    show hunter normal2 at p5_5
    voice audio.yoichi_v_surprised2a
    yi "ARGH! I’m gonna have that stupid whistle burned into my brain!!" with vpunch

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p5_2
    show keitaro talking1 at p5_2
    voice audio.keitaro_v_greeting1
    k "Good morning, you two!"
    k "W-What’s wrong, Yoichi?"

    show hunter smile1 at p5_5
    voice audio.hunter_v_thinking1
    hu "Yoichi is just upset that Scoutmaster Yoshi kept whistling in our cabin to wake us up…"

    show yoichi angry4 at p5_4
    voice audio.yoichi_v_angry4
    yi "I think I’m better off sleeping in the woods or something! It’s much more peaceful there!"

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at p5_5
    show hunter2 talking2 at p5_5
    voice audio.hunter_v_conjunction4d1
    hu "When we woke up, we realized that the three of you weren’t there. So we just assumed you all went to breakfast."

    hide natsumi2_camp
    hide natsumi2 serious1
    show natsumi_camp at p5_3
    show natsumi talking2 at p5_3
    voice audio.natsumi_v_conjunction2
    n "Actually, I was trying to take Keitaro’s mind off of all the drama, since I know he’s probably still been thinking about it. "
    n "So, I asked him to join me in cleaning this morning!"

    show yoichi annoyed1 at p5_4
    voice audio.yoichi_v_agree1
    yi "Yeah, right. Ease his mind by making him do physical labor."

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_agree3a
    n "Exactly! It’s just like doing early morning exercise! Breathing fresh morning air helps relax both the body and mind!"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p5_4
    show yoichi2 sigh1 at p5_4
    voice audio.yoichi_v_sigh1
    yi "*sigh* Even after all this time, you still can’t tell when I’m being sarcastic."

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p5_2
    show keitaro2 compassion3 at p5_2
    voice audio.keitaro_v_aah2
    k "Ahh… So that’s why you asked me to help you in the first place, Natsumi. That’s really thoughtful of you. "

    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_aww1
    n "Aww, you’re welcome, Keitaro! I’m sorry I made you move around so much so early in the morning, though."

    show keitaro2 thinking3 at p5_2
    voice audio.keitaro_v_thinking4a
    k "I have to admit, I’ve been thinking so much about what’s been happening the past few days. Knowing things will be back to normal again has really helped clear my mind."

    voice audio.hunter_v_surprised1
    hu "Oh, Keitaro that reminds me - Scoutmaster Yoshi told us what happened last night when he woke us up."
    hu "He also wanted to give you back your camera! We left it on your bed, so it's ready whenever you want it for the activities!"

    voice audio.keitaro_v_isee2
    k "Ahh, thank you, guys… "
    k "I really didn’t think they would give me my camera back until the end of the term…"

    show hiro2 compassion1 at p5_1
    voice audio.hiro_v_well2
    hi "Well, at least it’s back now… That camera is really special to you, Keitaro."

    show yoichi2 grin1 at p5_4
    voice audio.yoichi_v_annoyed1
    yi "For once, those scoutmasters did something right, huh?"
    yi "But damn, Frogboy. Just what in the world were you and Sheriff Brokeback thinking when you decided to let Taiga stay here?"

    show hunter2 talking2 at p5_5
    voice audio.hunter_v_compassion1b
    hu "We all know why Keitaro did that, Yoichi. We just have to trust that this is all for everyone’s sake."

    hide keitaro2_camp
    hide keitaro2 thinking3
    show keitaro_camp at p5_2
    show keitaro grin1 at p5_2
    voice audio.keitaro_v_dontworry1
    k "I think he’s on the right track this time around… We may not be friends yet, but I really hope he’s learned that this camp isn’t so bad after all."

    show natsumi laugh1 at p5_3
    voice audio.natsumi_v_laugh1
    n "Haha! You really have a way with words, Keitaro!"
    n "Maybe we didn’t even need to spend all that time clearing your name. You could have just gotten out of it with your smooth talking!"

    show yoichi2 talking2 at p5_4
    voice audio.yoichi_v_annoyed5b1
    yi "It was a real pain in the ass getting that picture, you know!"

    show keitaro worry1 at p5_2
    voice audio.keitaro_v_amazed4
    k "I still can’t believe you guys went through all that trouble just to help me out…"

    show natsumi smile2 at p5_3
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, Keitaro! In the end, it was all worth it anyways! Because you get to stay with us here in Camp Buddy!"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_gratitude3c
    k "T-Thank you, Natsumi! And everyone too! I’m so happy to have friends like you!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_response2
    n "No problem, Keitaro! "

    show hiro2 serious2 at p5_1
    hi "..."

    show yoichi2 annoyed3 at p5_4
    voice audio.yoichi_v_confused1
    yi "What’s the deal with Torch-head over there?"

    show hiro2 confused1 at p5_1

    hi "W-What?"

    show yoichi2 annoyed1 at p5_4
    voice audio.yoichi_v_thinking2
    yi "You're being awfully quiet today. I'm not used to it."

    show hiro2 confused1 at p5_1
    voice audio.hiro_v_thinking2a
    hi "A-Ah..."

    show keitaro worry1 at p5_2
    voice audio.keitaro_v_hiro11
    k "Aww… Is your tummy aching again?"

    show hiro2 sad4 at p5_1
    voice audio.hiro_v_well2
    hi "Yeah, I guess…"

    show hunter2 worry2 at p5_5
    voice audio.hunter_v_thinking1
    hu "It’s unlike you not to be excited about food, Hiro."

    show hiro2 awkward2 at p5_1
    voice audio.hiro_v_disagree2
    hi "It’s nothing. I’m just not in the mood today… "

    show yoichi2 annoyed1 at p5_4
    voice audio.yoichi_v_worry1a
    yi "What’s wrong with you, Torch-head? Did you wake up on the wrong side of the bed or something?"
    yi "Don’t tell me that you’re back on that jealous streak again."

    hide hiro2_camp
    hide hiro2 awkward2
    show hiro_camp at p5_1
    show hiro angry1 at p5_1
    voice audio.hiro_v_hey3
    hi "I told you it’s nothing, Wolfboy! Would you mind your own business?!"

    show yoichi2 angry3 at p5_4
    voice audio.yoichi_v_sigh3
    yi "Geez. Someone’s grumpy."

    hide natsumi_camp
    hide natsumi smile2
    show natsumi2_camp at p5_3
    show natsumi2 thinking2 at p5_3
    voice audio.natsumi_v_thinking1
    n "Maybe I should’ve asked Hiro to join me and Keitaro. I can get pretty moody when I don’t get my regular exercise in the morning too."
    n "I usually go jog during the morning and then clean the campgrounds after that."

    show keitaro amazed1 at p5_2
    voice audio.keitaro_v_laugh4
    k "No wonder you’re so fit, Natsumi!"

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p5_3
    show natsumi confident1 at p5_3
    voice audio.natsumi_v_idea1
    n "If you want, you can tag along with me every morning, Keitaro! We could also do some swimming too! It’s a great workout for your whole body!"

    show keitaro excited2 at p5_2
    voice audio.keitaro_v_compliment1c
    k "That’s a great idea! What do you think, Hiro? Wanna do some exercise in the morning from now on?"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p5_1
    show hiro2 annoyed4 at p5_1
    voice audio.hiro_v_nah2
    hi "Count me out! I prefer having my normal routine! "

    hide keitaro_camp
    hide keitaro excited2
    show keitaro2_camp at p5_2
    show keitaro2 sad2 at p5_2
    voice audio.keitaro_v_oh1
    k "Oh… "
    k "I’d still love to try it, Natsumi. "

    show hiro2 normal2 at p5_1
    voice audio.hiro_v_question4
    hi "I thought you didn't like waking up early? Especially to exercise..."

    show keitaro2 thinking2 at p5_2
    voice audio.keitaro_v_thinking3
    k "I-If someone wakes me up on a regular basis I’m sure my body clock will adjust!"
    k "And besides, Natsumi is pretty good at waking people up."

    show hiro2 sad3 at p5_1
    voice audio.hiro_v_hmph1
    hi "..."

    hide natsumi_camp
    hide natsumi confident1
    show natsumi2_camp at p5_3
    show natsumi2 talking2 at p5_3
    voice audio.natsumi_v_thinking3a
    n "By the way, we should really finish our breakfast! We can’t afford to be late for this day’s activity! "

    show keitaro2 talking3 at p5_2
    voice audio.keitaro_v_conjunction2a
    k "I-I was actually just waiting for Hiro to finish so both of us can gear up at the same time."

    hide hunter2_camp
    hide hunter2 worry2
    show hunter_camp at p5_5
    show hunter talking1 at p5_5
    voice audio.hunter_v_surprised2
    hu "Oh, Keitaro, you have something on your face."

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_3
    show natsumi smile1 at p5_3
    voice audio.natsumi_v_confident1
    n "I have a napkin here, let me get that for you!"

    show natsumi_camp at left3
    show natsumi smile1 at left3
    with move

    show keitaro2 compassion3 at p5_2
    show hiro2 sad1 at p5_1
    voice audio.keitaro_v_aah2
    k "A-Ah! Thank you, Natsumi! I must’ve been eating so fast."

    show hiro2 sad3 at p5_1
    hi "..."

    show hiro2 sad2
    voice audio.hiro_v_sigh3c
    hi "I'm sorry, I lost my appetite."
    hi "I’ll see you guys later."

    hide hiro2_camp
    hide hiro2 sad2
    with dissolve

    show keitaro2_camp at p4_1
    show keitaro2 worry1 at p4_1
    show natsumi_camp at p4_2
    show natsumi surprised1 at p4_2
    show yoichi2_camp at p4_3
    show yoichi2 annoyed4 at p4_3
    show hunter_camp at p4_4
    show hunter surprised1 at p4_4
    with move

    k "...!"

    voice audio.yoichi_v_natsumi4
    yi "Way to go, Mr. Perfect."

    show natsumi panic1 at p4_2
    voice audio.natsumi_v_question3a
    n "W-Wha…? What did I do?"

    hide hunter_camp
    hide hunter surprised1
    show hunter2_camp at p4_4
    show hunter2 thinking2 at p4_4
    voice audio.hunter_v_thinking1
    hu "I don’t know if you noticed, Keitaro, but Hiro has been kinda down this morning…"
    hu "Maybe he’s having a really bad tummy ache?"

    show natsumi worry1 at p4_2
    voice audio.natsumi_v_panic1
    n "A-Ah… Poor Hiro, I didn’t know he was in that much pain…"

    show yoichi2 annoyed4 at p4_3
    voice audio.yoichi_v_rush4a
    yi "Seriously? You guys can’t be that dense."

    hide natsumi_camp
    hide natsumi worry1
    show natsumi2_camp at p4_2
    show natsumi2 confused3 at p4_2
    voice audio.natsumi_v_confused2b
    n "W-What do you mean, Yoichi?"

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at p4_3
    show yoichi talking3 at p4_3
    voice audio.yoichi_v_sigh2
    yi "Like Torch-head said, it’s none of my business. So don’t ask me!"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p4_1
    show keitaro confused1 at p4_1
    voice audio.keitaro_v_unsure1
    k "I’ll go check up on him! Just to be sure…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon_slow loop
    play bgsound birds loop

    show hiro2_camp at center
    show hiro2 sigh3 at center
    voice audio.hiro_v_sigh3b
    hi "*sigh*"
    hi "This is really annoying…"

    show hiro2 sad5 at center
    voice audio.hiro_v_aww1b
    hi "I'm so frustrated…"
    hi "I did everything I could… But nothing seems to ever work…"

    show hiro2 sad4 at center
    voice audio.hiro_v_keitaro11
    hi "Keitaro… What do I have to do to make you look at me…?"

    hide hiro2_camp
    hide hiro2 sad4
    show hiro_camp at center
    show hiro annoyed3 at center
    voice audio.hiro_v_ugh1
    hi "Why is it so easy for you to fawn over Natsumi like that?!"

    show hiro sad3 at center
    hi "I can be cool like him too... I'd do it for you, Keitaro..."

    hide hiro_camp
    hide hiro sad3
    show hiro2_camp at center
    show hiro2 sad3 at center
    voice audio.hiro_v_sad2
    hi "I thought things were going well between us ever since I told him that I like him..."

    show hiro2 sigh2 at center
    hi "I even did my best to clear his name with everyone..."

    hide hiro2_camp
    hide hiro2 sigh2
    show hiro_camp at center
    show hiro sad5 at center
    hi "It's... not fair..."

    show hiro angry4 at center
    voice audio.hiro_v_angry2
    hi "*throws pillow*"

    show hiro_camp at right2
    show hiro angry4 at right2
    with move

    show aiden2_camp at left2
    show aiden2 surprised2 at left2
    with dissolve

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    voice audio.aiden_v_compassion4c
    a "Whoa there, my little chef! What was that all about?!"

    hide hiro_camp
    hide hiro angry4
    show hiro2_camp at right2
    show hiro2 panic2 at right2
    voice audio.hiro_v_panic3
    hi "B-Bro-Aiden..! What are you doing here?!"

    show aiden2 talking2 at left2
    voice audio.aiden_v_conjunction2a
    a "Oh, I was just cleaning the toilets and fixing that leak in your cabin’s bathroom!"
    a "Speaking of which, what’s going on here?"

    show hiro2 sigh1 at right2
    voice audio.hiro_v_sigh1
    hi "I-It’s nothing…"

    show aiden2 confused1 at left2
    voice audio.aiden_v_doubt1
    a "Your face and that pillow that you’ve murdered say otherwise."

    show aiden2 worry1 at left2
    voice audio.aiden_v_worry1b
    a "I’ve never seen you this angry before! Come on, you can tell big bro what’s going on!"

    show hiro2 awkward1 at right2
    voice audio.hiro_v_thinking2b
    hi "A-Ah… Well…"

    show aiden2 thinking2 at left2
    voice audio.aiden_v_thinking1
    a "Let me guess… This is about Keitaro?"

    show hiro2 sigh1 at right2
    voice audio.hiro_v_agree4d
    hi "Yeah…"

    hide aiden2_camp
    hide aiden2 thinking2
    show aiden_camp at left2
    show aiden thinking1 at left2
    voice audio.aiden_v_worry3b
    a "Having a lover’s quarrel or something?"

    show hiro2 sad2 at right2
    voice audio.hiro_v_disagree2
    hi "I wish. But no… After everything that’s happened to us… I don’t even think Keitaro sees me the same way I see him…"

    show hiro2 sad3 at right2
    voice audio.hiro_v_sigh1
    hi "I do everything right to make Keitaro happy, and yet he still keeps looking at others…!"
    hi "I always tag along with him. I let him sleep when he’s tired. I do all the things he asks from me…"

    hide hiro2_camp
    hide hiro2 sad3
    show hiro_camp at right2
    show hiro sad5 at right2
    voice audio.hiro_v_thinking3a
    hi "I even made sure that everyone helped and did everything they could to clear his name!"
    hi "I’m even the one who led the questioning yesterday! But I haven’t heard him thank me at all!"

    show hiro sad6 at right2
    voice audio.hiro_v_sigh1
    hi "All he does is praise Natsumi!"

    show aiden angry5 at left2
    voice audio.aiden_v_wait1
    a "Hey, hey, hey. Isn’t Natsumi your friend too? You should know that he’s not trying to compete with you for Keitaro’s attention!"

    show hiro annoyed1 at right2
    voice audio.hiro_v_angry3
    hi "I’m really getting the feeling he’s trying to take Keitaro away from me again!"

    show aiden surprised5 at left2
    voice audio.aiden_v_angry1
    a "Whoa, lil’ bro. Chill. No one’s taking Keitaro away from you, you know that. Maybe you’re just overthinking this?"

    show hiro worry1 at right2
    voice audio.hiro_v_aww1b
    hi "I just don’t get why Keitaro treats everyone the same way he treats me…!"
    hi "I don’t feel like I’m really that special to him… No matter how hard I try, he just won’t see me as anything other than his best friend."

    hide hiro_camp
    hide hiro worry1
    show hiro2_camp at right2
    show hiro2 sigh3 at right2
    voice audio.hiro_v_sigh3a
    hi "And now, it’s like everyone is his best friend too! What does that make me then?"
    hi "It’s like no matter what I do, none of it matters…"

    hide aiden_camp
    hide aiden surprised5
    show aiden2_camp at left2
    show aiden2 worry2 at left2
    voice audio.aiden_v_sigh3
    a "Sheesh, Hiro. That sounds rough…"
    a "Have you tried telling him how you really feel, though? How much you like him?"

    show aiden2 talking4 at left2
    voice audio.aiden_v_conjunction2b
    a "Keitaro may not know your true feelings. If he doesn’t, then how can he be able to tell the difference between you as a lover and you as his best friend?"

    show hiro2 talking4 at right2
    voice audio.hiro_v_conjunction2a
    hi "Well… I’m trying! And any normal person by now would know that I have feelings for him!"
    hi "I thought he understood how I felt after we spent that night in the pit…"

    show hiro2 sigh2 at right2
    voice audio.hiro_v_sigh3a
    hi "I even told him I liked him, and I even…. well, kissed him!"

    show aiden2 surprised2 at left2
    voice audio.aiden_v_surprised2b
    a "Oh! Oh! What did he say after you said that?"

    show hiro2 confused1 at right2
    voice audio.hiro_v_thinking1
    hi "He… Umm…"
    hi "Now that I think of it… He really didn’t give me any answer…"

    show aiden2 sad5 at left2
    voice audio.aiden_v_worry3a
    a "Oh no… Oh nonononono… "

    show hiro2 shy2 at right2
    voice audio.hiro_v_question3
    hi "Does that mean… that Keitaro doesn’t like me back…?"

    show aiden2 angry3 at left2
    voice audio.aiden_v_disagree2
    a "Don’t just jump to conclusions! Getting no for an answer and getting no answer at all are two totally different things!"

    show hiro2 sad4 at right2
    voice audio.hiro_v_but1c
    hi "B-But… why? Why didn’t he say it to me then…?"

    show aiden2 thinking1 at left2
    voice audio.aiden_v_unsure1
    a "T-There’s a perfectly good explanation for that, you see! How do I put this…? Uhh-"

    show hiro2 sad2 at right2
    voice audio.hiro_v_sigh1
    hi "See? Even you can’t explain what’s going on in his head!"

    show aiden2_camp at p4_3
    show aiden2 thinking1 at p4_3
    show hiro2_camp at p4_4
    show hiro2 sad2 at p4_4
    with move

    show natsumi_camp at p4_1
    show natsumi normal2 at p4_1
    show keitaro_camp at p4_2
    show keitaro talking1 at p4_2
    with dissolve

    voice audio.keitaro_v_oh3
    k "Oh! Sir Aiden! Hello!"

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_greeting2
    n "Hello, Sir Aiden! What are you doing in our cabin?"

    show aiden2 talking1 at p4_3
    voice audio.aiden_v_surprised2b
    a "Oh! I just finished doing some plumbing work!"

    show hiro2 angry6 at p4_4
    voice audio.hiro_v_hmph2
    hi "Hmph, so you two are still together? Of course you’d be."

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p4_2
    show keitaro2 confused3 at p4_2
    voice audio.keitaro_v_hiro7
    k "Hiro?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_1
    show natsumi2 thinking2 at p4_1
    voice audio.natsumi_v_thinking2a
    n "Umm…"

    show aiden2 shy5 at p4_3
    voice audio.aiden_v_surprised2a
    a "Oh, would you look at the time! I need to go do some electrical work before today’s activity starts!"

    voice audio.aiden_v_goodbye1
    a "Seeyouguyslaterbye!"

    hide aiden2_camp
    hide aiden2 shy5
    with moveoutleft

    show natsumi2_camp at left
    show natsumi2 thinking3 at left
    show keitaro2_camp at center
    show keitaro2 confused3 at center
    show hiro2_camp at right
    show hiro2 angry6 at right
    with move

    voice audio.natsumi_v_thinking3a
    n "Hmm? Sir Aiden seems to be in quite a hurry."

    show keitaro2 thinking3 at center
    voice audio.keitaro_v_hiro11
    k "H-Hiro...? Your eyes are a bit teary. Does your tummy still hurt?"
    k "O-Or is there something else wrong?"

    hide hiro2_camp
    hide hiro2 angry6
    show hiro_camp at right
    show hiro annoyed1 at right
    voice audio.hiro_v_hmph1
    hi "Nothing's wrong."

    hide keitaro2_camp
    hide keitaro2 thinking3
    show keitaro_camp at center
    show keitaro sad4 at center
    voice audio.keitaro_v_well2
    k "Well, you just kind of got up and left the mess hall all of a sudden…"
    k "Natsumi and I were worried – we brought you some carrot juice and chicken soup since I figured you may not have liked the food in the cafeteria…"

    hide hiro_camp
    hide hiro annoyed1
    show hiro2_camp at right
    show hiro2 annoyed1 at right
    voice audio.hiro_v_disagree2
    hi "No. My tummy is just fine. And you know I hate carrots too."

    hide natsumi2_camp
    hide natsumi2 thinking3
    show natsumi_camp at left
    show natsumi shy2 at left
    voice audio.natsumi_v_surprised1
    n "Oh! The carrots were my idea, Hiro! I’m sorry! "
    n "H-How about I get you something else instead? I heard sipping a spoonful of apple cider vinegar helps with digestion!"

    show hiro2 angry5 at right
    voice audio.hiro_v_rush4
    hi "Weren’t you listening?! I said my tummy doesn’t hurt! "

    show natsumi sad2 at left
    voice audio.natsumi_v_compassion7b
    n "Come on, you don’t have to hide it from us! You must really be hurting right now, Hiro. "
    n "I’ll get you some medicine and a hot compress just in case! I’ll be right back!"

    hide natsumi_camp
    hide natsumi sad2
    with dissolve

    show keitaro_camp at left2
    show keitaro sad4 at left2
    show hiro2_camp at right2
    show hiro2 sigh3 at right2
    with move

    voice audio.hiro_vsh6_line1
    hi "*sigh*"

    show keitaro talking1 at left2
    voice audio.keitaro_vsh6_line1
    k "Don’t worry, Hiro! The medicine Natsumi is getting really is the best! He gave it to me the night after the welcome party and—"

    hide hiro2_camp
    hide hiro2 sigh3
    show hiro_camp at right2
    show hiro angry5 at right2
    voice audio.hiro_vsh6_line2
    hi "Natsumi AGAIN?! Do you ever think about anyone else?!"

    hide keitaro_camp
    hide keitaro sad4
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_vsh6_line2
    k "H-Hiro…? "

    show hiro angry1 at right2
    voice audio.hiro_vsh6_line3
    hi "I don’t want anything that jerk is trying to give me!"

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at left2
    show keitaro angry1 at left2
    voice audio.keitaro_vsh6_line3
    k "J-Jerk? Don’t say that about Natsumi…! He’s our friend!"

    show hiro annoyed4 at right2
    voice audio.hiro_vsh6_line4
    hi "Hmph! Are you sure he’s not more than that to you?! You two are awfully close!"

    show hiro talking3 at right2
    voice audio.hiro_vsh6_line5
    hi "Maybe you two should really be a couple since you two have so much in common!"

    show hiro angry1 at right2
    voice audio.hiro_vsh6_line6
    hi "I thought we talked about this… But I guess you weren’t paying attention!"

    hide keitaro_camp
    hide keitaro angry1
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_vsh6_line4
    k "I-I don’t understand, Hiro… What did I do wrong?"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at right2
    show hiro2 annoyed1 at right2
    hi "..."

    show keitaro2 worry1 at left2
    voice audio.keitaro_vsh6_line5
    k "Hiro…? Come on, talk to me…"
    hi "…"

    show keitaro2 angry1 at left2
    voice audio.keitaro_vsh6_line6
    k "Hiro! We can’t work out a problem if you won’t talk to me!"

    show hiro2 talking4 at right2
    hi "..."

    $ shuffle_menu()
    $ working = False
    menu:
        hi "...{fast}"
        "Stop acting like a child!":
            $ working = True
            $ score_hiro -= 2
            hide keitaro2_camp
            hide keitaro2 angry1
            show keitaro_camp at left2
            show keitaro angry1 at left2
            voice audio.keitaro_vsh6_line7a
            k "Would you stop acting like a child, and talk to me?!"
        "Are you even listening to me?":
            $ working = True
            show keitaro2 worry2 at left2
            voice audio.keitaro_vsh6_line7b
            k "Are you even listening to me?"
        "How can I help you if you're being like this?":
            $ working = True
            $ score_hiro += 1
            show keitaro2 worry1 at left2
            voice audio.keitaro_vsh6_line7c1
            k "How can I help you if you’re being like this?"

            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at left2
            show keitaro angry1 at left2
            voice audio.keitaro_vsh6_line7c2
            k "You should at least tell me what I did wrong so that I can help you..!"
        "Just tell me so I can help you!":
            $ working = True
            $ score_hiro += 1
            hide keitaro2_camp
            hide keitaro2 angry1
            show keitaro_camp at left2
            show keitaro angry1 at left2
            voice audio.keitaro_vsh6_line7d1
            k "Come on, if you’re going to act like that, you should at least tell me what I did wrong!"

            show keitaro angry4 at left2
            voice audio.keitaro_vsh6_line7d2
            k "I can’t help you if I don’t know!!"

    hide hiro2_camp
    hide hiro2 talking4
    show hiro_camp at right2
    show hiro angry6 at right2
    hi "...!"

    hide keitaro2_camp
    hide keitaro2 worry2
    show keitaro_camp at left2
    show keitaro talking2 at left2
    voice audio.keitaro_vsh6_line8
    k "N-Natsumi and I are really worried about you, you know…"

    show keitaro worry1 at left2
    voice audio.keitaro_vsh6_line9
    k "He’s even going to the trouble of getting you some medicine—"

    show hiro angry5 at right2
    voice audio.hiro_vsh6_line7
    hi "Would you shut the hell up about Natsumi already?! What is wrong with you?! All you’ve done is talk about him since this morning."

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_vsh6_line10
    k "W-What? I wasn’t-"

    show hiro angry1 at right2
    voice audio.hiro_vsh6_line8
    hi "It’s like you two are best friends and you’ve totally replaced me!"

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at left2
    show keitaro surprised1 at left2
    k "...!"

    show hiro angry4 at right2
    voice audio.hiro_vsh6_line9
    hi "You didn’t even bother to thank me for what I did yesterday!"

    show hiro angry5 at right2
    voice audio.hiro_vsh6_line10
    hi "The whole thing was my plan! I was the one who went into the office and actually risked getting expelled!"

    voice audio.hiro_vsh6_line11
    hi "I was the one who was pushing everyone around the camp to talk to people, to figure out what really happened!"

    show hiro panic1 at right2
    voice audio.hiro_vsh6_line12
    hi "I did all of that, and all you can do is praise everyone else!"

    voice audio.hiro_vsh6_line13
    hi "It’s like I don’t even exist to you!"

    show hiro angry5 at right2
    voice audio.hiro_vsh6_line14
    hi "You just think I’m some friend you can call on when you need, and just drop whenever someone better comes along!!"

    show keitaro worry3 at left2
    voice audio.keitaro_vsh6_line11
    k "H-Hiro…!"

    show keitaro_camp at center
    show keitaro worry3 at center
    show hiro_camp at right
    show hiro angry5 at right
    with move

    show natsumi_camp at left
    show natsumi talking2 at left
    with dissolve

    voice audio.natsumi_v_hiro3
    n "H-Hiro, here’s the medicine to—"

    show hiro annoyed3 at right
    voice audio.hiro_v_hmph2
    hi "…Hmph."

    hide hiro_camp
    hide hiro annoyed3
    with dissolve

    show natsumi_camp at left2
    show natsumi talking2 at left2
    show keitaro_camp at right2
    show keitaro worry3 at right2
    with move

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at left2
    show natsumi2 panic2 at left2
    voice audio.natsumi_v_panic1
    n "A-Ah…"
    n "D-Did something happen while I was gone…?"

    hide keitaro_camp
    hide keitaro worry3
    show keitaro2_camp at right2
    show keitaro2 sad4 at right2
    voice audio.keitaro_v_denial4
    k "N-Nothing… Let’s just go prepare for the activity, Natsumi…"

    show natsumi2 sad5 at left2
    voice audio.natsumi_v_agree5a
    n "Umm… Alright, Keitaro."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    show hiro2_pe at p7_1d
    show hiro2 annoyed1 at p7_1d
    show yoichi2_pe at p7_3d
    show yoichi2 normal2 at p7_3d
    show hunter2_pe at p7_4d
    show hunter2 normal2 at p7_4d
    show natsumi2_pe at p7_5d
    show natsumi2 sad1 at p7_5d
    show keitaro2_pe at p7_7d
    show keitaro2 sad3 at p7_7d
    hi "..."
    k "..."
    n "..."

    show hunter2 talking2 at p7_4d
    voice audio.hunter_v_thinking1
    hu "It seems awfully quiet today, Yoichi…"

    show yoichi2 annoyed1 at p7_3d
    voice audio.yoichi_v_annoyed1
    yi "And that’s coming from the guy who barely talks."

    show hunter2 talking3 at p7_4d
    voice audio.hunter_v_err1b
    hu "Keitaro and Hiro are usually excited during activities like this…"
    hu "Just look at them now, they’re standing alone, away from each other…"

    show hunter2 talking2 at p7_4d
    voice audio.hunter_v_confused2
    hu "Did something happen?"

    show yoichi2 annoyed2 at p7_3d
    voice audio.yoichi_v_hah1
    yi "I bet this is still about Torch-head’s tantrum back at the mess hall."
    yi "Oi, Natsumi! You look like you know something! Speak up!"

    show natsumi2 awkward3 at p7_5d
    voice audio.natsumi_v_unsure1
    n "Well… It seems like the two of them are fighting over something."
    n "I’m not really sure over what, but Hiro seemed very angry when I talked to him earlier…"

    show hunter2 thinking2 at p7_4d
    voice audio.hunter_v_confused1
    hu "I thought he was just having a tummy ache...?"

    show natsumi2 sad6 at p7_5d
    voice audio.natsumi_v_annoyed3c
    n "That’s what I thought too… but when I brought him the medicine he just shoved me away…"

    show hunter2 talking2 at p7_4d
    voice audio.hunter_v_conjunction1b3
    hu "…Don’t you think we should at least try to talk to them and find out what’s wrong exactly?"

    show natsumi2 sad2 at p7_5d
    voice audio.natsumi_v_disagree3a
    n "I-I don’t think I should talk to Hiro right now…"

    show hunter2 sad6 at p7_4d
    voice audio.hunter_v_confused1
    hu "Huh? Why? Did something happen between you two as well?"

    show natsumi2 sad5 at p7_5d
    voice audio.natsumi_v_thinking2b
    n "I-I’m not sure… But I think Hiro is angry at me too…"

    show hunter2 worry2 at p7_4d
    voice audio.hunter_v_suspicious2
    hu "Where did all of this come from, anyway?"
    hu "Now that nobody is getting expelled, I thought we were just going to have fun today…"

    hide yoichi2_pe
    hide yoichi2 annoyed2
    show yoichi_pe at p7_3d
    show yoichi angry1 at p7_3d
    voice audio.yoichi_v_annoyed5a2
    yi "Bah! Just let them cool down first! It won’t help if we keep worrying about something that doesn’t have a solution yet!"

    show hunter2 thinking1 at p7_4d

    hu "Hmm… Maybe you’re right…"

    voice audio.yoshinori_v_greeting1
    yo "Attention!"

    hide hiro2_pe
    hide hiro2 annoyed1
    hide yoichi_pe
    hide yoichi angry1
    hide hunter2_pe
    hide hunter2 thinking1
    hide natsumi2_pe
    hide natsumi2 sad5
    hide keitaro2_pe
    hide keitaro2 sad3
    with dissolve

    show yoshinori_camp at left2
    show yoshinori talking2 at left2
    show aiden_camp at right2
    show aiden normal2 at right2
    with dissolve

    play music camping_time loop
    voice audio.yoshinori_v_thinking1
    yo "Good morning, scouts! "
    yo "Since it’s a beautiful day today, we’ve decided this is the best time to have our weekly physical exercise activity with Scoutmaster Aiden as your guide!"
    yo "And you heard that right! Sir Aiden here has been promoted to an official scoutmaster! I expect you all to give him the respect he deserves!"

    show aiden talking1 at right2
    voice audio.aiden_v_atyourservice1
    a "I-It’s my pleasure to finally be a scoutmaster to all of you! Please take care of me!"

    show yoshinori laugh1 at left2
    voice audio.yoshinori_v_laugh3
    yo "Haha, Aiden! I think it’s supposed to be the other way around!"

    show aiden talking2 at right2
    voice audio.aiden_v_hey1
    a "Hey, I’m still new to this so take it easy on me, Yoshi!"

    show yoshinori talking1 at left2
    voice audio.Yoshinori_v_conjunction1a
    yo "As I was saying, I’m expecting everyone here to follow his orders and most importantly, to have fun in this activity!"
    yo "Take it from here, Aiden!"

    show aiden grin1 at right2
    voice audio.aiden_v_gratitude1
    a "Thanks, Yoshi!"

    show aiden talking2 at right2

    a "Alright, campers! Listen up! We’re going to start off with some warm-ups!"

    voice audio.aiden_v_needtodo1
    a "We’ll do some stretching, followed by some sit-ups and push-ups."

    show aiden thinking1 at right2
    voice audio.aiden_v_excited1
    a "Everyone should pick a partner and pair up for this activity!"

    voice audio.aiden_v_rush2
    a "You have five minutes to pick a partner and then we’ll get started!"

    hide yoshinori_camp
    hide yoshinori talking1
    hide aiden_camp
    hide aiden thinking1
    with dissolve

    show hiro2_pe at p7_1d
    show hiro2 normal2 at p7_1d
    show yoichi2_pe at p7_3d
    show yoichi2 normal1 at p7_3d
    show hunter2_pe at p7_4d
    show hunter2 thinking1 at p7_4d
    show natsumi2_pe at p7_5d
    show natsumi2 sad3 at p7_5d
    show keitaro2_pe at p7_7d
    show keitaro2 normal2 at p7_7d
    with dissolve

    voice audio.hunter_v_confused1
    hu "Pairs, huh? Normally Keitaro and Hiro would be together…"
    hu "But today they aren’t even looking at each other…"

    show hunter2 talking2 at p7_4d
    voice audio.hunter_v_suspicious1
    hu "Should we go there and pair up with them?"

    hide yoichi2_pe
    hide yoichi2 normal1
    show yoichi_pe at p7_3d
    show yoichi talking2 at p7_3d
    voice audio.yoichi_v_agree6a
    yi "I’ll go and pair up with Torch-head."
    yi "I’ll go whack some sense into him so he won’t be such a killjoy."

    show yoichi_pe at p7_2d
    show yoichi angry1 at p7_2d
    with move

    voice audio.yoichi_v_hey2
    yi "Hey! Torch-head! Come with me!"

    hide hiro2_pe
    hide hiro2 normal2
    show hiro_pe at p7_1d
    show hiro panic1 at p7_1d
    voice audio.hiro_v_panic4
    hi "W-What? Hey! Let go!"

    hide hiro_pe
    hide hiro panic1
    hide yoichi_pe
    hide yoichi angry1
    with dissolve

    show hunter2_pe at p4_1
    show hunter2 talking2 at p4_1
    show natsumi2_pe at p4_2
    show natsumi2 talking2 at p4_2
    show keitaro2_pe at p4_4
    show keitaro2 normal2 at p4_4
    with move

    voice audio.natsumi_v_hunter1
    n "Hunter, I think you should pair up with Keitaro."

    hide hunter2_pe
    hide hunter2 talking2
    show hunter_pe at p4_1
    show hunter talking1 at p4_1
    voice audio.hunter_v_surprised1
    hu "Oh, you two are much closer, so maybe you can help with whatever happened… I think you two should be partners. "

    show natsumi2 talking4 at p4_2
    voice audio.natsumi_v_disagree3a
    n "Oh no, I can’t do that, especially now…"
    n "Something tells me that it’s because of me that Keitaro and Hiro are fighting in the first place… I don’t want to make things worse…"

    show hunter talking2 at p4_1
    voice audio.hunter_v_conjunction4c2
    hu "Well… I’d gladly take the offer… but I think it would be best if you three would talk this out on your own."

    voice audio.hunter_v_conjunction2c
    hu "Actually, I already promised Felix that I’d pair up with him for whatever activity Scoutmaster Aiden has planned for us!"
    hu "I’ll head over to Felix now. You take care of Keitaro, okay?"

    hide hunter_pe
    hide hunter talking2
    with dissolve

    hide natsumi2_pe
    hide natsumi2 talking4
    show natsumi_pe at p4_2
    show natsumi worry3 at p4_2
    voice audio.natsumi_v_panic1
    n "A-Ah, Hunter...!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music autumn_racoon_slow loop

    show hiro2_pe at left3
    show hiro2 serious2 at left3
    show yoichi_pe at right3
    show yoichi talking1 at right3
    voice audio.yoichi_v_hah1
    yi "You’ll be pairing up with me for today’s exercise, Torch-head!"

    show hiro2 serious2 at left3
    hi "..."

    show yoichi angry1 at right3

    yi "What, not even putting up a fight? When did you become so boring? "

    show yoichi playful3 at right3
    voice audio.yoichi_v_nyeh1a1
    yi "You’re supposed to be like, “Nyeehh, I wanna be with Keitaro, nyehhh~”"

    show hiro2 angry1 at left3
    voice audio.hiro_v_annoyed3
    hi "Shut up, Wolfboy! I’m sure he’s just fine with Natsumi."

    show yoichi annoyed1 at right3
    voice audio.yoichi_v_doubt3a1
    yi "What the hell is wrong with you? It’s so lame to see you so down like this!"

    hide hiro2_pe
    hide hiro2 angry1
    show hiro_pe at left3
    show hiro sigh3 at left3
    voice audio.hiro_v_rush1
    hi "Come on… Let’s just get this activity over with."

    hide yoichi_pe
    hide yoichi annoyed1
    show yoichi2_pe at right3
    show yoichi2 annoyed4 at right3
    voice audio.yoichi_v_annoyed1
    yi "Don’t be such a whiny little brat!"

    show hiro sad5 at left3
    hi "..."

    show yoichi2 talking3 at right3
    voice audio.yoichi_v_thinking2
    yi "I know you told me not to butt in, but we can’t even do this activity with you acting like such a baby!"
    yi "You’re so much lamer when you sulk like this!"

    show hiro annoyed2 at left3
    voice audio.hiro_v_hmph1
    hi "Hmph. Since when do you care how I act?"

    show yoichi2 confident2 at right3
    voice audio.yoichi_v_rush4a
    yi "Come on, it’s so obvious what you’re upset about! Trust me, been there, done that!"

    hide hiro_pe
    hide hiro annoyed2
    show hiro2_pe at left3
    show hiro2 sigh3 at left3
    voice audio.hiro_v_unimpressed1
    hi "Don’t pretend to know how I feel just to make me feel better."

    show yoichi2 sigh1 at right3
    voice audio.yoichi_v_sigh1
    yi "Look, I know you’re head over heels for Frogboy."
    yi "Hell, everyone here at camp knows you’re freaking obsessed with him."

    show yoichi2 annoyed3 at right3
    show hiro2 annoyed3 at left3
    voice audio.yoichi_v_annoyed1
    yi "Everyone except the king of denseness himself, of course."
    yi "I know you’re super jealous because Frogboy kept complimenting Mr. Perfect this morning, but it’s not their fault at all!"

    show yoichi2 talking5 at right3
    show hiro2 sad3 at left3
    voice audio.yoichi_v_apology3
    yi "You’re being unfair to both of them when they’re trying so hard to be nice to you!"
    yi "You just dumped the fact that Frogboy was willing to be expelled for the sake of everyone here in the camp."

    show yoichi2 talking3 at right3
    voice audio.yoichi_v_insult3
    yi "You just chose to skip over all the great things he’s done for you by pretending that he hasn’t done anything for you at all!"
    hi "..."

    show yoichi2 annoyed4 at right3
    show hiro2 sad1 at left3
    voice audio.yoichi_v_sarcastic1
    yi "Sure, Frogboy's so dense he didn’t notice you feeling jealous. But you know he doesn’t mean it!"
    yi "You should know better! You call yourself his best friend, but you always forget that he’s just a really friendly person to begin with."

    show yoichi2 angry4 at right3
    voice audio.yoichi_v_insult1
    yi "You’re so stupid if you think you actually own Frogboy!"

    hide hiro2_pe
    hide hiro2 sigh3
    show hiro_pe at left3
    show hiro tired1 at left3

    hi "Come on Wolfboy, let's just get this activity over with..."
    hi "I didn't ask for a lecture..."

    hide yoichi2_pe
    hide yoichi2 angry4
    show yoichi_pe at right3
    show yoichi laugh3 at right3
    voice audio.yoichi_v_hah2
    yi "Hah! You're the one who's not keeping up! You can't even do a single sit-up! You really are pathetic!"
    yi "Let me show you how it’s done!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music fireside loop

    show natsumi_pe at left2
    show natsumi talking2 at left2
    show keitaro_pe at right2
    show keitaro normal2 at right2
    voice audio.natsumi_v_surprised4c
    n "Ah, Keitaro! Do you mind if we partner up for this activity?"

    voice audio.keitaro_v_oh4
    k "Oh, Natsumi… Sure."

    voice audio.natsumi_v_comeon1
    n "Come here, I’ll help you do your sit-ups!"

    hide keitaro_pe
    hide keitaro normal2
    show keitaro2_pe at right2
    show keitaro2 sad5 at right2
    voice audio.keitaro_v_agree5c
    k "Okay…"

    show natsumi_pe at left3
    show natsumi talking2 at left3
    show keitaro2_pe at right3
    show keitaro2 sad5 at right3
    with move

    hide natsumi_pe
    hide natsumi talking2
    show natsumi2_pe at left3
    show natsumi2 thinking2 at left3
    voice audio.natsumi_v_keitaro2
    n "Umm… Keitaro…?"

    show keitaro2 confused2 at right3
    voice audio.keitaro_v_question1
    k "Yes, Natsumi?"

    show natsumi2 talking2 at left3
    voice audio.natsumi_v_thinking2a
    n "If I can ask, did something bad happen with you and Hiro? You two seem to be giving each other the cold shoulder… "

    show keitaro2 sad2 at right3
    voice audio.keitaro_v_oh4
    k "Oh, I’m sorry I made you worry about that, Natsumi…"
    k "To be honest, I’m not too sure what happened either…"

    show keitaro2 worry2 at right3
    voice audio.keitaro_v_thinking1
    k "Hiro just seems to get angry over the smallest things today…"
    k "I’m not sure how to deal with it…"

    show natsumi2 shy2 at left3
    voice audio.natsumi_v_isee1
    n "I-I see…"
    n "Well… Either way, I... wanted to apologize…"

    show keitaro2 shy1 at right3
    voice audio.keitaro_v_surprised7
    k "E-Eh? What for?"

    show natsumi2 talking3 at left3
    voice audio.natsumi_v_thinking2a
    n "I believe I might be the reason Hiro was acting like that in the first place…"

    show keitaro2 sad2 at right3
    voice audio.keitaro_v_thinking4a
    k "Please don’t think like that, Natsumi..! It’s not your fault to begin with."

    show natsumi2 confused1 at left3
    voice audio.natsumi_v_thinking3a
    n "I don’t mean to be nosy… but what exactly is Hiro angry about?"
    n "I might be able to help if I knew the root of the problem…"

    show keitaro2 thinking3 at right3
    voice audio.keitaro_v_unsure3
    k "He… He’s jealous because he thought that you were taking my attention from him."

    show natsumi2 surprised1 at left3
    voice audio.natsumi_v_worry4b
    n "Oh no… I’m sorry to hear that, Keitaro… I should’ve known my place to begin with…"

    $ shuffle_menu()
    $ working = False
    menu:
        n "Oh no… I’m sorry to hear that, Keitaro… I should’ve known my place to begin with…{fast}"
        "I can't let this happen again and again...":
            $ working = True
            $ score_hiro += 2
            show keitaro2 thinking3 at right3
            voice audio.keitaro_v_thinking1
            k "I understand that he tends to get jealous easily but that’s not an excuse for him to be mean to us like he was earlier."
            k "If I let him have his way again he’ll always be unreasonable just like he was to you, Natsumi."

            hide keitaro2_pe
            hide keitaro2 thinking3
            show keitaro_pe at right3
            show keitaro sad3 at right3
            voice audio.keitaro_v_well2
            k "It’s about time I do something about Hiro’s jealousy. I don’t want anyone to hate Hiro because of it…"
        "I've always known he was like this...":
            $ working = True
            $ score_hiro += 1
            show keitaro2 thinking2 at right3
            voice audio.keitaro_v_thinking4a
            k "I’ve always known Hiro tends to get jealous easily yet I still wasn’t sensitive enough around him."
            k "Though I can’t just let him have his way again or else he’ll always be unreasonable just like he was to you, Natsumi."

            show keitaro2 sigh1 at right3
            voice audio.keitaro_v_sigh4
            k "I don’t want anyone to hate Hiro because of it… so I have to do something about this…"
        "It's not really your fault.":
            $ working = True
            show keitaro2 sad4 at right3
            voice audio.keitaro_v_thinking4a
            k "Don’t blame yourself, Natsumi…"
            k "It’s my fault for not being sensitive around him."

            show keitaro2 sigh3 at right3
            voice audio.keitaro_v_sigh4
            k "This wouldn’t have happened if I was more sensitive around him."
        "I don't understand why...":
            $ working = True
            $ score_hiro -= 1
            show keitaro2 sad2 at right3
            voice audio.keitaro_v_thinking4a
            k "I don’t understand why he’s so stubborn…"
            k "We’ve already talked about this before…"

            show keitaro2 sigh3 at right3
            voice audio.keitaro_v_sigh4
            k "This wouldn’t have happened if I was more sensitive around him."
    show natsumi2 thinking1 at left3
    voice audio.natsumi_v_conjunction2
    n "Actually, I remember Yoichi mentioning something similar about Hiro back at the beach, but I didn’t take it too seriously…"

    hide keitaro_pe
    hide keitaro sad3
    show keitaro2_pe at right3
    show keitaro2 sad4 at right3
    voice audio.keitaro_v_sigh5
    k "It was the same for me. We’ve been best friends for so long, but I always pretended not to notice his unreasonable jealousy…"
    k "And... well..."

    show natsumi2 panic1 at left3
    voice audio.natsumi_v_surprised4c
    n "A-Ah! I'm sorry, I don't mean to pry..."

    show natsumi2 sad5 at left3
    voice audio.natsumi_v_apology2
    n "...And I didn’t mean to cause trouble for you and Hiro. "
    n "I feel so bad seeing you so down in the dumps because of me…"

    show keitaro2 panic1 at right3
    voice audio.keitaro_v_aah3
    k "Ahh… It’s not just because of that! I’m actually feeling a little bit more tired than usual today…"

    show natsumi2 worry2 at left3
    voice audio.natsumi_v_worry4b
    n "Oh no... Could it be that you’ve gotten sick because of the chores I made you do with me this morning?"

    show keitaro2 panic1 at right3
    voice audio.keitaro_v_denial4
    k "N-No, I don’t think it’s that exactly… I’ve just been feeling off since before the activity began…"

    show natsumi2 surprised2 at left3
    voice audio.natsumi_v_unsure1a
    n "I can talk to the scoutmasters to get you excused from the activity!"


    show keitaro2 shy1 at right3
    voice audio.keitaro_v_scared1
    k "Ah… N-No it’s alright, Natsumi."
    k "Maybe it’s just because of the heat or something."

    show natsumi2 worry2 at left3
    voice audio.natsumi_v_surprised2
    n "Oh… But let me know if you can’t go on any longer, okay? I’ll get the scoutmasters to let you skip the rest of the activity."

    show keitaro2 compassion1 at right3
    voice audio.keitaro_v_gratitude3b
    k "Thanks, Natsumi…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_obstacle_sunset with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show aiden_camp at center
    show aiden talking2 at center
    voice audio.aiden_v_agree3m
    a "Alright, that concludes today’s activity!"

    voice audio.aiden_v_compliment1b
    a "Great workout today, everyone!"

    show aiden talking3 at center
    voice audio.aiden_v_conjunction1b
    a "Why don’t you all head to the mess hall for lunch?"
    a "I’ve cooked up something healthy and tasty to pair with today’s workout!"

    show aiden talking1 at center
    voice audio.aiden_v_goodbye2
    a "I’ll see you all there~!"

    hide aiden_camp
    hide aiden talking1
    with dissolve

    show natsumi2_pe at left2
    show natsumi2 normal2 at left2
    show keitaro2_pe at right2
    show keitaro2 sad1 at right2
    with dissolve

    k "..."

    hide natsumi2_pe
    hide natsumi2 normal2
    show natsumi_pe at left2
    show natsumi panic2 at left2
    voice audio.natsumi_v_keitaro5
    n "Keitaro…! You’re sweating so much… You look a lot worse than before…! I knew I shouldn’t have let you go on with the activity..!"
    n "Let’s get you something to eat from the mess hall then you can take some medicine!"

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_denial7b2
    k "A-Actually… I’m not really hungry, Natsumi."

    show keitaro2 tired3 at right2
    voice audio.keitaro_v_unwell2
    k "I think I’ll head over to the infirmary to get myself checked and rest there for a while…"
    k "Everyone’s going to worry if they see me like this… I just need to rest then I’ll be fine…"

    show natsumi shy2 at left2
    voice audio.natsumi_v_comeon1
    n "I-If you want, I can come along with you!"

    show keitaro2 compassion1 at right2
    voice audio.keitaro_v_worry3a
    k "It’s alright, Natsumi… I can go there by myself… "

    show natsumi talking2 at left2
    voice audio.natsumi_v_agree5a
    n "Alright, Keitaro. Please rest well. I’ll be sure to check up on you later, okay?"

    show keitaro2 compassion2 at right2
    voice audio.keitaro_v_goodbye3
    k "Okay… See you later, Natsumi…"

    hide keitaro2_pe
    hide keitaro2 compassion2
    with dissolve

    show natsumi_pe at right
    show natsumi talking2 at right
    with move

    show yoichi_pe at center
    show yoichi angry1 at center
    show hunter2_pe at left
    show hunter2 normal2 at left
    with dissolve

    voice audio.yoichi_v_hey1
    yi "Hey, Mr. Perfect! I thought Keitaro was with you?"

    show natsumi surprised2 at right
    voice audio.natsumi_v_surprised2
    n "O-Oh… He kinda left just a while ago...!"

    show hunter2 thinking2 at left
    voice audio.hunter_v_suspicious1
    hu "He’s not having lunch with us?"

    hide natsumi_pe
    hide natsumi surprised2
    show natsumi2_pe at right
    show natsumi2 talking2 at right
    voice audio.natsumi_v_thinking2a
    n "Umm… He said he’ll have it later! Don’t worry, guys!"

    hide yoichi_pe
    hide yoichi angry1
    show yoichi2_pe at center
    show yoichi2 talking3 at center
    voice audio.yoichi_v_conjunction1a1
    yi "Well, Torch-head already went ahead to eat already."
    yi "This is ridiculous. How long is Torch-head going to keep this drama going?"

    show natsumi2 sad5 at right
    voice audio.natsumi_v_thinking3a
    n "I don’t think he really wants to be around me for a while…"

    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh! Don’t put this on you, Mr. Perfect. "
    yi "All this drama is killing my appetite too! I’ll be at the cabin if you guys need me!"

    hide yoichi2_pe
    hide yoichi2 annoyed1
    with dissolve

    show hunter2_pe at left2
    show hunter2 worry2 at left2
    show natsumi2_pe at right2
    show natsumi2 sad5 at right2
    with move

    voice audio.hunter_v_natsumi4
    hu "Natsumi…? Are you okay? How was your talk with Keitaro?"

    show natsumi2 sigh2 at right2
    voice audio.natsumi_v_sigh3
    n "I… I don’t know… It really seems like Hiro really hates me now… "

    show hunter2 compassion2 at left2
    voice audio.hunter_v_compassion1b
    hu "Don’t worry, Natsumi. I’m sure it’s just a misunderstanding. Hiro definitely wouldn’t hate you, after all we’ve been through."

    show natsumi2 sigh1 at right2
    voice audio.natsumi_v_sigh1
    n "*sigh* You’re right, Hunter… I guess I should just make myself busy to take my mind off it…"

    hide natsumi2_pe
    hide natsumi2 sigh1
    with dissolve

    show hunter2_pe at center
    show hunter2 worry2 at center
    with move

    voice audio.hunter_v_sad3
    hu "Natsumi…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_sunset_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound messhall loop
    play music fireside_fast loop

    show hiro_pe at center
    show hiro craving2 at center
    voice audio.hiro_v_mmm3
    hi "*munch*… *munch*…"
    hi "Normally all it would take is Bro-Aiden’s yummy cooking to make me feel better…"

    show hiro sigh1 at center
    voice audio.hiro_v_sigh3a
    hi "*sigh* I can't believe Keitaro would pair up with Natsumi even after our fight..."
    hi "And I guess he doesn't wanna have lunch with me either..."

    show hiro_pe at right2
    show hiro sigh1 at right2
    with move

    show hunter_pe at left2
    show hunter talking2 at left2
    with dissolve

    voice audio.hunter_v_greeting2
    hu "Hello, Hiro."

    hide hiro_pe
    hide hiro sigh1
    show hiro2_pe at right2
    show hiro2 talking1 at right2
    voice audio.hiro_v_hunter2
    hi "Oh, hey Hunter…"

    show hunter smile1 at left2
    voice audio.hunter_v_request2
    hu "Do you mind if I sit with you?"

    show hiro2 sad2 at right2
    voice audio.hiro_v_agree3b
    hi "S-Sure thing, Hunter… It’s really sad to eat alone."

    show hunter worry1 at left2
    voice audio.hunter_v_worry3
    hu "Are you alright? You don’t sound okay…"

    show hiro2 sad4 at right2
    voice audio.hiro_v_apology1
    hi "S-Sorry… I just have a lot on my mind."

    hide hunter_pe
    hide hunter worry1
    show hunter2_pe at left2
    show hunter2 thinking2 at left2
    voice audio.hunter_v_thinking4
    hu "Yoichi told me about your fight with Keitaro. "
    hu "Don’t you think you should invite him here and resolve the problem?"

    show hunter2 talking2 at left2
    voice audio.hunter_v_doubt1
    hu "This will go on forever if you don’t try and be reasonable with him."

    show hiro2 confused1 at right2
    voice audio.hiro_v_sigh1
    hi "Even if I wanted to, he probably wouldn’t want to have lunch with me!"

    show hiro2 angry3 at right2
    voice audio.hiro_v_hmph2
    hi "He’d probably rather eat with Natsumi anyways..."

    show hunter2 confused1 at left2
    voice audio.hunter_v_confused3
    hu "You’re upset with Natsumi too?"

    show hiro2 annoyed1 at right2
    voice audio.hiro_v_well1
    hi "Yes! Well… no… I don’t know!"

    hide hunter2_pe
    hide hunter2 confused1
    show hunter_pe at left2
    show hunter talking2 at left2
    voice audio.hunter_v_hiro5
    hu "Hiro… Being jealous over Keitaro and pushing your friends away isn’t going to help you at all…"
    hu "How would you feel if Keitaro told you that you couldn’t be with your friends because they were stealing you from him?"

    show hiro2 sad3 at right2
    hi "..."

    show hunter talking3 at left2
    voice audio.hunter_v_doubt1
    hu "You should talk to him and clear the air, Hiro."
    hu "After all, you should be happy now, right? Both of you guys are safe from expulsion!"

    show hunter sigh2 at left2
    voice audio.hunter_v_denial4
    hu "But it doesn’t mean you have to talk to him right away, you know."
    hu "You can let yourself have some time to cool off first. That might be best for both you and Keitaro."

    show hiro2 sigh3 at right2
    voice audio.hiro_v_sigh1
    hi "*sigh* This day is so weird… Having you and Wolfboy lecture me on what I should do…"

    hide hunter_pe
    hide hunter sigh2
    show hunter2_pe at left2
    show hunter2 compassion3 at left2
    voice audio.hunter_v_compassion1b
    hu "We’re your friends. We’ll always be there whenever you need us. "
    hu "Just like how you are with Keitaro. You’re always there for him."

    voice audio.hunter_v_confident1
    hu "Same goes for me, Natsumi and Yoichi. We want to help you guys through whatever problems you have."

    show hiro2 sigh1 at right2
    voice audio.hiro_v_sigh1
    hi "*sigh* Now I feel like I’ve been such a jerk to Natsumi... I got him caught up in this mess…"

    show hunter2 sad2 at left2
    voice audio.hunter_v_agree1a
    hu "Y-Yeah… He was so upset that he decided to skip lunch too… I’ve never seen Natsumi shaken like that before…"

    show hiro2 sad6 at right2
    voice audio.hiro_v_thinking3a
    hi "I screwed up real bad, huh Hunter?"

    show hunter2 talking2 at left2
    voice audio.hunter_v_sympathy4
    hu "We all do sometimes, Hiro. We’re only human after all."

    show hiro2 surprised1 at right2
    voice audio.hiro_v_hunter7
    hi "Wow, Hunter… I never really realized how grown up you sound sometimes… "

    show hunter2 laugh2 at left2
    voice audio.hunter_v_laugh2
    hu "You guys are the ones who taught me how to open up like this. I’m still getting used to it but… I’m happy to know that I’m able to help you guys out somehow."

    hide hunter2_pe
    hide hunter2 laugh3
    show hunter_pe at left2
    show hunter talking2 at left2
    voice audio.hunter_v_conjunction1b3
    hu "Anyway, just talk to Keitaro whenever you’re ready. I’m sure he’s just waiting for you as well…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_sunset_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound messhall loop

    show hiro2_pe at center
    show hiro2 sigh1 at center
    voice audio.hiro_v_sigh1
    hi "*sigh* I guess Keitaro really isn’t coming here for me…"
    hi "Hunter is right… Nothing will happen if neither of us approaches the other first…"

    show hiro2 talking4 at center
    voice audio.hiro_v_conjunction2
    hi "Although… I’m not sure if I’m ready to talk to him yet… We might end up fighting again…"
    hi "Maybe I should go take a bath first… That might help clear my mind a bit."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play bgsound sfxloop_shower loop
    play music warm_touch loop

    show hiro2_undie at center
    show hiro2 tired2 at center
    voice audio.hiro_v_surprised4b
    hi "Sheesh… It’s so cold here… I forgot to ask Wolfboy where he secretly turns on the switch for the heater…"

    show hiro2 confused2 at center
    voice audio.hiro_v_thinking3a
    hi "Hmm… I hear someone taking a shower though…"

    hide hiro2_undie
    hide hiro2 confused2
    show hiro_undie at center
    show hiro angry5 at center
    voice audio.hiro_v_hey2
    hi "Hey! Who’s there?"

    show hiro_undie at right2
    show hiro surprised1 at right2
    with move

    show yoichi_naked at left2
    show yoichi pout1 at left2
    with dissolve

    voice audio.hiro_v_surprised3a
    hi "Ah! W-What the hell are you doing in here, Wolfboy?! "

    show yoichi annoyed5 at left2
    voice audio.yoichi_v_sarcastic2
    yi "I’m taking a bath. What does it look like, stupid?"
    yi "Unlike you, I actually worked out to pump some extra sweat today! So much better than eating all day~!"

    show hiro annoyed1 at right2
    voice audio.hiro_v_hmph2
    hi "Hmph!"

    hide yoichi_naked
    hide yoichi annoyed5
    show yoichi2_naked at left2
    show yoichi2 thinking1 at left2
    voice audio.yoichi_v_thinking2
    yi "Still not done acting all whiny over Keitaro?"
    yi "Or did you man up already and tell him that you’re sorry?"

    show hiro annoyed4 at right2
    voice audio.hiro_v_ugh2
    hi "Ugh… I really don’t wanna talk about it, Wolfboy."

    show yoichi2 confused3 at left2
    voice audio.yoichi_v_confused1
    yi "Why? Afraid I’m gonna snatch him from you?"
    yi "I can’t blame you – if we compare…"

    show yoichi2_naked at right2
    show yoichi2 confused3 at right2
    with move

    hide hiro_undie
    hide hiro annoyed4
    show hiro_naked at right2
    show hiro angry5 at right2
    with dissolve

    show yoichi2_naked at left2
    show yoichi2 confident3 at left2
    with move

    voice audio.yoichi_v_hah2
    yi "… I’m way better than you in every way!"

    show hiro angry5 at right2
    voice audio.hiro_v_hey4
    hi "H-Hey..!"

    hide yoichi2_naked
    hide yoichi2 confident3
    show yoichi_naked at left2
    show yoichi playful1 at left2
    voice audio.yoichi_v_annoyed1
    yi "Just look at that tiny little thing!"
    yi "There’s no way that could please Keitaro!"

    show hiro angry1 at right2

    hi "S-Shut up, Wolfboy! There’s no way Keitaro could be into someone like you anyways!"
    hi "You’re too wild, and your muscles are gross!"

    show yoichi playful3 at left2
    voice audio.yoichi_v_hah2
    yi "Ha! Who are you to talk about what Keitaro likes anyways? He’s so good natured, and look at you – always scheming and getting jealous."
    yi "Besides, I know you just wanna have fun, not take things so seriously!"

    show yoichi confident1 at left2
    voice audio.yoichi_v_apology5
    yi "So just find someone to have fun with too!"

    show hiro angry3 at right2
    voice audio.hiro_v_denial3
    hi "You’re completely wrong about that! I don’t see Keitaro like that!"

    show yoichi talking4 at left2
    voice audio.yoichi_v_apology1
    yi "Hmph! What is it you even like about Keitaro? Why don’t you just find someone else?"

    show hiro talking1 at right2
    voice audio.hiro_v_ugh2
    hi "Why are you suddenly so curious about me and Keitaro anyways?!"

    show yoichi annoyed1 at left2
    voice audio.yoichi_v_whatever1
    yi "Cut me some slack! I’ve been helping you vent out the whole day! Can’t I get some appreciation around here?!"

    hide hiro_naked
    hide hiro talking1
    show hiro2_naked at right2
    show hiro2 confused1 at right2
    voice audio.hiro_v_suspicious1
    hi "I don’t believe you. You must be up to something."

    show yoichi surprised1 at left2
    voice audio.yoichi_v_question1c1
    yi "What? Me? Of course not!"

    show yoichi_naked at left3
    show yoichi playful1 at left3
    show hiro2_naked at right3
    show hiro2 confused1 at right3
    with move

    hide yoichi_naked
    hide yoichi playful1
    show yoichi_naked_blush2 at left3
    show yoichi playful1 at left3
    yi "I’m just saying-"

    hide hiro2_naked
    hide hiro2 confused1
    show hiro2_naked_blush1 at right3
    show hiro2 panic1 at right3
    voice audio.hiro_v_scared1a
    hi "*gulp*"

    show yoichi playful3 at left3
    voice audio.yoichi_v_wanttodoit4
    yi "It must be hard to stress over all this stuff…"

    hide hiro2_naked_blush1
    hide hiro2 panic1
    show hiro_naked_blush2 at right3
    show hiro panic2 at right3
    voice audio.hiro_v_hey2
    hi "H-Hey! What the hell are you trying to do?!"

    show yoichi playful1 at left3
    voice audio.yoichi_v_hehe1
    yi "It’s times like this that you need some kind of ‘release’ to help you think straight and make the right decisions!"

    show yoichi playful1 at left3
    voice audio.yoichi_v_howbout4
    yi "You want me to calm you down, Torch-head? I know a quick way how, hehe~"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "You want me to calm you down, Torch-head? I know a quick way how, hehe~{fast}"
        "Umm..." if score_hiro > 0:
            $ working = True
            $ score_hiro -= 1
            hide hiro_naked_blush2
            hide hiro panic2
            show hiro2_naked_blush2_hard at right3
            show hiro2 confused1 at right3
            voice audio.hiro_v_thinking1
            hi "Umm…"

            hide yoichi_naked_blush2
            hide yoichi playful1
            show yoichi_naked at left3
            show yoichi laugh3 at left3
            voice audio.yoichi_v_happy2
            yi "HAHAHA! What’s going on here?!"

            show hiro2 confused3 at right3
            voice audio.hiro_v_question3
            hi "I thought you were gonna…"

            show yoichi talking2 at left3
            voice audio.yoichi_v_what2
            yi "I was talking about this!"

            hide hiro2_naked_blush2_hard
            hide hiro2 confused3
            show hiro_naked at right3
            show hiro surprised3 at right3
            play sound splash
            voice audio.hiro_v_pain4a2
            hi "Oww! Oww! Hot!!!"

            show yoichi laugh3 at left3
            voice audio.yoichi_v_hah1
            yi "I was talking about sharing this bucket of water I heated up a while ago!"
            yi "Did you seriously think we were gonna have a 'sword fight' or something?"

            show yoichi confident3 at left3
            voice audio.yoichi_v_confident4
            yi "Your short-edged dagger won’t stand a chance against my buster sword!"

            show yoichi laugh2 at left3
            voice audio.yoichi_v_happy5
            yi "GAHAHAHAHAHA!!! This is fucking gold!"

            show hiro angry1 at right3
            voice audio.hiro_v_but1d2
            hi "T-This is your fault! You were coming close to me looking like a dog in heat!"

            hide yoichi_naked
            hide yoichi laugh2
            show yoichi2_naked at left3
            show yoichi2 grin1 at left3
            voice audio.yoichi_v_apology2
            yi "Wait until Keitaro hears about this!"

            show hiro angry5 at right3
            voice audio.hiro_v_hey2
            hi "H-Hey! Don’t you dare mention anything about this to Keitaro!"

            show yoichi2 sigh1 at left3
            voice audio.yoichi_v_sigh2
            yi "Haaa~ You’re hopeless, Torch-head! I’m outta here!"

            hide yoichi2_naked
            hide yoichi2 sigh1
            with dissolve

            show hiro_naked at center
            show hiro angry5 at center
            with move

            voice audio.hiro_v_wait1
            hi "W-Wolfboy, come back!!"
        "No thanks!" if score_hiro > 0:
            $ working = True
            hide hiro_naked_blush2
            hide hiro panic2
            show hiro_naked at right3
            show hiro angry1 at right3
            voice audio.hiro_v_panic1
            hi "No thanks! There’s no way I’d do something like that with you!"

            hide yoichi_naked_blush2
            hide yoichi playful1
            show yoichi_naked at left3
            show yoichi confused3 at left3
            voice audio.yoichi_v_confused1
            yi "HAAA? What thing?"

            voice audio.hiro_v_hmph2
            hi "You were trying to get me to cheat with you!"

            voice audio.yoichi_v_doubt2
            yi "Cheat? What kind of delusion are you living in?!"
            yi "The two of you aren’t even together!"

            show yoichi annoyed5 at left3
            voice audio.yoichi_v_annoyed1
            yi "Besides, I was talking about this bucket of water I heated up a while ago!"
            yi "God… To think I was gonna offer to share this with you!"

            hide yoichi_naked
            hide yoichi annoyed5
            show yoichi2_naked at left3
            show yoichi2 annoyed4 at left3
            voice audio.yoichi_v_whatever3
            yi "Oh well! Your loss! Have fun with your ice cold shower!"

            hide yoichi2_naked
            hide yoichi2 annoyed4
            with dissolve

            show hiro_naked at center
            show hiro angry1 at center
            with move
        "Back off, Wolfboy!":
            $ working = True
            $ score_hiro += 1
            hide hiro_naked_blush2
            hide hiro panic2
            show hiro_naked at right3
            show hiro angry2 at right3
            voice audio.hiro_v_ugh2
            hi "Back off, Wolfboy! "

            show hiro_naked at right2
            show hiro angry2 at right2
            show yoichi_naked_blush2 at left2
            show yoichi playful1 at left2
            with move

            hide yoichi_naked_blush2
            hide yoichi playful1
            show yoichi_naked at left2
            show yoichi angry1 at left2
            voice audio.yoichi_v_hey2
            yi "H-Hey! What the hell?!"

            show hiro angry5 at right2
            voice audio.hiro_v_hmph2
            hi "Don’t you dare try to touch my dick!"

            show yoichi annoyed5 at left2
            voice audio.yoichi_v_doubt2
            yi "Were you seriously thinking I was gonna play sword fighting with you or something?!"

            show yoichi angry6 at left2
            voice audio.yoichi_v_annoyed1
            yi "I was talking about this bucket of water I heated up a while ago!"
            yi "God… To think I was gonna offer to share this with you!"

            hide yoichi_naked
            hide yoichi annoyed5
            show yoichi2_naked at left2
            show yoichi2 annoyed4 at left2
            voice audio.yoichi_v_whatever3
            yi "Oh well! Your loss! Have fun with your ice cold shower!"

            hide yoichi2_naked
            hide yoichi2 annoyed4
            with dissolve

            show hiro_naked at center
            show hiro angry1 at center
            with move
        "Keitaro's the only one for me!":
            $ score_hiro += 2
            $ working = True
            hide hiro_naked_blush2
            hide hiro panic2
            show hiro_naked at right3
            show hiro angry3 at right3
            voice audio.hiro_v_disagree1
            hi "No way! I’m not doing ‘it’ with you! Keitaro’s the only one for me!"

            hide yoichi_naked_blush2
            hide yoichi playful1
            show yoichi_naked at left3
            show yoichi laugh1 at left3
            voice audio.yoichi_v_happy5
            yi "HAHAHAHA!!!"

            show yoichi annoyed5 at left3

            yi "What the hell were you thinking, Torch-head?!"
            yi "I was talking about this!"

            show hiro surprised3 at right3
            play sound splash
            voice audio.hiro_v_pain4a2
            hi "Oww! Oww! Hot!!!"

            show yoichi playful3 at left3
            voice audio.yoichi_v_hah1
            yi "I was talking about sharing this bucket of water I heated up a while ago!"
            yi "Were you seriously thinking I was gonna play sword fighting with you or something?! "

            show yoichi confident3 at left3
            voice audio.yoichi_v_hah2
            yi "Your short-edged dagger won’t stand a chance against my buster sword!"

            show yoichi laugh2 at left3
            voice audio.yoichi_v_happy5
            yi "GAHAHAHAHAHA!!! This is fucking gold!"

            show hiro angry1 at right3
            voice audio.hiro_v_but1d2
            hi "I-It’s your fault! You were coming close to me looking like a dog in heat!"

            show yoichi confident2 at left3
            voice audio.yoichi_v_hey1
            yi "Hey! I know I’m sexy and irresistible but don’t point your finger at me!"
            yi "It’s not my fault Keitaro hasn’t been banging you enough so you’re drooling over my hot bod!"

            show hiro angry5 at right3
            voice audio.hiro_v_hey2
            hi "H-Hey! It’s not like that!!!"

            hide yoichi_naked
            hide yoichi confident2
            show yoichi2_naked at left3
            show yoichi2 playful2 at left3
            voice audio.yoichi_v_whatever3
            yi "Yeah, right! Tell that to me with that tomato-red face! "
            yi "What’s next? Gonna pop a boner over the thought of me putting my magnum up that baby butt of yours?"

            show hiro angry2 at right3

            hi "S-Shut up, Wolfboy! Get outta here!!!"

            hide yoichi2_naked
            hide yoichi2 playful2
            show yoichi_naked at left3
            show yoichi laugh1 at left3
            voice audio.yoichi_v_happy3
            yi "HAHAHA! Enjoy your ‘hot’ bath! Don’t clog the drain with your stuff!"

            hide yoichi_naked
            hide yoichi laugh1
            with dissolve

            show hiro_naked at center
            show hiro angry2 at center
            with move
        "Are you saying we should..." if score_hiro <= 0:
            $ working = True
            $ score_hiro -= 20
            $ cheat_hiro = True
            show hiro confused1 at right3
            voice audio.hiro_v_thinking3a
            hi "Yoichi! Are you saying we should…"

            show yoichi talking1 at left3
            voice audio.yoichi_v_conjunction1a1
            yi "That’s up to you, really. "
            yi "I’m just sick and tired of you and Frogboy’s stupid love troubles. "

            show yoichi playful1 at left3
            voice audio.yoichi_v_hah1
            yi "Why don't you let me make things more fun and interesting?"

            show hiro confused2 at right3
            hi "..."

            show hiro talking1 at right3

            hi "Well, of course I’m mad! B-But… could I really cheat on him after everything we’ve been through?"

            hide yoichi_naked_blush2
            hide yoichi playful1
            show yoichi2_naked_blush2 at left3
            show yoichi2 confused1 at left3
            voice audio.yoichi_v_confused1
            yi "Who said anything 'bout cheating? You two aren't even together, stupid!"

            show hiro sigh1 at right3

            hi "Y... You're right...."
            hi "In the end, I guess Keitaro always chooses others over me… Even after everything I do for him..."

            show yoichi2 annoyed1 at left3
            voice audio.yoichi_v_annoyed2
            yi "Psh! Enough of the drama. Lemme show you how to really have a good time! "

            scene cg black with fade
            hi "{i}Yoichi turned me around and pinned my body against the damp bathroom walls… {/i}"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene sx crack_yoichixhiro_h1 with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound sfxloop_shower loop
            play music opposites_attract loop

            voice audio.yoichi_vsxh0_line1
            yi "I gotta say, Torch-head. You don’t feel half bad."

            voice audio.yoichi_vsxh0_line2
            yi "You sure you can take what I’m about to give, though? Not that there’s any turning back now."

            voice audio.hiro_vsxh0_line1
            hi "Y-Yoichi… we can’t...! K-Keitaro will-"

            show sx crack_yoichixhiro_h2 with Dissolve(0.25)
            voice audio.yoichi_vsxh0_line3
            yi "So what if he finds out? If he doesn't wanna do it with you, why would he stop you from doing it with me?"
            hi "{i}(I was so frustrated that I couldn't resist Yoichi, but even if I wanted to, his grip was holding me tightly against the wall, his throbbing cock pressing on my backside.){/i}"
            hi "{i}(I felt Yoichi's hot breath and sweat drop onto my skin... And as his dick rubbed against my butt, I could tell that he was fully in charge here...){/i}"

            voice audio.yoichi_vsxh0_line4
            yi "I still haven’t heard you say ‘no,’ Torch-head. "

            voice audio.yoichi_vsxh0_line5
            yi "Though I can see your dick down there, screaming ‘yes~!’"
            hi "..."

            voice audio.yoichi_vsxh0_line6
            yi "Heh. If you’ve got nothing to say, then that better mean you’re ready for me."
            hi "{i}(Deep down, I knew that I shouldn't be doing this, but I didn't care anymore... Keitaro was with Natsumi, and Yoichi was here now. There was no reason to say no.){/i}"

            voice audio.yoichi_vsxh0_line7
            yi "Haha, here goes nothing then!"

            show sx crack_yoichixhiro_h3 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line2
            hi "Ahh! "

            voice audio.yoichi_vsxh0_line8
            yi "Hah…"
            hi "{i}(I couldn’t believe how Yoichi’s dick felt, shoving into my hole. Seeing it was one thing, but taking it up inside me was a sensation my body could never expect.){/i}"
            hi "{i}(As Yoichi pushed himself inside me, I couldn’t help but notice that I was moaning in a totally different way from when I’m with Keitaro…){/i}"

            show sx crack_yoichixhiro_h4 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line3
            hi "Hngh!"
            hi "{i}(For every inch of Yoichi’s dick I took inside of me, I heard myself gasping for air, my voice bouncing off the bathroom walls.){/i}"
            hi "{i}(I felt his balls plopping against my own as Yoichi’s cock completely buried itself inside me.){/i}"

            voice audio.yoichi_vsxh0_line9
            yi "Ahhh, how’s it feel to take in a real dick, Torch-head? You like the way it fills you up, don’t you?"

            show sx crack_yoichixhiro_h5 with Dissolve(0.25)
            voice audio.yoichi_vsxh0_line10
            yi "Come on. I want you to hear you beg me to start moving."

            voice audio.hiro_vsxh0_line4
            hi "Nnhh…"
            hi "{i}(I felt Yoichi's dick stiffening inside me as his grip tightened, making my own dick just as hard from the pleasure.){/i}"
            hi "{i}(He was so determined to make me say how much I wanted this that I couldn't hide what I was feeling any longer.){/i}"

            show sx crack_yoichixhiro_h6 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line5
            hi "Yoichi… P-Please…"

            voice audio.yoichi_vsxh0_line11
            yi "Please what? "

            voice audio.hiro_vsxh0_line6
            hi "Please... H-Harder!"

            voice audio.yoichi_vsxh0_line12
            yi "Haha, that’s what I wanted to hear!"

            show sx crack_yoichixhiro_h7 with Dissolve(0.25)
            hi "{i}(With that, Yoichi began to give me everything he had, thrusting in and out of me like a wild animal.){/i}"

            voice audio.hiro_vsxh0_line7
            hi "A-Ahh....!"
            hi "{i}(Every one of Yoichi’s movements shot a jolt of pleasure up my back, making me grunt and close my eyes out of reflex…){/i}"

            voice audio.yoichi_vsxh0_line13
            yi "Mmmf… You feel fucking tight, Torch-head."

            voice audio.hiro_vsxh0_line8
            hi "Hah! Aahh…!! Yoichi! "

            voice audio.yoichi_vsxh0_line14
            yi "Yeah, yeah! I know what you want! Harder, right?"

            show sx crack_yoichixhiro_h8 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line9
            hi "O-Ohhh!"

            voice audio.yoichi_vsxh0_line15
            yi "Hahhh…"
            hi "{i}(Yoichi's hips drove into me even harder, making my mind go completely blank, I didn't even care who heard us moaning as we lost control of our voices...){/i}"
            hi "{i}(With every pump, my dick leaked out more and more precum, spurting down to the tiles below...){/i}"

            show sx crack_yoichixhiro_h9 with Dissolve(0.25)
            voice audio.yoichi_vsxh0_line16
            yi "Hahh… It’s been a while since I’ve done it with someone so thirsty for a good time."

            voice audio.yoichi_vsxh0_line17
            yi "But don’t worry, Torch-head, I know my way around a body like yours. And it’s only gonna get better from here. "

            voice audio.hiro_vsxh0_line10
            hi "Hurry up.... I'm almost there...."

            voice audio.yoichi_vsxh0_line18
            yi "What? Still not fast enough for you?"

            voice audio.yoichi_vsxh0_line19
            yi "You'll regret asking for this, Torch-head! When I'm done with you, you're not gonna be able to walk properly!"

            show sx crack_yoichixhiro_h10 with Dissolve(0.25)
            hi "{i}(Over and over, Yoichi plunged into me as deep and as fast as he could, slamming my body against the walls and making my legs feel weak.){/i}"
            hi "{i}(I felt my ass clench tight around Yoichi's throbbing cock. I was totally lost into the pleasure he continued to pump right into me...){/i}"

            voice audio.yoichi_vsxh0_line20
            yi "Ggrrhhh!!!"
            hi "{i}(When I heard Yoichi grunt loudly, I knew he had lost it too. We were both about to reach our limit...){/i}"

            voice audio.hiro_vsxh0_line11
            hi "I-I'm coming...!!"

            voice audio.yoichi_vsxh0_line21
            yi "Get ready, Torch-head! Here it comes!"

            show sx crack_yoichixhiro_h11 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line12
            hi "Ahhh!"

            voice audio.yoichi_vsxh0_line22
            yi "Ahhh!"
            hi "{i}(Yoichi shot his load straight into me, filling me with his thick, white cum as my dick sprayed all over the bathroom walls.){/i}"

            show sx crack_yoichixhiro_h12 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line13
            hi "Uwah...!"
            hi "{i}(My ass filled with so much cum that Yoichi's dick was forced to pop out, spraying the rest of his hot, thick orgasm all over my back…){/i}"

            voice audio.yoichi_vsxh0_line23
            yi "*pant* *pant*"

            show sx crack_yoichixhiro_h13 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line14
            hi "Haaa... Haa..."

            voice audio.yoichi_vsxh0_line24
            yi "Hehe... Not bad, Torch-head..."

            voice audio.yoichi_vsxh0_line25
            yi "Now, I kinda get what Frogboy sees in you, haha!"
            hi "{i}(I stayed against the wall, catching my breath, until I finally realized what had just happened… ){/i}"

            scene cg black with fade
            hi "{i}That even after all that, I was still in love with Keitaro…{/i}"
        "Yes, please..." if score_hiro <= 0:
            $ working = True
            $ score_hiro -= 20
            $ cheat_hiro = True
            show hiro confused1 at right3
            voice audio.hiro_v_question1
            hi "Y-Yoichi, what are you saying?"

            show yoichi playful1 at left3
            voice audio.yoichi_v_yeah1
            yi "Exactly what you think I’m saying, Torch-head!"

            show hiro talking1 at right3

            hi "B-But I’m with Keitaro! You can’t seriously be suggesting that-"

            show yoichi talking3 at left3

            yi "Well, if you don’t want to, all you have to do is say no!"

            show yoichi playful1 at left3
            voice audio.yoichi_v_thinking1
            yi "And I’m not hearing you say it at all~"

            show hiro confused2 at right3
            hi "..."

            show hiro talking1 at right3

            hi "Well, of course I’m mad! B-But… could I really cheat on him after everything we’ve been through?"

            hide yoichi_naked_blush2
            hide yoichi playful1
            show yoichi2_naked_blush2 at left3
            show yoichi2 confused1 at left3
            voice audio.yoichi_v_confused1
            yi "Who said anything 'bout cheating? You two aren't even together, stupid!"

            show hiro sigh1 at right3

            hi "Y...You're right...."
            hi "In the end, I guess Keitaro always chooses others over me… Even after everything I do for him.."

            show yoichi2 annoyed1 at left3
            voice audio.yoichi_v_annoyed2
            yi "Psh! Enough of the drama. Lemme show you how to really have a good time! "

            scene cg black with fade
            hi "{i}Yoichi turned me around and pinned my body against the damp bathroom walls… {/i}"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene sx crack_yoichixhiro_h1 with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music opposites_attract loop
            play bgsound sfxloop_shower loop

            voice audio.yoichi_vsxh0_line1
            yi "I gotta say, Torch-head. You don’t feel half bad."

            voice audio.yoichi_vsxh0_line2
            yi "You sure you can take what I’m about to give, though? Not that there’s any turning back now."

            voice audio.hiro_vsxh0_line1
            hi "Y-Yoichi… we can’t...! K-Keitaro will-"

            show sx crack_yoichixhiro_h2 with Dissolve(0.25)
            voice audio.yoichi_vsxh0_line3
            yi "So what if he finds out? If he doesn't wanna do it with you, why would he stop you from doing it with me?"
            hi "{i}(I was so frustrated that I couldn't resist Yoichi, but even if I wanted to, his grip was holding me tightly against the wall, his throbbing cock pressing on my backside.){/i}"
            hi "{i}(I felt Yoichi's hot breath and sweat drop onto my skin... And as his dick rubbed against my butt, I could tell that he was fully in charge here...){/i}"

            voice audio.yoichi_vsxh0_line4
            yi "I still haven’t heard you say ‘no,’ Torch-head. "

            voice audio.yoichi_vsxh0_line5
            yi "Though I can see your dick down there, screaming ‘yes~!’"
            hi "..."

            voice audio.yoichi_vsxh0_line6
            yi "Heh. If you’ve got nothing to say, then that better mean you’re ready for me."
            hi "{i}(Deep down, I knew that I shouldn't be doing this, but I didn't care anymore... Keitaro was with Natsumi, and Yoichi was here now. There was no reason to say no.){/i}"

            voice audio.yoichi_vsxh0_line7
            yi "Haha, here goes nothing then!"

            show sx crack_yoichixhiro_h3 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line2
            hi "Ahh! "

            voice audio.yoichi_vsxh0_line8
            yi "Hah…"
            hi "{i}(I couldn’t believe how Yoichi’s dick felt, shoving into my hole. Seeing it was one thing, but taking it up inside me was a sensation my body could never expect.){/i}"
            hi "{i}(As Yoichi pushed himself inside me, I couldn’t help but notice that I was moaning in a totally different way from when I’m with Keitaro…){/i}"

            show sx crack_yoichixhiro_h4 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line3
            hi "Hngh!"
            hi "{i}(For every inch of Yoichi’s dick I took inside of me, I heard myself gasping for air, my voice bouncing off the bathroom walls.){/i}"
            hi "{i}(I felt his balls plopping against my own as Yoichi’s cock completely buried itself inside me.){/i}"

            voice audio.yoichi_vsxh0_line9
            yi "Ahhh, how’s it feel to take in a real dick, Torch-head? You like the way it fills you up, don’t you?"

            show sx crack_yoichixhiro_h5 with Dissolve(0.25)
            voice audio.yoichi_vsxh0_line10
            yi "Come on. I want you to hear you beg me to start moving."

            voice audio.hiro_vsxh0_line4
            hi "Nnhh…"
            hi "{i}(I felt Yoichi's dick stiffening inside me as his grip tightened, making my own dick just as hard from the pleasure.){/i}"
            hi "{i}(He was so determined to make me say how much I wanted this that I couldn't hide what I was feeling any longer.){/i}"

            show sx crack_yoichixhiro_h6 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line5
            hi "Yoichi… P-Please…"

            voice audio.yoichi_vsxh0_line11
            yi "Please what? "

            voice audio.hiro_vsxh0_line6
            hi "Please... H-Harder!"

            voice audio.yoichi_vsxh0_line12
            yi "Haha, that’s what I wanted to hear!"

            show sx crack_yoichixhiro_h7 with Dissolve(0.25)
            hi "{i}(With that, Yoichi began to give me everything he had, thrusting in and out of me like a wild animal.){/i}"

            voice audio.hiro_vsxh0_line7
            hi "A-Ahh....!"
            hi "{i}(Every one of Yoichi’s movements shot a jolt of pleasure up my back, making me grunt and close my eyes out of reflex …){/i}"

            voice audio.yoichi_vsxh0_line13
            yi "Mmmf… You feel fucking tight, Torch-head."

            voice audio.hiro_vsxh0_line8
            hi "Hah! Aahh…!! Yoichi! "

            voice audio.yoichi_vsxh0_line14
            yi "Yeah, yeah! I know what you want! Harder, right?"

            show sx crack_yoichixhiro_h8 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line9
            hi "O-Ohhh!"

            voice audio.yoichi_vsxh0_line15
            yi "Hahhh…"
            hi "{i}(Yoichi's hips drove into me even harder, making my mind go completely blank, I didn't even care who heard us moaning as we lost control of our voices...){/i}"
            hi "{i}(With every pump, my dick leaked out more and more precum, spurting down to the tiles below...){/i}"

            show sx crack_yoichixhiro_h9 with Dissolve(0.25)
            voice audio.yoichi_vsxh0_line16
            yi "Hahh… It’s been a while since I’ve done it with someone so thirsty for a good time."

            voice audio.yoichi_vsxh0_line17
            yi "But don’t worry, Torch-head, I know my way around a body like yours. And it’s only gonna get better from here. "

            voice audio.hiro_vsxh0_line10
            hi "Hurry up.... I'm almost there...."

            voice audio.yoichi_vsxh0_line18
            yi "What? Still not fast enough for you?"

            voice audio.yoichi_vsxh0_line19
            yi "You'll regret asking for this, Torch-head! When I'm done with you, you're not gonna be able to walk properly!"

            show sx crack_yoichixhiro_h10 with Dissolve(0.25)
            hi "{i}(Over and over, Yoichi plunged into me as deep and as fast as he could, slamming my body against the walls and making my legs feel weak.){/i}"
            hi "{i}(I felt my ass clench tight around Yoichi's throbbing cock. I was totally lost into the pleasure he continued to pump right into me...){/i}"

            voice audio.yoichi_vsxh0_line20
            yi "Ggrrhhh!!!"
            hi "{i}(When I heard Yoichi grunt loudly, I knew he had lost it too. We were both about to reach our limit...){/i}"

            voice audio.hiro_vsxh0_line11
            hi "I-I'm coming...!!"

            voice audio.yoichi_vsxh0_line21
            yi "Get ready, Torch-head! Here it comes!"

            show sx crack_yoichixhiro_h11 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line12
            hi "Ahhh!"

            voice audio.yoichi_vsxh0_line22
            yi "Ahhh!"
            hi "{i}(Yoichi shot his load straight into me, filling me with his thick, white cum as my dick sprayed all over the bathroom walls.){/i}"

            show sx crack_yoichixhiro_h12 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line13
            hi "Uwah...!"
            hi "{i}(My ass filled with so much cum that Yoichi's dick was forced to pop out, spraying the rest of his hot, thick orgasm all over my back…){/i}"

            voice audio.yoichi_vsxh0_line23
            yi "*pant* *pant*"

            show sx crack_yoichixhiro_h13 with Dissolve(0.25)
            voice audio.hiro_vsxh0_line14
            hi "Haaa... Haa..."

            voice audio.yoichi_vsxh0_line24
            yi "Hehe... Not bad, Torch-head..."

            voice audio.yoichi_vsxh0_line25
            yi "Now, I kinda get what Frogboy sees in you, haha!"
            hi "{i}(I stayed against the wall, catching my breath, until I finally realized what had just happened… ){/i}"

            scene cg black with fade
            hi "{i}That even after all that, I was still in love with Keitaro…{/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom_night_lightson with fade
    $ location = location_bathroom
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music time_to_get_some_rest loop

    show hiro2_sleep at center
    show hiro2 relief3 at center

    hi "Whew… it’s already evening."

    show hiro2_sleep at right2
    show hiro2 relief3 at right2
    with move

    show yoichi2_sleep at left2
    show yoichi2 playful3 at left2
    voice audio.yoichi_v_hah2
    yi "You sure took your time, huh Torch-head?"

    show hiro2 angry3 at right2
    voice audio.hiro_v_thinking3a
    hi "Why are you still here, Wolfboy?"

    show yoichi2 talking3 at left2
    voice audio.yoichi_v_conjunction1b
    yi "Well, I just wanted to tell you that while you were taking your time, we dragged Keitaro back to the cabin."

    hide hiro2_sleep
    hide hiro2 angry3
    show hiro_sleep at right2
    show hiro surprised1 at right2
    voice audio.hiro_v_panic3
    hi "W-What..?! I’m not ready to talk to him yet..!"
    hi "Y-You didn’t say anything stupid to Keitaro, did you?!"

    show yoichi2 talking1 at left2
    voice audio.yoichi_v_thinking1
    yi "You’re the one who’s been blabbering about all that stupid drama since this morning!"
    yi "Plus, we already went to the trouble of dragging him back here. So don’t give me that crap about not being ready to talk to him."

    hide hiro_sleep
    hide hiro surprised1
    show hiro2_sleep at right2
    show hiro2 confused2 at right2
    voice audio.hiro_v_question3
    hi "Did he really not want to talk to me that much?"

    show yoichi2 angry1 at left2
    voice audio.yoichi_v_surprised2a
    yi "GAH! There you go again assuming nonsense! Just go out there and see for yourself!"

    show yoichi2 angry2 at left2
    voice audio.yoichi_v_compassion1a2
    yi "Don’t worry, though. I already talked with Mr. Perfect and Twinkerbell."
    yi "We’re staying over at Tech-geek and Snowball’s cabin for the rest of the night to give you two some time to talk about this."

    show hiro2 compassion2 at right2
    voice audio.hiro_v_doubt4
    hi "Y-You guys did that… for me and Keitaro?"

    show yoichi2 annoyed4 at left2
    voice audio.yoichi_v_sarcastic1
    yi "Duh! Seeing you two fight is a pain in the ass, so you better make up with Frogboy or else I'll really kick your butt!"
    yi "So I’m outta here now, Torch-head! Don’t screw this up!"

    hide hiro2_sleep
    hide hiro2 compassion2
    show hiro_sleep at right2
    show hiro angry1 at right2
    voice audio.hiro_v_wait1
    hi "Wolfboy, wait..!"

    hide yoichi2_sleep
    hide yoichi2 annoyed4
    with dissolve

    show hiro_sleep at center
    show hiro angry1 at center
    with move

    hide hiro_sleep
    hide hiro angry1
    show hiro2_sleep at center
    show hiro2 sigh3 at center
    voice audio.hiro_v_sigh1
    hi "*sigh*"
    hi "What should I do…? Keitaro’s waiting for me out there…"

    show hiro2 sad2 at center
    voice audio.hiro_v_thinking3a
    hi "Am I really ready to sort things out with him..?"
    hi "Where should I even start? Should I say something like…?"

    hide hiro2_sleep
    hide hiro2 sad2
    show hiro_sleep at center
    show hiro talking3 at center
    voice audio.hiro_v_thinking1
    hi "“Keitaro, you’re just too insensitive sometimes! You should think about how I feel!”"

    hide hiro_sleep
    hide hiro talking1
    show hiro2_sleep at center
    show hiro2 angry2 at center
    voice audio.hiro_v_disagree2
    hi "N-No, that’s too aggressive…!"
    hi "How about…"

    hide hiro2_sleep
    hide hiro2 angry2
    show hiro_sleep at center
    show hiro sad2 at center
    voice audio.hiro_v_thinking1
    hi "“Look, I didn’t mean to be so rude a while ago, but you’re just so dense!”"

    show hiro angry4 at center
    voice audio.hiro_v_disagree2
    hi "No, that’s still too mean!!"

    hide hiro_sleep
    hide hiro angry4
    show hiro2_sleep at center
    show hiro2 sigh3 at center
    voice audio.hiro_v_sigh2
    hi "*sigh* Why is this so hard?!"
    hi "This isn’t making any sense! Why does it always sound like I’m still mad at Keitaro?"

    show hiro2 sigh1 at center
    voice audio.hiro_v_relief6b
    hi "Phew….. Just calm down, Hiro."
    hi "Even our friends just wanna see me and Keitaro back to normal…"

    show hiro2 angry2 at center
    voice audio.hiro_v_ugh1
    hi "There’s no point planning out a script! It’ll be better if we can just talk naturally."

    hide hiro2_sleep
    hide hiro2 angry2
    show hiro_sleep at center
    show hiro confident1 at center
    voice audio.hiro_v_agree3g
    hi "Alright, I can do this…! Keitaro and I are going to be back on track!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu

    show hiro_sleep at center
    show hiro confident1
    voice audio.hiro_v_surprised4b
    hi "A-Ah… There he is, right on his bed…!"

    hide hiro_sleep
    hide hiro confident1
    show hiro2_sleep at center
    show hiro2 confused2 at center
    voice audio.hiro_v_thinking3a
    hi "Why is he all wrapped up in his blanket?"
    hi "It doesn’t matter! I’ve got to talk to him!"

    show hiro2 confused1 at center
    voice audio.hiro_v_keitaro10
    hi "K-Keitaro? Is it alright if I talk to you for a while?"
    k "..."

    show hiro2 sad2 at center
    voice audio.hiro_v_apology1
    hi "Look… I’m sorry about what I said earlier today. I know you’re probably still mad at me…"
    hi "But you know, I didn’t mean what I said! I was just so mad and let some things that I didn’t really mean slip out…"
    k "..."

    show hiro2 talking1 at center
    voice audio.hiro_v_thinking2a
    hi "I’ve been doing a lot of thinking and… well, I’ve decided I want to try and change myself for the better!"
    hi "I’ll try and keep my feelings to myself whenever you’re around someone else…"

    voice audio.hiro_v_thinking3a
    hi "I mean, I know we aren’t… official… So I really don’t have any right to try and make you pay attention to only me…"
    hi "And asking that from you is actually a very selfish thing too…"
    k "..."

    show hiro2 angry6 at center
    voice audio.hiro_v_keitaro11
    hi "C-Come on, Keitaro. I know you’re mad at me but please at least say something…!"
    hi "I don’t want us to stay fighting like this…"
    k "..."

    hide hiro2_sleep
    hide hiro2 angry6
    show hiro_sleep at center
    show hiro angry3 at center
    voice audio.hiro_v_ugh2
    hi "W-Well, fine then! If you’re just going to give me the cold shoulder, then I’ll just do the same!"
    k "..."

    show hiro confused1 at center
    voice audio.hiro_v_keitaro7
    hi "Are you even listening, Keitaro?!"

    play sound clotheschanging
    show hiro_sleep at left2
    show hiro surprised1 at left2
    with move

    show keitaro2_sleep_blush2 at right2
    show keitaro_sweat2 at right2
    show keitaro2 pain1 at right2
    with dissolve

    voice audio.keitaro_v_exhale1b
    k "Haah…. Haah….."

    show hiro panic2 at left2
    voice audio.hiro_v_keitaro10
    hi "Keitaro?! Oh no, are you alright?!"

    show hiro_sleep at center
    show hiro panic1 at center
    with move

    voice audio.hiro_v_panic4
    hi "Y-You’re burning up!!!"

    show hiro worry1 at center
    voice audio.hiro_v_wait1
    hi "P-Please wait here, I’ll be right back!"
    hi "I’m gonna go and get some help!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music autumn_racoon_slow loop

    show hiro_sleep at left
    show hiro worry1 at left
    show keitaro2_sleep_blush2 at center
    show keitaro_sweat2 at center
    show keitaro2 pain2 at center
    show aiden2_camp at right
    show aiden2 sad1 at right
    voice audio.hiro_v_thinking2a
    hi "Bro-Aiden! Will Keitaro be alright?!"

    show aiden2 sad1 at right
    voice audio.aiden_v_apology2
    a "Sorry for not telling you about this earlier, little chef. Keitaro didn’t want you to worry about him…"

    show hiro sigh3 at left
    voice audio.hiro_v_sigh1
    hi "Is this why I didn’t see him after the activity today? He was sick?!"

    show aiden2 worry1 at right
    voice audio.aiden_v_agree5c
    a "Yeah… The little dude hasn’t been feeling well since lunchtime today. And it looks like his fever has gone way up higher too."
    a "He’s gonna need a ton of rest to get back to normal from this one."

    show hiro shy3 at left
    voice audio.hiro_v_confused1
    hi "H-How did this happen?! Do you think… I…"

    show aiden2 confused3 at right
    voice audio.aiden_v_thinking1
    a "He must’ve caught some virus while he was stuck in the pit the other day… I guess a night outside with no protection will do that to you!"
    a "Stress probably played a big role in it too…"

    show hiro panic2 at left
    voice audio.hiro_v_surprised4b
    hi "A-Ah..!"

    show aiden2 worry2 at right
    voice audio.aiden_v_bro6
    a "Whoa, little bro! Don’t try and blame yourself for this!"
    a "He probably could’ve avoided this had he just skipped the activity today!"

    hide hiro_sleep
    hide hiro panic2
    show hiro2_sleep at left
    show hiro2 sad2 at left
    voice audio.hiro_v_keitaro11
    hi "Keitaro…"

    show aiden2 talking4 at right
    voice audio.aiden_v_conjunction1b
    a "Anyways! Make sure he drinks this medicine when he wakes up. "
    a "And please change out the towel on his forehead every five or ten minutes."

    voice audio.aiden_v_encourage3
    a "I’ll leave him in your hands, but if he looks like he’s getting worse, don’t hesitate to get me or one of the other scoutmasters, alright little bro?"

    voice audio.aiden_v_hiro2
    a "Oh and Hiro. Take it easy, okay? Keitaro is counting on you the most right now!"

    show hiro2 talking1 at left
    voice audio.hiro_v_gratitude1
    hi "R-Right… Thanks, Bro-Aiden…"

    hide aiden2_camp
    hide aiden2 talking4
    with dissolve

    show hiro2_sleep at left2
    show hiro2 sad2 at left2
    show keitaro2_sleep_blush2 at right2
    show keitaro_sweat2 at right2
    show keitaro2 pain2 at right2
    with move

    hi "..."
    hi "{i}(Keitaro’s been sick since lunch and no one even told me…){/i}"
    hi "{i}(Even Yoichi said they had to carry Keitaro here just to talk with me…){/i}"
    hi "{i}(I’m so stupid..! Everyone was probably trying to adjust because of me!){/i}"
    hi "{i}(Keitaro probably didn’t want me to see him like this…){/i}"
    hi "{i}(But then… I guess he agreed to let me take care of him alone so we could make up…){/i}"
    hi "{i}(I'm the worst... Everyone was trying to help me out, and all I did was whine and complain about my stupid, selfish feelings...){/i}"

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_hiro7
    k "H-Hiro…?"

    hide hiro2_sleep
    hide hiro2 sad2
    show hiro_sleep at left2
    show hiro surprised1 at left2
    voice audio.hiro_v_keitaro1
    hi "Keitaro! Y-You’re awake..!"
    hi "Here, please drink this medicine! It’ll help you feel better!"

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_thinking4a
    k "H-Hiro… Are you still mad at me…?"

    show hiro talking1 at left2
    voice audio.hiro_v_disagree2
    hi "N-No! Of course not!! I can never stay mad at you!"
    hi "B-But please, don’t stress about that anymore Keitaro!"

    hide hiro_sleep
    hide hiro talking1
    show hiro2_sleep at left2
    show hiro2 worry1 at left2
    voice audio.hiro_v_compassion1a
    hi "Are you feeling okay?"
    k "I still feel… very weak…"

    show hiro2 compassion2 at left2
    voice audio.hiro_v_compassion2
    hi "It’s alright, Keitaro… Please, just focus on making yourself better first…"
    hi "I hate seeing you feel this bad!"

    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_gratitude3b
    k "T-Thanks, Hiro…"
    k "And I just wanted to talk to you about what happened this morning… I can’t stand the two of us fighting…"

    show keitaro2 sad4 at right2

    k "I wanted to settle things with you earlier but then I started feeling sick…"

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_apology2
    k "I’m sorry…"

    show hiro2 confused2 at left2
    voice audio.hiro_v_question3
    hi "Huh? For what?"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Huh? For what?{fast}"
        "I didn't know you were feeling jealous...":
            $ working = True
            $ score_hiro -= 1
            show keitaro2 thinking3 at right2
            voice audio.keitaro_v_thinking4a
            k "I didn’t realize that you were feeling jealous…"
            k "Sometimes I can be oblivious to stuff like that…"

            show keitaro2 sigh3 at right2
            voice audio.keitaro_v_sigh4
            k "I shouldn’t have let you feel that way…"
        "I shouldn't have gotten angry at you...":
            $ working = True
            show keitaro2 thinking3 at right2
            voice audio.keitaro_v_thinking4a
            k "I don’t want to fight with you like that…"
            k "I just have so much fun with you, sometimes I don’t realize when I make mistakes…"

            show keitaro2 pain2 at right2
            voice audio.keitaro_v_aah3
            k "So I promise I’ll be more careful with how I act…"
        "I was insensitive to your feelings again...":
            $ working = True
            $ score_hiro += 1
            show keitaro2 sigh3 at right2
            voice audio.keitaro_v_sigh5
            k "I was too insensitive to your feelings again…"
            k "I know you said how much you liked me when we were stuck in that hole together…"

            show keitaro2 thinking3 at right2
            voice audio.keitaro_v_thinking5a
            k "And I guess… I’m just not used to it yet…"
        "I should have paid more attention to you...":
            $ working = True
            $ score_hiro += 2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_well2
            k "All you wanted was for me to pay attention to you…"
            k "I should have been focusing on you more…"

            show keitaro2 sigh3 at right2
            voice audio.keitaro_v_sigh5
            k "I know you said how much you liked me when we were stuck in that hole together…"

            show keitaro2 thinking3 at right2
            voice audio.keitaro_v_thinking5a
            k "And I guess… I’m just not used to it yet…"

    show hiro2 talking1 at left2
    voice audio.hiro_v_compassion2
    hi "Please don’t think about that anymore, Keitaro. T-That wasn’t a big deal…"

    show keitaro2 sad1 at right2
    voice audio.keitaro_v_hiro6
    k "D-Don’t say that, Hiro… We both know it was a really big deal…"
    k "I’ve always known that you easily get jealous when I pay too much attention to someone else, and I still wasn’t careful with my actions. Even after you told me that you liked me…"

    voice audio.hiro_v_but1b
    hi "B-But, that’s not your fault, Keitaro...! You were just trying to be nice to everyone… It’s me who was reading into it wrong…"
    hi "And it’s not right for me to stop you from having fun with our friends… They’re my friends too, so I shouldn’t have thought of it that way…"

    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_but2
    k "But still… I wanted to say sorry for making you feel that way..."
    k "I don’t mean to be so dumb… I really do care about you, Hiro…"

    show hiro2 compassion2 at left2
    voice audio.hiro_v_relief3
    hi "Y-You don’t have to apologize about anything, Keitaro..."
    hi "If anyone should apologize, it should be me… I messed up big time."

    show hiro2 sigh3 at left2
    voice audio.hiro_v_apology1
    hi "I shouldn’t have given you such a hard time… and I shouldn’t act so jealous with you…"

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_hiro7
    k "Hiro…"

    hide hiro2_sleep
    hide hiro2 sigh3
    show hiro_sleep at left2
    show hiro talking1 at left2
    voice audio.hiro_v_thinking3a
    hi "We can talk about this later, you need to rest after all!"
    hi "Right now, all I want is for you to get better!"

    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_gratitude3b
    k "Thank you, Hiro."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day21_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
