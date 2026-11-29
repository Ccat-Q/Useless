label day8_taiga:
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
    play music greatest_memories_full loop

    show aiden_camp at center
    show aiden talking1 at center
    voice audio.aiden_v_celebrate2
    a "Alright! Ladies and gentlemen! This marks the beginning of the Camp Buddy Summer Sportsfest!"

    show aiden grin1 at center
    voice audio.aiden_v_atyourservice1
    a "Hosted by yours truly, Aiden Flynn!"

    show aiden talking1 at center
    voice audio.aiden_v_excited2
    a "For the first two competing teams, we have Cabin One. Team Keitaro versus Team Taiga!"

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at center
    show aiden2 excited1 at center
    with dissolve

    voice audio.aiden_v_onyourmark1
    a "All participants, ready?! On your marks!"

    voice audio.aiden_v_getset1a
    a "Get set..."

    play sound longwhistle
    voice audio.aiden_v_go1a
    a "GO!!!"

    $ taiga_winners = renpy.random.randint(1,2)


    if taiga_winners == 1:
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)


        $ persistent.sx_unlocked.append("Sportsfest")

        scene bg_hirofx with fade
        show fx5_sportsfest_hiro at fx_pos with dissolve
        $ location = location_training
        show screen location
        show screen timeline
        show screen quick_menu

        k "{i}(Hiro was ready to prove to everyone that he can win this round.){/i}"
        k "{i}(With his overwhelming determination, he was able to jump over all the hurdles with ease!){/i}"
        k "{i}(Hiro is such an energetic person! I believe he can do anything if he just puts his mind to it!){/i}"
        k "{i}(With such passion, he was able to pass his opponent, Lee, in the hurdle race to snag our first win!){/i}"

        scene cg black with fade

        k "{i}Once we had the lead, everyone was pumped up for the next race! {/i}"
        k "{i}Now it was Hunter’s turn to compete.{/i}"

        scene bg_hunterfx with fade
        show fx5_sportsfest_hunter at fx_pos with dissolve

        k "{i}(Hunter was really nervous about his race. It seemed like just seeing how high the wall was made him freeze in place.){/i}"
        k "{i}(It seemed like Hunter was evenly matched with Felix, who was just as nervous as him, though.){/i}"
        k "{i}(Knowing Hunter needed our support, we cheered him on until he managed to climb past Felix and finish the race first!){/i}"
        k "{i}(When Hunter got back on the bench, everyone gave him a pat on the back for a job well done!){/i}"

        scene cg black with fade

        k "{i}After we picked up our second win, everyone was so happy. We were confident we could win the whole thing!{/i}"
        k "{i}Yoichi announced it would be an easy win for him, since he was up against Eduard next.{/i}"

        scene bg_yoichifx with fade
        show fx5_sportsfest_yoichi at fx_pos with dissolve

        k "{i}(Yoichi had a really solid lead against Eduard in his monkey bar race!){/i}"
        k "{i}(But just as he was about to cross the finish line, he couldn’t help but shout, “I told you I’d win!”){/i}"
        k "{i}(Hiro started to get annoyed at Yoichi for being so cocky and thought it was a good idea to start calling him names.){/i}"
        k "{i}(We tried to get them to calm down as Eduard caught up to Yoichi, but they were both so hard-headed!){/i}"
        k "{i}(It wasn’t long before Eduard managed to swing past Yoichi through the finish line, making this our first loss.){/i}"
        k "{i}(Back at the bench, Yoichi was trying to hide how embarrassed he was, but he continued to bicker with Hiro.){/i}"
        k "{i}(Natsumi also scolded Yoichi because that match was their best bet to assure their victory.){/i}"

        scene cg black with fade

        k "{i}Natsumi was under a lot of pressure now that Yoichi had lost.{/i}"
        k "{i}He was so stressed that it was up to him to score the last point.{/i}"
        k "{i}At this rate, I couldn't help but be nervous myself...{/i}"

        scene bg_natsumifx with fade
        show fx5_sportsfest_natsumi at fx_pos with dissolve

        k "{i}(Everyone was counting on Natsumi to win his race, but the pressure was too much and it got the best of him.){/i}"
        k "{i}(Natsumi's fears became real, and he was defeated by Seto, who was, surprisingly, also an incredible swimmer.){/i}"
        k "{i}(Natsumi was really disappointed in himself for losing at something he excelled in…){/i}"
        k "{i}(But, just like that, Natsumi was smiling again once everyone reminded him that he did his best just like the rest of us.){/i}"


    elif taiga_winners == 2:
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)


        $ persistent.sx_unlocked.append("Sportsfest")

        scene bg_hirofx with fade
        show fx5_sportsfest_hiro at fx_pos with dissolve
        $ location = location_training
        show screen location
        show screen timeline
        show screen quick_menu

        k "{i}(Hiro was ready to prove to everyone that he was better than Yoichi by running faster than him in the hurdle race.){/i}"
        k "{i}(He and Yoichi always competed with each other, and neither one of them knew they did better in some activities than others.){/i}"
        k "{i}(But with their rivalry at an all-time high, Yoichi started calling Hiro names just to make sure he wouldn't get shown up.){/i}"
        k "{i}(Distracted, Hiro lost focus, tripping on one of the last hurdles. And our team lost its first point...){/i}"
        k "{i}(Hiro was furious at Yoichi once he got back. The two really started going all out at each other.){/i}"
        k "{i}(For some reason, I kinda expected it to happen…){/i}"

        scene cg black with fade

        k "{i}With the enemy stealing the first win, our team started to get nervous.{/i}"
        k "{i}Hunter’s race was up next, and out of everyone, he was the most nervous!{/i}"

        scene bg_hunterfx with fade
        show fx5_sportsfest_hunter at fx_pos with dissolve

        k "{i}(Hunter was really nervous about his race. It seemed like just seeing the heights had him freeze in place.){/i}"
        k "{i}(Sadly, his fears got the best of him and Team Taiga won the round.){/i}"
        k "{i}(Once Hunter came back, he was shaking with regret and sincerely apologized for letting the other team win.){/i}"
        k "{i}(But when we all gave him a pat on the back for doing his best, Hunter smiled... He looked so glad to see that we supported him, even when he lost...){/i}"

        scene cg black with fade

        k "{i}With Taiga’s team two points in the lead, Hiro started panicking about our chances of losing the competition.{/i}"
        k "{i}But then, Yoichi stepped up and told everybody not to give up just yet because we still had him.{/i}"
        k "{i}Yoichi went on about how he and Natsumi were our best bet to win.{/i}"
        k "{i}Hiro knew Yoichi was right, but it still annoyed him that Yoichi had to brag about it.{/i}"

        scene bg_yoichifx with fade
        show fx5_sportsfest_yoichi at fx_pos with dissolve

        k "{i}(You could see how the pressure made Yoichi push himself above and beyond his limits!){/i}"
        k "{i}(Yoichi went and finally snatched a win for the team!){/i}"
        k "{i}(He really knew how to put those muscles to work!){/i}"
        k "{i}(And as expected, Yoichi boasted loudly about his win, but instead of getting annoyed, Hiro was just relieved that we still stood a chance!){/i}"

        scene cg black with fade

        k "{i}With the opposing team still ahead, Natsumi knew we had to win this one or else we would lose the race!{/i}"

        scene bg_natsumifx with fade
        show fx5_sportsfest_natsumi at fx_pos with dissolve

        k "{i}(Natsumi told himself that he couldn’t possibly lose the race, that one more win from the enemy would settle the score. So, he pushed himself to his limits! To him, losing was just not an option!){/i}"
        k "{i}(He battled against Seto who we learned was an incredible swimmer as well.){/i}"
        k "{i}(But Natsumi was too fast! Before we realized it, the match had finished and Sir Aiden declared Natsumi the winner!){/i}"
        k "{i}(Knowing the whole team still had a chance, everyone hugged Natsumi for his amazing performance.){/i}"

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
    play music greatest_memories_sportsfest loop

    show keitaro_pe at left2
    show keitaro normal2 at left2
    with move

    show taiga_pe at right2
    show taiga playful2 at right2
    with dissolve

    voice audio.taiga_v_heh2
    t "Looks like it's all come down to the two of us, huh?"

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
    k "{i}(I’ll do whatever it takes to spend the best summer here with everyone, especially with you!){/i}"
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
    k "That’s why I’m not giving up no matter what!"

    voice audio.keitaro_vs22_line5
    k "Deep down, I know you're no different than them. We can be friends too!"

    show cg taiga2_1 with Dissolve(0.25)
    voice audio.taiga_vst1_line1
    t "Don't you fucking call me your friend! You don't know jack shit about me!"

    voice audio.taiga_vst1_line2
    t "You go around acting like you know everything, but you weren't even here last year to see what this place really is!"

    voice audio.taiga_vst1_line3
    t "And stop pretending you understand me! You have no idea what I've been through!"

    voice audio.taiga_vst1_line4
    t "If you were in my place, you wouldn't have come back here!"

    $ shuffle_menu()
    $ working = False
    menu:
        t "If you were in my place, you wouldn't have come back here!{fast}"
        "You're wrong!":
            $ working = True
            $ score_taiga -= 2
            voice audio.keitaro_vst1_line1a
            k "You're wrong! I wouldn't have given up then, just like I won't on you!"

            show cg taiga2_2 with Dissolve(0.25)
            voice audio.taiga_vst1_line5a
            t "You're so fucking full of yourself, when you’re no different than everybody else!"
        "You can't change my mind!":
            $ working = True
            $ score_taiga -= 1
            voice audio.keitaro_vst1_line1b
            k "But I know there's more to it than that, Taiga! You can't change my mind!"

            show cg taiga2_2 with Dissolve(0.25)
            voice audio.taiga_vst1_line5a
            t "You're so fucking full of yourself, when you’re no different than everybody else!"
        "I want to know what really happened!":
            $ working = True
            $ score_taiga += 1
            show cg taiga2_3 with Dissolve(0.25)
            voice audio.keitaro_vst1_line1c
            k "That's why I need to know what really happened, Taiga!"

            voice audio.taiga_vst1_line5c
            t "And why should you?!"

            voice audio.taiga_vst1_line7
            t "I don't need help from anyone! I know everyone here will just turn their back on me as soon as I make one mistake!"

            voice audio.taiga_vst1_line8
            t "It already happened to me, so they'll do the same thing to you!"
        "I want to help you!":
            $ working = True
            $ score_taiga += 2
            show cg taiga2_3 with Dissolve(0.25)
            voice audio.keitaro_vst1_line1d
            k "But I want to help you, Taiga!"

            voice audio.taiga_vst1_line5d
            t "Since when did I ask for your help, you asshole?!"

            voice audio.taiga_vst1_line7
            t "I don't need help from anyone! I know everyone here will just turn their back on me as soon as I make one mistake!"

            voice audio.taiga_vst1_line8
            t "It already happened to me, so they'll do the same thing to you!"

    voice audio.keitaro_vst1_line2
    k "T-Taiga…."

    show cg taiga2_4 with Dissolve(0.25)
    voice audio.taiga_vst1_line9
    t "ARGH! I'm gonna beat you right here and now!"

    voice audio.taiga_vst1_line10
    t "And when you finally fail, you'll see it for yourself!!!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    k "{i}Hearing all those things from Taiga, it made me realize that he must've gone through something really bad to be this hateful...{/i}"
    k "{i}Maybe I didn't really know anything, like he said... Was I wrong this whole time?{/i}"

    voice audio.hiro_v_worry2
    hi "Keitaro!!! What’s going on?!"

    voice audio.yoichi_v_rush4b
    yi "Move it, Frogboy! Why the hell are you slacking off?!"

    voice audio.natsumi_v_worry4b
    n "D-Did he injure himself?"

    voice audio.hunter_v_panic4
    hu "Oh no, at this rate—"

    $ renpy.pause (1.0, hard=True)

    a "GOAL!"

    a "And the winner is…"

    a "Team Taiga!!!!!"

    scene bg_obstacle_day with fade
    show keitaro_pe at center
    show keitaro_sweat1 at center
    show keitaro sigh3 at center
    voice audio.keitaro_v_pant1a
    play music spring_bunny loop
    k "*pant* *pant*"

    show keitaro_pe at p5_5
    show keitaro_sweat1 at p5_5
    show keitaro sigh3 at p5_5
    with move

    show hunter_pe at p5_1
    show hunter worry1 at p5_1
    show yoichi_pe at p5_2
    show yoichi annoyed1 at p5_2
    show hiro_pe at p5_3
    show hiro worry1 at p5_3
    show natsumi_pe at p5_4
    show natsumi worry1 at p5_4
    with moveinleft

    voice audio.natsumi_v_keitaro9a
    n "Keitaro…! What happened up there?"

    voice audio.yoichi_v_grr2
    yi "I could’ve sworn you were gonna win that one! You had him beat for a while!"

    show hunter worry2 at p5_1
    voice audio.hunter_v_worry3
    hu "You stopped halfway up the rope… Did you get hurt or something?"

    show hiro angry4 at p5_3
    voice audio.hiro_v_angry1
    hi "Grrr!!! I bet that stupid Taiga pulled some dirty trick, didn’t he?!"

    show yoichi talking5 at p5_2
    voice audio.yoichi_v_agree9a1
    yi "Yeah, what did that sneaky little twerp do to you, Frogboy?!"

    hide keitaro_sweat1
    hide keitaro_pe
    hide keitaro sigh3
    show keitaro2_pe at p5_5
    show keitaro2 sad4 at p5_5
    voice audio.keitaro_v_denial7b1
    k "No, I… lost focus during the match."

    show hunter talking2 at p5_1
    voice audio.hunter_v_really1
    hu "W-What do you mean…? That’s unlike you, Keitaro… "

    show natsumi confused2 at p5_4
    voice audio.natsumi_v_unsure3
    n "Yeah… Are you sure Taiga had nothing to do with it? "

    show keitaro2 sad2 at p5_5
    voice audio.keitaro_v_mnn1b
    k "I…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show hiro shy3 at p5_3
    voice audio.hiro_v_wait2b
    hi "Wait…! Does this mean we just lost the bet with—"

    show hunter_pe at p8_1
    show hunter worry1 at p8_1
    show yoichi_pe at p8_2
    show yoichi annoyed1 at p8_2
    show hiro_pe at p8_3
    show hiro angry1 at p8_3
    show natsumi_pe at p8_4
    show natsumi worry1 at p8_4
    show keitaro2_pe at p8_5
    show keitaro2 worry1 at p8_5
    with move

    play music where_am_i loop
    show taiga_pe at p8_6
    show taiga playful1 at p8_6
    show eduard_pe at p8_7
    show eduard normal1 at p8_7
    show lee_pe at p8_8
    show lee normal1 at p8_8
    with dissolve

    voice audio.taiga_v_insult5d
    t "Hey, LOSERS! "

    show eduard laugh4 at p8_7
    voice audio.eduard_v_celebrate8c
    e "OMG, we totally slayed! We kicked their butts!"

    show lee talking1 at p8_8
    voice audio.lee_v_taigaisthebest2
    l "It was futile to challenge Taiga after all! Now you shall feel the pain of your crippling defeat!"

    show hiro angry5 at p8_3
    voice audio.hiro_v_rage1
    hi "It’s not fair! You cheated, Taiga! "

    show taiga confident2 at p8_6
    voice audio.taiga_v_youreallthesame3
    t "Are you all so desperate that you think I need to cheat to beat your weak-ass friend?"
    t "He can tell you that I didn’t play dirty to win the match! Isn’t that right, Keitaro? "

    show keitaro2 worry1 at p8_5
    voice audio.keitaro_v_agree3
    k "T-That’s right… Taiga played fair and square."

    show taiga playful2 at p8_6
    voice audio.taiga_v_laugh2a
    t "See~?"

    show hiro angry4 at p8_3
    voice audio.hiro_v_angry3
    hi "Grrr…!"

    show taiga talking4 at p8_6
    voice audio.taiga_v_celebrate1b
    t "Heh, and now that I won the race, it’s time for me to claim my prize."

    show natsumi angry2 at p8_4
    voice audio.natsumi_v_angry1a
    n "If you’re talking about the bet, Taiga, isn’t it enough that you won? Let’s just leave it at that. "

    show hunter talking2 at p8_1
    voice audio.hunter_v_agree4c3
    hu "Yeah, we’re not really trying to compete with you…"

    show yoichi angry1 at p8_2
    voice audio.yoichi_v_impatient3
    yi "Do your worst, twerp! We've got Frogboy's back no matter what!"

    show taiga annoyed2 at p8_6
    voice audio.taiga_v_annoyed1b
    t "What the fuck, why are you all still defending him?! He's the one who made this stupid bet and lost it!!"
    t "Why is it when Keitaro screws up you blame everyone but him?!"

    show taiga confident4 at p8_6
    voice audio.taiga_v_agree3b
    t "If you're all gonna be that unfair, then I'll just have to do it myself!"
    t "I'll let your oh-so-great friend take responsibility alone for this!"

    hide keitaro2_pe
    hide keitaro2 worry1
    show keitaro_pe at p8_5
    show keitaro surprised3 at p8_5
    k "...!"

    show hiro angry1 at p8_3
    voice audio.hiro_v_panic3
    hi "What?! There’s no way we’re letting you embarrass Keitaro with whatever you’re planning!"

    show eduard laugh4 at p8_7
    voice audio.eduard_v_celebrate10c
    e "Ooooh, this is gonna be good~! What are you thinking, Taiga? Are you gonna make him bow down to you and kiss your feet?"

    show lee talking3 at p8_8
    voice audio.lee_v_disagree4a3
    l "I don’t think we’d make the most out of this wager from such a simple demand, Eduard! I propose that we make him solve a very complex math equation instead! "
    l "Haha, I can imagine how his simpleton brain would struggle to finish such a heavy mental task!"

    show taiga talking2 at p8_6
    voice audio.taiga_v_disagree2
    t "You've gotta be kidding me! We're not letting him off that easy!"

    show eduard laugh5 at p8_7
    voice audio.eduard_v_celebrate9c
    e "Ohhh~! Werk, Taiga! What did you have in mind?"

    show taiga excited1 at p8_6
    voice audio.taiga_v_keitaro1h
    t "Keitaro, I want you to pack your bags and say goodbye to your friends!"

    show lee talking1 at p8_8
    voice audio.lee_v_amazed2
    l "Taiga, you’re a genius! What better punishment than permanent eviction for the rest of the summer? "

    show taiga playful2 at p8_6
    voice audio.taiga_v_laugh2a
    t "…Because I want you to move into our cabin!"

    show keitaro panic1 at p8_5
    k "...!"

    show eduard surprised1 at p8_7
    voice audio.eduard_v_surprised2e
    e "Say whaaaat?!"

    show taiga talking4 at p8_6
    voice audio.taiga_v_agree1b
    t "That’s right! You’ll be staying with us for the rest of the summer camp!"

    show taiga playful2 at p8_6
    voice audio.taiga_v_scheming8
    t "And I’ll be your best 'buddy,' hehe!"

    show natsumi_pe at p8_3
    show natsumi worry1 at p8_3
    show keitaro_pe at p8_4
    show keitaro worry1 at p8_4
    show hiro_pe at p8_5
    show hiro angry1 at p8_5
    with move

    voice audio.hiro_v_hey2
    hi "Hey! This isn’t part of the deal! This was just supposed to be a one-time dare!"

    show natsumi angry4 at p8_3
    voice audio.natsumi_v_taiga1
    n "What you’re asking him to do is unreasonable, Taiga!"

    hide yoichi_pe
    hide yoichi angry1
    show yoichi2_pe at p8_2
    show yoichi2 angry4 at p8_2
    voice audio.yoichi_v_annoyed5e1
    yi "Tch, just do a quick dare and let’s get this over with, you asshole!"

    show taiga talking1 at p8_6
    voice audio.taiga_v_insult5a
    t "Shut up, you sore losers! I'm the winner here, so none of you have a choice!"

    show eduard playful5 at p8_7
    voice audio.eduard_v_agree2c
    e "Taiga's right~! A deal's a deal, whether you like it or not! You shouldn't have left it all up to your sorry excuse of a leader~!"

    show lee confident3 at p8_8
    voice audio.lee_v_unimpressed1
    l "Blindly trusting a person you’ve barely known for a week? That is quite an ignorant decision for you people! "

    show hiro angry2 at p8_5
    voice audio.hiro_v_angry3
    hi "GRRR!!! Take that back!"

    hide keitaro_pe
    hide keitaro worry1
    show keitaro2_pe at p8_4
    show keitaro2 worry1 at p8_4
    voice audio.keitaro_v_guys1b
    k "G-Guys! They’re right…! I’m the one who got us into this…"
    k "Taiga won the competition fair and square, and it’s more than enough that he’s letting me take the responsibility for making the bet in the first place… "

    show hiro_pe at p8_4
    show hiro confused1 at p8_4
    show keitaro2_pe at p8_5
    show keitaro2 worry1 at p8_5
    with move

    show hiro confused1 at p8_4
    voice audio.hiro_v_doubt2
    hi "Are you seriously gonna do what he says, Keitaro?!"

    show keitaro2 sad2 at p8_5
    voice audio.keitaro_v_agree4a
    k "I have to. If we'd won and Taiga refused his side of the bet, it'd be unfair, right?"

    show natsumi worry2 at p8_3
    voice audio.natsumi_v_but4
    n "We understand that, but it feels like this is way too much for Taiga to ask…"

    show hunter worry2 at p8_1
    voice audio.hunter_v_agree4c1
    hu "Yeah… I can only imagine how much more they would bully you if you were to stay with them for the rest of the term…"

    show keitaro2 compassion3 at p8_5
    voice audio.keitaro_v_well1
    k "I know you guys don’t see this but… I don’t believe Taiga is really that kind of person."
    k "Me staying in their cabin would be an opportunity to learn more about him."

    hide keitaro2_pe
    hide keitaro2 compassion3
    show keitaro_pe at p8_5
    show keitaro talking2 at p8_5
    voice audio.keitaro_v_conjunction2a
    k "This could be a chance for all of us to get along in the end!"

    hide yoichi2_pe
    hide yoichi2 angry4
    show yoichi_pe at p8_2
    show yoichi talking5 at p8_2
    voice audio.yoichi_v_unsure2
    yi "Oh my god, I didn’t think you’d be this stupid, Frogboy!"

    show natsumi worry2 at p8_3
    voice audio.natsumi_v_keitaro5
    n "You don’t have to do this for Taiga, Keitaro…"

    show hiro angry1 at p8_4
    voice audio.hiro_v_agree4e
    hi "Yeah! We’re supposed to spend this summer together, remember?!"

    show keitaro compassion3 at p8_5
    voice audio.keitaro_v_dontworry1
    k "I know… But please trust me for now, everyone. I’m sure I’ll figure it out somehow."

    show hunter talking3 at p8_1
    voice audio.hunter_v_keitaro4
    hu "Keitaro…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show hunter_pe at p10_1
    show hunter worry1 at p10_1
    show yoichi_pe at p10_2
    show yoichi annoyed1 at p10_2
    show natsumi_pe at p10_3
    show natsumi surprised1 at p10_3
    show hiro_pe at p10_4
    show hiro angry1 at p10_4
    show keitaro_pe at p10_5
    show keitaro worry1 at p10_5
    show taiga_pe at p10_8
    show taiga normal1 at p10_8
    show eduard_pe at p10_9
    show eduard normal1 at p10_9
    show lee_pe at p10_10
    show lee normal1 at p10_10
    with move

    show aiden_camp at p4_3
    show aiden talking1 at p4_3
    with dissolve

    voice audio.aiden_v_greeting2
    a "Hey there, buddies! You all put up a good show out there! "
    a "And I can say, the scoutmasters were really impressed!"

    show aiden talking2 at p4_3
    voice audio.aiden_v_celebrate1
    a "Now you can all sit down, relax, and watch the rest of the sportsfest for now! It’s the other campers’ turn to compete!"
    a "Calling Cabin Two! Get into your positions!"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    k "{i}And so the program continued, with the other teams competing against each other with enthusiasm and sportsmanship.{/i}"
    k "{i}Everyone was cheering and having fun with the special activity Scoutmaster Yoshi prepared.{/i}"
    k "{i}But I can’t say the same for my friends and Taiga’s group… I can feel the tension between us.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    $ time_transition_day_to_sunset()

    scene bg_obstacle_sunset with fade
    $ location = location_training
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
    voice audio.yuri_v_confident4a
    yu "You guys can leave now, Dad, Yoshi and Aiden! I’ll take care of things from here~!"

    show goro2 talking2 at p4_4
    voice audio.goro_v_goodbye2b
    g "Alright. I’ll see you all in a meeting tonight."

    hide yoshinori_camp2
    hide yoshinori surprised1
    hide aiden_camp
    hide aiden laugh1
    hide goro2_casual
    hide goro2 talking2
    with dissolve

    show yuri_camp_cap at center
    show yuri laugh1 at center
    with move

    voice audio.yuri_v_greeting1
    yu "Okay, scouts! I'll be assigning an area per cabin group to clean! That way we can finish faster~"

    show yuri_camp_cap at p4_3
    show yuri talking1 at p4_3
    with move

    show hunter_pe at p10_1
    show hunter normal2 at p10_1
    show yoichi_pe at p10_2
    show yoichi annoyed1 at p10_2
    show natsumi_pe at p10_3
    show natsumi normal2 at p10_3
    show hiro_pe at p10_4
    show hiro normal2 at p10_4
    show keitaro_pe at p10_5
    show keitaro normal2 at p10_5
    show taiga3_pe at p10_8
    show taiga normal2 at p10_8
    show eduard_pe at p10_9
    show eduard normal1 at p10_9
    show lee_pe at p10_10
    show lee normal1 at p10_10
    with dissolve

    voice audio.yuri_v_taiga2
    yu "Starting with you, boys~! Taiga, I’ll be putting you and your cabin-mates in charge of sweeping up the perimeter, while the rest of you will be scrubbing the pool under my supervision! "

    voice audio.yuri_v_confident2
    yu "Now follow me please~! "

    hide yuri_camp_cap
    hide yuri talking1
    with dissolve

    show hunter_pe at p8_1
    show hunter normal2 at p8_1
    show yoichi_pe at p8_2
    show yoichi annoyed1 at p8_2
    show natsumi_pe at p8_3
    show natsumi normal2 at p8_3
    show hiro_pe at p8_4
    show hiro normal2 at p8_4
    show keitaro_pe at p8_5
    show keitaro normal2 at p8_5
    show taiga3_pe at p8_6
    show taiga normal2 at p8_6
    show eduard_pe at p8_7
    show eduard normal1 at p8_7
    show lee_pe at p8_8
    show lee normal1 at p8_8
    with move

    hide taiga3_pe
    hide taiga normal2
    show taiga_pe at p8_6
    show taiga relief2 at p8_6
    voice audio.taiga_v_goodbye1b
    t "Heard that, dweebs? Keitaro’s coming with us now that he’s our cabin-mate! Now scram! "

    show hiro angry1 at p8_4
    voice audio.hiro_v_rage2
    hi "Grr! Are you really gonna shove that in our faces?!"

    show taiga playful2 at p8_6
    voice audio.taiga_v_confused3b
    t "What do you mean? I’m just following orders~ We don’t wanna disobey orders!"

    hide natsumi_pe
    hide natsumi normal2
    show natsumi2_pe at p8_3
    show natsumi2 sigh1 at p8_3
    voice audio.natsumi_v_sigh3
    n "*sigh* It’s no use trying to reason with Taiga, Hiro. Let’s just get to cleaning for now…"

    show hunter sad2 at p8_1
    voice audio.hunter_v_keitaro2
    hu "Keitaro, just let us know if you need any help, okay?"

    hide taiga_pe
    hide taiga playful2
    show taiga3_pe at p8_6
    show taiga talking1 at p8_6
    voice audio.taiga_v_rush1c
    t "Cut the mushy chit-chat! You don't wanna keep a scoutmaster waiting~"

    hide yoichi_pe
    hide yoichi annoyed1
    show yoichi2_pe at p8_2
    show yoichi2 angry5 at p8_2
    voice audio.yoichi_v_annoyed5b1
    yi "Tch! We’ll get you next time, you twerp!"

    show hiro talking1 at p8_4
    voice audio.hiro_v_goodbye1
    hi "W-We’ll check up on you as soon as we’re done, okay Keitaro?"

    show keitaro talking1 at p8_5
    voice audio.keitaro_v_gratitude3a
    k "T-Thanks, guys. I’ll be fine!"

    hide hunter_pe
    hide hunter sad2
    hide yoichi2_pe
    hide yoichi2 angry5
    hide natsumi2_pe
    hide natsumi2 sigh1
    hide hiro_pe
    hide hiro talking1
    with dissolve

    show keitaro_pe at p4_1
    show keitaro worry1 at p4_1
    show taiga3_pe at p4_2
    show taiga normal2 at p4_2
    show eduard_pe at p4_3
    show eduard annoyed1 at p4_3
    show lee_pe at p4_4
    show lee normal1 at p4_4
    with move

    voice audio.eduard_v_annoyed5a
    e "Ugh! Good riddance! I thought those four would never shut up!"

    show lee talking2 at p4_4
    voice audio.lee_v_rush1
    l "Now shall we commence our cleaning operation, Taiga?"

    show taiga tired1 at p4_2
    voice audio.taiga_v_meh6
    t "Meh, I don’t feel like cleaning today."

    show eduard playful5 at p4_3
    voice audio.eduard_v_agree2b
    e "Oh I am so on board with that, Taiga! My nails have been ruined already from that race, I can’t afford to get any more haggard today!"

    show lee talking3 at p4_4
    voice audio.lee_v_conjunction2b
    l "As much as I would like to avoid manual labor, the scoutmasters could check to see if we completed our task..."

    show taiga confident2 at p4_2
    voice audio.taiga2_v_conjunction3a
    t "Well, that’s where our new cabin-mate comes in!"
    t "I’m sure Keitaro here would gladly clean up for us! Isn’t that right, ‘friend’?"

    hide keitaro_pe
    hide keitaro worry1
    show keitaro2_pe at p4_1
    show keitaro2 awkward2 at p4_1
    voice audio.keitaro_v_aah2
    k "Ah…"

    hide taiga3_pe
    hide taiga confident2
    show taiga_pe at p4_2
    show taiga angry2 at p4_2
    voice audio.taiga_v_insult2a
    t "And you better not go snitching on us to the scoutmasters or you’ll regret it!"

    show keitaro2 worry3 at p4_1
    voice audio.keitaro_v_agree5c
    k "O-Of course…"

    show taiga talking2 at p4_2
    voice audio.taiga_v_edlee7
    t "Eduard, Lee! Make sure this dweeb finishes this up!"

    show lee talking2 at p4_4
    voice audio.lee_v_agree3a3
    l "Understood, Taiga!"

    hide taiga_pe
    hide taiga talking2
    show taiga3_pe at p4_2
    show taiga talking4 at p4_2
    voice audio.taiga_v_goodbye2b
    t "Anyway, I’m off to go chill and soak in our win~ Smell ya later, dweeb! "

    hide taiga3_pe
    hide taiga talking4
    with dissolve

    show eduard talking1 at p4_3
    voice audio.eduard_v_lee3
    e "Lee, you watch this brown-haired loser, I’m super thirsty so I’m getting some milk tea~"

    show lee worry3 at p4_4
    voice audio.lee_v_eduard6
    l "E-Eduard, Taiga told us to keep watch!"

    show eduard playful6 at p4_3
    voice audio.eduard_v_goodbye1b
    e "Tootle-loo~"

    hide eduard_pe
    hide eduard playful6
    with moveoutright

    show lee talking2 at p4_4
    voice audio.lee_v_wait1
    l "D-Don’t leave me here…!"

    show lee_pe at p5_5
    show lee angry2 at p5_5
    with move

    voice audio.lee_v_angry3b
    l "W-We expect your task to be completed upon our return!!"

    hide lee_pe
    hide lee angry2
    with moveoutright

    show keitaro2_pe at center
    show keitaro2 sigh2 at center
    with move

    voice audio.keitaro_v_sigh5
    k "*sigh* This is a lot to clean up…. I should get started while there’s still daylight…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    play sound sweep
    $ renpy.pause (1.0, hard=True)

    play sound sweep
    $ renpy.pause (1.0, hard=True)

    scene bg_campfence_sunset with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show keitaro_pe at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_relief3
    k "Whew… It’s almost dark and I’m only halfway done…"

    play sound sweep
    $ renpy.pause (1.0, hard=True)

    play sound sweep
    $ renpy.pause (1.0, hard=True)

    show keitaro_pe at right2
    show keitaro surprised1 at right2
    with move

    show hiro_pe at left2
    show hiro confused1 at left2
    with dissolve

    voice audio.hiro_v_keitaro7
    hi "Keitaro?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_hiro2
    k "Oh! H-Hiro…!"

    show hiro talking1 at left2
    voice audio.hiro_v_rush3
    hi "Guys, he’s over here!"

    show hiro_pe at p5_4
    show hiro normal2 at p5_4
    show keitaro_pe at p5_5
    show keitaro normal2 at p5_5
    with move

    show natsumi_pe at p5_1
    show natsumi talking1 at p5_1
    show hunter_pe at p5_2
    show hunter normal1 at p5_2
    show yoichi_pe at p5_3
    show yoichi normal1 at p5_3
    with dissolve

    voice audio.natsumi_v_greeting1
    n "Ah, there you are, Keitaro! We just finished cleaning the pool area, so we thought you’d be finished too!"

    show hunter confused3 at p5_2
    voice audio.hunter_v_keitaro2
    hu "W-Why are you sweeping here by yourself? Where are Taiga and his friends?"

    hide yoichi_pe
    hide yoichi normal1
    show yoichi2_pe at p5_3
    show yoichi2 playful2 at p5_3
    voice audio.yoichi_v_sarcastic2
    yi "Isn’t it obvious? Those idiots ditched their chores and left Frogboy to do them all for them."

    show hiro angry1 at p5_4
    voice audio.hiro_v_panic3
    hi "What?! First they forced Keitaro to stay in their cabin, now they’re pushing him around for chores?!"

    show keitaro surprised2 at p5_5
    voice audio.keitaro_v_denial1
    k "I-It’s not like that, Hiro…!"

    show yoichi2 talking4 at p5_3
    voice audio.yoichi_v_ignored1
    yi "Yeah, right. So you’re saying you offered to do this for them then?"

    hide keitaro_pe
    hide keitaro surprised2
    show keitaro2_pe at p5_5
    show keitaro2 shy3 at p5_5
    voice audio.keitaro_v_scared1
    k "N-No…"

    hide hunter_pe
    hide hunter confused3
    show hunter2_pe at p5_2
    show hunter2 thinking1 at p5_2
    voice audio.hunter_v_suspicious3
    hu "G-Guys, we all know what happened here. Shouldn’t we be helping Keitaro instead of lecturing him?"

    show hunter2_pe at p5_1
    show hunter2 normal1 at p5_1
    show natsumi_pe at p5_2
    show natsumi talking1 at p5_2
    show keitaro2_pe at p5_3
    show keitaro2 normal2 at p5_3
    show hiro_pe at p5_4
    show hiro serious1 at p5_4
    show yoichi2_pe at p5_5
    show yoichi2 normal1 at p5_5
    with move

    voice audio.natsumi_v_here
    n "Here, Keitaro! I’ll help you sweep up!"

    show hiro talking2 at p5_4
    voice audio.hiro_v_ignored4
    hi "Me too!"

    hide yoichi2_pe
    hide yoichi2 normal1
    show yoichi_pe at p5_5
    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_doubt3a1
    yi "What the… We’re doing chores again?! As if that dirty-ass pool wasn’t enough!"

    show natsumi talking2 at p5_2
    voice audio.natsumi_v_yoichi2
    n "Come on, Yoichi! I promise this isn’t as bad! Plus, don’t you want to help Keitaro too?"

    hide yoichi_pe
    hide yoichi annoyed1
    show yoichi2_pe at p5_5
    show yoichi2 sigh1 at p5_5
    voice audio.yoichi_v_agree3b
    yi "Ugh… I guess…"

    show yoichi2_pe at p5_4
    show yoichi2 angry1 at p5_4
    show hiro_pe at p5_5
    show hiro surprised1 at p5_5
    with move

    voice audio.yoichi_v_hey2
    yi "Gimme that!"

    show hiro angry3 at p5_5
    voice audio.hiro_v_yoichi1
    hi "Hey, go get your own broomstick, Wolfboy!"

    hide hunter2_pe
    hide hunter2 normal1
    show hunter_pe at p5_1
    show hunter smile1 at p5_1
    voice audio.hunter_v_confident1
    hu "I’m sure we can finish what’s left with all of us here, Keitaro."

    show keitaro2 compassion3 at p5_3
    voice audio.keitaro_v_gratitude3a
    k "T-Thank you, guys."

    show natsumi talking1 at p5_2
    voice audio.natsumi_v_impatient3
    n "Alright! Let’s get sweeping, everyone!"

    show hunter_pe at p10_1
    show hunter normal1 at p10_1
    show natsumi_pe at p9_3
    show natsumi normal1 at p9_3
    show keitaro2_pe at p9_5
    show keitaro2 normal1 at p9_5
    show yoichi2_pe at p9_7
    show yoichi2 normal1 at p9_7
    show hiro_pe at p10_10
    show hiro normal2 at p10_10
    with move

    play sound sweep
    $ renpy.pause (1.0, hard=True)

    show hiro angry1 at p10_10
    voice audio.hiro_v_annoyed2
    hi "Ugh! I really can’t stand that stupid Taiga! We take our eyes off Keitaro one second and he’s making him do all this stuff!"
    hi "Who knows what he’ll do to him later in their cabin?!"

    show yoichi2 annoyed1 at p9_7
    voice audio.yoichi_v_sarcastic1
    yi "Duh! They’re gonna make Frogboy here their maid or something for sure!"

    show hunter angry1 at p10_1
    voice audio.hunter_v_agree4b2
    hu "Yeah… Knowing Taiga, he’ll try to stretch this bet as far as he can…"

    show natsumi worry2 at p9_3
    voice audio.natsumi_v_keitaro5
    n "Keitaro, you know you can say no to them, right? You don’t have to do their bidding."

    show yoichi2 angry2 at p9_7
    voice audio.yoichi_v_unsure1
    yi "Yeah, right! As if he would do that. For all we know, Frogboy here is a macho-kiss."

    hide hunter_pe
    hide hunter angry1
    show hunter2_pe at p10_1
    show hunter2 tired2 at p10_1
    voice audio.hunter_v_conjunction2a
    hu "I-It’s masochist, Yoichi…"

    hide yoichi2_pe
    hide yoichi2 angry2
    show yoichi_pe at p9_7
    show yoichi angry5 at p9_7
    voice audio.yoichi_v_rage3
    yi "Shut up, Twinkerbell! Mac-n-cheese, mako-fish, whatever!"

    hide hunter2_pe
    hide hunter2 tired2
    show hunter_pe at p10_1
    show hunter worry1 at p10_1
    voice audio.hunter_v_conjunction1c
    hu "I agree with Natsumi though, Keitaro. I know you told us earlier that you want to learn more about Taiga, but that doesn’t mean you have to do everything they say…"

    hide keitaro2_pe
    hide keitaro2 normal1
    show keitaro_pe at p9_5
    show keitaro confused3 at p9_5
    voice audio.keitaro_v_dontworry1
    k "I know you guys are worried about me, but it’s just like I said, I think there’s more to Taiga than him acting mean like this."

    show natsumi sad2 at p9_3
    voice audio.natsumi_v_conjunction2
    n "Honestly, he’s only like this to you, Keitaro… Taiga has this unreasonable hate towards you for some reason."
    n "I noticed that ever since you joined this term, his behavior has gotten much worse…"

    show keitaro talking2 at p9_5
    voice audio.keitaro_v_agree4b
    k "That’s exactly why I want to get to the bottom of this… I just have this gut feeling that there’s something more I should know about Taiga…"

    show hiro confused1 at p10_10
    voice audio.hiro_v_unimpressed2
    hi "What else is there to know, Keitaro? He’s a bully and he obviously just wants to see you suffer!"

    hide keitaro_pe
    hide keitaro talking2
    show keitaro2_pe at p9_5
    show keitaro2 confused1 at p9_5
    voice audio.keitaro_v_but2
    k "But if he hates me that much, he would’ve just gotten rid of me, right…? "

    show hunter talking2 at p10_1
    voice audio.hunter_v_agree4c1
    hu "Yeah, he could’ve easily asked Keitaro to leave the camp with his bet."
    hu "We were as shocked as Eduard and Lee when Taiga made Keitaro stay with them instead."

    show yoichi angry1 at p9_7
    voice audio.yoichi_v_angry3
    yi "Damn that twerp. He knew Frogboy would do whatever he said once he got him away from us."

    show hiro angry3 at p10_10
    voice audio.hiro_v_ugh2
    hi "Ugh! We’re going in circles with this!"

    show yoichi annoyed1 at p9_7
    voice audio.yoichi_v_sarcastic1
    yi "Duh! It doesn’t matter anyway – it’s up to Frogboy if he wants to be their slave or not!"
    yi "So can we just stop talking about it and just let Frogboy here do his thing?"

    show keitaro2 sad2 at p9_5
    voice audio.keitaro_v_apology2
    k "I-I’m sorry, guys… I really don’t wanna drag you all into this…"

    show natsumi compassion1 at p9_3
    voice audio.natsumi_v_compassion5
    n "Oh, you don’t have to apologize, Keitaro! We’re just trying to look out for you, is all!"

    hide hiro_pe
    hide hiro angry3
    show hiro2_pe at p10_10
    show hiro2 sigh3 at p10_10
    voice audio.hiro_v_sigh3a
    hi "*sigh* I always forget that my best friend here is the nicest guy ever."

    show natsumi talking2 at p9_3
    voice audio.natsumi_v_conjunction1
    n "Anyway, this spot is all cleaned up! We have that one corner left and we’ll be done with today’s chores!"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    play sound sweep
    k "{i}It’s a good thing my friends came to help me finish the cleanup.{/i}"
    k "{i}I do feel guilty that I’m making them worry about me like this…{/i}"
    k "{i}But I know this is just the start… I have to prove to them this will all be worth it!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campfence_sunset with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show hiro2_pe at p5_1
    show hiro2 tired1 at p5_1
    show yoichi2_pe at p5_2
    show yoichi2 tired1 at p5_2
    show keitaro2_pe at p5_3
    show keitaro2 tired1 at p5_3
    show natsumi_pe at p5_4
    show natsumi normal1 at p5_4
    show hunter_pe at p5_5
    show hunter normal2 at p5_5
    voice audio.keitaro_v_relief4
    k "Whew…. That was really tiring… Thank you for helping me out, guys."

    show yoichi2 tired1 at p5_2
    voice audio.yoichi_v_apology3
    yi "Hmph. We could’ve finished earlier if we didn’t have to do all those extra chores from that twerp. "

    show hiro2 sigh3 at p5_1
    voice audio.hiro_v_sigh3a
    hi "*sigh* I still can’t believe we agreed to do all that… We should’ve let Taiga and his minions get in trouble for not doing their share."

    show keitaro2 sad1 at p5_3
    voice audio.keitaro_v_apology2
    k "I-I’m really sorry about this, guys…"

    show natsumi shy1 at p5_4
    voice audio.natsumi_v_sympathy2
    n "A-Ah, please don’t feel bad, Keitaro! We really wanted to help you!"

    hide hunter_pe
    hide hunter normal2
    show hunter2_pe at p5_5
    show hunter2 smile1 at p5_5
    voice audio.hunter_v_confident1
    hu "I’m sure Hiro here is just cranky from being hungry."

    hide hiro2_pe
    hide hiro2 sigh3
    show hiro_pe at p5_1
    show hiro talking1 at p5_1
    voice audio.hiro_v_agree4c
    hi "You said it, Hunter. Now I’m curious what Bro-Aiden cooked up for dinner."

    show natsumi talking4 at p5_4
    voice audio.natsumi_v_surprised1
    n "Oh! He did mention earlier that he was going to prepare something special for tonight!"

    show yoichi2 sniff1 at p5_2
    voice audio.yoichi_v_sniff1
    yi "*sniff* *sniff* I can smell it from here. It’s roast pork for sure."

    show hiro amazed1 at p5_1
    voice audio.hiro_v_amazed2
    hi "Oh boy, I love roast pork! Dibs on the ribs!"

    hide hiro_pe
    hide hiro amazed1
    with moveoutleft

    hide yoichi2_pe
    hide yoichi2 sniff1
    show yoichi_pe at p5_2
    show yoichi angry1 at p5_2
    voice audio.yoichi_v_hey2
    yi "Not if I get there first!"

    hide yoichi_pe
    hide yoichi angry1
    with moveoutleft

    show natsumi angry2 at p5_4
    voice audio.natsumi_v_annoyed4d
    n "H-Hey, come back here you two! You haven’t washed up yet!"

    hide natsumi_pe
    hide natsumi angry2
    with moveoutleft

    show keitaro2_pe at left2
    show keitaro2 smile1 at left2
    show hunter2_pe at right2
    show hunter2 normal1 at right2
    with move

    hide hunter2_pe
    hide hunter2 normal1
    show hunter_pe at right2
    show hunter smile1 at right2
    voice audio.hunter_v_keitaro2
    hu "Want to come with us for dinner, Keitaro?"

    show keitaro2 compassion3 at left2
    voice audio.keitaro_v_oh4
    k "O-Oh, not just yet, I have to move my stuff into Taiga’s cabin first."

    show hunter talking1 at right2
    voice audio.hunter_v_compassion2a
    hu "I see. I hope everything goes well in there…! You can just catch up with us, I’ll tell them to wait for you!"

    hide keitaro2_pe
    hide keitaro2 compassion3
    show keitaro_pe at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_gratitude3a
    k "Thank you, Hunter! And no, you guys don’t have to wait for me! Please go ahead!"

    show hunter smile1 at right2
    voice audio.hunter_v_goodbye2
    hu "O-Okay…! We’ll see you later then!"

    hide hunter_pe
    hide hunter smile1
    with dissolve

    show keitaro_pe at left
    show keitaro normal1 at left
    with move

    show yoshinori_camp at right
    show yoshinori talking1 at right
    with dissolve

    voice audio.yoshinori_v_goodeve1b
    yo "Good evening, Keitaro!"

    show keitaro talking1 at left
    voice audio.keitaro_v_yoshinori1
    k "O-Oh, Scoutmaster Yoshi!"

    show keitaro_pe at left2
    show keitaro normal1 at left2
    show yoshinori_camp at right2
    show yoshinori talking3 at right2
    with move

    voice audio.yoshinori_v_thinking1
    yo "I assume you’re finished with cleaning duty. Off to get some dinner?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "Not just yet, sir!"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_impressed2
    yo "It’s a good thing I saw you over here! I wanted to acknowledge how you and the other campers showed great sportsmanship with today’s event!"
    yo "You don’t know how proud I am of each and every one of you!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_gratitude3a
    k "T-Thank you, sir!"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at right2
    show yoshinori2 talking3 at right2
    voice audio.yoshinori_v_gratitude2
    yo "Ah, I should be the one thanking you! If it wasn’t for the talk we had last night, I wouldn’t have pushed this activity through!"
    yo "Sir Goro looked very impressed after he saw the campers having a clean, fun competition!"

    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at right2
    show yoshinori talking1 at right2
    voice audio.yoshinori_v_conjunction4a
    yo "At this rate, I actually think we may have a chance to continue the camp term!"
    yo "But to be honest, I was a little nervous after seeing your team lose to Taiga’s. And as much as I didn’t want to snoop, I heard about the bet that your teams made."

    show keitaro surprised2 at left2
    voice audio.keitaro_v_oh3
    k "O-Oh… You heard that, Scoutmaster Yoshi…?"

    show yoshinori talking3 at right2
    voice audio.yoshinori_v_agree4a
    yo "Yes. I’m surprised you actually offered him something as bold as a bet. "
    yo "And from what I heard, you’re moving into their cabin now, is that right?"

    hide keitaro_pe
    hide keitaro surprised2
    show keitaro2_pe at left2
    show keitaro2 shy3 at left2
    voice audio.keitaro_v_yessir1c
    k "Y-Yes, sir. I hope that’s not breaking any rules..."

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_worry2b
    yo "That’s totally fine, as long as you’re also alright with it!"
    yo "I have to say it makes me a little worried, though. It’s no secret that Taiga’s group can be a little… ermm… hostile towards you based on what I’ve seen these past few days."

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at right2
    show yoshinori2 talking1 at right2
    voice audio.yoshinori_v_impressed2
    yo "But I know you’re a smart boy! That’s why you let him win on purpose right?"

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_conjunction2c
    k "…I actually didn’t let him win on purpose, Scoutmaster Yoshi… I actually lost fair and square on the rope climb."

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at right2
    show yoshinori confused3 at right2
    voice audio.yoshinori_v_confused4a
    yo "W-What…? Well, that’s odd… I could’ve sworn your team would win that one…"

    hide keitaro2_pe
    hide keitaro2 thinking1
    show keitaro_pe at left2
    show keitaro confused1 at left2
    voice audio.keitaro_v_doubt2
    k "Is Taiga’s win really that surprising to everyone? "
    k "I mean… Taiga’s team did their best on that race too… We had an equal chance of winning it."

    show yoshinori talking5 at right2
    voice audio.yoshinori_v_conjunction8b
    yo "Well, knowing Taiga, I was just rooting for you guys to win, since I was worried that he might be up to no good…"
    yo "But, nevertheless, I trust you enough, and I believe that you know what you’re doing! "

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction2c
    k "I really think there’s a lot more to Taiga than just a bully, Scoutmaster Yoshi…"

    show yoshinori thinking1 at right2
    voice audio.yoshinori_v_thinking1
    yo "Well, about that—"

    show keitaro_pe at p4_1
    show keitaro surprised1 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori surprised1 at p4_2
    with move

    show yuri_camp_cap at p4_3
    show yuri talking4 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    with dissolve

    voice audio.yuri_v_yoshinori3
    yu "Yoshi! There you are!"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_surprised4a
    yo "Oh, you guys need me for something?"

    show aiden talking1 at p4_4
    voice audio.aiden_v_rush3a
    a "Gramps is gonna hold a debriefing for today’s activity at the office, and he wants us to be there. "

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_agree6e
    yo "Ahh right right, I’ll head there immediately!"
    yo "Keitaro, I apologize to cut our conversation short, but I have scoutmaster duties to attend to!"

    show yoshinori confident1 at p4_2
    voice audio.yoshinori_v_keitaro2
    yo "I promise I’ll talk more with you later! "

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_yessir1b
    k "It’s okay, Scoutmaster Yoshi! Please go ahead!"

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_agree6e
    yo "Alright, I’ll see you later!"

    hide yoshinori_camp
    hide yoshinori talking1
    hide yuri_camp_cap
    hide yuri talking4
    hide aiden_camp
    hide aiden talking1
    with dissolve

    show keitaro_pe at center
    show keitaro sigh1 at center
    with move

    voice audio.keitaro_v_relief2
    k "Whew… I guess I should start moving my stuff to Taiga’s cabin now."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    k "{i}After talking with everyone… I can’t shake the feeling that a lot of them really see Taiga as this shallow person who’s just up to no good all the time…{/i}"
    k "{i}But, I just can’t help it… For some reason, I really want to know about him more than anyone else.{/i}"
    k "{i}…I guess there’s really nothing I can do for now except go with the flow.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    play sound doorclose
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_taiga_sunset with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show keitaro_pe at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_amazed1
    k "Oh wow… Their cabin looks really… weird."
    k "And it’s a little messy compared to ours too… Well… I guess it’s because Natsumi lives with us…"

    voice audio.taiga_v_impatient1
    t "Took you long enough, slowpoke!"

    show keitaro_pe at right2
    show keitaro shy2 at right2
    with move

    show taiga3_towel at left2
    show taiga angry1 at left2
    with dissolve

    voice audio.keitaro_v_greeting1
    k "H-Hi, Taiga."

    hide taiga3_towel
    hide taiga angry1
    show taiga_towel at left2
    show taiga angry2 at left2
    voice audio.taiga_v_insult4b
    t "Don’t you ‘hi’ me, you dweeb! "

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Oh, are you about to take a shower? Do you mind if I also-"

    hide taiga_towel
    hide taiga angry2
    show taiga3_towel at left2
    show taiga talking2 at left2
    voice audio.taiga2_v_disagree2a
    t "Nope! You still have chores to do!"

    show keitaro surprised1 at right2
    voice audio.keitaro_v_question5
    k "W-What?"

    show taiga confused1 at left2
    voice audio.taiga2_v_confused1b
    t "Can’t you see this cabin’s a freaking mess? Why don’t you be a good roomie and tidy this up?"

    $ shuffle_menu()
    $ working = False
    menu:
        t "Can’t you see this cabin’s a freaking mess? Why don’t you be a good roomie and tidy this up?{fast}"
        "Why don't you do it yourself?":
            $ working = True
            $ score_taiga -= 2
            hide keitaro_pe
            hide keitaro surprised1
            show keitaro2_pe at right2
            show keitaro2 confused2 at right2
            voice audio.keitaro_v_but2
            k "B-But Taiga... That's not my job... "
            k "Shouldn't you do your own chores?"

            hide taiga3_towel
            hide taiga confused1
            show taiga_towel at left2
            show taiga angry2 at left2
            voice audio.taiga_v_wtf4
            t "Why the fuck do you think you're here?! You lost the bet, so suck it up! "
        "But I'm tired...":
            $ working = True
            $ score_taiga -= 1
            show keitaro sigh2 at right2
            voice audio.keitaro_v_taiga6
            k "B-But, Taiga, I’m really tired from cleaning duty… Can’t I rest up a little…?"

            show taiga annoyed2 at left2
            voice audio.taiga_v_worry1a
            t "You think you’re on a vacation or something? I didn’t put you here to get comfortable."
        "Can I unpack my stuff first?":
            $ working = True
            show keitaro sigh2 at right2
            voice audio.keitaro_v_taiga6
            k "Can I at least unpack my stuff first?"

            show taiga annoyed2 at left2
            voice audio.taiga_v_worry1a
            t "You think you’re on a vacation or something? I didn’t put you here to get comfortable."
        "Okay...":
            $ working = True
            $ score_taiga += 1
            hide keitaro_pe
            hide keitaro surprised1
            show keitaro2_pe at right2
            show keitaro2 sad1 at right2
            voice audio.keitaro_v_okay1
            k "Okay..."

            show taiga annoyed3 at left2
            voice audio.taiga_v_annoyed4b
            t "Tch… That whiney face of yours pisses me off."


    t "I want this place spotless after my shower or else you’ll be sleeping outside!"

    hide taiga_towel
    hide taiga angry2
    show taiga3_towel at left2
    show taiga talking2 at left2
    voice audio.taiga_v_donteventhink1
    t "And don’t you dare put your stuff close to my spot! I don’t wanna wake up every day to your stupid face!"

    hide keitaro_pe
    hide keitaro sigh2
    show keitaro2_pe at right2
    show keitaro2 sad2 at right2
    voice audio.keitaro_v_agree5c
    k "A-Alright…"

    hide taiga3_towel
    hide taiga talking2
    show taiga_towel at left2
    show taiga talking1 at left2
    voice audio.taiga_v_rush1c
    t "Now get moving, you dumbass!"

    hide taiga_towel
    hide taiga talking1
    with dissolve

    show keitaro2_pe at center
    show keitaro2 sad1 at center
    with move

    k "..."

    show keitaro2 sigh3 at center
    voice audio.keitaro_v_sigh4
    k "*sigh* Maybe my friends were right…"

    hide keitaro2_pe
    hide keitaro2 sigh3
    show keitaro_pe at center
    show keitaro panic1 at center
    voice audio.keitaro_v_surprised2
    k "Gah! Snap out of it, Keitaro! You shouldn’t be thinking about giving up at this point!"
    k "Okay, whew… Time to tidy this cabin up…!"

    show keitaro_pe at right2
    show keitaro panic1 at right2
    with move

    hide keitaro_pe
    hide keitaro panic1
    show keitaro2_pe at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking5a
    k "Hmm… This must be Eduard's and Lee’s beds… I didn’t expect either of them to have so much clutter in their spaces… "
    k "And they even managed to use the other beds as places to pile up their stuff."

    show keitaro2 confused2 at right2
    voice audio.keitaro_v_surprised7
    k "How did they manage to bring all this to camp?"

    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    hide keitaro2_pe
    hide keitaro2 confused2
    show keitaro_pe at right2
    show keitaro sigh1 at right2
    voice audio.keitaro_v_relief2
    k "Whew… Alright, I guess that works for now over here…"
    k "I guess I should put my bags somewhere too while I’m at it."

    hide keitaro_pe
    hide keitaro sigh1
    show keitaro2_pe at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking5a
    k "Hmm… That spot over there is open."

    show keitaro2_pe at left
    show keitaro2 talking2 at left
    with move


    k "I guess I’ll take the top bunk over here. That should be far enough from Taiga like he asked…"

    play sound bagdrop
    hide keitaro2_pe
    hide keitaro2 thinking1
    show keitaro_pe at left
    show keitaro talking1 at left
    voice audio.keitaro_v_agree5e
    k "Alright, now that’s set, back to cleaning."

    show keitaro_pe at center
    show keitaro shy3 at center
    with move

    voice audio.keitaro_v_aah2
    k "Hngh… How did Taiga manage to mess up his spot like this? The sheets aren’t made and there’s dirty clothes everywhere…"
    k "Guess there’s no use complaining, I really don’t have a choice but to tidy this up."


    show keitaro_pe at left2
    show keitaro confused2 at left2
    with move

    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    show keitaro confused1 at left2
    voice audio.keitaro_v_surprised6
    k "Hmm? What’s this?"

    show cg_fade
    show fx_taigajournal at fx_pos with dissolve

    voice audio.keitaro_v_thinking1
    k "A… book?"

    voice audio.keitaro_v_thinking5a
    k "But it doesn’t even have a title."

    voice audio.keitaro_v_letssee1
    k "I wonder what’s inside-"

    play music where_am_i loop
    hide cg_fade
    hide fx_taigajournal
    show keitaro panic1 at left2
    voice audio.eduard_v_greeting1
    e "Stop right there, heathen!" with vpunch
    k "!!!"

    show eduard_camp at right2
    show eduard angry1 at right2
    show lee_camp at right
    show lee angry1 at right
    with dissolve

    show keitaro_pe at left2
    show keitaro worry1 at left2
    show eduard_camp at center
    show eduard annoyed3 at center
    show lee_camp at right2
    show lee angry1 at right2
    with move

    voice audio.eduard_v_annoyed4c
    e "No wonder we couldn’t find you at the obstacle course! You’re busy over here snooping around our stuff!"

    show lee angry3 at right2
    voice audio.lee_v_suspicious2a
    l "You are indeed a crafty thief! You immediately went into Taiga’s possessions to gain intel on our inner workings!"

    show keitaro panic1 at left2
    voice audio.keitaro_v_denial2
    k "W-Wait no, I wasn’t doing anything like that—"

    show eduard_camp at left2
    show eduard annoyed3 at left2
    with move

    show eduard_camp at center
    show eduard angry1 at center
    with move

    voice audio.eduard_v_rage5
    e "The nerve of you to steal Taiga’s most prized possession! How did you even know it was under his bed?!"
    e "Wait till Taiga hears about this! You are SO gonna get it!"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_disagree1
    k "I-I wasn’t stealing, I swear! Taiga ordered me to clean up!"
    k "…And I didn’t even know this book was his!"

    show lee angry2 at right2
    voice audio.lee_v_suspicious3a
    l "I sense deception! There is a less-than-ten percent probability that you found this item by sheer coincidence!"
    l "It is much more likely that you are attempting to blackmail him, scoundrel!"

    show eduard annoyed1 at center
    voice audio.eduard_v_celebrate2
    e "Ugh! I knew making you stay here was a bad idea! I can’t believe Taiga ordered you to move in!"
    e "Why couldn’t he have just, like, dared you to leave once and for all anyway?!"

    show lee talking2 at right2
    voice audio.lee_v_agree1c
    l "I agree, now you have twice the opportunities to strike us when we least expect it! "

    show eduard sigh1 at center
    voice audio.eduard_v_angry2
    e "Now tell me where you found this exactly so I can put this back before Taiga-"

    voice audio.taiga2_v_hey1h
    mys_taiga "HEY!!!" with vpunch

    show eduard surprised2 at center
    voice audio.eduard_v_surprised1a
    e "*gasp*"

    show keitaro_pe at p4_1
    show keitaro worry1 at p4_1
    show eduard_camp at p4_3
    show eduard surprised1 at p4_3
    show lee_camp at p4_4
    show lee surprised1 at p4_4
    with move

    show taiga_camp at p4_2
    show taiga angry2 at p4_2
    with dissolve

    voice audio.taiga_v_wtf2
    t "What the fuck are you doing with my book?! "

    show taiga_camp at p4_3
    show taiga annoyed1 at p4_3
    with move

    show taiga_camp at p4_2
    show taiga annoyed2 at p4_2
    with move

    voice audio.taiga_v_angry2b
    t "How many times do I have to tell you not to touch my stuff?! "

    show eduard worry2 at p4_3
    voice audio.eduard_v_denial1
    e "Wait, I swear it wasn’t me, Taiga! It’s this brunette! He was snooping, so I snatched it away from him!"

    show lee talking2 at p4_4
    voice audio.lee_v_taiga3
    l "I can testify, Taiga! This is all but a misunderstanding!"

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_angry2
    e "D-Don’t worry though, WE caught him just in time, and he didn’t read a single word of it! "
    t "..."

    show taiga_camp at p5_2
    show taiga angry2 at p5_2
    with move

    voice audio.taiga_v_angry1a
    t "You!!! I asked you to clean… not snoop around, you fucking stalker!"
    t "This is the first and last time I’ll see you touch my stuff, you got that, asshole?!"

    hide keitaro_pe
    hide keitaro worry1
    show keitaro2_pe at p4_1
    show keitaro2 worry1 at p4_1
    voice audio.keitaro_v_taiga6
    k "*gulp* Y-Yes, Taiga…"

    show taiga_camp at p4_2
    show taiga angry3 at p4_2
    with move

    hide taiga_camp
    hide taiga angry3
    show taiga3_camp at p4_2
    show taiga angry3 at p4_2
    voice audio.taiga_v_angry3c2
    t "Grr! You just keep doing things to make me angry, don’t you? I guess you really like getting punished, huh?"

    show taiga annoyed1 at p4_2
    voice audio.taiga_v_annoyed3a
    t "Hmph… You’re lucky I’m tired tonight, so I’m gonna let this one slide for now."

    hide taiga3_camp
    hide taiga annoyed1
    show taiga_camp at p4_2
    show taiga angry2 at p4_2
    voice audio.taiga_v_angry4a
    t "But don’t think I’m gonna go easy on you! I’ll make sure you pay for this tomorrow!"

    show keitaro2 sad2 at p4_1
    k "..."

    hide taiga_camp
    hide taiga angry2
    show taiga3_camp at p4_2
    show taiga talking1 at p4_2
    voice audio.taiga_v_rush1c
    t "No more chores tonight. Now go take a fucking shower before you stink up the whole room!"
    t "I’m grabbing some dinner. I’m outta here."

    hide taiga3_camp
    hide taiga talking1
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    show eduard surprised1 at p4_3
    voice audio.eduard_v_wait4
    e "W-We’re coming with you, Taiga..!"

    hide eduard_camp
    hide eduard surprised1
    hide lee_camp
    hide lee talking2
    with dissolve

    play music summer_beetle_slow loop
    show keitaro2_pe at center
    show keitaro2 tired1 at center
    with move

    voice audio.keitaro_v_relief5c
    k "Whew…"
    k "That was close… I thought Taiga was really gonna hit me back there…"

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Something felt weird though… I didn’t know Taiga was the type of person who’s into books…"
    k "And for him to get so angry about me almost reading it… It must be something very important…"

    show keitaro2 thinking2 at center
    k "…Makes me really curious what’s inside that book. "

    show keitaro2 sigh3 at center
    voice audio.keitaro_v_sigh4
    k "*sigh* It’s a bad idea to try and snoop around after what Taiga said… "

    show keitaro2 shy3 at center
    voice audio.keitaro_v_relief5a
    k "Today was really exhausting… I don’t think I have an appetite for dinner… "
    k "I guess I’ll get changed and update my journal before sleeping… "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()
    scene cg black with fade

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
    g "I’ve gathered you all here today to inform you of my conclusion, regarding today’s event."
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
    voice audio.goro_v_impressed3b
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
    hide goro2 confused2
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
    hide aiden surprised2
    show aiden2_camp at p4_4
    show aiden2 compassion2 at p4_4
    voice audio.aiden_v_rush3e
    a "C’mon, Yoshi! Isn’t this what we were all working hard for?"

    show yuri compassion1 at p4_1
    voice audio.yuri_v_agree1c
    yu "That’s right, Yoshi! Keep your chin up! You deserve this!"

    show yoshinori compassion2 at p4_3
    voice audio.yoshinori_v_gratitude3e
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
    voice audio.aiden_v_conjunction5a
    a "Besides, I’ve never actually seen the campers work together like that. Did you see their faces all through the activity?"

    show aiden2 laugh1 at p4_4
    voice audio.aiden_v_laugh2
    a "They were all laughing and smiling like it was the best day of their lives!"


    a "You should learn a thing or two from them, Gramps! Smiling actually suits you!"

    hide goro_casual
    hide goro relief2
    show goro2_casual at p4_2
    show goro2 talking8 at p4_2
    voice audio.goro_v_goodbye1a
    g "Ahem! I believe I made my point clear. This meeting is adjourned! You’re all dismissed!"

    hide yuri_camp
    hide yuri surprised3
    hide aiden2_camp
    hide aiden2 laugh1
    with dissolve

    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    with move

    show goro2 talking1 at p4_2
    voice audio.goro_v_yoshinori5
    g "Wait. Stay here, Yoshinori."

    show goro2_casual at left2
    show goro2 normal1 at left2
    show yoshinori_camp at right2
    show yoshinori confused1 at right2
    with move

    voice audio.yoshinori_v_sir1b
    yo "S-Sir…? "

    hide goro2_casual
    hide goro2 normal1
    show goro_casual at left2
    show goro talking2 at left2
    voice audio.goro_v_conjunction4b
    g "I didn’t want to say this in front of Aiden and Yuri… but I’m sure we both know what happened after that rope-climbing event…"

    show yoshinori talking5 at right2
    voice audio.yoshinori_v_agree5d
    yo "Y-Yes, sir."

    show goro confused3 at left2
    voice audio.goro_v_thinking1a
    g "You’re well aware that both Mr. Nagame and Mr. Akatora don’t get along, so why didn’t you stop them from engaging in a bet?"

    show yoshinori talking6 at right2
    voice audio.yoshinori_v_conjunction8c
    yo "B-Before I answer your question, sir… Honestly, I can’t take all the credit…"

    show yoshinori talking5 at right2
    voice audio.yoshinori_v_conjunction4a
    yo "I talked to Keitaro the other night… It was through him that I realized to step up my duties as a scoutmaster, and prove to you that this year’s batch is different."

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_conjunction3a
    yo "A hopeful and positive influence like him is what the camp has been missing all these years."
    yo "And on that note, I have faith in Keitaro’s intentions for Taiga with regards to their recent arrangement."

    show goro confused3 at left2
    voice audio.goro_v_worry1d
    g "Let’s not forget that Mr. Akatora is the same boy who jeopardized last year’s events. If we’re not careful, we could be repeating our mistakes with this batch."
    g "I’m counting on you to keep your eye on those two, considering the tension between them."

    hide goro_casual
    hide goro confused3
    show goro2_casual at left2
    show goro2 confused1 at left2
    voice audio.goro_v_worry2c
    g "We can’t let a few bad eggs bring the camp down again. Understood?"

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_agree5a
    yo "Yes, sir!"

    show goro2 talking2 at left2
    voice audio.goro_v_suspicious1
    g "And Yoshinori - don’t get complacent, as this sportsfest is just one success after the multiple failures we’ve had."

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at right2
    show yoshinori2 worry1 at right2
    voice audio.yoshinori_v_goro4
    yo "S-Sir… "

    show goro2 talking8 at left2
    voice audio.goro_v_impressed3
    g "Nonetheless, it’s a good start."

    hide yoshinori2_camp
    hide yoshinori2 worry1
    show yoshinori_camp at right2
    show yoshinori surprised2 at right2
    yo "...!"

    hide goro2_casual
    hide goro2 talking8
    show goro_casual at left2
    show goro normal2 at left2
    voice audio.goro_v_encourage4
    g "I will extend my stay here at Camp Buddy to oversee your performance. I want to see for myself how you plan to redeem the camp’s reputation."

    hide yoshinori_camp
    hide yoshinori surprised2
    show yoshinori2_camp at right2
    show yoshinori2 laugh1 at right2
    voice audio.yoshinori_v_scared1
    yo "Thank you very much, sir! I won’t let you down!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day9_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
