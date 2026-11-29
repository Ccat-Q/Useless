label day16_yoichi:
    $ day = timeline_day16
    $ day_num = "Day 16"
    $ time = timeline_timeday
    scene bg_tent_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop

    play sound doublewhistle
    show yoshinori2_swim at center
    show yoshinori2 talking1 at center
    voice audio.yoshinori_v_greeting1
    yo "Wake up, scouts! Wake up!"

    show yoshinori2_swim at p6_6
    show yoshinori2 talking1 at p6_6
    with move

    show keitaro2_sleep at p5_1
    show keitaro2 tired3 at p5_1
    show natsumi_sleep at p5_2
    show natsumi surprised1 at p5_2
    show hunter2_sleep at p5_3
    show hunter2 tired1 at p5_3
    show hiro2_sleep at p5_4
    show hiro2 tired1 at p5_4
    with dissolve

    voice audio.hunter_v_mnn1b1
    hu "......"

    voice audio.keitaro_v_mnn1a
    k "Mmnn...."

    show yoshinori2 laugh1 at p6_6
    voice audio.yoshinori_v_excited2
    yo "It’s time for a surprise activity! Get your spirits up!"

    voice audio.natsumi_v_surprised1
    n "A surprise activity?"

    voice audio.hiro_v_doubt4
    hi "I thought we were here for a vacation...?"

    show yoshinori2 talking1 at p6_6
    voice audio.yoshinori_v_agree4a
    yo "Indeed! But this activity is guaranteed ‘fun’! "
    yo "I want you all to get changed into your swimwear! Be ready in five minutes, okay?!"

    hide yoshinori2_swim
    hide yoshinori2 talking1
    with dissolve

    show keitaro2_sleep at p4_1
    show keitaro2 tired3 at p4_1
    show natsumi_sleep at p4_2
    show natsumi panic1 at p4_2
    show hunter2_sleep at p4_3
    show hunter2 tired1 at p4_3
    show hiro2_sleep at p4_4
    show hiro2 tired1 at p4_4
    with move

    voice audio.natsumi_v_panic2
    n "Ehh?! Five minutes?! That’s barely enough time to get ready!"

    show natsumi angry2 at p4_2
    voice audio.natsumi_v_impatient2
    n "Guys, guys, come on! Wake up! We don’t have much time to prepare!"

    show hiro2 relief3 at p4_4
    voice audio.hiro_v_compassion2
    hi "R-Relax, Natsumi… I doubt Scoutmaster Yoshi really wanted us ready that fast…"

    show hiro2 confident2 at p4_4
    voice audio.hiro_v_conjunction2c
    hi "Besides, shouldn’t you be worried about something else? Stupid Wolfboy isn’t even here, after all…"

    show natsumi surprised3 at p4_2
    voice audio.natsumi_v_question3a
    n "W-What…?! Where’s Yoichi?!"

    hide hunter2_sleep
    hide hunter2 tired1
    show hunter_sleep at p4_3
    show hunter talking2 at p4_3
    voice audio.hunter_v_doubt2
    hu "I saw him get up earlier, Natsumi. I thought he just went outside to use the bathroom but he hasn’t come back yet."

    hide natsumi_sleep
    hide natsumi surprised3
    show natsumi2_sleep at p4_2
    show natsumi2 sigh1 at p4_2
    voice audio.natsumi_v_sigh3
    n "*sigh* Where did he run off to this time…?"

    hide hiro2_sleep
    hide hiro2 confident2
    show hiro_sleep at p4_4
    show hiro confident1 at p4_4
    voice audio.hiro_v_hmph2
    hi "Pfft! He’s probably just somewhere in the forest again peeing on every tree he passes!"

    show hunter talking3 at p4_3
    voice audio.hunter_v_err1b3
    hu "That sounds gross, Hiro… You always compare Yoichi to a dog…"

    hide hiro_sleep
    hide hiro confident1
    show hiro2_sleep at p4_4
    show hiro2 talking3 at p4_4
    voice audio.hiro_v_conjunction2d
    hi "Well, isn’t he one?"

    hide natsumi2_sleep
    hide natsumi2 sigh1
    show natsumi_sleep at p4_2
    show natsumi talking4 at p4_2
    voice audio.natsumi_v_conjunction4
    n "Either way, we need to go look for him! The scoutmasters will do a headcount later on, and we’ll be in trouble if our tent isn’t fully accounted for!"

    $ shuffle_menu()
    $ working = False
    menu:
        n "Either way, we need to go look for him! The scoutmasters will do a headcount later on, and we’ll be in trouble if our tent isn’t fully accounted for!{fast}"
        "I know where he is!":
            $ working = True
            $ score_yoichi += 1
            hide keitaro2_sleep
            hide keitaro2 tired3
            show keitaro_sleep at p4_1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_confident2
            k "I think I know where Yoichi is! I’ll go fetch him, Natsumi!"

            show natsumi talking1 at p4_2
            voice audio.natsumi_v_gratitude2
            n "Really, Keitaro? That would be helpful!"

            voice audio.keitaro_v_agree2
            k "Yeah, I don’t mind! After all, it would be really suspicious if we all went to go look for Yoichi all at once."
        "I can go look for him.":
            $ working = True
            $ score_yoichi += 1
            hide keitaro2_sleep
            hide keitaro2 tired3
            show keitaro_sleep at p4_1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_confident2
            k "I can go look for Yoichi, Natsumi!"

            show natsumi talking1 at p4_2
            voice audio.natsumi_v_gratitude2
            n "Really, Keitaro? That would be helpful!"

            voice audio.keitaro_v_agree2
            k "Yeah, I don’t mind! After all, it would be really suspicious if we all went to go look for Yoichi all at once."
        "We can't be late for the activity.":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro2_sleep
            hide keitaro2 tired3
            show keitaro_sleep at p4_1
            show keitaro talking3 at p4_1
            voice audio.keitaro_v_worry2b
            k "We’re gonna be late for the activity if we all look for him."

            show keitaro talking1 at p4_1
            voice audio.keitaro_v_confident2
            k "Maybe I should look for him alone and try to get him back before the activity starts."
            k "I may know where to find him, anyway!"
        "No one will notice he's gone, anyway!":
            $ working = True
            $ score_yoichi -= 2
            hide keitaro2_sleep
            hide keitaro2 tired3
            show keitaro_sleep at p4_1
            show keitaro talking2 at p4_1
            voice audio.keitaro_v_unsure3
            k "Maybe we don’t have to… No one will notice that Yoichi’s gone, anyway!"

            show hunter talking1 at p4_3
            voice audio.hunter_v_denial5
            hu "But it’s just like Natsumi said… We won’t know what to tell to the scoutmasters once they do a headcount…"

            show hiro2 annoyed4 at p4_4
            voice audio.hiro_v_sigh1
            hi "*sigh* What else is new? Wolfboy is causing trouble for everyone as usual."

            show keitaro talking1 at p4_1
            voice audio.keitaro_v_confident2
            k "Maybe I should look for him alone and try to get him back before the activity starts."
            k "I may know where to find him, anyway!"
    show keitaro talking1 at p4_1
    voice audio.keitaro_v_dontworry2
    k "Don’t worry. I won’t take long! If the scoutmasters ask, just tell them that we went to the bathroom!"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_agree5a
    n "A-Alright…!"

    hide keitaro_sleep
    hide keitaro talking1
    with dissolve

    show natsumi_sleep at left
    show natsumi talking1 at left
    show hunter_sleep at center
    show hunter normal1 at center
    show hiro2_sleep at right
    show hiro2 annoyed4 at right
    with move

    hide natsumi_sleep
    hide natsumi talking1
    show natsumi2_sleep at left
    show natsumi2 thinking3 at left
    n "..."

    hide hiro2_sleep
    hide hiro2 annoyed4
    show hiro_sleep at right
    show hiro angry3 at right
    voice audio.hiro_v_boastful2
    hi "I told you guys, Keitaro is already following in that stupid Wolfboy’s footsteps…"

    show hiro angry1 at right
    voice audio.hiro_v_ugh2
    hi "I can't believe he's making excuses for him! "

    show hunter thinking2 at center
    voice audio.hunter_v_thinking3
    hu "I think Keitaro is just looking out for him. Yoichi is our friend too, after all."

    show hunter relief2 at center
    hu "In fact, Keitaro does his best to look after all of us, even though we each have our flaws."

    hide natsumi2_sleep
    hide natsumi2 thinking3
    show natsumi_sleep at left
    show natsumi talking1 at left
    voice audio.natsumi_v_agree3a
    n "I agree! Keitaro is just treating Yoichi the way he would treat any of us!"

    show hiro angry3 at right
    voice audio.hiro_v_agree4a
    hi "I know that… It’s just that I don’t want him getting into trouble because of that stupid Wolfboy…"

    show natsumi relief4 at left
    voice audio.natsumi_v_unsure1
    n "Well, we can’t really stop Keitaro once he sets his mind on something…"

    show hunter talking1 at center
    voice audio.hunter_v_confident1
    hu "That’s why we just have to trust him. I’m sure Keitaro won’t do anything that will put himself or any of us in trouble…"

    hide hiro_sleep
    hide hiro angry3
    show hiro2_sleep at right
    show hiro2 sigh3 at right
    voice audio.hiro_v_sigh1
    hi "*sigh* You guys are right… "

    show natsumi talking4 at left

    n "Well, we should prepare for now! I’m sure Keitaro will catch up and bring Yoichi back before today’s activity begins! "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop


    show keitaro2_swim at center
    show keitaro2 thinking1 at center
    show keitaro_camera2 at center
    voice audio.keitaro_v_thinking5a
    k "Let’s see… Yoichi should be here somewhere…"
    k "He must have went out to feed Yuki… "

    show keitaro2_swim at p5_1
    show keitaro2 thinking1 at p5_1
    show keitaro_camera2 at p5_1
    with move

    show yoichi2_swim at p5_4
    show yoichi2 confused1 at p5_4
    show yuki_normal at p5_5
    show yuki normal at p5_5
    with dissolve

    hide keitaro2_swim
    hide keitaro2 thinking1
    hide keitaro_camera2
    show keitaro_swim at p5_1
    show keitaro surprised1 at p5_1
    show keitaro_camera1 at p5_1
    voice audio.keitaro_v_yoichi7
    k "A-Ah! Yoichi! There you are!"

    show keitaro_swim at left
    show keitaro surprised1 at left
    show keitaro_camera1 at left
    show yoichi2_swim at center
    show yoichi2 angry1 at center
    show yuki_normal at right
    show yuki normal at right
    with move

    voice audio.yoichi_v_confused1
    yi "H-Huh? You followed me again?!"

    show keitaro talking2 at left
    voice audio.keitaro_v_well1
    k "I just came to pick you up! Scoutmaster Yoshi is gathering us for an activity today! It’d be great if you would tag along!"

    hide yoichi2_swim
    hide yoichi2 angry1
    show yoichi_swim at center
    show yoichi confused1 at center
    voice audio.yoichi_v_question1a
    yi "What? I thought we were here for a vacation?!"

    show keitaro talking1 at left
    voice audio.keitaro_v_conjunction2a
    k "Actually, I thought that too! But I guess Scoutmaster Yoshi has prepared something special for us!"
    k "It’s probably something we don’t usually do!"

    show keitaro excited2 at left
    voice audio.keitaro_v_excited2
    k "I actually loaded my camera with extra film today! This is gonna be so much fun!"

    hide yoichi_swim
    hide yoichi confused1
    show yoichi2_swim at center
    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_lame1
    yi "I’ll pass. I don’t want to do another boring activity."

    hide keitaro_swim
    hide keitaro excited2
    hide keitaro_camera1
    show keitaro2_swim at left
    show keitaro2 confused3 at left
    show keitaro_camera2 at left
    voice audio.keitaro_v_surprised9
    k "Ehh? Why not? Aren’t you curious about it? "

    hide keitaro2_swim
    hide keitaro2 confused3
    hide keitaro_camera2
    show keitaro_swim at left
    show keitaro confused3 at left
    show keitaro_camera1 at left
    k "“Special activity” sounds really exciting, don’t you think?"

    show yoichi2 angry3 at center
    voice audio.yoichi_v_disagree2
    yi "Nope. Don’t care. Never will."

    show keitaro sad5 at left
    voice audio.keitaro_v_aah2
    k "A-Ahh… "

    hide keitaro_swim
    hide keitaro sad5
    hide keitaro_camera1
    show keitaro2_swim at left
    show keitaro2 sad2 at left
    show keitaro_camera2 at left
    show yoichi2 talking4 at center
    voice audio.yoichi_v_thinking2
    yi "You seem to be really looking forward to it though. Just go on and do it without me."
    yi "…"

    show yoichi2 tired1 at center
    voice audio.yoichi_v_rush4c
    yi "Oh, come on. Don’t give me that look! You know I hate doing these activities."

    voice audio.keitaro_v_agree5c
    k "I see…"

    show yoichi2 annoyed3 at center
    voice audio.yoichi_v_apology3
    yi "Hmph…"

    hide yoichi2_swim
    hide yoichi2 annoyed3
    show yoichi_swim at center
    show yoichi annoyed1 at center
    voice audio.yoichi_v_thinking2
    yi "W-What is it about anyway? "

    hide keitaro2_swim
    hide keitaro2 sad2
    hide keitaro_camera2
    show keitaro_swim at left
    show keitaro sad4 at left
    show keitaro_camera1 at left
    voice audio.keitaro_v_thinking5a
    k "I’m not sure yet…"

    voice audio.yoichi_v_question1c2
    yi "How can you get excited if you don’t even know what the activity’s about?"

    show yoichi angry1 at center
    voice audio.yoichi_v_hehe5
    yi "Knowing Sheriff Brokeback’s shenanigans, it’s gonna be something lame again!"

    show keitaro worry2 at left
    voice audio.keitaro_v_well2
    k "W-Well… I haven’t really taken a lot of pictures for this trip yet… So, I thought that today’s activity will make my album more interesting!"

    show keitaro talking2 at left
    k "You did say moving around is good for the body, right? It’s better than just sitting around and doing nothing!"

    hide yoichi_swim
    hide yoichi angry1
    show yoichi2_swim at center
    show yoichi2 awkward2 at center
    voice audio.yoichi_v_surprised2
    yi "Ghk… You really like cornering me, don’t you…?"

    hide yoichi2_swim
    hide yoichi2 awkward2
    show yoichi_swim at center
    show yoichi talking1 at center
    voice audio.yoichi_v_disagree2
    yi "But no can do! I’m staying here and nothing will change my mind! I wanna hang out with Yuki here after all."

    show yoichi talking2 at center
    voice audio.yoichi_v_hah1
    yi "Isn’t that right, Yuki?"

    show yuki happy at right
    voice audio.yuki_v_bark3
    y "*bark*"

    k "{i}(I have to convince Yoichi to attend the activity or else the scoutmasters will get suspicious and start looking for him… I don’t want Yoichi to get caught hanging out with Yuki…!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(I have to convince Yoichi to attend the activity or else the scoutmasters will get suspicious and start looking for him… I don’t want Yoichi to get caught hanging out with Yuki…!){fast}{/i}"
        "You might get caught hanging out with Yuki...":
            $ working = True
            $ score_yoichi -= 1
            show keitaro worry2 at left
            voice audio.keitaro_v_yoichi6
            k "I’m really worried that the scoutmasters will look for you and catch you hanging out with Yuki…"

            show keitaro talking3 at left

            k "Scoutmaster Yoshi told you to make sure no one else sees her, remember…?"

            hide yoichi_swim
            hide yoichi talking2
            show yoichi2_swim at center
            show yoichi2 sigh1 at center
            voice audio.yoichi_v_sigh1
            yi "*sigh*"
        "You're just being lazy.":
            $ working = True
            $ score_yoichi -= 2
            show keitaro confused3 at left
            voice audio.keitaro_v_confused1
            k "Are you sure you’re not just being lazy?"

            show yoichi talking1 at center
            voice audio.yoichi_v_insult1
            yi "Weren’t you listening? I’d rather hang out with Yuki than play along with those scoutmasters and their boring activities!"
        "It won't be fun at all if you're not there.":
            $ working = True
            $ score_yoichi += 1
            show keitaro sad2 at left
            voice audio.keitaro_v_but1
            k "If you’re not there… it won’t be fun at all."

            hide yoichi_swim
            hide yoichi talking2
            show yoichi_swim_blush1 at center
            show yoichi surprised1 at center
            voice audio.yoichi_v_surprised4
            yi "...!"

            hide yoichi_swim_blush1
            hide yoichi surprised1
            show yoichi2_swim_blush1 at center
            show yoichi2 shy2 at center
            voice audio.yoichi_v_conjunction1a1
            yi "W-Well, if you want to hang out with me so much, then ditch that stupid activity!"

            hide keitaro_swim
            hide keitaro sad2
            hide keitaro_camera1
            show keitaro2_swim at left
            show keitaro2 sad4 at left
            show keitaro_camera2 at left
            voice audio.keitaro_v_aww1
            k "Aww…"

            show yoichi2 shy3 at center
            yi "..."
        "But I want to hang out with you too...":
            $ working = True
            $ score_yoichi += 2
            show keitaro worry1 at left
            voice audio.keitaro_v_but1
            k "But I really want to hang out with you… "

            hide yoichi_swim
            hide yoichi talking2
            show yoichi_swim_blush1 at center
            show yoichi surprised1 at center
            voice audio.yoichi_v_surprised4
            yi "...!"

            hide yoichi_swim_blush1
            hide yoichi surprised1
            show yoichi2_swim_blush1 at center
            show yoichi2 shy2 at center
            voice audio.yoichi_v_conjunction1a1
            yi "W-Well, if you want to hang out with me so much, then ditch that stupid activity!"

            hide keitaro_swim
            hide keitaro worry1
            hide keitaro_camera1
            show keitaro2_swim at left
            show keitaro2 sad4 at left
            show keitaro_camera2 at left
            voice audio.keitaro_v_aww1
            k "Aww…"

            show yoichi2 shy3 at center
            yi "..."
    hide keitaro2_swim
    hide keitaro2 sad4
    hide keitaro_camera2
    show keitaro_swim at left
    show keitaro shy1 at left
    show keitaro_camera1 at left
    voice audio.keitaro_v_rush3c
    k "Come on, Yoichi! Do the activity with me just this one time, pleaseee?! "

    hide yoichi2_swim_blush1
    hide yoichi2 shy2
    hide yoichi_swim
    hide yoichi talking1
    show yoichi2_swim at center
    show yoichi2 sigh1 at center
    voice audio.yoichi_v_annoyed5b2
    yi "Ughhh… "

    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_annoyed3
    yi "You won’t stop until I say yes, will you?"

    show keitaro talking2 at left
    voice audio.keitaro_v_agree3
    k "That’s right!"

    show yoichi2 sigh1 at center
    voice audio.yoichi_v_sigh2
    yi "*sigh*"

    show yoichi2 angry1 at center
    voice audio.yoichi_v_agree3a
    yi "Okay, fine. Jeez…"

    show keitaro talking1 at left
    voice audio.keitaro_v_celebrate1
    k "Yay! I’m so happy! We’ll finally do an activity together!"

    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_whatever2
    yi "Whatever! Let’s just go."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene beach_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop

    show hiro_swim at p5_1
    show hiro normal1 at p5_1
    show hunter_swim at p5_2
    show hunter normal2 at p5_2
    show natsumi_swim at p5_3
    show natsumi normal2 at p5_3

    show yoichi2_swim at p5_4
    show yoichi2 normal1 at p5_4
    show keitaro_swim at p5_5
    show keitaro excited2 at p5_5
    show keitaro_camera1 at p5_5
    with dissolve

    voice audio.keitaro_v_surprised11
    k "Oh, we made it just in time! Everybody has already gathered!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_greeting2
    n "There you two are! I was getting worried you might not show up!"

    show hiro talking3 at p5_1
    voice audio.hiro_v_laugh2
    hi "Good job fishing out Wolfboy, Keitaro."

    show hiro talking2 at p5_1

    hi "Did you have to put him on a leash like a real dog?"

    hide yoichi2_swim
    hide yoichi2 normal1
    show yoichi_swim at p5_4
    show yoichi angry1 at p5_4
    voice audio.yoichi_v_rage1
    yi "Shut the hell up, Torch-head!"

    show hunter talking2 at p5_2

    hu "Settle down, guys. I think the scoutmasters are about to announce something."

    hide hiro_swim
    hide hiro talking2
    hide hunter_swim
    hide hunter talking2
    hide natsumi_swim
    hide natsumi talking1
    hide yoichi_swim
    hide yoichi talking2
    hide keitaro_swim
    hide keitaro excited2
    hide keitaro_camera1
    with dissolve

    show goro_swim at p4_1
    show goro normal1 at p4_1
    show yuri_swim at p4_2
    show yuri normal1 at p4_2
    show yoshinori_swim at p4_3
    show yoshinori normal1 at p4_3
    show aiden2_swim at p4_4
    show aiden2 normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_assemble1
    yo "Alright! Listen up!"

    hide yoshinori_swim
    hide yoshinori normal1
    show yoshinori2_swim at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_request2
    yo "I have an announcement for all of you!"

    hide yuri_swim
    hide yuri normal1
    show yuri2_swim at p4_2
    show yuri2 fangirl13 at p4_2
    voice audio.yuri_v_kyaa3
    yu "Kyaa~!!! I still can’t get over the fact that everyone’s almost naked right in front of me~"
    yu "Is this real life? Is this just fantasy? Caught in a landslide, no escape from reality~"

    hide yoshinori2_swim
    hide yoshinori2 talking1
    show yoshinori_swim at p4_3
    show yoshinori awkward2 at p4_3
    voice audio.yoshinori_v_yuri2
    yo "Yuri…"

    show yuri2 fangirl15 at p4_2
    voice audio.yuri_v_laugh2a1
    yu "Open your ass-"

    show yoshinori annoyed2 at p4_3
    voice audio.yoshinori_v_yuri5b
    yo "OKAY! I think we’ve heard enough, Yuri!"

    show aiden2 confused1 at p4_4
    voice audio.aiden_v_thinking2
    a "Did she forget to eat her breakfast again?"

    hide yoshinori_swim
    hide yoshinori annoyed2
    show yoshinori2_swim at p4_3
    show yoshinori2 talking3 at p4_3
    voice audio.Yoshinori_v_conjunction1b
    yo "As I was saying! I’ve gathered you all this morning for a surprise activity!"
    yo "I know we told you guys that this trip was supposed to be a vacation but I guarantee that this activity is fun and filled with excitement!"

    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_scout1d1
    yo "We’re going to have a badge-earning activity!"
    yo "I have here a list of possible badges you can earn! Each of the badges corresponds to certain tasks or good deeds you have to do in order for you to earn them!"

    show aiden2 talking1 at p4_4
    voice audio.aiden_v_excited2
    a "Yoshi has been working on these extra-special badges just for you guys!"

    show yoshinori2 grin1 at p4_3
    voice audio.yoshinori_v_right1
    yo "Ah, yes! These badges are carefully hand-crafted, definitely one of a kind!"
    yo "You campers don’t have to worry about the category of the tasks since I’ve made sure we’ve got a badge for each of your varying interests!"

    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "There’s no failing in this activity! I just want you all to discover yourselves better and be rewarded for the effort you exert!"
    yo "What’s amazing is you get to keep the badges that you earn even after your program here in Camp Buddy!"

    hide goro_swim
    hide goro normal1
    show goro2_swim at p4_1
    show goro2 talking2 at p4_1
    voice audio.goro_v_assemble1b
    g "I want to make a small announcement too before we proceed with the activity!"
    g "Scoutmaster Yoshinori is doing his best to give all of you the greatest possible experience from this summer camp program! "

    show goro2 angry2 at p4_1
    voice audio.goro_v_request4
    g "Don’t you dare let him down and give it your best shot!"
    g "Keep in mind that I will be observing this activity with my full attention!"

    hide yoshinori2_swim
    hide yoshinori2 talking1
    show yoshinori_swim at p4_3
    show yoshinori surprised2 at p4_3
    voice audio.yoshinori_v_goro3
    yo "Sir...!"

    show aiden2 surprised4 at p4_4
    voice audio.aiden_v_impressed2
    a "Wow, Gramps! That probably was the nicest thing you’ve ever said to Yoshi."

    hide goro2_swim
    hide goro2 angry2
    show goro_swim at p4_1
    show goro angry9 at p4_1
    voice audio.goro_v_annoyed2b
    g "I told you. Stop calling me Gramps!"
    g "I-I’m not that old…"

    hide yoshinori_swim
    hide yoshinori surprised2
    show yoshinori2_swim at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_campers1c
    yo "Campers! Take your time deciding which of these special badges you want to earn! Your choices have to be based on what individually defines you!"
    yo "Your scoutmasters will be waiting for each of you!"

    show yoshinori2 grin1 at p4_3

    yo "Dismissed!"

    hide yoshinori2_swim
    hide yoshinori2 grin1
    hide goro_swim
    hide goro angry9
    hide aiden2_swim
    hide aiden2 surprised4
    hide yuri2_swim
    hide yuri2 fangirl15
    with dissolve

    show natsumi_swim at p5_1
    show natsumi grin2 at p5_1
    show hiro_swim at p5_2
    show hiro amazed1 at p5_2
    show hunter_swim at p5_3
    show hunter smile1 at p5_3
    show keitaro_swim at p5_4
    show keitaro excited2 at p5_4
    show keitaro_camera1 at p5_4
    show yoichi_swim at p5_5
    show yoichi normal1 at p5_5
    with dissolve

    voice audio.hiro_v_impressed2
    hi "Oh, that sounds cool!"

    show hiro excited1 at p5_2
    voice audio.hiro_v_laugh2
    hi "I’ve never earned a badge before! Those are the things you always carry around, right, Natsumi?"

    show natsumi relief5 at p5_1
    voice audio.natsumi_v_agree3a
    n "Oh, yes! All my badges are displayed on my sash!"

    show yoichi angry4 at p5_5
    voice audio.yoichi_v_surprised2a
    yi "ARGHHH!!! I knew it was something lame again!"

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_excited3
    k "Come on, Yoichi! This is really exciting! Aren’t you excited to earn your first badge!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_laugh3
    n "I think Yoichi can learn a thing or two from Keitaro about being enthusiastic with camp activities!"

    hide yoichi_swim
    hide yoichi angry4
    show yoichi2_swim at p5_5
    show yoichi2 sigh1 at p5_5
    voice audio.yoichi_v_sigh1
    yi "*sigh* Here we go again…"

    show natsumi talking4 at p5_1
    voice audio.natsumi_v_excited1
    n "I know I’ve told you this before but earning badges isn’t as bad as you think, Yoichi! The honor of getting one is very fulfilling!"

    show hunter talking1 at p5_3
    voice audio.hunter_v_agree1c
    hu "Yeah… I remember Natsumi showed everyone his badge collection before. He already has a lot."

    show hiro talking2 at p5_2
    voice audio.hiro_v_agree2d
    hi "I think he’s already pretty much aced this badge collection thingy."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_conjunction2
    n "There’s a couple of badges I haven’t earned yet, so I’m planning to finish it really soon!"

    hide yoichi2_swim
    hide yoichi2 sigh1
    show yoichi_swim at p5_5
    show yoichi talking5 at p5_5
    voice audio.yoichi_v_confused1
    yi "What’s the point of collecting them?! Those scoutmasters will never run out of new badges for you to earn anyway! "

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_thinking3
    k "I remember you mentioned that you haven’t earned a badge yet, Yoichi."

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_agree9a1
    yi "Yeah. And I don’t plan to get one."

    hide keitaro_swim
    hide keitaro talking1
    hide keitaro_camera1
    show keitaro2_swim at p5_4
    show keitaro2 confused2 at p5_4
    show keitaro_camera2 at p5_4
    voice audio.keitaro_v_surprised3
    k "Ehh…? Why not?"

    show yoichi annoyed2 at p5_5
    voice audio.yoichi_v_hah2
    yi "Because it’s so DUMB! I’ve spent my whole time at camp without even trying to earn one, so why start now?!"

    show keitaro2 angry1 at p5_4
    voice audio.keitaro_v_sad3
    k "Aww… Come on, Yoichi! How can you say that if you haven’t even tried yet?"

    show yoichi annoyed4 at p5_5
    voice audio.yoichi_v_doubt2
    yi "What the-?! That’s my line!"

    show natsumi talking4 at p5_1
    voice audio.natsumi_v_agree3a
    n "Keitaro’s right though, Yoichi! It won’t hurt if you try at least once!"

    show yoichi angry3 at p5_5
    voice audio.yoichi_v_lame1
    yi "It’s still LAME."

    show hiro angry3 at p5_2
    voice audio.hiro_v_hmph2
    hi "Guys, there’s no point in arguing with that animal. Let’s just focus on our own badges."

    show hiro talking2 at p5_2
    voice audio.hiro_v_keitaro9
    hi "Say, Keitaro! Have you thought of which badge you want to earn?"

    hide keitaro2_swim
    hide keitaro2 angry1
    hide keitaro_camera2
    show keitaro_swim at p5_4
    show keitaro talking1 at p5_4
    show keitaro_camera1 at p5_4
    voice audio.keitaro_v_oh3
    k "Oh! I actually want to see if they have some kind of photography badge!"

    hide hunter_swim
    hide hunter talking1
    show hunter2_swim at p5_3
    show hunter2 confused2 at p5_3
    voice audio.hunter_v_thinking4
    hu "By the way… how exactly is this activity going to go…?"

    show natsumi grin3 at p5_1
    voice audio.natsumi_v_relief1
    n "Leave the explanation to me, Hunter! I’ve memorized the entire badge collection manual!"

    hide yoichi_swim
    hide yoichi angry3
    show yoichi2_swim at p5_5
    show yoichi2 confused2 at p5_5
    voice audio.yoichi_v_confused1
    yi "Huh? Do you seriously have nothing better to do with your time?"

    show natsumi confident1 at p5_1
    voice audio.natsumi_v_but3
    n "I know you’re interested in how it works too, Yoichi! "

    show yoichi2 pout1 at p5_5
    voice audio.yoichi_v_disagree2
    yi "Nope."

    show natsumi laugh3 at p5_1
    voice audio.natsumi_v_iguaranteeit2
    n "Don’t worry! It’s not complicated at all!"
    n "As a summary: there will be some sort of simple mission that you have to accomplish, depending on the badge you want to earn!"

    show natsumi talking1 at p5_1
    n "For example, I earned my cleanliness badge back at the camp when I assisted Sir Aiden in cleaning the campgrounds and doing the laundry!"
    n "I believe to earn these special badges, it will almost certainly be the same method! "

    show hunter2 confused1 at p5_3
    voice audio.hunter_v_conjunction4b1
    hu "Though… is it really true that Scoutmaster Yoshi took the time to prepare every kind of badge we could think of? "

    show keitaro talking2 at p5_4
    voice audio.keitaro_v_agree2
    k "Yeah. That sounded like a lot of work even for him!"

    show natsumi surprised2 at p5_1
    voice audio.natsumi_v_surprised1
    n "Oh don’t worry! I’m pretty sure Scoutmaster Yoshinori didn’t mind crafting all the possible hobbies and interests all of us can think of!"

    show natsumi smile2 at p5_1
    n "And if not, he’ll gladly make one just for you!"

    show yoichi2 confused3 at p5_5
    voice audio.yoichi_v_doubt4b
    yi "Even the ‘I-don't-give-a-damn’ badge?"

    show hiro pout1 at p5_2
    voice audio.hiro_v_yoichi1
    hi "Now you’re being the killjoy, Wolfboy."

    hide natsumi_swim
    hide natsumi smile2
    show natsumi2_swim at p5_1
    show natsumi2 talking1 at p5_1
    voice audio.natsumi_v_conjunction1
    n "Anyway! You guys should pick an activity that you actually prefer so it would be more fun for you to earn!"

    show natsumi2_swim at p7_1d
    show natsumi2 talking1 at p7_1d
    show hiro_swim at p7_2d
    show hiro normal1 at p7_2d
    show hunter2_swim at p7_3d
    show hunter2 normal1 at p7_3d
    show keitaro_swim at p7_4d
    show keitaro normal1 at p7_4d
    show keitaro_camera1 at p7_4d
    show yoichi2_swim at p7_5d
    show yoichi2 pout1 at p7_5d
    with move

    show seto_swim at p7_6d
    show seto talking4 at p7_6d
    show felix_swim at p7_7d
    show felix normal1 at p7_7d
    with dissolve

    voice audio.seto_v_greeting1a
    s "Hey, guys!"

    show keitaro talking1 at p7_4d

    k "Oh! Hello, Seto and Felix!"

    show seto excited1 at p7_6d
    voice audio.seto_v_laugh2d
    s "Are you guys excited for this activity?"

    show keitaro excited2 at p7_4d
    voice audio.keitaro_v_agree2
    k "Yeah, we are! "

    show keitaro talking2 at p7_4d
    k "What kind of badge do you guys plan on earning?"

    show seto thinking1 at p7_6d
    voice audio.seto_v_thinking3b
    s "Hmmm… Since we’re in the coastal area, I might take advantage of the terrain and go for the swimming badge!"

    hide natsumi2_swim
    hide natsumi2 talking1
    show natsumi_swim at p7_1d
    show natsumi amazed1 at p7_1d
    voice audio.natsumi_v_laugh1
    n "I was thinking of the same thing, Seto! It’s very rare for us to go to the beach, so I might go for a badge related to swimming as well!"

    hide hiro_swim
    hide hiro normal1
    show hiro2_swim at p7_2d
    show hiro2 confused1 at p7_2d
    voice audio.hiro_v_question5
    hi "Huh? Didn’t you earn your swimming badge already, Natsumi?"

    show natsumi talking4 at p7_1d
    voice audio.natsumi_v_hiro6
    n "But we’re talking about a limited version this time, Hiro! I’d really love to get my hands on that! It would be so perfect for my collection!"

    show seto talking4 at p7_6d
    voice audio.seto_v_agree4a
    s "Then I guess I’ll be tagging along with you, Natsumi!"

    show natsumi talking1 at p7_1d
    voice audio.natsumi_v_agree5a
    n "Sure, Seto! That’d be great!"

    show keitaro confused2 at p7_4d
    voice audio.keitaro_v_felix4
    k "How about you, Felix?"

    show felix sad3 at p7_7d
    voice audio.felix_v_unsure3
    f "I don’t think I’m good at anything…"

    show keitaro surprised2 at p7_4d
    voice audio.keitaro_v_confused2
    k "That’s not true! Like Scoutmaster Yoshi said, this activity will help us discover our talent and interests better!"

    show hunter2 talking1 at p7_3d
    voice audio.hunter_v_scheming1
    hu "Maybe I can help you with that, Felix! "
    hu "What are your interests? We can start off with that!"

    show felix awkward1 at p7_7d
    voice audio.felix_v_thinking2a
    f "Ummm… "

    show felix worry2 at p7_7d
    f "Maybe something that doesn’t involve any physical activity...?"

    show hunter2 thinking2 at p7_3d
    voice audio.hunter_v_suspicious2
    hu "Hmm… How about doing something creative?"

    show hunter2 smile1 at p7_3d
    hu "I’ll be heading to Scoutmaster Yuri to do some arts and crafts. Want to tag along with me? You never know, you might enjoy art too!"

    show felix compassion1 at p7_7d
    voice audio.felix_v_agree2a
    f "Okay… I’ll give it a try then."

    voice audio.hunter_v_laugh2
    hu "That’s great!"

    show natsumi amazed1 at p7_1d
    voice audio.natsumi_v_agree5a
    n "Alright! I think we’ve all decided on what kind of badges we want to earn~"
    n "I guess we’ll all meet up once we’re done and show each other our new badges!"

    hide hiro2_swim
    hide hiro2 confused1
    show hiro_swim at p7_2d
    show hiro amazed1 at p7_2d
    voice audio.hiro_v_celebrate2
    hi "Sure! That sounds awesome! "

    show seto amazed1 at p7_6d
    voice audio.seto_v_agree4d
    s "Alright! I’m pumped up! I’ll be the first one to earn that badge!"

    show hiro confident3 at p7_2d
    voice audio.hiro_v_laugh1
    hi "Haha! Not on my watch! "

    hide hiro_swim
    hide hiro confident3
    hide seto_swim
    hide seto amazed1
    with dissolve

    show natsumi talking4 at p7_1d
    voice audio.natsumi_v_rush3
    n "I guess we should all go too!"

    show hunter2 talking1 at p7_3d
    voice audio.hunter_v_goodbye2
    hu "Yeah… See you guys later!"

    hide natsumi_swim
    hide natsumi talking4
    hide hunter2_swim
    hide hunter2 talking1
    hide felix_swim
    hide felix compassion1
    with dissolve

    show keitaro_swim at left2
    show keitaro normal1 at left2
    show keitaro_camera1 at left2
    show yoichi2_swim at right2
    show yoichi2 angry2 at right2
    with move

    voice audio.yoichi_v_apology6
    yi "Hmph! Look at them all worked up over something so lame!"

    hide keitaro_swim
    hide keitaro normal1
    hide keitaro_camera1
    show keitaro2_swim at left2
    show keitaro2 sigh1 at left2
    show keitaro_camera2 at left2
    voice audio.keitaro_v_sigh5
    k "*sigh* It always seems like everything is lame to you, Yoichi…"

    hide keitaro2_swim
    hide keitaro2 sigh1
    hide keitaro_camera2
    show keitaro_swim at left2
    show keitaro surprised1 at left2
    show keitaro_camera1 at left2
    voice audio.keitaro_v_oh3
    k "Oh! I just got an idea! Why don’t we try and earn a badge together? "
    k "You never know~ You might even earn more badges than Natsumi!"

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_annoyed1
    yi "Psh. Don’t compare me to that dork. "

    show keitaro talking1 at left2
    voice audio.keitaro_v_confident2
    k "Either way, I’ll help you get at least one badge! It’ll be fun, I’m sure!"

    show keitaro excited2 at left2
    k "We can do something that you really like!"

    hide yoichi2_swim
    hide yoichi2 annoyed1
    show yoichi_swim at right2
    show yoichi angry1 at right2
    voice audio.yoichi_v_annoyed2
    yi "Tsk! How many times do I have to tell you? I don’t want to!"

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_sigh2
    yi "I already did what you said and came back with you here for the assembly. Why are you so persistent today?!"

    hide keitaro_swim
    hide keitaro excited2
    hide keitaro_camera1
    show keitaro2_swim at left2
    show keitaro2 sad1 at left2
    show keitaro_camera2 at left2
    voice audio.keitaro_v_aah3
    k "A-Ahh… I’m sorry, Yoichi…"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_thinking4a
    k "I just wanted to earn my first badge with you too, you know… "
    k "I really thought you’d be tagging along with me for the rest of the activity…"

    show keitaro2 sad4 at left2
    voice audio.keitaro_v_apology1
    k "I-I’m sorry again for forcing you…."

    hide yoichi_swim
    hide yoichi annoyed1
    show yoichi2_swim at right2
    show yoichi2 angry2 at right2
    yi "..."

    hide keitaro2_swim
    hide keitaro2 sad4
    hide keitaro_camera2
    show keitaro_swim at left2
    show keitaro sad2 at left2
    show keitaro_camera1 at left2
    voice audio.keitaro_v_sigh5
    k "I’ll go start with my activit—"

    show yoichi2 angry3 at right2
    voice audio.yoichi_v_hey2
    yi "What are you planning to take pictures of for this stupid badge, anyway?"

    show keitaro surprised2 at left2
    voice audio.keitaro_v_surprised8
    k "W-Wahh… Yoichi, you-"

    show yoichi2 angry1 at right2
    voice audio.yoichi_v_what1
    yi "Are you gonna tell me or what?!"

    hide keitaro_swim
    hide keitaro surprised2
    hide keitaro_camera1
    show keitaro2_swim at left2
    show keitaro2 confused2 at left2
    show keitaro_camera2 at left2
    voice audio.keitaro_v_well2
    k "W-Well… I thought I could take pictures of something interesting in the forest…"
    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_lame1
    yi "That sounds boring."

    show keitaro_sweat2 at left2
    show keitaro2 compassion3 at left2
    voice audio.keitaro_v_laugh6
    k "E-Ehehe…"

    show yoichi2 confident3 at right2
    voice audio.yoichi_v_hah1
    yi "If you’re planning to impress those dorks, you’ll need to take it up a notch!"

    show keitaro2 confused3 at left2
    hide keitaro_sweat2
    voice audio.keitaro_v_well2
    k "W-Well, what do you suggest I should take a picture of…?"

    show yoichi2 confident2 at right2
    voice audio.yoichi_v_hehe3
    yi "I know those scoutmasters will give you a badge if you show them something that’ll make them sweat with amazement!"

    show yoichi2 playful1 at right2
    yi "Something exciting that’ll make their jaws drop with just one look! "

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_confused2
    k "Exciting? You mean like –"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Exciting? You mean like –{fast}"
        "The lost city of Asslantis?":
            $ working = True
            $ score_yoichi -= 2
            hide keitaro2_swim
            hide keitaro2 thinking1
            hide keitaro_camera2
            show keitaro_swim at left2
            show keitaro talking2 at left2
            show keitaro_camera1 at left2
            voice audio.keitaro_v_thinking3
            k "Like the lost city of Asslantis or something…?"

            show yoichi2 tired3 at right2
            yi "*facepalm*"

            hide keitaro_swim
            hide keitaro talking2
            hide keitaro_camera1
            show keitaro2_swim at left2
            show keitaro2 worry3 at left2
            show keitaro_camera2 at left2
            voice audio.keitaro_v_apology2
            k "S-Sorry… I really can’t think of anything that fits that description."

            hide yoichi2_swim
            hide yoichi2 tired3
            show yoichi_swim at right2
            show yoichi angry1 at right2
            voice audio.yoichi_v_what3
            yi "What?! I thought we were on the same page already?!"

            show yoichi angry6 at right2
            voice audio.yoichi_v_insult1
            yi "I’m talking about porn, you dumbass!"

            hide keitaro2_swim
            hide keitaro2 worry3
            hide keitaro_camera2
            show keitaro_swim at left2
            show keitaro surprised1 at left2
            show keitaro_camera1 at left2
            voice audio.keitaro_v_panic2
            k "P-Porn?! W-What!? Yoichi… That’s very inappropriate!"
        "A UFO?!":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro2_swim
            hide keitaro2 thinking1
            hide keitaro_camera2
            show keitaro_swim at left2
            show keitaro talking2 at left2
            show keitaro_camera1 at left2
            voice audio.keitaro_v_thinking3
            k "Like a UFO?!"

            show yoichi2 angry1 at right2
            voice audio.yoichi_v_rush4a
            yi "What’s that? An Underwhelming Fucking Orgy?"

            show keitaro surprised2 at left2
            voice audio.keitaro_v_yoichi7
            k "W-Wah! Yoichi!!! I’m talking about aliens!"

            hide yoichi2_swim
            hide yoichi2 angry1
            show yoichi_swim at right2
            show yoichi angry1 at right2
            voice audio.yoichi_v_what3
            yi "What?! I thought we were on the same page already?!"

            show yoichi angry6 at right2
            voice audio.yoichi_v_insult1
            yi "I’m talking about porn, you dumbass!"

            show keitaro surprised1 at left2
            voice audio.keitaro_v_panic2
            k "P-Porn?! W-What!? Yoichi… That’s very inappropriate!"
        "A sexy underwear model?":
            $ working = True
            $ score_yoichi += 1
            hide keitaro2_swim
            hide keitaro2 thinking1
            hide keitaro_camera2
            show keitaro_swim at left2
            show keitaro talking1 at left2
            show keitaro_camera1 at left2
            voice audio.keitaro_v_oh3
            k "Like a sexy underwear model?"

            hide yoichi2_swim
            hide yoichi2 playful1
            show yoichi_swim at right2
            show yoichi excited2 at right2
            voice audio.yoichi_v_celebrate2
            yi "You got it! I’m talking about porn! "

            show keitaro surprised1 at left2
            voice audio.keitaro_v_panic2
            k "P-Porn?! W-What!? Yoichi… That’s very inappropriate!"
        "PORN?!":
            $ working = True
            $ score_yoichi += 2
            hide keitaro2_swim
            hide keitaro2 thinking1
            hide keitaro_camera2
            show keitaro_swim at left2
            show keitaro talking1 at left2
            show keitaro_camera1 at left2
            voice audio.keitaro_v_oh3
            k "Like porn?!"

            hide yoichi2_swim
            hide yoichi2 playful1
            show yoichi_swim at right2
            show yoichi excited2 at right2
            voice audio.yoichi_v_celebrate2
            yi "NOW WE’RE TALKING!"

            show keitaro surprised1 at left2
            voice audio.keitaro_v_panic2
            k "S-Seriously, Yoichi?! I was just kidding!"

            show keitaro worry1 at left2
            voice audio.keitaro_v_yoichi6
            k "The scoutmasters would find that very inappropriate!"
    show yoichi annoyed4 at right2
    voice audio.yoichi_v_rush4f1
    yi "Oh, come on! Everyone loves a naughty pin-up photo! Those scoutmasters won’t see it coming!"

    hide keitaro_swim
    hide keitaro worry1
    hide keitaro surprised1
    hide keitaro_camera1
    show keitaro2_swim_blush1 at left2
    show keitaro2 confused2 at left2
    show keitaro_camera2 at left2
    voice audio.keitaro_v_but1
    k "B-But… h-how can I do that? Don’t we need a model for that? "

    show yoichi playful3 at right2
    voice audio.yoichi_v_hah2
    yi "Ha! Why would you need a model when you have me? The buffest and sexiest piece of meat in the camp!"

    show yoichi confident3 at right2
    voice audio.yoichi_v_confident1
    yi "I already got dem washboard abs you can grate cheese with and a whopping package to boot! "

    hide keitaro2_swim_blush1
    hide keitaro2 confused2
    hide keitaro_camera2
    show keitaro_swim_blush1 at left2
    show keitaro surprised1 at left2
    show keitaro_camera1 at left2
    k "...!"

    hide keitaro_swim_blush1
    hide keitaro surprised1
    hide keitaro_camera1
    show keitaro2_swim_blush1 at left2
    show keitaro2 confused2 at left2
    show keitaro_camera2 at left2
    voice audio.keitaro_v_surprised6
    k "B-But… I thought you didn’t want to do the activity—"

    show yoichi angry3 at right2
    voice audio.yoichi_v_what1
    yi "Do you want me to help you or not?!"

    hide keitaro2_swim_blush1
    hide keitaro2 confused2
    hide keitaro_camera2
    show keitaro_swim_blush1 at left2
    show keitaro surprised2 at left2
    show keitaro_camera1 at left2
    voice audio.keitaro_v_agree2
    k "Yes! Yes! I want to!"

    show yoichi playful1 at right2
    voice audio.yoichi_v_rush3
    yi "Then let’s do it before I get bored already!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "O-Okay…! First we need a good spot to take the picture."

    show yoichi talking2 at right2
    voice audio.yoichi_v_annoyed4
    yi "Let’s go then."

    show yoichi_swim at right
    show yoichi normal1 at right
    with move

    hide keitaro_swim_blush1
    hide keitaro surprised2
    hide keitaro_camera1
    show keitaro2_swim at left2
    show keitaro2 thinking1 at left2
    show keitaro_camera2 at left2
    k "..."

    show keitaro2 thinking3 at left2
    voice audio.keitaro_v_yoichi5
    k "Yoichi…"

    show yoichi talking1 at right
    voice audio.yoichi_v_what2
    yi "What?"

    show keitaro2_swim at right3
    show keitaro2 thinking3 at right3
    show keitaro_camera2 at right3
    with move

    hide keitaro2_swim
    hide keitaro2 thinking3
    hide keitaro_camera2
    show keitaro_swim at right3
    show keitaro talking1 at right3
    show keitaro_camera1 at right3
    voice audio.keitaro_v_gratitude3d
    k "Thanks for helping me today."

    hide yoichi_swim
    hide yoichi talking1
    show yoichi2_swim_blush1 at right
    show yoichi2 annoyed2 at right
    yi "..."

    hide yoichi2_swim_blush1
    hide yoichi2 annoyed2
    show yoichi_swim_blush1 at right
    show yoichi angry1 at right
    voice audio.yoichi_v_apology4
    yi "Don’t get the wrong idea! I'm only doing this because I have nothing else to do, got that?!"

    show keitaro laugh2 at right3
    voice audio.keitaro_v_laugh4
    k "Haha! Alright, Yoichi."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_beach4_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show keitaro_swim at left2
    show keitaro talking1 at left2
    show keitaro_camera1 at left2
    show yoichi2_swim at right2
    show yoichi2 normal1 at right2
    voice audio.keitaro_v_agree5a
    k "This should be a nice place to shoot…"

    show yoichi2 playful3 at right2
    voice audio.yoichi_v_hah1
    yi "Heh! These boulders compliment my rock-hard abs!"

    show yoichi2 talking2 at right2
    voice audio.yoichi_v_soo1a
    yi "So? How should we do this?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_well2
    k "W-Well… Since you’re gonna be my model, we need to come up with a couple of poses first."

    show keitaro talking3 at left2
    k "After that, I’ll take a few shots of each pose, and we can choose the best one from there."

    show yoichi2 confident2 at right2
    voice audio.yoichi_v_agree2b
    yi "Okay, seems simple enough. What pose do you want me to do first then?"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "Okay, seems simple enough. What pose do you want me to do first then?{fast}"
        "Flex those guns!":
            $ working = True
            $ score_yoichi += 1
            show keitaro wink1 at left2
            voice audio.keitaro_v_yoichi2
            k "Flex those guns for me, Yoichi!"

            hide yoichi2_swim
            hide yoichi2 confident2
            show yoichi_swim at right2
            show yoichi playful1 at right2
            voice audio.yoichi_v_hah1
            yi "Hah! You love my muscles that much, I see!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_well1
            k "Well… flexing is what they usually do first with photo shoots like this."

            show yoichi playful3 at right2
            voice audio.yoichi_v_hehe1
            yi "Don’t forget, we haven’t even gotten to the main course yet!"

            show yoichi talking2 at right2
            yi "Here, why don't I show off another part for you too~?"
        "Wiggle, wiggle, wiggle!":
            $ working = True
            $ score_yoichi += 2
            show keitaro wink1 at left2
            voice audio.keitaro_v_laugh6
            k "Wiggle, wiggle, wiggle!"

            hide yoichi2_swim
            hide yoichi2 confident2
            show yoichi_swim at right2
            show yoichi laugh3 at right2
            voice audio.yoichi_v_happy7
            yi "HAHAHAHA!!!" with vpunch

            show yoichi talking2 at right2
            voice audio.yoichi_v_omg2
            yi "Damn, Keitaro! You really crack me up sometimes!"

            show yoichi confident3 at right2
            voice audio.yoichi_v_yeah1
            yi "But yeah! We’ve gotta do something like that since we’re doing porn here!"

            show yoichi talking2 at right2
            voice audio.yoichi_v_hehe1
            yi "We gotta make the viewer thirsty for more, after all!"

            show yoichi playful1 at right2
            voice audio.yoichi_v_confident1
            yi "Here, let me give you a good angle~!"
        "Put your arms behind your back.":
            $ working = True
            show keitaro wink1 at left2
            voice audio.keitaro_v_thinking3
            k "How about you stand there and put your arms behind your back...?"

            hide yoichi2_swim
            hide yoichi2 confident2
            show yoichi_swim at right2
            show yoichi panic1 at right2
            voice audio.yoichi_v_what3
            yi "What?! That sounds boring! Are you sure you’re a real photographer!?"

            show keitaro worry3 at left2
            voice audio.keitaro_v_apology2
            k "You know I’m not really a professional at this…"

            hide yoichi_swim
            hide yoichi panic1
            show yoichi2_swim at right2
            show yoichi2 sigh1 at right2
            voice audio.yoichi_v_sigh2
            yi "*sigh* If we’re trying to do porn here, you have to make it more inviting."

            show yoichi2 angry1 at right2
            yi "You gotta make the viewer thirsty for more!"

            show yoichi2 talking1 at right2

            yi "Here, let me show you!"
        "Do a pirouette and then a split.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro wink1 at left2
            voice audio.keitaro_v_thinking3
            k "Do a pirouette then finish it up with a split!"

            hide yoichi2_swim
            hide yoichi2 confident2
            show yoichi_swim at right2
            show yoichi annoyed4 at right2
            voice audio.yoichi_v_whatusay2
            yi "What the fuck?! Do I look like a ballerina to you?! You should‘ve asked Spaghetti-boy if you wanted to see that shit!"

            show yoichi annoyed1 at right2
            voice audio.yoichi_v_ignored1
            yi "Are you even taking this seriously?!"

            show keitaro sad5 at left2
            voice audio.keitaro_v_apology2
            k "I-I’m sorry… I just thought that would look fun…"

            hide yoichi_swim
            hide yoichi annoyed1
            show yoichi2_swim at right2
            show yoichi2 sigh1 at right2
            voice audio.yoichi_v_sigh2
            yi "*sigh* If we’re trying to do porn here, you have to make it more inviting."

            show yoichi2 angry1 at right2
            yi "You gotta make the viewer thirsty for more!"

            show yoichi2 talking1 at right2

            yi "Here, let me show you!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    play music opposites_attract loop
    play bgsound sfxloop_wavesday loop
    scene cg black with fade

    jump day16_yoichi_2a

