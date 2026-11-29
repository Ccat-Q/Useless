label day20_natsumi:
    $ day = timeline_day20
    $ day_num = "Day 20"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show yoichi_camp at p4_1
    show yoichi normal1 at p4_1
    show hunter_camp at p4_2
    show hunter normal1 at p4_2
    show hiro_camp at p4_3
    show hiro normal1 at p4_3
    show keitaro2_sleep at p4_4
    show keitaro2 tired2 at p4_4
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show hiro talking1 at p4_3
    voice audio.hiro_v_greeting1
    hi "Good morning, sleepyhead! "

    hide keitaro2_sleep
    hide keitaro2 tired2
    show keitaro_sleep at p4_4
    show keitaro surprised1 at p4_4
    voice audio.keitaro_v_oh3
    k "Oh, everyone’s already in uniform…? Is there an activity today?"

    show hunter talking1 at p4_2
    voice audio.hunter_v_disagree2
    hu "Ah, no, Keitaro! Hiro just asked us to get ready to have some brunch at the mess hall."

    show hiro talking2 at p4_3
    voice audio.hiro_v_agree4c
    hi "Yeah, I just finished cooking with Bro-Aiden. But I thought we’d let you and Natsumi sleep in a little longer."

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p4_1
    show yoichi2 thinking1 at p4_1
    voice audio.yoichi_v_thinking1
    yi "It’s really weird I don’t wake up to Mr. Perfect yelling and nagging all of us to get ready anymore. Even if there's no stupid activity."

    show yoichi2_camp at p5_1
    show yoichi2 normal1 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show hiro_camp at p5_3
    show hiro normal1 at p5_3
    show keitaro_sleep at p5_4
    show keitaro normal1 at p5_4
    with move

    show natsumi2_sleep at p5_5
    show natsumi2 angry1 at p5_5
    with dissolve

    voice audio.natsumi_v_yoichi2
    n "Hngh… I heard that, Yoichi…"

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_greeting5a
    k "Hehe, good morning, Natsumi~"

    hide natsumi2_sleep
    hide natsumi2 angry1
    show natsumi_sleep at p5_5
    show natsumi confused1 at p5_5
    voice audio.natsumi_v_worry1c
    n "You guys are all up early today… and ready too! What’s going on?"

    hide yoichi2_camp
    hide yoichi2 normal1
    show yoichi_camp at p5_1
    show yoichi annoyed1 at p5_1
    voice audio.yoichi_v_doubt4b1
    yi "We should be asking you and Frogboy! You two totally ditched us last night!"

    show hiro talking1 at p5_3
    voice audio.hiro_v_surprised1a
    hi "Oh, yeah! We were waiting for you guys to come back from the meeting!"

    hide natsumi_sleep
    hide natsumi confused1
    show natsumi2_sleep at p5_5
    show natsumi2 compassion1 at p5_5
    voice audio.natsumi_v_apology2a
    n "A-Ah, sorry about that, guys. I just had to ask Keitaro out for a little bit of a talk last night…"
    n "And when we came back, you guys were already asleep."

    show hunter compassion1 at p5_2
    voice audio.hunter_v_agree3a1
    hu "That’s alright, Natsumi! What matters is that Keitaro’s safe from being expelled."

    show keitaro surprised1 at p5_4
    voice audio.keitaro_v_oh3
    k "O-Oh! How did you guys know that?"

    show hiro talking1 at p5_3
    voice audio.hiro_v_well1
    hi "Well, we figured that you two were gonna take long out there last night. So, we decided to get some dinner. That's when Bro-Aiden told us the good news!"
    hi "It sounds like Keitaro's safe now, and Taiga’s the one who’s gonna get expelled."

    show yoichi laugh2 at p5_1
    voice audio.yoichi_v_happy2
    yi "Hahaha! Suits that jerk! He should’ve gotten kicked out a long time ago. "

    show keitaro thinking2 at p5_4
    voice audio.keitaro_v_well2
    k "Well, actually, guys… that's not true. Because Taiga’s staying in Camp Buddy."

    show yoichi angry1 at p5_1
    voice audio.yoichi_v_question1b2
    yi "What?! Why?! Don’t tell me he tricked you and the old man into letting him stay!"

    show hiro angry2 at p5_3
    voice audio.hiro_v_agree4c
    hi "Yeah! That’s not fair! "

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p5_2
    show hunter2 confused1 at p5_2
    voice audio.hunter_v_confused1
    hu "How did that happen?"

    hide natsumi2_sleep
    hide natsumi2 compassion1
    show natsumi_sleep at p5_5
    show natsumi thinking1 at p5_5
    voice audio.natsumi_v_thinking2a
    n "Maybe it’s best if you tell everyone all the details, Keitaro."

    show keitaro talking2 at p5_4
    voice audio.keitaro_v_agree5a
    k "Okay, so here’s what happened…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu

    show yoichi_camp at p5_1
    show yoichi annoyed3 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show hiro_camp at p5_3
    show hiro serious1 at p5_3
    show keitaro_sleep at p5_4
    show keitaro talking2 at p5_4
    show natsumi_sleep at p5_5
    show natsumi normal1 at p5_5

    voice audio.keitaro_v_conjunction1b
    k "…And then that’s when Sir Goro dismissed us. "

    show hunter confused1 at p5_2
    voice audio.hunter_v_really1
    hu "Wow… It’s kinda surprising that Sir Goro agreed to let Taiga off the hook like that."

    show yoichi confused3 at p5_1
    voice audio.yoichi_v_unsure4
    yi "Are you sure we’re talking about the same old geezer who was so pissed off about us going night swimming?"

    show keitaro worry1 at p5_4
    voice audio.keitaro_v_agree2
    k "Sir Goro had every right to be angry after what we all did, Yoichi. I'm just glad he changed his mind in the end and let me stay in the camp."

    show hiro pout1 at p5_3
    voice audio.hiro_v_hmph2
    hi "But still, I’m kinda annoyed Taiga's around! You really should've let them kick him out!"

    show natsumi talking4 at p5_5
    voice audio.natsumi_v_dontworry1
    n "I'm sure there's more to Taiga than we're seeing, guys. There's no way Keitaro would defend him if he didn't know that, after all."

    show hiro pout2 at p5_3
    voice audio.hiro_v_angry1
    hi "I’m still keeping my eyes peeled! I just can’t trust that guy anymore, especially after everything he did!"

    show hunter talking2 at p5_2
    voice audio.hunter_v_conjunction4b1
    hu "Well, you never know. Like Sir Goro, maybe he’ll have a change of heart too."

    show yoichi annoyed4 at p5_1
    voice audio.yoichi_v_annoyed5a2
    yi "Sheesh! Frogboy’s niceness is just spreading all over the place, isn't it?"

    show natsumi talking1 at p5_5
    voice audio.natsumi_v_unsure1
    n "Well, I’m really happy everything’s back to normal for us!"

    show hunter laugh1 at p5_2
    voice audio.hunter_v_laugh2
    hu "And we’re glad that you’re gonna finish the summer term with us, Keitaro!"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p5_1
    show yoichi2 annoyed1 at p5_1
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh… All that talk made me hungry!"

    show hiro craving2 at p5_3
    voice audio.hiro_v_mmm3
    hi "It’s almost lunchtime, anyway. I think we should head to the mess hall for now."

    show hunter talking2 at p5_2
    voice audio.hunter_v_doubt2
    hu "Keitaro, Natsumi, are you guys gonna join us?"

    show natsumi talking1 at p5_5
    voice audio.natsumi_v_agree5a
    n "Ah, sure! But you guys can go ahead while Keitaro and I get dressed up."

    show yoichi2 playful3 at p5_1
    voice audio.yoichi_v_annoyed2
    yi "Psh. Yeah, right~"
    yi "You two are probably just gonna screw around in the showers~"

    show natsumi confused1 at p5_5
    voice audio.natsumi_v_thinking3d
    n "Screw? Did you break the sink in the bathroom again, Yoichi?"

    hide yoichi2_camp
    hide yoichi2 playful3
    show yoichi_camp at p5_1
    show yoichi annoyed1 at p5_1
    voice audio.yoichi_v_whatever3
    yi "Stop acting like you don’t know what I’m talking about, Mr. Perfect! I’m pretty sure that’s what you two did last night when you ditched us too!"
    yi "Don’t think I can't smell your scents on each other! This nose doesn’t lie!"

    show keitaro awkward1 at p5_4
    k "...!"

    show hiro angry1 at p5_3
    voice audio.hiro_v_shush2c
    hi "But that mouth of yours needs to shut up, Wolfboy!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p5_3
    show hiro2 sigh3 at p5_3
    voice audio.hiro_v_sigh1
    hi "*sigh* Just ignore him for now, guys… He’s always cranky when he’s hungry."

    show hiro2 playful2 at p5_3
    voice audio.hiro_v_scheming2
    hi "Come here, doggie~ I’ll give you some treats at the mess hall if you’re a good boy~!"

    show yoichi angry1 at p5_1
    voice audio.yoichi_v_argh2
    yi "GRAGGHHH!! Shut up, Torch-head, before I chew you like a freakin' bone!"

    hide hiro2_camp
    hide hiro2 playful2
    show hiro_camp at p5_3
    show hiro talking1 at p5_3
    voice audio.hiro_v_conjunction3
    hi "Anyway, guys! Don’t take too long! We’ll wait for you at the mess hall."

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_agree5a
    k "A-Alright! We’ll catch up!"

    show hiro talking2 at p5_3
    voice audio.hiro_v_goodbye1
    hi "See ya guys later!"

    hide yoichi_camp
    hide yoichi angry1
    hide hiro_camp
    hide hiro talking2
    hide hunter_camp
    hide hunter talking2
    with dissolve

    show keitaro_sleep at left2
    show keitaro sigh1 at left2
    show natsumi_sleep at right2
    show natsumi confused1 at right2
    with move

    voice audio.keitaro_v_relief4
    k "Whew… "

    voice audio.natsumi_v_keitaro2
    n "What’s the matter, Keitaro?"

    show keitaro worry1 at left2
    voice audio.keitaro_v_apology2
    k "Ah… sorry, Natsumi. It’s Yoichi – he was really trying to sniff us out just now, wasn’t he?"

    hide natsumi_sleep
    hide natsumi confused1
    show natsumi2_sleep at right2
    show natsumi2 confused1 at right2
    voice audio.natsumi_v_question1
    n "Hmm? I still don’t get what he was trying to say a while ago, though."

    hide keitaro_sleep
    hide keitaro worry1
    show keitaro2_sleep at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_well1
    k "W-Well… he was kinda saying that we were just out fooling around last night, and that’s why we got back really late."

    hide natsumi2_sleep
    hide natsumi2 confused1
    show natsumi_sleep at right2
    show natsumi laugh3 at right2
    voice audio.natsumi_v_surprised1d
    n "Oh! But isn’t he right, though? We did have sex last night!"

    hide keitaro2_sleep
    hide keitaro2 awkward1
    show keitaro_sleep at left2
    show keitaro panic1 at left2
    voice audio.keitaro_v_natsumi11
    k "S-Shhh! Natsumi!"

    show natsumi awkward1 at right2
    voice audio.natsumi_v_agree2a
    n "Oh, right, right! Stuff like that should be private. Sorry!"

    hide keitaro_sleep
    hide keitaro panic1
    show keitaro2_sleep at left2
    show keitaro2 sigh2 at left2
    voice audio.keitaro_v_sigh2
    k "*sigh* Why do I feel like our friends already know what we’ve been doing all this time?"

    show natsumi thinking1 at right2
    voice audio.natsumi_v_thinking3a
    n "What makes you say that, Keitaro?"

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_well1
    k "Well… we’re always disappearing from everyone together when we do it… "
    k "And we always take our time and make everyone suspicious when we get back… "

    hide natsumi_sleep
    hide natsumi thinking1
    show natsumi2_sleep at right2
    show natsumi2 shy2 at right2
    voice audio.natsumi_v_keitaro4
    n "Aren’t you overthinking this a little, Keitaro?"

    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_denial3a
    n "I mean… even if they knew, that wouldn’t really change anything, right?"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at left2
    show keitaro awkward2 at left2
    voice audio.keitaro_v_oh4
    k "Oh… Right!"

    hide natsumi2_sleep
    hide natsumi2 thinking1
    show natsumi_sleep at right2
    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh2
    n "Haha! It's really unlike you to worry about these kinds of things, Keitaro! You’re starting to sound like me!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh2
    k "H-Haha… You’re right."

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree5a
    n "Shall we get ready then?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_rush2
    k "Yeah, Natsumi! Let’s go!"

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
    play sound sink

    show keitaro_sleep at left2
    show keitaro normal1 at left2
    show natsumi_sleep at right2
    show natsumi thinking1 at right2
    voice audio.natsumi_v_thinking3a
    n "Maybe we should just skip the shower for now and get changed so we can catch up to everyone."

    show keitaro talking1 at left2
    voice audio.keitaro_v_sure1
    k "Sure thing, Natsumi…!"

    play music opposites_attract loop
    scene cg natsumi32_1 with fade
    k "{i}(Hngh! Natsumi isn’t wearing anything underneath!){/i}"
    k "{i}(Well… it’s not like I’ve never seen his dick before…){/i}"
    k "{i}(But… seeing his pants still covering the tip is really such a tease…){/i}"
    k "{i}(Why is this happening right now…?!){/i}"
    show cg natsumi32_2 with Dissolve(0.25)
    voice audio.natsumi_vsn7_line1
    n "K-Keitaro? Why are you staring at me like that?"
    $ shuffle_menu()
    $ working = False
    menu:
        n "K-Keitaro? Why are you staring at me like that?{fast}"
        "Nothing!":
            $ working = True
            $ score_natsumi -= 1
            voice audio.keitaro_vsn7_line1a1
            k "N-Nothing…!"

            hide cg_natsumi32_2
            show cg natsumi32_3 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line2a1
            n "Umm… you seem a little tense this morning, Keitaro. Is everything alright?"

            voice audio.keitaro_vsn7_line1a2
            k "Y-Yes, Natsumi…!"

            voice audio.keitaro_vsn7_line1a3
            k "I-I’m just really thirsty! I mean- HUNGRY! I’m just really hungry right now!"

            show cg natsumi32_2 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line2a2
            n "Huh? Something feels off… Why are you covering yourself so much, Keitaro?"

            voice audio.keitaro_vsn7_line1a4
            k "I-It's nothing, Natsumi, I-"

            scene bg_bathroom_day with fade
            show natsumi_naked at p5_1
            show natsumi surprised1 at p5_1
            show keitaro2_naked_hard_blush1 at p5_2
            show keitaro2 worry1 at p5_2
            show hunter_camp at p5_5
            show hunter smile1 at p5_5
            voice audio.hunter_v_greeting1
            hu "Hey, guys! I just came in to check—"

            hide hunter_camp
            hide hunter smile1
            show hunter_camp_blush2 at p5_5
            show hunter pain1 at p5_5
            voice audio.hunter_v_surprised4a2
            hu "WAH!" with vpunch
            hu "I-I’m so s-sorry for interrupting!! "

            show hunter_camp_blush2 at p6_6
            show hunter pain1 at p6_6
            with move

            show natsumi panic1 at p5_1
            voice audio.natsumi_v_panic2
            n "Ah, H-Hunter! Wait! We were just getting changed…!"

            show hunter worry1 at p6_6
            voice audio.hunter_v_natsumi3
            hu "I-It’s alright, Natsumi. I… I understand! No need to explain! I should’ve knocked first!"

            show natsumi confused1 at p5_1
            voice audio.natsumi_v_question1
            n "Is there something you needed, though?"

            show hunter thinking2 at p6_6
            voice audio.hunter_v_conjunction4b1
            hu "W-Well, I was just gonna ask you guys what you wanted for brunch… so we could have it ready once you guys were… done."

            show hunter shy3 at p6_6
            voice audio.hunter_v_goodbye2
            hu "I’ll just get you guys your usual orders! B-Bye!!"

            hide hunter_camp_blush2
            hide hunter shy3
            with moveoutright

            show natsumi_naked at left2
            show natsumi thinking1 at left2
            show keitaro2_naked_hard_blush1 at right2
            show keitaro2 awkward1 at right2
            with move

            voice audio.natsumi_v_thinking3a
            n "That was weird… It’s not like Hunter to get so worked up over us just being naked-"

            show natsumi surprised1 at left2
            voice audio.natsumi_v_surprised1
            n "Oh, Keitaro! Y-Your dick is hard!"

            show keitaro2 sad2 at right2
            voice audio.keitaro_v_worry2c
            k "Oh, no…"

            show keitaro2 sigh2 at right2
            voice audio.keitaro_v_sigh2
            k "*sigh* This is so embarrassing…"

            hide natsumi_naked
            hide natsumi surprised1
            show natsumi2_naked at left2
            show natsumi2 compassion1 at left2
            voice audio.natsumi_v_compassion6d
            n "So, that’s why you were covering yourself up so much…!"

            show keitaro2 sad2 at right2
            voice audio.keitaro_v_apology2
            k "I’m sorry, Natsumi. I couldn’t help it after seeing you naked…"

            voice audio.natsumi_v_aww1
            n "Aww~ That’s really flattering, Keitaro."

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_aah2
            k "But now, I’m worried Hunter got the wrong idea seeing me like this…"

            hide natsumi2_naked
            hide natsumi2 compassion1
            show natsumi_naked at left2
            show natsumi thinking1 at left2

            n "Well… on the bright side, I know Hunter won’t make a big deal about it."
            n "If it was Hiro or Yoichi, they would probably make fun of us for the rest of the day."

            show keitaro2 worry2 at right2
            voice audio.keitaro_v_unsure2
            k "Maybe we should go with Hunter for now. Just to make sure he doesn’t accidentally say anything…"

            show natsumi talking1 at left2
            voice audio.natsumi_v_agree5a
            n "Sure thing, Keitaro. Let’s get changed quick."

            jump day20_fsnatsumi
        "Have you seen my uniform?!":
            $ working = True
            $ score_natsumi -= 1
            voice audio.keitaro_vsn7_line1b1
            k "H-Have you seen my uniform?!"

            hide cg_natsumi32_2
            show cg natsumi32_3 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line2a1
            n "Umm… you seem a little tense this morning, Keitaro. Is everything alright?"

            voice audio.keitaro_vsn7_line1a2
            k "Y-Yes, Natsumi…!"

            voice audio.keitaro_vsn7_line1a3
            k "I-I’m just really thirsty! I mean- HUNGRY! I’m just really hungry right now!"

            show cg natsumi32_2 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line2a2
            n "Huh? Something feels off… Why are you covering yourself so much, Keitaro?"

            voice audio.keitaro_vsn7_line1a4
            k "I-It's nothing, Natsumi, I-"
            scene bg_bathroom_day with fade
            show natsumi_naked at p5_1
            show natsumi surprised1 at p5_1
            show keitaro2_naked_hard_blush2 at p5_2
            show keitaro2 worry1 at p5_2
            show hunter_camp at p5_5
            show hunter smile1 at p5_5
            voice audio.hunter_v_greeting1
            hu "Hey, guys! I just came in to check—"

            hide hunter_camp
            hide hunter smile1
            show hunter_camp_blush2 at p5_5
            show hunter pain1 at p5_5
            voice audio.hunter_v_surprised4a2
            hu "WAH!" with vpunch
            hu "I-I’m so s-sorry for interrupting!! "

            show hunter_camp_blush2 at p6_6
            show hunter pain1 at p6_6
            with move

            show natsumi panic1 at p5_1
            voice audio.natsumi_v_panic2
            n "Ah, H-Hunter! Wait! We were just getting changed…!"

            show hunter worry1 at p6_6
            voice audio.hunter_v_natsumi3
            hu "I-It’s alright, Natsumi. I… I understand! No need to explain! I should’ve knocked first!"

            show natsumi confused1 at p5_1
            voice audio.natsumi_v_question1
            n "Is there something you needed, though?"

            show hunter thinking2 at p6_6
            voice audio.hunter_v_conjunction4b1
            hu "W-Well, I was just gonna ask you guys what you wanted for brunch… so we could have it ready once you guys were… done."

            show hunter shy3 at p6_6
            voice audio.hunter_v_goodbye2
            hu "I’ll just get you guys your usual orders! B-Bye!!"

            hide hunter_camp_blush2
            hide hunter shy3
            with moveoutright

            show natsumi_naked at left2
            show natsumi thinking1 at left2
            show keitaro2_naked_hard_blush2 at right2
            show keitaro2 awkward1 at right2
            with move

            voice audio.natsumi_v_thinking3a
            n "That was weird… It’s not like Hunter to get so worked up over us just being naked-"

            show natsumi surprised1 at left2
            voice audio.natsumi_v_surprised1
            n "Oh, Keitaro! Y-Your dick is hard!"

            show keitaro2 sad2 at right2
            voice audio.keitaro_v_worry2c
            k "Oh, no…"

            show keitaro2 sigh2 at right2
            voice audio.keitaro_v_sigh2
            k "*sigh* This is so embarrassing…"

            hide natsumi_naked
            hide natsumi surprised1
            show natsumi2_naked at left2
            show natsumi2 compassion1 at left2
            voice audio.natsumi_v_compassion6d
            n "So, that’s why you were covering yourself up so much…!"

            show keitaro2 sad2 at right2
            voice audio.keitaro_v_apology2
            k "I’m sorry, Natsumi. I couldn’t help it after seeing you naked…"

            voice audio.natsumi_v_aww1
            n "Aww~ That’s really flattering, Keitaro."

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_aah2
            k "But now, I’m worried Hunter got the wrong idea seeing me like this…"

            hide natsumi2_naked
            hide natsumi2 compassion1
            show natsumi_naked at left2
            show natsumi thinking1 at left2

            n "Well… on the bright side, I know Hunter won’t make a big deal about it."
            n "If it was Hiro or Yoichi, they would probably make fun of us for the rest of the day."

            show keitaro2 worry2 at right2
            voice audio.keitaro_v_unsure2
            k "Maybe we should go with Hunter for now. Just to make sure he doesn’t accidentally say anything…"

            show natsumi talking1 at left2
            voice audio.natsumi_v_agree5a
            n "Sure thing, Keitaro. Let’s get changed quick."

            jump day20_fsnatsumi
        "You’re not wearing any underwear…":
            $ working = True
            $ score_natsumi += 1
            voice audio.keitaro_vsn7_line1c1
            k "Y-You’re not wearing any underwear…"

            show cg natsumi32_4 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line2c1
            n "Ah! Well, I don’t actually wear any underwear when I sleep, Keitaro!"

            voice audio.natsumi_vsn7_line2c2
            n "My brother told me it’s his secret to a healthier body~! So I’ve been doing that ever since!"
        "I can see your… thing.":
            $ working = True
            $ score_natsumi += 1
            voice audio.keitaro_vsn7_line1d1
            k "I-I can see your… *gulp*"

            show cg natsumi32_4 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line2c1
            n "Ah! Well, I don’t actually wear any underwear when I sleep, Keitaro!"

            voice audio.natsumi_vsn7_line2c2
            n "My brother told me it’s his secret to a healthier body~! So I’ve been doing that ever since!"

    voice audio.keitaro_vsn7_line2
    k "I-Is that why yours is so long…?"
    k "{i}(What in the world am I asking Natsumi right now?!){/i}"

    show cg natsumi32_5 with Dissolve(0.25)
    voice audio.natsumi_vsn7_line3
    n "Hmm? Is mine really that long, Keitaro? "

    $ shuffle_menu()
    $ working = False
    menu:
        n "Hmm? Is mine really that long, Keitaro? {fast}"
        "Try playing with it a little.":
            $ working = True
            $ score_natsumi += 2
            voice audio.keitaro_vsn7_line3a1
            k "Y-You can try playing with it and see what I mean, Natsumi."

            show cg natsumi32_6 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3a1
            n "Oh! You want me to do ‘it’ in front of you!"

            voice audio.keitaro_vsn7_line3a2
            k "A-Ah, Natsumi, I-"

            voice audio.natsumi_vsn7_line3a2
            n "You got it, Keitaro! Let me show you how I do it every morning!"

            show cg natsumi32_8 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3a3
            n "Hahhh…"
            k "{i}(Oh my god, Natsumi’s really touching himself in front of me…! This is so hot…){/i}"

            show cg natsumi32_9 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3a4
            n "Haaah…"
            k "{i}(He’s gotten so hard now. Gosh, his dick really is incredible… I wanna touch it so bad.){/i}"

            show cg natsumi32_10 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3a5
            n "Looks like you’ve gotten hard over there too, huh Keitaro…?"
        "It's not even hard yet.":
            $ working = True
            $ score_natsumi += 1
            voice audio.keitaro_vsn7_line3b1
            k "And it’s not even hard yet, Natsumi…"

            show cg natsumi32_7 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3b1
            n "Oh! I can make it hard for you, Keitaro!"

            voice audio.keitaro_vsn7_line3a2
            k "A-Ah, Natsumi, I-"

            voice audio.natsumi_vsn7_line3b2
            n "Hold on a little…"

            show cg natsumi32_8 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3a3
            n "Hahhh…"
            k "{i}(Oh my god, Natsumi’s really touching himself in front of me…! This is so hot…){/i}"

            show cg natsumi32_9 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3a4
            n "Haaah…"
            k "{i}(He’s gotten so hard now. Gosh, his dick really is incredible… I wanna touch it so bad.){/i}"

            show cg natsumi32_10 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3a5
            n "Looks like you’ve gotten hard over there too, huh Keitaro…?"
        "Let's measure it.":
            $ working = True
            $ score_natsumi += 1
            show cg natsumi32_11 with Dissolve(0.25)
            voice audio.keitaro_vsn7_line3c1
            k "L-Let me measure it for you, Natsumi…!"

            voice audio.natsumi_vsn7_line3c1
            n "A-Ah...! Keitaro…!"

            show cg natsumi32_12 with Dissolve(0.25)
            voice audio.keitaro_vsn7_line3c2
            k "Wah, Natsumi… I can’t believe yours is already bigger than mine even when it’s soft like this…"

            voice audio.natsumi_vsn7_line3c2
            n "K-Keitaro, if you keep doing that, I’ll-"

            show cg natsumi32_13 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3c3
            n "Ah… Ahhh..."

            voice audio.keitaro_vsn7_line3c3
            k "There we go… All hard and ready to go!"

            voice audio.keitaro_vsn7_line3c4
            k "Your dick really is amazing, Natsumi… "

            show cg natsumi32_14 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3c4
            n "H-Hey, Keitaro… I can feel you poking me back there. You’re hard too, aren’t you?"

            voice audio.natsumi_vsn7_line3c5
            n "And I thought you were worried about the others seeing us do something like this. Now, you’re the one starting it."
        "Let's see if I can make it longer~":
            $ working = True
            $ score_natsumi += 2
            show cg natsumi32_11 with Dissolve(0.25)
            voice audio.keitaro_vsn7_line3d1
            k "L-Let’s see if I can make it any longer~!"

            voice audio.natsumi_vsn7_line3c1
            n "A-Ah...! Keitaro…!"

            show cg natsumi32_12 with Dissolve(0.25)
            voice audio.keitaro_vsn7_line3c2
            k "Wah, Natsumi… I can’t believe yours is already bigger than mine even when it’s soft like this…"

            voice audio.natsumi_vsn7_line3c2
            n "K-Keitaro, if you keep doing that, I’ll-"

            show cg natsumi32_13 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3c3
            n "Ah… Ahhh..."

            voice audio.keitaro_vsn7_line3c3
            k "There we go… All hard and ready to go!"

            voice audio.keitaro_vsn7_line3c4
            k "Your dick really is amazing, Natsumi… "

            show cg natsumi32_14 with Dissolve(0.25)
            voice audio.natsumi_vsn7_line3c4
            n "H-Hey, Keitaro… I can feel you poking me back there. You’re hard too, aren’t you?"

            voice audio.natsumi_vsn7_line3c5
            n "And I thought you were worried about the others seeing us do something like this. Now, you’re the one starting it."
    voice audio.keitaro_vsn7_line4
    k "I-I can’t help it, Natsumi… Seeing you like this just gets me so turned on."

    voice audio.natsumi_vsn7_line4
    n "Well, now that we’re both like this, I don’t think we can go out without calming each other down a little."

    voice audio.natsumi_vsn7_line5
    n "Why don’t we do a quick one before we get dressed, Keitaro? "

    scene bg_bathroom_day with fade
    show natsumi_naked_hard_blush1 at p5_1
    show natsumi surprised1 at p5_1
    show keitaro_naked_hard_blush1 at p5_2
    show keitaro worry1 at p5_2
    show hunter_camp at p5_5
    show hunter smile1 at p5_5
    voice audio.hunter_v_greeting1
    hu "Hey, guys! What’s taking you so lo-"

    hide hunter_camp
    hide hunter smile1
    show hunter_camp_blush2 at p5_5
    show hunter worry2 at p5_5
    voice audio.hunter_v_surprised4a2
    hu "L-LONG…!!" with vpunch

    show natsumi_naked_hard_blush1 at left
    show natsumi surprised1 at left
    show keitaro_naked_hard_blush1 at center
    show keitaro surprised1 at center
    show hunter_camp_blush2 at right
    show hunter worry2 at right
    with move

    hide keitaro_naked_hard_blush1
    hide keitaro surprised1
    show keitaro2_naked_hard_blush2 at center
    show keitaro2 worry1 at center
    voice audio.keitaro_v_hunter5
    k "H-Hunter!! T-This isn’t what it looks like…!!"

    show hunter worry1 at right
    voice audio.hunter_v_apology2
    hu "Wahh! I’m so s-sorry for interrupting!!! "

    show hunter_camp_blush2 at p5_5
    show hunter worry1 at p5_5
    with move

    show natsumi worry1 at left
    voice audio.natsumi_v_hunter1
    n "H-Hunter! Wait! "

    show hunter worry2 at p5_5
    voice audio.hunter_v_natsumi3
    hu "I-It’s alright, Natsumi. I… I understand! No need to explain! I should’ve knocked first!"

    show natsumi confused1 at left
    voice audio.natsumi_v_question1
    n "I-Is there something you needed though?"

    show hunter worry1 at p5_5
    voice audio.hunter_v_conjunction4c3
    hu "W-Well, I was just gonna ask you guys what you wanted for brunch… so we could have it ready once you guys were… done."

    show hunter talking1 at p5_5
    voice audio.hunter_v_goodbye1
    hu "I’ll just get you guys your usual orders! B-Bye!!"

    hide hunter_camp_blush2
    hide hunter talking1
    with moveoutright

    show natsumi_naked_hard_blush1 at left2
    show natsumi awkward1 at left2
    show keitaro2_naked_hard_blush2 at right2
    show keitaro2 sigh1 at right2
    with move

    voice audio.keitaro_v_sigh2
    k "I can’t believe we got caught, Natsumi…"

    show keitaro2 awkward1 at right2
    voice audio.keitaro_v_worry2c
    k "This is so embarrassing…"

    hide natsumi_naked_hard_blush1
    hide natsumi awkward1
    show natsumi2_naked_hard_blush1 at left2
    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_unsure1b
    n "Well… on the bright side, it was Hunter who saw us."
    n "If it was Hiro or Yoichi, they would probably make fun of us for the rest of the day."

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_agree4d
    k "Yeah… but maybe we should go with Hunter for now. Just to make sure he doesn’t accidentally say anything…"

    show keitaro2 sigh2 at right2
    voice audio.keitaro_v_sigh2
    k "*sigh* I’m sorry I got us into this… I should’ve locked the door at least."

    hide natsumi2_naked_hard_blush1
    hide natsumi2 thinking1
    show natsumi_naked_hard_blush1 at left2
    show natsumi talking1 at left2
    voice audio.natsumi_v_compassion6a
    n "It’s alright, Keitaro. We can always do it some other time."

    show keitaro2 talking2 at right2
    voice audio.keitaro_v_agree4a
    k "Y-Yeah…"

    show natsumi talking1 at left2
    voice audio.natsumi_v_comeon1
    n "Come on. Let’s get changed quick."

    jump day20_fsnatsumi

