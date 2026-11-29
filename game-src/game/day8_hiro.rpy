label day8_hiro:
    show natsumi_pe at p7_3d
    show natsumi surprised1 at p7_3d
    show hiro_pe at p7_4d
    show hiro surprised1 at p7_4d
    show keitaro_pe at p7_5d
    show keitaro surprised1 at p7_5d
    show hunter_pe at p7_6d
    show hunter surprised1 at p7_6d
    show yoichi_pe at p7_7d
    show yoichi surprised1 at p7_7d
    with move

    play music exploration loop
    show aiden_camp at p7_1d
    show aiden talking1 at p7_1d
    with dissolve

    voice audio.aiden_v_ready1c
    a "Hey, guys! Are you all ready? The other team is all set up, and we’ll be starting the match soon!"

    show keitaro talking1 at p7_5d
    voice audio.keitaro_v_yessir1a
    k "Oh yes, Sir Aiden! We’re all geared up and ready to go!"

    voice audio.aiden_v_amazed2
    a "Awesome! Then, will the first participants please proceed to their corresponding positions? The hurdle race is about to begin!"

    show hiro talking2 at p7_4d
    voice audio.hiro_v_surprised1a
    hi "Oh that’s my cue! I better go get in position! "

    show yoichi annoyed4 at p7_7d
    voice audio.yoichi_v_apology5
    yi "You better not be all talk and win this one. You got that, Torch-head?! "

    show hunter talking2 at p7_6d
    voice audio.hunter_v_hiro6
    hu "Y-You can do it, Hiro! "

    show natsumi talking1 at p7_3d
    voice audio.natsumi_v_encourage1
    n "We’ll be cheering you on from the bench! Best of luck, Hiro!"

    hide natsumi_pe
    hide natsumi talking1
    hide hunter_pe
    hide hunter talking2
    hide yoichi_pe
    hide yoichi annoyed4
    hide aiden_camp
    hide aiden talking1
    with dissolve

    show hiro_pe at p6_3
    show hiro talking2 at p6_3
    show keitaro_pe at p6_4
    show keitaro normal1 at p6_4
    with move

    hide hiro_pe
    hide hiro talking2
    show hiro2_pe at p6_3
    show hiro2 confused1 at p6_3
    voice audio.hiro_v_keitaro8
    hi "You’re not gonna join them, Keitaro?"

    show keitaro talking2 at p6_4
    voice audio.keitaro_v_oh3
    k "Oh, I will! I just wanna make sure you’re all set for the race."

    hide hiro2_pe
    hide hiro2 confused1
    show hiro_pe at p6_3
    show hiro confident3 at p6_3
    voice audio.hiro_v_compassion2
    hi "Don’t worry, Keitaro! I’m gonna ace this one for sure! "

    show keitaro smile1 at p6_4
    voice audio.keitaro_v_agree2
    k "I know you will, Hiro! I believe in you!"

    show hiro talking2 at p6_3
    voice audio.hiro_v_hey1
    hi "Hey! You better give me a reward for winning this one, okay?"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Hey! You better give me a reward for winning this one, okay?{fast}"
        "We'll have a group hug!":
            $ working = True
            $ score_hiro -= 1
            show keitaro talking2 at p6_4
            voice audio.keitaro_v_idea1
            k "Let’s have a group hug!"

            hide hiro_pe
            hide hiro talking2
            show hiro2_pe at p6_3
            show hiro2 compassion2 at p6_3
            voice audio.hiro_v_thinking3a
            hi "Erm… Okay?"

            hide keitaro_pe
            hide keitaro talking2
            show keitaro2_pe at p6_4
            show keitaro2 awkward1 at p6_4
            voice audio.keitaro_v_well2
            k "W-Well… I can try to think of a better reward…"
        "I'll cook your favorite food!":
            $ working = True
            show keitaro talking1 at p6_4
            voice audio.keitaro_v_idea1
            k "I’ll cook your favorite food!"

            hide hiro_pe
            hide hiro talking2
            show hiro2_pe at p6_3
            show hiro2 confused1 at p6_3
            voice audio.hiro_v_question1
            hi "Eh…? Since when did you learn how to cook?"

            hide keitaro_pe
            hide keitaro talking1
            show keitaro2_pe at p6_4
            show keitaro2 awkward1 at p6_4
            voice audio.keitaro_v_well2
            k "W-well… I can try to think of a better reward…"
        "Of course!":
            $ working = True
            $ score_hiro += 1
            show keitaro talking1 at p6_4
            voice audio.keitaro_v_agree2
            k "Of course, Hiro!"

            show hiro playful2 at p6_3
            voice audio.hiro_v_scheming1
            hi "I would love it if you give me a kiss as a reward~"

            show keitaro surprised1 at p6_4
            voice audio.keitaro_v_question4
            k "W-What!? R-Really?!"

            show hiro laugh3 at p6_3
            voice audio.hiro_v_laugh1
            hi "Haha! I’m just messing with you, Keitaro! I’ll leave whatever my reward for winning this up to you."
        "Anything for you!":
            $ working = True
            $ score_hiro += 2
            show keitaro talking1 at p6_4
            voice audio.keitaro_v_agree2
            k "Anything for you, Hiro!"

            show hiro talking1 at p6_3
            voice audio.hiro_v_hey1
            hi "Hey! That’s my line!"

            show hiro playful2 at p6_3
            voice audio.hiro_v_scheming1
            hi "Although… I would love it if you give me a kiss as a reward~"

            show keitaro surprised1 at p6_4
            voice audio.keitaro_v_laugh1
            k "W-What!? R-Really?!"

            show hiro laugh3 at p6_3
            voice audio.hiro_v_laugh1
            hi "Haha! I’m just messing with you, Keitaro! I’ll leave whatever my reward for winning this up to you."
    hide hiro2_pe
    hide hiro2 confused1
    hide hiro2 compassion2
    show hiro_pe at p6_3
    show hiro confident3 at p6_3
    voice audio.hiro_v_scheming1
    hi "Better think quickly, though. I’ll be dashing past that finish line faster than you know it!"

    show lee_pe at p6_6
    show lee normal1 at p6_6
    with dissolve

    show hiro laugh1 at p6_3
    hi "Looks like I’m just up against Four-eyes over there, anyway! Hehe! This is gonna be a piece of cake!"

    hide keitaro2_pe
    hide keitaro2 awkward1
    show keitaro_pe at p6_4
    show keitaro talking2 at p6_4
    voice audio.keitaro_v_well1
    k "W-Well, don’t get too cocky. Just make sure to do your best and we’ll win for sure!"

    show hiro confident1 at p6_3
    voice audio.hiro_v_disagree1
    hi "I won’t hold back! Not when my eyes are on the prize: That sweet kiss from you at the finish line. "

    show keitaro awkward2 at p6_4
    voice audio.keitaro_v_panic2
    k "A-Ah…"
    k "A-Anyway, good luck on your race, Hiro! We’re all counting on you!"

    show keitaro talking1 at p6_4

    k "We’ll be cheering you on from over here!"

    hide keitaro_pe
    hide keitaro talking1
    with dissolve

    show hiro_pe at center
    show hiro confident1 at center
    with move

    hide hiro_pe
    hide hiro confident1
    show hiro2_pe at center
    show hiro2 sigh1 at center
    voice audio.hiro_v_sigh1
    hi "*sigh* Keitaro, you’re so dense sometimes…"

    show hiro2 angry1 at center
    voice audio.hiro_v_agree3h
    hi "Okay! Focus, Hiro! You gotta win this one and impress Keitaro big time! "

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
    play music greatest_memories_sportsfest loop

    show aiden_camp at center
    show aiden talking1 at center
    voice audio.aiden_v_celebrate2
    a "Alright! Is everyone ready?!"
    a "This marks the beginning of the Camp Buddy Summer Sportsfest!"

    show aiden grin1 at center
    voice audio.aiden_v_atyourservice1
    a "Hosted by yours truly, Aiden Flynn!"

    show aiden talking1 at center
    voice audio.aiden_v_excited2
    a "For the first competing teams, we have Cabin One. It’s Keitaro Nagame’s team against Taiga Akatora’s team!"
    a "The first portion of this race will be the sprint and hurdle track!"

    hide aiden_camp
    hide aiden talking1
    with dissolve

    show hiro_pe at left
    show hiro talking2 at left
    show lee_pe at right
    show lee normal4 at right
    with dissolve

    voice audio.hiro_v_sooo4
    hi "Oh, so I’m against you eh?"

    show lee angry3 at right
    voice audio.lee_v_angry1
    l "Don’t underestimate me. I have calculated the probability of me crossing that finish line first to be far greater than yours."

    show hiro playful2 at left
    voice audio.hiro_v_sarcastic3
    hi "Your math isn’t gonna help you here! This is a race! You just gotta move your feet as fast as you can!"

    show hiro grin2 at left
    voice audio.hiro_v_confident2
    hi "Besides, I won’t let you get first. Keitaro’s counting a lot on me to put me on this first obstacle!"

    hide hiro_pe
    hide hiro grin2
    hide lee_pe
    hide lee angry3
    with dissolve

    show aiden2_camp at center
    show aiden2 excited1 at center
    with dissolve

    voice audio.aiden_v_onyourmark1
    a "Alright! On your marks!"

    voice audio.aiden_v_getset1a
    a "Get set..."

    play sound longwhistle
    voice audio.aiden_v_go1a
    a "GO!!!"

    scene cg hiro4_1 with fade
    play bgsound crowdcheer loop

    voice audio.aiden_v_amazed1
    a "Whoa! Looks like Hiro from Team Keitaro is off to a great start!"
    a "He's jumping through every hurdle like a pro!"

    show cg hiro4_2 with Dissolve(0.25)
    voice audio.yoichi_v_hiro8
    yi "Hah! Torch-head's totally kicking his butt!"

    voice audio.hunter_v_amazed1
    hu "Wow... Look how far ahead he is!"

    voice audio.natsumi_v_excited1
    n "We'll win for sure at this rate!"

    voice audio.keitaro_v_excited1
    k "Let’s keep cheering him on, guys! Hiro’s got this! "

    voice audio.taiga_v_lee6
    t "Lee! What are you doing?!"

    voice audio.lee_v_pant1a1
    l "H-He’s too fast! I… I can’t catch up!"

    voice audio.eduard_v_lee2
    e "Lee! You can’t give in! Stop dragging your feet!"

    voice audio.lee_v_pain1
    l "I-I’m t-trying! I can’t keep up with him."

    voice audio.aiden_v_impressed3b
    a "Looks like Lee from Team Taiga is getting his second wind, but it doesn't look like it will be enough to catch up to Hiro!"

    show cg hiro4_3 with Dissolve(0.25)
    a "Hiro's already secured his lead, and the gap between the runners is getting bigger and bigger!"

    voice audio.aiden_v_rush1
    a "If this keeps up, Team Taiga can kiss this round goodbye!"

    voice audio.taiga2_v_annoyed1c
    t "Ugh, I shouldn’t have put Lee in this race! He’s worthless!"

    voice audio.eduard_v_rush5e
    e "Look at him! He’s just standing there, watching that orange maniac win!"

    voice audio.lee_v_pant1a3
    l "W-Wait… I just need to catch my breath…."

    voice audio.aiden_v_worry3b
    a "And now, onto our last hurdle! Looks like Team Taiga has given up halfway!"

    show cg hiro4_4 with Dissolve(0.25)
    voice audio.keitaro_v_gohiro
    k "You're almost there, Hiro! You can do it!"
    hi "{i}(I know you’re counting on me, Keitaro! I won’t let you down!){/i}"

    play sound whistle
    scene cg white with dissolve
    voice audio.aiden_v_celebrate2
    a "And we have a winner! "

    voice audio.aiden_v_celebrate3b
    a "Congratulations to Hiro Akiba of Team Keitaro for winning the first round!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_full loop

    show hiro2_pe at center
    show hiro2 relief4 at center
    voice audio.hiro_v_sigh1
    hi "Whew…!"

    show hiro2_pe at left2
    show hiro2 relief4 at left2
    with move

    show keitaro_pe at right2
    show keitaro excited2 at right2
    with moveinright

    voice audio.keitaro_v_hiro1
    k "Hiro! You did it! "

    show hiro2 laugh2 at left2
    voice audio.hiro_v_laugh1
    hi "Haha! I told you, you can always count on me!"

    show hiro2_pe at p5_4
    show hiro2 laugh2 at p5_4
    show keitaro_pe at p5_5
    show keitaro excited2 at p5_5
    with move

    show hunter_pe at p5_1
    show hunter excited1 at p5_1
    show natsumi_pe at p5_2
    show natsumi excited1 at p5_2
    show yoichi_pe at p5_3
    show yoichi talking2 at p5_3
    with dissolve

    voice audio.yoichi_v_celebrate2
    yi "Way to go, Torch-head! You kicked Four-eyes’ butt! "

    show natsumi talking4 at p5_2
    voice audio.natsumi_v_laugh2
    n "Lee hasn’t even crossed the finish line yet! If we keep this up, we’ll win in no time!"

    hide hiro2_pe
    hide hiro2 laugh2
    show hiro_pe at p5_4
    show hiro laugh3 at p5_4
    voice audio.hiro_v_laugh2
    hi "Haha, now it’s you guys’ turn! Let’s go for a 5-0 shutout, and show them how awesome we really are! "

    show hunter talking2 at p5_1
    voice audio.hunter_v_thinking1
    hu "I hope it’s possible. The rest of the competition looks tough! "

    show yoichi playful3 at p5_3
    voice audio.yoichi_v_hah2
    yi "Hah! Good point, Torch-head DID just go against the scrawniest one on their team, after all! "

    show natsumi serious1 at p5_2
    voice audio.natsumi_v_agree3a
    n "Yeah… Eduard, Taiga, Seto and Felix look pretty pumped up after that first loss. I’m not sure they’ll let any of the other matches go so easily."

    show keitaro talking2 at p5_5
    voice audio.keitaro_v_guys1e2
    k "Don’t say that, guys! Let’s just do our best and follow Hiro’s lead on this one!"
    k "We already won the first round! Like Hiro said, let’s just keep winning from here!"

    show hiro talking2 at p5_4
    voice audio.hiro_v_agree1
    hi "Yeah, Keitaro’s right! I knew I could do it thanks to him. You guys can too!"
    hi "We gotta do our best not to let our team leader down, right?"

    show hunter_pe at p6_1
    show hunter smile1 at p6_1
    show natsumi_pe at p6_2
    show natsumi smile1 at p6_2
    show yoichi_pe at p6_3
    show yoichi grin1 at p6_3
    show hiro_pe at p6_5
    show hiro smile1 at p6_5
    show keitaro_pe at p6_6
    show keitaro smile1 at p6_6
    with move

    show aiden_camp at p6_4
    show aiden grin1 at p6_4
    voice audio.aiden_v_greeting2
    a "Hey there, buddy! Good job winning that race! Man, you were zooming through the track!"
    a "Seems you’re pretty motivated today, huh?"

    hide hiro_pe
    hide hiro smile1
    show hiro2_pe at p6_5
    show hiro2 awkward3 at p6_5
    voice audio.hiro_v_disagree3
    hi "N-Not really, bro! I just got lucky!"

    show aiden playful4 at p6_4
    voice audio.aiden_v_thinking1
    a "Are you sure you're not just inspired because of a certain someone today?"

    show hiro2 angry3 at p6_5
    voice audio.hiro_v_hey3
    hi "Hngh! Don’t you have a sportsfest to host?"

    show aiden laugh1 at p6_4
    voice audio.aiden_v_laugh2
    a "Hahaha! Right! Right!"

    voice audio.aiden_v_ready1d
    a "Participants of the next race, please take your positions! It’s now time for the second race!"

    scene cg black with fade
    k "{i}After Hiro won the first race, Hunter was next…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)


    $ persistent.sx_unlocked.append("Sportsfest")

    scene bg_hunterfx with fade
    show fx5_sportsfest_hunter at fx_pos with dissolve
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}Hunter was really nervous about his race. It seemed like just seeing the heights had him frozen in place.{/i}"
    k "{i}Sadly, his fears got the best of him and Team Taiga won the round.{/i}"
    k "{i}Once Hunter came back, he was shaking with regret and sincerely apologized for letting the other team win.{/i}"
    k "{i}But when we all gave him a pat on the back for doing his best, Hunter smiled... He looked so glad to see that we supported him, even when he lost...{/i}"

    scene bg_natsumifx with fade
    show fx5_sportsfest_natsumi at fx_pos with dissolve

    k "{i}With the score tied, it was up to Natsumi to gain back the lead. {/i}"
    k "{i}Everyone was counting on him to get the next point in his race, but Taiga's team was too far ahead.{/i}"
    k "{i}The pressure to win the round got the best of him, and he lost to Seto, who we learned was an incredible swimmer too!{/i}"
    k "{i}Natsumi was really disappointed in himself for losing at something he was great at...{/i}"
    k "{i}But, just like Hunter, he was relieved when everyone hugged him and reminded him that he did his best.{/i}"

    scene cg black with fade

    k "{i}With Taiga’s team in the lead, Hiro started panicking over our chances of losing the competition.{/i}"
    k "{i}But then Yoichi stepped up and told everyone not to give up just yet because the team still had him.{/i}"

    scene bg_yoichifx with fade
    show fx5_sportsfest_yoichi at fx_pos with dissolve

    k "{i}You could see how the pressure made Yoichi push himself above and beyond his limits!{/i}"
    k "{i}And just like Hiro, Yoichi went and snatched another win for the team!{/i}"
    k "{i}He really knew how to put those muscles to work!{/i}"
    k "{i}And as expected, Yoichi boasted loudly about his win, but instead of getting annoyed, Hiro was just relieved that we still stood a chance!{/i}"

    scene cg black with fade

    k "{i}With the score now tied, the pressure was on me…{/i}"
    k "{i}I didn’t expect it to turn out like this… But this was no time to back out!{/i}"
    k "{i}I couldn’t let my teammates' efforts go to waste!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon loop

    show keitaro_pe at right2
    show keitaro worry1 at right2
    show hiro_pe at left2
    show hiro playful2 at left2
    voice audio.hiro_v_keitaro1
    hi "Keitaro~!"

    voice audio.hiro_v_laugh1
    hi "Before you head over to your match, I just wanted to give you an extra push! "

    show keitaro surprised1 at right2
    voice audio.keitaro_v_oh3
    k "Oh, Hiro! "

    show hiro talking2 at left2
    voice audio.hiro_v_encourage3
    hi "Do your best and kick Taiga’s butt for me, alright? Losing is not an option! All of us are counting on you!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_compassion10
    k "R-Right! Don’t worry, Hiro! I won’t let the pressure get to me and do my very best!"

    show hiro talking1 at left2
    voice audio.hiro_v_awesome2
    hi "Great! And also?"

    show hiro_pe at center
    show hiro talking1 at center
    with move

    hi "*hugs Keitaro*"

    hide keitaro_pe
    hide keitaro talking1
    show keitaro_pe_blush1 at right2
    show keitaro surprised2 at right2
    voice audio.keitaro_v_question4
    k "H-Hiro! W-What…"

    show hiro confident3 at center
    voice audio.hiro_v_scheming1
    hi "Hehe, I hope that gets you motivated! Just think of it as payback for motivating me in my race."

    play sound whistle
    a "Players for the final match, please get into position!"

    show hiro_pe at left2
    show hiro surprised1 at left2
    with move

    voice audio.hiro_v_surprised1a
    hi "Ah! That’s your cue, Keitaro! You got this!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide hiro_pe
    hide hiro surprised1
    with moveoutleft

    hide keitaro_pe_blush1
    hide keitaro surprised2
    show keitaro2_pe_blush1 at right2
    show keitaro2 sigh1 at right2
    voice audio.keitaro_v_sigh5
    k "*sigh* Hiro's always does the most unexpected things..."
    k "A-Anyway, I better go- "

    show keitaro2_pe_blush1 at left2
    show keitaro2 sigh1 at left2
    with move

    play music foolish_trio loop
    show taiga_pe at right2
    show taiga playful2 at right2
    with dissolve

    voice audio.taiga_v_heh2
    t "Looks like it's all come down to the two of us, huh?"

    hide keitaro2_pe_blush1
    hide keitaro2 sigh1
    show keitaro_pe at left2
    show keitaro awkward2 at left2
    voice audio.keitaro_v_taiga1
    k "Taiga…! "

    show taiga talking4 at right2
    voice audio.taiga_v_boastful2
    t "Look, Mr. Popular, you better enjoy the attention while it lasts. ‘Cuz when I win this bet, I’ll make sure no one in this camp even remembers your name!"

    hide keitaro_pe
    hide keitaro talking2
    show keitaro2_pe at left2
    show keitaro2 talking2 at left2
    voice audio.keitaro_v_conjunction2a
    k "Taiga… I know we may not be friends right now. But I just wanted to say..."

    hide keitaro2_pe
    hide keitaro2 talking2
    show keitaro_pe at left2
    show keitaro talking1 at left2
    k "May the best man win!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show taiga surprised4 at right2
    t "...!"

    show taiga angry2 at right2
    voice audio.taiga_v_insult3b
    t "Did you really have to tell me that? You think you have to come DOWN to my level?"

    show keitaro worry3 at left2
    voice audio.keitaro_v_question3
    k "What? No! I—"

    show keitaro_pe at left
    show keitaro worry3 at left
    show taiga_pe at right
    show taiga angry2 at right
    with move

    show aiden_camp at center
    show aiden playful2 at center
    with dissolve

    voice audio.aiden_v_impressed3a
    a "Oho~ Looks like the two team leaders will be facing off with each other!"

    voice audio.aiden_v_ready1b
    a "You two ready?"

    show keitaro smile1 at left
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    show taiga angry3 at right
    voice audio.taiga_v_annoyed4b
    t "Tch! I swear I’m not gonna lose to you!"

    play music greatest_memories_sportsfest loop
    show aiden grin1 at center
    voice audio.aiden_v_agree3a
    a "Great! Get into position!"

    show keitaro_pe at p5_1
    show keitaro sad1 at p5_1
    show taiga_pe at p5_5
    show taiga angry1 at p5_5
    with move

    k "{i}(Taiga… Ever since I came to Camp Buddy you’ve hated me… But I still haven’t given up on you…){/i}"
    voice audio.aiden_v_onyourmark1
    a "On your marks!"
    k "{i}(I know I can convince you that Camp Buddy is a great place… Both you and Sir Goro will see!){/i}"
    voice audio.aiden_v_getset1a
    a "Get set!"

    show keitaro angry1 at p5_1
    k "{i}(I’ll do whatever it takes to spend the best summer here with everyone, especially with ‘him!’){/i}"
    voice audio.aiden_v_go1a
    a "Go!"

    $ day = timeline_day08
    $ day_num = "Day 8"
    $ time = timeline_timeday
    $ location = location_training
    scene cg white with dissolve
    show screen location
    show screen timeline
    show screen quick_menu

    scene cg climb1 with fade
    play bgsound crowdcheer loop
    voice audio.taiga_vs26a_line1
    t "ARGHHH!!! KEITARO!!!"

    voice audio.taiga_vs26a_line2
    t "Just give up already!"

    voice audio.keitaro_vs26a_line1
    k "I have to do this! My friends are counting on me!"

    show cg climb2 with Dissolve(0.25)
    voice audio.taiga_vs26a_line3
    t "Hah! Friends?! That’s bullshit!"

    voice audio.taiga_vs26a_line4
    t "Haven’t you figured out by now that everyone here is just using you?!"

    voice audio.taiga_vs26a_line5
    t "You’ll just be a pitiful excuse everyone uses to feel better about themselves!"

    voice audio.keitaro_vs26a_line2
    k "You’re wrong! They’re nothing like that!"

    voice audio.keitaro_vs26a_line3
    k "We're there for each other. Through the good and the bad!"

    voice audio.keitaro_vs26a_line4
    k "That’s why I’m not going to give up no matter what!"

    voice audio.taiga_vs26a_line6
    t "Tch! You don’t understand – everyone will just turn their back on you the minute you make one simple mistake!"

    voice audio.keitaro_vs26a_line5
    k "Whether I win or lose isn’t important as long as I keep doing my best!"

    show cg climb3 with Dissolve(0.25)
    voice audio.keitaro_vs26a_line6
    k "That’s why you’re here too. Isn’t that right, Taiga?!"

    voice audio.keitaro_vs26a_line7
    k "I know you’re doing your best for a good reason!"

    voice audio.keitaro_vs26a_line8
    k "And I know you have kindness inside you too!"

    voice audio.taiga_vs26a_line7
    t "Wh-What are you saying…?!"

    voice audio.taiga_vs26a_line8
    t "GAH! I’m going to beat you right here, right now!"

    voice audio.taiga_vs26a_line9
    t "When you finally fail, you’ll see everything as it really is. Just like I did!"
    k "{i}(This is no time for me to argue with Taiga…){/i}"
    k "{i}(I have to give this all I can, right this second!){/i}"
    k "{i}(I can almost see the top...! I can do this!){/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg white with Dissolve(2.0)

    scene cg climbh1
    voice audio.hiro_vsh1_line1
    hi "KEITARO!!!"

    voice audio.keitaro_vsh1_line1
    k "H-Hiro…?!"

    voice audio.hiro_vsh1_line2
    hi "You’re almost there! I know you can do it!"

    k "{i}(Hiro’s cheering me on!){/i}"

    k "{i}(Ever since we came to Camp Buddy, we’ve gotten so much closer to each other!){/i}"

    show cg climbh2 with Dissolve(0.1)
    k "{i}(Hiro has always been by my side and knows everything about me...! He knows exactly what to do to put a smile on my face!){/i}"

    k "{i}(We’ve been best friends since we were kids… But I feel like we’re so much more than that now!){/i}"

    show cg climbh3 with Dissolve(0.1)
    k "{i}(I’m going to give it all I’ve got! I’m doing this especially for you, Hiro!){/i}"

    scene cg white with Dissolve(2.0)

    a "GOAL!"

    a "And the winner is…"

    a "Team Keitaro!"


    scene bg_obstacle_day with fade
    show keitaro_pe at center
    show keitaro_sweat1 at center
    show keitaro sigh3 at center
    voice audio.keitaro_v_relief4
    play music greatest_memories_full loop
    play bgsound birds loop
    k "*pant* *pant*"

    show keitaro panic1 at center
    voice audio.keitaro_v_amazed4
    k "I… I can’t believe it… We really won…"

    show hiro_pe at left3
    show hiro amazed2 at left3
    with moveinleft

    voice audio.hiro_v_celebrate2
    hi "Keitaro, you did it! We won!"

    show keitaro surprised1 at center
    voice audio.keitaro_v_hiro10
    k "H-Hiro…!"

    show hiro grin1 at left3
    voice audio.hiro_v_mykeitaro1
    hi "That’s my Keitaro!"

    hi "*hugs tight*"

    show keitaro pain2 at center
    voice audio.keitaro_v_surprised1
    k "Hiro! You’re squeezing too tight!"

    hide hiro_pe
    hide hiro grin1
    show hiro2_pe at left3
    show hiro2 kiss1 at left3

    hi "Oops!"

    show keitaro_pe at right2
    show keitaro talking1 at right2
    show hiro2_pe at left2
    show hiro2 normal1 at left2
    with move

    voice audio.keitaro_v_gratitude2
    k "Thank you for cheering me on like that, Hiro! It gave me the extra push I needed to reach the goal!"

    show hiro2 compassion2 at left2
    voice audio.hiro_v_response1
    hi "Aww! You know I’d do anything for you, Keitaro!"
    hi "You’re my best friend after all!"

    show keitaro grin1 at right2
    voice audio.keitaro_v_agree3
    k "Y-You’re right, Hiro! Thanks for being there for me all the time!"

    voice audio.natsumi_v_keitaro7
    n "Keitaro!"

    show hiro2_pe at p5_2
    show hiro2 compassion2 at p5_2
    show keitaro_pe at p5_3
    show keitaro normal1 at p5_3
    with move

    show hunter_pe at p5_1
    show hunter smile1 at p5_1
    with moveinleft

    show natsumi_pe_wet at p5_4
    show natsumi amazed1 at p5_4
    show yoichi_pe at p5_5
    show yoichi smile1 at p5_5
    with moveinright

    hide hiro2_pe
    hide hiro2 compassion2
    show hiro_pe at p5_2
    show hiro normal1 at p5_2
    voice audio.natsumi_v_amazed1
    n "You were amazing out there!"

    show yoichi laugh2 at p5_5
    voice audio.yoichi_v_celebrate2
    yi "Yeah! We totally kicked their butts!"

    show hunter compassion2 at p5_1
    voice audio.hunter_v_celebrate2
    hu "I can’t believe we really did it...!"

    show yoichi playful3 at p5_5
    voice audio.yoichi_v_agree7a
    yi "I know, right?! I told you my muscles would do all the work!"

    show hiro grin2 at p5_2
    voice audio.hiro_v_scheming1
    hi "We got a great head start too, thanks to me!"

    show hunter shy1 at p5_1
    voice audio.hunter_v_conjunction2c
    hu "I know I lost our lead on my turn, but actually I’m just relieved I was able to finish."

    show natsumi laugh3 at p5_4
    voice audio.natsumi_v_agree3a
    n "That’s right, Hunter! We all did our best!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.taiga_v_angry1b
    t "This is all your fault!!!"

    play music foolish_trio loop
    hide keitaro_pe
    hide keitaro normal1
    hide hiro_pe
    hide hiro grin2
    hide hunter_pe
    hide hunter shy1
    hide yoichi_pe
    hide yoichi playful3
    hide natsumi_pe_wet
    hide natsumi laugh3
    with dissolve

    show lee_pe at p5_1
    show lee panic1 at p5_1
    show taiga_pe at p5_2
    show taiga angry2 at p5_2
    show eduard_pe at p5_3
    show eduard worry2 at p5_3
    show seto_pe at p5_4
    show seto hum4 at p5_4
    show felix_pe at p5_5
    show felix sad3 at p5_5
    with dissolve

    voice audio.taiga_v_impatient2a
    t "If you two weren’t so slow, we would’ve won against that stupid Keitaro by a landslide!"

    voice audio.eduard_v_request1a
    e "I-I’m sorry, Taiga! I really did do my best! But that ape was just way too wild for me to handle!"

    voice audio.lee_v_apology3
    l "I apologize for my shortcomings too, Taiga. I underestimated their physical aptitude… "

    voice audio.taiga_v_insult3e
    t "Shut up! I don’t want to hear any more of your lame excuses!"

    show felix worry1 at p5_5
    voice audio.felix_v_seto4
    f "Seto… Should we do something…?"

    show seto sigh1 at p5_4
    voice audio.seto_v_sigh1
    s "*sigh* Let them do whatever they want. After all, we did our parts fine, Felix."

    show taiga angry3 at p5_2
    voice audio.taiga_v_donteventhink1
    t "You think I’m gonna let you two off the hook?"

    show seto angry3 at p5_4
    voice audio.seto_v_angry4c
    s "Hey! Don't look at us! You’re the one who lost the final round."

    show felix worry3 at p5_5
    voice audio.felix_v_seto7
    f "S-Seto! Calm down! That’s not going to help at all…!"

    show seto annoyed1 at p5_4
    voice audio.seto_v_ugh1
    s "I can’t help it! This guy is way too full of himself!"

    show taiga panic4 at p5_2
    voice audio.taiga_v_angry2c
    t "Why you!!!"

    show felix sad9 at p5_5
    voice audio.felix_v_rush1
    f "Taiga looks really angry, Seto. Maybe we should get out of here and avoid causing any more trouble…"

    show seto angry6 at p5_4
    voice audio.seto_v_angry1b
    s "Yeah! Let’s go to Keitaro’s team! At least he isn’t a total douchebag like this guy!"

    show taiga annoyed3 at p5_2
    voice audio.taiga_v_wtf4
    t "What the fuck did you just say?!"

    voice audio.taiga_v_angry3a
    t "Don’t you two know that we just lost a bet against Keitaro?!"

    show seto confused2 at p5_4
    voice audio.seto_v_question4b
    s "A bet...?! What bet...?"

    show eduard angry4 at p5_3
    voice audio.eduard_v_sarcastic1
    e "T-That stupid Keitaro wants to see all of us grovel and humiliated in front of everyone!"

    show lee angry2 at p5_1
    voice audio.lee_v_agree1c
    l "Y-Yeah! He’s the real bully here!"

    hide taiga_pe
    hide taiga annoyed3
    show taiga2_pe at p5_2
    show taiga2 annoyed2 at p5_2
    voice audio.taiga_v_unsure6b
    t "Know what? Maybe your so-called friend wants to see you humiliated too!"
    t "That fake-ass, smug prick just tricked you both into being his friends! He doesn’t care about you two as long as he gets what he wants!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)

    show felix worry2 at p5_5
    voice audio.felix_v_doubt1
    f "W-What…? I-Is Keitaro really like that…?"

    show lee_pe at p10_6
    show lee angry2 at p10_6
    show taiga2_pe at p10_7
    show taiga2 confused6 at p10_7
    show eduard_pe at p10_8
    show eduard angry4 at p10_8
    show seto_pe at p10_9
    show seto confused2 at p10_9
    show felix_pe at p10_10
    show felix worry2 at p10_10
    with move

    show natsumi_pe_wet at p10_1
    show natsumi angry1 at p10_1
    show hunter_pe at p10_2
    show hunter normal1 at p10_2
    show keitaro_pe at p10_3
    show keitaro serious1 at p10_3
    show hiro_pe at p10_4
    show hiro serious1 at p10_4
    show yoichi_pe at p10_5
    show yoichi normal1 at p10_5
    with dissolve

    voice audio.keitaro_v_taiga1
    k "Taiga."

    show taiga2 angry7 at p10_7
    voice audio.taiga_v_annoyed2a
    t "Tsk!"

    show keitaro talking2 at p10_3
    voice audio.keitaro_v_worry3b
    k "We won fair and square. You gave us your word."
    k "Now you have to hold up your end of the deal."

    show taiga2 annoyed4 at p10_7
    voice audio.taiga_v_rage1
    t "You piece of shit… What do you want us to do? Kneel down and kiss your feet?"

    show eduard pain1 at p10_8
    voice audio.eduard_v_scared5
    e "Oh, this is dreadful! I’m not ready to be humiliated like this!"

    show lee tired4 at p10_6
    voice audio.lee_v_unsure3
    l "I can't believe how low we've stooped… This is the utmost disgrace!"

    show eduard talking2 at p10_8
    show lee talking2 at p10_6
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, you two! All I want is something from Taiga!"

    show taiga2 shy1 at p10_7
    voice audio.taiga_v_panic1
    t "What?! That’s not how this works! I’m not going to do this stupid bet!"

    show natsumi angry2 at p10_1
    voice audio.natsumi_v_conjunction2
    n "We’re the ones who get to decide that, Taiga. That’s what we agreed on. You’ve got to do what the winning team wants you to."

    show hunter shy2 at p10_2
    voice audio.hunter_v_doubt1
    hu "And you said it yourself, Taiga, there are no take backs."

    show hiro playful2 at p10_4
    voice audio.hiro_v_idea1
    hi "Oh, Keitaro! Make him dance around naked while calling himself an idiot in front of the scoutmasters! Haha! That’d be hilarious!"

    show yoichi excited2 at p10_5
    voice audio.yoichi_v_teasing1
    yi "If you want to punch his face a few times, let me! I’ll make sure to leave a mark!"

    hide keitaro_pe
    hide keitaro talking2
    show keitaro2_pe at p10_3
    show keitaro2 sad2 at p10_3

    show hiro surprised2 at p10_4
    show yoichi normal2 at p10_5
    voice audio.keitaro_v_stopit1
    k "No, guys… We shouldn’t do any of that… "

    hide taiga2_pe
    hide taiga2 surprised1
    show taiga_pe at p10_7
    show taiga panic6 at p10_7
    voice audio.taiga_v_angry2c
    t "WHY?! Is it because you pity me? You think that, just because you're giving me a free pass this time, it would change anything between us?"
    t "You think I can’t handle whatever bullshit you’re gonna do to me?!"

    show taiga annoyed2 at p10_7
    voice audio.taiga_v_youdontunderstand3
    t "I’m telling you! This will be your only chance to get back at me, so you better do your worst!"

    show keitaro2 worry3 at p10_3
    voice audio.keitaro_v_well2
    k "If I did that… we wouldn’t be any different from last year’s batch."
    k "I’m not going to make a scene here… We’ve got to do the right thing this time around."

    hide taiga_pe
    hide taiga annoyed2
    show taiga3_pe at p10_7
    show taiga angry2 at p10_7
    voice audio.taiga_v_wtf3
    t "What the fuck are you trying to say?"

    hide keitaro2_pe
    hide keitaro2 worry3
    show keitaro_pe at p10_3
    show keitaro worry2 at p10_3
    voice audio.keitaro_v_taiga1
    k "Taiga, for my side of the bet…"
    k "I want you to…"

    hide keitaro_pe
    hide keitaro worry2
    show keitaro2_pe at p10_3
    show keitaro2 sad2 at p10_3
    voice audio.keitaro_v_thinking1
    k "…just apologize for all the bad things you've said and done to everyone."

    play music summer_beetle_slow loop
    show keitaro2 compassion1 at p10_3
    k "I want us to start over. I want to be friends with you."

    show taiga awkward1 at p10_7
    t "...!"

    show eduard sad2 at p10_8
    voice audio.eduard_v_taiga9
    e "T-Taiga… Maybe this is a good idea…"

    show lee sad1 at p10_6
    voice audio.lee_v_compassion2b
    l "Indeed… We wouldn’t have to feel like outcasts anymore…"

    show taiga annoyed3 at p10_7
    voice audio.taiga_v_surprised4b
    t "Hngh..."

    hide taiga3_pe
    hide taiga annoyed3
    show taiga2_pe at p10_7
    show taiga2 angry5 at p10_7
    voice audio.taiga_v_agree3b
    t "Fine!"

    voice audio.taiga_v_apology2a
    t "I'm sorry."

    hide taiga2_pe
    hide taiga2 angry5
    show taiga_pe at p10_7
    show taiga angry3 at p10_7
    voice audio.taiga_v_angry4a
    t "But let me tell you this, you’ve just wasted your breath and your bet. I’ll never be friends with you!"

    show taiga angry2 at p10_7
    t "I’m gonna make sure that I don’t lose to you ever again!"

    hide taiga_pe
    hide taiga angry2
    with dissolve

    show eduard worry1 at p10_8
    show lee worry3 at p10_6
    voice audio.eduard_v_wait3
    e "T-Taiga, wait for us...!"

    hide eduard_pe
    hide eduard worry1
    hide lee worry3
    hide lee_pe
    with dissolve

    show natsumi_pe_wet at p7_1a
    show natsumi angry2 at p7_1a
    show hunter_pe at p7_2a
    show hunter shy2 at p7_2a
    show keitaro2_pe at p7_3a
    show keitaro2 sad1 at p7_3a
    show hiro_pe at p7_4a
    show hiro surprised2 at p7_4a
    show yoichi_pe at p7_5a
    show yoichi normal2 at p7_5a
    show seto_pe at p7_6a
    show seto confused2 at p7_6a
    show felix_pe at p7_7a
    show felix worry2 at p7_7a
    with move

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.keitaro_v_taiga7
    k "Taiga..."

    hide natsumi_pe_wet
    hide natsumi angry2
    show natsumi2_pe_wet at p7_1a
    show natsumi2 shy2 at p7_1a

    n "Are you alright, Keitaro?"

    show keitaro2 compassion1 at p7_3a
    voice audio.keitaro_v_compassion11
    k "Don’t worry. I’m okay."

    play music summer_beetle loop
    hide hiro_pe
    hide hiro surprised2
    show hiro2_pe at p7_4a
    show hiro2 sigh3 at p7_4a
    voice audio.hiro_v_sigh1
    hi "*sigh* I really don’t get what Taiga’s deal is."

    show seto worry3 at p7_6a
    voice audio.seto_v_unimpressed1
    s "That guy really is just stubborn as hell."

    show felix shy5 at p7_7a
    voice audio.felix_v_agree1b
    f "Yeah... He was so mean to me and Seto too…"

    show hiro2 pout2 at p7_4a
    voice audio.hiro_v_hmph1
    hi "It would've been so much more satisfying if we had made fun of him instead."

    hide yoichi_pe
    hide yoichi normal2
    show yoichi2_pe at p7_5a
    show yoichi2 tired3 at p7_5a
    voice audio.yoichi_v_sigh3
    yi "You could have at least let me give him the punch I offered - the little twerp had it coming!"

    hide hunter_pe
    hide hunter shy2
    show hunter2_pe at p7_2a
    show hunter2 compassion1 at p7_2a
    voice audio.hunter_v_angry5c1
    hu "Guys, please don’t forget what Keitaro said."

    hide hunter2_pe
    hide hunter2 compassion1
    show hunter_pe at p7_2a
    show hunter talking1 at p7_2a
    voice audio.hunter_v_well1
    hu "We did the right thing not getting back at Taiga. We showed that we're capable of being the better people here."

    hide keitaro2_pe
    hide keitaro2 compassion1
    show keitaro_pe at p7_3a
    show keitaro talking1 at p7_3a
    voice audio.keitaro_v_agree3
    k "That’s right! We shouldn’t let this bring us down!"
    k "We did our best so that we could show what Camp Buddy is all about!"
    k "Even Taiga’s group worked hard together as a team! I’m sure it’s more than enough to prove to Sir Goro that Scoutmaster Yoshi taught us well!"

    show felix compassion1 at p7_7a
    voice audio.felix_v_conjunction3b2
    f "Y-Yeah… When I saw everyone giving their best, I couldn’t help but do the same."

    show keitaro compassion1 at p7_3a
    voice audio.keitaro_v_dontworry1
    k "I know that Taiga is acting unreasonable right now, but I’m sure we’ll understand him one day!"

    show keitaro talking1 at p7_3a
    voice audio.keitaro_v_glad1
    k "Either way, I’m so glad to hear this from you, guys. It’s great that we all want to try and start over."

    show hiro2 compassion1 at p7_4a
    voice audio.hiro_v_mykeitaro1
    hi "It’s because of you, Keitaro. If it weren’t for you, we wouldn’t even consider giving him a second chance."

    show natsumi2 smile2 at p7_1a
    voice audio.natsumi_v_ithinkso2
    n "Yeah! It’s amazing how mature you are at handling things like this! "

    show hunter smile2 at p7_2a
    voice audio.hunter_v_gratitude2
    hu "I’m so thankful to have a friend like you, Keitaro."

    hide yoichi2_pe
    hide yoichi2 tired3
    show yoichi_pe at p7_5a
    show yoichi pain1 at p7_5a
    voice audio.yoichi_v_surprised2b
    yi "GAH! Enough of all this cheesy stuff already! "

    show natsumi2_pe_wet at p9_1
    show natsumi2 smile2 at p9_1
    show hunter_pe at p9_2
    show hunter talking1 at p9_2
    show keitaro_pe at p9_3
    show keitaro talking1 at p9_3
    show hiro2_pe at p9_4
    show hiro2 compassion1 at p9_4
    show yoichi_pe at p9_5
    show yoichi pain1 at p9_5
    show seto_pe at p9_6
    show seto worry3 at p9_6
    show felix_pe at p9_7
    show felix compassion1 at p9_7
    with move

    show aiden_camp at p9_8
    show aiden normal1 at p9_8
    with dissolve

    voice audio.aiden_v_laugh1
    a "Well, lookie here~!"

    show aiden grin1 at p9_8
    a "The scoutmasters have been observing how your two teams worked together, and I can definitely say they were really impressed!"

    show aiden talking1 at p9_8
    voice audio.aiden_v_celebrate1
    a "You can all sit down, relax, and watch the rest of the sportsfest for now! It’s the other campers’ turn to compete!"
    a "Calling Cabin Two! Get into your positions!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade

    k "{i}And so the program continued, with the other teams competing against each other with enthusiasm and sportsmanship.{/i}"
    k "{i}Everyone was cheering and having fun with the special activity Scoutmaster Yoshi prepared.{/i}"
    k "{i}It’s easy to say that the Camp Buddy Sportsfest went better than I could have ever expected!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_day_to_sunset()
    $ renpy.pause (2.0, hard=True)

    scene bg_obstacle_sunset with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show yuri_camp_cap at p4_1
    show yuri normal1 at p4_1
    show aiden_camp at p4_2
    show aiden normal1 at p4_2
    show yoshinori_camp2 at p4_3
    show yoshinori normal1 at p4_3
    show goro2_casual at p4_4
    show goro2 normal1 at p4_4

    voice audio.yoshinori_v_greeting2
    yo "May I have everyone’s attention please?"
    yo "This has been a spectacular day for all of us! "

    hide yoshinori_camp2
    hide yoshinori normal1
    show yoshinori2_camp2 at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_amazed3
    yo "As your scoutmaster, I couldn’t be prouder of each and every one of you for exhibiting teamwork and sportsmanship."
    yo "This special activity would not have been possible without all of your cooperation!"

    show yuri confident2 at p4_1
    voice audio.yuri_v_conjunction4
    yu "But before we all officially conclude this event, we’ve got to clean up the obstacle course together!"
    yu "I’m sure that’s fine with all of you, right?"

    hide yoshinori2_camp2
    hide yoshinori2 talking1
    show yoshinori_camp2 at p4_3
    show yoshinori surprised1 at p4_3
    voice audio.yoshinori_v_yuri3
    yo "Y-Yuri! They are all exhauste-"

    show yuri grin1 at p4_1
    voice audio.yuri_v_yoshinori7
    yu "It’s okay, Yoshi! You’ve done more than enough. Let the campers help you with the rest at least."

    show yoshinori compassion2 at p4_3
    voice audio.yoshinori_v_isee1
    yo "I understand… Thanks, Yuri."

    show aiden laugh1 at p4_2
    voice audio.aiden_v_confident3
    a "Don’t worry, though! I’ll make sure to cook something extra special tonight for all of ya!"

    voice audio.aiden_v_conjunction2a
    a "I’m sure you guys are gonna be super hungry after all that cleaning, not to mention all the running and jumping all day."

    show yuri talking1 at p4_1
    voice audio.yuri_v_rush2a
    yu "Alright, everyone! Get your cleaning equipment and let’s tidy this place up!"

    hide yuri_camp_cap
    hide yuri talking1
    hide aiden_camp
    hide aiden laugh1
    hide yoshinori_camp2
    hide yoshinori compassion2
    hide goro2_casual
    hide goro2 normal1

    show natsumi_pe_wet at p5_1
    show natsumi talking1 at p5_1
    show yoichi_pe at p5_2
    show yoichi smile1 at p5_2
    show hunter_pe at p5_3
    show hunter smile1 at p5_3
    show hiro_pe at p5_4
    show hiro normal1 at p5_4
    show keitaro_pe at p5_5
    show keitaro normal1 at p5_5
    with dissolve

    voice audio.natsumi_v_isntitgreat1
    n "Looks like the scoutmasters are pleased with today’s activity!"

    show hiro laugh1 at p5_4
    voice audio.hiro_v_celebrate1
    hi "Your plan really worked out well, Keitaro!"

    hide yoichi_pe
    hide yoichi smile1
    show yoichi2_pe at p5_2
    show yoichi2 confident2 at p5_2
    voice audio.yoichi_v_hehe1
    yi "I bet that old man is gonna change his mind about closing this camp!"

    show keitaro grin1 at p5_5
    voice audio.keitaro_v_gratitude1
    k "Thank you again, everyone. I hope what we did was enough for Sir Goro to reconsider his decision."

    hide hunter_pe
    hide hunter smile1
    show hunter2_pe at p5_3
    show hunter2 compassion2 at p5_3
    voice audio.hunter_v_thinking1
    hu "It won’t help thinking about it too much… What’s important is that we did what we could."

    voice audio.keitaro_v_agree3
    k "T-That’s right...!"

    hide natsumi_pe_wet
    hide natsumi talking1
    show natsumi2_pe_wet at p5_1
    show natsumi2 talking4 at p5_1
    voice audio.natsumi_v_conjunction1
    n "Anyway, the day isn’t over just yet! We need to help the scoutmasters clean up!"

    voice audio.natsumi_v_request3
    n "Yoichi, Hunter! Could you help me get the cleaning equipment?"

    show yoichi2 annoyed4 at p5_2
    voice audio.yoichi_v_sigh3
    yi "Ugh… Do we really have to?"

    show hunter2 talking3 at p5_3
    voice audio.hunter_v_doubt4
    hu "You should get changed as well, Natsumi. You’re still soaked from your race."

    hide natsumi2_pe_wet
    hide natsumi2 talking4
    show natsumi_pe_wet at p5_1
    show natsumi compassion5 at p5_1
    voice audio.natsumi_v_rush3
    n "Oh, that’s right! Haha! Let’s go then!"

    hide natsumi_pe_wet
    hide natsumi compassion5
    hide yoichi2_pe
    hide yoichi2 annoyed4
    hide hunter2_pe
    hide hunter2 talking3
    with dissolve

    show keitaro_pe at center
    show keitaro grin1 at center
    show hiro_pe at left
    show hiro laugh1 at left
    with move

    show yuri_camp_cap at right
    show yuri normal1 at right
    with dissolve

    voice audio.yuri_v_greeting2
    yu "Hello there, lovebirds!"

    show keitaro talking2 at center
    voice audio.keitaro_v_surprised12
    k "Oh…! Ms. Yuri!"

    hide hiro_pe
    hide hiro laugh1
    show hiro2_pe at left
    show hiro2 confused2 at left
    voice audio.hiro_v_question2
    hi "L-Lovebirds…?"

    show yuri surprised1 at right
    voice audio.yuri_v_surprised1b
    yu "Oh my! Did I interrupt something?!"

    show keitaro smile1 at center
    voice audio.keitaro_v_disagree33c
    k "No, not at all...!"

    show yuri compassion1 at right
    voice audio.yuri_v_thinking2
    yu "I was watching you two closely during your race earlier…"
    yu "Calling out each other’s names with so much passion, so much raw emotion!"

    hide yuri_camp_cap
    hide yuri compassion1
    show yuri2_camp_cap at right
    show yuri2 fangirl13 at right
    show keitaro surprised2 at center
    show hiro2 surprised2 at left
    voice audio.yuri_v_kyaa3
    yu "It’s so… KYAAAA!!!" with vpunch

    show hiro2 confused1 at left
    voice audio.hiro_v_thinking1
    hi "Uhh…. Are we really going through this again?"

    hide yuri2_camp_cap
    hide yuri2 fangirl13
    show yuri_camp_cap at right
    show yuri surprised2 at right
    voice audio.yuri_v_ohdear2
    yu "Oh dear! Please excuse me! I almost forgot why I approached you two."

    show yuri talking1 at right
    yu "Everyone has already started cleaning, and I noticed that you two haven’t gotten busy helping yet!"

    hide keitaro_pe
    hide keitaro surprised2
    show keitaro2_pe at center
    show keitaro2 sad2 at center
    voice audio.keitaro_v_thinking1
    k "Ah! We really want to help, Scoutmaster Yuri. Where should we start?"

    voice audio.yuri_v_conjunction5a
    yu "How about sweeping up all that sand from the track? It’s gotten really messy from the running today."

    hide hiro2_pe
    hide hiro2 confused1
    show hiro_pe at left
    show hiro laugh1 at left
    voice audio.hiro_v_agree3a
    hi "Alright, Ms. Yuri! You can leave that to me and Keitaro!"

    voice audio.yuri_v_scheming1
    yu "Okay! Have fun, you two!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade

    play sound sweep
    $ renpy.pause (1.0, hard=True)

    play sound sweep
    $ renpy.pause (1.0, hard=True)

    scene obstacle_sunset with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop


    show keitaro_pe at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_relief2
    k "Whew! I think that’s clean enough!"

    show keitaro normal1 at center
    k "I think I did a pretty good job today! The obstacle course is as clean as a whistle!"

    show keitaro_pe at right2
    show keitaro normal1 at right2
    with move

    show hiro_pe at left2
    show hiro grin2 at left2
    with moveinleft

    voice audio.hiro_v_keitarosexy1a2
    hi "Hey, cutie!"

    hide keitaro_pe
    hide keitaro normal1
    show keitaro2_pe at right2
    show keitaro2 confused2 at right2
    voice audio.keitaro_v_surprised5
    k "W-What…? Did you just call me… cutie?"

    show hiro smile1 at left2
    voice audio.hiro_v_agree2b
    hi "Yup!"

    show hiro talking2 at left2
    hi "Are you finished cleaning over here?"

    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_conjunction2c
    k "A-Ah, yeah. I’m just about done with this spot."

    show hiro talking2 at left2
    voice audio.hiro_v_celebrate1
    hi "Whew! Then I guess we’re really done for today!"

    show keitaro2 compassion1 at right2
    voice audio.keitaro_v_agree2
    k "Y-Yeah…"

    show keitaro_sweat2 at right2
    show keitaro2 thinking3 at right2
    k "{i}(What’s wrong with me…? Why did it feel so awkward when Hiro called me cutie…?){/i}"

    show keitaro2 pain2 at right2
    k "{i}(I can’t stop thinking about it!){/i}"

    hide hiro_pe
    hide hiro talking2
    show hiro2_pe at left2
    show hiro2 confused1 at left2
    voice audio.hiro_v_compassion1c
    hi "Are you alright, Keitaro?"

    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_response4
    k "Yeah! I’m fine...!"

    voice audio.hiro_v_keitaro10
    hi "But you look so tense, Keitaro. Look at you… You’re sweating a lot!"

    show keitaro2 laugh2 at right2
    voice audio.keitaro_v_thinking2
    k "Ah! I’m probably just tired! You know, with the sportsfest, cleaning and all!"

    hide hiro2_pe
    hide hiro2 confused1
    show hiro_pe at left2
    show hiro amazed2 at left2
    voice audio.hiro_v_idea5
    hi "How about we take a bath together after this, just like the good ol’ days!"

    show keitaro2 shy3 at right2
    voice audio.keitaro_v_question6
    k "B-Bath?!"

    show hiro confused3 at left2
    voice audio.hiro_v_thinking3a
    hi "There you go, acting all weird again! It’s just like the other day when we took a shower with everyone."

    voice audio.keitaro_v_denial4
    k "N-No, I’m not! I wasn’t acting weird at all..!"

    show hiro talking3 at left2
    voice audio.hiro_v_conjunction2c
    hi "Keitaro, you’re my best friend. I’ve known you long enough to tell when something’s bothering you."


    voice audio.hiro_v_scheming1
    hi "You seriously think I don’t know why you nervously ran into that cubicle after seeing everyone naked?"

    hide keitaro2_pe
    hide keitaro_sweat2
    hide keitaro2 shy2
    show keitaro2_pe_blush1 at right2
    show keitaro2 panic1 at right2
    show keitaro_sweat2 at right2
    voice audio.keitaro_v_question7
    k "W-What?! "
    k "{i}(Oh no! Don’t tell me Hiro knows exactly what I did back in the showers!){/i}"

    show hiro laugh3 at left2
    voice audio.hiro_v_laugh1
    hi "Hahaha! So it IS true!"
    hi "You DID do it in the shower!"

    hide keitaro2_pe_blush1
    hide keitaro2 panic1
    hide keitaro_sweat2
    show keitaro_pe_blush1 at right2
    show keitaro_sweat1 at right2
    show keitaro panic2 at right2
    voice audio.keitaro_v_surprised1d
    k "H-How did you know about that?!"

    show hiro playful2 at left2
    voice audio.hiro_v_boastful1
    hi "I told you! I’ve known you for so long!"

    show hiro laugh3 at left2
    voice audio.hiro_v_laugh2
    hi "It’s also written all over your face, Keitaro! Hahaha!"

    hide keitaro_pe_blush1
    hide keitaro_sweat1
    hide keitaro panic2
    show keitaro_pe_blush2 at right2
    show keitaro_sweat1 at right2
    show keitaro pain1 at right2
    voice audio.keitaro_v_hiro6
    k "H-Hey! Stop teasing me, Hiro!"

    hide hiro_pe
    hide hiro laugh3
    show hiro_pe_blush1 at left2
    show hiro compassion1 at left2
    voice audio.hiro_v_sad3
    hi "Aww! But you’re really cute when you’re like this, Keitaro~"

    show keitaro pain2 at right2
    k "{i}(There he goes again, calling me cute! I’m starting to feel all weird again! What should I do?!){/i}"

    $ working = False
    $ shuffle_menu()
    menu:
        k "{i}(There he goes again, calling me cute! I’m starting to feel all weird again! What should I do?!){fast}{/i}"
        "Reject Hiro.":
            $ working = True
            $ score_hiro -= 1
            show keitaro shy2 at right2
            voice audio.keitaro_v_stopit1
            k "Hiro, please stop teasing me!"

            hide keitaro_pe_blush2
            hide keitaro_sweat1
            hide keitaro shy2
            show keitaro2_pe_blush2 at right2
            show keitaro_sweat2 at right2
            show keitaro2 sad6 at right2
            voice audio.keitaro_v_hiro6
            k "You’re making me feel weird…"
        "Avoid the topic.":
            $ working = True
            show keitaro shy2 at right2
            voice audio.keitaro_v_stopit1
            k "C-Can we not talk about that anymore?"

            hide keitaro_pe_blush2
            hide keitaro_sweat1
            hide keitaro shy2
            show keitaro2_pe_blush2 at right2
            show keitaro_sweat2 at right2
            show keitaro2 sad6 at right2
            voice audio.keitaro_v_hiro6
            k "You’re making me feel weird…"
        "Scold Hiro.":
            $ working = True
            $ score_hiro -= 1
            show keitaro shy3 at right2

            k "This is your fault, Hiro!"

            hide keitaro_pe_blush2
            hide keitaro_sweat1
            hide keitaro shy3
            show keitaro2_pe_blush2 at right2
            show keitaro_sweat2 at right2
            show keitaro2 sad6 at right2
            voice audio.keitaro_v_hiro6
            k "You’re making me feel weird…"
        "Compliment Hiro.":
            $ working = True
            $ score_hiro += 1
            hide keitaro_pe_blush2
            hide keitaro_sweat1
            hide keitaro pain2
            show keitaro2_pe_blush2 at right2
            show keitaro_sweat2 at right2
            show keitaro2 sad6 at right2
            voice audio.keitaro_v_well2
            k "W-Well… You actually sound sexy right now."

            voice audio.keitaro_v_hiro7
            k "And it’s making me feel weird…"

    show hiro playful1 at left2
    voice audio.hiro_v_sarcastic3
    hi "Oh really…?"

    show hiro_pe_blush1 at left3
    show hiro playful3 at left3
    with move

    hi "Do you feel weird over here?"
    hi "*grabs Keitaro’s crotch*"

    hide keitaro2_pe_blush2
    hide keitaro_sweat2
    hide keitaro2 sad6
    show keitaro_pe_blush2 at right2
    show keitaro_sweat1 at right2
    show keitaro shy2 at right2
    voice audio.keitaro_v_panic3
    k "W-Whaa..!" with vpunch

    show hiro compassion1 at left3
    voice audio.hiro_v_relief2
    hi "Hey, hey, calm down~"

    voice audio.hiro_v_compassion2
    hi "It’s totally normal what you did back in the shower…"
    hi "I do it from time to time, too."

    show hiro playful2 at left3
    voice audio.hiro_v_idea4
    hi "And that just gives me an idea on what reward I’d like you to give me~"

    show keitaro_pe_blush2 at right3
    show keitaro_sweat1 at right3
    show keitaro shy2 at right3
    with move
    show hiro relief4 at left3
    voice audio.hiro_v_waitingfor4
    hi "*puts Keitaro’s hand on his crotch*"

    show keitaro awkward1 at right3
    voice audio.keitaro_v_hiro7
    k "H-Hiro… You’re…"

    k "{i}(I can feel Hiro’s bulge twitching against my hand…){/i}"

    show keitaro shy1 at right3
    k "{i}(I want to put my hand inside those tight shorts and touch his-){/i}"

    show hiro compassion2 at left3
    voice audio.hiro_v_compassion2
    hi "See, Keitaro? I feel the same way…"

    show hiro confident1 at left3
    hi "*fondles Keitaro’s crotch*"

    show keitaro sad5 at right3
    voice audio.keitaro_v_aah2
    k "A-Aah..! H-Hiro…"

    show hiro compassion1 at left3
    voice audio.hiro_v_keitarosexy1a2
    hi "Keitaro..."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}The situation was quickly getting out of hand!{/i}"
    k "{i}Hiro suddenly knelt in front of me and then pulled my shorts down…{/i}"
    k "{i}I didn’t know that Hiro was capable of doing something like this!{/i}"

    jump day8_hiro_1