label day16_yoichi_afterpic:
    play sound camerashot
    scene bg_beach4_day
    show keitaro2_swim at left2
    show keitaro2 relief4 at left2
    show keitaro_camera2 at left2
    show yoichi_swim at right2
    show yoichi playful1 at right2
    with flash

    voice audio.keitaro_v_relief3
    k "Whew…"

    hide keitaro2_swim
    hide keitaro2 relief4
    hide keitaro_camera2
    show keitaro2_swim_blush1 at left2
    show keitaro2 awkward2 at left2
    show keitaro_camera2 at left2
    voice audio.keitaro_v_thinking3
    k "So I think… umm… you can take off your trunks now…?"

    show yoichi angry1 at right2
    voice audio.yoichi_v_hey2
    yi "Hey! I didn’t sign up for that!"

    hide yoichi_swim
    hide yoichi angry1
    show yoichi2_swim at right2
    show yoichi2 playful3 at right2
    voice audio.yoichi_v_annoyed2
    yi "Pervert."

    hide keitaro2_swim_blush1
    hide keitaro2 awkward2
    hide keitaro_camera2
    show keitaro_swim_blush1 at left2
    show keitaro panic1 at left2
    show keitaro_camera1 at left2
    voice audio.keitaro_v_question5
    k "WHAT?! YOU SAID WE WERE GONNA DO PORN?!!"

    show keitaro awkward1 at left2
    voice audio.keitaro_v_relief5c
    k "This is so embarrassing…"

    hide yoichi2_swim
    hide yoichi2 playful3
    show yoichi_swim at right2
    show yoichi annoyed1 at right2
    voice audio.yoichi_v_confused1
    yi "Were you seriously expecting me to show my junk in front of the camera AND show it to the scoutmasters?"

    hide keitaro_swim_blush1
    hide keitaro awkward1
    hide keitaro_camera1
    show keitaro2_swim_blush1 at left2
    show keitaro2 pout1 at left2
    show keitaro_camera2 at left2
    voice audio.keitaro_v_yoichi6
    k "Yoichi, you meanie…"

    show yoichi laugh1 at right2
    voice audio.yoichi_v_happy3
    yi "Gahaha!!! Look at you! You’re way too horny for your own good! "

    show keitaro2 sigh3 at left2
    voice audio.keitaro_v_sigh4
    k "*sigh* Did you agree to do this just so you could make fun of me? "

    hide yoichi_swim
    hide yoichi laugh1
    show yoichi_swim_blush1 at right2
    show yoichi playful3 at right2
    voice audio.yoichi_v_hehe1
    yi "I said that I don’t want the scoutmasters to see it, but I didn’t say that I’m not gonna show it to you~"

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_surprised6
    k "H-Huh…?"

    show yoichi_swim_blush1 at right3
    show yoichi playful1 at right3
    with move

    voice audio.yoichi_v_wanttodoit1
    yi "I’m already having fun, so why not take it up a notch? If you know what I mean~"


    $ foreplay_bg = "beachr"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Yoichi"
    $ label_afterforeplay = "afterforeplay_day16_yoichi"
    $ foreplay_costume_char1 = "beach"
    $ foreplay_costume_char2 = "beach"
    jump foreplay

    label afterforeplay_day16_yoichi:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        scene cg black with fade
        k "{i}My hands moved all over Yoichi’s body, enjoying the feel of his muscles as I slid my fingers through each and every curve…{/i}"
        k "{i}I could tell that he was really turned on, and I couldn't deny that I was feeling just as excited...{/i}"
        k "{i}Yoichi then sat back down on the rock behind us, with his dick standing fully erect, inviting me to come closer...{/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.pause (1.0, hard=True)

        scene cg black with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music opposites_attract loop
        play bgsound sfxloop_wavesday loop

        jump day16_yoichi_2b

    label day16_yoichisx:

        if minigame_success == True:
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            scene cg black with fade
            k "{i}Yoichi and I went into the water near the rocks and splashed ourselves clean, erasing any trace of what we just did.{/i}"
            k "{i}While washing ourselves off, I couldn't feel my knees after what we had just done…{/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_beach_day with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music coastal_groove loop
        play bgsound sfxloop_wavesday loop

        show keitaro2_swim at left2
        show keitaro2 tired1 at left2
        show keitaro_camera2 at left2
        show yoichi_swim at right2
        show yoichi laugh3 at right2
        voice audio.yoichi_v_happy1
        yi "Haha! I gotta hand it to you. You’re getting better at this!"

        show yoichi playful3 at right2
        voice audio.yoichi_v_hehe1
        yi "Though I guess I should expect you to be improving at this point. You keep seducing me~"

        show keitaro2 worry3 at left2
        voice audio.keitaro_v_but1
        k "B-But you were the one who-"

        show yoichi talking1 at right2
        voice audio.yoichi_v_rush4e
        yi "Come on, let's go and get you that stupid photography badge from Sheriff Brokeback already!"

        hide keitaro2_swim
        hide keitaro2 worry3
        hide keitaro_camera2
        show keitaro_swim at left2
        show keitaro surprised2 at left2
        show keitaro_camera1 at left2
        voice audio.keitaro_v_wait3
        k "W-Wait… "

        hide keitaro_swim
        hide keitaro surprised2
        hide keitaro_camera1
        show keitaro2_swim at left2
        show keitaro2 tired3 at left2
        show keitaro_camera2 at left2
        k "C-Can we rest for a minute…? I’m still out of breath from what we did and I’m kinda-"

        show cg_fade at truecenter
        show fx_yoichi3_1 at fx_pos with Dissolve(0.25)
        voice audio.keitaro_vsy3_line1
        k "W-Wah! "

        voice audio.yoichi_vsy3_line1
        yi "You don’t have to walk. I gotcha."

        voice audio.keitaro_vsy3_line2
        k "A-Ahh… But I-I’m a bit heavy. You don’t have to carry me, Yoichi… "

        hide fx_yoichi3_1
        show fx_yoichi3_2 at fx_pos
        voice audio.yoichi_vsy3_line2
        yi "Heavy?! You’re like a walking stick. You barely weigh anything."

        voice audio.yoichi_vsy3_line3
        yi "Just shut up, and let me do what I want for once!"

        voice audio.yoichi_vsy3_line4
        yi "You already manipulated me into doing your bidding the whole day."

        hide fx_yoichi3_2
        show fx_yoichi3_3 at fx_pos
        voice audio.keitaro_vsy3_line3
        k "Didn’t you do that on your own, Yoichi…?"

        voice audio.yoichi_vsy3_line5
        yi "Shut up. One more word, and I’ll throw you in the ocean."

        voice audio.keitaro_vsy3_line4
        k "Hehe…"

        hide fx_yoichi3_3
        show fx_yoichi3_4 at fx_pos
        k "{i}(Yoichi really likes to pretend to be tough and mean on the outside, but I don’t think that's the case at all.){/i}"
        k "{i}(He just tries to hide how soft and kind he really is!){/i}"
        k "{i}(I find it oddly charming when he acts like this… and somewhat... really cute...){/i}"

        hide fx_yoichi3_4
        show fx_yoichi3_5 at fx_pos
        voice audio.yoichi_vsy3_line6
        yi "What the hell are you staring at me like that for?"

        voice audio.yoichi_vsy3_line7
        yi "You better not be daydreaming about any of that typical romantic shit in that head of yours!"

        $ shuffle_menu()
        $ working = False
        menu:
            yi "You better not be daydreaming about any of that typical romantic shit in that head of yours!{fast}"
            "I want to milk those tiddies.":
                $ working = True
                $ score_yoichi -= 1
                hide fx_yoichi3_5
                show fx_yoichi3_5a1 at fx_pos
                voice audio.keitaro_vsy3_line5a1
                k "Hehe… I actually just want to milk those tiddies."

                hide fx_yoichi3_5a1
                show fx_yoichi3_5ab1 at fx_pos
                voice audio.yoichi_vsy3_line8a1
                yi "What the.... You’re still horny after all that?!"

                voice audio.yoichi_vsy3_line8a2
                yi "Do me a favor and keep your hands to yourself. Carrying you is already more trouble than it’s worth."
            "You have cute pink nipples~":
                $ working = True
                $ score_yoichi -= 1
                hide fx_yoichi3_5
                show fx_yoichi3_5b1 at fx_pos
                voice audio.keitaro_vsy3_line5b1
                k "W-Well… I was just thinking about…"

                hide fx_yoichi3_5b1
                show fx_yoichi3_5b2 at fx_pos
                voice audio.keitaro_vsy3_line5b2
                k "…how you have cute pink nipples~"

                hide fx_yoichi3_5b2
                show fx_yoichi3_5ab1 at fx_pos
                voice audio.yoichi_vsy3_line8a1
                yi "What the.... You’re still horny after all that?!"

                voice audio.yoichi_vsy3_line8a2
                yi "Do me a favor and keep your hands to yourself. Carrying you is already more trouble than it’s worth."
            "My prince charming~":
                $ working = True
                $ score_yoichi += 1
                voice audio.keitaro_vsy3_line5c1
                k "W-Well... I was just thinking about…"

                hide fx_yoichi3_5
                show fx_yoichi3_5cd1 at fx_pos
                voice audio.keitaro_vsy3_line5c2
                k "My prince charming~"

                hide fx_yoichi3_5cd1
                show fx_yoichi3_5cd2 at fx_pos
                voice audio.yoichi_vsy3_line8c1
                yi "GAH! I knew it! I knew you were gonna make a big deal out of me carrying you!!"
            "You're a really nice guy at heart.":
                $ working = True
                $ score_yoichi += 2
                voice audio.keitaro_vsy3_line5d1
                k "W-Well... I was just thinking about…"

                hide fx_yoichi3_5
                show fx_yoichi3_5cd1 at fx_pos
                voice audio.keitaro_vsy3_line5d2
                k "…how kind you can be sometimes... "

                voice audio.keitaro_vsy3_line5d3
                k "You really are a nice guy at heart, Yoichi."

                hide fx_yoichi3_5cd1
                show fx_yoichi3_5cd2 at fx_pos
                voice audio.yoichi_vsy3_line8c1
                yi "GAH! I knew it! I knew you were gonna make a big deal out of me carrying you!!"

        hide fx_yoichi3_5cd2
        hide fx_yoichi3_5ab1
        show fx_yoichi3_6 at fx_pos
        voice audio.keitaro_vsy3_line6
        k "A-Ah, that’s right! I think you can drop me now! Your arms must be already numb."

        voice audio.keitaro_vsy3_line7
        k "A-And we are already near the campsite… Someone might see us like this…"

        hide fx_yoichi3_6
        show fx_yoichi3_7 at fx_pos
        voice audio.yoichi_vsy3_line9
        yi "Ugh, you really know how to kill a mood, don't you..."

        hide fx_yoichi3_7
        show fx_yoichi3_8 at fx_pos
        voice audio.yoichi_vsy3_line10
        yi "FINE THEN!"

        play sound fallingbody
        voice audio.keitaro_v_pain1
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with vpunch
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.pause (1.0, hard=True)

        scene bg_beach_day with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music adventure loop
        play bgsound sfxloop_wavesday loop

        show keitaro2_swim at left2
        show keitaro2 pain3 at left2
        show keitaro_camera2 at left2
        show yoichi2_swim at right2
        show yoichi2 confused2 at right2
        voice audio.keitaro_v_yoichi7
        k "Oof! You didn’t have to drop me like that, Yoichi!"

        show keitaro2_swim at center
        show keitaro2 pain3 at center
        show keitaro_camera2 at center
        show yoichi2_swim at right
        show yoichi2 confused2 at right
        with move

        show yuri2_swim at left
        show yuri2 fangirl16 at left
        with dissolve

        hide keitaro2_swim
        hide keitaro2 pain3
        hide keitaro_camera2
        show keitaro_swim at center
        show keitaro surprised1 at center
        show keitaro_camera1 at center
        voice audio.yuri_v_kyaa3
        yu "KYAAAAA! What a sight! The strength given by the power of love! You were able to carry Keitaro without breaking a sweat!"

        hide yoichi2_swim
        hide yoichi2 confused2
        show yoichi_swim at right
        show yoichi annoyed4 at right
        voice audio.yoichi_v_doubt3a1
        yi "Ah… what the hell! Why did the crazy lady have to see that…?"

        show yuri2 fangirl4 at left
        voice audio.yuri_v_laugh1b4
        yu "Why not, Yoichi?! It was truly a dreamy scenario~!"

        show yuri2 fangirl8 at left

        yu "Please carry him in your arms once again, just like a damsel in distress! "

        show yuri2_swim at p4_2
        show yuri2 fangirl8 at p4_2
        show keitaro_swim at p4_3
        show keitaro surprised1 at p4_3
        show keitaro_camera1 at p4_3
        show yoichi_swim at p4_4
        show yoichi annoyed4 at p4_4
        with move

        show yoshinori_swim at p4_1
        show yoshinori awkward1 at p4_1
        with dissolve

        voice audio.yoshinori_v_surprised1a
        yo "Ah! Please don’t mind Yuri!"

        show keitaro panic2 at p4_3
        voice audio.keitaro_v_yoshinori1
        k "Scoutmaster Yoshi…!"

        show yoshinori confused3 at p4_1
        voice audio.yoshinori_v_thinking1
        yo "Hmm? May I ask why Yoichi is carrying you? Are you hurt?"

        hide keitaro_swim
        hide keitaro panic2
        hide keitaro_camera1
        show keitaro2_swim at p4_3
        show keitaro2 worry3 at p4_3
        show keitaro_camera2 at p4_3
        voice audio.keitaro_v_scared1
        k "N-No, sir… I was just a little too tired to walk a while ago…"

        show yuri2 fangirl5 at p4_2
        voice audio.yuri_v_giggle1
        yu "And then your heroic prince came to your aid, clutching you into his arms whilst you both frolicked off towards the sunset!"

        show yoshinori relief4 at p4_1
        voice audio.yoshinori_v_relief2
        yo "Ah~ I’m glad to hear that there was nothing to worry about, Keitaro. I just assumed the worst when I saw Yoichi carrying you!"

        hide yoshinori_swim
        hide yoshinori relief4
        show yoshinori2_swim at p4_1
        show yoshinori2 talking1 at p4_1
        voice audio.yoshinori_v_amazed1
        yo "And how helpful of you, Yoichi! You were there when Keitaro needed you just like a good scout would be! "

        hide yoshinori2_swim
        hide yoshinori2 talking1
        show yoshinori_swim at p4_1
        show yoshinori confident1 at p4_1
        voice audio.yoshinori_v_amazed3
        yo "I am so proud to see you behaving so responsibly and chivalrous! For that, your efforts should be rewarded!"

        show cg_fade at truecenter
        show fx_badge_muscle at fx_pos with dissolve

        yo "A muscle badge! To honor your exceptional strength and outstandingly masculine physique!"
        yo "I’ve been holding onto this badge for you for a while now, but you’ve always been so disinterested in the activities to earn it!"
        yo "I’m glad you’re finally starting to participate in them now!"
        yo "Maybe Keitaro here is a good influence on you, after all~"

        hide cg_fade
        hide fx_badge_muscle
        with dissolve

        hide keitaro2_swim
        hide keitaro2 worry3
        hide keitaro_camera2
        show keitaro_swim at p4_3
        show keitaro amazed2 at p4_3
        show keitaro_camera1 at p4_3
        voice audio.keitaro_v_amazed1
        k "Wow, Yoichi! Congratulations on getting your first badge!"

        hide yoichi_swim
        hide yoichi annoyed4
        show yoichi2_swim at p4_4
        show yoichi2 confused3 at p4_4
        voice audio.yoichi_v_thinking2
        yi "Uhh…."

        show keitaro grin1 at p4_3
        voice audio.keitaro_v_happy2
        k "I told you getting a badge can be very rewarding!"

        show yoichi2 angry3 at p4_4
        voice audio.yoichi_v_agree1
        yi "Yeah, sure. Whatever."

        hide yuri2_swim
        hide yuri2 fangirl5
        show yuri_swim at p4_2
        show yuri doom1 at p4_2
        voice audio.yuri_v_keitaro5
        yu "What’s that in your hand, Keitaro…?"

        hide keitaro_swim
        hide keitaro grin1
        hide keitaro_camera1
        show keitaro2_swim at p4_3
        show keitaro2 panic1 at p4_3
        show keitaro_camera2 at p4_3
        voice audio.keitaro_v_surprised2
        k "E-Eh…?"

        show yuri_swim at p4_3
        show yuri doom1 at p4_3
        with move

        show yuri_swim at p4_2
        show yuri doom1 at p4_2
        with move

        voice audio.keitaro_v_panic2
        k "W-Wahh! Ms. Yuri! That’s not-"

        hide yuri_swim
        hide yuri doom1
        show yuri2_swim at p4_2
        show yuri2 jizz4 at p4_2
        hide keitaro2_swim
        hide keitaro2 panic1
        hide keitaro_camera2
        show keitaro_swim at p4_3
        show keitaro surprised2 at p4_3
        show keitaro_camera1 at p4_3
        voice audio.yuri_v_heavybreathing3
        yu "*heavy breathing* T-These… are…"

        show cg_fade at truecenter
        show fx_yoichi4 at fx_pos with dissolve

        voice audio.yuri_v_omg1a
        yu "A NATIONAL TREASURE!!!!! I’VE HIT THE JACKPOT!!!"
        yu "HNGHHH!!! AAAAAA!!!!"

        voice audio.yuri_v_keitaro14a
        yu "Keitaro! I didn’t know you were capable of doing such naughty things!"

        voice audio.yoshinori_v_confused4a
        yo "W-What is… "

        voice audio.yoshinori_v_panic2d
        yo "G-Gah! Good heavens!" with vpunch

        hide cg_fade
        hide fx_yoichi4
        with dissolve

        show yuri2 fangirl10 at p4_2
        voice audio.yuri_v_kyaa3
        yu "OH, THIS IS HEAVEN ALRIGHT!!!!"

        show yuri2 fangirl16 at p4_2
        voice audio.yuri_v_giggle2
        yu "So… is this why you were so “tired” a while ago?!"

        show yuri2 fangirl9 at p4_2
        voice audio.yuri_v_keitaro14b
        yu "Keitaro, do you have more?! GIVE IT TO ME! QUENCH MY THIRST!!!"

        show yoshinori confused3 at p4_1
        voice audio.yoshinori_v_panic2b
        yo "W-Why would you take these photos, Keitaro...?"

        show yuri2 fangirl6 at p4_2
        voice audio.yuri_v_omg1b
        yu "SHUSH! SUCH INNOCENT, YOUTHFUL DESIRES SHOULDN’T BE QUESTIONED!"

        show yuri2 fangirl4 at p4_2
        voice audio.yuri_v_giggle1
        yu "I understand you, Keitaro~ No need to explain!"

        hide yuri2_swim
        hide yuri2 fangirl4
        show yuri_swim at p4_2
        show yuri doom1 at p4_2
        voice audio.yuri_v_request2
        yu "Soooo… show me the other pictures~!"

        show keitaro panic2 at p4_3
        voice audio.keitaro_v_aah2
        k "A-Ah… Ms. Yuri… "

        hide yoichi2_swim
        hide yoichi2 angry3
        show yoichi_swim at p4_4
        show yoichi confident3 at p4_4
        voice audio.yoichi_v_hehe2
        yi "Hehe… See? I told you they would like them."

        show yoichi playful1 at p4_4
        voice audio.yoichi_v_yuri3
        yi "Hey, crazy lady! You can keep that if you give Keitaro his photography badge!"

        hide yuri_swim
        hide yuri doom1
        show yuri2_swim at p4_2
        show yuri2 fangirl10 at p4_2
        voice audio.yuri_v_omg1d
        yu "TAKE ALL THE FREAKING BADGES! I DON’T GIVE A DAMN!!!" with vpunch

        hide yoshinori_swim
        hide yoshinori confused3
        show yoshinori2_swim at p4_1
        show yoshinori2 angry2 at p4_1
        voice audio.yoshinori_v_yuri4
        yo "N-No, Yuri…! We can’t do that! These badges are yet to be earned by the other campers who are still working on their activity!"

        hide yoshinori2_swim
        hide yoshinori2 angry2
        show yoshinori_swim at p4_1
        show yoshinori tired1 at p4_1
        voice audio.yoshinori_v_sigh2
        yo "A-And besides, it would be highly inappropriate to reward this kind of... ermm... content..."

        hide yuri2_swim
        hide yuri2 fangirl10
        show yuri_swim at p4_2
        show yuri angry1 at p4_2
        voice audio.yuri_v_fear1
        yu "Why?! What’s wrong with this kind of content, Yoshi? Isn’t this what paradise is made out of? "

        hide yoichi_swim
        hide yoichi playful1
        show yoichi2_swim at p4_4
        show yoichi2 playful3 at p4_4
        voice audio.yoichi_v_hah1
        yi "Heh, crazy lady seems to agree with us."

        show yoshinori serious1 at p4_1
        voice audio.yoshinori_v_but2
        yo "B-But... having this kind of-"

        hide yoichi2_swim
        hide yoichi2 playful3
        show yoichi_swim at p4_4
        show yoichi talking1 at p4_4
        voice audio.yoichi_v_hey2
        yi "Just give us the damn badge already, Sheriff Brokeback!"

        show yoshinori sigh1 at p4_1
        voice audio.yoshinori_v_sigh2
        yo "*sigh*... Well... I suppose, disregarding the theme of this photograph, this may prove to be... somewhat artistic."

        show yoshinori compassion1 at p4_1
        yo "I guess, by some standard of expression, you really have earned this badge, Keitaro."

        show cg_fade at truecenter
        show fx_badge_photo at fx_pos with dissolve

        voice audio.keitaro_v_impressed1
        k "Yay! I got my first badge too!"
        k "Isn’t this great, Yoichi? We got our first badges together after all!"

        hide cg_fade
        hide fx_badge_photo
        with dissolve

        show keitaro talking1 at p4_3
        voice audio.keitaro_v_gratitude1
        k "Thanks for helping me along the way! It really means a lot!"

        hide yoichi_swim
        hide yoichi talking1
        show yoichi2_swim at p4_4
        show yoichi2 pout1 at p4_4
        voice audio.yoichi_v_hah2
        yi "N-No need to thank me, dummy..."

        show yoshinori angry2 at p4_1
        voice audio.yoshinori_v_yuri2
        yo "And as for that photograph, Yuri…"

        show yoshinori_swim at p4_2
        show yoshinori angry2 at p4_2
        with move

        show yoshinori_swim at p4_1
        show yoshinori angry2 at p4_1
        with move

        yo "*snatches the photo from Yuri*"

        show yuri worry1 at p4_2
        voice audio.yuri_v_takenaway5
        yu "What!? Noooo!! Give it back!!"

        show yoshinori tired2 at p4_1
        voice audio.yoshinori_v_disagree2
        yo "I can’t let you have this, Yuri. "

        hide yuri_swim
        hide yuri worry1
        show yuri2_swim at p4_2
        show yuri2 fangirl2 at p4_2
        voice audio.yuri_v_surprised4a
        yu "What?! Why not?!"

        show yoshinori relief4 at p4_1
        voice audio.yoshinori_v_panic1
        yo "I’m in charge of this activity, remember? So, everything related will be discharged to my possession."

        hide yuri2_swim
        hide yuri2 fangirl2
        show yuri_swim at p4_2
        show yuri talking5 at p4_2
        voice audio.yuri_v_hmph1e
        yu "Just tell us you’re gonna stare at this later while we’re sleeping. Don’t worry, I won’t judge~"

        hide yoshinori_swim
        hide yoshinori tired2
        show yoshinori2_swim at p4_1
        show yoshinori2 surprised2 at p4_1
        voice audio.yoshinori_v_surprised3a
        yo "T-That’s preposterous! I wouldn’t do something like that!"

        show yuri_swim at left1
        show yuri angry3 at left1
        with move

        voice audio.yuri_v_ugh1a
        yu "Then give it to me if you have no use for it!"

        voice audio.yuri_v_hngh1a
        yu "Nnghhh…"

        show yuri_swim at left3
        show yuri angry3 at left3
        with move

        voice audio.yuri_v_keitaro14b
        yu "KEITARO! I KNOW YOU STILL HAVE MORE IN THERE! I CAN SENSE IT WITH MY GAYDAR!"

        hide yuri_swim
        hide yuri angry3
        show yuri2_swim at left3
        show yuri2 fangirl16 at left3
        voice audio.yuri_v_yesplease1a
        yu "You have something much naughtier, don’t you?!"

        show yoshinori2 angry2 at p4_1
        voice audio.yoshinori_v_yuri4
        yo "Yuri! You’ve already badgered these campers long enough! It’s time for you to calm down."

        show yoshinori2_swim at left2
        show yoshinori2 angry2 at left2
        with move

        show yoshinori2_swim at p10_1a
        show yoshinori2 angry2 at p10_1a
        show yuri2_swim at p10_2a
        show yuri2 fangirl2 at p10_2a
        with move

        voice audio.yuri_v_takenaway1
        yu "Nooooo!!!"

        show yuri2 fangirl4 at p10_2a
        voice audio.yuri_v_keitaro4
        yu "Keitaro! You know where to find me, alright?! I’m counting on you to show me your stash!!!"
        yu "*wink* *wink*"

        hide yoshinori2_swim
        hide yoshinori2 angry2
        show yoshinori_swim at p10_1a
        show yoshinori talking2 at p10_1a
        voice audio.yoshinori_v_rush3
        yo "Keitaro won’t be giving you anything, Yuri. Come along now!"

        hide yoshinori_swim
        hide yoshinori talking2
        hide yuri2_swim
        hide yuri2 fangirl4
        with moveoutleft

        show keitaro_swim at left2
        show keitaro laugh1 at left2
        show keitaro_camera1 at left2
        show yoichi2_swim at right2
        show yoichi2 angry3 at right2
        with move

        voice audio.yoichi_v_hah1
        yi "That crazy lady really needs to see a doctor."

        show keitaro laugh2 at left2
        voice audio.keitaro_v_laugh4
        k "Hehe… I don’t think Ms. Yuri is that crazy, Yoichi. We should be used to it by now."

        show yoichi2 angry1 at right2
        voice audio.yoichi_v_disagree3
        yi "No way am I getting used to her! She’s a walking cringefest."

        show keitaro talking1 at left2
        voice audio.keitaro_v_conjunction1b
        k "Anyway, we got our first badge! I’ll take a picture of it, and put it in my journal! "

        show keitaro excited2 at left2
        voice audio.keitaro_v_laugh1
        k "This is extra special since I earned it with you, Yoichi! "

        show yoichi2 talking2 at right2
        voice audio.yoichi_v_sigh2
        yi "I’ll probably keep it too, I guess…"

        show keitaro talking1 at left2
        voice audio.keitaro_v_happy2
        k "Great! Haha, it looks like we're the first ones to earn badges too! I bet the others are still working on theirs."

        show keitaro talking2 at left2
        k "We don't have to do activities anymore; we can just have a lazy day!"

        show yoichi2 relief4 at right2
        voice audio.yoichi_v_rush4c
        yi "We're at a frikkin’ beach! Aren't you the one who always wants to go out and make the most out of every day or something?"
        yi "I'd be happy sitting around all day, b-but I'm sure you won't be!"

        show keitaro compassion1 at left2
        k "{i}(Yoichi is so obvious... He won't say it, but I know he wants to play more today.){/i}"
        k "{i}(It's cute, though... I guess I'll come up with something for him!){/i}"

        $ shuffle_menu()
        $ working = False
        menu:
            k "{i}(It's cute, though... I guess I'll come up with something for him!){fast}{/i}"
            "How about we go swimming?":
                $ working = True
                $ sidequest_yoshinori = True
                hide keitaro_swim
                hide keitaro compassion1
                hide keitaro_camera1
                show keitaro2_swim at left2
                show keitaro2 thinking2 at left2
                show keitaro_camera2 at left2
                voice audio.keitaro_v_thinking5a
                k "How about we go swimming again?"

                show yoichi2 confused3 at right2
                voice audio.yoichi_v_unsure1
                yi "We were just in the water a while ago! My mouth’s still salty from all that seawater! "

                voice audio.yoichi_v_confused1
                yi "You sure you wanna swim more?"

                hide keitaro2_swim
                hide keitaro2 thinking2
                hide keitaro_camera2
                show keitaro_swim at left2
                show keitaro talking2 at left2
                show keitaro_camera1 at left2
                voice audio.keitaro_v_agree2
                k "Yeah! We’re not at a beach that often, so we should use the water as much as we can!"

                hide yoichi2_swim
                hide yoichi2 confused3
                show yoichi_swim at right2
                show yoichi talking3 at right2
                voice audio.yoichi_v_thinking2
                yi "I guess, if you really want to… "

                show keitaro excited1 at left2
                voice audio.keitaro_v_happy1
                k "Yay! Come on, let’s go~ "

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                $ renpy.pause (1.0, hard=True)

                scene bg_beach2_day with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show keitaro_swim at p5_1
                show keitaro talking2 at p5_1
                show yoichi_swim at p5_2
                show yoichi normal1 at p5_2
                show yoshinori_swim at right3
                show yoshinori normal1 at right3
                voice audio.keitaro_v_oh4
                k "Oh, look! Isn’t that Scoutmaster Yoshi? "

                show yoichi playful3 at p5_2
                voice audio.yoichi_v_hah1
                yi "Heh. I guess he’s done taking care of another one of the crazy lady’s episodes."

                show natsumi_swim at p5_5
                show natsumi talking2 at p5_5
                with dissolve

                voice audio.natsumi_v_agree7a
                n "I’m ready, sir!"

                show yoshinori talking2 at right3
                voice audio.yoshinori_v_impressed4
                yo "Good! Come closer, and let me demonstrate how to do it!"

                show natsumi_swim at right
                show natsumi talking2 at right
                with move

                show keitaro surprised1 at p5_1
                voice audio.keitaro_v_oh3
                k "Oh! It looks he’s having a badge activity with Natsumi!"

                hide keitaro_swim
                hide keitaro surprised1
                show keitaro2_swim at p5_1
                show keitaro2 confused1 at p5_1
                voice audio.keitaro_v_question5
                k "W-What are they doing, though? Why are they lying down on the sand?"

                show yoichi angry1 at p5_2
                voice audio.yoichi_v_grr3
                yi "The balls on those two dorks…! To think they’d force us to do some lame activities while they just slack off doing nothing!"

                show natsumi_swim at right2
                show natsumi talking2 at right2
                with move

                hide keitaro2_swim
                hide keitaro2 confused1
                show keitaro_swim at p5_1
                show keitaro panic2 at p5_1
                voice audio.keitaro_v_panic1
                k "W-Wah! Why is Scoutmaster Yoshi on top of Natsumi like that?!"

                hide yoichi_swim
                hide yoichi angry1
                show yoichi2_swim at p5_2
                show yoichi2 playful1 at p5_2
                voice audio.yoichi_v_hah1
                yi "Looks like we’re not the only ones who thought of directing a porno for our activity."

                show keitaro talking2 at p5_1
                voice audio.keitaro_v_yoichi6
                k "Y-Yoichi! Don’t say that out loud! They might hear u-"

                show yoshinori surprised4 at right3
                voice audio.yoshinori_v_surprised4a
                yo "A-Ah! Yoichi, Keitaro! "

                show keitaro panic1 at p5_1
                voice audio.keitaro_v_panic2
                k "Wah! Scoutmaster Yoshi!"

                show keitaro_swim at p4_1
                show keitaro panic1 at p4_1
                show yoichi2_swim at p4_2
                show yoichi2 annoyed1 at p4_2
                show yoshinori_swim at p4_3
                show yoshinori thinking1 at p4_3
                show natsumi_swim at p4_4
                show natsumi surprised1 at p4_4
                with move

                voice audio.yoshinori_v_thinking1
                yo "I thought you two were going to relax while everyone else finished with their activities? "

                show yoichi2 angry3 at p4_2
                voice audio.yoichi_v_annoyed2
                yi "Nevermind what we were doing. Why the hell were you straddling Mr. Perfect?!"

                hide natsumi_swim
                hide natsumi surprised1
                show natsumi2_swim at p4_4
                show natsumi2 talking2 at p4_4
                voice audio.natsumi_v_disagree2
                n "H-He wasn’t straddling me, Yoichi! He was demonstrating a part of my badge-earning activity!"

                show yoichi2 playful3 at p4_2
                voice audio.yoichi_v_hah2
                yi "Is it the “How to Top” badge or something? Because if so, Keitaro and I-"

                show keitaro surprised1 at p4_1
                voice audio.keitaro_v_conjunction2b
                k "ACTUALLY! We were just trying to see what badge you were earning, Natsumi!"

                show keitaro talking2 at p4_1
                voice audio.keitaro_v_thinking5a
                k "We were about to go for a swim when we passed by you two on top of each other like that. We just got curious."

                show yoshinori talking2 at p4_3
                voice audio.yoshinori_v_apology1
                yo "Sorry if we confused you two! Natsumi here is trying to earn his CPR Badge."

                show yoichi2 confused3 at p4_2
                voice audio.yoichi_v_confused1
                yi "What the hell is a CPR? Is that like Cock Position Rules or something? "

                show natsumi2 talking1 at p4_4
                voice audio.natsumi_v_thinking2a
                n "Umm… CPR is a procedure to save drowning victims, Yoichi…"

                hide yoichi2_swim
                hide yoichi2 confused3
                show yoichi_swim at p4_2
                show yoichi playful3 at p4_2
                voice audio.yoichi_v_hah1
                yi "By what? Humping the water out of someone’s dick?"

                show yoshinori grin1 at p4_3
                voice audio.yoshinori_v_panic1
                yo "Ehem! Allow me to explain, Yoichi!"

                show yoshinori talking2 at p4_3
                voice audio.yoshinori_v_conjunction8a
                yo "When someone is saved from drowning, they often have water in their lungs and can’t breathe properly!"

                show yoshinori talking1 at p4_3
                voice audio.yoshinori_v_conjunction2c
                yo "In order to save them, you often have to perform mouth-to-mouth resuscitation!"

                hide yoichi_swim
                hide yoichi playful3
                show yoichi2_swim at p4_2
                show yoichi2 confused3 at p4_2
                voice audio.yoichi_v_confused1
                yi "Re… sissy… what?"

                show yoshinori talking2 at p4_3
                voice audio.yoshinori_v_yoichi3
                yo "Close, Yoichi! It’s when place your mouth on the victim's while pinching their nose shut to push air into their lungs."

                hide yoichi2_swim
                hide yoichi2 confused3
                show yoichi_swim at p4_2
                show yoichi playful1 at p4_2
                voice audio.yoichi_v_hah1
                yi "In other words, making out."

                hide natsumi2_swim
                hide natsumi2 talking1
                show natsumi_swim at p4_4
                show natsumi talking4 at p4_4
                voice audio.natsumi_v_denial2
                n "That’s not true, Yoichi! It’s a professional practice that all medical personnel have to learn!"

                show natsumi confident1 at p4_4
                voice audio.natsumi_v_unsure2
                n "Someday, I might pursue a career as a lifeguard! And I need to know CPR to get the job, so I asked Scoutmaster Yoshi to teach me!"

                show natsumi talking1 at p4_4
                voice audio.natsumi_v_laugh2
                n "He even offered to give me a badge for it! How cool is that?"

                show keitaro amazed1 at p4_1
                voice audio.keitaro_v_amazed2
                k "Oh, wow. That does sound cool! And it sounds like something everybody should learn!"

                show keitaro thinking2 at p4_1
                voice audio.keitaro_v_thinking5a
                k "Can we join you guys?"

                show yoshinori talking1 at p4_3
                voice audio.yoshinori_v_agree2a
                yo "Sure, I’d be happy to teach you two!"

                hide yoichi_swim
                hide yoichi playful1
                show yoichi2_swim at p4_2
                show yoichi2 angry1 at p4_2
                voice audio.yoichi_v_unsure2
                yi "Are you kidding me?! I don’t wanna make out with any of these dorks!"

                show natsumi sigh2 at p4_4
                voice audio.natsumi_v_sigh1
                n "*sigh* We already told you, Yoichi. It’s nothing like that at all…"

                show yoshinori talking3 at p4_3
                voice audio.yoshinori_v_thinking1
                yo "How about we let you partner with Keitaro here for this activity. That is, if you’re not as comfortable to doing it with us?"

                show keitaro talking2 at p4_1
                voice audio.keitaro_v_rush3c
                k "Come on, Yoichi. Let’s do it! It’ll be awesome to learn how to do CPR!"

                show yoichi2 angry3 at p4_2
                voice audio.yoichi_v_agree3c
                yi "Ugh… Fine! But if it just turns out to be a make-out session, then I’m outta here!"

                show yoshinori excited1 at p4_3
                voice audio.yoshinori_v_impressed4
                yo "That sounds like a yes to me! "

                show yoshinori talking1 at p4_3
                voice audio.yoshinori_v_conjunction6a
                yo "I’ll let you try it out for yourself first, Yoichi! Why don’t you lie on the ground, Keitaro?"

                show keitaro_swim at left
                show keitaro confused2 at left
                with move

                voice audio.keitaro_v_thinking5a
                k "L-Like this, sir?"

                show yoshinori talking1 at p4_3
                voice audio.yoshinori_v_agree3a
                yo "Perfect! Now Yoichi, go ahead and position yourself over him!"

                show yoichi2_swim at left2
                show yoichi2 angry3 at left2
                with move

                hide yoichi2_swim
                hide yoichi2 angry3
                show yoichi_swim at left2
                show yoichi playful3 at left2
                voice audio.yoichi_v_hah1
                yi "Easy enough – Keitaro should be pretty used to me being on top of him, after all."

                show keitaro talking2 at left
                voice audio.keitaro_v_yoichi6
                k "Y-Yoichi…!"

                show yoshinori talking2 at p4_3
                voice audio.yoshinori_v_agree4a
                yo "Perfect! Now, pinch Keitaro’s nose close, and put your mouth over his, Yoichi!"

                show cg_fade at truecenter
                show fx_sidequest_yoshinori1 at fx_pos
                with Dissolve(0.25)

                voice audio.keitaro_vsxy2_line12
                k "Mmmf!"
                yi "*muffled* Like this?"

                voice audio.yoshinori_v_annoyed2
                yo "That’s it! Now give Keitaro a breath of air!"

                hide fx_sidequest_yoshinori1
                show fx_sidequest_yoshinori2 at fx_pos
                voice audio.taiga_v_blowfloat5
                yi "Pffffff!"

                hide cg_fade
                hide fx_sidequest_yoshinori2
                with dissolve

                show keitaro_swim at p4_1
                show keitaro pain1 at p4_1
                show yoichi_swim at p4_2
                show yoichi confused1 at p4_2
                with move

                voice audio.keitaro_v_sick2a
                k "*cough* *cough*"

                show keitaro angry1 at p4_1
                voice audio.keitaro_v_yoichi7
                k "Y-Yoichi! You didn’t have to stick your tongue in too!"

                show yoichi annoyed1 at p4_2
                voice audio.yoichi_v_what1
                yi "What? You guys told me this wasn’t a make-out session, but it sure feels like one."

                show yoshinori laugh1 at p4_3
                voice audio.yoshinori_v_laugh1
                yo "Haha, that was good for your first try, Yoichi!"

                show yoshinori talking2 at p4_3
                voice audio.yoshinori_v_natsumi3
                yo "Were you able to observe, Natsumi?"

                show natsumi talking1 at p4_4
                voice audio.natsumi_v_agree7a
                n "Yes, sir! I think I see what I need to do now!"

                show yoshinori talking1 at p4_3
                voice audio.yoshinori_v_impressed4
                yo "Great! Then let’s try it together as well! I'll lay on the ground and you can perform CPR on me!"

                voice audio.yoshinori_v_keitaro1
                yo "Come over here as well, Keitaro, Yoichi! We’ll show you both a few techniques to improve your resuscitation!"

                hide yoichi_swim
                hide yoichi annoyed1
                show yoichi2_swim at p4_2
                show yoichi2 annoyed4 at p4_2
                voice audio.yoichi_v_annoyed5b1
                yi "Ugh… Somehow I feel like this is going to go forever…"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.pause (1.0, hard=True)
                $ time_transition_day_to_sunset()
                scene cg black with fade
                $ renpy.pause (1.0, hard=True)

                scene bg_beach2_sunset with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show keitaro_swim at p4_1
                show keitaro normal1 at p4_1
                show yoichi2_swim at p4_2
                show yoichi2 normal1 at p4_2
                show yoshinori_swim at p4_3
                show yoshinori talking1 at p4_3
                show natsumi_swim at p4_4
                show natsumi normal1 at p4_4
                voice audio.yoshinori_v_impressed4
                yo "And perfect! Great job, you two! You really got the hang of it!"

                show keitaro talking1 at p4_1
                voice audio.keitaro_v_gratitude1
                k "T-Thank you, sir… It got a lot easier when Yoichi stopped sticking his tongue in my mouth…"

                show yoichi2 playful3 at p4_2
                voice audio.yoichi_v_hah2
                yi "Don’t pretend you didn’t like it. My lips weren’t sore from all the kissing today for nothing! "

                show yoshinori talking1 at p4_3
                voice audio.yoshinori_v_amazed1
                yo "Even still, I think you did quite well too, Yoichi!"

                show yoshinori grin1 at p4_3
                voice audio.yoshinori_v_impressed2
                yo "I’m proud to say that I believe you three are now capable of saving someone with this skill now!"

                show yoshinori talking1 at p4_3
                voice audio.yoshinori_v_celebrate1
                yo "Having said that, you’ve all earned this badge!"

                show cg_fade at truecenter
                show fx_badge_cpr at fx_pos with dissolve

                voice audio.natsumi_v_impressed1
                n "Wow, the limited-edition badge…!"

                voice audio.keitaro_v_impressed2
                k "It looks so cool! Don’t you think so, Yoichi?"

                voice audio.yoichi_v_apology5
                yi "Hmph. It’s alright, I guess…"

                voice audio.natsumi_v_gratitude1
                n "Thank you, Scoutmaster Yoshi!"

                voice audio.yoshinori_v_response1
                yo "Of course! You three earned it!"

                hide cg_fade
                hide fx_badge_cpr
                with dissolve

                show keitaro talking1 at p4_1
                voice audio.keitaro_v_happy1
                k "Look at that, Yoichi! We earned two badges today! Isn’t that awesome?"

                show natsumi amazed1 at p4_4
                voice audio.natsumi_v_oh1
                n "Wow! Yoichi has never earned any badges, and now he’s earned two in a day? I’m impressed!"

                hide yoichi2_swim
                hide yoichi2 playful3
                show yoichi_swim at p4_2
                show yoichi playful1 at p4_2
                voice audio.yoichi_v_hah1
                yi "Scared I’m gonna beat your record, Mr. Perfect?"

                show natsumi talking2 at p4_4
                voice audio.natsumi_v_denial2
                n "N-Not at all! I’m just happy to see you participating in activities now!"

                hide yoshinori_swim
                hide yoshinori talking1
                show yoshinori2_swim at p4_3
                show yoshinori2 talking1 at p4_3
                voice audio.yoshinori_v_agree1a
                yo "I agree with Natsumi, Yoichi! It’s so great to see you enjoying yourself with camp activities! "

                hide yoshinori2_swim
                hide yoshinori2 talking1
                show yoshinori_swim at p4_3
                show yoshinori laugh2 at p4_3
                voice audio.yoshinori_v_laugh1
                yo "Maybe next time we have a badge-earning activity, you can earn even more!"

                show yoichi annoyed1 at p4_2
                voice audio.yoichi_v_annoyed2
                yi "As long as those activities aren’t boring, I guess you can count me in. "

                show yoshinori laugh1 at p4_3
                voice audio.yoshinori_v_encourage1
                yo "Haha! That’s the spirit, Yoichi! "

                show yoshinori talking1 at p4_3
                voice audio.yoshinori_v_conjunction6a
                yo "Anyway! It’s getting late and I need to go and make sure all of the other campers have at least finished with their activities!"

                show yoshinori thinking1 at p4_3
                voice audio.yoshinori_v_thinking1
                yo "Why don’t the three of you head back to your tent and relax? "

                show yoshinori grin1 at p4_3
                yo "I’m sure it won’t be long before we’re called to dinner!"

                show yoichi angry3 at p4_2
                voice audio.yoichi_v_apology5
                yi "You better not be serving us grass and fish again like yesterday."

                show yoshinori talking4 at p4_3
                voice audio.yoshinori_v_disagree1
                yo "Of course not, Yoichi! We’re having BBQ tonight!"

                show yoichi talking2 at p4_2
                voice audio.yoichi_v_celebrate2
                yi "Now you’re talking!"

                show keitaro amazed1 at p4_1
                voice audio.keitaro_v_amazed2
                k "Wahhh… That sounds so good… My mouth is already watering…"

                show natsumi laugh1 at p4_4
                voice audio.natsumi_v_laugh1
                n "Haha, don’t get too excited, guys! It’s not done cooking yet, like Scoutmaster Yoshi said. "

                show natsumi talking2 at p4_4
                n "For now, let’s just go wait patiently at our tent!"

                show keitaro talking1 at p4_1

                k "Right! Thank you again for the badges and activities today, sir!"

                show yoshinori talking1 at p4_3
                voice audio.yoshinori_v_response1
                yo "It was my pleasure, Keitaro! See you boys at dinner!"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                $ renpy.pause (1.0, hard=True)

                scene bg_beach_sunset_tent with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music beachside_night loop
                play bgsound sfxloop_wavesday loop

                show natsumi_sleep at left
                show natsumi laugh1 at left
                show yoichi2_sleep at center
                show yoichi2 tired1 at center
                show keitaro_sleep at right
                show keitaro normal1 at right
                voice audio.natsumi_v_laugh2
                n "We had quite a long day today, huh?"

                show keitaro talking1 at right
                voice audio.keitaro_v_agree2
                k "You bet! I wonder if the others are finished with their activities too… It’s already late…"

                show natsumi_sleep at p5_1
                show natsumi normal1 at p5_1
                show yoichi2_sleep at p5_3
                show yoichi2 tired1 at p5_3
                show keitaro_sleep at p5_5
                show keitaro normal1 at p5_5
                with move

                show hunter2_sleep at p5_2
                show hunter2 tired1 at p5_2
                show hiro2_sleep at p5_4
                show hiro2 tired3 at p5_4
                with dissolve

                voice audio.hiro_v_relief5
                hi "Whew! I’m beat! Today was so jam-packed… "

                show keitaro surprised1 at p5_5
                voice audio.keitaro_v_oh3
                k "Oh! Welcome back, guys! How did your activities go?"


                hu "I’m exhausted... Felix and I were walking on the beach all day long and then worked on some crafting for our badge activity… "

                show keitaro talking2 at p5_5
                voice audio.keitaro_v_thinking3
                k "Hmm… Maybe having dinner will make us feel a little better. I’m feeling kinda hungry..."

                show hiro2 angry3 at p5_4
                voice audio.hiro_v_ugh2
                hi "Ugh… Can we not talk about food for now, Keitaro?"

                show natsumi talking2 at p5_1
                voice audio.natsumi_v_surprised1
                n "That’s a surprise. I thought you were always hungry, Hiro!"

                show hiro2 talking3 at p5_4
                voice audio.hiro_v_conjunction2c
                hi "Well… not this time… My tummy hurts from all the different food I cooked with Bro-Aiden for the activity today…"

                show keitaro talking1 at p5_5
                voice audio.keitaro_v_hiro10
                k "At least you were able to get your badge, Hiro!"

                show hiro2 talking1 at p5_4
                voice audio.hiro_v_hmph2
                hi "I still can’t believe that you and Wolfboy got a badge way before me, though!"

                show yoichi2 confident3 at p5_3
                voice audio.yoichi_v_hah2
                yi "That just proves how much better I am than you, Torch-head!"

                show natsumi talking1 at p5_1
                voice audio.natsumi_v_celebrate1
                n "What matters is that we all successfully earned our own well-deserved badges!"

                show natsumi talking2 at p5_1
                voice audio.natsumi_v_conjunction4
                n "But to be honest, I’m quite surprised that Yoichi participated in an activity! I was so sure that he would run away like usual!"
            "I want to work out some more!":
                $ working = True
                $ sidequest_aiden = True
                show keitaro shy1 at left2
                voice audio.keitaro_v_well2
                k "I’m kinda jealous of your muscle badge… Can you teach me how to work out sometime?"

                hide yoichi2_swim
                hide yoichi2 relief4
                show yoichi_swim at right2
                show yoichi talking1 at right2
                voice audio.yoichi_v_question1a
                yi "Whoa, that’s a surprise. You seriously wanna work out?"

                show keitaro talking2 at left2
                voice audio.keitaro_v_agree2
                k "Yeah! Maybe I’ll get muscles like yours then!"

                show yoichi playful1 at right2
                voice audio.yoichi_v_hah1
                yi "Hah! That’ll take some time, but you could do it if you tried hard enough!"

                show yoichi talking2 at right2

                yi "And it’s better to start sooner than later! Follow me and let’s find some weights to lift!"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                $ renpy.pause (1.0, hard=True)

                scene bg_beach2_day with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show keitaro_swim at left
                show keitaro normal1 at left
                show yoichi2_swim at center
                show yoichi2 normal1 at center
                show aiden_swim at right
                show aiden talking2 at right
                voice audio.aiden_v_surprised2b
                a "Oh, Yoichi, Keitaro! Hello!"

                show yoichi2 confused3 at center
                voice audio.yoichi_v_aiden5
                yi "Buttcheeks? Shouldn’t you be cooking or something?"

                show aiden laugh2 at right
                voice audio.aiden_v_laugh2
                a "Haha, I’ve actually finished the prep work for that now. I’m just moving these barrels of water over to each of the tents!"

                show aiden confident3 at right
                voice audio.aiden_v_conjunction2b
                a "They’re pretty heavy, but it’s a great workout!"

                show keitaro talking2 at left
                voice audio.keitaro_v_oh3
                k "Oh! We were just about to work out too, sir!"

                show aiden playful4 at right
                voice audio.aiden_v_impressed3b
                a "Oho~ Working on those muscles, huh little dudes?"

                show aiden talking4 at right
                voice audio.aiden_v_gottawork2
                a "Why don’t you guys join me? I could use some workout buddies!"

                show keitaro talking1 at left
                voice audio.keitaro_v_sure1
                k "Sure! What do you say, Yoichi?"

                show yoichi2 thinking1 at center
                voice audio.yoichi_v_thinking2
                yi "Hmm… I gotta admit, Buttcheeks does have a pretty rockin’ bod of his own. He must spend a lot of time working out."

                hide yoichi2_swim
                hide yoichi2 thinking1
                show yoichi_swim at center
                show yoichi talking3 at center
                voice audio.yoichi_v_agree8b1
                yi "Alright, I guess you could teach Keitaro here a thing or two!"

                hide aiden_swim
                hide aiden talking4
                show aiden2_swim at right
                show aiden2 excited1 at right
                voice audio.aiden_v_amazed2
                a "Awesome~! You two can help me move these barrels!"

                show aiden2 talking2 at right
                voice audio.aiden_v_keitaro2
                a "Here, why don’t you try and pick one up, Keitaro?"

                show keitaro talking1 at left
                voice audio.keitaro_v_yessir1a
                k "Y-Yes, sir!"

                show yoichi_swim at left
                show yoichi normal1 at left
                show aiden2_swim at center
                show aiden2 talking2 at center
                show keitaro_swim at right
                show keitaro normal1 at right
                with move

                hide aiden2_swim
                hide aiden2 talking2
                show aiden_swim at center
                show aiden talking3 at center
                voice audio.aiden_v_agree3b
                a "Alright, now make sure to get a firm grip around the base, and then lift with your legs!"

                hide keitaro_swim
                hide keitaro normal1
                show keitaro2_swim at right
                show keitaro2 confused3 at right
                voice audio.keitaro_v_surprised6
                k "H-Huh? How do I do that?"

                show aiden talking1 at center
                voice audio.aiden_v_yoichi2
                a "Wanna explain, Yoichi?"

                show yoichi talking2 at left
                voice audio.yoichi_v_conjunction1e
                yi "You gotta make sure the pressure is on your legs, so spread your legs out and squat, Keitaro!"

                show yoichi talking1 at left
                yi "Keep your back straight and then lift up!"

                hide keitaro2_swim
                hide keitaro2 confused3
                show keitaro_swim at right
                show keitaro pain1 at right
                voice audio.keitaro_v_annoyed3a
                k "Hnnnnngghhhhh!" with vpunch

                show keitaro sigh1 at right
                voice audio.keitaro_v_pant1a
                k "*huff* *huff*"

                hide keitaro_swim
                hide keitaro sigh1
                show keitaro2_swim at right
                show keitaro2 angry1 at right
                voice audio.keitaro_v_aiden4
                k "T-This barrel must weigh a thousand pounds! Can you really lift it, Sir Aiden?"

                show aiden laugh2 at center
                voice audio.aiden_v_laugh1
                a "Haha, yup! It is heavy, but I’ve been building up my muscles for a long time, so I’ve got a lot to lift with!"

                hide keitaro2_swim
                hide keitaro2 angry1
                show keitaro_swim at right
                show keitaro amazed1 at right
                voice audio.keitaro_v_amazed1
                k "Wooow…."

                hide yoichi_swim
                hide yoichi talking1
                show yoichi2_swim at left
                show yoichi2 confident3 at left
                voice audio.yoichi_v_apology5
                yi "Hmph! Not bad, but it’s nothing I can’t do too! Here. Watch!"

                show aiden_swim at left
                show aiden laugh2 at left
                show keitaro_swim at center
                show keitaro amazed1 at center
                show yoichi2_swim at right
                show yoichi2 confident3 at right
                with move

                play sound barrelcrash
                hide yoichi2_swim
                hide yoichi2 confident3
                show yoichi_swim at right
                show yoichi talking2 at right
                voice audio.yoichi_v_argh1
                yi "Hnngh… Grah!"

                show keitaro talking2 at center
                voice audio.keitaro_v_yoichi7
                k "Y-Yoichi! You broke the barrel!" with vpunch

                show keitaro awkward1 at center
                voice audio.keitaro_v_thinking5a
                k "I think that was supposed to be our water supply…"

                hide aiden_swim
                hide aiden laugh2
                show aiden2_swim at left
                show aiden2 laugh2 at left
                voice audio.aiden_v_laugh1
                a "Haha, it’s alright Keitaro. It was just one! We have extras, anyway."

                show aiden2 talking1 at left
                voice audio.aiden_v_amazed2
                a "It doesn’t look like lifting them will be a problem for Yoichi, though~ Your muscles are no joke either, bro!"

                show yoichi confident3 at right
                voice audio.yoichi_v_boastful2
                yi "Hah! I knew you’d be impressed. So, do we move all these barrels now?"

                hide aiden2_swim
                hide aiden2 talking1
                show aiden_swim at left
                show aiden talking2 at left
                voice audio.aiden_v_agree1a
                a "Yup! Come on, we can do it together! You and I can both give Keitaro pointers on the way too!"

                show yoichi talking1 at right
                voice audio.yoichi_v_agree8c2
                yi "Alright!"

                show cg_fade at truecenter
                show fx_sidequest_aiden1 at fx_pos with Dissolve(0.25)
                voice audio.yoichi_v_celebrate2
                yi "Alright, this is my kind of workout!"

                voice audio.keitaro_v_wait1
                k "W-Wait up… *huff* you guys…!"

                voice audio.aiden_v_encourage1
                a "Keep going, Keitaro! You’re doing great!"

                voice audio.aiden_v_scheming2
                a "Just follow our techniques!"

                voice audio.keitaro_v_agree5c
                k "Hngh…. A-Alright…"

                voice audio.yoichi_v_happy4
                yi "Hahaha! I could do this all day!"

                voice audio.aiden_v_playful1c
                a "Good thing too, ‘cuz there’s a lot more where these came from!"

                voice audio.keitaro_v_sigh4
                k "*sigh* This is going to be a long afternoon…"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.pause (1.0, hard=True)
                $ time_transition_day_to_sunset()
                scene cg black with fade
                $ renpy.pause (1.0, hard=True)

                scene bg_beach_sunset_tent with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show keitaro2_swim at left
                show keitaro2 pain2 at left
                show yoichi_swim at center
                show yoichi grin1 at center
                show aiden_swim at right
                show aiden grin1 at right
                voice audio.keitaro_v_pain2
                k "Oww… My body is so sore…"

                show aiden confident4 at right
                voice audio.aiden_v_compassion2b
                a "That’s the sign of a good workout, Keitaro! You only get that feeling when you’ve really pushed your body!"

                hide aiden_swim
                hide aiden confident4
                show aiden2_swim at right
                show aiden2 talking1 at right

                a "And for that, I want to give you this…"

                show cg_fade at truecenter
                show fx_badge_muscle at fx_pos with dissolve
                voice audio.aiden_v_scheming2
                a "Your very own ‘muscle badge’!"

                voice audio.keitaro_v_doubt3
                k "Wah! Really?! I get to earn two badges today?!"

                voice audio.aiden_v_agree1a
                a "Why not? You earned it in the best possible way!"

                voice audio.keitaro_v_gratitude1
                k "Thank you, Sir Aiden! And you too, Yoichi!"

                voice audio.yoichi_v_annoyed2
                yi "Psh. You got that yourself."

                hide cg_fade
                hide fx_badge_muscle
                with dissolve

                hide keitaro2_swim
                hide keitaro2 pain2
                show keitaro_swim at left
                show keitaro excited1 at left
                show yoichi confident3 at center
                voice audio.yoichi_v_hah1
                yi "Though I gotta say Buttcheeks, I’m impressed! You made a pretty good workout routine on the fly. "

                hide aiden2_swim
                hide aiden2 talking1
                show aiden_swim at right
                show aiden laugh1 at right
                voice audio.aiden_v_laugh2
                a "Haha, of course! I gotta be sure to make the time to stay in shape!"

                hide aiden_swim
                hide aiden laugh1
                show aiden2_swim at right
                show aiden2 talking1 at right
                voice audio.aiden_v_conjunction1a
                a "You two should join me more often! I’d love the company!"

                show yoichi talking2 at center
                voice audio.yoichi_v_hah1
                yi "You bet! I wouldn’t mind having a workout bro once in a while! "

                show keitaro awkward1 at left
                voice audio.keitaro_v_thinking5a
                k "I-I’ll try and go sometimes too…! Though I know I won’t be anywhere near as fit as you two…"

                show aiden2 talking1 at right
                voice audio.aiden_v_agree2a
                a "Sure thing, buddy! And don’t worry about keeping up! It takes time to build up muscles, after all."

                show aiden2 confident4 at right
                voice audio.aiden_v_conjunction2a
                a "But if you keep at it, you can get as big as Yoichi or even me!"

                show keitaro talking2 at left
                voice audio.keitaro_v_agree1
                k "R-Right!"

                show aiden2 talking1 at right
                voice audio.aiden_v_conjunction1a
                a "Anyway, I bet you boys are hungry after a workout like that!"

                show yoichi talking3 at center
                voice audio.yoichi_v_yeah2
                yi "You bet! I’m freaking starving!"

                show yoichi angry3 at center

                yi "Please tell me you didn’t make some lame, ‘healthy’ crap again..."

                hide aiden2_swim
                hide aiden2 talking1
                show aiden_swim at right
                show aiden relief4 at right
                voice audio.aiden_v_disagree2
                a "Nope, not tonight! We’re having barbecue for dinner!"

                show yoichi excited1 at center
                voice audio.yoichi_v_celebrate2
                yi "HELL YEAH! Finally some meat! I’ll actually be able to eat ‘til I’m stuffed!"

                show aiden talking3 at right
                voice audio.aiden_v_scheming2
                a "Not only does it taste good, meat is a source of protein great for building muscles after you work out!"

                show keitaro talking2 at left
                voice audio.keitaro_v_doubt3
                k "Really? I didn’t know that."

                show aiden talking1 at right
                voice audio.aiden_v_agree1a
                a "Yup! Your body uses the protein in meat to rebuild your torn muscles, making them come back bigger and stronger!"

                show aiden talking2 at right
                voice audio.aiden_v_conjunction5a
                a "Lots of people drink protein shakes, but a good, hearty, meat meal will work too!"

                show yoichi talking2 at center
                voice audio.yoichi_v_yeah2
                yi "Yeah! Why do you think I eat so much of the stuff?"

                hide aiden_swim
                hide aiden talking2
                show aiden2_swim at right
                show aiden2 talking3 at right
                voice audio.aiden_v_conjunction2b
                a "Anyway, I got everything prepped earlier, but I still need to put it all on the grill to cook."

                show aiden2 thinking3 at right
                voice audio.aiden_v_thinking1
                a "Why don’t you two go and rest those muscles for a little bit? I’ll call you guys when dinner’s ready!"

                show yoichi angry1 at center
                voice audio.yoichi_v_rush3
                yi "You better not make us wait too long! I’m starving!"

                show aiden2 laugh1 at right
                voice audio.aiden_v_laugh1
                a "Haha, don’t worry, Yoichi! I’ll be as quick as I can!"

                show aiden2 grin1 at right
                voice audio.aiden_v_gratitude2
                a "Thanks for the help, you two! See you soon!"

                hide aiden2_swim
                hide aiden2 grin1
                with dissolve

                show keitaro_swim at left2
                show keitaro normal1 at left2
                show yoichi_swim at right2
                show yoichi talking1 at right2
                with move

                voice audio.yoichi_v_agree8c2
                yi "Alright, that should be enough fun for today. Let’s go back to the tent."

                hide keitaro_swim
                hide keitaro normal1
                show keitaro2_swim at left2
                show keitaro2 thinking1 at left2
                voice audio.keitaro_v_thinking2
                k "Umm…"

                hide yoichi_swim
                hide yoichi talking1
                show yoichi2_swim at right2
                show yoichi2 sigh1 at right2
                voice audio.yoichi_v_sigh2
                yi "*sigh* Lemme guess – you can’t move?"

                show keitaro2 awkward1 at left2
                voice audio.keitaro_v_laugh9
                k "Ehehe…"

                show yoichi2 annoyed1 at right2
                voice audio.yoichi_v_agree3a
                yi "Fine. Come here, and I’ll carry you again."

                show keitaro2 smile1 at left2
                voice audio.keitaro_v_gratitude3c
                k "Thanks, Yoichi~"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                $ renpy.pause (1.0, hard=True)

                scene bg_beach_sunset_tent with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music beachside_night loop
                play bgsound sfxloop_wavesday loop

                show yoichi2_sleep at left2
                show yoichi2 angry3 at left2
                show keitaro_sleep at right2
                show keitaro normal1 at right2
                voice audio.yoichi_v_apology5
                yi "There you go, you spoiled brat."

                show keitaro laugh2 at right2
                voice audio.keitaro_v_laugh2
                k "Haha, thanks for carrying me again, Yoichi."

                show yoichi2 annoyed1 at left2
                voice audio.yoichi_v_whatever1
                yi "Whatever. You better be able to walk on your own next time you finish your workout."

                show keitaro compassion3 at right2
                voice audio.keitaro_v_confident1
                k "Yes! I’ll do my best!"

                show yoichi2_sleep at p5_3
                show yoichi2 tired1 at p5_3
                show keitaro_sleep at p5_5
                show keitaro normal1 at p5_5
                with move

                show natsumi_sleep at p5_1
                show natsumi normal1 at p5_1
                show hunter2_sleep at p5_2
                show hunter2 tired1 at p5_2
                show hiro2_sleep at p5_4
                show hiro2 tired3 at p5_4
                with dissolve

                voice audio.hiro_v_relief5
                hi "Whew! I’m beat! Today was so jam-packed… "

                show keitaro talking2 at p5_5
                voice audio.keitaro_v_oh3
                k "Oh! Welcome back, guys! How did your activities go?"

                show natsumi talking2 at p5_1
                voice audio.natsumi_v_unsure2
                n "I guess mine went well. I was able to earn a new badge to add to my collection!"


                hu "I’m exhausted... Felix and I were walking on the beach all day long and then worked on some crafting for our badge activity… "

                show keitaro talking2 at p5_5
                voice audio.keitaro_v_thinking3
                k "Hmm… Maybe having dinner will make us feel a little better. I am kinda hungry.."

                show hiro2 angry3 at p5_4
                voice audio.hiro_v_ugh2
                hi "Ugh… Can we not talk about food for now, Keitaro?"

                show natsumi talking2 at p5_1
                voice audio.natsumi_v_surprised1
                n "That’s a surprise. I thought you were always hungry, Hiro!"

                show hiro2 talking3 at p5_4
                voice audio.hiro_v_conjunction2c
                hi "Well… not this time… My tummy hurts from all the different food I cooked with Bro-Aiden for the activity today…"

                show keitaro talking1 at p5_5
                voice audio.keitaro_v_hiro10
                k "At least you were able to get your badge, Hiro!"

                show hiro2 talking1 at p5_4
                voice audio.hiro_v_hmph2
                hi "I still can’t believe that you and Wolfboy got a badge way before me, though!"

                show yoichi2 confident3 at p5_3
                voice audio.yoichi_v_hah2
                yi "That just proves how much better I am than you, Torch-head!"

                show natsumi talking1 at p5_1
                voice audio.natsumi_v_celebrate1
                n "What matters is that we all successfully earned our own well-deserved badges!"

                show natsumi talking2 at p5_1
                voice audio.natsumi_v_conjunction4
                n "But to be honest, I’m quite surprised that Yoichi participated in an activity! I was so sure that he would run away like usual!"
            "Let's walk by the seaside!":
                $ working = True
                $ sidequest_felix = True
                hide keitaro_swim
                hide keitaro compassion1
                hide keitaro_camera1
                show keitaro2_swim at left2
                show keitaro2 talking1 at left2
                show keitaro_camera2 at left2
                voice audio.keitaro_v_thinking5a
                k "How about we go for a walk, Yoichi? A stroll around the beach sounds relaxing!"

                show yoichi2 annoyed1 at right2
                voice audio.yoichi_v_what3
                yi "What? That sounds boring."

                show keitaro2 sad1 at left2
                voice audio.keitaro_v_sad2
                k "Aww, but it’ll be a good way to spend the afternoon with just the two of us!"

                show yoichi2 sigh1 at right2
                voice audio.yoichi_v_sigh2
                yi "*sigh* I guess we’ll still be outside, so fine."

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                $ renpy.pause (1.0, hard=True)

                scene bg_beach2_day with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show keitaro_swim at left2
                show keitaro talking2 at left2
                show yoichi2_swim at right2
                show yoichi2 normal1 at right2
                voice audio.keitaro_v_well1
                k "See~ This isn’t too bad! "

                show yoichi2 talking4 at right2
                voice audio.yoichi_v_annoyed5b2
                yi "I guess… you really like this kind of laid-back stuff, huh?"

                show keitaro talking1 at left2
                voice audio.keitaro_v_agree4b
                k "Yeah! Being surrounded by nature like this really relaxes me! "

                show keitaro grin1 at left2
                voice audio.keitaro_v_laugh2
                k "I just love breathing the fresh air and taking in the sights~"

                show yoichi2 annoyed1 at right2
                voice audio.yoichi_v_apology4
                yi "Ugh… Now you’re starting to sound like Twinkerbell. Or maybe even Snowball…"

                show keitaro laugh2 at left2
                voice audio.keitaro_v_laugh2
                k "Hehe, I like that nickname for Felix. It’s cute~ "

                show yoichi2 talking2 at right2
                voice audio.yoichi_v_conjunction1d
                yi "Well… His hair is all round and white like a snowball…"

                show keitaro laugh1 at left2
                voice audio.keitaro_v_laugh1
                k "Haha, so I guess it’s just a description, not an insult~ "

                show yoichi2 annoyed3 at right2
                voice audio.yoichi_v_annoyed2
                yi "If you think I give everyone nicknames just to make insults, then you got it all wrong."

                show keitaro_swim at p6_1
                show keitaro talking2 at p6_1
                show yoichi2_swim at p6_2
                show yoichi2 normal1 at p6_2
                with move

                show felix_swim at p6_5
                show felix normal1 at p6_5
                show hunter_swim at p6_6
                show hunter normal1 at p6_6
                with dissolve

                voice audio.keitaro_v_conjunction1b
                k "Speaking of Felix, look over there! He and Hunter must have paired up for the activity."

                voice audio.keitaro_v_thinking1
                k "Although… they do look a bit worried… Maybe they’re having a hard time finishing the activity?"

                show yoichi2 confused3 at p6_2
                voice audio.yoichi_v_confused1
                yi "Aren’t they doing some lame arts and crafts project? How the hell would they have a hard time finishing that?"

                show keitaro angry1 at p6_1
                voice audio.keitaro_v_yoichi6
                k "Yoichi, don’t be mean! Let’s go see if we can help them!"

                show keitaro_swim at p4_1
                show keitaro talking1 at p4_1
                show yoichi2_swim at p4_2
                show yoichi2 normal1 at p4_2
                show felix_swim at p4_3
                show felix normal1 at p4_3
                show hunter_swim at p4_4
                show hunter normal1 at p4_4
                with move

                voice audio.keitaro_v_greeting2
                k "Hey, guys~ Is everything alright here?"

                show felix talking3 at p4_3
                voice audio.felix_v_greeting1a
                f "Oh, hey, Keitaro, Yoichi. Yes, we’re good – why do you ask?"

                hide keitaro_swim
                hide keitaro talking1
                show keitaro2_swim at p4_1
                show keitaro2 thinking1 at p4_1
                voice audio.keitaro_v_well2
                k "W-Well, it seemed like you two were just going in circles here…?"

                show hunter talking1 at p4_4
                voice audio.hunter_v_surprised1
                hu "Oh, we were just looking for seashells~ It’s part of our activity."

                hide yoichi2_swim
                hide yoichi2 normal1
                show yoichi_swim at p4_2
                show yoichi talking5 at p4_2
                voice audio.yoichi_v_what3
                yi "What?! Seashells? That sounds like—"

                show felix confident2 at p4_3
                voice audio.felix_v_thinking1b
                f "-A boring and lame way to earn a badge."

                show yoichi panic2 at p4_2
                yi "...!"

                show yoichi panic1 at p4_2
                voice audio.yoichi_v_unsure1
                yi "Are you some kind of—"

                voice audio.felix_v_laugh1a
                f "-Psychic?"

                show yoichi shy3 at p4_2
                voice audio.yoichi_v_hey1
                yi "Pst, Keitaro… Snowball is freaking me out a bit…"

                hide keitaro2 thinking1
                hide keitaro2_swim
                show keitaro_swim at p4_1
                show keitaro laugh2 at p4_1
                voice audio.keitaro_v_laugh1
                k "Hahaha! I guess Felix has figured you out, Yoichi~"

                show felix talking4 at p4_3
                voice audio.felix_v_conjunction2c
                f "Well, Yoichi is quite predictable."

                show felix talking1 at p4_3
                voice audio.felix_v_laugh1a
                f "Ever since he gave me his advice, I started paying more attention to him and his habits."

                show hunter surprised1 at p4_4
                voice audio.hunter_v_really1
                hu "Y-Yoichi gave someone advice? That’s a surprise…"

                show felix talking4 at p4_3
                voice audio.felix_v_conjunction2b
                f "I have to admit that he sounds pretty harsh most of the time, and I can see how people can mistake him for a bully…"
                f "But the truth is, he’s only being honest. He cares enough to tell me the things I need to hear…"

                hide yoichi_swim
                hide yoichi shy3
                show yoichi2_swim at p4_2
                show yoichi2 annoyed3 at p4_2
                voice audio.yoichi_v_annoyed2
                yi "Tch. You’ve got it all wrong, Snowball! I only said that stuff because you were being so-"

                show felix confident2 at p4_3
                voice audio.felix_v_thinking2b
                f "-Annoying, I know…"

                show yoichi2 worry1 at p4_2
                voice audio.yoichi_v_surprised2
                yi "Khh!"

                show hunter talking2 at p4_4
                voice audio.hunter_v_conjunction1b1
                hu "Anyway, what are you guys doing out here? "

                show keitaro talking2 at p4_1
                voice audio.keitaro_v_well1
                k "Ah, we finished our badge activity a little while ago! We were just taking a walk to kill some time~"

                show hunter amazed1 at p4_4
                voice audio.hunter_v_amazed1
                hu "Oh, wow. You guys already earned your badges! I expected nothing less from Yoichi! "

                show yoichi2 confused3 at p4_2
                voice audio.yoichi_v_thinking3
                yi "What are you two up to, anyway? Gonna make a seashell bra like mermaids?"

                show felix talking6 at p4_3
                voice audio.felix_v_denial2a
                f "No, Yoichi. Hunter suggested we make some art out of seashells we find lying around. "

                show keitaro talking2 at p4_1
                voice audio.keitaro_v_oh3
                k "Oh! That sounds neat! Do you guys need help looking for more?"

                hide yoichi2_swim
                hide yoichi2 confused3
                show yoichi_swim at p4_2
                show yoichi surprised1 at p4_2
                voice audio.yoichi_v_question1c2
                yi "W-What?! Are we seriously going to do arts and crafts?! I didn’t sign up for that!"

                show felix talking3 at p4_3
                voice audio.felix_v_compassion4c
                f "It’s really alright, Keitaro! We’re almost done collecting shells! Besides, we don’t want to interrupt your time with Yoichi."

                show keitaro talking1 at p4_1
                voice audio.keitaro_v_laugh4
                k "We’re not that busy, Felix. We were only planning to walk around, anyway. Yoichi might enjoy more if we actually worked on something!"

                show felix talking3 at p4_3
                voice audio.felix_v_conjunction2c
                f "If it’s alright with Yoichi, then we won’t mind either."

                hide yoichi_swim
                hide yoichi surprised1
                show yoichi2_swim at p4_2
                show yoichi2 angry3 at p4_2
                voice audio.yoichi_v_whatever3
                yi "Whatever. Let’s just get this over with. Tell us what you need."

                show hunter talking2 at p4_4
                voice audio.hunter_v_thinking3
                hu "We’re trying to look for a bigger shell… Something big and formed would make a great centerpiece for the design we planned…."

                hide yoichi2_swim
                hide yoichi2 angry3
                with dissolve

                show hunter talking2 at p4_4
                voice audio.hunter_v_agree3c3
                hu "When you find one, show it to me and Felix and we’ll-"

                show yoichi_swim at p4_2
                show yoichi confused1 at p4_2
                with dissolve

                voice audio.yoichi_v_thinking1
                yi "Something like this?"

                show hunter surprised1 at p4_4
                voice audio.hunter_v_surprised1
                hu "T-That was fast, Yoichi! "

                hide keitaro_swim
                hide keitaro talking2
                show keitaro2_swim at p4_1
                show keitaro2 awkward1 at p4_1
                voice audio.keitaro_v_yoichi5
                k "But that just looks like a rock…"

                hide yoichi_swim
                hide yoichi confused1
                show yoichi2_swim at p4_2
                show yoichi2 confused3 at p4_2
                voice audio.yoichi_v_confused1
                yi "Twinkerbell said big and formed. Can’t you see this one has muscles?"

                show felix talking1 at p4_3
                voice audio.felix_v_yoichi1
                f "That one’s an oyster, Yoichi! You can eat it, but we’ll probably just use the shell. "

                hide yoichi2_swim
                hide yoichi2 confused3
                show yoichi_swim at p4_2
                show yoichi confused2 at p4_2
                voice audio.yoichi_v_apology2
                yi "How do you open it, though? This thing is sealed tight!"

                voice audio.felix_v_oh1
                f "Oh, back home we eat oysters all the time! You need a knife and a glove to get them open easier."
                f "And oysters aren’t just for eating either! They can be very valuable since they can carry pearls inside! "

                show felix talking6 at p4_3
                voice audio.felix_v_conjunction2a
                f "It’s unlikely that this one will have a pearl, though… Most of the time, oysters are bred in a specific environment to farm pearls."

                show felix confident2 at p4_3
                voice audio.felix_v_thinking1b
                f "The odds of finding one in the wild are usually 1 in 10,000!"

                hide yoichi_swim
                hide yoichi confused2
                show yoichi2_swim at p4_2
                show yoichi2 annoyed1 at p4_2
                voice audio.yoichi_v_hah1
                yi "Thanks for the trivia, said no one. "

                show hunter talking1 at p4_4
                voice audio.hunter_v_conjunction2b
                hu "Anyway, I think we’ve collected enough seashells for today. Felix and I still have some crafting left to do before the sun sets. "

                hide keitaro2_swim
                hide keitaro2 awkward1
                show keitaro_swim at p4_1
                show keitaro talking1 at p4_1
                voice audio.keitaro_v_laugh4
                k "I’m really curious about the oyster too, though! Let’s go find someone who can open it for us!"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                $ renpy.pause (1.0, hard=True)

                scene bg_beach_day with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show keitaro_swim at p5_1
                show keitaro normal1 at p5_1
                show yoichi2_swim at p5_2
                show yoichi2 normal1 at p5_2
                show hunter_swim at p5_3
                show hunter normal1 at p5_3
                show felix_swim at p5_4
                show felix normal1 at p5_4
                show yuri_swim at p5_5
                show yuri talking1 at p5_5
                voice audio.yuri_v_agree3e1
                yu "There you boys are~ Welcome back! Did you finish scavenging for your shell collection?"

                show hunter talking2 at p5_3
                voice audio.hunter_v_agree1c
                hu "Yes, Ms. Yuri! "

                show yuri surprised1 at p5_5
                voice audio.yuri_v_surprised1b
                yu "Oh! And I see Mr. Nagame and Mr. Yukimura decided to tag along too~!"

                show felix talking2 at p5_4
                voice audio.felix_v_yuri4
                f "Yoichi found us an oyster, and we were hoping you could help us open it! "

                show yuri surprised1 at p5_5
                voice audio.yuri_v_surprised1b
                yu "An oyster, huh? Who knew boys like you had a taste for something like this~?"

                show keitaro talking2 at p5_1
                voice audio.keitaro_v_conjunction2b
                k "A-Actually, Ms. Yuri… none of us, except for Felix, has tried eating an oyster before, so we’re really curious."

                show yuri grin1 at p5_5
                voice audio.yuri_v_confident4b
                yu "I see~ Here, let me open that for you boys~"

                show yuri_swim at p5_4
                show yuri laugh2 at p5_4
                with move

                show yuri_swim at p5_5
                show yuri laugh2 at p5_5
                with move

                voice audio.yuri_v_giggle1
                yu "Hihi~ Did you boys know oysters are natural aphrodisiacs, especially for men?"

                show yoichi2 annoyed1 at p5_2
                voice audio.yoichi_v_confused1
                yi "Afro-what now?"

                hide hunter_swim
                hide hunter talking2
                show hunter2_swim at p5_3
                show hunter2 talking2 at p5_3
                voice audio.hunter_v_boastful2
                hu "She meant that eating oysters help boost male libido…"

                hide yoichi2_swim
                hide yoichi2 annoyed1
                show yoichi_swim at p5_2
                show yoichi angry3 at p5_2
                voice audio.yoichi_v_annoyed2
                yi "Would y'all stop using these big words?! Can’t I get a casual conversation around you weirdoes?!"

                hide hunter2_swim
                hide hunter2 talking2
                show hunter_swim at p5_3
                show hunter sigh1 at p5_3
                voice audio.hunter_v_sigh3
                hu "*sigh* Would it help if I said it increases sexual performance…?"

                show yuri talking1 at p5_5
                voice audio.yuri_v_agree1a
                yu "You’re right, Mr. Springfield~! Is that why you boys are so eager to have a taste~?"

                show keitaro panic2 at p5_1
                voice audio.keitaro_v_denial4
                k "N-No, Ms. Yuri. We’re just curious to see if it has a pearl inside…"

                show felix talking6 at p5_4
                voice audio.felix_v_conjunction2a
                f "Like I said before guys, don’t expect anything. This is just a wild-"

                show yuri surprised2 at p5_5
                voice audio.yuri_v_surprised2b
                yu "WOW! LOOK AT THAT! " with vpunch

                show yuri surprised1 at p5_5
                voice audio.yuri_v_ohdear2
                yu "This is unbelievable! There are three pearls in this one! "

                show felix surprised2 at p5_4
                voice audio.felix_v_surprised3b
                f "W-Wahh!? R-Really?! T-That’s—"

                show yoichi confident3 at p5_2
                voice audio.yoichi_v_hah2
                yi "Hah! And you said we’d never find any pearls!"

                show felix surprised1 at p5_4
                voice audio.felix_v_amazed2c
                f "T-This is an exceptionally rare find, Yoichi!"

                show hunter talking1 at p5_3
                voice audio.hunter_v_scared4
                hu "W-What do we do with them, Ms. Yuri?"

                show yuri talking3 at p5_5
                voice audio.yuri_v_conjunction5a
                yu "Well, you boys said Yoichi was the one who found this oyster, right? Why don’t we let him keep these pearls?"

                hide yoichi_swim
                hide yoichi confident3
                show yoichi2_swim at p5_2
                show yoichi2 annoyed3 at p5_2
                voice audio.yoichi_v_whatever2
                yi "Nah, I’m good – I don’t need any of those little white stones."

                show felix talking2 at p5_4
                voice audio.felix_v_surprised3a
                f "W-What?! Do you realize how much these ‘little’ stones are worth, Yoichi?!"
                f "J-Just estimating from their size, shape and fineness, I’d guess each pearl is worth at least a thousand bucks!"

                show hunter amazed1 at p5_3
                voice audio.hunter_v_yoichi5
                hu "Y-Yoichi! That’s a lot of money…!"

                show yoichi2 playful1 at p5_2
                voice audio.yoichi_v_agree1
                yi "Not interested. You guys can just keep it for the camp or whatever."

                show felix annoyed5 at p5_4
                voice audio.felix_v_yoichi5
                f "Y-Yoichi… Seriously? "

                show keitaro laugh2 at p5_1
                voice audio.keitaro_v_laugh1
                k "Haha, don’t be too surprised, Felix. It IS Yoichi, after all."

                hide yoichi2_swim
                hide yoichi2 playful1
                show yoichi_swim at p5_2
                show yoichi playful3 at p5_2
                voice audio.yoichi_v_hah2
                yi "HAH! And after you said I was predictable, Snowball."

                show felix awkward3 at p5_4
                voice audio.felix_v_laugh1a
                f "I-I guess I still have more to learn about you, after all…"

                show hunter talking2 at p5_3
                voice audio.hunter_v_surprised1
                hu "This is perfect for our activity though, Felix! We can craft an accessory with these pearls and display them in the camp gallery!"

                hide yoichi_swim
                hide yoichi playful3
                show yoichi2_swim at p5_2
                show yoichi2 talking3 at p5_2
                voice audio.yoichi_v_conjunction1d
                yi "Well, I don’t wanna stick around for the actual artsy part of this, so Keitaro and I are out of here!"

                voice audio.yoichi_v_goodbye2
                yi "Catch ya later!"

                show keitaro talking2 at p5_1
                voice audio.keitaro_v_wait3
                k "W-Wait, Yoichi- "

                hide keitaro_swim
                hide keitaro talking2
                hide yoichi2_swim
                hide yoichi2 talking3
                with dissolve

                show hunter_swim at left
                show hunter normal1 at left
                show felix_swim at center
                show felix talking5 at center
                show yuri_swim at right
                show yuri smile1 at right
                with move

                voice audio.felix_v_thinking1b
                f "I’ve never seen anyone refuse something so valuable…"

                show hunter talking1 at left
                voice audio.hunter_v_conjunction4b2
                hu "Well, Yoichi is just a simple person. I don't believe he’s the kind of person who cares much about material things."

                show yuri talking3 at right
                voice audio.yuri_v_insult3
                yu "I wouldn’t say that completely~ You two don’t seem to have noticed that Mr. Yukimura took the oyster shell and the edible part along with it~!"

                hide yuri_swim
                hide yuri talking3
                show yuri2_swim at right
                show yuri2 fangirl8 at right
                voice audio.yuri_v_kyaa1
                yu "Sounds like someone’s gonna end up with a 'pearl necklace' later~ if you boys know what I mean~"

                show felix confused2 at center
                voice audio.felix_v_confused1
                f "But aren’t the pearls here with us?"

                hide hunter_swim
                hide hunter talking1
                show hunter2_swim_blush2 at left
                show hunter2 sigh2 at left
                voice audio.hunter_v_felix1
                hu "F-Felix… I'm not sure you want to know what Ms. Yuri meant…"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black
                $ renpy.pause (1.0, hard=True)
                $ time_transition_day_to_sunset()
                scene cg black with fade
                $ renpy.pause (1.0, hard=True)

                scene bg_beach_sunset_tent with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show yoichi_sleep at left2
                show yoichi annoyed1 at left2
                show keitaro2_sleep at right2
                show keitaro2 normal1 at right2
                voice audio.yoichi_v_cringe1c1
                yi "Blech. This oyster tastes freaking weird. How is this supposed to make me feel any manlier?"

                show keitaro2 compassion3 at right2
                voice audio.keitaro_v_sad2
                k "Aww, Yoichi… You must be really hungry from all the activities today."

                show yoichi_sleep at p5_3
                show yoichi annoyed1 at p5_3
                show keitaro2_sleep at p5_5
                show keitaro2 normal1 at p5_5
                with move

                show natsumi_sleep at p5_1
                show natsumi normal1 at p5_1
                show hunter2_sleep at p5_2
                show hunter2 tired1 at p5_2
                show hiro2_sleep at p5_4
                show hiro2 tired3 at p5_4
                with dissolve

                voice audio.hiro_v_relief5
                hi "Whew! I’m beat! Today was so jam-packed… "

                hide keitaro2_sleep
                hide keitaro2 normal1
                show keitaro_sleep at p5_5
                show keitaro talking2 at p5_5
                voice audio.keitaro_v_oh3
                k "Oh! Welcome back, guys! How did your activities go?"

                show natsumi talking2 at p5_1
                voice audio.natsumi_v_unsure2
                n "I guess mine went well. I was able to earn a new badge to add to my collection!"

                show keitaro talking2 at p5_5
                voice audio.keitaro_v_thinking3
                k "Hmm… Maybe having dinner will make us feel a little better. I’m feeling kinda hungry..."

                show hiro2 angry3 at p5_4
                voice audio.hiro_v_ugh2
                hi "Ugh… Can we not talk about food for now, Keitaro?"

                show natsumi talking2 at p5_1
                voice audio.natsumi_v_surprised1
                n "That’s a surprise. I thought you were always hungry, Hiro!"

                show hiro2 talking3 at p5_4
                voice audio.hiro_v_conjunction2c
                hi "Well… not this time… My tummy hurts from all the different food I cooked with Bro-Aiden for the activity today…"

                show keitaro talking1 at p5_5
                voice audio.keitaro_v_hiro10
                k "At least you were able to get your badge, Hiro!"

                show hiro2 talking1 at p5_4
                voice audio.hiro_v_hmph2
                hi "I still can’t believe that you and Wolfboy got a badge way before me, though!"

                hide yoichi_sleep
                hide yoichi annoyed1
                show yoichi2_sleep at p5_3
                show yoichi2 confident3 at p5_3
                voice audio.yoichi_v_hah2
                yi "That just proves how much better I am than you, Torch-head!"

                show natsumi talking1 at p5_1
                voice audio.natsumi_v_celebrate1
                n "What matters is that we all successfully earned our own well-deserved badges!"

                show natsumi talking2 at p5_1
                voice audio.natsumi_v_conjunction4
                n "But to be honest, I’m quite surprised that Yoichi participated in an activity! I was so sure that he would run away like usual!"
            "I'm hungry!":
                $ working = True
                $ sidequest_hiro = True

                hide keitaro_swim
                hide keitaro compassion1
                hide keitaro_camera1
                show keitaro2_swim at left2
                show keitaro2 thinking1 at left2
                show keitaro_camera2 at left2
                voice audio.keitaro_v_well1
                k "W-Well, I am kind of hungry… "

                show keitaro2 talking2 at left2
                voice audio.keitaro_v_rush1
                k "Why don’t we go and get some lunch?"

                hide yoichi2_swim
                hide yoichi2 confused1
                show yoichi_swim at right2
                show yoichi talking2 at right2
                voice audio.yoichi_v_agree8c2
                yi "Now you’re talking! I’m starving!"

                show yoichi playful3 at right2
                voice audio.yoichi_v_hah2
                yi "Especially after unloading a lot from our ‘photo shoot’ earlier. I could really use some meat…"
                yi "Though I’m surprised you’re still hungry after having some of my sausage. "

                show keitaro2 angry1 at left2
                voice audio.keitaro_v_yoichi6
                k "Y-Yoichi! Shhh! What if someone hears you?!"

                show yoichi laugh2 at right2
                voice audio.yoichi_v_happy1
                yi "HAHAHA! Fine, fine. Let’s go see what Buttcheeks is cooking for lunch today."

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                $ renpy.pause (1.0, hard=True)

                scene bg_beach_day_tent with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show keitaro_swim at left
                show keitaro talking1 at left
                show yoichi2_swim at center
                show yoichi2 normal1 at center
                show hiro_swim at right
                show hiro normal1 at right
                voice audio.keitaro_v_oh3
                k "Oh! It’s Hiro!"

                show hiro talking1 at right
                voice audio.hiro_v_greeting1
                hi "Hey there, Keitaro! "

                show hiro angry3 at right

                hi "Ugh… Wolfboy’s with you again? I sure hope he didn’t screw up your activity today."

                show keitaro talking1 at left
                voice audio.keitaro_v_conjunction2b
                k "Actually, we both already got our badges! Working together made things a lot easier!"

                show keitaro smile1 at left

                k "I earned my photography badge while Yoichi here earned a muscle badge!"

                show yoichi2 playful3 at center
                voice audio.yoichi_v_hah2
                yi "Hah! In your face, Torch-head!"

                hide hiro_swim
                hide hiro normal1
                show hiro2_swim at right
                show hiro2 annoyed3 at right
                voice audio.hiro_v_hmph2
                hi "Hmph, I bet you only earned it thanks to Keitaro’s help! There’s no way a meathead like you figured out how to earn a badge on your own!"

                hide yoichi2_swim
                hide yoichi2 playful3
                show yoichi_swim at center
                show yoichi angry4 at center
                voice audio.yoichi_v_grr3
                yi "Why, you-"

                show keitaro talking2 at left
                voice audio.keitaro_v_conjunction1c
                k "ANYWAY! What about you, Hiro? Did you earn your badge?"

                hide hiro2_swim
                hide hiro2 annoyed3
                show hiro_swim at right
                show hiro talking1 at right
                voice audio.hiro_v_agree2b
                hi "Yup, I sure did!"

                show hiro excited1 at right
                voice audio.hiro_v_laugh2
                hi "TADA! It’s the cooking badge!"

                show keitaro laugh2 at left
                voice audio.keitaro_v_laugh3
                k "Haha! I bet earning that was a breeze for you, Hiro! You’re a great cook, after all!"

                show hiro talking1 at right
                voice audio.hiro_v_laugh1
                hi "Hehe, yep! I got it for helping Bro-Aiden prepare our lunch today~"

                show yoichi talking1 at center
                voice audio.yoichi_v_confused1
                yi "Did you just say lunch? Gimme some food then! I’m freaking starving!"

                show hiro angry1 at right
                voice audio.hiro_v_disagree1
                hi "No way! It’s not lunchtime yet, you wild dog! Bro-Aiden’s not ready to serve the food!"

                show keitaro_swim at p4_2
                show keitaro normal1 at p4_2
                show yoichi_swim at p4_3
                show yoichi angry1 at p4_3
                show hiro_swim at p4_4
                show hiro angry1 at p4_4
                with move

                show aiden_swim at p4_1
                show aiden talking1 at p4_1
                with dissolve

                voice audio.aiden_v_atyourservice2
                a "Did somebody say my name~?"

                show keitaro amazed1 at p4_2
                voice audio.keitaro_v_amazed1
                k "Wow! Are those hotdogs you’re carrying, sir?"

                show aiden confident4 at p4_1
                voice audio.aiden_v_agree1a
                a "Hehe, yep! Fresh off the grill and ready for eating~ I just need to-"

                show yoichi_swim at p4_1
                show yoichi talking4 at p4_1
                with move

                show yoichi_swim at p4_3
                show yoichi talking4 at p4_3
                with move

                voice audio.yoichi_v_aiden3
                yi "GIMME SOME!"

                show hiro angry1 at p4_4
                voice audio.hiro_v_hey2
                hi "H-Hey! Don’t just snatch stuff, you animal! I already told you, it’s not lunchtime yet!"

                show yoichi pout1 at p4_3

                yi "Mmffghhhggffhh!"

                show hiro sigh3 at p4_4
                voice audio.hiro_v_sigh1
                hi "And all the hotdogs are gone…"

                show hiro angry1 at p4_4
                voice audio.hiro_v_angry3
                hi "What the hell is wrong with you, Wolfboy?! "

                show aiden laugh2 at p4_1
                voice audio.aiden_v_laugh2
                a "Haha, it’s alright, Hiro! They’re for eating anyway~ "

                show aiden talking4 at p4_1
                voice audio.aiden_v_conjunction2a
                a "Besides, for Yoichi to scarf it down so fast… he must be starving!"

                show keitaro laugh2 at p4_2
                voice audio.keitaro_v_laugh4
                k "Hehe, yeah~ He might even be able to eat more than you, Hiro!"

                hide hiro_swim
                hide hiro angry1
                show hiro2_swim at p4_4
                show hiro2 playful1 at p4_4
                voice audio.hiro_v_nah2
                hi "Psh, I doubt it! There’s no way that dummy could eat nearly as much as me!"

                show yoichi annoyed1 at p4_3
                voice audio.yoichi_v_confused1
                yi "Is that a challenge, Torch-head? I’ll kick your ass in anything, even eating!"

                hide hiro2_swim
                hide hiro2 playful1
                show hiro_swim at p4_4
                show hiro playful2 at p4_4
                voice audio.hiro_v_sarcastic1
                hi "You think you even stand a chance? There’s no way you could beat a stomach like mine!"

                show keitaro worry1 at p4_2
                voice audio.keitaro_v_thinking1
                k "G-Guys, it was just a joke-"

                hide aiden_swim
                hide aiden talking4
                show aiden2_swim at p4_1
                show aiden2 excited1 at p4_1
                voice audio.aiden_v_impressed3a
                a "Oho~ It sounds like we have a little contest brewing here! "

                show aiden2 talking1 at p4_1
                voice audio.aiden_v_idea2
                a "Would you guys like to settle who the bigger eater is? "

                show keitaro talking2 at p4_2
                voice audio.keitaro_v_aiden5
                k "S-Sir Aiden! Are you sure that’s a good-"

                show hiro angry1 at p4_4
                voice audio.hiro_v_rush3
                hi "Bring it on! I’ll kick Wolfboy’s butt at this anytime!"

                show aiden2 laugh1 at p4_1
                voice audio.aiden_v_laugh1
                a "Haha! What do you say, Yoichi?"

                hide yoichi_swim
                hide yoichi annoyed1
                show yoichi2_swim at p4_3
                show yoichi2 annoyed1 at p4_3
                voice audio.yoichi_v_annoyed2
                yi "There’s no point in competing if there’s no prize and when I’m sure I’m gonna win."

                show aiden2 talking2 at p4_1
                voice audio.aiden_v_conjunction2b
                a "Well then, let’s make a bet! How about…"

                show aiden2 talking1 at p4_1
                voice audio.aiden_v_idea1
                a "Oh! I know~ Winner gets to have Keitaro all to himself for the rest of the day!"

                show keitaro surprised1 at p4_2
                voice audio.keitaro_v_surprised9
                k "Ehhh?!"

                show hiro excited1 at p4_4
                voice audio.hiro_v_celebrate1
                hi "Alright! It’s only fair that I get to spend time with my best friend here anyway! You’ve been hogging him all morning, Wolfboy!"

                show keitaro talking2 at p4_2
                voice audio.keitaro_v_surprised6
                k "W-Wait, don’t I get a say in this?"

                show yoichi2 angry3 at p4_3
                voice audio.yoichi_v_apology5
                yi "Hmph! Forget about it, Keitaro – this is lame anyway. We don’t have to go along with his stupid bet."

                show hiro playful3 at p4_4
                voice audio.hiro_v_boastful3a
                hi "What’s wrong, Wolfboy? Afraid you’re gonna lose? "

                hide keitaro_swim
                hide keitaro talking2
                show keitaro2_swim at p4_2
                show keitaro2 worry3 at p4_2
                voice audio.keitaro_v_worry2a
                k "Oh, no…"

                hide yoichi2_swim
                hide yoichi2 angry3
                show yoichi_swim at p4_3
                show yoichi surprised1 at p4_3
                voice audio.yoichi_v_what3
                yi "THAT’S IT! You’re on, Torch-head!"

                show yoichi angry4 at p4_3
                voice audio.yoichi_v_grr3
                yi "I’ll kick your ass so hard! Then I’m gonna make sure you don’t get to see Keitaro for the rest of the day!"

                hide aiden2_swim
                hide aiden2 talking1
                show aiden_swim at p4_1
                show aiden talking2 at p4_1
                voice audio.aiden_v_agree3g
                a "It’s settled then! Let the game begin!"

                show keitaro2 sigh2 at p4_2
                voice audio.keitaro_v_sigh4
                k "*sigh* This is not gonna end well…"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                $ renpy.pause (1.0, hard=True)

                scene bg_beach_day_tent with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show keitaro2_swim at p4_2
                show keitaro2 sigh1 at p4_2
                show aiden_swim at p4_3
                show aiden talking1 at p4_3
                voice audio.aiden_v_celebrate2
                a "*ahem* Ladies and gentlemen, we have here our first annual hotdog eating contest! Hosted by yours truly, Aiden Flynn~"

                voice audio.aiden_v_scheming2
                a "It looks like our competition today is gonna be a close match – we have two big eaters here, and both are determined to take home the prize!"

                show keitaro2 thinking1 at p4_2
                voice audio.keitaro_v_thinking1
                k "Umm… Sir? Is this introduction really necessary? "

                show aiden talking2 at p4_3
                voice audio.aiden_v_conjunction1b
                a "Let me introduce our first challenger – the Wild Wolf, Yoichi! This man can take as big a sausage as he serves, so you know he’s got a lot of fight in him!"

                hide keitaro2_swim
                hide keitaro2 thinking1
                show keitaro_swim at p4_2
                show keitaro surprised1 at p4_2
                voice audio.keitaro_v_question5
                k "W-What?!"

                show yoichi_swim at p4_1
                show yoichi confident1 at p4_1
                with dissolve

                hide aiden_swim
                hide aiden talking2
                show aiden2_swim at p4_3
                show aiden2 surprised1 at p4_3
                voice audio.aiden_v_surprised2b
                a "And in this corner, we have the Fiery Raccoon, Hiro! He may be small, but he can stick more wieners in his mouth than you’d ever imagine!"

                show keitaro talking2 at p4_2
                voice audio.keitaro_v_aiden2
                k "S-Sir Aiden… I don’t think any of this is appropriate…"

                show hiro_swim at p4_4
                show hiro angry1 at p4_4
                with dissolve

                show aiden2 talking1 at p4_3
                voice audio.aiden_v_worry1b
                a "What? I’m just talking about hotdogs~"

                show yoichi angry1 at p4_1
                voice audio.yoichi_v_aiden7
                yi "Hey, Buttcheeks! Hurry it up. I can’t wait to kick Torch-head’s ass!"

                voice audio.hiro_v_disagree1
                hi "No way! I’m the one doing the butt-kicking today!"

                hide aiden2_swim
                hide aiden2 talking1
                show aiden_swim at p4_3
                show aiden laugh1 at p4_3

                a "Alright! On the plates in front of you are 15 hotdogs – the first one to finish all of them will win the grand prize! "

                voice audio.aiden_v_onyourmark1
                a "On your marks…"

                voice audio.aiden_v_getset1b
                a "Get set…"

                voice audio.aiden_v_go1a
                a "Go!"

                show yoichi pout1 at p4_1
                show hiro craving1 at p4_4

                yi "Mmmfhhfgh!"

                show aiden surprised1 at p4_3
                voice audio.aiden_v_amazed2
                a "Wow, Keitaro. Would you look at those two eat! They both sure know their way around a wiener!"

                hide keitaro_swim
                hide keitaro talking1
                show keitaro2_swim at p4_2
                show keitaro2 sigh2 at p4_2
                voice audio.keitaro_v_sigh3
                k "I-It's pretty obvious what you're trying to say at this point, sir..."

                show aiden surprised2 at p4_3
                voice audio.aiden_v_impressed2
                a "That’s four hotdogs down each and- DAMN! It looks like Hiro swallowed that one whole! I guess there’s not much for a gag reflex there, huh, Keitaro?"

                hide keitaro2_swim
                hide keitaro2 sigh2
                show keitaro_swim at p4_2
                show keitaro panic2 at p4_2
                voice audio.keitaro_v_surprised6
                k "H-How would I know that?!"

                hide aiden_swim
                hide aiden surprised2
                show aiden2_swim at p4_3
                show aiden2 surprised2 at p4_3
                voice audio.aiden_v_woah1
                a "Whoa! It looks like Yoichi’s fifth hotdog missed and slapped him in the face! Gotta work on your aim, buddy!"

                hide keitaro_swim
                hide keitaro panic2
                show keitaro2_swim at p4_2
                show keitaro2 sigh1 at p4_2
                voice audio.keitaro_v_sigh4
                k "*sigh* I’m really glad Ms. Yuri isn’t around, now that I think about it…"

                hide aiden2_swim
                hide aiden2 surprised2
                show aiden_swim at p4_3
                show aiden surprised1 at p4_3
                voice audio.aiden_v_satisfied2
                a "That’s seven hotdogs each already! I’m amazed at how much these boys can fit in their mouths! What about you, Keitaro?"

                show keitaro2 sigh2 at p4_2
                voice audio.keitaro_v_sigh3
                k "You’re enjoying this too much, sir…"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                $ renpy.pause (1.0, hard=True)

                scene bg_beach_day_tent with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show yoichi_swim at p4_1
                show yoichi pain1 at p4_1
                show keitaro2_swim at p4_2
                show keitaro2 worry1 at p4_2
                show aiden_swim at p4_3
                show aiden talking2 at p4_3
                show hiro_swim at p4_4
                show hiro pain1 at p4_4
                voice audio.aiden_v_agree3m
                a "...And, time! That’s the last hotdog!"

                show hiro angry3 at p4_4
                voice audio.hiro_v_sigh2
                hi "Ughhh…. W-Who won?"

                show yoichi talking1 at p4_1
                voice audio.yoichi_v_hey1
                yi "Y-You know who won… C’mon, Keitaro. Tell me I kicked his ass!"

                hide aiden_swim
                hide aiden talking2
                show aiden2_swim at p4_3
                show aiden2 talking1 at p4_3
                voice audio.aiden_v_keitaro1
                a "What’s the verdict, Keitaro?"

                show keitaro2 talking1 at p4_2
                voice audio.keitaro_v_well2
                k "W-Well, it looks like they both finished their 15th hotdog at the exact same time, sir…"

                show aiden2 laugh2 at p4_3
                voice audio.aiden_v_scheming2
                a "Would you look at that! What a twist ending – it’s a draw!"

                show hiro surprised1 at p4_4
                voice audio.hiro_v_panic3
                hi "A draw?! No way! That can’t be!"

                show yoichi angry1 at p4_1
                voice audio.yoichi_v_aiden3
                yi "Gimme another hotdog, Buttcheeks! I’ll shove it down and win this for sure!"

                show aiden2 laugh1 at p4_3
                voice audio.aiden_v_laugh1
                a "Haha, no way, bros! You two already look sick. Another hotdog, and you’ll both pop!"

                hide hiro_swim
                hide hiro surprised1
                show hiro2_swim at p4_4
                show hiro2 pain2 at p4_4
                voice audio.hiro_v_ugh2
                hi "Ugh… You might be right about that, bro… I don’t feel so good…"

                show aiden2 talking2 at p4_3
                voice audio.aiden_v_conjunction1a
                a "Anyway, it looks like you’re off the hook, Keitaro~ Neither of them won, so you’re free!"

                hide keitaro2_swim
                hide keitaro2 talking1
                show keitaro_swim at p4_2
                show keitaro awkward1 at p4_2
                voice audio.keitaro_v_laugh4
                k "Ehehe… I guess so…"
                k "But I bet these two’s tummies are turning from all that food… "

                hide yoichi_swim
                hide yoichi angry1
                show yoichi2_swim at p4_1
                show yoichi2 angry1 at p4_1
                voice audio.yoichi_v_denial1
                yi "N-No, I’m fine! I could eat… mor-"

                show yoichi2 pain1 at p4_1
                voice audio.yoichi_v_vomit1b
                yi "*gags*"

                show keitaro angry2 at p4_2
                voice audio.keitaro_v_hmph1
                k "That’s it; I’m taking you and Hiro back to the tent and calling it a day."

                show hiro2 pain1 at p4_4
                voice audio.hiro_v_ugh2
                hi "Ugh… Sounds good to me… We’ll settle this some other time, I guess…"

                hide aiden2_swim
                hide aiden2 talking2
                show aiden_swim at p4_3
                show aiden laugh1 at p4_3
                voice audio.aiden_v_laugh2
                a "Haha, take your time, you three~ I’m off to serve the rest of these to the other campers!"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black
                $ renpy.pause (1.0, hard=True)
                $ time_transition_day_to_sunset()
                scene cg black with fade
                $ renpy.pause (1.0, hard=True)

                scene bg_beach_sunset_tent with fade
                $ location = location_beach
                show screen location
                show screen timeline
                show screen quick_menu
                play music coastal_groove loop
                play bgsound sfxloop_wavesday loop

                show yoichi2_sleep at left
                show yoichi2 pain1 at left
                show hiro2_sleep at center
                show hiro2 pain1 at center
                show keitaro2_sleep at right
                show keitaro2 talking2 at right
                voice audio.keitaro_v_thinking5a
                k "Are you two still holding up? We’re almost at our tent."

                show yoichi2_sleep at p5_3
                show yoichi2 tired1 at p5_3
                show hiro2_sleep at p5_4
                show hiro2 tired3 at p5_4
                show keitaro2_sleep at p5_5
                show keitaro2 talking2 at p5_5
                with move

                show natsumi_sleep at p5_1
                show natsumi talking4 at p5_1
                show hunter2_sleep at p5_2
                show hunter2 tired1 at p5_2
                with dissolve

                voice audio.natsumi_v_surprised1
                n "Oh, hey there, guys! Finished with your activities too?"

                hide keitaro2_sleep
                hide keitaro2 talking2
                show keitaro_sleep at p5_5
                show keitaro talking1 at p5_5
                voice audio.keitaro_v_greeting1
                k "Hello, Natsumi and Hunter! Yeah, we just finished earning our new badges!"

                voice audio.keitaro_v_conjunction2b
                k "We’re actually on our way back to the tent to get some rest before dinner too."

                show hiro2 angry3 at p5_4
                voice audio.hiro_v_ugh2
                hi "Ugh… Can we not talk about food for now, Keitaro?"

                hide hunter2_sleep
                hide hunter2 tired1
                show hunter_sleep at p5_2
                show hunter talking1 at p5_2
                voice audio.hunter_v_hiro4
                hu "That’s a surprise. It’s not like you to act this way about food, Hiro."

                show hiro2 talking3 at p5_4
                voice audio.hiro_v_conjunction2c
                hi "Well… my tummy hurts from the hotdog chowdown I had with Wolfboy earlier…"

                show natsumi surprised1 at p5_1
                voice audio.natsumi_v_surprised1
                n "Oh! An eating contest?! That sounds exciting! I bet you stole the win for that, huh, Hiro?"

                show yoichi2 annoyed2 at p5_3
                voice audio.yoichi_v_annoyed1
                yi "Psh. As if I’d let that happen. If Keitaro didn’t stop me from eating one more hotdog, I would’ve won."

                show keitaro talking2 at p5_5
                voice audio.keitaro_v_rush3a
                k "Come on, Yoichi. One more hotdog and I’m sure you’d have thrown up."

                show hunter talking2 at p5_2
                voice audio.hunter_v_conjunction4b1
                hu "Well, it’s nice to know that you guys had fun with the activity today, at least. Especially Yoichi."

                show natsumi talking1 at p5_1
                voice audio.natsumi_v_agree3a
                n "Yeah! I’m quite surprised that Yoichi participated in an activity in the first place! "

        hide natsumi talking1
        show natsumi laugh1 at p5_1
        voice audio.natsumi_v_laugh2
        n "I guess it’s all thanks to Keitaro here that Yoichi has been participating more often!"

        hide keitaro talking2
        hide keitaro_sleep
        show keitaro2_sleep at p5_5
        show keitaro2 thinking1 at p5_5
        voice audio.keitaro_v_aah3
        k "Ah…"

        hide yoichi2 annoyed2
        show yoichi2 annoyed1 at p5_3
        voice audio.yoichi_v_annoyed2
        yi "Can we please just go to our tent already before this gets all mushy and cheesy?"

        hide hunter2_sleep
        hide hunter2 tired1
        show hunter_sleep at p5_2
        show hunter confused3 at p5_2
        voice audio.hunter_v_confused3
        hu "Huh? Hold on, everyone… Is that Taiga coming out from our tent?"
        hu "What was he doing in there…?"

        hide yoichi2_sleep
        hide yoichi2 annoyed2
        show yoichi_sleep at p5_3
        show yoichi angry1 at p5_3
        voice audio.yoichi_v_hey2
        yi "Hey!"

        hide hunter_sleep
        hide natsumi_sleep
        hide hiro2_sleep
        hide keitaro2_sleep
        hide yoichisleep
        hide yoichi angry1
        hide hunter confused3
        hide hiro2 talking1
        hide keitaro2 thinking1
        hide natsumi talking2

        show natsumi_sleep at p6_1
        show natsumi confused1 at p6_1
        show hunter_sleep at p6_2
        show hunter confused3 at p6_2
        show yoichi_sleep at p6_3
        show yoichi angry1 at p6_3
        show hiro2_sleep at p6_4
        show hiro2 talking1 at p6_4
        show keitaro2_sleep at p6_5
        show keitaro2 thinking1 at p6_5
        with move

        show taiga2_sleep at p6_6
        show taiga2 shy1 at p6_6
        with dissolve

        voice audio.taiga2_v_guys1a
        t "Oh, uh… Hi, guys!"

        hide keitaro2_sleep
        hide keitaro2 thinking1
        show keitaro2_sleep at p6_5
        show keitaro2 confused1 at p6_5
        voice audio.keitaro_v_thinking5a
        k "What were you doing in our tent, Taiga? "

        hide hiro2 talking1
        hide hiro2_sleep
        show hiro_sleep at p6_4
        show hiro angry1 at p6_4
        voice audio.hiro_v_suspicious1
        hi "You must be up to something again!"

        show taiga2 confused1 at p6_6
        voice audio.taiga_v_panic1
        t "N-No! Of course not…! We’re all friends now, remember?"

        show taiga2 thinking5 at p6_6
        t "I-I was actually just looking for you guys… I figured you’d be in your tent still."

        hide hiro_sleep
        hide hiro angry7
        show hiro2_sleep at p6_4
        show hiro2 annoyed2 at p6_4
        voice audio.hiro_v_sarcastic1
        hi "Oh really?"
        hi "Well, we’re here! So what did you want to talk about?"

        show taiga2 thinking4 at p6_6
        voice audio.taiga_v_i2
        t "I… um…"

        voice audio.taiga_v_conjunction2a
        t "Actually, I wanted to talk to Keitaro alone if that’s alright…"

        show keitaro2 confused2 at p6_5
        voice audio.keitaro_v_oh7
        k "Oh… Me?"

        show natsumi_sleep at p7_1a
        show natsumi confused1 at p7_1a
        show hunter_sleep at p7_2a
        show hunter confused3 at p7_2a
        show yoichi_sleep at p7_3a
        show yoichi angry1 at p7_3a
        show hiro2_sleep at p7_4a
        show hiro2 annoyed2 at p7_4a
        show keitaro2_sleep at p7_6a
        show keitaro2 confused2 at p7_6a
        show taiga2_sleep at p7_7a
        show taiga2 thinking3 at p7_7a
        with move

        voice audio.taiga2_v_conjunction3c
        t "It’s just… I’ve been thinking a lot about what you said during the sportsfest…"
        t "About how we should just be friends, and start over…"

        show taiga2 sad3 at p7_7a
        voice audio.taiga_v_i2
        t "I think… you were right. We did get off on the wrong foot…"
        t "Do you think we could really start over?"

        hide keitaro2_sleep
        hide keitaro2 confused2
        show keitaro_sleep at p7_6a
        show keitaro surprised1 at p7_6a
        voice audio.keitaro_v_doubt1
        k "R-Really? Of course, that’s all I wanted from the start! I knew we could be friends!"

        show taiga2 laugh3 at p7_7a
        voice audio.taiga2_v_gratitude1a2
        t "T-Thanks, Keitaro. I’ll see you guys around then."

        hide keitaro_sleep
        hide keitaro surprised1
        show keitaro2_sleep at p7_6a
        show keitaro2 confused1 at p7_6a
        voice audio.keitaro_v_oh4
        k "Oh… Are you sure you don’t wanna talk some more?"

        show taiga2 compassion4 at p7_7a
        voice audio.taiga2_v_disagree1a
        t "N-No! It’s alright…"

        hide keitaro2_sleep
        hide keitaro2 confused1
        show keitaro_sleep at p7_6a
        show keitaro compassion2 at p7_6a
        voice audio.keitaro_v_goodbye1
        k "R-Right! See you later, Taiga!"

        hide taiga2_sleep
        hide taiga2 compassion4
        with dissolve

        show natsumi_sleep at p5_1
        show natsumi confused1 at p5_1
        show hunter_sleep at p5_2
        show hunter confused3 at p5_2
        show yoichi_sleep at p5_3
        show yoichi angry1 at p5_3
        show hiro2_sleep at p5_4
        show hiro2 annoyed2 at p5_4
        show keitaro_sleep at p5_5
        show keitaro compassion2 at p5_5
        with move

        hide hunter_sleep
        hide hunter confused3
        show hunter2_sleep at p5_2
        show hunter2 thinking1 at p5_2
        voice audio.hunter_v_thinking3
        hu "That was… unexpected."

        hide hiro2_sleep
        hide hiro2 annoyed2
        show hiro_sleep at p5_4
        show hiro pout1 at p5_4
        voice audio.hiro_v_hmph2
        hi "Hmph! Something really, really feels off about him!"

        hide yoichi_sleep
        hide yoichi angry1
        show yoichi2_sleep at p5_3
        show yoichi2 angry2 at p5_3
        voice audio.yoichi_v_thinking1
        yi "That’s what I’ve been telling y'all. That little twerp is obviously up to something."

        hide natsumi_sleep
        hide natsumi confused1
        show natsumi2_sleep at p5_1
        show natsumi2 thinking1 at p5_1
        voice audio.natsumi_v_question1
        n "It’s true that it seems odd that Taiga would change his attitude so drastically…"

        hide keitaro_sleep
        hide keitaro compassion2
        show keitaro2_sleep at p5_5
        show keitaro2 compassion3 at p5_5
        voice audio.keitaro_v_well2
        k "Well, maybe Taiga is just adjusting to us being friends!"
        k "I’m just glad that Taiga said that – I think we can really get to be friends now!"

        hide hiro_sleep
        hide hiro pout1
        show hiro2_sleep at p5_4
        show hiro2 confused2 at p5_4
        voice audio.hiro_v_unimpressed2
        hi "Are you sure, Keitaro…?"

        hide keitaro2_sleep
        hide keitaro2 compassion3
        show keitaro_sleep at p5_5
        show keitaro laugh1 at p5_5
        voice audio.keitaro_v_agree1
        k "Yes! We just have to forget about the past! Taiga deserves a second chance, after all!"

        show natsumi2 thinking1 at p5_1
        voice audio.natsumi_v_iguess
        n "I guess Keitaro’s right! There’s no reason to harbor any more bad feelings if Taiga really is sorry for what he did."

        show yoichi2 thinking1 at p5_3
        voice audio.yoichi_v_annoyed5a2
        yi "Of course YOU’D say that, Mr. Perfect."

        hide yoichi2_sleep
        hide yoichi2 thinking1
        show yoichi_sleep at p5_3
        show yoichi angry1 at p5_3
        voice audio.yoichi_v_annoyed2
        yi "I’m still not buying it, though! You guys are too nice, which is why you’re all so easy to manipulate! "

        hide yoichi_sleep
        hide yoichi angry1
        show yoichi2_sleep at p5_3
        show yoichi2 annoyed1 at p5_3
        yi "But meh! Enough of this nonsense! You guys wanna rest, don’t you?"

        show keitaro talking1 at p5_5
        voice audio.keitaro_v_agree2
        k "Y-Yeah, Yoichi! Let’s all relax for now! "

        scene cg black with fade
        k "{i}It’s really nice that Taiga and I are finally able to be friends!{/i}"
        k "{i}I was worried that he wouldn’t change after the way he acted at the sports festival… But I’m glad he was able to let go of the past! {/i}"
        k "{i}Yoichi still doesn’t seem ready to accept Taiga yet, though…{/i}"
        k "{i}I guess that’s to be expected – it’s hard to earn Yoichi’s trust, anyway!{/i}"
        $ renpy.pause (1.0, hard=True)
        k "{i}After a while, we were called in for dinner by the scoutmasters.{/i}"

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

        scene bg_beach_night_tent with fade
        $ location = location_beach
        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_night loop
        play bgsound sfxloop_wavesnight loop

        show keitaro_sleep at left2
        show keitaro relief1 at left2
        show yoichi2_sleep at right2
        show yoichi2 normal1 at right2
        voice audio.keitaro_v_satisfied4
        k "Fwah! That was delicious! I didn't realize how hungry I was!"

        show yoichi2 confident2 at right2
        voice audio.yoichi_v_hah2
        yi "Hah. You should've seen yourself eating my sausage this morning~"

        hide keitaro_sleep
        hide keitaro relief1
        show keitaro_sleep_blush1 at left2
        show keitaro surprised1 at left2
        voice audio.keitaro_v_yoichi6
        k "Y-Yoichi…!"

        hide yoichi2_sleep
        hide yoichi2 confident2
        show yoichi_sleep at right2
        show yoichi laugh3 at right2
        voice audio.yoichi_v_happy3
        yi "Hahaha! And you drank up all my juices too! Talk about thirsty!"

        show keitaro talking2 at left2
        k "Y-Yoichi, s-stop it! Someone might hear you!"

        hide yoichi_sleep
        hide yoichi laugh3
        show yoichi2_sleep at right2
        show yoichi2 playful3 at right2
        voice audio.yoichi_v_what1
        yi "What? You can't be embarrassed now. You already did it!"

        show yoichi2 confident2 at right2
        voice audio.yoichi_v_hehe2
        yi "Unless you're already horny again... I'll admit, I could go for another round before we call it a night~"

        show keitaro surprised2 at left2
        voice audio.keitaro_v_panic2
        k "W-Wah, Yoichi!! Stop teasing me!"

        show yoichi2 grin1 at right2

        yi "Hahaha! Look at your face! It's so red! Messing with you is so fun~"

        show keitaro_sleep_blush1 at left
        show keitaro shy1 at left
        show yoichi2_sleep at center
        show yoichi2 grin1 at center
        with move

        show natsumi_swim at right
        show natsumi talking4 at right
        with dissolve

        voice audio.natsumi_v_greeting2
        n "Hey there, you two... Oh! Umm... Am I interrupting something?"

        show keitaro surprised3 at left
        voice audio.keitaro_v_disagree3b
        k "W-Wah! N-No! Not at all, Natsumi! W-We're just talking is all!"

        hide keitaro_sleep_blush1
        hide keitaro surprised3
        show keitaro2_sleep at left
        show keitaro2 confused2 at left
        voice audio.keitaro_v_conjunction1c
        k "A-Anyway, why do you have your swimsuit on?"

        show natsumi talking1 at right
        voice audio.natsumi_v_conjunction2
        n "Actually, Scoutmaster Yoshi told me to gather Cabin One members for a swim!"

        hide keitaro2_sleep
        hide keitaro2 confused2
        show keitaro_sleep at left
        show keitaro confused2 at left
        voice audio.keitaro_v_thinking3
        k "Hold on… Didn’t Sir Goro tell us night swimming wasn’t allowed?"

        hide natsumi_swim
        hide natsumi talking1
        show natsumi2_swim at right
        show natsumi2 thinking2 at right
        voice audio.natsumi_v_unsure1
        n "Well, Scoutmaster Yoshi said it would be just a secret… Hiro and Hunter are already with him."

        show natsumi2 smile1 at right
        n "I was hesitant at first as well… But since we’re with Scoutmaster Yoshi, I’m sure we won’t be in trouble!"

        show keitaro grin2 at left
        voice audio.keitaro_v_excited4a
        k "That sounds like fun! What do you think, Yoichi?"

        show yoichi2 annoyed1 at center
        voice audio.yoichi_v_annoyed5b1
        yi "Ugh… You want me to join you again, don’t you?"

        hide keitaro_sleep
        hide keitaro grin2
        show keitaro2_sleep at left
        show keitaro2 talking1 at left
        voice audio.keitaro_v_well2
        k "W-Well, yeah… It doesn’t sound like a ‘lame’ activity, does it?"

        show yoichi2 annoyed4 at center
        voice audio.yoichi_v_agree3b
        yi "Fine. I don’t have a choice, anyways. You’ll keep bugging me if I don’t tag along with you."

        hide natsumi2_swim
        hide natsumi2 smile1
        show natsumi_swim at right
        show natsumi laugh2 at right
        voice audio.natsumi_v_laugh1
        n "Haha! I’ll let you two get changed! See you guys outside in a few minutes!"

        hide natsumi_swim
        hide natsumi laugh2
        with dissolve

        hide keitaro2_sleep
        hide keitaro2 talking1
        show keitaro_sleep at left
        show keitaro excited1 at left
        voice audio.keitaro_v_rush2
        k "Come on, Yoichi! Let’s put our swimsuits back on!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.pause (2.0, hard=True)

        scene bg_tent_night_camping with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_night loop

        show keitaro_swim at left2
        show keitaro confused1 at left2
        show yoichi_swim at right2
        show yoichi talking2 at right2
        voice audio.yoichi_v_hey1
        yi "Hey, Keitaro! I’m good to go! How about you?"

        show keitaro talking2 at left2
        voice audio.keitaro_v_thinking1
        k "Almost! But I can’t seem to find my bag… My camera is in it…"

        show yoichi confused1 at right2
        voice audio.yoichi_v_confused1
        yi "Huh? Weren’t you just using it a while ago?"

        hide keitaro_swim
        hide keitaro talking2
        show keitaro2_swim at left2
        show keitaro2 confused2 at left2
        voice audio.keitaro_v_agree1
        k "Yeah… I swear I left it in here, but I don’t see it anywhere…"

        show yoichi angry1 at right2
        voice audio.yoichi_v_doubt2
        yi "What the hell do you need it for anyway?! We’re going swimming! It's not supposed to get wet, is it?"

        show keitaro2 compassion1 at left2
        voice audio.keitaro_v_conjunction2a
        k "That’s true. You’re probably right, Yoichi! "
        k "Alright, we can look for it later! I’m sure everyone’s waiting for us!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.pause (1.0, hard=True)

        scene bg_beach_night with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music summer_beetle_slow loop
        play bgsound sfxloop_wavesnight loop

        show keitaro_swim at left2
        show keitaro relief4 at left2
        show yoichi_swim at right2
        show yoichi normal2 at right2
        voice audio.keitaro_v_satisfied4
        k "Ahh~! The evening breeze is so nice!"

        show yoichi talking5 at right2
        voice audio.yoichi_v_hey2
        yi "HEY! Why the hell are you guys having fun without me?!"

        hide yoichi_swim
        hide yoichi talking5
        with dissolve

        show keitaro talking1 at left2
        voice audio.keitaro_v_laugh4
        k "There he goes again… He really never runs out of energy."

        show yoshinori_swim at right2
        show yoshinori talking1 at right2
        with dissolve

        voice audio.yoshinori_v_goodeve1a
        yo "Good evening, Keitaro! Aren’t you gonna join them for a swim?"

        show keitaro surprised1 at left2
        voice audio.keitaro_v_yoshinori1
        k "Oh, Scoutmaster Yoshi! I was about to. I was just enjoying the evening breeze for a minute!"

        show keitaro talking2 at left2
        k "How about you, sir?"

        show yoshinori laugh1 at right2
        voice audio.yoshinori_v_laugh1
        yo "Haha, I was just enjoying the breeze myself! It’s a beautiful night out, after all."

        show yoshinori talking1 at right2
        voice audio.yoshinori_v_surprised4a
        yo "Ah! Before I forget, I wanted to thank you!"

        hide keitaro_swim
        hide keitaro talking2
        show keitaro2_swim at left2
        show keitaro2 confused2 at left2
        voice audio.keitaro_v_confused2
        k "F-For what, sir?"

        show yoshinori talking3 at right2
        voice audio.yoshinori_v_request1
        yo "You somehow managed to make Yoichi participate in the activity today."

        show yoshinori talking5 at right2
        yo "I always seem to have difficulty getting him to come and do them with everyone else…"

        show yoshinori talking1 at right2
        voice audio.yoshinori_v_conjunction4a
        yo "In fact, I can definitely say Yoichi has improved tremendously ever since this term started."
        yo "I noticed that he’s been spending a lot of time with you and his fellow scouts. I think you’ve all been a great influence on him!"

        hide keitaro2_swim
        hide keitaro2 confused2
        show keitaro_swim at left2
        show keitaro smile1 at left2
        voice audio.keitaro_v_aah3
        k "Ah… I just think that Yoichi really wants to be friends with everyone deep down, sir..."

        show keitaro talking1 at left2
        voice audio.keitaro_v_well1
        k "I think he really cares about Camp Buddy, even if he does his best not to show it...!"

        show yoshinori excited1 at right2
        voice audio.yoshinori_v_laugh1
        yo "Well, I still believe that he sees you in a special way! I've never seen him open up to someone else like that before..."

        show yoshinori amazed1 at right2

        yo "To be honest, I'd love it if he was that straightforward and honest with me! What's your secret?"

        show keitaro panic2 at left2
        voice audio.keitaro_v_aah2
        k "A-Ahh... I'm not really sure, sir... "
        k "I don't know why Yoichi is more open with me than others, really..."

        show yoshinori talking3 at right2
        voice audio.yoshinori_v_isee1
        yo "I see.."

        hide yoshinori_swim
        hide yoshinori talking3
        show yoshinori2_swim at right2
        show yoshinori2 sigh1 at right2
        voice audio.yoshinori_v_sigh1
        yo "*sigh* As for me, I’m pretty sure he’s still holding a grudge over what happened last year…"

        show keitaro talking2 at left2
        voice audio.keitaro_v_surprised6
        k "You mean when you had to remove Yuki from camp, sir?"

        hide yoshinori2_swim
        hide yoshinori2 sigh1
        show yoshinori_swim at right2
        show yoshinori sad2 at right2
        voice audio.yoshinori_v_agree4a
        yo "Yes… it really was unfortunate that I had to do that… The two of them are quite close, as you can tell…"

        show yoshinori sad6 at right2
        yo "Yoichi may seem like an independent guy, but he’s not really as strong as you believe him to be."

        show keitaro confused3 at left2
        voice audio.keitaro_v_confused2
        k "What do you mean, Scoutmaster Yoshi…?"

        hide yoshinori_swim
        hide yoshinori sad6
        show yoshinori2_swim at right2
        show yoshinori2 talking4 at right2
        voice audio.yoshinori_v_thinking1
        yo "Yoichi alone can’t take care of Yuki. His outgoing demeanor makes it easy for him to forget how to properly take care of a sensitive pet like her."

        hide yoshinori2_swim
        hide yoshinori2 talking4
        show yoshinori_swim at right2
        show yoshinori talking3 at right2
        yo "I make sure to go and feed and exercise Yuki some when Yoichi isn’t around myself to make sure she’s properly taken care of."

        show keitaro talking1 at left2
        voice audio.keitaro_v_oh4
        k "Oh… So, that's why Yuki is so tame with you, Scoutmaster Yoshi!"

        show yoshinori sad1 at right2
        voice audio.yoshinori_v_agree4a
        yo "Yes. But please don’t tell him that… I wouldn’t want him to think that he’s not doing enough for Yuki."

        hide keitaro_swim
        hide keitaro talking1
        show keitaro2_swim at left2
        show keitaro2 thinking1 at left2
        voice audio.keitaro_v_thinking1
        k "I’ve been wondering for quite some time now, Scoutmaster Yoshi…"

        show yoshinori confused3 at right2
        voice audio.yoshinori_v_thinking1
        yo "Hmm? What is it, Keitaro?"

        show keitaro2 awkward2 at left2
        voice audio.keitaro_v_well2
        k "At first, I thought it was unusual how easy you always were on Yoichi, but now I've realized there's so much more to it than that…"

        show keitaro2 shy4 at left2
        voice audio.keitaro_v_thinking3
        k "You seem to care a lot for him and Yuki, more than anyone else here in camp, even more than I do… "

        show yoshinori talking6 at right2
        voice audio.yoshinori_v_request2
        yo "Ahh… It’s because Yoichi had such a tough time growing up… "

        show yoshinori talking3 at right2
        voice audio.yoshinori_v_conjunction3a
        yo "Yuki was the only family he had when I first took Yoichi in… So, the least I can do is make things a little better for him here in Camp Buddy…"

        show keitaro2 confused2 at left2
        voice audio.keitaro_v_confused2
        k "You ‘took’ Yoichi in…?"

        show yoshinori panic1 at right2
        voice audio.yoshinori_v_panic2a
        yo "A-Ah! Don’t worry about it, Keitaro. I just blurt things out sometimes! You’re one of the few people I can talk about things like this with, after all."

        show yoshinori talking2 at right2
        yo "Not only do you have a way with words, but you’re also a great listener too! Maybe one day you could become a scoutmaster like me!"

        show yoshinori talking1 at right2
        voice audio.yoshinori_v_laugh1
        yo "I’ll gladly pass the Camp Buddy torch to you when the time comes!"

        hide keitaro2_swim
        hide keitaro2 confused2
        show keitaro_swim at left2
        show keitaro panic2 at left2
        voice audio.keitaro_v_aah2
        k "A-Ah! I don’t think I’m capable of following in your footsteps, Scoutmaster Yoshi… But I’m really honored to hear that from you."

        hide yoshinori_swim
        hide yoshinori talking1
        show yoshinori2_swim at right2
        show yoshinori2 excited1 at right2
        voice audio.yoshinori_v_amazed2
        yo "But I really do mean it, Keitaro! You’ve helped me sort out my frustrations before, and now you’re helping your fellow campers too!"

        show yoshinori2 compassion1 at right2
        yo "You truly are a model scout!"

        show keitaro shy4 at left2
        voice audio.keitaro_v_gratitude2
        k "Thank you, Scoutmaster Yoshi… I don’t think I deserve all this praise, though..."

        show yoshinori2 confident1 at right2
        voice audio.yoshinori_v_disagree1
        yo "Of course, you do!"

        show yoshinori2 talking1 at right2
        yo "But I think I’ve taken enough of your time! Go and have fun with your friends!"

        show keitaro talking1 at left2
        voice audio.keitaro_v_yessir1a
        k "Y-Yes, sir!"

        scene cg black with fade
        k "{i}Scoutmaster Yoshi flattered me with his words... But I have to admit, I didn't really get any answers about Yoichi... {/i}"
        k "{i}It's been two weeks since we started spending a lot of time together, and I just keep getting more and more questions... {/i}"
        k "{i}I wonder when I'll finally get to learn more about him...?{/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day17_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
