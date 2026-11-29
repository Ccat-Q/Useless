label day50_hirope:
    $ day = timeline_day50
    $ day_num = "Day 50"
    $ time = timeline_timeday
    $ location = location_hospital
    show screen location
    show screen timeline
    show screen quick_menu
    emp "Two weeks later… "
    scene bg_hospital_day with fade
    play music outdoors loop
    play bgsound birds loop

    show hina_hospital at left2
    show hina heal normal1 at left2
    show hiro_casual2 at right2
    show hiro talking2 at right2
    voice audio.hiro_v_mom2
    hi "Hey, Mom! It’s cheat day today! That means you get to have your favorite cookies!"

    show hina heal excited2 at left2
    voice audio.hina_v_gratitude1a3
    hm "How splendid! Thank you, Hiro!"
    hm "You know, whenever you bake me these cookies, it always reminds me of when you and Keitaro visited me during your stay at Camp Buddy!"

    show hiro laugh1 at right2
    voice audio.hiro_v_laugh2
    hi "Feels just like yesterday, huh?"

    show hiro talking1 at right2
    voice audio.hiro_v_thinking3a
    hi "Speaking of Keitaro, Mom - he texted me earlier saying that he’s going to come over today! Isn’t that awesome?!"

    show hina heal talking2 at left2
    voice audio.hina_v_amazed1b3
    hm "That’s wonderful, Hiro! "
    hm "Though, didn’t he just visit us last week? I hope you’re not imposing on him."

    show hina heal talking1 at left2
    voice audio.hina_v_worry1c1
    hm "Traveling from the province to the capital is no joke, it’s at least six hours on the road! That must be so taxing for a student like him…"

    show hiro talking4 at right2
    voice audio.hiro_v_agree4c
    hi "Yeah… I know… I always feel embarrassed when he says he’ll be coming to visit…"
    hi "But I just get so excited at the same time because I get to spend time with him again."

    show hina heal confused1 at left2
    voice audio.hina_v_hiro4b
    hm "How has Keitaro been, dear?"

    show hiro laugh2 at right2
    voice audio.hiro_v_laugh2
    hi "He’s doing well, Mom! We’ve been chatting with each other online! He never forgets to give me a call every day! Sometimes we even do video calls together!"

    show hina heal talking1 at left2
    voice audio.hina_v_agree2a3
    hm "Oh, that’s right… No wonder you always have your eyes glued to your phone."
    hm "Though I’m so glad that, even after such a long time, your relationship with him is blooming brighter than ever before!"

    show hiro talking2 at right2
    voice audio.hiro_v_agree2d
    hi "Yup! Hehe~"

    show hina heal confused1 at left2
    voice audio.hina_v_thinking1c2
    hm "What time did he say he’ll be coming over?"

    show hiro confused1 at right2
    voice audio.hiro_v_thinking3a
    hi "I’m not sure. He just said that he’ll be coming over today."
    hi "Hmmm… I wonder if I still have time to cook up something for him… It’s been a while since he last tasted my cooking!"

    show hina heal talking2 at left2
    voice audio.hina_v_surprised1b2
    hm "Oh, that sounds like a good idea, Hiro! I’m sure he’ll be happy to have you making something for him again!"
    hm "Here’s some money. Go buy some ingredients for Keitaro’s favorite dish!"
    hm "And… grab a gift for him along the way as well~"

    show hiro surprised1 at right2
    voice audio.hiro_v_surprised4b
    hi "WAH, MOM! You didn’t have to do this…"

    show hina heal compassion3 at left2
    voice audio.hina_v_compassion1c1
    hm "It’s alright, dear! Run along now. You have a long day ahead!"

    show hiro talking2 at right2
    voice audio.hiro_v_agree3a
    hi "A-Alright! Thanks, Mom! I’ll be sure to make the best dish for Keitaro! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_hospital_sunset with fade
    $ location = location_hospital
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon_slow loop

    show hina_hospital at left
    show hina heal normal1 at left
    show keitaro_casual at center
    show keitaro normal1 at center

    show hiro_casual2 at right
    show hiro talking1 at right
    with dissolve

    voice audio.hiro_v_mom7a
    hi "Hey, Mom! I’m back! I’m sorry it took so long! "
    hi "Auntie’s stove was broken so I had to move over to the other house just to finish cooking! And I couldn’t find a nice gift to give to—"

    show keitaro talking2 at center
    voice audio.keitaro_v_hiro1
    k "Hiro!"

    show hiro surprised3 at right
    voice audio.hiro_v_keitaro8
    hi "K-KEITARO?!" with vpunch

    show hiro_casual2 at right3
    show hiro surprised1 at right3
    with move

    voice audio.hiro_v_surprised4b
    hi "Waaahh… You’re already here!"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh1
    k "Haha! I was trying to call you, but your mom said you left your phone with her!"

    show hina heal talking2 at left
    voice audio.hina_v_conjunction2a3
    hm "Keitaro arrived here about an hour ago, dear. I told him you were outside cooking!"

    show hiro talking2 at right3
    voice audio.hiro_v_mom7a
    hi "Mom!!! The food for Keitaro was supposed to be a surprise!"

    show keitaro talking1 at center
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Hiro! Every time I taste your cooking, I’m always surprised by how good it tastes!"

    hide hiro_casual2
    hide hiro talking2
    show hiro2_casual2 at right3
    show hiro2 compassion3 at right3
    voice audio.hiro_v_sad1
    hi "Aww~ Stop it, Keitaro~"

    hide hiro2_casual2
    hide hiro2 compassion3
    show hiro_casual2 at right3
    show hiro relief2 at right3
    voice audio.hiro_v_relief4
    hi "Fwaaah~ I’ve missed you so muchhhhhh~"

    hide keitaro_casual
    hide keitaro talking1
    show keitaro2_casual at center
    show keitaro2 pain4 at center
    voice audio.keitaro_v_hiro4
    k "Easy, Hiro~ You’re hugging too tight!"

    show hiro awkward2 at right3
    voice audio.hiro_v_mmm1a
    hi "Waiting for you to visit always feels like foreverrr…"

    hide keitaro2_casual
    hide keitaro2 pain4
    show keitaro_casual at center
    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh1
    k "But it was just one week ago! Haha!"

    show hiro laugh1 at right3
    voice audio.hiro_v_laugh2
    hi "Mnnn~ Keitaro is always so warm and smells so nice~"
    hi "Don’t leave so soon, okay…? I’m gonna be so lonely…."

    show hiro_casual2 at right
    show hiro laugh1 at right
    with move

    show keitaro laugh1 at center
    voice audio.keitaro_v_dontworry1
    k "Haha! I’m not going anywhere, Hiro! I just got here!"

    show hina heal shy1 at left
    voice audio.hina_v_keitaro4c
    hm "Please excuse my son, Keitaro. You know how clingy he can get whenever you’re around."

    show keitaro compassion3 at center
    voice audio.keitaro_v_compassion9
    k "It’s alright, Mrs. Akiba!"

    show keitaro talking1 at center
    voice audio.keitaro_v_conjunction1c
    k "Anyway, it seems that you’re getting healthier and healthier each time I visit, Mrs. Akiba!"

    show hina heal talking2 at left
    voice audio.hina_v_agree2b3
    hm "That is true, Keitaro! I’ve been very strict with my medication regimen since I got here."

    hide hiro_casual2
    hide hiro laugh1
    show hiro2_casual2 at right
    show hiro2 confused1 at right
    voice audio.hiro_v_mom7a
    hi "Mom, are you sure it’s not just because I’m here to take care of you?"

    show hina heal talking1 at left
    voice audio.hina_v_agree1a3
    hm "Of course that’s a huge factor, dear! But that’s not all! "
    hm "I’ve been keeping a secret from you, Hiro!"

    voice audio.hiro_v_question4
    hi "H-Huh? What do you mean, Mom?"

    show hina heal talking2 at left
    voice audio.hina_v_conjunction2a2
    hm "As you two may have noticed, my condition has been getting better every day! I’m much stronger than before!"
    hm "The doctors contacted me recently about my health, and they said the treatment these past few weeks has worked wonders!"

    voice audio.hina_v_thinking1c2
    hm "They were so surprised to see that I was recovering at such an unprecedented rate, and I only have to visit the capital twice a year for my maintenance medication."

    hide hiro2_casual2
    hide hiro2 confused1
    show hiro_casual2 at right
    show hiro amazed2 at right
    voice audio.hiro_v_panic1
    hi "W-WHAT?! REALLY, MOM?! THAT’S AWESOME!!" with vpunch

    show hina heal compassion2 at left
    voice audio.hina_v_denial1c2
    hm "That’s not all, dear! It’s highly likely that I may even be discharged from the hospital within the week!"

    show hiro surprised3 at right
    voice audio.hiro_v_mom2
    hi "MOM?! Why didn’t you tell me this sooner?!"

    show hina heal talking2 at left
    voice audio.hina_v_conjunction2c2
    hm "Well, I wanted to deliver the good news when Keitaro was here so that you’d be twice as happy!"

    hide hiro_casual2
    hide hiro surprised3
    show hiro2_casual2 at right
    show hiro2 sad1 at right
    voice audio.hiro_v_sooo4
    hi "S-So that means… you’ll finally be better?!"

    voice audio.hina_v_agree1a3
    hm "Yes, dear!"

    show keitaro excited2 at center
    voice audio.keitaro_v_amazed2
    k "That’s amazing, Mrs. Akiba! Congratulations on your recovery!"

    show keitaro talking1 at center
    voice audio.keitaro_v_hiro1
    k "Hiro! Our wish came true!"

    show hina heal confused1 at left
    voice audio.hina_v_thinking1c2
    hm "W-Wish?"

    show keitaro talking2 at center
    voice audio.keitaro_v_agree2
    k "Yes! Back at Camp Buddy, Hiro and I both saw the biggest shooting star ever!"
    k "And we both made the same wish on it!"

    show keitaro talking1 at center
    voice audio.keitaro_v_laugh4
    k "Our wish was for you to recover, Mrs. Akiba!"

    show hina heal compassion2 at left
    voice audio.hina_v_compassion4a1
    hm "Aww… That’s so sweet of you two… I’m sure that’s the reason I’ve gotten better!"

    show hiro2 sad3 at right
    voice audio.hiro_v_sniff2a
    hi "M… Mom… *sniff*"

    show hina heal compassion2 at left
    voice audio.hina_v_honey2a
    hm "Aww… Don’t cry, honey!"

    show hiro2 smile2 at right
    voice audio.hiro_v_laugh2
    hi "I… I’m just so… h-happy… that… everything turned out well…"

    show hina heal compassion3 at left
    voice audio.hina_v_compassion3b2
    hm "There, there, Hiro."
    hm "Now, how am I going to tell you my next surprise if you keep being like this?"

    show hiro2 confused2 at right
    voice audio.hiro_v_question2
    hi "W-What do you mean, M-Mom?"

    show hina heal talking2 at left
    voice audio.hina_v_laugh2a1
    hm "Since I'll be discharged soon, we’ll be able to go back to our hometown with Keitaro."
    hm "Although, I have to visit the capital at least twice a year for my maintenance medication. But that’s not too bad, isn’t it?"

    hide hiro2_casual2
    hide hiro2 smile2
    show hiro_casual2 at right
    show hiro panic2 at right
    voice audio.hiro_v_panic1
    hi "WHAAAAAAAAAAAAAATTTTTT????!!!"

    show hiro excited2 at right
    voice audio.hiro_v_keitaro1
    hi "Keitaro!!! Isn’t this great?! We’ll be together again! You won’t have to travel miles and miles just to visit me and my mom!"

    show keitaro excited2 at center
    voice audio.keitaro_v_agree4c
    k "Yeah! We’ll be able to hang out just like the good ol’ days!"
    k "OH! And that also means—"

    show keitaro excited1 at center
    show hiro excited1 at right
    khi "We’ll be able to go back to Camp Buddy!"

    show hiro compassion2 at right
    voice audio.hiro_v_mom2
    hi "Oh, Mom! Can we pleeaaaseee apply for Camp Buddy again?! Can we? Can we? Pleeeease?"

    show hina heal smile2 at left
    voice audio.hina_v_agree1a3
    hm "I don’t see why not!"

    show hiro excited2 at right
    voice audio.hiro_v_celebrate2
    hi "ALRIGHT! Come on! Let’s go enroll now, Keitaro!"

    show hina heal talking3 at left
    voice audio.hina_v_hiro1b
    hm "S-Slow down, dear. I’ve already asked your aunt to print out some registration forms when you told me Keitaro was coming over."
    hm "She’ll pass by here later, and we can send it to Camp Buddy as soon as we finish filling it out!"

    show hiro excited2 at right
    voice audio.hiro_v_doubt4
    hi "Oh boy! Really?! I’m so excited! I never expected I’d be joining again this year!"

    show keitaro excited2 at center
    voice audio.keitaro_v_hiro1
    k "Me neither, Hiro! "

    show hina heal talking1 at left
    voice audio.hina_v_laugh1a1
    hm "Don’t get too excited yet, boys! The next summer season is still ten months away."

    show hiro talking1 at right
    voice audio.hiro_v_surprised1b
    hi "Oh yeah...! I completely forgot about school!"

    hide hiro_casual2
    hide hiro talking1
    show hiro2_casual2 at right
    show hiro2 sad2 at right
    voice audio.hiro_v_sad2
    hi "Aww… I don’t think I can wait that long before going back to Camp Buddy…"

    show keitaro compassion3 at center
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Hiro! Now that you’ll be staying back home, we’ll be able to spend more time together!"

    show hiro2 confused1 at right
    voice audio.hiro_v_unsure3
    hi "Are you sure? Won’t you be busy with school?"

    show keitaro talking1 at center
    voice audio.keitaro_v_agree2
    k "Of course I’ll find time to see you again! "
    k "I’ll be able to visit you every day! We can have sleepovers and play games at your place!"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh5
    k "Those ten months will be over before you know it!"
    k "And then we can both enjoy our summer at Camp Buddy again!"

    show hiro2_casual2 at right3
    show hiro2 confused1 at right3
    with move

    hide hiro2_casual2
    hide hiro2 confused1
    show hiro_casual2 at right3
    show hiro excited2 at right3
    voice audio.hiro_v_relief4
    hi "I can’t believe this!! "

    show hiro laugh3 at right3
    voice audio.hiro_v_happy1
    hi "AHHHH! I’m so happy!!"

    show keitaro compassion3 at center
    k "Aww~ I really love seeing you happy, Hiro!"

    show hiro compassion2 at right3
    voice audio.hiro_v_sad3
    hi "I love you too, Keitaro! I really, really do!!! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}There’s no doubt now that seeing Hiro happy is what makes me happy too.{/i}"
    k "{i}He literally cried tears of joy when Mrs. Akiba gave him the news!{/i}"
    k "{i}It was more than anything I could ever hope for!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    $ day = timeline_day55
    $ day_num = "Day 55"
    $ location = location_hiroroom
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}A few days after, Mrs. Akiba got discharged from the hospital and they immediately headed back home.{/i}"
    k "{i}I decided to wait for them at the bus station to help them out with their luggage!{/i}"
    k "{i}Hiro welcomed me with the biggest smile I’d ever seen!{/i}"

    scene bg_hiroroom_day with fade
    play sound doorclose

    show hiro_casual2 at center
    show hiro relief3 at center
    voice audio.hiro_v_relief5
    hi "Ahhh~ It’s so good to be back in my room!"

    show hiro relief2 at center
    voice audio.hiro_v_inhale1a
    hi "*deep breath*"
    hi "Believe it or not, I really missed the smell of my room too! It’s so nostalgic!"

    show hiro_casual2 at right2
    show hiro relief2 at right2
    with move

    show keitaro_casual at left2
    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh1
    k "Haha! You haven't been in the capital that long. And that smell you're talking about is just your old socks, Hiro..."

    show hiro angry1 at right2
    voice audio.hiro_v_hey2
    hi "H-Hey! It just hasn’t been cleaned for a while, you know! "

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "I figured… It still looks the same as when we were kids, Hiro."

    show hiro laugh2 at right2
    voice audio.hiro_v_laugh1
    hi "Haha! What can I say? Sometimes it’s better when things don’t change!"

    show keitaro_casual at left
    show keitaro laugh2 at left
    show hiro_casual2 at center
    show hiro laugh2 at center
    with move

    show hina_casual at right
    show hina heal talking1 at right
    with dissolve

    voice audio.hina_v_boys3c
    hm "Why don’t you boys relax for a while, and I’ll make something for you guys to eat?"

    show hiro panic2 at center
    voice audio.hiro_v_panic3
    hi "What?! You just came home from the hospital! I’ll make lunch for us. Don’t worry!"

    show hina heal compassion2 at right
    voice audio.hina_v_compassion1b1
    hm "It’s alright! I haven’t cooked for my son in such a long time!"
    hm "And I really do miss using my kitchen already~!"

    hide hiro_casual2
    hide hiro panic2
    show hiro2_casual2 at center
    show hiro2 sad2 at center
    voice audio.hiro_v_but1a
    hi "B-But…"

    show hina heal compassion3 at right
    voice audio.hina_v_hiro4b
    hm "I know you’re worried, dear! But I promise you, I won’t push myself too hard. I can’t let you take care of me all the time, you know~"

    show hiro2 compassion2 at center
    voice audio.hiro_v_conjunction2c
    hi "W-Well… I kinda do miss your cooking already, Mom."

    show hina heal talking2 at right
    voice audio.hina_v_laugh1b2
    hm "Perfect! You boys just stay here, alright?"

    hide hina_casual
    hide hina heal talking2
    with dissolve

    show hiro2_casual2 at right2
    show hiro2 compassion2 at right2
    show keitaro_casual at left2
    show keitaro laugh2 at left2
    with move

    hide keitaro_casual
    hide keitaro laugh2
    show keitaro2_casual at left2
    show keitaro2 confused2 at left2
    voice audio.keitaro_v_thinking5a
    k "Are you sure it’s okay for your mom to be doing chores already, Hiro?"

    hide hiro2_casual2
    hide hiro2 compassion2
    show hiro_casual2 at right2
    show hiro talking2 at right2
    voice audio.hiro_v_conjunction2a
    hi "W-Well, she insisted. And besides, you really can’t stop her when it comes to cooking!"

    hide keitaro2_casual
    hide keitaro2 confused2
    show keitaro_casual at left2
    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh4
    k "Like mother like son, eh?"

    show hiro laugh3 at right2
    voice audio.hiro_v_laugh1
    hi "Hahaha! Yeah!"

    hide keitaro_casual
    hide keitaro laugh1
    show keitaro2_casual at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "Hmm… What should we do now, though? Want me to help you unpack your stuff?"

    hide hiro_casual2
    hide hiro laugh3
    show hiro2_casual2 at right2
    show hiro2 confident2 at right2
    voice audio.hiro_v_nah1
    hi "Meh~! That can wait! How about we take a bath before we have lunch? "

    hide keitaro2_casual
    hide keitaro2 thinking1
    show keitaro_casual at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_sure1
    k "Sure, Hiro!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    play sound clotheschanging
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_bathroomhiro_day with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon_slow loop
    play bgsound sfxloop_shower loop

    show keitaro2_naked at left2
    show keitaro2 relief4 at left2
    show hiro2_naked at right2
    show hiro2 smile2 at right2
    voice audio.keitaro_v_thinking3
    k "Ahh…"

    voice audio.hiro_v_sigh1
    hi "I still can’t believe we’re together like this, Keitaro…"

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_thinking5a
    k "Hmm? What makes you say that?"

    show hiro2 talking2 at right2

    hi "I mean… I never thought that I’d see the day that you’d be coming over to my place like this and taking baths with me again…"
    hi "Just like the good old days!"

    hide keitaro2_naked
    hide keitaro2 confused2
    show keitaro_naked_blush1 at left2
    show keitaro grin1 at left2
    voice audio.keitaro_v_well2
    k "Well, not exactly, hehe!"
    k "You’re my boyfriend now! That’s a huge difference!"

    hide hiro2_naked
    hide hiro2 talking2
    show hiro_naked_blush1 at right2
    show hiro laugh1 at right2
    voice audio.hiro_v_agree1
    hi "Haha! You’re right! Couples usually do stuff like this~"

    show keitaro playful1 at left2
    voice audio.keitaro_v_laugh8
    k "Well~ Sometimes they go beyond just taking baths together, you know~ "

    show hiro playful3 at right2
    voice audio.hiro_v_surprised1b
    hi "Oh, Keitaro you’re so naughty! "

    show keitaro playful2 at left2
    voice audio.keitaro_v_well1
    k "Well… It’s been a while since we’ve last done it! I kinda miss doing it with you~ "

    show keitaro_naked_blush1 at center
    show keitaro playful2 at center
    with move

    k "How about a quick one before we go out?"

    show hiro playful2 at right2
    voice audio.hiro_v_waitingfor5
    hi "Oh, I never thought I’d see the day when you’d be this naughty, Keitaro."
    hi "I’m not complaining, though~ I really like it!"


    $ foreplay_bg = "bathroomhiro"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Hiro"
    $ label_afterforeplay = "afterforeplay_day50_hiro"
    $ foreplay_costume_char1 = "naked"
    $ foreplay_costume_char2 = "naked"
    jump foreplay

    label afterforeplay_day50_hiro:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene cg black with fade
        $ location = location_bathroom
        show screen location
        show screen timeline
        show screen quick_menu
        play music autumn_racoon_slow
        play bgsound sfxloop_shower loop

        jump day50_hiro_12

    label aftersx_hiro_day50:

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        scene bg_hiroroom_day with fade
        $ location = location_hiroroom
        show screen location
        show screen timeline
        show screen quick_menu
        play music autumn_racoon_slow

        show keitaro2_naked at left2
        show keitaro2 relief4 at left2
        show hiro_naked at right2
        show hiro grin2 at right2
        voice audio.keitaro_v_relief2
        k "Whew! We made such a mess, huh? How about we get cleaned up for real?"

        voice audio.hiro_v_boastful3b
        hi "But it’s not over yet!"

        hide hiro_naked
        hide hiro grin2
        show hiro_naked_hard at right2
        show hiro talking2 at right2
        hi "You promised, remember? It’s my turn to top you!"

        hide keitaro2_naked
        hide keitaro2 relief4
        show keitaro_naked at left2
        show keitaro panic2 at left2
        voice audio.keitaro_v_question3
        k "Ehhh? You’re ready to go again already, Hiro?"

        show hiro confident2 at right2
        voice audio.hiro_v_agree2e
        hi "Yup!! I’m super excited to feel being inside you again! It’s been forever!"

        hide keitaro_naked
        hide keitaro panic2
        show keitaro_naked_hard at left2
        show keitaro compassion3 at left2
        voice audio.keitaro_v_well2
        k "Well, since you asked so nicely-"

        voice audio.hina_v_boys6a
        hm "Boys~ Lunch is ready!"

        show keitaro surprised1 at left2
        voice audio.keitaro_v_aww2
        k "Aww, shucks…"

        show hiro panic2 at right2
        voice audio.hiro_v_panic7
        hi "Whatttt? That’s not fair! "

        show keitaro laugh1 at left2
        voice audio.keitaro_v_laugh4
        k "Haha! Come on, Hiro~ You know we can’t do it now or your mom really will catch us!"

        show keitaro talking1 at left2
        voice audio.keitaro_v_dontworry1
        k "Besides, I’ll be here all day~ We can go for round two or as many rounds as you want later!"

        hide hiro_naked_hard
        hide hiro panic2
        show hiro2_naked_hard at right2
        show hiro2 pout1 at right2
        voice audio.hiro_v_aww1a
        hi "Hmph. I wanted to do it now, though…"

        show keitaro compassion3 at left2
        voice audio.keitaro_v_hiro12
        k "Aww, come here~"

        show keitaro_naked_hard at center
        show keitaro playful1 at center
        with move

        k "*kisses Hiro*"

        show keitaro compassion1 at center
        voice audio.keitaro_v_cheerup
        k "I made a promise, didn’t I? I always keep my promises, Hiro~"

        show hiro2 compassion2 at right2
        voice audio.hiro_v_aww1e2
        hi "Aww, Keitaro…"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (3.0, hard=True)

        show screen location
        show screen timeline
        show screen quick_menu
        k "{i}Ever since Hiro and Mrs. Akiba came back to our hometown, I’ve been visiting Hiro every single day!{/i}"
        k "{i}We’ve been going on a lot of dates just like normal couples do!{/i}"
        k "{i}Our relationship is stronger than ever before!{/i}"
        $ renpy.pause (1.0, hard=True)
        k "{i}We had so much fun together that before we knew it, the school year ended.{/i}"
        k "{i}And it wasn’t long until it was the much-awaited summer vacation again.{/i}"
        k "{i}Hiro was so excited that all I ever heard from him was how he much he looked forward to joining Camp Buddy again this year!{/i}"
        k "{i}Everyone is going to be in for a surprise when they see Hiro enrolling again for the whole summer with me!{/i}"

        scene bg_entrance_day with dissolve
        $ day = timeline_day01
        $ day_num = "Day 01"
        play music adventure loop
        show hiro_camp at left
        show hiro smile1 at left
        show keitaro_camp at center
        show keitaro smile1 at center
        show hina_casual at right
        show hina heal talking2 at right
        voice audio.hina_v_boys6a
        hm "Here we are, boys! Camp Buddy!"

        show hina heal smile1 at right
        voice audio.hina_v_laugh2a1
        hm "Hihi~ You two look so cute in your uniforms! I guess neither of you could wait until you got inside, huh?"

        show hiro laugh1 at left
        voice audio.hiro_v_laugh2
        hi "Haha! It can’t be helped, Mom! I’m super excited to have an awesome summer vacation with Keitaro and everyone again!"

        show keitaro talking1 at center
        voice audio.keitaro_v_gratitude1
        k "Thanks again for driving us here, Mrs. Akiba!"

        show hina heal compassion3 at right
        voice audio.hina_v_compassion1c2
        hm "No problem! I’m sure you two are old enough to handle yourselves, right?"

        show keitaro talking2 at center
        voice audio.keitaro_v_dontworry2
        k "Don’t worry, Mrs. Akiba! I’ll take good care of Hiro, I promise!"

        show hina heal talking2 at right
        voice audio.hina_v_surprised1c1
        hm "Oh, I’m sure you will! You’re such a sweetheart~"
        hm "I’ll be going ahead now, alright? I still have errands left to run!"

        voice audio.hina_v_worry1a2
        hm "You two stay safe, and listen to your scoutmasters!"

        show hiro talking1 at left
        voice audio.hiro_v_agree3a
        hi "Roger that, Mom!"

        voice audio.hina_v_iloveyou1a
        hm "Love you~!"

        hide hina_casual
        hide hina heal talking2
        with dissolve

        show hiro_camp at left2
        show hiro talking1 at left2
        show keitaro_camp at right2
        show keitaro laugh1 at right2
        with move

        voice audio.keitaro_v_laugh4
        k "Your mom sure has gotten a lot stronger ever since you moved back!"

        show hiro talking2 at left2
        voice audio.hiro_v_agree4c
        hi "I know, right? I don’t even need to take care of her all the time either! She’s like a super mom again!"

        show keitaro_camp at p6_6
        show keitaro laugh1 at p6_6
        show hiro_camp at p6_5
        show hiro talking2 at p6_5
        with move

        show connor_casual at p6_1
        show jirou_casual at p6_2
        with dissolve

        ji "Hurry up, guys! We’re gonna be late for the assembly!"

        show keitaro_camp at p4_4
        show keitaro laugh1 at p4_4
        show hiro_camp at p4_3
        show hiro talking2 at p4_3
        show connor_casual at p4_1
        show jirou_casual at p4_2
        with move

        ji "Whoops!"

        co "A-Ah! I’m sorry about my friend..! He’s just so excited for the first day of camp!"

        show hiro talking2 at p4_3
        voice audio.hiro_v_response1
        hi "No problem, dude!"

        co "Hold on… Aren’t you two the guys who sold us cookies last year?"

        hide keitaro_camp
        hide keitaro laugh1
        show keitaro2_camp at p4_4
        show keitaro2 confused2 at p4_4
        voice audio.keitaro_v_surprised7
        k "Eh?"

        show hiro surprised1 at p4_3
        voice audio.hiro_v_surprised1b
        hi "Oh yeah! I remember you guys too!"

        co "Hehe~! I told you we’d be back this year to join Camp Buddy!"

        ji "Hey, Connor! We really need to hurry! I’ve heard there are already hundreds of new campers inside! We can’t miss a thing!"

        hide jirou_casual
        with moveoutright

        ji "First one to get there gets top bunk!"

        co "H-Hey, Jirou! Wait for me!"
        co "I’m sorry again about that, you two! See you inside!"

        hide connor_casual
        with moveoutright

        show hiro_camp at left2
        show hiro excited2 at left2
        show keitaro2_camp at right2
        show keitaro2 confused2 at right2
        with move

        voice audio.hiro_v_awesome2
        hi "Did you hear that, Keitaro? There are hundreds of new recruits!"

        hide keitaro2_camp
        hide keiatro2 confused2
        show keitaro_camp at right2
        show keitaro amazed2 at right2
        voice audio.keitaro_v_amazed5
        k "Y-Yeah, I can’t believe it!"

        show hiro laugh1 at left2
        voice audio.hiro_v_laugh1
        hi "Our friends must be waiting for us inside already too!"

        show keitaro excited2 at right2
        voice audio.keitaro_v_excited2
        k "I know! I can’t wait to see everyone again!"

        show hiro talking2 at left2
        voice audio.hiro_v_rush3
        hi "Let’s go together!!!"

        hide keitaro excited2
        hide hiro talking2
        hide hiro_camp
        hide keitaro_camp
        hide screen location
        hide screen timeline
        hide screen quick_menu

        show cg hiro10 with dissolve

        $ renpy.music.stop(channel='music', fadeout = 5.0)
        voice audio.keitaro_vs27_line1
        k "It’s time for a new adventure in Camp Buddy!!!"

        window hide

        show cg hiro10:
            yalign 1.0 xalign 0.5
            linear 10 yalign 0.0

        $ renpy.music.stop(channel='music', fadeout = 9.0)
        $ renpy.pause(9, hard=True)
        scene cg white with dissolve
        $ renpy.pause(5, hard=True)

        $ persistent.routes_completed.append("hiro")
        $ renpy.save_persistent()

        scene cg black with fade
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
