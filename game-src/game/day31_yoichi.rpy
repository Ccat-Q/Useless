label day31_yoichi:
    $ day = timeline_day31
    $ day_num = "Day 31"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at left2
    show keitaro2 tired3 at left2
    show yoichi2_sleep at right2
    show yoichi2 pain1 at right2
    voice audio.keitaro_v_yawn1c
    k "*yawn* "

    voice audio.yoichi_v_pain2
    yi "Hngghh…"

    hide keitaro2_sleep
    hide keitaro2 tired3
    show keitaro_sleep at left2
    show keitaro worry1 at left2
    voice audio.keitaro_v_compassion6
    k "Are you okay, Yoichi…?"

    show yoichi2 pain1 at right2
    voice audio.yoichi_v_pain3
    yi "My head hurts so freaking bad… I feel like it’s breaking in half…"

    show keitaro worry3 at left2
    voice audio.keitaro_v_thinking4b
    k "You must be hungover from all that booze you drank…"

    show yoichi2 tired2 at right2

    yi "Hnnngghh…. I can’t remember anything from last night… "

    show keitaro sigh1 at left2
    voice audio.keitaro_v_sigh4
    k "*sigh* I told you you had no idea what drinking would do to you, but you didn’t listen…"

    show keitaro sad3 at left2
    voice audio.keitaro_v_conjunction1c
    k "Anyway, I’ll go and get you some medicine from Sir Aiden! Stay put, okay?"

    show yoichi2 sigh1 at right2
    voice audio.yoichi_v_annoyed5b2
    yi "Ughhh…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show aiden_camp at left2
    show aiden talking1 at left2
    show keitaro2_sleep at right2
    show keitaro2 normal1 at right2
    voice audio.aiden_v_surprised2b
    a "Oh, Keitaro~! You’re up early~"
    a "Breakfast isn’t ready yet, so I hope you don’t mind waiting a little while."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_aiden7
    k "Actually, Sir Aiden… I’m here to ask for some headache medicine…"

    show aiden laugh1 at left2
    voice audio.aiden_v_laugh1
    a "Haha! So, the booze messed with my man Yoichi after all, huh? Don’t worry. I have just the solution!"

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_agree2
    k "Oh, yeah! How did you know Yoichi drank last night, Sir Aiden?"

    show aiden playful4 at left2
    voice audio.aiden_v_scheming2
    a "Hehe! The moment I put my costume on and saw the booze was missing, I knew it was you two!"

    show aiden talking3 at left2

    a "But don’t worry. I won’t tell a soul~ I know how fun it is to try out something new every once and a while!"

    show aiden_camp at center
    show aiden talking3 at center
    with move

    voice audio.aiden_v_offer1a
    a "Here you go~ This should ease up that pesky migraine of Yoichi’s~ "

    show keitaro confused2 at right2
    voice audio.keitaro_v_surprised6
    k "You just keep these in your pocket, Sir Aiden?"

    show aiden_camp at left2
    show aiden surprised2 at left2
    with move

    voice audio.aiden_v_surprised2b
    a "Oh, no, no! Yoshi and I had our own share of headaches after our night of partying, you see~!"

    show keitaro surprised1 at right2
    voice audio.keitaro_v_aah2
    k "Wah, so you guys still had something to drink last night after all!"

    show aiden playful4 at left2
    voice audio.aiden_v_scheming2
    a "Hehe, of course! We waited until after Yuri went to sleep so nobody would scold us~"
    a "Oh! Before I forget, Yoichi should take a cool bath too~ With this medicine, his headache will be gone in no time! "

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking5a
    k "Hmm… That’s a good idea, but I’m not sure if I can get Yoichi to take one…"

    show aiden laugh2 at left2
    voice audio.aiden_v_laugh1
    a "Now, that I can’t help you with, haha! "

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Haha, well thank you so much, Sir Aiden! I’ll bring this medicine to Yoichi right away!"

    show aiden talking1 at left2
    voice audio.aiden_v_response1
    a "No problem~ Happy to help~!"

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
    play music warm_touch loop

    show keitaro_sleep at left3
    show keitaro talking2 at left3
    show yoichi2_sleep at right3
    show yoichi2 tired2 at right3
    voice audio.keitaro_v_yoichi1
    k "Hey, Yoichi! I talked to Sir Aiden about your headache, and he said you should take this medicine! "

    show yoichi2 sigh1 at right3

    yi "Nghh…."

    show keitaro talking1 at left3
    voice audio.keitaro_v_rush3a
    k "Come on. Get up, Yoichi! You have to take it or you won’t feel any better!"

    show yoichi2 annoyed4 at right3
    voice audio.yoichi_v_agree3b
    yi "Ugh… Fine…"

    show keitaro talking2 at left3
    voice audio.keitaro_v_rush3c
    k "Here, have some water to help swallow it down!"

    show yoichi2 tired1 at right3

    yi "*gulp* *gulp*"

    show keitaro talking1 at left3
    voice audio.keitaro_v_agree5d
    k "There we go~!"
    k "Sir Aiden also said that you should take a bath to help ease the pain!"

    show yoichi2 annoyed2 at right3
    voice audio.yoichi_v_disagree4
    yi "Mnghh…. I don’t wanna… "

    show keitaro playful1 at left3
    voice audio.keitaro_v_thinking5a
    k "Even if I take one with you?"

    show yoichi2 annoyed4 at right3
    voice audio.yoichi_v_disagree3
    yi "No can do, Keitaro… If I get up from bed, I’ll feel like I’m gonna pass out."

    show keitaro grin1 at left3
    voice audio.keitaro_v_scheming1c
    k "I knew you were gonna say that… You leave me no choice but to use my trump card!"

    show keitaro talking1 at left3
    voice audio.keitaro_v_yuki1
    k "Come in, Yuki! "

    show yuki_normal at p5_5
    show yuki happy at p5_5
    with dissolve

    play music autumn_racoon loop
    voice audio.yuki_v_bark2
    y "*bark*"

    show yuki_normal at right2
    show yuki normal at right2
    with move

    show keitaro grin2 at left3
    voice audio.keitaro_v_yuki2
    k "Hey, Yuki~! Daddy Yoichi doesn’t want to take a bath… That means you might not get to have one either…"

    voice audio.yuki_v_whimper2
    y "*whimper*"

    show yuki_normal at center
    show yuki happy at center
    show keitaro_sleep at left2
    show keitaro grin2 at left2
    show yoichi2_sleep at right2
    show yoichi2 annoyed4 at right2
    with move

    y "*pounces on Yoichi*"

    show yoichi2 angry1 at right2
    voice audio.yoichi_v_yuki3h1
    yi "H-Hey, Yuki…!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha! I just told her we’d all be taking a bath together, and she got really excited!"

    show yoichi2 confused3 at right2
    voice audio.yoichi_v_confused1
    yi "You really want to take a bath that much, Yuki?"

    show yuki lick at center
    voice audio.yuki_v_whimper1
    y "*licks Yoichi’s face*"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh3
    k "See? I told you! Haha!"

    show yoichi2 sigh1 at right2
    voice audio.yoichi_v_agree3b
    yi "*sigh* Fine. You guys win."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5d
    k "Great! I already turned on the heater in the bathroom, so we just have to get in! Haha!"

    show yoichi2 pout1 at right2
    voice audio.yoichi_v_apology5
    yi "You totally set me up, huh?"

    show keitaro playful2 at left2
    voice audio.keitaro_v_thinking5a
    k "Hmm? I don’t know what you’re talking about~!"
    k "Come on, Yuki~! Let’s get Daddy Yoichi stripped down!"

    show yuki happy at center
    voice audio.yuki_v_bark1
    y "*bark*"

    show yoichi2_sleep at p5_5
    show yoichi2 angry1 at p5_5
    show yuki_normal at p5_4
    show yuki normal at p5_4
    show keitaro_sleep at p5_3
    show keitaro playful2 at p5_3
    with move

    voice audio.yoichi_v_hey2
    yi "H-Hey! I can do it myself..! Hey!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom_day with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon_slow loop

    show keitaro_soap at left
    show keitaro talking2 at left
    show yoichi_soap at center
    show yoichi annoyed2 at center
    show yuki_normal at right
    show yuki normal at right
    voice audio.keitaro_v_laugh4
    k "And next thing I knew, you were running all over the mess hall screaming: \"PARTY, PARTY, PARTY!\""

    voice audio.yoichi_v_grr3
    yi "Grr… I don’t believe you…"

    show keitaro talking1 at left
    voice audio.keitaro_v_agree4b
    k "It’s true! You did it all last night while you were drunk!"

    show yoichi angry2 at center
    voice audio.yoichi_v_apology5
    yi "Hmph! I bet you’re just exaggerating! "

    show keitaro talking2 at left

    k "Hmm? Are you sure? I remember you told me last night that “other people just make excuses for when they’re drunk?”"

    show yoichi annoyed1 at center
    voice audio.yoichi_v_agree1
    yi "Yeah, yeah, I get what you’re trying to say… I’m never gonna drink that much again. Happy?"

    show keitaro relief1 at left
    voice audio.keitaro_v_hmph1
    k "You just had to do it anyway, didn’t you?"

    show yoichi annoyed3 at center
    voice audio.yoichi_v_annoyed2
    yi "Tch. You sure enjoying shoving this in my face."

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh2
    k "Haha! I learn from the best~"

    show yoichi angry3 at center
    voice audio.yoichi_v_whatever3
    yi "Whatever!"

    play sound splash
    hide yoichi_soap
    hide yoichi angry3
    show yoichi_naked at center
    show yoichi angry3 at center
    with flash

    show keitaro talking1 at left
    voice audio.keitaro_v_agree5a
    k "There we go~ Your hair is squeaky clean. You can rinse now~!"
    k "Okay, Yuki, it’s your turn~! Come here, girl~!"

    show yuki happy at right
    voice audio.yuki_v_bark2
    y "*happy bark*"

    show yuki_normal at center
    show yuki normal at center
    show yoichi_naked at right
    show yoichi angry3 at right
    with move

    hide yoichi_naked
    hide yoichi angry3
    show yoichi2_naked at right
    show yoichi2 talking4 at right
    voice audio.yoichi_v_thinking2
    yi "Let me help you with her at least."

    show keitaro talking2 at left
    voice audio.keitaro_v_oh4
    k "Oh, you can move around now?"

    show yoichi2 talking3 at right
    voice audio.yoichi_v_agree9c
    yi "Yeah, I think that medicine is finally kicking in."

    show keitaro surprised1 at left
    voice audio.keitaro_v_amazed2
    k "Wow, Yuki’s fur is so soft… And she isn’t that dirty either! Do you give her lots of baths?"

    show yoichi2 talking4 at right
    voice audio.yoichi_v_disagree3
    yi "Actually, no. She only takes a bath around once every 2 months."

    show keitaro surprised2 at left
    voice audio.keitaro_v_amazed1
    k "Wow! That’s surprising! I wonder why she’s so fluffy then…"

    show yoichi2 talking2 at right
    voice audio.yoichi_v_thinking2
    yi "Must be something to do with being a pure breed or something."

    show keitaro talking2 at left
    voice audio.keitaro_v_well1
    k "Well, that really doesn’t explain why she’s clean, though."
    k "Maybe Scoutmaster Yoshi bathes her regularly? He does go and check up on her all the time."

    show yoichi2 talking3 at right
    voice audio.yoichi_v_yeah1
    yi "Hmm… You’re probably right."

    show keitaro talking1 at left
    voice audio.keitaro_v_thinking2
    k "Scoutmaster Yoshi takes really good care of Yuki, huh? He seems to do a lot for her!"

    show yoichi2 talking1 at right

    yi "Yeah… he really does… I think he does more for her than I do…"
    yi "That guy always makes sure me and Yuki are both well taken care of… So, I guess I owe him a lot."

    $ shuffle_menu()
    $ working = False
    menu:
        yi "That guy always makes sure me and Yuki are both well taken care of… So, I guess I owe him a lot.{fast}"
        "You don't owe him anything.":
            $ working = True
            $ score_yoichi -= 2
            show keitaro talking2 at left
            voice audio.keitaro_v_well2
            k "You don’t owe him anything. Scoutmaster Yoshi is just doing his job."

            show yoichi2 confused3 at right
            voice audio.yoichi_v_confused1
            yi "What are you talking about?"

            show yoichi2 angry1 at right
            voice audio.yoichi_v_apology5
            yi "Of all people, you should know how much trouble it is to deal with me and Yuki."

            show keitaro worry3 at left
            voice audio.keitaro_v_aah2
            k "A-Ah… I just meant you don’t have to pay him anything back…"

            show keitaro talking2 at left
            voice audio.keitaro_v_thinking4c
            k "I’m sure Scoutmaster Yoshi did all of it without expecting anything in return…"

            show yoichi2 annoyed1 at right
            voice audio.yoichi_v_annoyed2
            yi "Psh. You can be really dumb sometimes."
        "You should stop causing trouble for him then.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro talking2 at left
            voice audio.keitaro_v_well2
            k "You should probably try and stop causing trouble for him then~"

            show yoichi2 talking1 at right

            yi "Yeah, I know, I know…"

            show yoichi2 talking4 at right
            voice audio.yoichi_v_thinking2
            yi "Handling Yuki and me is no joke after all."

            show keitaro worry1 at left
            voice audio.keitaro_v_sad3
            k "Aw, Yoichi. You know I didn’t mean it."

            show keitaro talking2 at left

            k "I’m sure Scoutmaster Yoshi did all of it without expecting anything in return…"

            show yoichi2 annoyed1 at right
            voice audio.yoichi_v_annoyed2
            yi "Psh. You make really weird jokes sometimes. "
        "It's nice to know you appreciate his efforts.":
            $ working = True
            $ score_yoichi += 1
            show keitaro compassion3 at left
            voice audio.keitaro_v_aww1
            k "Aww, Yoichi… I can’t believe I’m hearing these words from you right now!"

            voice audio.keitaro_v_laugh4
            k "It’s nice to know you appreciate Scoutmaster Yoshi’s efforts."

            show yoichi2 annoyed1 at right
            voice audio.yoichi_v_sarcastic1
            yi "Well, duh. I’m a troublemaker not an ungrateful jerk."

            show keitaro talking1 at left
            voice audio.keitaro_v_unsure2
            k "Then maybe you should let Scoutmaster Yoshi know how grateful you really are~"

            show yoichi2 angry1 at right
            voice audio.yoichi_v_apology5
            yi "There’s no way I could tell him something embarrassing like that now! "

            show yoichi2 angry3 at right
            voice audio.yoichi_v_apology5
            yi "Hmph. Y-You’re lucky I’m okay talking like this with you."

            show keitaro compassion2 at left
            k "{i}(It really feels good to know that Yoichi is comfortable telling me how he feels…){/i}"
            k "{i}(Back when we first met, he wouldn’t trust me with anything…){/i}"

            show keitaro relief2 at left
            k "{i}(I’m so proud seeing how far he’s come!){/i}"
        "You should tell that to Scoutmaster Yoshi.":
            $ working = True
            $ score_yoichi += 2
            show keitaro compassion3 at left
            voice audio.keitaro_v_aww1
            k "Aww, Yoichi… I can’t believe I’m hearing those words from you right now!"


            k "Why don’t you tell that to Scoutmaster Yoshi? Hearing you say that would make him so happy!"

            show yoichi2 talking1 at right
            voice audio.yoichi_v_confused1
            yi "Huh… I guess you’re right…"

            show yoichi2 talking3 at right
            voice audio.yoichi_v_conjunction1a1
            yi "It won’t hurt to tell that to him just this once. Handling Yuki and me is no joke after all."

            show keitaro compassion3 at left
            voice audio.keitaro_v_aww1
            k "Aww~ That’s so sweet, Yoichi!"

            show yoichi2 annoyed1 at right
            voice audio.yoichi_v_thinking3
            yi "That’s not happening anytime soon, though! There’s no way I could say something embarrassing like that in front of him now!"

            show yoichi2 angry3 at right
            voice audio.yoichi_v_apology5
            yi "Hmph. Y-You’re lucky I’m okay talking like this with you."

            show keitaro compassion2 at left
            k "{i}(It really feels good to know that Yoichi is comfortable telling me how he feels…){/i}"
            k "{i}(Back when we first met, he wouldn’t trust me with anything…){/i}"

            show keitaro relief2 at left
            k "{i}(I’m so proud seeing how far he’s come!){/i}"

    show yoichi2 talking1 at right
    voice audio.yoichi_v_soo1d
    yi "Anyway! That’s about enough wishy-washy for you, Yuki. Let’s go rinse you up."

    voice audio.yuki_v_bark1
    y "*happy bark*"

    hide yoichi2_naked
    hide yoichi2 talking1
    show yoichi_naked at right
    show yoichi grin1 at right
    voice audio.yoichi_v_takethis1
    yi "Take this!"

    play sound splash
    hide keitaro_soap
    hide keitaro relief2
    hide keitaro talking2
    show keitaro_naked at left
    show keitaro surprised2 at left
    voice audio.keitaro_v_panic3
    k "Wah!" with flash

    show yuki excited at center
    voice audio.yuki_v_bark2
    y "*bark* *bark*"

    show yoichi laugh2 at right
    voice audio.yoichi_v_happy1
    yi "Haha! You liked that, Yuki?"

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh1
    k "You can learn a thing or two from Yuki about taking baths, Yoichi~! Haha!"

    show yoichi annoyed2 at right
    voice audio.yoichi_v_annoyed2
    yi "Psh."

    show keitaro talking1 at left
    voice audio.keitaro_v_rush2
    k "Anyway! Let’s get dried up and dressed!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom_day with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon_slow loop

    show keitaro_undie at left
    show keitaro relief4 at left
    show yuki_normal at center
    show yuki normal at center
    show yoichi_undie at right
    show yoichi normal1 at right
    voice audio.keitaro_v_relief2
    k "Fwah~ There we go!"

    voice audio.yuki_v_bark3
    y "*bark*"

    show yoichi confused3 at right
    voice audio.yoichi_v_confused1
    yi "What’s that, Yuki? You wanna play outside next?"

    show yuki excited at center
    voice audio.yuki_v_bark2
    y "*bark* *bark*"

    show keitaro_undie at p6_4
    show keitaro relief4 at p6_4
    show yuki_normal at p6_5
    show yuki normal at p6_5
    show yoichi_undie at p6_6
    show yoichi confused3 at p6_6
    with move

    show hiro_sleep at p6_1
    show hiro normal1 at p6_1
    show hunter_sleep at p6_2
    show hunter normal1 at p6_2
    show natsumi_sleep at p6_3
    show natsumi surprised3 at p6_3
    voice audio.natsumi_v_surprised4c
    n "WAH! Why is Yuki in here?! "
    n "There’s fur everywhere! How are we supposed to take a bath in here, Yoichi?!"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_rage3
    yi "Oh shut it, Mr. Perfect. We took a bath just fine!"

    show hiro surprised1 at p6_1
    voice audio.hiro_v_laugh1
    hi "Whoa! Wolfboy took a bath?! Are you still drunk?! Hahaha!"

    show hunter talking1 at p6_2
    voice audio.hunter_v_thinking2
    hu "And it doesn’t seem like he has a hangover anymore either."

    show hiro talking1 at p6_1
    voice audio.hiro_v_conjunction1
    hi "Speaking of which! We got next to no sleep last night because of your sleep-talking, Wolfboy!"

    show natsumi sigh2 at p6_3
    voice audio.natsumi_v_sigh4
    n "*sigh* Yeah… And just when I thought he was done talking, he started snoring louder than ever…"

    show hunter laugh1 at p6_2
    voice audio.hunter_v_laugh2
    hu "Hehe, I guess Yoichi can’t handle his liquor~"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_annoyed2
    yi "Would you all stop complaining?! I’m sure I wasn’t that bad!"

    show hiro angry1 at p6_1
    voice audio.hiro_v_sarcastic2
    hi "Really? You throwing up on my costume after we arm-wrestled wasn’t ‘that bad?’"

    show natsumi talking4 at p6_3
    voice audio.natsumi_v_agree3a
    n "And then Sir Aiden and I had to drag you back here to stop you from flipping tables over… "

    show yoichi panic2 at p6_6
    voice audio.yoichi_v_confused1
    yi "W-Wha…! There’s no way that’s true! I call bullshit!!"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_keitaro11
    yi "Hey, Keitaro! These dorks just made that up, right?!"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "Hey, Keitaro! These dorks just made that up, right?!{fast}"
        "Yeah, I guess?":
            $ working = True
            $ score_yoichi += 1
            hide keitaro_undie
            hide keitaro relief4
            show keitaro2_undie at p6_4
            show keitaro2 awkward1 at p6_4
            voice audio.keitaro_v_question1
            k "Yeah, I guess?"

            show yoichi angry3 at p6_6
            voice audio.yoichi_v_apology5
            yi "You’re lying…"
        "Don't worry. We're the only ones who saw it.":
            $ working = True
            hide keitaro_undie
            hide keitaro relief4
            show keitaro2_undie at p6_4
            show keitaro2 awkward1 at p6_4
            voice audio.keitaro_v_dontworry1
            k "Don’t worry, Yoichi! It’s just us who saw i- "
        "They're telling the truth.":
            $ working = True
            hide keitaro_undie
            hide keitaro relief4
            show keitaro2_undie at p6_4
            show keitaro2 awkward1 at p6_4
            voice audio.keitaro_v_well2
            k "Well… I’m afraid they’re actually telling the tru-"
        "You sure you don't remember?":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro_undie
            hide keitaro relief4
            show keitaro2_undie at p6_4
            show keitaro2 worry1 at p6_4

            k "You sure you don’t remember?"

            show yoichi annoyed1 at p6_6
            voice audio.yoichi_v_annoyed2
            yi "What’s there to remember? I just got a little tipsy is all."

            show keitaro2 awkward1 at p6_4
            voice audio.keitaro_v_well1
            k "It was more than that, Yoichi. You were totally wasted. "

    hide yoichi_undie
    hide yoichi annoyed1
    hide yoichi angry1
    hide yoichi angry3
    show yoichi_undie_blush2 at p6_6
    show yoichi angry1 at p6_6
    voice audio.yoichi_v_angry4b
    yi "FUCK!!" with vpunch

    show hunter talking1 at p6_2
    voice audio.hunter_v_thinking1
    hu "On the brighter side, you had fun at least... right?"

    show yoichi angry2 at p6_6
    voice audio.yoichi_v_unsure1
    yi "Not at all! I can’t even remember one goddamn thing!"

    show yoichi angry6 at p6_6
    voice audio.yoichi_v_argh1
    yi "GAH! Everyone’s gonna think I’m a laughing stock now!" with vpunch

    hide keitaro2_undie
    hide keitaro2 awkward1
    show keitaro_undie at p6_4
    show keitaro laugh2 at p6_4
    voice audio.keitaro_v_laugh2
    k "Haha. Don’t worry, Yoichi. We're the only ones who saw it…"

    hide yoichi_undie_blush2
    hide yoichi angry6
    show yoichi2_undie at p6_6
    show yoichi2 sigh1 at p6_6
    voice audio.yoichi_v_sigh3
    yi "*sigh* That doesn’t make me feel any better…"

    show hiro playful1 at p6_1
    voice audio.hiro_v_boastful3a
    hi "Thanks for testing alcohol out for me, Wolfboy! Now, I know better than to become a booze hound like you."

    hide yoichi2_undie
    hide yoichi2 sigh1
    show yoichi_undie at p6_6
    show yoichi angry1 at p6_6
    voice audio.yoichi_v_rage2
    yi "S-Shut up, Torch-head…"

    show natsumi talking4 at p6_3
    voice audio.natsumi_v_conjunction1
    n "Anyway! That doesn’t change the fact that you got our bathroom covered in Yuki’s fur! You know you could’ve given her a bath outside!"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_grr3
    yi "Why are you yelling at me again? It was Keitaro’s idea in the first place!"

    show keitaro worry1 at p6_4
    voice audio.keitaro_v_conjunction2c
    k "A-Actually, he’s right… It was me who brought Yuki in here… I’m sorry. I’ll help clean up the mess later!"

    show natsumi talking2 at p6_3
    voice audio.natsumi_v_isee2
    n "O-Oh, I see…"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_hey2
    yi "Hey! How come you never get angry at Keitaro, Mr. Perfect?!"

    show natsumi talking3 at p6_3
    voice audio.natsumi_v_unsure2
    n "W-Well, this is the first time Keitaro has done something that I can complain about. I think he can get off with just a warning for now~"

    hide yoichi_undie
    hide yoichi angry1
    show yoichi2_undie at p6_6
    show yoichi2 talking4 at p6_6
    voice audio.yoichi_v_whatever2
    yi "Ugh. Whatever."

    show keitaro awkward1 at p6_4
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway, we just finished with our bath. You guys can use the bathroom now! We still have to walk Yuki outside! "

    show keitaro compassion2 at p6_4
    k "I’ll clean up the bathroom later, okay Natsumi?"

    show natsumi talking1 at p6_3
    voice audio.natsumi_v_agree5a
    n "Ah, s-sure."

    show hunter smile1 at p6_2
    voice audio.hunter_v_agree3a1
    hu "Have fun with Yuki today, you guys."

    show keitaro talking1 at p6_4
    voice audio.keitaro_v_goodbye3
    k "Bye~!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show yoichi_camp at left
    show yoichi talking2 at left
    show yuki_normal at center
    show yuki whimper at center
    show keitaro_camp at right
    show keitaro normal1 at right
    voice audio.yoichi_v_yuki1a
    yi "Yuki, now that you’re squeaky clean, don’t go rolling around in the dirt. You got that?"

    voice audio.yuki_v_whimper2
    y "*whimpers*"

    show yoichi confused1 at left
    voice audio.yoichi_v_confused1
    yi "Oh, what is it, Yuki? "

    show yuki normal at center
    voice audio.yuki_v_whimper1
    y "*bark* *pant*"

    show yoichi talking2 at left
    voice audio.yoichi_v_compassion2d1
    yi "You need a potty break, girl? Okay! Come on, let’s go for a walk~"

    show keitaro talking2 at right
    voice audio.keitaro_v_oh1
    k "Want me to come with you two, Yoichi?"

    show yoichi talking4 at left
    voice audio.yoichi_v_disagree2
    yi "Nah, you can just relax here for a few minutes~ We won’t be gone long!"

    show keitaro talking2 at right
    voice audio.keitaro_v_agree5a
    k "Okay!"

    show yoichi talking2 at left
    voice audio.yoichi_v_rush4d
    yi "Come on, Yuki~ Let’s go~"

    voice audio.yuki_v_bark1
    y "*bark*"

    hide yoichi_camp
    hide yoichi talking2
    hide yuki_normal
    hide yuki normal
    with dissolve

    show keitaro_camp at right2
    show keitaro talking2 at right2
    with move

    show yoshinori_camp at left2
    show yoshinori talking1 at left2
    with dissolve

    voice audio.yoshinori_v_goodmorning1a
    yo "Oh, good morning, Keitaro! "

    show keitaro talking2 at right2
    voice audio.keitaro_v_yoshinori1
    k "Good morning, Scoutmaster Yoshi!"

    show yoshinori confused3 at left2
    voice audio.yoshinori_v_thinking1
    yo "What are you doing here? I’m surprised Yoichi and Yuki aren’t around."

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh4
    k "Oh, they’ll be right back, sir! Yoichi just took Yuki on a quick potty break."

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_agree6e
    yo "Ah, alright. Well, I’m here to give Yuki her daily vitamins as well."

    show keitaro confused1 at right2
    voice audio.keitaro_v_surprised6
    k "What are those for, sir?"

    show yoshinori talking1 at left2
    voice audio.yoshinori_v_laugh2
    yo "They’re to keep Yuki healthy! She may be suffering from some vitamin deficiencies while she’s pregnant, so the vet advised us to have her take them daily."

    show keitaro talking2 at right2
    voice audio.keitaro_v_isee1
    k "Oh, I see…!"

    show yoshinori talking3 at left2
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, Keitaro. While we have a moment alone, I wanted to thank you."

    show keitaro surprised1 at right2
    voice audio.keitaro_v_surprised2
    k "E-Eh? But why, Scoutmaster Yoshi?"

    voice audio.yoshinori_v_conjunction8e
    yo "For taking care of Yoichi. "
    yo "I know I struggle to understand him sometimes, but for you, it just seems to come so naturally."

    show yoshinori talking5 at left2
    voice audio.yoshinori_v_conjunction3a
    yo "For the longest time, Yoichi felt abandoned and only ever seemed to trust Yuki."

    voice audio.yoshinori_v_but1
    yo "But then you came along and softened his heart! That’s something I’d always hoped to achieve!"

    show yoshinori compassion1 at left2
    voice audio.yoshinori_v_impressed2
    yo "You have truly done an amazing thing with him, Keitaro."

    show keitaro compassion3 at right2
    voice audio.keitaro_v_well2
    k "W-Well, I really haven't done that much, sir... I'm just glad that Yoichi is starting to see me as someone he can trust!"

    show yoshinori compassion1 at left2
    voice audio.yoshinori_v_conjunction4a
    yo "I’d say he already sees you as a part of his family now too, Keitaro. You and Yuki are both extremely special to him."

    show keitaro compassion2 at right2
    k "{i}(Scoutmaster Yoshi really thought that I meant that much to Yoichi...){/i}"
    k "{i}(As much as I wanted to be a part of Yoichi's family, there were still certain things I didn't know about him.){/i}"
    k "{i}(I knew Yoichi told me about his past a few weeks ago, but there were still a lot of questions in my head...){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(I knew Yoichi told me about his past a few weeks ago, but there were still a lot of questions in my head...){fast}{/i}"
        "Why did Yoichi live on the streets before?":
            $ working = True
            $ score_yoichi += 1
            hide keitaro_camp
            hide keitaro compassion2
            show keitaro2_camp at right2
            show keitaro2 confused3 at right2
            voice audio.keitaro_vsy11_line1c
            k "I’ve been wondering, Scoutmaster Yoshi…"

            show keitaro2 thinking3 at right2
            voice audio.keitaro_vsy11_line2c
            k "Yoichi mentioned before that he was living in the streets when you met him…"

            hide keitaro2_camp
            hide keitaro2 thinking3
            show keitaro_camp at right2
            show keitaro confused3 at right2
            voice audio.keitaro_vsy11_line3c
            k "Why was he there in first place…?"

            show yoshinori surprised1 at left2
            voice audio.yoshinori_vsy11_line1a
            yo "O-Oh, Keitaro…! I’m surprised Yoichi told you all of that!"

            show yoshinori talking5 at left2
            voice audio.yoshinori_vsy11_line2a
            yo "But unfortunately, Keitaro… I believe only Yoichi has the right to answer that question of yours."

            show keitaro serious1 at right2
            voice audio.keitaro_vsy11_line4a
            k "Ah… I see…"

            show yoshinori talking2 at left2
            voice audio.yoshinori_vsy11_line3a
            yo "What I can tell you is that Yoichi trusts you enough to have opened up and told you what you know so far."
        "Where is Yoichi's real family?":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro_camp
            hide keitaro compassion2
            show keitaro2_camp at right2
            show keitaro2 confused3 at right2
            voice audio.keitaro_vsy11_line1b
            k "I’ve been wondering, Scoutmaster Yoshi…"

            show keitaro2 thinking3 at right2
            voice audio.keitaro_vsy11_line2b
            k "Yoichi mentioned before that he was living in the streets when you met him…"

            show keitaro2 confused3 at right2
            voice audio.keitaro_vsy11_line3b
            k "Where is Yoichi’s real family…?"

            show yoshinori surprised1 at left2
            voice audio.yoshinori_vsy11_line1a
            yo "O-Oh, Keitaro…! I’m surprised Yoichi told you all of that!"

            show yoshinori talking5 at left2
            voice audio.yoshinori_vsy11_line2a
            yo "But unfortunately, Keitaro… I believe only Yoichi has the right to answer that question of yours."

            hide keitaro2_camp
            hide keitaro2 confused3
            show keitaro_camp at right2
            show keitaro serious1 at right2
            voice audio.keitaro_vsy11_line4a
            k "Ah… I see…"

            show yoshinori talking2 at left2
            voice audio.yoshinori_vsy11_line3a
            yo "What I can tell you is that Yoichi trusts you enough to have opened up and told you what you know so far."
        "Did Yoichi run away from home?":
            $ working = True
            $ score_yoichi -= 2
            hide keitaro_camp
            hide keitaro compassion2
            show keitaro2_camp at right2
            show keitaro2 confused3 at right2
            voice audio.keitaro_vsy11_line1a
            k "I’ve been wondering, Scoutmaster Yoshi…"

            show keitaro2 thinking3 at right2
            voice audio.keitaro_vsy11_line2a
            k "Yoichi mentioned before that he was living in the streets when you met him…"

            hide keitaro2_camp
            hide keitaro2 thinking3
            show keitaro_camp at right2
            show keitaro confused3 at right2
            voice audio.keitaro_vsy11_line3a
            k "Did he… run away from home?"

            show yoshinori surprised1 at left2
            voice audio.yoshinori_vsy11_line1a
            yo "O-Oh, Keitaro…! I’m surprised Yoichi told you all of that!"

            show yoshinori talking5 at left2
            voice audio.yoshinori_vsy11_line2a
            yo "But unfortunately, Keitaro… I believe only Yoichi has the right to answer that question of yours."

            show keitaro serious1 at right2
            voice audio.keitaro_vsy11_line4a
            k "Ah… I see…"

            show yoshinori talking2 at left2
            voice audio.yoshinori_vsy11_line3a
            yo "What I can tell you is that Yoichi trusts you enough to have opened up and told you what you know so far."
        "How exactly did you meet Yoichi?":
            $ working = True
            $ score_yoichi += 2
            hide keitaro_camp
            hide keitaro compassion2
            show keitaro2_camp at right2
            show keitaro2 confused3 at right2
            voice audio.keitaro_vsy11_line1d
            k "I’ve been wondering, Scoutmaster Yoshi…"

            show keitaro2 thinking3 at right2
            voice audio.keitaro_vsy11_line2d
            k "Yoichi mentioned before that he was living in the streets when you met him…"

            show keitaro2 confused3 at right2
            voice audio.keitaro_vsy11_line3d
            k "He also told me that’s where he met Yuki. "

            show yoshinori amazed1 at left2
            voice audio.yoshinori_vsy11_line1d
            yo "Wow! I’m surprised Yoichi told you all of that! "

            show yoshinori talking3 at left2
            voice audio.yoshinori_vsy11_line2d
            yo "But what Yoichi told you was true – I still remember it like it was just yesterday… "

            show yoshinori talking6 at left2
            voice audio.yoshinori_vsy11_line3d
            yo "As a child, Yoichi was quite the rascal, even more mischievous than he is today, if you can believe."

            hide keitaro2_camp
            hide keitaro2 confused3
            show keitaro_camp at right2
            show keitaro talking2 at right2
            voice audio.keitaro_vsy11_line4d
            k "Oh… How exactly did you meet Yoichi, Scoutmaster Yoshi?"

            show yoshinori talking5 at left2
            voice audio.yoshinori_vsy11_line4d
            yo "I found him in the streets one day, all grimy and begging for food…"

            voice audio.yoshinori_vsy11_line5d
            yo "Little did I know that he was trying to distract me, and Yuki was sneaking up behind me to snag my wallet!"

            show yoshinori smile1 at left2
            voice audio.yoshinori_vsy11_line6d
            yo "I managed to catch the two of them in the act, but instead of ratting him out, I decided to invite him to come stay at Camp Buddy."

            show keitaro compassion3 at right2
            voice audio.keitaro_vsy11_line5d
            k "That was really selfless of you, Scoutmaster Yoshi…"

            hide yoshinori_camp
            hide yoshinori smile1
            show yoshinori2_camp at left2
            show yoshinori2 sad6 at left2
            voice audio.yoshinori_vsy11_line7d
            yo "Seeing how helpless Yoichi was then… I knew I couldn’t turn my back on him. Especially knowing that I could really help him."

            show yoshinori2 worry1 at left2
            voice audio.yoshinori_vsy11_line8d
            yo "Yoichi kept rejecting my offer until I convinced him that not only could he get in serious trouble, he was also putting his dog in danger living the way that he did."

            voice audio.yoshinori_vsy11_line9d
            yo "In his eyes, I saw just how much he loved his dog, and I believe that was the main reason he agreed. Ever since then, he’s been here in camp with Yuki and me!"

            show keitaro talking1 at right2
            voice audio.keitaro_vsy11_line6d
            k "T-Thank you so much for telling me all this, Scoutmaster Yoshi…!"

            hide yoshinori2_camp
            hide yoshinori2 worry1
            show yoshinori_camp at left2
            show yoshinori talking1 at left2
            voice audio.yoshinori_vsy11_line10d
            yo "It’s no problem, Keitaro. I’m sure there are still a lot of things about Yoichi you are curious about."

            voice audio.yoshinori_vsy11_line11d
            yo "But I can see how much you respect his privacy by not forcing him to tell you about his past all at once."

            show keitaro panic2 at right2
            voice audio.keitaro_vsy11_line7d
            k "A-Ah! Scoutmaster Yoshi… How did you know I was…"

            show yoshinori talking2 at left2
            voice audio.yoshinori_vsy11_line12d
            yo "Well… if I was in your shoes, I would be really curious too."

            voice audio.yoshinori_vsy11_line13d
            yo "But here’s what I can tell you – Yoichi trusts you enough to have opened up and told you what you know so far."
    show yoshinori talking1 at left2
    voice audio.yoshinori_vsy11_line14
    yo "And knowing he sees you as such an important person in his life, I believe you will know everything there is to know about him soon enough."

    show yoshinori talking2 at left2
    voice audio.yoshinori_vsy11_line15
    yo "So, please be patient with him until that time comes."

    show keitaro talking1 at right2
    voice audio.keitaro_vsy11_line8
    k "I understand, Scoutmaster Yoshi…!"

    show yoshinori talking1 at left2
    voice audio.yoshinori_vsy11_line16
    yo "I know I’ve told you this several times already, but thank you for everything you’ve done for Yoichi!"

    voice audio.yoshinori_vsy11_line17
    yo "Yoichi has shown so much improvement in such a short time – he’s coming to activities, listening to his superiors, and getting along with other campers!"

    show yoshinori smile1 at left2
    voice audio.yoshinori_vsy11_line18
    yo "You are, without a doubt, the biggest reason for all these great changes in him."

    show keitaro excited2 at right2
    voice audio.keitaro_vsy11_line9
    k "T-Thank you, Scoutmaster Yoshi. That’s really flattering…"

    show yoshinori excited1 at left2
    voice audio.yoshinori_vsy11_line19
    yo "Just promise to keep looking after him, alright?"

    show keitaro talking1 at right2
    voice audio.keitaro_vsy11_line10
    k "I will, Scoutmaster Yoshi! You can count on me!"

    show yoshinori talking3 at left2
    voice audio.yoshinori_vsy11_line20
    yo "Thanks, Keitaro! I know I can trust you. "

    show yoshinori_camp at p4_1
    show yoshinori talking3 at p4_1
    show keitaro_camp at p4_2
    show keitaro talking1 at p4_2
    with move

    show yoichi2_camp at p4_3
    show yoichi2 talking1 at p4_3
    show yuki_normal at p4_4
    show yuki normal at p4_4
    with dissolve

    voice audio.yoichi_v_hey1
    yi "I'm back- Oh. What are you doing here, Sheriff Brokeback?"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_greeting2
    k "O-Oh, welcome back, Yoichi! Scoutmaster Yoshi was just here to give Yuki her vitamins this morning!"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_agree3a
    yo "That's right! Come here, girl!"

    voice audio.yuki_v_bark1
    y "*bark*"

    show yuki_normal at p4_2
    show yuki normal at p4_2
    show keitaro_camp at p4_3
    show keitaro talking2 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 talking1 at p4_4
    with move

    show yoshinori smile1 at p4_1
    voice audio.yoshinori_v_laugh2
    yo "That's a good girl!"
    yo "Now that that's taken care of, I'll be heading back to the office now! I have a lot to do today!"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_conjunction4a
    yo "I woke up late from the party, and there's tons of applications to the camp to sort through!"

    show keitaro amazed2 at p4_3
    voice audio.keitaro_v_amazed1
    k "Wow! There’s really that many who pre-registered, sir?"

    show yoshinori laugh2 at p4_1
    voice audio.yoshinori_v_laugh1
    yo "Haha, yes! The campaign was so successful that we’ve already received an unprecedented amount of applicants for next year’s batch!"
    yo "I have to go and sort the applications to make sure that all of them are ready to be processed by Sir Goro!"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_oh3
    k "Oh! I can help you with that, Scoutmaster Yoshi!"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_agree2a
    yo "Sure thing! That would save me a lot of time!"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_yoichi1
    k "How about you, Yoichi? Are you up for it too?"

    show yoichi2 angry3 at p4_4
    voice audio.yoichi_v_agree2
    yi "Yeah, sure. Whatever… I don’t have anything to do today anyway. "

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_impressed2
    yo "Aww, it’s so nice to hear Yoichi agreeing to do chores!"

    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "You saying that makes me not want to help anymore."

    show yoshinori thinking1 at p4_1
    voice audio.yoshinori_v_thinking1
    yo "How about this? I can let Yuki tag along with us inside the office too! Would you like that, Yoichi?"

    show yoichi2 talking1 at p4_4
    voice audio.yoichi_v_conjunction1a1
    yi "W-Well… yeah… of course…"

    show yoshinori talking2 at p4_1
    voice audio.yoshinori_v_agree6c
    yo "Alright! It’s decided then! Let’s head to the office!"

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

    show yuki_normal at p5_1
    show yuki normal at p5_1
    show yoichi2_camp at p5_2
    show yoichi2 tired1 at p5_2
    show keitaro_camp at p4_3
    show keitaro amazed1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori normal1 at p4_4
    voice audio.keitaro_v_amazed1
    k "Wow, it’s been hours and we’ve only gone through the first stack of letters…"

    show keitaro talking2 at p4_3
    k "There’s still so much more to check…"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_agree3a
    yo "We also have a large number of emails, too!"

    show keitaro confused3 at p4_3
    voice audio.keitaro_v_thinking5a
    k "H-How did you plan on doing all of this by yourself, sir?"

    show keitaro laugh2 at p4_3
    voice audio.keitaro_v_laugh4
    k "It seems like you’ll need a new scoutmaster just to help handle all the new campers! "

    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "Haha! Well, I wouldn’t mind hiring someone else – especially if they’re as reliable as Aiden!"

    play sound doorknock
    show yoshinori surprised1 at p4_4
    voice audio.yoshinori_v_surprised4a
    yo "Ah! Come in!"

    show yuki_normal at p7_1d
    show yuki normal at p7_1d
    show yoichi2_camp at p7_2d
    show yoichi2 tired1 at p7_2d
    show keitaro_camp at p7_3d
    show keitaro laugh2 at p7_3d
    show yoshinori_camp at p7_4d
    show yoshinori surprised1 at p7_4d
    with move

    show hiro_camp at p7_5d
    show hiro normal1 at p7_5d
    show natsumi_camp at p7_6d
    show natsumi talking4 at p7_6d
    show hunter_camp at p7_7d
    show hunter smile1 at p7_7d
    with dissolve

    voice audio.natsumi_v_surprised1
    n "Oh! Good evening, Scoutmaster Yoshi! We were just looking for-"

    show hiro talking1 at p7_5d
    voice audio.hiro_v_sooo1
    hi "So, this is where you two have been! We haven’t seen you guys at all since this morning – Bro-Aiden just happened to mention that you guys might be in here."

    show hunter talking1 at p7_7d
    voice audio.hunter_v_thinking2
    hu "It looks like you guys are busy, though."

    show keitaro talking1 at p7_3d
    voice audio.keitaro_v_greeting1
    k "Oh, hey guys! Scoutmaster Yoshi had a bunch of applications for new campers he needed to go through, and Yoichi and I agreed to help! "

    show hunter amazed1 at p7_7d
    voice audio.hunter_v_amazed3
    hu "Wow… All of these are applications? There’s a lot… "
    hu "The campaign really was successful, wasn’t it?"

    show yoshinori grin1 at p7_4d
    voice audio.yoshinori_v_agree2b
    yo "Of course it was, Hunter! Those posters your group made really had people curious and excited!"

    show hunter laugh2 at p7_7d
    voice audio.hunter_v_laugh2
    hu "Hehe, I’m sure everyone’s part helped a lot!"

    show yoshinori talking1 at p7_4d
    voice audio.yoshinori_v_amazed2
    yo "And I think Natsumi’s tour video was on the ‘Trending List’ in social media! I think that drew in a lot of attention too."

    show natsumi panic2 at p7_6d
    voice audio.natsumi_v_panic2
    n "A-Ahh… That video was really embarrassing… but at least it garnered a lot of attention."

    show yoshinori talking2 at p7_4d
    voice audio.yoshinori_v_conjunction4a
    yo "Actually, some of the letters are asking if we plan on continuing cookies sales every year!"
    yo "I guess all of your hard work with those sweet treats really drew people in, Hiro!"

    show hiro compassion2 at p7_5d
    voice audio.hiro_v_sad3
    hi "Aww~ I’m flattered, sir! But I couldn’t have done it without Bro-Aiden’s help!"

    show keitaro excited1 at p7_3d
    voice audio.keitaro_v_happy3
    k "Everyone did their job so well!~ I guess Camp Buddy really is going to be much bigger next year!"

    show yoshinori talking1 at p7_4d
    voice audio.yoshinori_v_agree1b
    yo "Absolutely! I’m really considering hiring new scoutmasters for next semester too! "

    show hiro talking1 at p7_5d
    voice audio.hiro_v_conjunction1
    hi "By the way, how much do you guys have left to check here? It doesn’t look like you’ve gone through even half the applications…"

    show hiro angry3 at p7_5d
    voice audio.hiro_v_hmph2
    hi "And Wolfboy over there is just sleeping. "

    show hiro_camp at p7_3d
    show hiro angry1 at p7_3d
    show keitaro_camp at p7_4d
    show keitaro excited1 at p7_4d
    show yoshinori_camp at p7_5d
    show yoshinori talking1 at p7_5d
    with move

    voice audio.hiro_v_hey2
    hi "HEY! WOLFBOY! WAKE UP!" with vpunch

    hide yoichi2_camp
    hide yoichi2 tired1
    show yoichi_camp at p7_2d
    show yoichi panic1 at p7_2d
    voice audio.yoichi_v_what3
    yi "W-What?! Huh?!"

    show hiro annoyed2 at p7_3d
    voice audio.hiro_v_unimpressed2
    hi "Seriously, Wolfboy? Scoutmaster Yoshi and Keitaro are working hard on these applications, and you’re just sleeping with Yuki?!"

    show yoichi annoyed4 at p7_2d
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh! I can’t help it! This is so freaking boring!"

    voice audio.yuki_v_bark1
    y "*bark*"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p7_2d
    show yoichi2 angry3 at p7_2d
    voice audio.yoichi_v_confident5c2
    yi "See? Even Yuki thinks so!"
    yi "Just wake me if anything interesting happens – like if someone sent in some prank mail or something."

    show hiro annoyed3 at p7_3d
    voice audio.hiro_v_hmph2
    hi "Hmph! You’re no help at all, Wolfboy!"

    show yoshinori laugh2 at p7_5d
    voice audio.yoshinori_v_laugh1
    yo "On the contrary, Hiro, Yoichi here has actually helped us check some letters already! He eventually lost interest after an hour though, haha!"

    show yoichi2 playful3 at p7_2d
    voice audio.yoichi_v_hah2
    yi "Ha! In your face, Torch-head!"

    show hiro angry5 at p7_3d
    voice audio.hiro_v_hmph2
    hi "Hmph! That was only half of a compliment, dummy!"

    show natsumi talking1 at p7_6d
    voice audio.natsumi_v_idea1
    n "I just had an idea…! Hunter, Hiro, why don’t we help them check the remaining applications? I’ve already finished my chores for the day, after all!"

    show hunter talking1 at p7_7d
    voice audio.hunter_v_agree3c1
    hu "I don’t mind. I’m sure we can finish everything before nighttime if we all work together!"

    show hiro talking2 at p7_3d
    voice audio.hiro_v_agree4c
    hi "Yeah! Lemme show Wolfboy here how to actually help~!"

    show yoichi2 angry3 at p7_2d
    voice audio.yoichi_v_whatever3
    yi "Whatever, Torch-head. I’m busy cuddling with Yuki over here, anyways~"

    show yoshinori talking1 at p7_5d
    voice audio.yoshinori_v_agree6e
    yo "Sure thing, boys! We could use a few more helping hands anyway!"
    yo "I knew I could count on my best campers! "

    scene cg black with fade
    k "{i}With everyone’s help, we were able to speed through checking all of the applications and finish just after the sun had set.{/i}"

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

    scene bg_office_night_lightson with fade
    $ location = location_office
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music summer_beetle_slow loop
    play bgsound night loop

    show yuki_normal at p7_1d
    show yuki normal at p7_1d
    show yoichi_camp at p7_2d
    show yoichi normal1 at p7_2d
    show hiro_camp at p7_3d
    show hiro relief3 at p7_3d
    show keitaro_camp at p7_4d
    show keitaro normal1 at p7_4d
    show yoshinori_camp at p7_5d
    show yoshinori normal1 at p7_5d
    show natsumi_camp at p7_6d
    show natsumi normal1 at p7_6d
    show hunter_camp at p7_7d
    show hunter normal1 at p7_7d
    voice audio.hiro_v_relief4
    hi "Fwah! Finally, it’s done! There were so many applications…"

    show hunter sigh1 at p7_7d
    voice audio.hunter_v_agree1a
    hu "Yeah… I feel dizzy after reading through all those letters…"

    show natsumi relief5 at p7_6d
    voice audio.natsumi_v_relief2
    n "But doesn't it feel great to have accomplished such a large task? I love completing work like this!"

    show yoshinori talking1 at p7_5d
    voice audio.yoshinori_v_impressed2
    yo "Great work today, everyone! Thanks to all of you, we managed to finish checking all these pre-registration forms! It looks like we’ll have quite the full summer semester next season!"

    show keitaro talking2 at p7_4d
    voice audio.keitaro_v_yessir1a
    k "Of course, sir! We’re just happy to know that so many people are interested!"

    show yoshinori talking3 at p7_5d
    voice audio.yoshinori_v_gratitude1
    yo "As a little reward for all your help today, why don’t we head over to the mess hall? I’ll have Aiden scoop us all some ice cream! "

    show hiro amazed1 at p7_3d
    voice audio.hiro_v_amazed2
    hi "WOW! Ice cream sounds amazing!"

    show hunter excited1 at p7_7d
    voice audio.hunter_v_agree4b2
    hu "Yeah! A treat after all of that sounds great! "

    show natsumi talking2 at p7_6d
    voice audio.natsumi_v_gratitude2
    n "Thank you, Scoutmaster Yoshi!"

    show yoshinori talking2 at p7_5d
    voice audio.yoshinori_v_agree6e
    yo "Alright, everyone. Let’s go!"

    hide yoshinori_camp
    hide yoshinori talking2
    hide natsumi_camp
    hide natsumi talking2
    hide hunter_camp
    hide hunter excited1
    hide hiro_camp
    hide hiro amazed1
    with dissolve

    show yuki_normal at left
    show yuki normal at left
    show yoichi_camp at center
    show yoichi normal1 at center
    show keitaro_camp at right
    show keitaro talking2 at right
    with move

    voice audio.keitaro_v_yoichi5
    k "Yoichi? Are you coming? It’s ice-cream time!"

    show yoichi talking1 at center
    voice audio.yoichi_v_agree9a1
    yi "Yeah, lemme just drop Yuki off at her dog house first – she seems like she’s getting tired."

    show keitaro talking1 at right
    voice audio.keitaro_v_oh3
    k "Oh, sure! I’ll come with you!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsite_night_lightsoff with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop
    play bgsound night loop

    show keitaro_camp at left
    show keitaro compassion3 at left
    show yoichi_camp at center
    show yoichi smile1 at center
    show yuki_normal at right
    show yuki whimper at right
    voice audio.keitaro_v_laugh4
    k "It was nice getting to spend the whole day with Yuki today~ "

    show yoichi talking3 at center
    voice audio.yoichi_v_agree9c
    yi "Yeah, it’s been forever since she’s been able to be with me like this all day…"

    voice audio.yuki_v_whimper2
    y "*whimper*"

    show yoichi confused3 at center
    voice audio.yoichi_v_confused1
    yi "You must be exhausted huh, Yuki?"

    show yuki_normal at right3
    show yuki lick at right3
    with move

    voice audio.yuki_v_whimper1
    y "*lick*"

    show yoichi laugh1 at center
    voice audio.yoichi_v_happy1
    yi "Haha! What’s up with you, Yuki? You’re being extra clingy today!"

    show keitaro compassion2 at left
    voice audio.keitaro_v_aww2
    k "Aww~ It looks like she’s thanking you for hanging out with her all day~"

    show yoichi grin1 at center
    voice audio.yoichi_v_compassion2c2
    yi "You were so good today, Yuki! Who’s a good girl? You are!"

    show yuki happy at right3
    voice audio.yuki_v_bark3
    y "*bark*"

    show yoichi_camp at right3
    show yoichi smile3 at right3
    with move

    show yoichi_camp at center
    show yoichi smile3 at center
    with move

    yi "*hugs Yuki*"

    show yoichi smile2 at center
    voice audio.yoichi_v_happy2
    yi "Ahh~ You smell so nice thanks to your bath earlier! We really spoiled you today, huh?"

    show keitaro relief4 at left
    voice audio.keitaro_v_well1
    k "Well, she needs to be pampered! She’s gonna be a mother soon after all! Haha!"

    show yoichi excited1 at center
    voice audio.yoichi_v_agree9c
    yi "Oh yeah~! I’m so excited for the pups! I’ll learn how to take care of them right and keep them safe for sure! "

    show yoichi playful1 at center
    voice audio.yoichi_v_hehe1
    yi "I’ll teach them lots of tricks too, just like how I taught you, Yuki!"

    show yuki_normal at left3
    show yuki happy at left3
    show yoichi_camp at right
    show yoichi playful1 at right
    with move

    voice audio.yuki_v_bark1
    y "*bark*"

    show yoichi talking2 at right
    voice audio.yoichi_v_yuki3h1
    yi "Yeah, yeah, Yuki! We’ll let Keitaro take care of the puppies too!"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "Yeah, yeah, Yuki! We’ll let Keitaro take care of the puppies too!{fast}"
        "I bet they're as wild as Yuki!":
            $ working = True
            $ score_yoichi -= 1
            show keitaro laugh2 at left
            voice audio.keitaro_v_laugh4
            k "I bet they’ll be just as wild as their mother, haha!"

            hide yoichi_camp
            hide yoichi playful1
            show yoichi2_camp at right
            show yoichi2 annoyed2 at right
            voice audio.yoichi_v_annoyed2
            yi "Psh. Yuki’s not that wild."

            hide yoichi2_camp
            hide yoichi2 annoyed2
            show yoichi_camp at right
            show yoichi confident3 at right
            voice audio.yoichi_v_hah1
            yi "Yuki's pups are just gonna be a bunch of smaller Yukis anyway. I can handle anything they dish out!"
        "Yuki's going to make a great mother!":
            $ working = True
            $ score_yoichi += 1
            show keitaro grin1 at left
            voice audio.keitaro_v_laugh4
            k "I’m sure Yuki will make an amazing mother."

            show yoichi playful3 at right
            voice audio.yoichi_v_hah2
            yi "Hah! Of course she will! I did raise her myself!"

            y "*bark*"

            show yoichi confident2 at right
            voice audio.yoichi_v_agree7a
            yi "I know, right Yuki?"

            show keitaro talking1 at left
            voice audio.keitaro_v_agree3
            k "Of course, Yoichi! And if there’s anyone who can take care of Yuki’s pups, it’s you."

            show yoichi smile3 at right
            voice audio.yoichi_v_relief1
            yi "I’m really gonna be a dad soon, huh?"
        "Yuki's puppies will be the cutest!":
            $ working = True
            $ score_yoichi += 1
            show keitaro grin1 at left
            voice audio.keitaro_v_laugh4
            k "Aww, I bet Yuki’s puppies are gonna be the cutest!"

            show yoichi talking1 at right

            yi "Well, yeah! After all, they’ll have their mom’s silky-smooth fur and my good looks!"

            show keitaro laugh2 at left
            voice audio.keitaro_v_laugh1
            k "Haha! You make it sound like you’re the real father, Yoichi!"

            show yoichi playful3 at right
            voice audio.yoichi_v_sarcastic2
            yi "Well, duh! I’m gonna feed them and raise them right! Isn’t that what a real dad does?"

            show keitaro talking1 at left

            k "Of course, Yoichi! And if there’s anyone who can take care of Yuki’s pups, it’s you."

            show yoichi smile3 at right
            voice audio.yoichi_v_relief1
            yi "I’m really gonna be a dad soon, huh?"
        "We'll raise them together!":
            $ working = True
            $ score_yoichi += 2
            show keitaro compassion3 at left
            voice audio.keitaro_v_question1
            k "You’d really let me help raise Yuki’s pups, Yoichi?"

            hide yoichi_camp
            hide yoichi talking2
            show yoichi2_camp at right
            show yoichi2 playful1 at right
            voice audio.yoichi_v_sarcastic3
            yi "Duh. You helped me take care of Yuki all this time, so why are you gonna stop now? "
            yi "You don’t have a problem with that, yeah?"

            show keitaro talking2 at left
            voice audio.keitaro_v_disagree2
            k "O-Of course, I don’t, Yoichi! It would be my pleasure!"

            hide yoichi2_camp
            hide yoichi2 playful1
            show yoichi_camp at right
            show yoichi playful1 at right
            voice audio.yoichi_v_hah1
            yi "Get ready to be a mom then!"

    show keitaro compassion3 at left
    voice audio.keitaro_v_aww1
    k "Aww~ You really are excited, huh Yoichi? "

    show yoichi angry3 at right
    voice audio.yoichi_v_whatever3
    yi "W-Whatever! Let’s just go catch up with those dorks, or they might not leave any ice cream for us!"

    show keitaro talking1 at left
    voice audio.keitaro_v_agree5a
    k "Right!"

    show keitaro_camp at p5_1
    show keitaro normal1 at p5_1
    show yoichi_camp at p5_2
    show yoichi talking1 at p5_2
    show yuki_normal at p5_5
    show yuki normal at p5_5
    with move

    voice audio.yoichi_v_thinking2
    yi "Ah, wait."

    show yoichi_camp at p5_4
    show yoichi smile2 at p5_4
    with move

    voice audio.yoichi_v_iloveyou1d1
    yi "I love you so, so, so much, Yuki!!"

    show yuki lick at p5_5
    voice audio.yuki_v_whimper1
    y "*licks*"

    show yoichi_camp at p5_2
    show yoichi talking2 at p5_2
    with move

    voice audio.yoichi_v_rush4e
    yi "Okay, let’s go."

    show keitaro compassion3 at p5_1
    k "{i}(Yoichi…){/i}"

    scene cg black with fade
    k "{i}Seeing how much Yoichi cares about Yuki really warmed my heart...{/i}"
    k "{i}He was so happy now that he had her here, and everyone was so happy and willing to accept her now!{/i}"
    k "{i}I hoped Yoichi and Yuki could stay happy together here at camp for a long time...{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day32_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