label day8_hiro_aftersx:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene obstacle_sunset with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show hiro_pe_blush1 at left2
    show hiro normal1 at left2
    show keitaro_pe_blush1 at right2
    show keitaro shy1 at right2
    k "..."

    k "{i}(Hiro is my best friend… I don’t know if we should’ve done what we just did…){/i}"

    show keitaro sigh4 at right2
    k "{i}(But what confused me the most is that… When Hiro was doing it with me, it felt so much better than doing it alone in the shower…){/i}"
    k "{i}(I never thought that I wanted to do things like that with him…){/i}"

    show keitaro pain2 at right2
    k "{i}(And what was even weirder was… I wanted more.){/i}"

    hide hiro_pe_blush1
    hide hiro normal1
    show hiro2_pe_blush1 at left2
    show hiro2 confused2 at left2
    voice audio.hiro_v_keitaro9
    hi "Keitaro…?"

    show keitaro surprised2 at right2
    voice audio.keitaro_v_aah3
    k "A-Aah… Sorry for spacing out again, Hiro..!"

    show hiro2 compassion1 at left2
    voice audio.hiro_v_compassion1a
    hi "It felt good, right?"

    hide keitaro_pe_blush1
    hide keitaro surprised2
    show keitaro2_pe_blush1 at right2
    show keitaro_sweat2 at right2
    show keitaro2 shy1 at right2
    voice audio.keitaro_v_agree4a
    k "Y-Yeah… That was my first time doing it with someone else…"

    show hiro2 kiss1 at left2

    hi "Me too! It was my first time too!"
    hi "But… I’m really glad that it was with you!"

    voice audio.keitaro_v_hiro11
    k "Hiro..."

    show hiro2 surprised3 at left2
    voice audio.hiro_v_conjunction3
    hi "Well, if you don’t mind, I need to get these cum stains off my shirt! I wouldn’t want anyone seeing it and getting suspicious!"
    hi "I’ll head over to the bathroom, okay?"

    hide keitaro_sweat2
    hide keitaro2_pe_blush1
    hide keitaro2 shy1
    show keitaro_pe_blush1 at right2
    show keitaro surprised1 at right2
    voice audio.keitaro_v_agree3
    k "Y-Yeah! You definitely should! I’ll wait for you here!"

    hide hiro2_pe_blush1
    hide hiro2 surprised3
    show hiro_pe_blush1 at left2
    show hiro laugh1 at left2
    voice audio.hiro_v_goodbye1
    hi "Alright, Keitaro! I’ll be right back!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide hiro_pe_blush1
    hide hiro laugh1
    with dissolve

    hide keitaro_pe_blush1
    hide keitaro surprised1
    show keitaro2_pe_blush1 at right2
    show keitaro2 shy1 at right2
    voice audio.keitaro_v_hiro7
    k "Hiro..."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bathroom_sunset with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu

    show hiro2_pe_blush1 at center
    show hiro2 sigh3 at center
    voice audio.hiro_v_inhale1a
    hi "*pant* *pant*"

    hide hiro2_pe_blush1
    hide hiro2 sigh3
    show hiro_pe_blush1 at center
    show hiro laugh3 at center
    voice audio.hiro_v_satisfied2
    hi "I did it… I finally did it..!"

    show hiro pain3 at center
    hi "Crap, my heart won’t stop pounding!"

    show hiro angry1 at center
    voice audio.hiro_v_sympathy1
    hi "Calm down, Hiro!"

    show hiro tired1 at center
    hi "*pant* *pant*"

    play music autumn_racoon loop
    show hiro laugh3 at center
    voice audio.hiro_v_happy1
    hi "WOOHOO!!" with vpunch
    hi "YES! YES! YES!"

    voice audio.hiro_v_celebrate2
    hi "I REALLY FREAKING DID IT!" with vpunch



    hi "Oh god… Keitaro’s dick was so cute!"

    voice audio.hiro_v_scheming1
    hi "It’s not too big and it’s not that small either! It’s so perfect!"
    hi "I thought I was the one who was gonna cum first when my tongue touched the tip!"

    show hiro craving1 at center
    voice audio.hiro_v_mmm3
    hi "I wanted to suck the whole thing so bad… But I didn’t want Keitaro to think that I’m too wild…"
    hi "He obviously felt good, though! I’ll never forget those sexy moans when I was doing that to him!"
    hi "And he didn’t resist at all! He was so into it as well!"

    show hiro craving2 at center
    voice audio.hiro_v_relief5
    hi "Fwaah… His taste is still inside my mouth and all around my throat…"
    hi "Now, I kinda don’t want to wash his cum from my shirt!"

    hide hiro_pe_blush1
    hide hiro craving2
    show hiro2_pe at center
    show hiro2 awkward4 at center
    show hiro_sweat2 at center
    voice audio.hiro_v_surprised1a
    hi "Oh wait… This uniform doesn’t belong to me… I should really wash this out."

    play sound tapwater
    hide hiro2_pe
    hide hiro2 awkward4
    hide hiro_sewat2
    show hiro_pe_blush1 at center
    show hiro pain3 at center
    voice audio.hiro_v_amazed4
    hi "This is such a huge step in my relationship with Keitaro! "
    hi "I should’ve done this sooner!"


    voice audio.hiro_v_scheming1
    hi "Hehe~ I’ll make sure to do this again with him whenever we get the chance!"

    $ renpy.music.stop(channel='music', fadeout = 1.0)
    $ renpy.pause (1.0, hard=True)
    play sound doorclose

    show hiro surprised3 at center

    hi "Oh! That must be Keitaro! He must have gotten impatient waiting on me."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu

    show hiro2_pe at center
    show hiro2 awkward1 at center
    voice audio.hiro_v_laugh2
    hi "Hehe, Keitaro! Sorry I took quite a lo-"

    show hiro2_pe at right
    show hiro2 awkward1 at right
    with move

    show taiga2_pe at left
    show taiga2 awkward2 at left
    t "...!"

    hide hiro2_pe
    hide hiro2 awkward1
    show hiro_pe at right
    show hiro surprised3 at right
    voice audio.hiro_v_taiga2
    hi "T-Taiga..?!"

    voice audio.taiga_v_rage1
    t "Ah, shit!"

    show hiro angry1 at right
    voice audio.hiro_v_panic4
    hi "What are you doing in our cabin?"


    show taiga2 talking1 at left
    voice audio.taiga_v_i1
    t "Oh, I thought this was our room..!"

    show taiga2 laugh3 at left
    voice audio.taiga_v_goodbye2a
    t "See ya later, bye!"

    hide taiga2_pe

    hide taiga2 laugh3
    play sound doorclose

    hide hiro_pe
    hide hiro angry1
    show hiro2_pe at right
    show hiro2 confused1 at right
    voice audio.hiro_v_thinking1
    hi "What the hell was that..?"

    hide hiro2_pe
    hide hiro2 confused1
    show hiro_pe at right
    show hiro pout4 at right
    voice audio.hiro_v_suspicious1
    hi "Something seems fishy… Taiga’s not dumb enough to confuse our room with theirs."
    hi "I should see what that guy is up to…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show lee_pe at left
    show lee worry1 at left
    show taiga_pe at center
    show taiga angry2 at center
    show eduard_pe at right
    show eduard sad1 at right
    voice audio.taiga_v_felseto7
    t "I thought you two were supposed to be on the lookout!"

    show eduard worry1 at right
    voice audio.eduard_v_taiga3
    e "We were! We made sure no one entered that godforsaken cabin!"

    show taiga angry3 at center
    voice audio.taiga_v_angry3b
    t "That stupid noisy guy who’s always with Keitaro was just standing there! I even had to make a stupid excuse to get myself off the hook!"

    show taiga angry6 at center
    voice audio.taiga_v_insult1a
    t "You dunderheads didn’t even look to see if someone was already inside!"

    show lee shy1 at left
    voice audio.lee_v_worry2b
    l "How are we going to get ‘it’ then?"

    show taiga annoyed2 at center
    voice audio.taiga_v_thinking1a
    t "I should be the one asking that! You’re the one with brains. You go think of something!"

    show lee worry2 at left
    voice audio.lee_v_thinking1
    l "I don’t think it would be possible to try again for today. We should just try again next time."

    show taiga angry2 at center
    voice audio.taiga_v_worry1a
    t "Next time?! I won’t be able to wait 'til next time! I need to see ‘that’ now!"

    show eduard confused1 at right
    voice audio.eduard_v_conjunction1b
    e "What are we going to do with ‘that’ anyway…?"

    voice audio.lee_v_agree2b
    l "Yes. Please let us know the purpose of this mission first, Taiga. We will be able to assist you better if we know what ‘that’ is for."

    show taiga annoyed3 at center
    voice audio.taiga_v_angry3a
    t "Grrr! This is bullshit! It’s no use explaning to you two! "

    show taiga annoyed4 at center

    t "Mission abort!"

    $ renpy.music.stop(channel='music', fadeout = 1.0)
    hide lee_pe
    hide lee worry1

    hide taiga_pe
    hide taiga annoyed4
    hide eduard_pe
    hide eduard confused1
    with dissolve

    show hiro_pe at center
    show hiro annoyed3 at center
    with dissolve
    voice audio.hiro_v_annoyed2
    hi "I knew it! They’re stirring up trouble again!"

    show hiro pout1 at center
    voice audio.hiro_v_thinking3a
    hi "It sounded like they were trying to get something from our cabin."

    hide hiro_pe
    hide hiro pout1
    show hiro2_pe at center
    show hiro2 sigh2 at center
    hi "…Though it won’t help if I get angry at them. Keitaro would be disappointed in me."

    show hiro2 serious2 at center
    hi "I should just stay alert for now!"

    show hiro2 surprised1 at center
    voice audio.hiro_v_conjunction2d
    hi "Oh, but I almost forgot about the most important thing!"

    hide hiro2_pe
    hide hiro2 surprised1
    show hiro_pe at center
    show hiro grin3 at center
    voice audio.hiro_v_laugh2
    hi "I just scored with Keitaro!"
    hi "I won’t let anything ruin this day!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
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
    play music time_to_get_some_rest loop

    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    show goro2_casual at p4_2
    show goro2 normal1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori_sweat1 at p4_3
    show yoshinori serious1 at p4_3
    show aiden_camp at p4_4
    show aiden normal2 at p4_4
    voice audio.goro_v_agree3b
    g "I’ve gathered you all here today to inform you of my conclusion, regarding today’s event. "
    yo "*gulp*"

    show aiden compassion1 at p4_4
    voice audio.aiden_v_laugh1
    a "Hehe. Calm down, Yoshi~"

    show goro2 confident5 at p4_2
    voice audio.goro_v_impressed1a
    g "And I’m pleased to announce that this event truly was successful, and exceeded all my expectations. "

    show yoshinori surprised2 at p4_3
    yo "...!"

    show goro2 talking3 at p4_2
    voice audio.goro_v_improvements1
    g "What I saw today was the opposite of what happened at last year’s event. "
    g "It was obvious how carefully and thoroughly everything was planned. "
    g "The obstacle course was very well constructed, and it was highly interactive without compromising safety."
    g "I also noticed the first-aid booth on site. Not to mention the well-thought-out meal for the exhausted campers afterwards. "

    show goro2 relief5 at p4_2
    voice audio.goro_v_conjunction3a
    g "Most importantly, I saw how each of the campers worked together as a team to achieve a common goal."
    g "This truly exemplifies what the scouts have learned within the past few days. "

    show goro2 relief6 at p4_2
    voice audio.goro_v_confident4
    g "The new recruits of this batch have even been getting along exceptionally well with our older recruits. "

    show yuri compassion2 at p4_1
    voice audio.yuri_v_surprised2a
    yu "You seem happy, Dad."

    show aiden talking2 at p4_4
    voice audio.aiden_v_goro20
    a "Oh yeah! It’s been so long since I saw Gramps smile like that!"

    show goro2 confused2 at p4_2
    voice audio.goro_v_confused3a
    g "Did you just call me Gramps?!"

    hide yoshinori_camp
    hide yoshinori_sweat1
    hide yoshinori surprised2
    show yoshinori2_camp at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_gratitude2
    yo "T-Thank you so much for your compassionate feedback, sir! I appreciate it!"

    hide goro2_casual
    hide goro2 angry1
    show goro_casual at p4_2
    show goro smile1 at p4_2
    voice audio.goro_v_amazed1a
    g "You don’t need to thank me. You were the one who made this possible."

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p4_3
    show yoshinori talking6 at p4_3
    voice audio.yoshinori_v_goro2
    yo "I don’t deserve all of these compliments, sir!"

    hide aiden_camp
    hide aiden talking2
    show aiden2_camp at p4_4
    show aiden2 compassion2 at p4_4
    voice audio.aiden_v_rush3e
    a "C’mon, Yoshi! Isn’t this what we were all working hard for?"

    show yuri compassion1 at p4_1
    voice audio.yuri_v_agree1c
    yu "That’s right, Yoshi! Keep your chin up! You deserve this!"

    show yoshinori compassion2 at p4_3
    voice audio.yoshinori_v_gratitude3b
    yo "Thank you again..."

    show goro compassion1 at p4_2
    g "..."

    show goro confident6 at p4_2
    voice audio.goro_v_confident3
    g "Heh. This honestly seems way too hard to believe."

    show goro talking3 at p4_2
    g "I almost thought that you’d bribed those boys into putting up a good show for me. "

    show yuri surprised3 at p4_1
    voice audio.yuri_v_goro1b
    yu "Dad! You know Yoshi would never do such a thing!"

    hide aiden2_camp
    hide aiden2 compassion2
    show aiden_camp at p4_4
    show aiden pout2 at p4_4
    voice audio.aiden_v_agree1a
    a "Yeah, Pops! Yoshi is the most honest and righteous man I’ve ever met!"

    show goro relief2 at p4_2
    voice audio.goro_v_laugh1
    g "Hehe… I can’t disagree with that."

    hide aiden_camp
    hide aiden pout2
    show aiden2_camp at p4_4
    show aiden2 thinking2 at p4_4
    voice audio.aiden_v_conjunction5b
    a "Besides, I’ve never actually seen the campers work together like that. Did you see their faces all through the activity?"

    show aiden2 laugh1 at p4_4
    voice audio.aiden_v_laugh2
    a "They were all laughing and smiling like it was the best day of their lives!"


    a "You should learn a thing or two from them, Gramps! Smiling actually suits you! "

    show goro confused1 at p4_2
    voice audio.goro_v_thinking2b
    g "Don’t you have work to do in the mess hall?"

    show aiden2 surprised3 at p4_4
    voice audio.aiden_v_surprised4b
    a "Oh, crap! That reminds me, I left the oven on!"

    show yuri worry3 at p4_1
    voice audio.yuri_v_ohdear2
    yu "Again, Aiden?! "

    show aiden2 whistle1 at p4_4
    voice audio.aiden_v_point1c
    a "It’s not my fault! You guys were the ones who dragged me into this meeting even though I’m not a scoutmaster! "

    voice audio.yuri_v_conjunction5a
    yu "You could’ve at least turned it off before tagging along!"
    yu "Come on, we’d better turn it off before the whole mess hall catches fire!"

    hide yuri_camp
    hide yuri worry3
    hide aiden2_camp
    hide aiden2 whsitle1
    with moveoutleft

    show yoshinori_camp at center
    show yoshinori compassion2 at center
    with move

    voice audio.yoshinori_v_goro3
    yo "I’ll go follow them, sir!"

    $ renpy.music.stop(channel='music', fadeout = 1.0)

    hide goro_casual
    hide goro annoyed1
    show goro2_casual at p4_2
    show goro2 talking1 at p4_2
    voice audio.goro_v_yoshinori5
    g "Wait. Stay here, Yoshinori."

    show yoshinori_camp at p4_3
    show yoshinori confused1 at p4_3
    with move

    voice audio.yoshinori_v_sir1b
    yo "S-Sir Goro…?"

    play music fireside_fast loop
    show goro2 relief2 at p4_2
    voice audio.goro_v_amazed1c
    g "Congratulations."

    show yoshinori surprised1 at p4_3
    voice audio.yoshinori_v_gratitude3b
    yo "A-Ah…! T-Thank you again, sir!"

    show goro2 talking1 at p4_2
    voice audio.goro_v_thinking1a
    g "I wanted to bring up the small situation that occurred earlier."
    g "We both saw that argument between the first two competing groups."

    show yoshinori serious1 at p4_3
    voice audio.yoshinori_v_agree5a
    yo "Y-Yes, sir."
    yo "I wanted to ask you something about that… "

    show yoshinori talking2 at p4_3
    yo "Why did you stop me from intruding in their fight?"

    show goro2 confused1 at p4_2
    voice audio.goro_v_thinking2a
    g "I was already expecting another mess to occur again this year."

    show goro2 confused2 at p4_2
    g "And I wanted to see how these ‘new scouts’ would handle that kind of situation."

    show goro2 thinking6
    voice audio.goro_v_cocky2
    g "I am truly surprised at how that one boy handled the situation."

    show yoshinori surprised3 at p4_3
    voice audio.yoshinori_v_confused4c1
    yo "Do you mean Keitaro Nagame, sir?"

    hide goro2_casual
    hide goro2 thinking6
    show goro_casual at p4_2
    show goro normal2 at p4_2
    voice audio.goro_v_agree6
    g "Yes. We all saw how his friends and even his enemies listened to him."
    g "Everyone looked at him with so much respect."

    show goro confident1 at p4_2
    show yoshinori surprised2 at p4_3
    voice audio.goro_v_impressed1b
    g "He had the passion you once had, Yoshinori."

    voice audio.yoshinori_v_confused4a
    yo "R-Really? "

    show goro talking3 at p4_2
    voice audio.goro_v_impressed3
    g "I’m just glad to see that same passion rising back in you as well. "

    show yoshinori compassion2 at p4_3
    voice audio.yoshinori_v_goro4
    yo "Sir..."

    hide goro_casual
    hide goro talking3
    show goro2_casual at p4_2
    show goro2 thinking5 at p4_2
    voice audio.goro_v_conjunction2a
    g "However, don’t think for a second that what you have achieved today is enough to fix the damaged name of this camp. "

    hide yoshinori_camp
    hide yoshinori compassion2
    show yoshinori2_camp at p4_3
    show yoshinori2 talking2 at p4_3
    voice audio.yoshinori_v_compassion2a
    yo "I will do my best to fix it immedi-"

    show goro2 talking2 at p4_2
    voice audio.goro_v_denial1a
    g "I told you. It’s not enough. "

    show yoshinori2 worry1 at p4_3
    voice audio.yoshinori_v_goro4
    yo "S-Sir…"

    show goro2 talking8 at p4_2
    voice audio.goro_v_ignored1
    g "But it’s a good start."

    hide yoshinori2_camp
    hide yoshinori2 worry1
    show yoshinori_camp at p4_3
    show yoshinori surprised2 at p4_3
    yo "...!"

    hide goro2_casual
    hide goro2 talking8
    show goro_casual at p4_2
    show goro normal2 at p4_2
    voice audio.goro_v_encourage4
    g "I will extend my stay here at Camp Buddy to watch over you. I want to see for myself how you plan to redeem the camp’s reputation."

    hide yoshinori_camp
    hide yoshinori surprised2
    show yoshinori2_camp at p4_3
    show yoshinori2 laugh1 at p4_3
    voice audio.yoshinori_v_scared1
    yo "Thank you very much, sir! I won’t let you down!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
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

    show hunter2_sleep at p4_1
    show hunter2 confused1 at p4_1
    show yoichi2_sleep at p4_2
    show yoichi2 thinking1 at p4_2
    show natsumi_sleep at p4_3
    show natsumi normal1 at p4_3
    show hiro2_sleep at p4_4
    show hiro2 serious2 at p4_4
    voice audio.hunter_v_suspicious1
    hu "Keitaro is sure taking his time in the shower."

    show natsumi grin1 at p4_3
    voice audio.natsumi_v_conjunction2
    n "I see no problem with that, Hunter! Hygiene is very important in our daily lives!"

    voice audio.yoichi_v_conjunction1a1
    yi "Well... I saw him washing his shoes inside the bathroom a while ago."

    show hunter2_sleep at p5_1
    show hunter2 confused1 at p5_1
    show yoichi2_sleep at p5_2
    show yoichi2 thinking1 at p5_2
    show natsumi_sleep at p5_3
    show natsumi grin1 at p5_3
    show hiro2_sleep at p5_4
    show hiro2 serious2 at p5_4
    with move

    show keitaro2_sleep at p5_5
    show keitaro2 sigh1 at p5_5
    with dissolve

    voice audio.keitaro_v_relief4
    k "Whew… I had a hard time cleaning ‘that stuff’ off my shoes and socks, Hiro."

    hide hiro2_sleep
    hide hiro2 serious2
    show hiro_sleep at p5_4
    show hiro_sweat1 at p5_4
    show hiro serious1 at p5_4
    hide natsumi_sleep
    hide natsumi grin1
    show natsumi2_sleep at p5_3
    show natsumi2 confused1 at p5_3
    voice audio.natsumi_v_question2
    n "Cleaning what stuff, Keitaro?"

    hide keitaro2_sleep
    hide keitaro2 sigh1
    show keitaro_sleep at p5_5
    show keitaro_sweat1 at p5_5
    show keitaro panic2 at p5_5
    voice audio.keitaro_v_panic3
    k "W-Wah..!" with vpunch
    k "Why are you guys here?!"

    show hunter2 compassion4 at p5_1
    voice audio.hunter_v_laugh1
    hu "I… It’s our cabin, Keitaro…"

    show natsumi2 confused2 at p5_3
    voice audio.natsumi_v_worry3
    n "You seem flustered. Did something happen earlier?"

    show yoichi2 sniff1 at p5_2
    voice audio.yoichi_v_sniff1
    yi "*sniff* *sniff*"
    yi "What’s that smell? "

    show natsumi2 confused3 at p5_3
    voice audio.natsumi_v_question1
    n "H-Huh? I don’t smell anything…?"

    voice audio.yoichi_v_thinking1
    yi "It kind of smells like bleach or something…"

    show keitaro pain1 at p5_5
    voice audio.keitaro_v_question6
    k "I-It’s nothing!"

    hide hiro_sleep
    hide hiro_sweat1
    hide hiro serious1
    show hiro2_sleep at p5_4
    show hiro2 awkward3 at p5_4
    show hiro_sweat2 at p5_4
    voice audio.hiro_v_agree2e
    hi "Yeah! It’s nothing! Keitaro was just cleaning all of the mud he got from the obstacle course off."

    show hiro2 awkward1 at p5_4
    hi "S-So maybe that’s what you smell, Yoichi… Hehe… hehe…"

    show yoichi2 thinking2 at p5_2
    voice audio.yoichi_v_annoyed5a2
    yi "You two are acting weir-"

    hide hiro2_sleep
    hide hiro_sweat2
    hide hiro2 awkward3
    show hiro_sleep at p5_4
    show hiro_sweat1 at p5_4
    show hiro surprised1 at p5_4
    voice audio.hiro_v_conjunction1
    hi "ANYWAY! Keitaro, don’t you have a journal to update?!"

    hide keitaro_sleep
    hide keitaro pain1
    hide keitaro_sweat1
    show keitaro2_sleep at p5_5
    show keitaro2 laugh2 at p5_5
    show keitaro_sweat2 at p5_5
    voice audio.keitaro_v_agree2
    k "Y-Yeah! I almost forgot to do that today!"
    k "If you guys don’t mind, I’ll go and update my journal right now!"

    hide natsumi2_sleep
    hide natsumi2 confused3
    show natsumi_sleep at p5_3
    show natsumi surprised2 at p5_3
    voice audio.natsumi_v_agree2a
    n "Ah, I guess Hunter and I still need to brush our teeth before bed. Come on, Hunter!"


    hu "Sure, Natsumi. Goodnight, guys."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg keitaro1_3 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    k "{i}(Whew… That was a really close one.){/i}"
    k "{i}(I forgot that Yoichi had a keen sense of smell... He almost caught me and Hiro red-handed.){/i}"
    k "{i}(Thank goodness Hiro was able to distract them!){/i}"

    show cg keitaro1_1 with Dissolve(0.25)
    k "{i}(I do think it's a good idea to update my journal, though!){/i}"
    k "{i}(I have plenty of new things I should record! Today really was a blast!){/i}"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day8hiro_afterjournal"
    $ journal_day = 3
    jump journal_start

    label day8hiro_afterjournal:
        scene cg keitaro1_1 with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu

        k "{i}(Alright! I think that’s everything for now!){/i}"
        k "{i}(I wish we could have fun activities like the sportsfest more often!){/i}"

        show cg keitaro1_10 with Dissolve(0.25)
        k "{i}(I can’t wait for what the scoutmasters have in store for us!){/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day15_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
