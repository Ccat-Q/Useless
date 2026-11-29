label day341_hiroge:
    $ day = timeline_day341
    $ day_num = "Day 341"
    $ time = timeline_timeday
    $ location = location_hospital
    show screen location
    show screen timeline
    show screen quick_menu
    emp "Ten months later… "
    scene bg_hospital_day with fade
    play music outdoors loop
    play bgsound birds loop

    show hina_hospital at left2
    show hina heal normal1 at left2
    show hiro_casual2 at right2
    show hiro talking2 at right2
    voice audio.hiro_v_greeting1
    hi "Hey, Mom! I’m back!"

    show hina heal talking1 at left2
    voice audio.hina_v_hiro2a
    hm "Welcome back, dear. How was school?"

    show hiro amazed2 at right2
    voice audio.hiro_v_surprised1a
    hi "It was great! I baked some cookies during our home economics class! Here you go!"

    show hina_hospital at left3
    show hina heal compassion2 at left3
    show hiro_casual2 at right3
    show hiro talking2 at right3
    with move

    voice audio.hina_v_compassion4a3
    hm "Aww~! Aren’t you just the little sweetheart?"

    show hina_hospital at left2
    show hina heal normal1 at left2
    show hiro_casual2 at right2
    show hiro surprised1 at right2
    with move

    voice audio.hiro_v_mom8
    hi "M-Mom, you’re gonna ruin my hair!"
    hi "A-Anyway! I came here as fast as I could! "

    show hina heal confused1 at left2
    voice audio.hina_v_surprised1c1
    hm "And why is that?"

    show hiro laugh1 at right2
    voice audio.hiro_v_laugh2
    hi "Keitaro told me that he’ll be visiting us today! I’m so glad I got here before he did! Isn’t that awesome?!"

    show hina heal talking2 at left2
    voice audio.hina_v_amazed1b3
    hm "That’s wonderful, Hiro! Keitaro has been visiting us at least once a month ever since last summer."
    hm "I hope it’s not too much trouble for him, Hiro."
    hm "He seemed pretty busy with his studies the last time he came here."

    show hina heal talking1 at left2
    voice audio.hina_v_worry1c1
    hm "Traveling from the province to the capital is no joke. It’s at least six hours on the road! That must be so taxing for a student like him…"

    show hiro talking4 at right2
    voice audio.hiro_v_agree4c
    hi "Yeah… I know… I always feel embarrassed when he says he’ll be coming to visit…"
    hi "But at the same time, I just get so excited because it means I get to spend time with him again."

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
    voice audio.hiro_v_mom8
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
    voice audio.hiro_v_mmm1b
    hi "Waiting for you to visit always feels like foreverrr…"

    hide keitaro2_casual
    hide keitaro2 pain4
    show keitaro_casual at center
    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh1
    k "But it was just one month ago! Haha!"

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
    hm "They were so surprised to see that I was recovering at such an unprecedented rate. I only have to visit the capital at least twice a year for my maintenance medication."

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
    hi "S-So that means… you’ll finally be well?!"

    voice audio.hina_v_agree1a3
    hm "Yes, dear!"

    show hiro2 sad3 at right
    voice audio.hiro_v_sniff2a
    hi "M… Mom… *sniff*"

    show hina heal compassion2 at left
    voice audio.hina_v_honey2a
    hm "Aww… Don’t cry, honey!"

    show hiro2 smile2 at right
    voice audio.hiro_v_laugh2
    hi "I… I’m just so… h-happy…"
    hi "Does that also mean… we’ll be able to go back to our hometown with Keitaro soon?"

    voice audio.hina_v_agree1a2
    hm "That’s right! "

    hide hiro2_casual2
    hide hiro2 smile2
    show hiro_casual2 at right
    show hiro excited2 at right
    voice audio.hiro_v_happy1
    hi "WOOOHOOOOOOOOO!!!"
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

    voice audio.hina_v_hiro1b
    hm "S-Slow down, dear. I’ve already asked your aunt to print out some registration forms when you told me Keitaro was coming over."
    hm "She’ll pass by here later, and we can send it immediately to Camp Buddy as soon as we finish filling it up!"

    show hiro excited2 at right
    voice audio.hiro_v_doubt4
    hi "Oh boy! Really?! I’m so excited! I never expected I’d be joining again this year!"

    show keitaro excited2 at center
    voice audio.keitaro_v_hiro1
    k "Me neither, Hiro! "

    play music greatest_memories_electric loop

    show hiro talking2 at right
    voice audio.hiro_v_awesome2
    hi "AWESOME! CAMP BUDDY, HERE WE COME!!!"

    scene cg white with dissolve
    con "A few weeks later…"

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

    show hina heal compassion2 at right
    voice audio.hina_v_iloveyou1a
    hm "Love you~!"

    hide hina_casual
    hide hina heal compassion2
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
    hi "I know right? I don’t even need to take care of her all the time either! She’s like a super mom again!"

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

    co "H-Hey, Jirou! Wait for me..!"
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