label day20_fsnatsumi:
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
    play bgsound messhall loop
    play music warm_touch loop

    show hunter2_camp at left
    show hunter2 awkward1 at left
    show yoichi2_camp at center
    show yoichi2 normal1 at center
    show hiro_camp at right
    show hiro normal2 at right
    hu "..."

    show hiro annoyed1 at right
    voice audio.hiro_v_suspicious1
    hi "You’ve been awfully quiet since you got back, Hunter. Something happen back at the cabin?"

    hide hunter2_camp
    hide hunter2 awkward1
    show hunter_camp at left
    show hunter worry1 at left
    voice audio.hunter_v_surprised4a3
    hu "A-Ahh! I-It was n-nothing, Hiro! Really! "

    show yoichi2 thinking1 at center
    voice audio.yoichi_v_thinking1
    yi "What’s taking those two so long, anyway? I thought they were just gonna change into uniforms or something?"
    yi "Knowing Mr. Perfect, he should’ve been ready in like ten seconds or so."

    show yoichi2 talking1 at center
    voice audio.yoichi_v_hey1
    yi "Wait… Twinkerbell, did you see them doing something else in there?"

    show hunter surprised1 at left
    hu "...!"

    hide hunter_camp
    hide hunter surprised1
    show hunter2_camp at left
    show hunter2 worry2 at left
    voice audio.hunter_v_disagree2
    hu "A-Ah, no! Maybe they’re just… uhmm… doing more chores… s-somewhere else?"

    show hiro angry1 at right
    voice audio.hiro_v_panic1
    hi "What?! Why are they doing more chores? Their food’s gonna get cold!"

    show yoichi2 annoyed3 at center
    voice audio.yoichi_v_thinking1
    yi "You holding out on us, Twinkerbell? "

    hide yoichi2_camp
    hide yoichi2 annoyed3
    show yoichi_camp at center
    show yoichi playful1 at center
    voice audio.yoichi_v_hah2
    yi "Hah! I knew it! Those two were just gonna sneak in a shower quickie!"

    hide hunter2_camp
    hide hunter2 worry2
    show hunter_camp at left
    show hunter worry1 at left
    voice audio.hunter_v_disagree3
    hu "W-What?! N-No!"

    show hunter_camp at p5_1
    show hunter shy1 at p5_1
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show hiro_camp at p5_5
    show hiro normal2 at p5_5
    with move

    show keitaro_camp at p5_2
    show keitaro awkward1 at p5_2
    show natsumi_camp at p5_3
    show natsumi talking1 at p5_3
    with dissolve

    voice audio.natsumi_v_greeting1
    n "Hi, guys! We’re back! Sorry we took so long."

    voice audio.keitaro_v_agree2
    k "Y-Yeah."

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_4
    show yoichi2 confident3 at p5_4
    voice audio.yoichi_v_doubt4c
    yi "Had a great time, you two?"

    hide keitaro_camp
    hide keitaro awkward1
    show keitaro_camp_blush1 at p5_2
    show keitaro panic1 at p5_2
    voice audio.keitaro_v_surprised1d
    k "W-Wah...! H-Hunter, what did you tell them?"

    show hunter surprised2 at p5_1
    voice audio.hunter_v_confused1
    hu "N-Nothing! I swear!"

    hide yoichi2_camp
    hide yoichi2 confident3
    show yoichi_camp at p5_4
    show yoichi playful1 at p5_4
    voice audio.yoichi_v_boastful4a1
    yi "He didn’t have to tell us anything, Frogboy. We all already know!"
    yi "You guys actually thought you could keep it a secret by hanging and banging with each other all the time?"

    show natsumi angry1 at p5_3
    voice audio.natsumi_v_yoichi2
    n "N-No! Yoichi! That’s not it at all! We were really just changing! "

    show hiro angry1 at p5_5
    voice audio.hiro_v_insult1
    hi "Not everyone is as wild as you, Wolfboy. Don’t just think everyone is as ín heat’ as you are."

    show keitaro compassion3 at p5_2
    show keitaro_sweat1 at p5_2
    voice audio.keitaro_v_agree1
    k "Y-Yes, Hiro! That’s right!"

    show hiro talking2 at p5_5
    voice audio.hiro_v_conjunction2
    hi "Anyway, we got you guys your lunch right here! "

    hide yoichi_camp
    hide yoichi playful1
    show yoichi2_camp at p5_4
    show yoichi2 playful1 at p5_4
    voice audio.yoichi_v_hehe3
    yi "Why bother? They already had each other for lunch."
    yi "Tell us, Frogboy! How’d you enjoy Mr. Perfect’s footlong sausage and hard-boiled eggs?"

    hide keitaro_sweat1
    show keitaro panic2 at p5_2
    show natsumi awkward1 at p5_3
    show hunter pain1 at p5_1
    voice audio.keitaro_v_panic1
    k "W-Wah…!!"

    show natsumi angry1 at p5_3
    voice audio.natsumi_v_yoichi2
    n "S-Stop it, Yoichi! "

    show hunter_camp at p7_3c
    show hunter surprised1 at p7_3c
    show keitaro_camp_blush1 at p7_4c
    show keitaro surprised1 at p7_4c
    show natsumi_camp at p7_5c
    show natsumi surprised1 at p7_5c
    show yoichi2_camp at p7_6c
    show yoichi2 normal1 at p7_6c
    show hiro_camp at p7_7c
    show hiro serious1 at p7_7c
    with move

    show lee_camp at p7_1c
    show lee sad1 at p7_1c
    show eduard_camp at p7_2c
    show eduard talking2 at p7_2c
    with dissolve

    hide keitaro_camp_blush1
    hide keitaro surprised1
    show keitaro_camp at p7_4c
    show keitaro surprised1 at p7_4c
    voice audio.eduard_v_thinking2c
    e "Ummm… Hello."

    hide hiro_camp
    hide hiro serious1
    show hiro2_camp at p7_7c
    show hiro2 confused1 at p7_7c
    voice audio.hiro_v_question1
    hi "Huh? What do you guys want?"

    show eduard talking3 at p7_2c
    voice audio.eduard_v_conjunction1c
    e "Y-You guys don’t mind if we sit here, do you…?"

    hide yoichi2_camp
    hide yoichi2 normal1
    show yoichi_camp at p7_6c
    show yoichi confused1 at p7_6c
    voice audio.yoichi_v_what1
    yi "Sit here?! What? You dummies think we were born yesterday or something?"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p7_7c
    show hiro talking1 at p7_7c
    voice audio.hiro_v_agree4e
    hi "Yeah! Have you guys forgotten how you treated us before? "

    show hunter worry1 at p7_3c
    voice audio.hunter_v_request1
    hu "If you two are here to cause trouble, please just leave."

    show lee thinking1 at p7_1c
    voice audio.lee_v_greeting2
    l "No! It’s not what you have deducted! We come in peace!"

    show eduard angry1 at p7_2c
    voice audio.eduard_v_lee4
    e "L-Lee! I told you not to be awkward! You sound like an alien!"

    show lee talking2 at p7_1c
    voice audio.lee_v_but1a1
    l "B-But this is how I talk normally!"

    show natsumi talking2 at p7_5c
    voice audio.natsumi_v_unsure1
    n "Is there anything you guys needed from us?"

    show yoichi angry3 at p7_6c
    voice audio.yoichi_v_annoyed2
    yi "Save it, Mr. Perfect! These two are always just trouble."

    show lee talking3 at p7_1c
    voice audio.lee_v_request1
    l "N-No! We’re just here to talk to your leader and chief of staff, also known as the one called Keitaro Nagame of Cabin One."

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_annoyed5b
    e "Ugh, you’re hopeless."

    voice audio.eduard_v_conjunction2b
    e "Look, we don’t mean any harm. We’re just here to ask for a favor… I-If that’s okay…"

    show hiro angry4 at p7_7c
    voice audio.hiro_v_angry3
    hi "You have some nerve to come here and just ask for a favor! After what your leader did to us!"

    show lee talking3 at p7_1c
    voice audio.lee_v_agree1c
    l "We assure you, our intentions are completely free of hostility!"
    l "If anything, we’re here to request a peace treaty with you people."

    hide hiro_camp
    hide hiro angry4
    show hiro2_camp at p7_7c
    show hiro2 annoyed2 at p7_7c
    voice audio.hiro_v_unimpressed2
    hi "You think we’d believe you guys after everything that’s happened? I bet you’re just accomplices to whatever Taiga is scheming right now."

    show eduard worry2 at p7_2c
    voice audio.eduard_v_comeon
    e "Come on, guys! We helped you out in your little investigation!"

    hide hunter_camp
    hide hunter worry1
    show hunter2_camp at p7_3c
    show hunter2 confused2 at p7_3c
    voice audio.hunter_v_suspicious2
    hu "Hmmm… They did tell us the truth the other day…"

    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at p7_7c
    show hiro angry1 at p7_7c
    voice audio.hiro_v_sarcastic1
    hi "How can we be sure that you guys aren’t doing Taiga’s bidding as we speak?!"
    hi "I’m one-hundred percent sure that, ever since Keitaro showed Taiga mercy, he’s started plotting his revenge against him!"

    show hiro angry5 at p7_7c
    voice audio.hiro_v_boastful3b
    hi "And I’m two-hundred percent sure that’s what these two are here to do right now!"

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_question1
    e "Hello? How can we be scheming with Taiga if he locked us out of our cabin?"

    show keitaro talking2 at p7_4c
    voice audio.keitaro_v_confused2
    k "What…? Taiga locked you out of your cabin…? Is that why you guys looked so upset?"
    k "Why would he do that? Aren’t you guys his best friends?"

    show eduard sad2 at p7_2c
    voice audio.eduard_v_conjunction1b
    e "Well, we were… but… I don’t know anymore…"

    show eduard worry2 at p7_2c
    voice audio.eduard_v_request1d
    e "That’s why we’re hoping you guys would listen to us so we can explain better!"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p7_5c
    show natsumi2 thinking1 at p7_5c
    voice audio.natsumi_v_doubt3
    n "Maybe they’re really telling the truth, guys…?"

    voice audio.natsumi_v_denial3c
    n "I mean, do we really have any proof they had anything to do with the photo in the first place…?"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p7_4c
    show keitaro2 sad1 at p7_4c
    voice audio.keitaro_v_agree5b
    k "A-Alright… I guess it won’t hurt to hear what you guys have to say…"

    show yoichi annoyed1 at p7_6c
    voice audio.yoichi_v_teasing3
    yi "I’m watching you two closely. You got that?! One wrong move and I’ll beat you two to a pulp!"

    show lee talking2 at p7_1c
    voice audio.lee_v_gratitude2
    l "T-Thank you. We guarantee you our motives are benevolent."

    show eduard shy2 at p7_2c
    voice audio.eduard_v_conjunction2b
    e "So, yeah~ Like I said a while ago… we’re actually here to ask you guys a favor…"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p7_6c
    show yoichi2 annoyed1 at p7_6c
    voice audio.yoichi_v_confused1
    yi "Huh? After all the trouble your sad excuse of a leader got us in, you’d dare to ask us a favor?"

    show eduard sad4 at p7_2c
    voice audio.eduard_v_agree2a
    e "I get that you’re all still mad about that… But we’re telling you, we’re just as disappointed..!"

    show lee sad3 at p7_1c
    voice audio.lee_v_thinking2b
    l "Taiga was distressed that we’ve spread information about Sir Goro’s photograph to all of you…"

    show eduard sad4 at p7_2c
    voice audio.eduard_v_denial2
    e "He said that we helped you bust him for that camera issue thingy!"
    e "I mean, like, we didn’t sell him out!"

    show eduard sigh1 at p7_2c
    voice audio.eduard_v_sigh2
    e "We didn’t even know what he was doing in the first place! If we did, we’d even try and cover for him..!"
    e "When he found out about that… he locked us out of our cabin… "

    show lee sigh2 at p7_1c
    voice audio.lee_v_sigh3
    l "And what hurts more is that he’s now saying we’re no longer his friends…"

    hide hunter2_camp
    hide hunter2 confused2
    show hunter_camp at p7_3c
    show hunter sad1 at p7_3c
    voice audio.hunter_v_confused1
    hu "Huh…? Why would he say something like that…?"

    show hiro confused1 at p7_7c
    voice audio.hiro_v_agree4a
    hi "Yeah… I don't get why you guys are friends with him in the first place…"

    show lee talking2 at p7_1c
    voice audio.lee_v_thinking2b
    l "You see, our leader, Taiga, wasn’t at all like this when we first engaged in companionship with him."

    show lee sad4 at p7_1d
    voice audio.lee_v_confident3b2
    l "Something about him has changed. He’s no longer the same Taiga that we’ve adored and respected..."
    l "It’s quite the complex narrative, really… It might take a while to properly explain."

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p7_6c
    show yoichi tired3 at p7_6c
    voice audio.yoichi_v_goodbye3
    yi "OKAY. BYE."

    show keitaro2 talking2 at p7_4c
    voice audio.keitaro_v_yoichi2
    k "Y-Yoichi! I think we should at least give them a bit of our time. I mean, maybe we can actually learn more about what really happened to Taiga before all this."

    show natsumi2 talking1 at p7_5c
    voice audio.natsumi_v_agree3a
    n "Yeah, there must be a reason he’s changed so much this term…"

    hide yoichi_camp
    hide yoichi tired3
    show yoichi2_camp at p7_6c
    show yoichi2 angry3 at p7_6c
    voice audio.yoichi_v_agree3b
    yi "UGH. Fine…"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p7_4c
    show keitaro talking1 at p7_4c
    voice audio.keitaro_v_dontworry1
    k "Don’t worry. We’re here to listen!"

    show eduard compassion1 at p7_2c
    e "..."

    show lee compassion1 at p7_1c
    l "..."

    show lee talking2 at p7_1c
    voice audio.lee_v_agree3d2
    l "Alright. I assume that you all have the adequate time to listen to my complete and detailed narrative."

    voice audio.lee_v_conjunction2b
    l "On the day that I arrived in this outdoor complex, I initiated to disclose all my characteristics, accolades and educational background as scheduled to me by our superior, who is named Scout—"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p7_6c
    show yoichi angry1 at p7_6c
    voice audio.yoichi_v_hey2
    yi "OKAY, WAIT! HOLD UP!"
    yi "Can’t you talk like a normal person? I can’t understand a single word you’re saying with all these mumbo jumbo words flapping out of your mouth."

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_annoyed5b
    e "Ugh… He’s always like this when he’s nervous."

    hide natsumi2_camp
    hide natsumi2 talking1
    show natsumi_camp at p7_5c
    show natsumi shy2 at p7_5c
    voice audio.natsumi_v_lee3
    n "Just relax, Lee."

    show lee surprised1 at p7_1c
    voice audio.lee_v_confused3
    l "Y-You mean talk less like an intellectual…?"

    show keitaro talking2 at p7_4c
    voice audio.keitaro_v_well1
    k "W-Well, just talk normally! No need to extend your sentences or add any unnecessary jargon. "

    show hiro annoyed2 at p7_7c
    voice audio.hiro_v_thinking1
    hi "Okay, now you’re starting to sound like him, Keitaro."

    show lee talking2 at p7_1c
    voice audio.lee_v_response2a
    l "R-Right… Okay, I will endeavor— I mean, I will try."

    show lee thinking1 at p7_1c
    voice audio.lee_v_thinking2
    l "So, umm… As I was saying, when I first arrived at this establishment, I introduced myself, like Scoutmaster Yoshi said…"
    l "I memorized and rehearsed a script before I came, and I have to say, that I presented myself quite adequately and professionally!"

    show lee relief2 at p7_1c
    voice audio.lee_v_conjunction2c
    l "Everybody applauded at my amazing introduction and awarded me for best thesis and presentation!"

    hide hiro_camp
    hide hiro annoyed2
    show hiro2_camp at p7_7c
    show hiro2 angry1 at p7_7c
    voice audio.hiro_v_wait1
    hi "Okay, wait. Now you’re just messing with us! Why the hell would you be presenting a thesis to everyone who's meeting you for the first time?!"
    hi "Aren’t those the project-thingies you’re supposed to write in school? "

    show lee confident3 at p7_1c
    voice audio.lee_v_conjunction2a
    l "I think you’ve got it confused. The word ‘thesis’ is very versatile. It generally means, 'a statement or theory that is put forward as a premise to be maintained or proved' – in layman’s terms: an argument."
    l "And I’m proving and defending myself as a candidate worthy of this camp."

    show yoichi annoyed4 at p7_6c
    voice audio.yoichi_v_annoyed5b2
    yi "I’m getting a headache… "

    show natsumi sigh2 at p7_5c
    voice audio.natsumi_v_sigh2
    n "I’m pretty confused as well…"

    show eduard angry1 at p7_2c
    voice audio.eduard_v_lee4
    e "Lee! Come on! Stop fooling around!"

    show eduard annoyed3 at p7_2c
    voice audio.eduard_v_suspicious2
    e "And that’s not what happened either! When you finished introducing yourself, everybody was just confused and quiet because nobody understood a word you said!"
    e "It’s just like now!"

    show lee angry1 at p7_1c
    voice audio.lee_v_hmph1a3
    l "Hngh! F-Fine! "
    l "I was just adding some spice to my tale since... it’s actually a very unflattering story…"

    show hiro2 sad2 at p7_7c
    voice audio.hiro_v_request5
    hi "Just talk casually so it’ll be easier for all of us, please?!"

    show lee thinking1 at p7_1c
    voice audio.lee_v_conjunction2c
    l "Well, Eduard was right about one thing… There was no applause… In fact, it was the complete opposite."
    l "After a long moment of silence, everyone just laughed at me because of all the big words I used…"

    show lee sigh2 at p7_1c
    voice audio.lee_v_sigh3
    l "With such a bad introduction, I was very much avoided and labeled as a \"nerd\". Nobody wanted to be friends with me because I was too complex."

    show lee sigh1 at p7_1c
    l "It didn't take long for people to just start calling me names and bullying me to no end."

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p7_4c
    show keitaro2 worry1 at p7_4c
    voice audio.keitaro_v_sympathy3
    k "That… sounds horrible… "

    show natsumi confused2 at p7_5c
    voice audio.natsumi_v_confused2a
    n "I don't understand. The scoutmasters managed to keep watch all over the camp. How could something like this just slip past them?"

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_request1c
    e "You wanna try and pin this on the scoutmasters? Please. This kind of thing happens everywhere, with or without them keeping an eye on things. "
    e "Even I was picked on for being too feminine…"

    hide hunter_camp
    hide hunter sad1
    show hunter2_camp at p7_3c
    show hunter2 thinking1 at p7_3c
    voice audio.hunter_v_thinking1
    hu "But how did you two end up being friends with someone like Taiga then…? "

    show lee worry2 at p7_1c
    voice audio.lee_v_conjunction2a
    l "Like we stated a while ago, Taiga wasn’t always like this."

    show lee talking2 at p7_1c
    voice audio.lee_v_conjunction1b
    l "One day, Eduard was getting picked on, like the daily routine it was…"
    l "And that’s when we met Taiga… He stood up for Eduard and fought all his bullies off!"

    show eduard laugh1 at p7_2c
    voice audio.eduard_v_celebrate1
    e "It was just such a miracle! I was gonna cry so hard until my knight in shining armor, my hero – Taiga – arrived!"

    show eduard confident2 at p7_2c
    voice audio.eduard_v_celebrate10b
    e "He came in and beat the snot out of those bullies like it was nothing!"
    e "And I’ll never forget the words that he said: “How dare you bully someone just because of who they are?!”"

    show lee talking1 at p7_1c
    voice audio.lee_v_agree2a
    l "That’s true! I was there to witness it all! My eyes were in awe at how bravely Taiga stood up for Eduard the way he did."
    l "When the bullies came for me next, I thought to myself, \"Maybe I could be like Taiga and fight back too!\""

    show lee worry2 at p7_1c
    voice audio.lee_v_but1a2
    l "But… things only ended in reverse, and they beat me up instead…"
    l "I… was devastated. Even though I believed in myself, tried to become like my hero… they all proved I was nothing close to him."

    show lee sad4 at p7_1c
    voice audio.lee_v_sigh3
    l "And that’s when Taiga approached me and gave me a tap on the shoulder… He told me I had “guts” for telling my bullies off like I did."

    show lee sad2 at p7_1c
    voice audio.lee_v_but1a4
    l "But he also told me that just barking like a dog wouldn’t get me anywhere… I needed to learn how to use my smarts to fight back!"
    l "And ever since then, he's protected me and made sure I grew as a person under his wing."

    show hunter2 confused1 at p7_3c
    voice audio.hunter_v_suspicious2
    hu "That doesn’t exactly sound like the Taiga we know…"

    show hiro2 confused1 at p7_7c
    voice audio.hiro_v_agree4a
    hi "Yeah… What the heck happened to him?!"

    show lee talking3 at p7_1c
    voice audio.lee_v_conjunction3b1
    l "Actually… When Taiga joined, he wasn’t anything like he is now…"
    l "He was kind of like you, Keitaro."

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p7_4c
    show keitaro confused3 at p7_4c
    voice audio.keitaro_v_surprised7
    k "Eh? He was like me…? What do you mean?"

    show lee talking2 at p7_1c
    voice audio.lee_v_conjunction2b
    l "Well, he was just really friendly and kind… Even cheerful most of the time!"
    l "I thought Natsumi and Yoichi would have told you this! They used to be roommates, after all!"

    hide natsumi_camp
    hide natsumi confused2
    show natsumi2_camp at p7_5c
    show natsumi2 thinking1 at p7_5c
    voice audio.natsumi_v_thinking1
    n "We did tell them what we knew about Taiga… But to be honest, I didn’t get to know Taiga well enough to understand why he’d end up doing these things…"

    show natsumi2 talking2 at p7_5c
    n "Over the last few years, I’ve only been focusing on helping the scoutmasters however I could. I didn’t really make friends with the other campers until this year."

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p7_6c
    show yoichi2 talking3 at p7_6c
    voice audio.yoichi_v_agree9a1
    yi "Yeah. It was pretty much like that for me too… except for the helping part."
    yi "It was only when Frogboy joined the camp that I started really getting to know people around me."

    show eduard relief3 at p7_2c
    voice audio.eduard_v_conjunction1a
    e "Well, you guys obviously missed out on a lot about Taiga. After he defended us from those bullies, Taiga really became our hero."
    e "But that made him some enemies too… Which led to that dreadful event last year…"

    hide keitaro_camp
    hide keitaro confused3
    show keitaro2_camp at p7_4c
    show keitaro2 sad2 at p7_4c
    voice audio.keitaro_v_well1
    k "Well… I’ve heard the story from Natsumi and Yoichi... "
    k "I remember Natsumi told us that Taiga was exposed as a cheater during last year’s event which ended up in a serious fistfight… "

    show natsumi2 confused2 at p7_5c
    voice audio.natsumi_v_confused2b
    n "I still don’t understand what Taiga’s motives were for doing that… It doesn’t make sense that he’d go that far just for our team to win that prize…"

    show yoichi2 talking1 at p7_6c
    voice audio.yoichi_v_thinking3
    yi "Well, he did have a ton of guys who hated him before that based on Four-eyes and Spaghetti-boy’s stories."

    show keitaro2 confused1 at p7_4c
    k "I really want to know what happened from Taiga’s point of view."

    show keitaro2 thinking3 at p7_4c
    voice audio.keitaro_v_thinking2
    k "It’s not fair to just listen to what one side has to say."

    show eduard talking3 at p7_2c
    voice audio.eduard_v_conjunction1a
    e "Lee and I promised Taiga that we wouldn’t let anyone know about it…but I think it would help him if you guys did."
    e "He just wants to be understood and accepted after all…"

    show hiro2 confused2 at p7_7c
    voice audio.hiro_v_thinking3a
    hi "Is there something we still don’t know about Taiga?"

    show eduard talking2 at p7_2c
    voice audio.eduard_v_conjunction3a
    e "Well… Taiga was really just a victim. At least if we’re talking about what happened last year."

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p7_5c
    show natsumi confused3 at p7_5c
    voice audio.natsumi_v_confused1b
    n "How is that so...? All of the campers were convinced of Taiga’s mishaps back then…"

    show lee thinking2 at p7_1c
    voice audio.lee_v_conjunction2a
    l "Well.. if you think about it, why did Scoutmaster Yoshi not take direct action to rebuke Taiga last year if he really was responsible for that scandal?"

    hide natsumi_camp
    hide natsumi confused3
    show natsumi2_camp at p7_5c
    show natsumi2 talking4 at p7_5c
    voice audio.natsumi_v_thinking1
    n "Now that you mention it… If Taiga really was the one making trouble in the camp, Scoutmaster Yoshi would’ve done something about him…"

    show eduard compassion2 at p7_2c
    voice audio.eduard_v_conjunction2a
    e "As I’ve said before, Taiga had made some enemies while defending Lee and I from our bullies…"
    e "And that brings us to the time of the first sports competition. Remember how the five of us were in a group, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at p7_5c
    show natsumi talking4 at p7_5c
    voice audio.natsumi_v_agree3a
    n "Yeah. We were teammates with Taiga, Yoichi, and Lee. Taiga wanted our team to win so much, but then we didn’t even get to compete because we won by default..."

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p7_6c
    show yoichi playful3 at p7_6c
    voice audio.yoichi_v_hah1
    yi "Heh. Then it turned out that the guy actually threatened and even beat up one of the members of the team we were up against. "

    show lee tired2 at p7_1c
    voice audio.lee_v_disagree3b
    l "That’s where everyone was wrong…"
    l "While it’s correct that Taiga did want to win the prize, he did not perpetrate the crimes he was accused of."

    show natsumi confused4 at p7_5c
    voice audio.natsumi_v_doubt1
    n "R-Really? But everyone was so sure it was Taiga…"

    show eduard angry3 at p7_2c
    voice audio.eduard_v_annoyed5b
    e "That’s just it! They were so mean! They convinced everyone that it was Taiga, when he didn’t do anything wrong!"
    e "Those jerks even beat up their own teammate, and made it look like Taiga was the one who did it by forcing that poor guy to lie and say it was Taiga who did it to him!"

    show hiro2 confused1 at p7_7c
    voice audio.hiro_v_doubt4
    hi "Are you sure it really wasn’t Taiga? It seems like something he would do…"

    show eduard annoyed3 at p7_2c
    voice audio.eduard_v_annoyed5b
    e "Ugh, no way! He would never hurt someone who didn’t deserve it! Back then, at least…"

    show lee angry2 at p7_1c
    voice audio.lee_v_conjunction1b
    l "Anyways! To continue our story, everyone assumed that Taiga had cheated to win, and his enemies used that as yet another excuse to physically assault Taiga."
    l "We tried to defend Taiga back then, but unfortunately, they overpowered us with their brute strength."

    hide hunter2_camp
    hide hunter2 talking3
    show hunter_camp at p7_3c
    show hunter surprised2 at p7_3c
    voice audio.hunter_v_question3a1
    hu "They attacked you both too?! That’s awful..!"

    show eduard sigh2 at p7_2c
    voice audio.eduard_v_agree6b
    e "I know, right?! And then Taiga - bless him - tried to fight back, but that just made it worse. He accidentally really hurt one of those jerks!"

    show eduard angry2 at p7_2c
    e "They deserved it, but it was too late for Taiga at that point. Sir Goro was there and, oh my god did he start flipping out!"

    show yoichi confused1 at p7_6c
    voice audio.yoichi_v_agree9c
    yi "Oh, yeah… I kinda remember the old man raging and yelling that day. It was way worse than he was at the beach, too."

    show lee talking3 at p7_1c
    voice audio.lee_v_agree1c
    l "Indeed. And to make matters worse, Sir Goro was hosting some visitors from the surrounding city, who were quick to spread the incident throughout the town."

    show eduard annoyed2 at p7_2c
    voice audio.eduard_v_sad3
    e "Before we knew it, people were leaving the camp left and right…"

    show eduard angry4 at p7_2c
    e "And then it seemed like the ones who were left blamed every bad thing that happened on Taiga! Like he was the one who messed everything up!"

    show lee sigh2 at p7_1c
    voice audio.lee_v_sigh2
    l "We would constantly discover Taiga bandaged up and beaten, his body covered in marks and wounds.... "

    show lee sad3 at p7_1c
    l "We were certain that those bullies were assaulting him clandestinely, but he refused to allow us to inform the scoutmasters..."

    hide hunter_camp
    hide hunter surprised2
    show hunter2_camp at p7_3c
    show hunter2 sad6 at p7_3c
    voice audio.hunter_v_sad3
    hu "Poor Taiga… I had no idea that had all happened…"

    show keitaro2 thinking2 at p7_4c
    voice audio.keitaro_v_sympathy2
    k "Did nobody do anything to help him…?"

    show lee tired4 at p7_1c
    voice audio.lee_v_sad3a2
    l "Unfortunately, these antagonists were quite clever. They were rarely present at the same time as the scoutmasters, and therefore were never caught."
    l "One time, finally, when we were attacked alongside Taiga, Scoutmaster Yoshinori was able to finally witness the assault."

    show lee talking3 at p7_1c
    voice audio.lee_v_thinking2
    l "He immediately evicted the perpetrators, and apologized to Taiga for believing him to have committed the prior crimes."

    hide hunter2_camp
    hide hunter2 sad6
    show hunter_camp at p7_3c
    show hunter surprised3 at p7_3c
    voice audio.hunter_v_surprised1
    hu "So that’s why Scoutmaster Yoshi is so lenient with Taiga… He knew the truth?"

    show eduard talking2 at p7_2c
    voice audio.eduard_v_agree2b
    e "Yeah! We were there when he encouraged Taiga to get up and move past his bullies. Scoutmaster Yoshi saw that Taiga sincerely wanted to be a better person…"

    show lee talking1 at p7_1c
    voice audio.lee_v_conjunction2c
    l "It seemed that Scoutmaster Yoshinori would not allow Taiga to continue staying in the camp."
    l "He even forbade him from joining again at first, in order to spare him from the threat of the aggressors for his own good."

    show eduard sigh1 at p7_2c
    voice audio.eduard_v_agree5b
    e "But Taiga begged Scoutmaster Yoshi for one more chance, begging to let him enlist again for the next summer…"

    show lee compassion1 at p7_1c
    voice audio.lee_v_compassion2b
    l "We promised to come with him and help however we could…"

    show eduard sigh2 at p7_2c
    voice audio.eduard_v_sigh2
    e "I thought this year would be different, and Taiga would get a fresh start, but things turned out so differently… Taiga’s behavior started to change, and he became how he is now…"
    e "And now, seeing Taiga like this… We couldn’t help but worry about him…"

    show eduard worry1 at p7_2c
    voice audio.eduard_v_scared5
    e "I’m afraid that now that he’s pushed even Lee and I away, he might do something stupid to hurt himself..!"
    e "No matter what we say, he just won’t listen to us."

    show eduard sad2 at p7_2c
    voice audio.eduard_v_request1b
    e "I know it's selfish to ask you for help, especially after all the harm Taiga has caused you and your friends... But we don't know who else to turn to…"
    e "We’re hoping that you can talk some sense into Taiga… "

    show lee sad2 at p7_1c
    voice audio.lee_v_thinking3a5
    l "We genuinely just want to get along with everyone else too… We’re tired of going along with Taiga’s whims. We don’t want him to destroy himself and let everyone hate him like this…"

    show eduard thinking1 at p7_2c
    voice audio.eduard_v_thinking2a
    e "He’s our dear friend, and I’m sure all of you can understand how it feels to see a friend struggling this hard…"

    show keitaro2 sad2 at p7_4c
    voice audio.keitaro_v_compassion7
    k "I understand... But as much as I want to help Taiga, I’m not sure if there’s anything I can do…"
    k "He hates me so much… I’m afraid he won’t listen, or worse, he’ll try and do something to hurt me too…"

    show eduard sigh1 at p7_2c
    voice audio.eduard_v_agree1d
    e "I can totally get that… After all the things he did and said to you, it’s only natural you’d feel that way after all…"

    show lee talking1 at p7_1c
    voice audio.lee_v_but1a3
    l "But when we were informed that Taiga’s expulsion was lifted due to your request, we knew you sought to aid Taiga as much as we do!"

    show keitaro2 thinking1 at p7_4c
    voice audio.keitaro_v_thinking4b
    k "If somebody had tried to understand Taiga after last year’s incident, he wouldn’t be the way he is now…"
    k "I think Taiga enrolled at Camp Buddy again for a reason… Maybe he wanted to redeem himself and hoped everyone would accept him… But he just doesn’t know how to make it happen…"

    show lee shy2 at p7_1c
    voice audio.lee_v_apology3
    l "We were really wrong from the start to have judged you so negatively!"

    show hiro2 annoyed4 at p7_7c
    voice audio.hiro_v_confused1
    hi "I’m not sure about all of this… "

    show eduard relief4 at p7_2c
    voice audio.eduard_v_agree4a
    e "T-That’s okay. We can wait...! For now, we’ll be patient and let Taiga have time to think about what he’s done too..!"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p7_4c
    show keitaro compassion1 at p7_4c
    voice audio.keitaro_v_dontworry1
    k "I’m sure he’ll realize one day that all of us still care for him, despite everything he’s done!"

    show eduard compassion4 at p7_2c
    voice audio.eduard_v_celebrate6b
    e "How I wish that would happen!"

    show lee talking1 at p7_1c
    voice audio.lee_v_gratitude2
    l "Thank you for hearing our concerns, Keitaro. We apologize for imposing on you!"

    show keitaro compassion3 at p7_4c
    voice audio.keitaro_v_compassion9
    k "It’s alright, Eduard, Lee. I’m glad that you both trusted us with this."

    show eduard talking2 at p7_2c
    voice audio.eduard_v_conjunction1c
    e "Well, we better get going now before Taiga actually sees us hanging out with you."
    e "He might get the wrong idea again…"

    show lee talking1 at p7_1c
    voice audio.lee_v_agree2a
    l "I agree… Thank you for listening, everyone."

    hide lee_camp
    hide lee talking1
    hide eduard_camp
    hide eduard talking2
    with dissolve

    show hunter_camp at p5_1
    show hunter normal1 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal2 at p5_3
    show yoichi_camp at p5_4
    show yoichi confused1 at p5_4
    show hiro2_camp at p5_5
    show hiro2 normal2 at p5_5
    with move

    voice audio.yoichi_v_doubt2
    yi "What the hell just happened with those two…?"

    hide natsumi_camp
    hide natsumi normal2
    show natsumi2_camp at p5_3
    show natsumi2 surprised2 at p5_3
    voice audio.natsumi_v_agree8d
    n "Yeah...! To think that Eduard and Lee would approach us for help!"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p5_1
    show hunter2 thinking1 at p5_1
    voice audio.hunter_v_thinking1
    hu "I guess they finally figured things out… I just wish they had realized this stuff sooner so things wouldn’t be so messed up in the first place."

    hide hiro2_camp
    hide hiro2 normal2
    show hiro_camp at p5_5
    show hiro talking1 at p5_5
    voice audio.hiro_v_but1d1
    hi "But that still doesn’t change the fact that Taiga has caused so many problems for all of us!"

    hide natsumi2_camp
    hide natsumi2 surprised2
    show natsumi_camp at p5_3
    show natsumi sad2 at p5_3
    voice audio.natsumi_v_compassion7a
    n "That’s over now, Hiro. No one is going to be kicked out of the camp! Besides, isn’t this what Keitaro wanted for all of us?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree3
    k "You’re right, Natsumi! We’re finally starting to really get along with everyone! All that’s left is Taiga! "

    show keitaro grin1 at p5_2
    k "I guess it’s worth a shot if it means we can all have fun together for the rest of the summer!"

    show hiro confused1 at p5_5
    voice audio.hiro_v_sooo4
    hi "So? What’s the plan? Are you gonna go over there and tell Taiga off? "

    show keitaro thinking2 at p5_2
    voice audio.keitaro_v_thinking1
    k "I don’t think so… storming over there and talking to him right off the bat won’t solve anything…"
    k "And with Taiga locking Eduard and Lee out like that... I don’t think he’s even ready to talk with anyone, right now."

    show keitaro thinking2 at p5_2
    voice audio.keitaro_v_thinking5a
    k "I’ll just lay low for a while and let things be. I’ll talk to Taiga the next time I get the chance."
    k "Although… I don’t even know what to talk to him about. I might need a little bit of time to try to understand what’s going on first."

    show natsumi talking3 at p5_3
    voice audio.natsumi_v_agree5a
    n "If that’s what you think is best, then it’s probably what we should do for now."

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree2
    k "Yeah. That and finish our food, so we can just enjoy the rest of the day."

    show hiro confused1 at p5_5
    voice audio.hiro_v_well2
    hi "Well, I’m already done with mine. What else do you guys wanna do today? "

    hide natsumi_camp
    hide natsumi talking3
    show natsumi2_camp at p5_3
    show natsumi2 talking2 at p5_3
    voice audio.natsumi_v_hmm1
    n "Hmm… I don’t think the scoutmasters have anything planned for us today."
    n "I guess today is just gonna be our free day. We can do what we want for now."

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p5_1
    show hunter talking2 at p5_1
    voice audio.hunter_v_conjunction1b3
    hu "If that’s the case, maybe I’ll just go ahead and sketch a piece outside. Today’s a nice day for landscape drawing."

    hide hiro_camp
    hide hiro confused1
    show hiro2_camp at p5_5
    show hiro2 confused1 at p5_5
    voice audio.hiro_v_thinking1
    hi "Hmm… then I guess I’ll just help Bro-Aiden wash the dishes…"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_5
    show hiro talking2 at p5_5
    voice audio.hiro_v_yoichi2
    hi "Wanna join me, Wolfboy? Maybe you can be useful for once."

    show yoichi playful3 at p5_4
    voice audio.yoichi_v_hah2
    yi "Hah! No thanks! I’ve got better things to do with my time!"

    show hiro annoyed2 at p5_5
    voice audio.hiro_v_boastful3a
    hi "Like what? Roll in the mud?"

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_rage3
    yi "Shut up, Torch-head! "

    show hunter smile1 at p5_1
    voice audio.hunter_v_yoichi5
    hu "Yoichi, do you want to relax with me while I sketch? If you feel like it, I mean."

    show yoichi annoyed1 at p5_4
    voice audio.yoichi_v_bored1c
    yi "Huh?! That sounds way boring!"
    yi "And why the hell are you inviting me too, Twinkerbell? Do I look like a playdate to you?"

    show hunter talking2 at p5_1
    voice audio.hunter_v_conjunction4b1
    hu "W-Well, I just thought, with everyone else busy, you might be free for it."

    show yoichi annoyed1 at p5_4
    voice audio.yoichi_v_annoyed2
    yi "Psh! I’ve got my own stuff to do! So, if you’re all done yapping, I’m heading out! "

    show yoichi talking3 at p5_4
    voice audio.yoichi_v_goodbye1
    yi "Catch you losers later! "

    hide yoichi_camp
    hide yoichi talking3
    with dissolve

    show hiro angry3 at p5_5
    voice audio.hiro_v_ugh2
    hi "Ugh, why did I expect any different from him?"

    show hiro talking2 at p5_5
    voice audio.hiro_v_conjunction2a
    hi "Anyway, I’ll go ahead too! Bro-Aiden is probably in a pinch back at the kitchen by now."

    show hiro laugh1 at p5_5
    voice audio.hiro_v_goodbye1
    hi "See you guys later! "

    hide hiro_camp
    hide hiro laugh1
    with dissolve

    show hunter talking2 at p5_1
    voice audio.hunter_v_err1a
    hu "I’ll be on my way now as well, guys."

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p5_1
    show hunter2 shy3 at p5_1
    voice audio.hunter_v_apology6a3
    hu "A-And I’m sorry about what happened earlier! I swear I didn’t tell anyone about it."

    show natsumi2 compassion1 at p5_3
    voice audio.natsumi_v_agree4a
    n "A-Ahh, it’s okay, Hunter, really. "

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p5_2
    show keitaro2 talking1 at p5_2
    voice audio.keitaro_v_agree2
    k "Y-Yeah, we were just helping each other change because of how tired we were last night, is all."

    show hunter2 shy1 at p5_1
    voice audio.hunter_v_agree2a
    hu "Oh, s-sure."

    hide hunter2_camp
    hide hunter2 shy1
    show hunter_camp at p5_1
    show hunter smile1 at p5_1
    voice audio.hunter_v_goodbye2
    hu "Either way, I’ll head out for now. Bye guys! "

    hide hunter_camp
    hide hunter smile1
    with dissolve

    show keitaro2_camp at left2
    show keitaro2 normal1 at left2
    show natsumi2_camp at right2
    show natsumi2 normal1 at right2
    with move

    hide natsumi2_camp
    hide natsumi2 normal1
    show natsumi_camp at right2
    show natsumi smile1 at right2
    voice audio.natsumi_v_unsure1d
    n "Well, I guess it’s just the two of us again, huh Keitaro?"

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_agree4b
    k "Yeah…"

    hide natsumi_camp
    hide natsumi smile1
    show natsumi2_camp at right2
    show natsumi2 confused2 at right2
    voice audio.natsumi_v_keitaroalright1
    n "Hmm? Are you okay, Keitaro?"

    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah, yeah… I was just thinking about what Eduard and Lee told us."
    k "Taiga really was so misunderstood before… It really changed him from who he was then."

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at right2
    show natsumi sad1 at right2
    voice audio.natsumi_v_denial3a
    n "Well, there’s really nothing we can do about it right now. Taiga’s closed his doors to everyone, just like you said."

    show natsumi grin1 at right2
    voice audio.natsumi_v_conjunction4
    n "We have this whole day free to ourselves! We can do anything you want, Keitaro! You know, to get things off your mind!"

    $ shuffle_menu()
    $ working = False
    menu:
        n "We have this whole day free to ourselves! We can do anything you want, Keitaro! You know, to get things off your mind!{fast}"
        "Anything with you.":
            $ working = True
            $ score_natsumi += 1
            hide keitaro2_camp
            hide keitaro2 awkward2
            show keitaro_camp at left2
            show keitaro compassion1 at left2
            voice audio.keitaro_v_well1
            k "Well, I don’t mind doing anything as long as it’s with you, Natsumi."

            show keitaro talking1 at left2
            voice audio.keitaro_v_unsure1
            k "Maybe we can just continue with your daily routine! "

            show natsumi surprised1 at right2
            voice audio.natsumi_v_surprised1
            n "Oh! I know you’ll be really surprised about this… but I actually stopped following my daily checklist!"
            n "I figured I should just enjoy my time here without being so strict and doing whatever comes to mind, just like you taught me!"

            show keitaro amazed1 at left2
            voice audio.keitaro_v_amazed2
            k "Whoa, Natsumi! I can’t believe you really did that…!"

            show natsumi talking1 at right2
            voice audio.natsumi_v_agree4a
            n "Of course! I want to show you guys I’m really listening to your advice~!"

            show natsumi talking2 at right2
            voice audio.natsumi_v_but4
            n "But if you’re really curious about my schedule, we could follow it today. We don’t really have anything to do right now anyway! Haha!"

            show keitaro excited1 at left2
            voice audio.keitaro_v_excited4c
            k "S-Sure, Natsumi! That sounds good!"
            k "What do you usually do around this time? "

            hide natsumi_camp
            hide natsumi talking2
            show natsumi2_camp at right2
            show natsumi2 thinking1 at right2
            voice audio.natsumi_v_unsure1d
            n "Well, I usually pass by the camp garden to water the plants and check them for pests."
            n "Sometimes, I plow the land to plant some seedlings too!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_rush1
            k "Then let’s go do that, Natsumi!"

            hide natsumi2_camp
            hide natsumi2 thinking1
            show natsumi_camp at right2
            show natsumi confused1 at right2
            voice audio.natsumi_v_unsure3
            n "A-Are you sure, Keitaro? That can get really tiring to do!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree2
            k "I don’t mind, Natsumi! "

            show natsumi laugh2 at right2
            voice audio.natsumi_v_laugh2
            n "Haha, alright then, Keitaro."

            show natsumi grin1 at right2
            n "Let’s drop by the shed and get some tools for gardening!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_campfence_day with fade
            $ location = location_campsite
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound birds loop
            play music summer_beetle loop

            show natsumi_camp at left2
            show natsumi relief4 at left2
            show keitaro_camp at right2
            show keitaro thinking2 at right2
            voice audio.natsumi_v_relief2
            n "Whew! I just finished rooting out the weeds over here! This should be ready for ploughing!"

            show natsumi talking2 at left2
            voice audio.natsumi_v_keitaro2
            n "Keitaro, can you hand me that rake over there?"

            hide keitaro_camp
            hide keitaro normal1
            show keitaro2_camp at right2
            show keitaro2 thinking1 at right2
            k "..."

            hide natsumi_camp
            hide natsumi talking2
            show natsumi2_camp at left2
            show natsumi2 confused1 at left2
            voice audio.natsumi_v_question1
            n "Hmm…?"

            show natsumi2_camp at center
            show natsumi2 confused2 at center
            with move

            voice audio.natsumi_v_compassion4
            n "Everything alright over here, Keitaro?"

            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at right2
            show keitaro surprised1 at right2
            voice audio.keitaro_v_oh3
            k "O-Oh! Natsumi! Yes?"

            hide natsumi2_camp
            hide natsumi2 confused2
            show natsumi_camp at center
            show natsumi thinking1 at center
            voice audio.natsumi_v_thinking2a
            n "You seem to be spacing out a little. Are you okay?"
            n "If you’re exhausted, we can take a break!"

            show keitaro panic2 at right2
            voice audio.keitaro_v_surprised2
            k "A-Ah! No, not at all, Natsumi…! I was just thinking about something…!"

            hide natsumi_camp
            hide natsumi thinking1
            show natsumi2_camp at center
            show natsumi2 thinking1 at center
            voice audio.natsumi_v_thinking3a
            n "…Is this about Taiga again?"

            show keitaro awkward1 at right2
            k "...!"

            show natsumi2 sigh1 at center
            voice audio.natsumi_v_sigh2
            n "I suppose I was expecting this."

            hide keitaro_camp
            hide keitaro awkward1
            show keitaro2_camp at right2
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_apology2
            k "A-Ah, I’m sorry, Natsumi. I know I’m not supposed to…"

            show natsumi2 talking2 at center
            voice audio.natsumi_v_keitaro5
            n "You know, Keitaro, you’ve always been selfless. It’s no surprise you’re still thinking about that."

            show natsumi2 sad1 at center

            n "But try not to keep it all bottled up, okay? You can always tell me what’s on your mind."
            n "I’m right here for that."

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_well1
            k "I… I guess I’m just a little pressured by Eduard and Lee counting on me to talk to Taiga…"
            k "I’m still trying to figure out how I should even approach him and what to say…"

            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at right2
            show keitaro sad2 at right2
            voice audio.keitaro_v_thinking4a
            k "Hearing his story, I couldn’t help but feel bad for how things turned out for him."
            k "I know he’s done a lot of wrong things, but they’re all just probably because of his pent-up anger over what happened last year."

            show natsumi2 thinking1 at center
            voice audio.natsumi_v_thinking3a
            n "Hmm… I understand… but remember, Keitaro, you can only do so much for him…"

            hide natsumi2_camp
            hide natsumi2 thinking1
            show natsumi_camp at center
            show natsumi sad1 at center
            voice audio.natsumi_v_denial3a
            n "I mean… you’ve only got out of trouble yesterday because of what he’s done."
            n "I think it’s only fair that Taiga reflect over the things he’s done."

            show natsumi talking2 at center
            voice audio.natsumi_v_conjunction8c
            n "We should give him all the time and space he can get. Anything too rash might just aggravate him even more."

            hide keitaro_camp
            hide keitaro sad2
            show keitaro2_camp at right2
            show keitaro2 sigh2 at right2
            voice audio.keitaro_v_sigh3
            k "*sigh* You’re right, Natsumi. Sorry for making you worry. This was supposed to be our time together."

            show natsumi talking1 at center
            voice audio.natsumi_v_dontworry1
            n "Don’t worry, Keitaro! I’m actually really happy you told me about this! It makes me feel that you trust me enough with whatever you’re going through."

            hide keitaro2_camp
            hide keitaro2 sigh2
            show keitaro_camp at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_gratitude3a
            k "Thank you for listening, Natsumi!"

            show natsumi laugh3 at center
            voice audio.natsumi_v_agree5a
            n "Now, let’s finish up here, shall we? "

            show keitaro talking1 at right2
            voice audio.keitaro_v_agree3
            k "Right!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            k "{i}Natsumi and I finished up planting some seedlings all over the garden to grow.{/i}"
            k "{i}Then we packed all of the tools and moved everything back into the shed, deciding to call it a day. {/i}"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ time_transition_day_to_sunset()

            scene bg_shed_day with fade
            $ location = location_shed
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop

            show natsumi_camp at left2
            show natsumi normal1 at left2
            show keitaro_camp at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_agree5a
            k "There we go! All stacked~"

            show natsumi relief4 at left2
            voice audio.natsumi_v_relief2
            n "Whew, we managed to make the whole day productive in the end! That always feels great! "

            show keitaro smile1 at right2
            voice audio.keitaro_v_agree2
            k "Yeah, it was really fun gardening with you, Natsumi. "

            show natsumi talking2 at left2
            voice audio.natsumi_v_but4
            n "But we did get all dirty. Maybe we should head back and take a bath? I can give you a sponge bath to relax, if you’d like, Keitaro. "

            show keitaro surprised1 at right2
            voice audio.keitaro_v_oh3
            k "Ooh! That sounds really nice! Thank you, Natsumi! "

            show natsumi talking1 at left2
            voice audio.natsumi_v_agree5a
            n "Alright, then! Let’s go! "
        "Help with chores." if sidequest_aiden == False:
            $ working = True
            $ sidequest_aiden = True
            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm... well, we could help Sir Aiden with some of his chores, Natsumi."

            hide natsumi_camp
            hide natsumi grin1
            show natsumi2_camp at right2
            show natsumi2 confused2 at right2
            voice audio.natsumi_v_confused3a
            n "E-Eh? Are you sure, Keitaro…? You know we can relax if you want to."

            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_compassion10
            k "It's fine, Natsumi. Besides, we've got nothing else to do today; we might as well use this time to help out around the camp."

            hide natsumi2_camp
            hide natsumi2 confused2
            show natsumi_camp at right2
            show natsumi compassion5 at right2
            voice audio.natsumi_v_laugh2
            n "Hahaha! Keitaro, you're starting to sound a little like me when I talk about chores now."

            show natsumi talking1 at right2
            voice audio.natsumi_v_agree5a
            n "But sure, I don’t mind doing chores for today."
            n "Sir Aiden should be in the kitchen. "

            show keitaro excited1 at left2
            voice audio.keitaro_v_rush2
            k "Alright, Natsumi! Let's go!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_kitchen_day with fade
            $ location = location_kitchen
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop

            show keitaro_camp at p4_1
            show keitaro normal1 at p4_1
            show natsumi_camp at p4_2
            show natsumi talking1 at p4_2
            show aiden_camp at p4_3
            show aiden normal1 at p4_3
            show hiro_camp at p4_4
            show hiro normal1 at p4_4
            voice audio.natsumi_v_greeting5c
            n "Good afternoon, Sir Aiden, Hiro!"

            show aiden talking1 at p4_3
            voice audio.aiden_v_greeting2
            a "Oh, hey there! What are you guys up to?"

            show hiro laugh2 at p4_4
            voice audio.hiro_v_laugh2
            hi "Haha, you guys looking for some dessert or something?"

            show keitaro talking2 at p4_1
            voice audio.keitaro_v_conjunction2b
            k "Ah, actually sir, we wanted to help you with the cleanup!"

            show aiden talking2 at p4_3
            voice audio.aiden_v_conjunction2a
            a "Well, that’s really nice, you guys! But I think Hiro and I got this. "

            show hiro angry1 at p4_4
            voice audio.hiro_v_aiden8
            hi "But bro, we could really use the help! There's tons of dishes that need washing, and we’ve still got the whole mess hall to clean up!"

            show aiden thinking1 at p4_3
            voice audio.aiden_v_thinking1
            a "Hmm... And I guess I’ve still got dinner to prep too!"

            show aiden wink1 at p4_3
            voice audio.aiden_v_agree3o
            a "Alright, boys. I'll take you up on your offer!"

            show hiro amazed1 at p4_4
            voice audio.hiro_v_awesome2
            hi "Awesome! I'll get cleaning in the mess hall then!"

            show hiro talking2 at p4_4
            voice audio.hiro_v_goodbye1
            hi "See ya, guys!"

            hide hiro_camp
            hide hiro talking2
            with dissolve

            show keitaro_camp at left
            show keitaro normal1 at left
            show natsumi_camp at center
            show natsumi thinking1 at center
            show aiden_camp at right
            show aiden normal1 at right
            with move

            voice audio.natsumi_v_thinking3a
            n "Where do we start, Sir Aiden?"

            hide aiden_camp
            hide aiden normal1
            show aiden2_camp at right
            show aiden2 talking2 at right
            voice audio.aiden_v_surprised2a
            a "Oh, you guys can take care of the dishes, while I do some prepwork for tonight’s dinner~!"

            show natsumi talking1 at center
            voice audio.natsumi_v_agree2a
            n "Roger that!"

            show aiden2 laugh1 at right
            voice audio.aiden_v_laugh2
            a "Haha, just when I thought you were learning to relax, you’re running around doing everybody's chores again, Natsumi! "

            show natsumi talking2 at center
            voice audio.natsumi_v_conjunction2
            n "O-Oh, actually, sir, it was Keitaro's idea to come see what we could do."

            show keitaro thinking2 at left
            voice audio.keitaro_v_thinking2
            k "And we didn’t have anything else planned, so we thought we'd help you out, sir!"

            hide aiden2_camp
            hide aiden2 laugh1
            show aiden_camp at right
            show aiden surprised1 at right
            voice audio.aiden_v_impressed2
            a "Wow, Keitaro! Who'd have known? Guess you guys really are rubbing off on each other, huh?"

            show natsumi confused1 at center
            show keitaro awkward1 at left
            show natsumi_sweat1 at center
            voice audio.natsumi_v_question3a
            n "W-What? Sir, how did you know? Did you see us on top of each other at the pier?"

            hide keitaro_camp
            hide keitaro awkward1
            show keitaro2_camp at left
            show keitaro2 worry1 at left
            voice audio.keitaro_v_natsumi1
            k "Natsumi! Keep it down! T-That's not what Sir Aiden meant- "

            show aiden playful2 at right
            voice audio.aiden_v_impressed3b
            a "Oho~ So, that's what's been goin’ on between you two, eh~? No wonder you two are always stickin’ around each other."

            show keitaro2 worry2 at left
            voice audio.keitaro_v_aah2
            k "A-Ah! N-No, sir! It’s not what you think! Natsumi was just-"

            show aiden playful3 at right
            voice audio.aiden_v_scheming2
            a "I always knew something clicked between you two. But then again, it's pretty normal to do that kind of stuff, anyway."
            a "And from the looks of it, I bet Natsumi here is the one who’s always in charge, if you know what I mean~!"

            hide keitaro2_camp
            hide keitaro2 worry2
            show keitaro_camp_blush1 at left
            show keitaro panic1 at left
            voice audio.keitaro_v_panic1
            k "Wah! Sir Aiden…!"

            hide natsumi_camp
            hide natsumi_sweat1
            hide natsumi confused1
            show natsumi2_camp at center
            show natsumi2 confused1 at center
            voice audio.natsumi_v_thinking3a
            n "Say, Sir Aiden. Since you said the kind of stuff we've been doing is natural, does that mean you’re doing it with someone special too?"

            show aiden surprised1 at right
            voice audio.aiden_v_amazed3b
            a "Whoa there! Why am I in the hot seat now? That kind of topic is off limits! "

            hide keitaro_camp_blush1
            hide keitaro panic1
            show keitaro2_camp_blush1 at left
            show keitaro2 sigh2 at left
            voice audio.keitaro_v_sigh2
            k "*sigh*"

            hide natsumi2_camp
            hide natsumi2 confused1
            show natsumi_camp at center
            show natsumi surprised1 at center
            voice audio.natsumi_v_surprised1
            n "Oh, Keitaro! You’re so red! I didn’t mean to embarrass you."

            show aiden relief2 at right
            voice audio.aiden_v_rush3e
            a "Don’t be shy, Keitaro! We’re just having some fun, man-to-man talk!"
            a "Plus, doing stuff like that can’t really be helped, haha! "

            hide aiden_camp
            hide aiden relief2
            show aiden2_camp at right
            show aiden2 thinking5 at right
            voice audio.aiden_v_thinking3a
            a "Natsumi's totally the perfect, nice guy type with a jock bod, and Keitaro's our adorable crowdpleaser, after all."
            a "You guys are a total match! "

            show natsumi laugh3 at center
            voice audio.natsumi_v_agree3b
            n "Well, you're right about Keitaro, sir! He really is adorable!"
            n "Not to mention, he’s the nicest guy here in camp too!"

            show keitaro2 shy1 at left
            voice audio.keitaro_v_mnn1a
            k "Nnn… "

            hide aiden2_camp
            hide aiden2 thinking5
            show aiden_camp at right
            show aiden talking1 at right
            voice audio.aiden_v_agree5d
            a "Oh, yeah! I even heard you convinced Gramps and Yoshi into letting Taiga stay when he was gonna get kicked out last night."

            hide keitaro2_camp_blush1
            hide keitaro2 shy1
            show keitaro_camp at left
            show keitaro awkward1 at left
            k "...!"

            hide natsumi_camp
            hide natsumi laugh3
            show natsumi2_camp at center
            show natsumi2 awkward1 at center
            voice audio.natsumi_v_aiden2
            n "Ah…! Sir Aiden, I don’t think you should-"

            show aiden confused2 at right
            voice audio.aiden_v_confused2a
            a "Eh? Did I say something wrong?"

            hide keitaro_camp
            hide keitaro surprised3
            show keitaro2_camp at left
            show keitaro2 worry1 at left
            voice audio.keitaro_v_aah2
            k "Ah… N-No, Sir Aiden. It’s just I’m a little worried about how everything turned out after last night…"

            voice audio.aiden_v_question1
            a "Huh? Shouldn’t you be celebrating now that you’re gonna be staying here at camp with us? Your friends even proved Taiga was the one who framed you!"

            show keitaro2 worry2 at left
            voice audio.keitaro_v_but1
            k "But that's exactly what I'm worried about, sir. Taiga must be really upset by now. I think he needs someone to talk to..."

            show aiden talking5 at right
            voice audio.aiden_v_wait2
            a "Whoa, whoa, whoa. First off, I think you've done a lot for him already, Keitaro."
            a "I mean… you just got out of trouble yourself, right?"

            show keitaro2 talking2 at left
            voice audio.keitaro_v_yessir1b
            k "Y-Yes, sir…"

            show aiden thinking1 at right
            voice audio.aiden_v_thinking1
            a "Second, Taiga should spend some time thinking about what he’s done too. "
            a "You know how that guy can be. If anyone tried to talk to him right now, he’d be too stubborn to admit anything and just lash out."

            show aiden talking4 at right
            voice audio.aiden_v_conjunction2a
            a "But even if that’s the case, it doesn’t mean the guy won’t learn. I bet he just needs some more time and space to let things settle down right now."
            a "And then the last thing… you should learn to give yourself a break from all this too!"

            show aiden talking1 at right
            voice audio.aiden_v_compliment1c
            a "You’ve done hella great already, Keitaro~! Pat yourself on the back and take some time to let things go back to normal!"

            show keitaro2 compassion1 at left
            voice audio.keitaro_v_yessir1a
            k "Ah... You’re right, sir…! I’m sorry for worrying so much about it…"

            show aiden grin1 at right
            voice audio.aiden_v_response1
            a "No problem, dude! I get that you’re the type of guy who just cares a lot about the people around you."

            show aiden laugh1 at right
            voice audio.aiden_v_laugh2
            a "Haha, how’d our topic even get there? One minute we’re talking about getting it on, and the next we’re suddenly all serious and stuff! "

            hide keitaro2_camp
            hide keitaro2 compassion1
            show keitaro_camp at left
            show keitaro amazed1 at left
            voice audio.keitaro_v_gratitude2
            k "But really, sir! Thanks for the advice! I’ll make sure to enjoy the rest of the day with Natsumi and everyone for now!"

            show hiro2_camp at p9_9
            show hiro2 awkward3 at p9_9
            with dissolve

            voice audio.hiro_v_thinking2a
            hi "You guys! We got a bit of trouble!"
            hi "I accidentally tipped the cleaning bucket and spilled it all over the mess hall!"

            hide hiro2_camp
            hide hiro2 awkward3
            with moveoutright

            show aiden laugh1 at right
            voice audio.aiden_v_laugh3a
            a "Hahaha! I guess my clumsy side’s rubbed off on Hiro a lot too! "

            show keitaro talking1 at left
            voice audio.keitaro_v_goro2
            k "We can help him out with that, Sir Aiden!"

            show natsumi2 talking1 at center
            voice audio.natsumi_v_agree3a
            n "That's right, sir! Leave it to us!"

            show aiden talking1 at right
            voice audio.aiden_v_agree3d
            a "Alright, boys! I’m counting on you! I’ll just be here finishing my prepwork!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            k "{i}Natsumi and I then headed to the mess hall to help Hiro mop up the floor and clean up all the tables.{/i}"
            k "{i}Once we were done, we continued to help Sir Aiden with all his kitchen duties.{/i}"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ time_transition_day_to_sunset()

            scene bg_kitchen_sunset with fade
            $ location = location_kitchen
            show screen location
            show screen timeline
            show screen quick_menu
            play music time_to_get_some_rest loop

            show keitaro_camp at p4_1
            show keitaro relief4 at p4_1
            show natsumi_camp at p4_2
            show natsumi normal1 at p4_2
            show aiden_camp at p4_3
            show aiden normal1 at p4_3
            show hiro_camp at p4_4
            show hiro normal1 at p4_4
            voice audio.keitaro_v_relief2
            k "Phew! Now I know just how hot it really gets in the kitchen!"

            show natsumi talking1 at p4_2
            voice audio.natsumi_v_agree3a
            n "Yeah, I’m all sweaty now, haha!"

            show aiden laugh1 at p4_3
            voice audio.aiden_v_laugh2
            a "Haha, well you two can go ahead! Hiro and I can take it from here."

            show hiro talking2 at p4_4
            voice audio.hiro_v_agree4e
            hi "Yeah! You two look like you could use a shower!"

            show natsumi thinking2 at p4_2
            voice audio.natsumi_v_thinking2a
            n "That sounds like a good idea, Hiro! Should we go take one together, Keitaro?"

            hide aiden_camp
            hide aiden laugh1
            show aiden2_camp at p4_3
            show aiden2 laugh2 at p4_3
            voice audio.aiden_v_scheming2
            a "Oho~ Showering together now, eh? "

            show hiro panic1 at p4_4
            voice audio.hiro_v_panic3
            hi "Wha-! Not you too, Bro-Aiden!"

            hide aiden2_camp
            hide aiden2 laugh2
            show aiden_camp at p4_3
            show aiden talking2 at p4_3
            voice audio.aiden_v_conjunction2a
            a "Well, thanks for all the help with the prepwork and cleanup, Keitaro and Natsumi!"

            show keitaro compassion1 at p4_1
            voice audio.keitaro_v_compassion10
            k "It's no problem, sir…!"

            show natsumi talking1 at p4_2

            n "Should we head out now, Keitaro?"

            show keitaro talking1 at p4_1
            voice audio.keitaro_v_rush2
            k "Yup! Let's go, Natsumi!"
        "Try to be productive." if sidequest_yoshinori == False:
            $ working = True
            $ sidequest_yoshinori = True
            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm… Maybe we can ask Scoutmaster Yoshi if there are any tasks that need to be done this afternoon?"

            hide natsumi_camp
            hide natsumi grin1
            show natsumi2_camp at right2
            show natsumi2 confused2 at right2
            voice audio.natsumi_v_unsure3
            n "E-Eh? Are you sure, Keitaro…? You know we can relax if you want to."

            show keitaro2 worry2 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah, well, I know I’m going to keep thinking about Taiga if I don’t do something to get my mind off of him…"
            k "I figured if we’re doing something to distract me, I can at least make sure it's productive!"

            hide natsumi2_camp
            hide natsumi2 confused2
            show natsumi_camp at right2
            show natsumi laugh1 at right2
            voice audio.natsumi_v_laugh2
            n "Haha, I never thought I’d be the one questioning doing chores, but sure, I don’t mind!"
            n "Scoutmaster Yoshi should be in the office this time of day, so let’s go and ask him there!"

            hide keitaro2_camp
            hide keitaro2 worry2
            show keitaro_camp at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_okay1
            k "Okay, Natsumi!"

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
            play music warm_touch loop

            show yoshinori_camp at left
            show yoshinori normal1 at left
            show natsumi_camp at center
            show natsumi talking1 at center
            show keitaro_camp at right
            show keitaro normal1 at right
            voice audio.natsumi_v_greeting5c
            n "Good afternoon, Scoutmaster Yoshi!"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_greeting3a
            yo "Ah, good afternoon, Natsumi, Keitaro! What brings you guys to the office?"

            show natsumi talking2 at center
            voice audio.natsumi_v_unsure2
            n "Well, Keitaro and I were actually wondering if there's something we could do to help you out today while we've got some free time. "
            n "You do look a little busy, sir. "

            show yoshinori talking1 at left
            voice audio.yoshinori_v_agree4a
            yo "Oh, I suppose I am. "

            show yoshinori talking3 at left
            yo "You see, Sir Goro has organized a staff meeting tomorrow, and I have to get all this data and paperwork ready before then."
            yo "Although, I'm not exactly sure what you two can help me with..."

            show keitaro talking2 at right
            voice audio.keitaro_v_thinking2
            k "How about we help you organize the office, sir? We can make sure the whole room is clean just in time for your meeting tomorrow. "

            show yoshinori talking1 at left
            voice audio.yoshinori_v_compliment1b
            yo "That's a great idea, Keitaro. I'd appreciate it!"

            show keitaro talking1 at right
            voice audio.keitaro_v_yessir1a
            k "Of course, Scoutmaster Yoshi. We can do that right now."

            show yoshinori talking1 at left
            voice audio.yoshinori_v_agree6e
            yo "Right! You boys can start by organizing the books and files on the shelves. "
            yo "I could also use a little help dusting around the office, if you don’t mind."

            show natsumi talking1 at center
            voice audio.natsumi_v_agree1a
            n "Alright, sir! We'll get to it!"

            show yoshinori talking2 at left
            voice audio.yoshinori_v_compassion1a
            yo "If you boys need anything, I’ll be right over here at the computer to finish this paperwork!"

            show natsumi laugh3 at center
            voice audio.natsumi_v_agree2a
            n "Roger that!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            play sound scrub
            $ renpy.pause (1.0, hard=True)
            $ time_transition_day_to_sunset()

            scene bg_office_sunset with fade
            $ location = location_office
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop

            show keitaro_camp at left2
            show keitaro talking2 at left2
            show natsumi_camp at right2
            show natsumi normal1 at right2
            voice audio.keitaro_v_natsumi2
            k "Hey, Natsumi. I've just finished dusting off the furniture and the rest of the office."
            k "I also organized Sir Goro’s desk while I’m at it!"

            show natsumi grin1 at right2
            voice audio.natsumi_v_happy2b
            n "Oh that’s great, Keitaro! I just finished sorting out the books and magazines on the shelves."

            show natsumi talking2 at right2
            voice audio.natsumi_v_but4
            n "But I think I’ll need your help with this drawer right over here…"

            show keitaro talking1 at left2
            voice audio.keitaro_v_sure1
            k "Oh, sure. How can I help? "

            show natsumi thinking1 at right2
            voice audio.natsumi_v_unsure2
            n "This is the drawer where they keep all the confiscated items, and I’m not exactly sure how to organize them. Some of them are really… interesting."

            show keitaro confused1 at left2
            voice audio.keitaro_v_natsumi2
            k "Can I see, Natsumi?"

            show keitaro_camp at left3
            show keitaro normal1 at left3
            show natsumi_camp at right3
            show natsumi thinking1 at right3
            with move

            voice audio.natsumi_v_thinking2a
            n "Take this one for example…"

            show keitaro surprised1 at left3
            voice audio.keitaro_v_oh3
            k "Oh! That’s Seto’s PNesP!"

            hide keitaro_camp
            hide keitaro surprised1
            show keitaro2_camp at left3
            show keitaro2 compassion1 at left3
            voice audio.keitaro_v_aww1
            k "Aww… I think he must’ve gotten caught playing with it after we got back from the beach!"

            show natsumi shy2 at right3
            voice audio.natsumi_v_worry4b
            n "Poor Seto. I hope he at least got to finish his game before the scoutmasters took it. He did manage to help us because of it."

            hide keitaro2_camp
            hide keitaro2 compassion1
            show keitaro_camp at left3
            show keitaro talking1 at left3
            voice audio.keitaro_v_well1
            k "Well, he looks like he’s having fun here at camp without it, anyway."

            show natsumi talking1 at right3
            voice audio.natsumi_v_agree3a
            n "Yeah! He’s been much more active with physical activities lately, especially swimming."

            show keitaro confused1 at left3
            voice audio.keitaro_v_thinking2
            k "You can sort this by putting it along with the other gadgets!"

            show natsumi talking1 at right3
            voice audio.natsumi_v_agree5a
            n "Got it!"
            n "Now how about this one?"

            show keitaro panic1 at left3
            voice audio.keitaro_v_panic1
            k "WAH!" with vpunch

            show natsumi laugh2 at right3
            voice audio.natsumi_v_laugh2
            n "Haha! That was my first reaction too! "
            n "I've been wondering what this long, wiggly thing is…"

            hide keitaro_camp
            hide keitaro panic1
            show keitaro2_camp at left3
            show keitaro2 worry1 at left3
            voice audio.keitaro_v_aah2
            k "A-Ah, Natsumi! Don't touch that!"

            show keitaro2_camp at left
            show keitaro2 worry1 at left
            show natsumi_camp at center
            show natsumi normal2 at center
            with move

            show yoshinori_camp at right
            show yoshinori confused3 at right
            with dissolve

            voice audio.yoshinori_v_compassion3a
            yo "Hm, something the matter, boys?"

            show yoshinori surprised1 at right
            voice audio.yoshinori_v_surprised1b
            yo "…! That’s-"

            show yoshinori_camp at center
            show yoshinori surprised1 at center
            with move

            show yoshinori_camp at right
            show yoshinori surprised1 at right
            with move

            hide yoshinori_camp
            hide yoshinori surprised1
            show yoshinori2_camp at right
            show yoshinori2 angry2 at right
            show natsumi awkward1 at center
            voice audio.yoshinori_v_annoyed2
            yo "I’ll be taking that."

            show natsumi confused1 at center
            voice audio.natsumi_v_yoshinori3
            n "What is that thing, Scoutmaster Yoshi?"

            hide yoshinori2_camp
            hide yoshinori2 angry2
            show yoshinori_camp at right
            show yoshinori awkward2 at right
            voice audio.yoshinori_v_conjunction8a
            yo "This is a prohibited toy I found somewhere in the camp shed. "

            hide natsumi_camp
            hide natsumi confused1
            show natsumi2_camp at center
            show natsumi2 confused2 at center
            voice audio.natsumi_v_surprised2
            n "Oh… So that was a toy. Why did it have spikes in it?"

            show yoshinori awkward3 at right
            voice audio.yoshinori_v_conjunction4a
            yo "I-I’m not exactly sure either. But something this dangerous should stay as far away from the campers’ hands as possible!"

            hide natsumi2_camp
            hide natsumi2 confused2
            show natsumi_camp at center
            show natsumi thinking2 at center
            voice audio.natsumi_v_thinking2a
            n "It looked like it had the words “Property of Y.N.” written on the side, sir… I don’t know any campers here with those initials."

            show yoshinori relief1 at right
            voice audio.yoshinori_v_panic1
            yo "*clears throat* I see now... I suppose I'm going to have a talk with a certain someone later."

            hide natsumi_camp
            hide natsumi thinking2
            show natsumi2_camp at center
            show natsumi2 talking1 at center
            voice audio.natsumi_v_conjunction1
            n "A-Anyway, there’s this last item here…"

            show keitaro2 worry2 at left
            voice audio.keitaro_v_oh3
            k "Oh... the photo of Sir Goro from the beach."

            show natsumi2 panic1 at center
            voice audio.natsumi_v_panic2
            n "A-Ah, I'm sorry you had to see that, Keitaro. L-Let me just sort this over here, so you don't have to see it."

            show yoshinori sad1 at right
            voice audio.yoshinori_v_keitaro6
            yo "Something the matter, Keitaro? You look really down all of a sudden."

            show keitaro2 sad2 at left
            voice audio.keitaro_v_oh4
            k "O-Oh, I guess I've just been a little bothered by something lately, sir..."
            k "I’ve been worrying about Taiga ever since the incident about the photo was resolved…"

            show keitaro2 sad1 at left
            k "He’s been acting a lot more distant to everyone since then…"

            show yoshinori thinking1 at right
            voice audio.yoshinori_v_thinking1
            yo "Hmm… I do understand that you’re worried for Taiga’s well-being, but I think you should consider yourself in this situation too."
            yo "I mean… the photo incident was only resolved yesterday. And we did find out he framed you for it."

            show yoshinori talking2 at right
            voice audio.yoshinori_v_conjunction5a
            yo "We’ve done all we can for him as his scoutmaster and his fellow camper for now. "
            yo "I think it’s only fair that Taiga reflect over the things he’s done."

            hide natsumi2_camp
            hide natsumi2 panic1
            show natsumi_camp at center
            show natsumi talking1 at center
            voice audio.natsumi_v_agree3a
            n "I agree with Scoutmaster Yoshi, Keitaro. We can’t really go and talk with him, knowing how stubborn he’s being right now… We might just upset him even more."

            show yoshinori talking1 at right
            voice audio.yoshinori_v_agree3a
            yo "Exactly. It’s best that we give him the time and space he needs until he’s ready to listen to us and possibly even turn over a new leaf."

            show keitaro2 sigh2 at left
            voice audio.keitaro_v_sigh2
            k "*sigh* You guys are right… I’m sorry for making you both worry. "

            show yoshinori talking1 at right
            voice audio.yoshinori_v_keitaro5
            yo "Don’t worry, Keitaro! We understand that you genuinely just care for Taiga. But you really should take the time to let things settle down as well too."

            hide keitaro2_camp
            hide keitaro2 sigh2
            show keitaro_camp at left
            show keitaro talking2 at left
            voice audio.keitaro_v_yessir1a
            k "I will, sir! Thank you for giving me all this advice!"

            show yoshinori talking1 at right
            voice audio.yoshinori_v_conjunction2c
            yo "Anyway, it looks like you two are already finished cleaning up the whole office!"
            yo "Everything looks spotless and organized!"

            show yoshinori laugh1 at right
            voice audio.yoshinori_v_gratitude2
            yo "Thank you both for your hard work!"

            show natsumi smile1 at center
            voice audio.natsumi_v_response1
            n "It’s our pleasure, sir! Is there anything else we can help with?"

            hide yoshinori_camp
            hide yoshinori laugh1
            show yoshinori2_camp at right
            show yoshinori2 talking1 at right
            voice audio.yoshinori_v_compassion2b
            yo "I believe I can take things from here! I only need to summarize my reports and I should be done too! "

            show yoshinori2 laugh1 at right
            voice audio.yoshinori_v_goodbye2
            yo "You two can go back to your cabin and get yourself cleaned up for now!"

            show natsumi talking1 at center
            voice audio.natsumi_v_agree3b
            n "Oh, yeah. I guess we do need to take a shower after getting covered in all this dust!"
            n "Want to head back, Keitaro?"

            show keitaro talking1 at left
            voice audio.keitaro_v_agree5a
            k "Alright!"
        "Go out for a walk." if sidequest_seto == False:
            $ working = True
            $ sidequest_seto = True
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_thinking2
            k "How about we go for a walk, Natsumi? "
            k "I think a good stroll around the camp could really help clear my head."

            show natsumi talking1 at right2
            voice audio.natsumi_v_compliment1a
            n "That sounds like a great idea, Keitaro. "

            hide keitaro2_camp
            hide keitaro2 confused1
            show keitaro_camp at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_rush2
            k "Alright! Let’s go then!"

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
            show keitaro relief4 at left2
            show natsumi_camp at right2
            show natsumi normal1 at right2
            voice audio.keitaro_v_exhale1b
            k "Ah, the wind is always so nice out here. "

            show natsumi talking1 at right2
            voice audio.natsumi_v_yeah1
            n "And the sky looks so blue today too!"

            show keitaro_camp at center
            show keitaro surprised1 at center
            show natsumi_camp at right
            show natsumi surprised1 at right
            with move

            show felix_camp at left
            show felix surprised1 at left
            with moveinleft

            voice audio.felix_v_oh2
            f "E-Excuse me…! Coming through!"

            show keitaro_camp at left
            show keitaro surprised1 at left
            show natsumi_camp at center
            show natsumi surprised1 at center
            show felix_camp at right
            show felix normal1 at right
            with move

            voice audio.natsumi_v_felix2
            n "Whoa, hold on a second there, Felix."
            n "That’s a lot of towels you’re carrying…! Do you need help?"

            show felix talking1 at right
            voice audio.felix_v_sympathy1
            f "No thanks…! I’m good!"

            show natsumi confused1 at center
            voice audio.natsumi_v_thinking2a
            n "What do you need them for, though?"

            show felix talking3 at right
            voice audio.felix_v_oh3
            f "Oh, they're all for Seto, Natsumi. I’m actually on my way to the obstacle course where he’s swimming right now."

            show felix talking1 at right
            voice audio.felix_v_goodbye1c
            f "Now, if you'll excuse me..."

            hide felix_camp
            hide felix talking1
            with dissolve

            show keitaro_camp at left2
            show keitaro normal1 at left2
            show natsumi_camp at right2
            show natsumi amazed1 at right2
            with move

            voice audio.natsumi_v_keitaro2
            n "Swimming sounds really fun! Want to pass by the obstacle course to watch Seto swim, Keitaro?"

            show keitaro talking1 at left2
            voice audio.keitaro_v_rush2
            k "I was thinking the same thing, Natsumi. Let's go!"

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
            play music summer_beetle loop
            show seto_swim at center
            show seto thinking4 at center
            voice audio.seto_v_relief2a
            s "Man... *huff* still not fast enough. I should've beaten his record time by now."

            show seto_swim at right2
            show seto normal1 at right2
            with move

            show felix_camp at left
            show felix talking3 at left
            voice audio.felix_v_seto1
            f "Seto, I got some towels for you! Here you go!"

            show felix_camp at left2
            show felix talking2 at left2
            with move

            voice audio.felix_v_conjunction1a
            f "You know, you should really cover yourself up before anyone sees, Seto. You're quite exposed out here."

            show seto talking1 at right2
            voice audio.seto_v_felix1
            s "Aw, chill out, Felix. It's just the two of us, anyway."
            s "Besides, you see me naked or just in my undies all the time. It's no big deal."

            show felix thinking1 at left2
            voice audio.felix_v_thinking2a
            f "Did you forget how many of the campers have been eyeing you ever since you wore that at the beach?!"

            show felix shy6 at left2
            voice audio.felix_v_conjunction2b
            f "It may not be a big deal for you, but you can't just let others see you like that again here!"
            f "What if someone else comes along and-"

            show felix_camp at p4_3
            show felix surprised1 at p4_3
            show seto_swim at p4_4
            show seto normal1 at p4_4
            with move

            show keitaro_camp at p4_1
            show keitaro normal1 at p4_1
            show natsumi_camp at p4_2
            show natsumi talking1 at p4_2
            with dissolve

            voice audio.natsumi_v_greeting2
            n "Hey, guys!"

            show felix surprised5 at p4_3
            voice audio.felix_v_surprised4a
            f "Wahhh!" with vpunch

            show seto talking3 at p4_4
            voice audio.seto_v_greeting1b
            s "Oh, hey there, you two!"

            show natsumi amazed1 at p4_2
            voice audio.natsumi_v_impressed2
            n "Wow, Seto. You were swimming really well just now! I’m impressed by how much you’ve improved! "

            show keitaro worry2 at p4_1
            voice audio.keitaro_v_apology2
            k "Sorry if we startled you by the way, Felix! I guess we should've said we were going to follow you all the way here."

            show natsumi grin1 at p4_2
            voice audio.natsumi_v_unsure1d
            n "We just thought it’d be cool to watch Seto do some laps in the water too!"

            show felix sigh2 at p4_3
            voice audio.felix_v_sigh3
            f "*sigh* Seto here was trying to beat your record from the sportsfest, Natsumi…"

            show seto angry1 at p4_4
            voice audio.seto_v_felix5
            s "F-Felix!"

            show felix surprised2 at p4_3
            voice audio.felix_v_surprised3a
            f "It‘s true! You even stopped playing your video games just to practice swimming!"

            show seto sigh1 at p4_4
            voice audio.seto_v_sigh4
            s "*sigh* I was trying to keep that a secret... "
            s "Now Natsumi will think I’m one of those lame super-competitive dudes…"

            show natsumi surprised1 at p4_2
            voice audio.natsumi_v_denial2
            n "Oh, not at all, Seto! I’m actually really impressed that you’re working so hard to improve your speed and technique!"

            show seto confused2 at p4_4
            voice audio.seto_v_doubt1d
            s "Eh? Really?"

            show seto laugh2 at p4_4
            voice audio.seto_v_laugh2a
            s "Hehe, well I guess I just wanna see how good I can get at this while I’ve got the time. "

            show seto talking3 at p4_4
            voice audio.seto_v_conjunction1b
            s "By the way, Natsumi… While you're here, think you could teach me some of those moves you did back at the sportsfest? You were totally like a torpedo back then!"

            show natsumi laugh1 at p4_2
            voice audio.natsumi_v_laugh2
            n "Haha! Well, that depends on Keitaro. He and I are just on an afternoon walk together right now. "

            show keitaro talking1 at p4_1
            voice audio.keitaro_v_oh3
            k "Oh, it's fine if you wanna swim with Seto, Natsumi! "
            k "I know how much you love swimming, after all! And I think it'd be really relaxing to watch you two out in the water this afternoon. "

            show natsumi compassion1 at p4_2
            voice audio.natsumi_v_aww1
            n "Aww, how sweet of you, Keitaro~!"

            show seto playful1 at p4_4
            voice audio.seto_v_natsumi3
            s "So, what do you say, Natsumi? Up for a couple laps?"

            show natsumi grin1 at p4_2
            voice audio.natsumi_v_agree4a
            n "Sure, Seto! Just let me go get into my swimwear."

            show seto laugh1 at p4_4
            voice audio.seto_v_agree4d
            s "Awesome!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            k "{i}Once Natsumi came back in his swimwear, he and Seto quickly jumped into the pool and started doing a few laps to warm up.{/i}"
            k "{i}Felix and I had a lot of fun watching Seto learn all of the new techniques Natsumi taught him until sunset.{/i}"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ time_transition_day_to_sunset()

            scene bg_obstacle_sunset with fade
            $ location = location_training
            show screen location
            show screen timeline
            show screen quick_menu
            play music summer_beetle_slow loop

            show keitaro_camp at p4_1
            show keitaro normal1 at p4_1
            show natsumi_swim at p4_2
            show natsumi grin3 at p4_2
            show seto_swim at p4_3
            show seto normal1 at p4_3
            show felix_camp at p4_4
            show felix normal1 at p4_4
            voice audio.natsumi_v_encourage1
            n "Looks like you’re getting the hang of all the new techniques I taught you, Seto!"
            n "All you need to do is keep practicing them."

            show seto smile1 at p4_3
            voice audio.seto_v_agree4b
            s "Sure thing, Natsumi! I think I might even do a few more laps just until it gets dark."

            show natsumi laugh1 at p4_2
            voice audio.natsumi_v_laugh2
            n "Haha, alright."

            show natsumi talking1 at p4_2
            voice audio.natsumi_v_conjunction1
            n "In the meantime, I think I'll change back into my uniform and head back to the cabin with Keitaro to take a shower."

            show felix talking1 at p4_4
            voice audio.felix_v_seto1
            f "Seto, I don’t wanna stay here until sundown! And you can’t either! Let’s just go already. "

            show seto talking6 at p4_3
            voice audio.seto_v_disagree1b
            s "Nah! I’m not tired yet, plus I really don’t want Eduard and Lee bugging me when I get back there."

            show keitaro talking2 at p4_1
            voice audio.keitaro_v_oh3
            k "Oh…! They’re in your cabin?"

            show seto talking3 at p4_3
            voice audio.seto_v_agree1c
            s "Yeah! Apparently, Taiga locked them out of their place, so they're staying over at ours."
            s "If they had a fight or something. I really don't wanna deal with their drama. I just wanna stay here and practice some more. "

            show keitaro worry1 at p4_1
            voice audio.keitaro_v_natsumi1
            k "N-Natsumi, maybe I really should talk with Taiga now. He’s going a little too far."

            hide natsumi_swim
            hide natsumi laugh1
            show natsumi2_swim at p4_2
            show natsumi2 talking2 at p4_2
            voice audio.natsumi_v_but4
            n "But Keitaro, don't you think you should let him have his own space for now? "
            n "Besides, it’s almost sundown. It’s already a bit too late to talk with him now. "

            show seto talking3 at p4_3
            voice audio.seto_v_agree2b
            s "Yeah, Keitaro. You did just get out of that whole photo mess with Sir Goro."
            s "And you guys did find out he was the one who framed Keitaro... Are you sure you wanna be the one to talk to him?"

            show seto talking2 at p4_3
            voice audio.seto_v_conjunction3a
            s "Knowing how stubborn that guy is, you might just end up making him even angrier, no matter how nice you try to talk him out of it."

            hide keitaro_camp
            hide keitaro worry1
            show keitaro2_camp at p4_1
            show keitaro2 sigh1 at p4_1
            voice audio.keitaro_v_sigh2
            k "*sigh* You guys are right. I’m sorry for worrying too much about it."

            show natsumi2 compassion2 at p4_2
            voice audio.natsumi_v_compassion6d
            n "We understand, Keitaro. Everyone knows that you’re just trying to help Taiga."

            show seto talking3 at p4_3
            voice audio.seto_v_agree1e
            s "Yeah, dude. It's cool. I think you just gotta let him and yourself cool off for now."
            s "Just like I'm about to in the pool! "

            play sound splash
            hide seto_swim
            hide seto talking3
            with moveoutright

            show felix angry2 at p4_4
            voice audio.felix_v_seto7
            f "Wah! Seto, let's go! Stop swimming already!"

            hide felix_camp
            hide felix angry2
            with moveoutright

            show keitaro2_camp at left2
            show keitaro2 normal2 at left2
            show natsumi2_swim at right2
            show natsumi2 talking2 at right2
            with move

            hide natsumi2_swim
            hide natsumi2 compassion2
            show natsumi_swim at right2
            show natsumi talking2 at right2
            voice audio.natsumi_v_conjunction8c
            n "Should we go as well, Keitaro?"

            show natsumi grin1 at right2
            voice audio.natsumi_v_idea1
            n "I think a nice shower can really help you relax more! Let’s go take one together, and I can wash your back for you!"

            show keitaro2 talking1 at left2
            voice audio.keitaro_v_sure1
            k "Ah, sure thing, Natsumi…! Thank you!"
        "Do something relaxing." if sidequest_hunter == False:
            $ working = True
            $ sidequest_hunter = True
            hide keitaro2_camp
            hide keitaro2 awkward2
            show keitaro_camp at left2
            show keitaro thinking2 at left2
            voice audio.keitaro_v_unsure3
            k "Maybe we can go relax with Hunter while he draws?"

            show natsumi laugh2 at right2
            voice audio.natsumi_v_compliment1b
            n "That does sound really relaxing, Keitaro!"
            n "Maybe I could learn a thing or two about art as well!"

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh2
            k "Haha, if there’s anyone who could teach us, it’d be Hunter."

            show keitaro talking1 at left2
            voice audio.keitaro_v_rush2
            k "Let's go find him!"

            show natsumi talking1 at right2
            voice audio.natsumi_v_agree5b
            n "Sure thing, Keitaro!"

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
            play music fireside_fast
            play bgsound birds loop

            show keitaro_camp at left
            show keitaro normal1 at left
            show natsumi_camp at center
            show natsumi talking1 at center
            show hunter_camp_cap at right
            show hunter normal1 at right
            voice audio.natsumi_v_greeting2
            n "There you are, Hunter! "

            show hunter smile1 at right
            voice audio.hunter_v_greeting2
            hu "Oh, hi, guys! Were you looking for me?"

            show natsumi talking1 at center
            voice audio.natsumi_v_yeah1
            n "Yeah! We wanted to hang out with you since you were asking for company from Yoichi a while ago."

            show hunter talking2 at right
            voice audio.hunter_v_conjunction4b1
            hu "Well, he actually did walk with me on the way here, but as soon as I finished setting up, he went off to wander to the woods."

            show natsumi laugh1 at center
            voice audio.natsumi_v_laugh2
            n "Haha, he always does that for some reason."

            show keitaro talking1 at left
            voice audio.keitaro_v_conjunction1b
            k "Anyway, what are you doing here at the camp entrance, Hunter?"

            show hunter smile1 at right
            voice audio.hunter_v_doubt2
            hu "Oh, I was just wandering around and thought it would be nice to try and sketch the camp arch! "

            show natsumi talking1 at center
            voice audio.natsumi_v_surprised4d
            n "Ah, I thought you might be drawing out here!"

            show keitaro talking1 at left
            voice audio.keitaro_v_agree2
            k "Hehe, yeah, it seems like, whenever you get some free time you really do like to go around sketching stuff~"

            show hunter talking1 at right
            voice audio.hunter_v_conjunction4b1
            hu "Well, it's definitely one of my favorite hobbies. I guess you could say it’s similar to badge earning or photography for the two of you."

            show natsumi thinking2 at center
            voice audio.natsumi_v_thinking3a
            n "That makes sense~ And I have to admit, that's one badge I'm not sure I'll earn anytime soon."

            show natsumi compassion5 at center
            voice audio.natsumi_v_laugh4d
            n "I'm not the most talented when it comes to art, hehe..."

            show hunter surprised3 at right
            voice audio.hunter_v_surprised1
            hu "Oh, why don't I teach you guys some, then? The entrance arch is a pretty simple sketch, and I'd be happy to talk you through it while I draw!"

            show keitaro excited1 at left
            voice audio.keitaro_v_excited4a
            k "That sounds fun, Hunter! I've never gotten a drawing lesson before~"

            show hunter_camp_cap at center
            show hunter smile1 at center
            show natsumi_camp at right2
            show natsumi normal1 at right2
            show keitaro_camp at left2
            show keitaro normal1 at left2
            with move

            voice audio.hunter_v_agree3a1
            hu "Alright! So the first thing you want to do when drawing is..."

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            k "{i}We spent the next couple of hours with Hunter, watching him draw and listening to his instructions.{/i}"
            k "{i}I've never seen Hunter so engaged with an activity before...! And the way Natsumi kept asking him questions and commenting really seemed to make Hunter even more excited.{/i}"
            k "{i}Natsumi really acts like a big brother around Hunter, taking an interest in his activities, and making sure to pay attention to everything he says. {/i}"
            k "{i}It's no wonder the two get along so well... I can tell that Hunter really looks up to Natsumi!{/i}"
            k "{i}Eventually, Hunter finished his sketch, and the sun was starting to go down...{/i}"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ time_transition_day_to_sunset()

            scene bg_entrance_sunset with fade
            $ location = location_entrance
            show screen location
            show screen timeline
            show screen quick_menu
            play music fireside_fast loop

            show keitaro_camp at left2
            show keitaro normal1 at left2
            show hunter_camp_cap at center
            show hunter relief3 at center
            show natsumi_camp at right2
            show natsumi normal1 at right2

            hu "Whew! All done!"

            show natsumi amazed1 at right2
            voice audio.natsumi_v_amazed1
            n "Wow! That looks so cool, Hunter!"

            show keitaro amazed1 at left2
            voice audio.keitaro_v_agree2
            k "Yeah! It looks just like a photo! It’s so realistic!"

            hide hunter_camp_cap
            hide hunter relief3
            show hunter2_camp_cap at center
            show hunter2 smile1 at center
            voice audio.hunter_v_gratitude2
            hu "T-Thank you, guys… I’m sorry it took so much time though; I made you two sit here all afternoon…"

            show keitaro surprised1 at left2
            voice audio.keitaro_v_oh3
            k "Oh, yeah…! I didn’t notice the time!"

            show natsumi talking1 at right2
            voice audio.natsumi_v_unsure1
            n "That’s only because we were having fun!"

            hide hunter2_camp_cap
            hide hunter2 smile1
            show hunter_camp_cap at center
            show hunter laugh2 at center
            voice audio.hunter_v_laugh2
            hu "Aww! I’m glad you guys enjoyed yourselves~"
            hu "Hopefully I was able to teach you both something, too."

            show natsumi laugh3 at right2
            voice audio.natsumi_v_agree1a
            n "Absolutely! I think I learned enough to finally earn my art badge now."
            n "I’ll show it to you as soon as it’s finished, Hunter!"

            show hunter laugh1 at center
            voice audio.hunter_v_laugh2
            hu "Aww, thanks, Natsumi~ I’m glad you were able to learn something from me for once, hehe."

            show natsumi confused1 at right2
            voice audio.natsumi_v_question1
            n "Hmm? What do you mean, Hunter?"

            show hunter talking2 at center
            voice audio.hunter_v_conjunction4b1
            hu "W-Well, ever since camp started, you’ve been helping me get over my shyness, and teaching me all these new life skills!"
            hu "I can safely say I’m a much more well-rounded person, thanks to you."

            hide natsumi_camp
            hide natsumi confused1
            show natsumi2_camp at right2
            show natsumi2 compassion1 at right2
            voice audio.natsumi_v_aww1
            n "Aww, Hunter. I’m really honored that I could help you. "
            n "And I thought Keitaro was the one doing most of the teaching here at camp, haha! "

            hide keitaro_camp
            hide keitaro surprised1
            show keitaro2_camp at left2
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_surprised7
            k "E-Eh? Why me?"

            show hunter laugh2 at center
            voice audio.hunter_v_laugh1
            hu "Haha, well Natsumi has a point. You dealt with Sir Goro so patiently these past few days, and even Eduard and Lee have started being friendly because of you."

            hide keitaro2_camp
            hide keitaro2 confused1
            show keitaro_camp at left2
            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking2
            k "I-I’m not really sure about that, guys. Taiga’s still mad at everyone, locking himself up like this…"

            hide keitaro_camp
            hide keitaro thinking2
            show keitaro2_camp at left2
            show keitaro2 sad1 at left2
            voice audio.keitaro_v_unsure2
            k "Maybe I really should talk to him tonight and figure out how to solve this."

            hide hunter_camp_cap
            hide hunter laugh2
            show hunter2_camp_cap at center
            show hunter2 talking2 at center
            voice audio.hunter_v_keitaro2
            hu "But Keitaro, you only just got out of trouble yesterday because of what Taiga did."
            hu "You’ve already done so much for him. It’s not your fault he’s pushing everyone away like that…"

            hide hunter2_camp_cap
            hide hunter2 talking2
            show hunter_camp_cap at center
            show hunter talking2 at center
            voice audio.hunter_v_conjunction2c
            hu "Taiga needs time to realize what he did was wrong and get over the embarrassment of being punished for it."
            hu "I’m sure right now he’s too shy to admit his mistakes, but once he has time to think it through, he’ll come around."

            hide natsumi2_camp
            hide natsumi2 compassion1
            show natsumi_camp at right2
            show natsumi talking2 at right2
            voice audio.natsumi_v_agree3a
            n "I agree with Hunter, Keitaro. There’s no point in trying to force Taiga to speak right now. "
            n "It’s best we give him time to cool off and let him think about everything that’s happened."

            voice audio.natsumi_v_conjunction5
            n "Besides, we don’t want to risk any kind of incident with him while his mood is so off."

            show keitaro2 sigh1 at left2
            voice audio.keitaro_v_sigh2
            k "*sigh* You guys are right… It really is best just to leave it be for now."

            show keitaro2 sad1 at left2
            voice audio.keitaro_v_thinking5a
            k "I just hope that Taiga and I can be friends at some point before camp is over."

            show hunter laugh2 at center
            voice audio.hunter_v_laugh2
            hu "Hehe, I’m sure that will happen, Keitaro~"
            hu "You have a certain charm that brings people together, after all."

            hide keitaro2_camp
            hide keitaro2 sad1
            show keitaro_camp at left2
            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ahh…"

            show natsumi laugh2 at right2
            voice audio.natsumi_v_laugh2
            n "Haha, anyways! Why don’t we all head back to camp before it gets too late? "
            n "Sitting in the sun has made me a little sweaty, and I kinda want to take a shower."

            show keitaro surprised1 at left2
            voice audio.keitaro_v_oh3
            k "Oh, that sounds nice! Wanna come with us, Hunter?"

            hide hunter_camp_cap
            hide hunter laugh2
            show hunter2_camp_cap at center
            show hunter2 shy2 at center
            voice audio.hunter_v_doubt2
            hu "E-Erm, no. I’ll let you two have some privacy after err... this morning…"

            hide natsumi_camp
            hide natsumi laugh2
            show natsumi2_camp at right2
            show natsumi2 awkward1 at right2
            voice audio.natsumi_v_surprised2
            n "O-Oh, right."

            hide keitaro_camp
            hide keitaro surprised1
            show keitaro2_camp at left2
            show keitaro2 awkward1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ahh, I almost forgot about that!!"

            show hunter2 compassion3 at center
            voice audio.hunter_v_compassion1b
            hu "I-It’s okay, I understand, like I said earlier."
            hu "Besides, I wanna put a couple more finishing touches on this drawing before the sun goes down anyway."
            hu "I’ll see you guys back at the cabin, okay?"

            hide natsumi2_camp
            hide natsumi2 awkward1
            show natsumi_camp at right2
            show natsumi talking1 at right2
            voice audio.natsumi_v_agree4a
            n "Of course, Hunter! We’ll see you soon!"

            hide keitaro2_camp
            hide keitaro2 awkward1
            show keitaro_camp at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_goodbye1
            k "Bye, Hunter! Thank you for letting us watch you draw, and for the advice!"

            show keitaro smile2 at left2
            voice audio.keitaro_v_laugh4
            k "It was really helpful!"

            hide hunter2_camp_cap
            hide hunter2 compassion3
            show hunter_camp_cap at center
            show hunter laugh1 at center
            voice audio.hunter_v_response2
            hu "Of course guys~ Anytime!"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show natsumi_camp at right2
    show natsumi relief4 at right2
    voice audio.natsumi_v_relief2
    n "Whew! That was really tiring! I can’t wait to take a nice, long shower with you, Keitaro! "

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Me too, Natsumi! And after that, I was kinda thinking of updating my journal too!"
    k "It’s been a while since I wrote in it after everything that’s happened. I think it’s about time! "

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree4a
    n "Sure, Keitaro! I can help you if you want!"

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "I’d love that, Natsumi~"

    show keitaro_camp at p5_4
    show keitaro surprised1 at p5_4
    show natsumi_camp at p5_5
    show natsumi surprised1 at p5_5
    with move

    show taiga3_camp at p5_1
    show taiga normal2 at p5_1
    with dissolve

    show keitaro confused3 at p5_4
    voice audio.keitaro_v_question3
    k "Hold on…? Is that Taiga? "

    voice audio.natsumi_v_surprised1
    n "Oh, and look…! Isn’t that your journal with him…?!"

    show taiga surprised1 at p5_1
    t "!!!"

    hide taiga3_camp
    hide taiga surprised1
    with moveoutleft

    show keitaro surprised1 at p5_4
    voice audio.keitaro_v_taiga2
    k "H-Hey, Taiga! Wait up!"

    hide keitaro_camp
    hide keitaro surprised1
    with moveoutleft

    show natsumi surprised2 at p5_5
    voice audio.natsumi_v_keitaro7
    n "K-Keitaro! Wait!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show natsumi_camp at p5_1
    show natsumi worry1 at p5_1
    show keitaro_camp at p5_2
    show keitaro panic2 at p5_2
    show taiga_camp at p5_5
    show taiga angry1 at p5_5
    voice audio.natsumi_vsn8_line1
    n "K-Keitaro! Please, hold on a second!"

    show natsumi panic2 at p5_1
    voice audio.natsumi_vsn8_line2
    n "*gasp*"

    scene cg journalburn_1 with Dissolve(0.25)
    voice audio.keitaro_vsh8_line2
    k "M-My journal!"

    show cg journalburn_2 with Dissolve(0.25)
    voice audio.taiga_vsh8_line1
    t "S-Stay back! One step closer, and I’ll burn it!"

    voice audio.keitaro_vsh8_line3
    k "Taiga, no!"

    voice audio.natsumi_vsn8_line3
    n "Taiga! Give that back to Keitaro this instant!"

    voice audio.taiga_vsh8_line2
    t "I said, stay back! Or you can say goodbye to this stupid journal forever!"

    voice audio.keitaro_vsh8_line4
    k "T-Taiga, please don’t do this…! C-Can’t we just talk it out? We’re friends, remember? "

    show cg journalburn_3 with Dissolve(0.25)
    voice audio.taiga_vsh8_line3
    t "Fuck you! You’re not my friend! Nobody here gives a shit about me anyway!"

    voice audio.taiga_vsh8_line4
    t "Even those two so-called friends of mine abandoned me and chose you! I should have never trusted any of you!"

    voice audio.keitaro_vsh8_line5
    k "Taiga… You’re the one who shut them out. You shut all of us out! P-Please, just put that down and let’s talk about this-"

    voice audio.taiga_vsh8_line5
    t "I said shut up! I’ve read everything in this stupid journal! Just how pretentious can you get?!"

    voice audio.taiga_vsh8_line6
    t "After everything I’ve done, all you’ve written is a bunch of bullshit about how I’m so confused and misunderstood?!"

    voice audio.taiga_vsh8_line7
    t "Why? So that the scoutmaster will see that you're such a kind-hearted person?!"

    voice audio.taiga_vsh8_line8
    t "You think you can impress everyone with these delusional stories you wrote, huh?! "

    voice audio.taiga_vsh8_line9
    t "Well, guess what? I'm not falling for it! "

    voice audio.taiga_vsh8_line10
    t "You're so desperate to make this place into a shitty fairy-tale fantasy that you’ll do whatever it takes, huh?!"

    voice audio.keitaro_vsh8_line6
    k "But isn't that what you want too?! That's why you came back here in the first place, isn't it?! The truth is you want to be here just as much as I do! "

    show cg journalburn_4 with Dissolve(0.25)
    voice audio.taiga_vsh8_line11
    t "What kind of bullshit are you saying?! I don't give a damn about this stupid camp!"

    voice audio.taiga_vsh8_line12
    t "It’s a good thing this place is going down! It’s about time everyone here got what they deserved!"

    voice audio.taiga_vsh8_line15
    t "Let this be a lesson to you, Keitaro! No matter what you do, you can’t change everyone!"

    show cg journalburn_5 with Dissolve(0.25)
    play sound flame
    voice audio.keitaro_vsh8_line7
    k "NOOO!!! MY JOURNAL!!!!" with vpunch

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show natsumi_camp at p4_1
    show natsumi angry1 at p4_1
    show keitaro_camp at p4_2
    show keitaro panic1 at p4_2
    show taiga3_camp at p4_4
    show taiga angry1 at p4_4


    show natsumi_camp at p4_2
    show natsumi angry2 at p4_2
    show keitaro_camp at p4_1
    show keitaro panic1 at p4_1
    with move

    voice audio.natsumi_vsn8_line4
    n "T-Taiga! How could you?!"

    hide taiga3_camp
    hide taiga sad1
    show taiga_camp at p4_4
    show taiga angry2 at p4_4
    voice audio.taiga_vsn8_line1
    t "Shut the fuck up. He brought this on himself! You-"

    show natsumi angry4 at p4_2
    voice audio.natsumi_vsn8_line5
    n "Enough, Taiga! That was the last straw!"

    voice audio.natsumi_vsn8_line6
    n "This stops right here! I’m reporting this to the scoutmasters!"

    hide taiga_camp
    hide taiga angry2
    show taiga3_camp at p4_4
    show taiga awkward3 at p4_4
    t "...!"

    show natsumi angry2 at p4_2
    voice audio.natsumi_vsn8_line7
    n "That journal meant a lot to Keitaro, and you destroyed it just because of your frustration?!"

    show natsumi angry4 at p4_2
    voice audio.natsumi_vsn8_line8
    n "Keitaro was worried all day about helping you out of your situation and this is what you did in return?!"

    show natsumi angry5 at p4_2
    voice audio.natsumi_vsn8_line9
    n "Just what kind of person are you?!"

    hide keitaro_camp
    hide keitaro panic1
    show keitaro2_camp at p4_1
    show keitaro2 worry1 at p4_1
    voice audio.keitaro_vsn8_line1
    k "Natsumi… Please, stop…"

    show natsumi worry3 at p4_2
    voice audio.natsumi_vsn8_line10
    n "W-What…? B-But, Keitaro he just…"

    show keitaro2 sad2 at p4_1
    voice audio.keitaro_vsn8_line2
    k "Look at him, Natsumi… I don’t think we can help Taiga anymore when he’s like this."

    show keitaro2 sad4 at p4_1
    voice audio.keitaro_vsn8_line3
    k "Let’s just leave… "

    hide taiga3_camp
    hide taiga awkward3
    show taiga_camp at p4_4
    show taiga angry2 at p4_4
    voice audio.taiga_vsh8_line17
    t "Y-You’re pitying me still?! Why?!"

    show taiga annoyed3 at p4_4
    voice audio.taiga_vsh8_line18
    t "Why won't you just beat me up?! That's what you want to do, right?!"

    hide taiga_camp
    hide taiga annoyed3
    show taiga2_camp at p4_4
    show taiga2 angry8 at p4_4
    voice audio.taiga_vsh8_line19
    t "Just… do something…"

    show natsumi shy2 at p4_2
    voice audio.natsumi_vsn8_line11
    n "No, Taiga. Keitaro’s right. There’s no point."

    show natsumi angry5
    voice audio.natsumi_vsn8_line12
    n "You’re not even worth our time anymore…"

    hide natsumi_camp
    hide natsumi angry5
    show natsumi2_camp at p4_2
    show natsumi2 sigh1 at p4_2
    voice audio.natsumi_vsn8_line13
    n "All you do is blame others for the bad things that happen to you. Just look at where it’s gotten you."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at p4_2
    show natsumi worry3 at p4_2
    voice audio.natsumi_vsn8_line14
    n "You’re standing here, alone, hated by everyone at the camp… and you did it all to yourself."

    show natsumi sad2 at p4_2
    voice audio.natsumi_vsn8_line15
    n "I can’t believe I thought you could change. It was never going to happen, was it?"

    show taiga2 angry6 at p4_4
    t "..."

    show natsumi angry5 at p4_2
    voice audio.natsumi_vsn8_line16
    n "Come on, Keitaro. Let’s go."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide natsumi_camp
    hide natsumi angry5
    hide keitaro2_camp
    hide keitaro2 sad4
    with dissolve

    show taiga2_camp at center
    show taiga2 angry6 at center
    with move

    play music spring_bunny_slow loop
    hide taiga2_camp
    hide taiga2 angry6
    show taiga3_camp at center
    show taiga angry5 at center
    voice audio.taiga_vs24b_line1
    t "Graaahhhh!!!!" with vpunch
    voice audio.taiga_vs24b_line2
    t "Dammit! I fucking hate everyone here!"

    show taiga3_camp at right
    show taiga angry5 at right
    with move

    show lee_camp at left
    show lee sad1 at left
    show eduard_camp at center
    show eduard sad1 at center
    with dissolve

    voice audio.eduard_vs24b_line1
    e "Taiga…"

    show taiga confused3 at right
    voice audio.taiga_vs24b_line3
    t "Huh?"

    show eduard sad2 at center
    voice audio.eduard_vs24b_line2
    e "We saw what happened… "

    show lee sigh2 at left
    voice audio.lee_vs24b_line1
    l "Your behavior was truly disgraceful, Taiga."

    show taiga annoyed4 at right
    voice audio.taiga_vs24b_line4
    t "What do you care…? You traitors…"

    show eduard sad2 at center
    voice audio.eduard_vs24b_line3
    e "Taiga… Please don’t push us away, especially after everything we’ve been through together."

    show lee talking2 at left
    voice audio.lee_vs24b_line2
    l "We have been your faithful allies from the beginning. "

    show taiga angry2 at right
    voice audio.taiga_vs24b_line5
    t "Shut up! I don’t need to hear your shitty opinions!"
    voice audio.taiga_vs24b_line6
    t "Just go hang out with your new so-called ‘friend.’ See if I care!"

    show eduard sigh2 at center
    voice audio.eduard_vs24b_line4
    e "Taiga, you ARE our friend! Do you really think we’d be standing here if we didn’t care about you?"

    show taiga angry4 at right
    t "..."

    show eduard sad2 at center
    voice audio.eduard_vs24b_line5
    e "The reason why Lee and I came back to this camp was for YOU, even though it was a nightmare for us."
    voice audio.eduard_vs24b_line6
    e "That’s how much we care about you…."

    show lee talking3 at left
    voice audio.lee_vs24b_line3
    l "Eduard is correct. We only wanted to continue to engage in activities with you, our friend…"

    show taiga annoyed3 at right
    voice audio.taiga_vs24b_line7
    t "Tch. Now you two are starting to sound like that idiot!"

    show eduard angry2 at center
    voice audio.eduard_vs24b_line7
    e "Can you just please give yourself a moment to think and see who the real idiot is?!"
    voice audio.eduard_vs24b_line8
    e "Keitaro isn’t really the person you think he is…!"

    show eduard angry5 at center
    voice audio.eduard_vs24b_line9
    e "He’s kind and compassionate… He’s completely different from who you said he was!"

    show lee angry2 at left
    voice audio.lee_vs24b_line4
    l "It’s true… Your judgment on Keitaro was incorrect. There is no reason to continue hostilities."

    hide taiga3_camp
    hide taiga annoyed3
    show taiga_camp at right
    show taiga annoyed2 at right
    voice audio.taiga_vs24b_line8
    t "You guys are beyond help. You’re already brainwashed by that little runt!"
    voice audio.taiga_vs24b_line9
    t "I’ve wasted my time being friends with you! I shouldn’t have wasted my time on you both—"

    hide taiga_camp
    hide taiga annoyed2
    show taiga2_camp at right
    show taiga2 shy1 at right

    play sound slap
    show cg_fade at truecenter
    show fx6_slap at fx_pos with dissolve
    voice audio.taiga_vs24b_line10
    t "...!" with vpunch

    voice audio.eduard_vs24b_line10b
    e "Not… another… word…"

    hide cg_fade
    hide fx6_slap
    with dissolve

    voice audio.eduard_vs24b_line10
    e "I really liked you, Taiga… More than you could have realized!"

    show eduard sigh3 at center
    voice audio.eduard_vs24b_line11
    e "To me, you were more than just a friend, especially after you saved me from those bullies!"
    voice audio.eduard_vs24b_line12
    e "But now, look at you… You’ve become just as horrible as the ones who’ve hurt you last year! I’d even say you’re worse!"

    show eduard sad4 at center
    voice audio.eduard_vs24b_line13
    e "You need to think about all the mistakes you’ve made at camp so far, instead of blaming it all on everyone else."
    voice audio.eduard_vs24b_line14
    e "Maybe then you could realize why everyone loves Keitaro and not you."

    show taiga2 sad1 at right
    t "..."

    show eduard angry5 at center
    voice audio.eduard_vs24b_line15
    e "Pick yourself up, Taiga. I know you’re better than this."
    voice audio.eduard_vs24b_line16
    e "There are people who love you, even if you don’t realize it."

    show taiga2 sad4 at right
    t "..."

    $ renpy.pause (2.0, hard=True)
    show taiga2 shy8 at right
    voice audio.taiga_vs24b_line11
    t "Kkh!"

    hide taiga2_camp
    hide taiga2 shy8
    with dissolve

    show lee_camp at left2
    show lee sigh2 at left2
    show eduard_camp at right2
    show eduard angry5 at right2
    with move

    voice audio.lee_vs24b_line5
    l "He didn’t seem to be responding positively to us, Eduard…"

    show eduard sad2 at right2
    voice audio.eduard_vs24b_line17
    e "I know… But I can only hope we knocked some sense into him at least…"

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

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music winter_wolf_slow loop

    show hunter2_camp at p5_1
    show hunter2 sad1 at p5_1
    show keitaro_camp at p5_2
    show keitaro sad3 at p5_2
    show natsumi2_camp at p5_3
    show natsumi2 sad1 at p5_3
    show yoichi2_camp at p5_4
    show yoichi2 annoyed1 at p5_4
    show hiro_camp at p5_5
    show hiro sad1 at p5_5
    k "..."

    show natsumi2 sad2 at p5_3
    voice audio.natsumi_v_keitaro5
    n "Keitaro…"

    show yoichi2 angry5 at p5_4
    voice audio.yoichi_v_annoyed5a2
    yi "Sheesh… There’s no way we can fix this. Just look how burnt it is."

    show cg_fade at truecenter
    show fx_burntjournal at fx_pos with Dissolve(0.25)

    voice audio.natsumi_v_unsure1c
    n "Well… some of the pictures are still intact, at least…"

    voice audio.hunter_v_sigh5b1
    hu "I can’t believe Taiga actually burned your journal, Keitaro… That’s terrible."

    voice audio.hiro_v_angry3
    hi "This time he’s really gone too far! We really need to go and kick his ass!"

    voice audio.yoichi_v_agree7a
    yi "Yeah! I’m with you, Torch-head! If we just let this go, who knows what else he’ll try and do?!"

    voice audio.natsumi_v_sigh2
    n "As much as I wanted to do that… You guys know we can’t.. "

    voice audio.hunter_v_doubt2
    hu "Maybe we should tell the scoutmasters… Who knows what he’ll do next if we let him get away this time?"

    voice audio.natsumi_v_sigh1
    n "I understand why Keitaro didn’t want me to do anything to Taiga…"
    n "We don’t want another issue like before. Especially not after just saving Keitaro from expulsion…"

    voice audio.hiro_v_angry3
    hi "Gah! This is so annoying! We should’ve let that jerk get kicked out!"

    voice audio.keitaro_v_sigh1
    k "*sigh*"

    voice audio.keitaro_v_guys1c
    k "I really don’t think hurting Taiga or telling the scoutmasters to have him kicked out of camp will do us any good now…"

    voice audio.keitaro_v_well2
    k "If you guys had seen the way he looked, you’d understand…"

    hide cg_fade
    hide fx_burntjournal
    with dissolve

    hide hiro_camp
    hide hiro sad1
    show hiro2_camp at p5_5
    show hiro2 angry1 at p5_5
    voice audio.hiro_v_keitaro12
    hi "Keitaro, you’re seriously still going to forgive Taiga after this?!"

    hide yoichi2_camp
    hide yoichi2 angyr2
    show yoichi_camp at p5_4
    show yoichi angry1 at p5_4
    voice audio.yoichi_v_agree9a1
    yi "Yeah, come on, Frogboy! You gotta stand up for yourself this time!"

    show hunter2 thinking2 at p5_1
    voice audio.hunter_v_doubt2
    hu "I don't think we should use violence or anything, but I agree… We can't let this keep happening."

    hide keitaro_camp
    hide keitaro sad1
    show keitaro2_camp at p5_2
    show keitaro2 sad2 at p5_2
    voice audio.keitaro_v_guys1c
    k "Please don’t get me wrong, guys… I’m really angry and upset about what Taiga did…"

    show natsumi2 worry1 at p5_3
    voice audio.natsumi_v_agree8a
    n "Yeah… That journal really meant a lot to you, Keitaro…"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_4
    show yoichi2 annoyed2 at p5_4
    voice audio.yoichi_v_annoyed1
    yi "Tch… Even I get how much it sucks to lose something that important… "

    show keitaro2 sigh2 at p5_2
    voice audio.keitaro_v_sigh5
    k "*sigh*"

    show keitaro2 sad2 at p5_2
    voice audio.keitaro_v_guys1c
    k "I think I need some time alone to think about this. I’m gonna go outside and get some fresh air."

    hide keitaro2_camp
    hide keitaro2 sad2
    with dissolve

    show hunter2_camp at p4_1
    show hunter2 sad1 at p4_1
    show natsumi2_camp at p4_2
    show natsumi2 sad1 at p4_2
    show yoichi2_camp at p4_3
    show yoichi2 annoyed1 at p4_3
    show hiro2_camp at p4_4
    show hiro2 sad1 at p4_4
    with move

    hide hunter2_camp
    hide hunter2 sad1
    show hunter_camp at p4_1
    show hunter sad2 at p4_1
    voice audio.hunter_v_sigh2
    hu "Keitaro just looked so… miserable… Should we go after him?"

    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_disagree3a
    n "I-I don’t think so, Hunter. Keitaro needs some time to himself right now."

    show hiro2 confused3 at p4_4
    voice audio.hiro_v_doubt1
    hi "Are you sure, Natsumi? I don’t think I’ve ever seen him so upset…"

    show yoichi2 angry2 at p4_3
    voice audio.yoichi_v_apology2
    yi "I bet if you chased after him, you could get him to stop moping and make him feel better like last time."

    show natsumi2 sad1 at p4_2
    voice audio.natsumi_v_yoichi5
    n "No, Yoichi... Keitaro said he needs to be alone to think. And we should all respect that and trust that he can handle himself for now…"

    show natsumi2 sigh3 at p4_2
    voice audio.natsumi_v_sigh2
    n "All we can do now is be there for Keitaro when he’s ready to talk to us…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene cg resolution1 with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    k "{i}(I can't believe I'm back here, after what just happened, but… the sound of the crickets and frogs really help calm me down…){/i}"
    k "{i}(I can’t believe all of my precious memories are gone… just like that.){/i}"
    k "{i}(And here I thought… I would have something to look back to…){/i}"
    k "{i}(What if I forget about this place…? The people I met here… and maybe even all the good times I’ve spent with everyone…){/i}"
    k "{i}(…){/i}"
    k "{i}(I’m letting myself drown in my own thoughts… I just wanna yell and scream…){/i}"

    scene bg_pier_night with fade
    show keitaro2_camp at center
    show keitaro2 sad1 at center
    k "..."

    show keitaro2_camp at right2
    show keitaro2 sad1 at right2
    with move

    show taiga2_camp at left2
    show taiga2 shy1 at left2
    with dissolve

    voice audio.taiga_vs25_line1
    t "K-Keitaro…!?"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at right2
    show keitaro surprised1 at right2
    k "...!"

    show taiga2 shy4 at left2
    voice audio.tk_vs25_line21
    kta "What are you doing here?!"

    voice audio.tk_vs25_line32
    kta "I’m just getting some fresh air!"

    show keitaro surprised2 at right2
    voice audio.keitaro_vs25_line3
    k "A-Ah...!"

    show taiga2 sad1 at left2
    t "..."

    show keitaro sad1 at right2
    voice audio.keitaro_vs25_line4
    k "I’ll just head back to my cabin…"

    show taiga2 shy2 at left2
    voice audio.taiga_vs25_line4
    t "W-Wait!"

    show taiga2 shy1 at left2
    voice audio.taiga_vs25_line5
    t "I… um…"

    show taiga2 shy2 at left2
    voice audio.taiga_vs25_line6
    t "W-Will you stay for a minute…?"

    show keitaro sad2 at right2
    k "..."

    show taiga2 shy3 at left2
    voice audio.taiga_vs25_line7
    t "P-Please…?"

    play music greatest_memories_sad loop
    scene cg resolution2 with fade
    k "..."
    voice audio.taiga_vs25_line8
    t "You must really hate me now, huh…?"
    voice audio.taiga_vs25_line9
    t "After everything I’ve done to you…"

    show cg resolution3 with Dissolve(0.25)
    voice audio.keitaro_vs25_line5
    k "Umm… Well…"
    voice audio.keitaro_vs25_line6
    k "I hate to say it, but… yeah, I am really upset…"
    voice audio.keitaro_vs25_line7
    k "I can’t pretend to know what you’re going through because… maybe I really was wrong the whole time…"
    voice audio.keitaro_vs25_line8
    k "I tried so hard to change you… But maybe that was just a waste of time… "
    voice audio.keitaro_vs25_line9
    k "But… I really want to understand why you had to burn my journal… Especially when you knew how important it was to me."
    voice audio.keitaro_vs25_line10
    k "Do you really hate me that much…? "
    t "..."

    show cg resolution4 with Dissolve(0.25)
    voice audio.keitaro_vs25_line11
    k "*sigh*"
    voice audio.keitaro_vs25_line12
    k "I still forgive you for what you did… We all have our own monsters inside us, anyways…"
    t "..."

    show cg resolution5 with Dissolve(0.25)
    voice audio.taiga_vs25_line10
    t "Why, Keitaro…? Why would you still forgive me? Why can’t you hate me? "
    voice audio.taiga_vs25_line11
    t "Any sane person would’ve despised me by now…"

    show cg resolution6 with Dissolve(0.25)
    voice audio.taiga_vs25_line12
    t "Like everyone else did back then…"

    show cg resolution7 with Dissolve(0.25)
    voice audio.keitaro_vs25_line13
    k "I guess… everybody has a reason for the things they do… "
    voice audio.keitaro_vs25_line14
    k "I try to think about what I would do if I were in your shoes, and if I would act the same way…"
    voice audio.keitaro_vs25_line15
    k "I just really want to understand people more, so that I can see the way they see…"
    voice audio.keitaro_vs25_line16
    k "You might think that I’m just pretending to be nice… but… who would I be fooling? We’re the only ones here…"

    show cg resolution8 with Dissolve(0.25)
    voice audio.taiga_vs25_line13
    t "No… I already know that you’re not trying to pretend anymore… Even back then…"
    voice audio.taiga_vs25_line14
    t "And I’ve been thinking about all the things you told me before… "
    voice audio.taiga_vs25_line15
    t "If… If I was in your shoes… I would be furious. I don’t think I’d ever forgive you if you’d done what I’ve done… "
    voice audio.taiga_vs25_line16
    t "Eduard was right… I’m no better than the people who made me like this…"

    show cg resolution9 with Dissolve(0.25)
    voice audio.keitaro_vs25_line17
    k "T-Taiga…"
    voice audio.keitaro_vs25_line18
    k "Can you tell me what happened to you...?"
    voice audio.keitaro_vs25_line19
    k "M-Maybe if you told me the truth, I could really help you..."

    show cg resolution10 with Dissolve(0.25)
    t "..."
    voice audio.taiga_vs25_line17
    t "When I first joined Camp Buddy last year… I was so happy… "
    voice audio.taiga_vs25_line18
    t "I met a lot of new people… I learned a lot of cool things and I got to have fun with everyone…"
    voice audio.taiga_vs25_line19
    t "But then… everything just… fell apart…"
    voice audio.taiga_vs25_line20
    t "I was blamed for something I didn’t do… "
    voice audio.taiga_vs25_line21
    t "I had to defend myself and the friends who tried to protect me, but then everyone saw it so differently…"

    show cg resolution11 with Dissolve(0.25)
    voice audio.taiga_vs25_line22
    t "I didn’t want to hurt anyone… Everyone was so convinced I was the bad guy… And everyone hated me…"
    voice audio.taiga_vs25_line23
    t "That’s why I tried so hard to prove to everyone I wasn’t like that…"
    voice audio.taiga_vs25_line24
    t "But… all my efforts weren’t enough… It just got worse every day…!"
    voice audio.taiga_vs25_line25
    t "When I was about to give up… Scoutmaster Yoshi and the friends I had left raised me up… That’s when I realized that I want to be here more than anything else…"
    voice audio.taiga_vs25_line26
    t "I begged Scoutmaster Yoshi to let me join again this year, hoping things would turn out differently for me this time. "

    show cg resolution12 with Dissolve(0.25)
    voice audio.taiga_vs25_line27
    t "It’s just so unfair… The only thing I wanted was acceptance… I worked so hard to earn it and it all just went down the drain…"
    voice audio.taiga_vs25_line27b
    t "But it was so easy for you… Everyone already loved and accepted you in just one day… I was so jealous!"
    voice audio.taiga_vs25_line28
    t "But then… I slowly started to realize why…"
    voice audio.taiga_vs25_line29
    t "I couldn’t forget all those things you did for me…"
    voice audio.taiga_vs25_line30
    t "Just like how you saw through me during the sportsfest when we were competing against each other… Or when you stopped Sir Goro from expelling me…"
    voice audio.taiga_vs25_line31
    t "Today, I did the worst thing I could possibly do to you… and you still defended me, even though I didn’t deserve it…"
    voice audio.taiga_vs25_line32
    t "And now you’re here beside me, choosing to listen to me, and forgiving me even before I can explain myself…"
    voice audio.taiga_vs25_line33
    t "You’ve always been optimistic about everyone here at camp. You’ve given me more chances than anyone else to be your friend…"
    voice audio.taiga_vs25_line34
    t "I wanted to be like you so bad that I couldn’t see past my own anger…"
    voice audio.taiga_vs25_line35
    t "I kept blaming everyone for my own mistakes… I was so stupid…"

    show cg resolution13 with Dissolve(0.25)
    t "..."
    voice audio.taiga_vs25_line36
    t "*sniff*"
    voice audio.keitaro_vs25_line20
    k "Taiga…"
    voice audio.taiga_vs25_line37
    t "I… I’m really sorry, Keitaro…"

    show cg resolution14 with Dissolve(0.25)
    voice audio.taiga_vs25_line38
    t "I’m sorry I tried to make your stay here a living hell…"

    show cg resolution15 with Dissolve(0.25)
    voice audio.keitaro_vs25_line21
    k "It’s alright, Taiga… I still forgive you. There’s no reason to hate you, even now. It wouldn’t do either of us any good…"
    voice audio.taiga_vs25_line39
    t "N-Nobody’s ever talked to me like this before…"
    voice audio.taiga_vs25_line40
    t "I-I don’t deserve your friendship, not after everything… but… I… I’m more than willing to be your friend…"
    voice audio.taiga_vs25_line41
    t "I’m just so sorry for everything, Keitaro…"
    voice audio.keitaro_vs25_line22
    k "It’s alright… You don’t have to say you’re sorry, Taiga…"
    voice audio.taiga_vs25_line42
    t "*cries*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}But you don’t know how happy I am that you did.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    show keitaro_camp at p5_1
    show keitaro talking2 at p5_1
    show hiro2_camp at p5_3
    show hiro2 normal2 at p5_3
    show hunter2_camp at p5_2
    show hunter2 normal2 at p5_2
    show yoichi2_camp at p5_4
    show yoichi2 normal2 at p5_4
    show natsumi2_camp at p5_5
    show natsumi2 serious1 at p5_5
    voice audio.keitaro_v_greeting1
    k "Hi, everyone… I’m back."

    show hunter2_camp at p5_2
    show hunter2 normal2 at p5_2
    show hiro2_camp at p5_1
    show hiro2 normal2 at p5_1
    show keitaro_camp at p5_3
    show keitaro talking2 at p5_3
    with move

    hide hunter2_camp
    hide hunter2 normal1
    show hunter_camp at p5_2
    show hunter talking2 at p5_2
    voice audio.hunter_v_greeting1
    hu "Welcome back, Keitaro…"

    show hiro2 confused1 at p5_1
    voice audio.hiro_v_thinking2a
    hi "I really wanted to go after you, but Natsumi stopped me… He said you needed to sort it out yourself…"

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p5_2
    show hunter2 worry1 at p5_2
    voice audio.hunter_v_sad3
    hu "I know Natsumi was probably right, but I couldn’t help but worry the whole time you’ve been gone…"

    show yoichi2 thinking1 at p5_4
    voice audio.yoichi_v_thinking1
    yi "You haven’t been crying, have you?"

    show natsumi2 sad2 at p5_5
    voice audio.natsumi_v_guys1b1
    n "G-Guys, Keitaro just got back. Let’s all give him a little space. "
    n "I’m sure he just needed to take some time to breathe… Right, Keitaro?"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p5_3
    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_agree4a
    k "Yeah, I’m fine… Thank you, guys."

    hide hunter2_camp
    hide hunter2 worry1
    show hunter_camp at p5_2
    show hunter confused1 at p5_2
    voice audio.hunter_v_keitaro2
    hu "Are you sure, Keitaro?"

    show hiro2 talking1 at p5_1
    voice audio.hiro_v_sympathy1
    hi "If you ever need to rant about something, you can always talk to us!"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p5_3
    show keitaro compassion1 at p5_3
    voice audio.keitaro_v_agree4b
    k "Yup! I’m alright – today was just tiring, and so many things happened."
    k "It really sucks that my journal was burnt up like that but… there’s nothing we can do about it now! "

    show keitaro compassion2 at p5_3
    voice audio.keitaro_v_conjunction2b
    k "Besides, we have plenty of time left at the camp for me take new pictures and start a new journal again!"

    show hunter compassion2 at p5_2
    voice audio.hunter_v_amazed1
    hu "It’s amazing how you’re still so optimistic about all this, Keitaro…"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p5_1
    show hiro talking2 at p5_1
    voice audio.hiro_v_agree1
    hi "That’s right, Keitaro! You should think about the bright side! Now, what was the third buddy law again?"

    show yoichi2 annoyed3 at p5_4
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh. Don’t start, Torch-head."

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at p5_5
    show natsumi compassion1 at p5_5
    voice audio.natsumi_v_compassion1
    n "I’m glad to see you’re okay, Keitaro. After all you’ve been through, I just knew you’d get through this…"

    show keitaro compassion2 at p5_3
    voice audio.keitaro_v_gratitude3b
    k "T-Thank you, everyone… *sniff*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Everyone was really worried about me…{/i}"
    k "{i}They really do try so hard to make me feel better whenever I’m down… I don’t know what I would do without them…{/i}"
    k "{i}Is this the warmth Taiga was yearning for so long…?{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day21_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
