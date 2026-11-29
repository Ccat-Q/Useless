label day31_hiro:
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

    show keitaro2_sleep at center
    show keitaro2 tired1 at center
    voice audio.keitaro_v_sigh4
    k "Ugh…. I don’t feel so good…"
    k "W-What time is it…?"

    hide keitaro2_sleep
    hide keitaro2 tired1
    show keitaro_sleep at center
    show keitaro surprised3 at center
    voice audio.keitaro_v_surprised1d
    k "Wah! It’s already 11:00 AM?!"

    show keitaro_sleep at left2
    show keitaro surprised3 at left2
    with move

    show yoichi_sleep at right2
    show yoichi angry1 at right2
    voice audio.yoichi_v_hey2
    yi "Would you keep it down, Frogboy?! I’m trying to sleep!" with vpunch

    hide keitaro_sleep
    hide keitaro surprised3
    show keitaro2_sleep at left2
    show keitaro2 worry3 at left2
    voice audio.keitaro_v_but1
    k "B-But, Yoichi… It’s already 11:00 AM… "

    show keitaro2_sleep at center
    show keitaro2 worry3 at center
    show yoichi_sleep at right
    show yoichi angry1 at right
    with move

    show natsumi_sleep at left
    show natsumi surprised1 at left
    with dissolve

    voice audio.natsumi_v_question3a
    n "W-What?!"

    show natsumi panic2 at left
    voice audio.natsumi_v_worry4b
    n "Oh, no! I’ve overslept! What is wrong with me?!"
    n "I have to get ready quickly, or the scoutmasters will notice-"

    show yoichi angry6 at right
    voice audio.yoichi_v_rage1
    yi "SHUT THE HELL UP, MR. PERFECT!" with vpunch

    hide keitaro2_sleep
    hide keitaro2 worry3
    show keitaro_sleep at center
    show keitaro talking2 at center
    voice audio.keitaro_v_worry1c
    k "Calm down, you guys… We were up really late yesterday, so I’m sure the scoutmasters will understand."
    k "Besides, I’m sure if we had an activity they’d have come and gotten us by now, right?"

    show natsumi talking4 at left
    voice audio.natsumi_v_thinking2a
    n "E-Either way, I should get myself together and ready for work!"
    n "I’ll see you later, Keitaro!"

    hide yoichi_sleep
    hide yoichi angry6
    show yoichi2_sleep at right
    show yoichi2 annoyed2 at right
    voice audio.yoichi_v_annoyed2
    yi "Tch! I'm going back to sleep!"

    hide natsumi_sleep
    hide natsumi talking4
    hide yoichi2_sleep
    hide yoichi2 annoyed2
    with dissolve

    show keitaro_sleep at left2
    show keitaro talking2 at left2
    with move

    show hunter2_sleep at right2
    show hunter2 tired2 at right2
    voice audio.hunter_v_mnn1b1
    hu "Mnnnn…. What’s going on…?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_greeting1
    k "Oh, good morning, Hunter!"

    show hunter2 tired1 at right2
    voice audio.hunter_v_mnn1a3
    hu "Mnnnn….."

    hide hunter2_sleep
    hide hunter2 tired1
    with dissolve

    show keitaro_sleep at center
    show keitaro talking1 at center
    with move

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking2
    k "I guess he’s still pretty sleepy too…"

    show keitaro2 confused1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… That’s weird… Where’s Hiro…?"
    k "I bet he's already in the kitchen with Sir Aiden! Even after partying for the whole night, he still works so hard!"

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_surprised4
    k "But wait… Didn’t he have a week-long chore-free ticket?"

    show keitaro2 thinking2 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… I guess he really likes helping out in the kitchen that much…"
    k "If only I could work as hard as he does... Oh well, I really should get ready and go see him—"

    hide keitaro2_sleep
    hide keitaro2 thinking2
    show keitaro_sleep at center
    show keitaro surprised3 at center
    voice audio.keitaro_v_panic3
    k "W-Wahh!!"

    play sound fallingbody
    hide keitaro_sleep
    hide keitaro surprised3
    with moveoutbottom

    show hiro2_sleep at right2
    show hiro2 tired1 at right2
    with dissolve

    voice audio.hiro_v_snore1a
    hi "Zzzzzz…zZZZzzzz…zZZzzz…."

    show keitaro2_sleep at left2
    show keitaro2 confused2 at left2
    with moveinbottom

    voice audio.keitaro_v_hiro9
    k "Eh? Hiro?!"
    k "I guess I spoke too soon…"

    show hiro2 surprised1 at right2
    voice audio.hiro_v_question3
    hi "W-Wha?! Oh, Keitaro… Hi…."

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised7
    k "Why are you sleeping on the floor…?!"

    show hiro2 talking3 at right2
    voice audio.hiro_v_yawn1d
    hi "I… Huh, I don’t know…"

    hide keitaro2_sleep
    hide keitaro2 confused3
    show keitaro_sleep at left2
    show keitaro angry1 at left2
    voice audio.keitaro_v_hiro6
    k "Get up from there! It’s dirty!"
    k "Here, let’s move you to the bed."

    show keitaro_sleep at left3
    show keitaro compassion1 at left3
    show hiro2_sleep at right3
    show hiro2 tired1 at right3
    with move

    voice audio.hiro_v_keitaro10
    hi "Keitaro, come snuggle with me… I wanna cuddle…"
    hi "ZZzzzzzz….zZzZZ…."

    show keitaro compassion3 at left3
    voice audio.keitaro_v_aww1
    k "Aww… Hiro seems to be really tired… I should leave him to rest for now."

    hide hiro2_sleep
    hide hiro2 tired1
    with dissolve

    show keitaro_sleep at left2
    show keitaro compassion3 at left2
    with move

    show natsumi2_camp at right2
    show natsumi2 sigh1 at right2
    with dissolve

    voice audio.natsumi_v_sigh1
    n "*sigh*"

    show keitaro talking1 at left2
    voice audio.keitaro_v_oh4
    k "Oh, welcome back, Natsumi! Any news about an activity?"

    hide natsumi2_camp
    hide natsumi2 sigh2
    show natsumi_camp at right2
    show natsumi talking2 at right2
    voice audio.natsumi_v_unsure2
    n "Well… I couldn’t find Sir Aiden, and the rest of the scoutmasters are all still asleep."

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking3
    k "I guess they’re all tired from the party last night too. Today’s probably gonna be a rest day for everyone!"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at right2
    show natsumi2 thinking3 at right2
    voice audio.natsumi_v_thinking3a
    n "Hmmm…. You’re probably right. But I should still go and do all of my daily chores before they wake up at least. It’ll make Scoutmaster Yoshi’s job much easier."

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_worry3a
    k "Hardworking as always, Natsumi. Do you need some help?"

    hide natsumi2_camp
    hide natsumi2 thinking3
    show natsumi_camp at right2
    show natsumi smile1 at right2
    voice audio.natsumi_v_worry4b
    n "Oh, no. I’ll be fine! There’s not too much to do, and I should finish pretty quickly."
    n "I’m going to go and check on the garden first, so I’ll see you later, alright?"

    voice audio.keitaro_v_agree5a
    k "Okay, Natsumi! "

    hide natsumi_camp
    hide natsumi smile1
    with dissolve

    show keitaro_sleep at center
    show keitaro confused3 at center
    with move

    voice audio.keitaro_v_unsure2
    k "I guess I should go and be productive too…"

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

    show keitaro2_camp at center
    show keitaro2 sigh3 at center
    voice audio.keitaro_v_sigh4
    k "Hnn… My head still hurts from last night’s party…"

    show keitaro2_camp at left2
    show keitaro2 sigh3 at left2
    with move

    show aiden2_camp at right2
    show aiden2 talking1 at right2
    with dissolve

    a "Oh! Keitaro!"

    hide keitaro2_camp
    hide keitaro2 sigh3
    show keitaro_camp at left2
    show keitaro confused2 at left2
    voice audio.keitaro_v_aiden1
    k "Sir Aiden! Where have you been? Natsumi was looking for you a while ago!"

    show aiden2 thinking5 at right2
    voice audio.aiden_v_thinking1
    a "Ah, I just went out earlier to pay some bills and get the mail while I was outside. It’s just been sitting out there for two days now."
    a "Yuri will kill me if she finds out I keep forgetting to grab it!"

    show keitaro amazed1 at left2
    voice audio.keitaro_v_amazed3
    k "That looks like a lot of mail, Sir Aiden."

    show aiden2 talking1 at right2
    voice audio.aiden_v_happy1
    a "Yeah, it’s been a while since the camp got this much mail! Ever since the campaign we’ve been getting tons of applications!"

    show keitaro excited1 at left2
    voice audio.keitaro_v_oh3
    k "Oh, that’s great news, Sir Aiden! I guess the campaign really was a success~"

    show aiden2 compassion4 at right2
    voice audio.aiden_v_conjunction2a
    a "Well, that’s what the party was for! "
    a "In fact, this is just a quarter of the total number of applications! There’s a lot more applicants on our website!"

    show aiden2 talking2 at right2
    voice audio.aiden_v_surprised2b
    a "Oh, and before I forget, this one’s for Hiro! It says it’s from someone named Himiko Akiba?"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh3
    k "Oh, that’s Hiro’s aunt! "

    show aiden2 grin2 at right2
    voice audio.aiden_v_agree2a
    a "Gotcha! Well, do you mind delivering this letter to him? I should be heading over to the kitchen to make sure lunch is ready for everyone."

    show keitaro talking1 at left2
    voice audio.keitaro_v_sure2
    k "Sure thing, Sir Aiden! Hiro has been anxious to hear from his family after all."
    k "I’m sure he’ll be really happy to get this!"

    hide aiden2_camp
    hide aiden2 grin2
    show aiden_camp at right2
    show aiden talking1 at right2
    voice audio.aiden_v_agree3a
    a "Alright! Well if you’ll excuse me, I’m off to get cookin’! Seeya, Keitaro!"

    voice audio.keitaro_v_goodbye2
    k "Bye, Sir Aiden!"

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
    play music outdoors loop
    play bgsound birds loop

    show keitaro_camp at center
    show keitaro talking2 at center
    voice audio.keitaro_v_hiro1
    k "Hiro! Wake up! I’ve got something for you~"

    show keitaro_camp at left2
    show keitaro talking2 at left2
    with move

    show hiro_sleep at right2
    show hiro surprised1 at right2
    voice audio.hiro_v_question1
    hi "W-Wha…? Where…?"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left2
    show keitaro2 compassion3 at left2
    voice audio.keitaro_v_aww1
    k "Aww, you’re still really tired, aren’t you?"

    hide hiro_sleep
    hide hiro surprised1
    show hiro2_sleep at right2
    show hiro2 tired1 at right2
    voice audio.hiro_v_hngh1c
    hi "Hnnn…"

    hide keitaro2_camp
    hide keitaro2 compassion3
    show keitaro_camp at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_hiro3
    k "Come on, Hiro! You’ve got a letter from your aunt!"

    show hiro2 tired2 at right2
    voice audio.hiro_v_doubt1
    hi "M-My aunt…?"
    hi "It’s pretty rare for my aunt to send me a letter... I wonder why she’s writing to me while I’m on vacation?"

    show keitaro talking3 at left2
    voice audio.keitaro_v_well1
    k "Well, you haven’t called them for a while now remember? Maybe they’re just worried about you."

    show hiro2 confused1 at right2
    voice audio.hiro_v_thinking3a
    hi "Did you read it yet?"

    show keitaro smile1 at left2
    voice audio.keitaro_v_denial7c2
    k "Of course not! It’s your letter, Hiro~ "
    k "What do you think it’s about?"

    show hiro2 talking2 at right2
    voice audio.hiro_v_thinking1
    hi "She’s probably got some updates about my mom since she and my cousin have been taking care of her."
    hi "Let’s just open it and find out."
    show hiro2 sad1 at right2
    hi "..."

    $ renpy.pause (3.0, hard=True)
    hide keitaro_camp
    hide keitaro smile1
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_aah3
    k "So what does it say…?"

    show hiro2 sad4 at right2
    voice audio.hiro_v_thinking3a
    hi "A-Apparently it’s about my mom and her health condition… "

    voice audio.keitaro_v_question5
    k "W-What? Did something happen with your mom…?"

    show hiro2 sad2 at right2
    voice audio.hiro_v_conjunction2a
    hi "W-Well… Here, you read it…"

    show cg_fade at truecenter
    show fx_hiro9 at fx_pos with Dissolve(0.25)
    k "“Dear Hiro – Hey, scout! How are you doing? I wanted to let you know that your family misses you and is excited to see you at the end of the summer!”"
    k "“I wish I could tell you that everything has been going fine with your mom, but unfortunately, she hasn’t been feeling as well over the last couple of weeks.”"
    k "“We talked about it and decided as a family to move her to the capital so that she can receive the treatments that she needs.”"
    k "“We’re sorry we didn’t tell you about this sooner. Hina insisted we wait as long as possible so you could enjoy your summer vacation there at Camp Buddy without worrying about her.”"
    k "“Don’t fret though, sport! Your aunt is doing her best to make sure your mom is getting the best treatment around! Love, your Aunt Himiko.”"
    hi "..."

    hide cg_fade
    hide fx_hiro9
    with dissolve

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_worry2c
    k "Oh… I’m so sorry, Hiro…"

    show hiro2 sigh3 at right2
    voice audio.hiro_v_sigh1
    hi "*sigh* I should’ve known something was wrong… It was weird that I hadn’t heard from Mom the past week."

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_but2
    k "B-But your aunt made it sound like everything is being taken care of! She did say you shouldn’t stress about it…"

    show hiro2 sad2 at right2
    voice audio.hiro_v_thinking1
    hi "I know, but… it’s my mom we’re talking about. "
    hi "What if her condition has gotten worse..?"
    hi "..."

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left2
    show keitaro2 sad5 at left2
    k "{i}(Hiro looks really worried about his mom… Maybe I should say something to lift up his spirits just a little?){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Hiro looks really worried about his mom… Maybe I should say something to lift up his spirits just a little?){fast}{/i}"
        "I'm sure she's doing well!":
            $ score_hiro += 1
            $ working = True
            hide keitaro2_camp
            hide keitaro2 sad5
            show keitaro_camp at left2
            show keitaro compassion3 at left2
            voice audio.keitaro_v_compassion9
            k "Don’t worry, Hiro! I’m sure your aunt is taking good care of your mom!"
            k "Let’s just hope that she gets better, alright?"

            show hiro2 compassion2 at right2
            voice audio.hiro_v_agree4b
            hi "Yeah… Maybe you’re right…"
        "Let's go have some breakfast!":
            $ working = True
            hide keitaro2_camp
            hide keitaro2 sad5
            show keitaro_camp at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_oh3
            k "Ah. You must be hungry, Hiro!"
        "We can't do anything for now.":
            $ working = True
            $ score_hiro -= 1
            show keitaro2 talking3 at left2
            voice audio.keitaro_v_thinking4c
            k "We can’t do anything about it for now… "

            show hiro2 compassion2 at right2
            voice audio.hiro_v_agree4b
            hi "Yeah… Maybe you’re right…"
        "Relax!":
            $ working = True
            $ score_hiro -= 2
            $ working = True
            hide keitaro2_camp
            hide keitaro2 sad5
            show keitaro_camp at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_worry3a
            k "Relax, Hiro! She’ll be fine!"

            show hiro2 sad6 at right2
            voice audio.hiro_v_but1b
            hi "But…"

            show keitaro talking2 at left2
            voice audio.keitaro_v_thinking5a
            k "No buts! We’re here to have fun, right?"
    hide keitaro_camp
    hide keitaro talking2
    hide keitaro talking1
    hide keitaro compassion3
    show keitaro2_camp at left2
    show keitaro2 talking2 at left2
    voice audio.keitaro_v_thinking5a
    k "How about we go to the mess hall to eat some lunch first? We slept so late that we missed breakfast, so I bet you're pretty hungry!"
    k "I'm sure we'll need the energy for the day!"

    show hiro2 sad2 at right2
    voice audio.hiro_v_agree3g
    hi "Sure, Keitaro…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_messhall_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show keitaro_camp at left2
    show keitaro worry1 at left2
    show hiro2_camp at right2
    show hiro2 sad1 at right2
    hi "..."

    voice audio.keitaro_v_hiro7
    k "Hiro, you haven’t touched your food yet. Eat it before it gets cold!"

    show hiro2 sad2 at right2
    hi "..."

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking2
    k "Ummm…. Hiro?"

    hide hiro2_camp
    hide hiro2 thinking1
    show hiro_camp at right2
    show hiro awkward2 at right2
    voice audio.hiro_v_apology1
    hi "O-Oh…! I’m sorry, Keitaro… I guess I don’t really have an appetite right now…"

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_thinking5a
    k "Are you still thinking about your mom…?"

    hide hiro_camp
    hide hiro awkward2
    show hiro2_camp at right2
    show hiro2 sad2 at right2
    voice audio.hiro_v_agree4b
    hi "Yeah… I can’t help but think about how I haven’t called her…"

    show hiro2 sigh1 at right2
    voice audio.hiro_v_thinking3a
    hi "If I would’ve just remembered, I could’ve talked to her before she got moved to the city… "
    hi "Now, I can’t talk to her until after the camp…"

    show keitaro2 sad4 at left2
    voice audio.keitaro_v_apology1
    k "Hiro… I think this is why your mom didn’t want to tell you…"
    k "She knew you’d worry about it too much…"

    show hiro2 sad4 at right2
    voice audio.hiro_v_agree4a
    hi "Yeah, you’re right… I’m sorry, Keitaro."
    hi "I know you’re just trying to cheer me up…"

    show keitaro2_camp at p5_1
    show keitaro2 sad4 at p5_1
    show hiro2_camp at p5_2
    show hiro2 sad4 at p5_2
    with move

    show natsumi_camp at p5_3
    show natsumi normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi annoyed4 at p5_4
    show hunter_camp at p5_5
    show hunter normal2 at p5_5
    with dissolve

    voice audio.yoichi_v_annoyed5a2
    yi "Ugh! We’ve been looking all over for you two! Trying to sneak a lunch date without us, huh?!"

    hide keitaro2_camp
    hide keitaro2 sad4
    show keitaro_camp at p5_1
    show keitaro talking1 at p5_1
    voice audio.keitaro_v_greeting2
    k "Oh hey, guys! Haha! Come and have lunch with us!"

    show hunter talking3 at p5_5
    voice audio.hunter_v_compassion1b
    hu "It’s alright, Keitaro. We already had our meal! We’re actually here to bring you some news!"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p5_1
    show keitaro2 confused3 at p5_1
    voice audio.keitaro_v_surprised6
    k "Oh? What news?"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p5_3
    show natsumi2 thinking2 at p5_3
    voice audio.natsumi_v_thinking1
    n "It seems like the camp got lots of applications in the mail today! Scoutmaster Yoshi asked me if I could review them with him."
    n "Since there are so many, I thought it’d be fun if we all reviewed them together!"

    hide keitaro2_camp
    hide keiatro2 confused3
    show keitaro_camp at p5_1
    show keitaro amazed1 at p5_1
    voice audio.keitaro_v_oh4
    k "Oh, right! I saw Sir Aiden with all that mail earlier today. We were actually just reading a letter Hiro got from his family."

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p5_3
    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_aww1
    n "Aww~ That’s sweet, Hiro! Your family writes you letters~"
    n "I wish my family would do that! "

    show keitaro confused3 at p5_1
    voice audio.keitaro_v_oh4
    k "Oh, you don’t ever hear from your family, Natsumi?"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_unsure1
    n "Well, they’re not fond of sending letters or text messages, but I do call them from time to time!"
    n "Usually they just tell me stories about my siblings, so there’s not much to talk about anyways."

    hide hunter_camp
    hide hunter talking3
    show hunter2_camp at p5_5
    show hunter2 talking2 at p5_5
    voice audio.hunter_v_suspicious2
    hu "I don’t think I’ve ever gotten a letter from my parents, either. They’re probably too busy to send anything."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_3
    show natsumi2 thinking1 at p5_3
    voice audio.natsumi_v_thinking1
    n "What was the letter about, Hiro? Was your family just catching up?"

    show hiro2 sad5 at p5_2
    voice audio.hiro_v_well1
    hi "W-Well… not exactly…"

    show hiro2 sad2 at p5_2
    voice audio.hiro_v_thinking3a
    hi "My mom has been sick for quite a while now, and well… apparently she’s gotten worse…"
    hi "They had to transfer her to a new hospital all the way in the capital."

    show natsumi2 panic2 at p5_3
    voice audio.natsumi_v_worry4b
    n "Oh no, that’s terrible! I’m so sorry to hear that, Hiro."

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p5_5
    show hunter worry1 at p5_5
    voice audio.hunter_v_panic2
    hu "Is she going to be alright…?"

    show hiro2 sad4 at p5_2
    voice audio.hiro_v_conjunction2c
    hi "Well, my aunt said there was nothing to worry about… but I still can’t help but worry…"

    show hunter thinking2 at p5_5
    voice audio.hunter_v_thinking2
    hu "You seem really close to your mom, Hiro. It’s natural you’d worry."

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_rush4a
    yi "Ughh! Can we just go do those stupid applications for Sheriff Brokeback now?!"

    show hunter surprised1 at p5_5
    voice audio.hunter_v_surprised1
    hu "O-Oh! Yoichi’s right, we told Scoutmaster Yoshi we wouldn’t take long…"

    hide natsumi2_camp
    hide natsumi2 panic2
    show natsumi_camp at p5_3
    show natsumi talking2 at p5_3
    voice audio.natsumi_v_thinking2a
    n "Do the two of you want to tag along? We could use your help!"

    show hiro2 talking3 at p5_2
    voice audio.hiro_v_agree3b
    hi "A-Ah, sure… I need something to get this off my mind anyway."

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
    play music warm_touch loop

    show hiro2_camp at p7_1d
    show hiro2 sad1 at p7_1d
    show keitaro_camp at p7_3d
    show keitaro normal1 at p7_3d
    show natsumi_camp at p7_4d
    show natsumi tired2 at p7_4d
    show hunter_camp at p7_5d
    show hunter normal2 at p7_5d
    voice audio.natsumi_v_relief2
    n "Whew, who would’ve guessed there would be so much paperwork…"
    n "I’m glad we were able to finish it all in one day!"

    show hunter sigh2 at p7_5d
    voice audio.hunter_v_sigh3
    hu "We probably would have finished faster if Yoichi hadn’t quit right after the first application…"

    show keitaro laugh1 at p7_3d
    voice audio.keitaro_v_laugh4
    k "Ehehe, I guess we can’t expect any differently from Yoichi at this point."

    show hunter talking3 at p7_5d
    voice audio.hunter_v_amazed3
    hu "I’m impressed, though. There were so many new people pre-registering for next year’s batch!"

    show aiden2_camp at p7_6d
    show aiden2 talking1 at p7_6d
    show yoshinori_camp at p7_7d
    show yoshinori normal1 at p7_7d
    with dissolve

    voice audio.aiden_v_happy2
    a "I know, right?! It’s gonna be great having this place full of campers again~"
    a "We’ll probably have to do much bigger tour groups this time, just so we can cover everyone!"

    show yoshinori talking3 at p7_7d
    voice audio.yoshinori_v_agree3a
    yo "We’re going to be very busy preparing for the next summer camp these next few months, that’s for sure!"
    yo "We’re almost done for tonight, though – for now, can you go and file these applications on Sir Goro’s desk, Natsumi?"

    show natsumi talking4 at p7_4d
    voice audio.natsumi_v_agree2a
    n "Sure thing, Scoutmaster Yoshi! Can you help me out, Hunter?"

    show hunter smile2 at p7_5d
    voice audio.hunter_v_agree2b
    hu "Okay, Natsumi."

    hide natsumi_camp
    hide natsumi talking4
    hide hunter_camp
    hide hunter smile2
    with dissolve

    show hiro2_camp at p6_1
    show hiro2 sad1 at p6_1
    show keitaro_camp at p6_3
    show keitaro laugh1 at p6_3
    show aiden2_camp at p6_4
    show aiden2 talking1 at p6_4
    show yoshinori_camp at p6_6
    show yoshinori talking3 at p6_6
    with move

    hide aiden2_camp
    hide aiden2 talking1
    show aiden_camp at p6_4
    show aiden talking5 at p6_4
    voice audio.aiden_v_keitaro2
    a "Psst! Keitaro! "

    show keitaro surprised1 at p6_3
    voice audio.keitaro_v_aiden6
    k "O-Oh, what is it, Sir Aiden?"

    hide aiden_camp
    hide aiden talking5
    show aiden2_camp at p6_4
    show aiden2 confused2 at p6_4
    voice audio.aiden_v_worry1b
    a "What’s up with Hiro today? He’s been so quiet this evening… You two aren’t fighting again, are you?"

    show keitaro worry3 at p6_3
    voice audio.keitaro_v_denial4
    k "N-No, nothing like that! Hiro just got some bad news in that letter you gave me today is all…"

    voice audio.aiden_v_confused2a
    a "Eh? What kind of bad news?"

    hide keitaro_camp
    hide keitaro worry3
    show keitaro2_camp at p6_3
    show keitaro2 thinking1 at p6_3
    voice audio.keitaro_v_thinking1
    k "Ummm… Maybe it’s better if you ask him yourself? It’s kind of a personal matter for him."

    show aiden2 talking3 at p6_4
    voice audio.aiden_v_agree3a
    a "Alright, I understand!"

    show keitaro2_camp at p6_2
    show keitaro2 thinking1 at p6_2
    show aiden2_camp at p6_3
    show aiden2 talking3 at p6_3
    with move

    hide aiden2_camp
    hide aiden2 talking3
    show aiden_camp at p6_3
    show aiden talking1 at p6_3
    voice audio.aiden_v_compassion4c
    a "Hiro, my man! What’s on your mind today?"

    voice audio.keitaro_v_thinking1
    k "Hiro, Sir Aiden was worried about you since you’ve been so quiet today…"

    show aiden talking3 at p6_3
    voice audio.aiden_v_happy1
    a "Yeah! I’m not used to you being all down in the dumps like this! What’s going on?"

    show hiro2 sad2 at p6_1
    voice audio.hiro_v_thinking3a
    hi "It’s nothing, really… I just got some news about my mom…"
    hi "Apparently, her health condition got worse, so she had to be transferred to another hospital in the capital…"

    hide aiden_camp
    hide aiden talking3
    show aiden2_camp at p6_3
    show aiden2 sad4 at p6_3
    voice audio.aiden_v_sympathy1
    a "Oh, crap…. That sucks, little dude… I’m sorry to hear that…"

    show hiro2 sad4 at p6_1
    voice audio.hiro_v_conjunction2a
    hi "W-Well… My aunt says I shouldn’t worry, but I can’t help but think about it…"

    show hiro2_camp at p4_1
    show hiro2 sad4 at p4_1
    show keitaro2_camp at p4_2
    show keitaro2 thinking1 at p4_2
    show aiden2_camp at p4_3
    show aiden2 sad4 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori talking5 at p4_4
    with move

    voice audio.yoshinori_v_sympathy1
    yo "Sorry to interrupt, but I couldn’t help but overhear your chat."
    yo "I hope your mother feels better soon, Hiro."

    show hiro2 compassion2 at p4_1
    voice audio.hiro_v_gratitude1
    hi "Thank you, Scoutmaster Yoshi."

    show yoshinori thinking1 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "You said that she’s staying at the capital, correct? "

    show hiro2 talking3 at p4_1
    voice audio.hiro_v_agree4b
    hi "Y-Yeah… It’s gonna be a long way there so I might not be able to visit her for a while…"

    show yoshinori thinking1 at p4_4
    voice audio.yoshinori_v_conjunction2a
    yo "Actually, I have plans to go to the capital to renew some of the legal documents for the camp."

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "I wanted to wait until I had more of a reason to go, but this could be perfect!"
    yo "If you’re worried about your mom, why don’t we go and visit her? "

    hide hiro2_camp
    hide hiro2 talking3
    show hiro_camp at p4_1
    show hiro surprised1 at p4_1
    voice audio.hiro_v_doubt2
    hi "What?! Really!?"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p4_4
    show yoshinori2 confident1 at p4_4
    voice audio.yoshinori_v_agree2b
    yo "Of course! I can drive you there myself! "

    hide aiden2_camp
    hide aiden2 sad4
    show aiden_camp at p4_3
    show aiden grin1 at p4_3
    voice audio.aiden_v_excited2
    a "Isn't that great, little chef? Looks like Scoutmaster Yoshi has saved the day again!"

    hide yoshinori2_camp
    hide yoshinori2 confident1
    show yoshinori_camp at p4_4
    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_conjunction6a
    yo "We’ll only be able to stay for a few hours. And I’ll be leaving you under your family’s care while I run my errands."
    yo "So are you up for it, Hiro?"

    show hiro excited1 at p4_1

    hi "Yes, Scoutmaster Yoshi! That would be so perfect! "
    hi "I’m so excited! I’m gonna be able to visit my mom!!"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "I’m so excited! I’m gonna be able to visit my mom!!{fast}"
        "It's a long way there.":
            $ working = True
            $ score_hiro -= 2
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at p4_2
            show keitaro talking3 at p4_2
            voice audio.keitaro_v_agree4b
            k "It’s just like you said earlier, Hiro. It’s kind of a long way there…"

            show keitaro confused3 at p4_2
            voice audio.keitaro_v_thinking5a
            k "Won't she get upset if you go all that way for just a short visit?"
            k "The last thing that your mom wants is for you to be that worried about her, you know."

            show hiro talking1 at p4_1
            voice audio.hiro_v_idea2
            hi "Oh I know! How about you tag along with me, Keitaro?"

            hide keitaro_camp
            hide keitaro confused3
            show keitaro2_camp at p4_2
            show keitaro2 talking2 at p4_2
            voice audio.keitaro_v_thinking5a
            k "I think you should ask Scoutmaster Yoshi for permission first before inviting me..."

            show hiro talking2 at p4_1
            voice audio.hiro_v_surprised1a
            hi "Oh! Can Keitaro come, Scoutmaster Yoshi?!"
            hi "My mom knows him, so she’ll be extra happy to see him again!"

            show yoshinori talking1 at p4_4
            voice audio.yoshinori_v_agree2a
            yo "Sure! I don’t see why not."
            yo "But as soon as we get there, I don’t want you two wandering around without any supervision, alright?!"

            show hiro confident3 at p4_1
            voice audio.hiro_v_rush1
            hi "Come on, Scoutmaster Yoshi! We’re not kids anymore! "
        "She would be happy to see you.":
            $ working = True
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at p4_2
            show keitaro talking1 at p4_2
            voice audio.keitaro_v_glad1
            k "That’s great, Hiro! I’m sure your mom will be so happy to see you again!"

            show hiro surprised1 at p4_1
            voice audio.hiro_v_idea2
            hi "Oh I know! How about you tag along with me, Keitaro?"

            show keitaro talking2 at p4_2
            voice audio.keitaro_v_oh3
            k "Oh! I don’t mind! It’s been a while since the last time I saw her!"

            show hiro excited2 at p4_1
            voice audio.hiro_v_excited1
            hi "Oh, boy! You don’t know how happy she’ll be to see you again!"

            hide keitaro_camp
            hide keitaro talking2
            show keitaro2_camp at p4_2
            show keitaro2 confused3 at p4_2
            voice audio.keitaro_v_thinking5a
            k "Although… Is it alright for me to tag along, Scoutmaster Yoshi? "

            show yoshinori talking1 at p4_4
            voice audio.yoshinori_v_agree2a
            yo "Sure! I don’t see why not."
            yo "But as soon as we get there, I don’t want you two wandering around without any supervision, alright?!"

            show hiro confident3 at p4_1
            voice audio.hiro_v_rush1
            hi "Come on, Scoutmaster Yoshi! We’re not kids anymore! "
        "Can I go with you?":
            $ working = True
            $ score_hiro += 1
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at p4_2
            show keitaro excited2 at p4_2
            voice audio.keitaro_v_oh3
            k "Oh! Can I go with you too, Hiro?!"
            k "It’s been a while since the last time I saw Mrs. Akiba!"

            show keitaro talking1 at p4_2
            voice audio.keitaro_v_thinking5a
            k "I already miss her so much!"

            show hiro excited2 at p4_1
            voice audio.hiro_v_excited1
            hi "Oh, boy! You don’t know how much she misses you too!"

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at p4_2
            show keitaro2 thinking1 at p4_2
            voice audio.keitaro_v_but1
            k "But I think you should ask Scoutmaster Yoshi for permission first before I tag along."

            show hiro talking2 at p4_1
            voice audio.hiro_v_surprised1a
            hi "Oh! Can Keitaro come, Scoutmaster Yoshi?!"
            hi "My mom knows him, so she’ll be extra happy to see him again!"

            show yoshinori talking1 at p4_4
            voice audio.yoshinori_v_agree2a
            yo "Of course! "
            yo "I’m sure Hiro will be much happier with your company!"

            show hiro amazed2 at p4_1
            voice audio.hiro_v_happy1
            hi "Alright!"
        "I'll go with you.":
            $ working = True
            $ score_hiro += 2
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at p4_2
            show keitaro excited2 at p4_2
            voice audio.keitaro_v_oh4
            k "Oh, I’d love to go, Hiro!"
            k "It’s been a while since the last time I saw Mrs. Akiba!"

            show keitaro talking1 at p4_2
            voice audio.keitaro_v_thinking5a
            k "I already miss her so much!"

            show keitaro confused3 at p4_2
            voice audio.keitaro_v_yoshinori1
            k "Scoutmaster Yoshi! Is it alright for me to tag along with Hiro on your trip to the capital?"

            show hiro excited2 at p4_1
            voice audio.hiro_v_agree4c
            hi "Yeah, Scoutmaster Yoshi! My mom knows him, so she’ll be extra happy to see him again!"

            show yoshinori talking1 at p4_4
            voice audio.yoshinori_v_agree2a
            yo "Of course! "
            yo "I'm sure Hiro will be much happier with you around!"

            show hiro amazed2 at p4_1
            voice audio.hiro_v_happy1
            hi "Alright!"
    show yoshinori confident1 at p4_4
    voice audio.yoshinori_v_ignored1
    yo "Then it’s settled! We’ll leave first thing tomorrow morning!"

    hide hiro_camp
    hide hiro amazed2
    hide hiro confident3
    show hiro2_camp at p4_1
    show hiro2 confused1 at p4_1
    voice audio.hiro_v_question3
    hi "Ehh? Can’t we leave now? So that we can arrive there by morning?"

    show yoshinori talking5 at p4_4
    voice audio.yoshinori_v_conjunction4a
    yo "As a matter of fact, I’d love to but… I’m not really comfortable driving at night."

    hide keitaro2_camp
    hide keitaro2 thinking1
    hide keitaro2 confused3
    hide keitaro2 talking2
    show keitaro_camp at p4_2
    show keitaro talking1 at p4_2
    voice audio.keitaro_v_compassion10
    k "It’s alright, Scoutmaster Yoshi! We still have to prepare gifts for Mrs. Akiba, anyways!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_1
    show hiro excited1 at p4_1
    voice audio.hiro_v_celebrate1
    hi "Oh, yeah! This is so exciting~ I can’t wait for my mom to see Keitaro again!"
    hi "Speaking of gifts, we can bring her some of the cookies that we made from the campaign! I’ll just buy them from you, Bro-Aiden!"

    hide aiden_camp
    hide aiden grin1
    show aiden2_camp at p4_3
    show aiden2 confused2 at p4_3
    voice audio.aiden_v_confused1a
    a "Ehh? No need for that! They’re her recipe after all~ I couldn’t charge her for that!"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_agree6a
    yo "Alright! You two run along and get some sleep – it’s a long drive, so we’ll need to leave early."
    yo "While I’m gone, watch over the campers for me, alright Aiden?"

    hide aiden2_camp
    hide aiden2 confused2
    show aiden_camp at p4_3
    show aiden talking1 at p4_3
    voice audio.aiden_v_agree2a
    a "You got it, Yoshi!"

    scene cg black with fade
    k "{i}Hiro’s mood changed so quickly the second he found out we would go see his mom!{/i}"
    k "{i}It must really mean a lot that I go and see her with him…{/i}"
    k "{i}I can’t wait to see Mrs. Akiba again!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day32_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
