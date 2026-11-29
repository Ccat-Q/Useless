label day8_yoichi:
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

    voice audio.aiden_v_amazed1
    a "Awesome! Then, will the first participants please proceed to their corresponding positions? The monkey bar race is about to begin!"

    show yoichi playful3 at p7_7d
    voice audio.yoichi_v_hah2
    yi "Ha! Good thing I’m first! You guys all just sit back, and watch how it’s done!"

    show hiro angry1 at p7_4d
    voice audio.hiro_v_yoichi1
    hi "You better not be all talk and win this one, Wolfboy!"

    show hunter talking2 at p7_6d
    voice audio.hunter_v_encourage1
    hu "Y-You can do it, Yoichi! "

    show natsumi talking1 at p7_3d
    voice audio.natsumi_v_encourage1
    n "We’ll be cheering you on from the bench! Best of luck, Yoichi!"

    hide natsumi_pe
    hide natsumi talking1
    hide hunter_pe
    hide hunter talking2
    hide hiro_pe
    hide hiro angry1
    hide aiden_camp
    hide aiden talking1
    with dissolve

    show keitaro_pe at left2
    show keitaro normal1 at left2
    show yoichi_pe at right2
    show yoichi playful3 at right2
    with move

    voice audio.yoichi_v_worry1a
    yi "What’s wrong? Afraid I’m gonna lose?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_denial7c2
    k "No, Yoichi. I honestly think you’re gonna win this one!"

    show yoichi confused3 at right2
    voice audio.yoichi_v_confused1
    yi "Then what are you still doing here?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_encourage1
    k "I just wanted to give you a little extra support!"

    show yoichi shy3 at right2
    voice audio.yoichi_v_surprised2
    yi "W-Wha— I don’t need no cheerleader!"

    hide keitaro_pe
    hide keitaro talking1
    show keitaro2_pe at left2
    show keitaro2 compassion1 at left2
    voice audio.keitaro_v_well2
    k "W-Well, I’ll still cheer you on regardless. "

    hide yoichi_pe
    hide yoichi shy3
    show yoichi2_pe at right2
    show yoichi2 talking3 at right2
    voice audio.yoichi_v_agree1
    yi "Do whatever you want."
    yi "You’re lucky I’m even playing along. I don’t usually participate in lame events like this. I already got fed up with it all last year."

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_oh4
    k "Oh yeah… "

    hide keitaro2_pe
    hide keitaro2 compassion1
    show keitaro_pe at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_thinking5a
    k "Tell you what. How about I give you a treat if you win this match?"

    show yoichi2 confused3 at right2
    voice audio.yoichi_v_confused1
    yi "Huh? What kind of treat? "

    $ shuffle_menu()
    $ working = False
    menu:
        yi "Huh? What kind of treat? {fast}"
        "A sponge bath.":
            $ working = True
            $ score_yoichi -= 2
            hide keitaro_pe
            hide keitaro talking1
            show keitaro2_pe at left2
            show keitaro2 talking1 at left2
            voice audio.keitaro_v_thinking2
            k "You might get really sweaty and dirty after this, so how about a sponge bath? "

            show yoichi2 annoyed4 at right2
            voice audio.yoichi_v_disagree2
            yi "Ugh. No thanks."

            hide yoichi2_pe
            hide yoichi2 annoyed4
            show yoichi_pe at right2
            show yoichi playful1 at right2
            voice audio.yoichi_v_hah1
            yi "Suck my dick if I win, that’s a better treat!"

            hide keitaro2_pe
            hide keitaro2 talking1
            show keitaro_pe_blush1 at left2
            show keitaro surprised1 at left2
            voice audio.keitaro_v_yoichi6
            k "Y-Yoichi..!"

            show keitaro worry1 at left2
            voice audio.keitaro_v_dontworry2
            k "Don’t worry… I’ll try and come up with a better treat for you…"

            show yoichi confident3 at right2
            voice audio.yoichi_v_conjunction1a1
            yi "Well, you better think quick since I’m gonna win this one in a flash!"
        "A kiss.":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro_pe
            hide keitaro talking1
            show keitaro2_pe at left2
            show keitaro2 talking1 at left2
            voice audio.keitaro_v_thinking1
            k "How about a kiss?"

            show yoichi2 angry1 at right2
            voice audio.yoichi_v_annoyed5b1
            yi "Eughhh! That’s corny as fuck!"

            hide yoichi2_pe
            hide yoichi2 annoyed4
            show yoichi_pe at right2
            show yoichi playful1 at right2
            voice audio.yoichi_v_hah1
            yi "Suck my dick if I win, that’s a better treat!"

            hide keitaro2_pe
            hide keitaro2 talking1
            show keitaro_pe_blush1 at left2
            show keitaro surprised1 at left2
            voice audio.keitaro_v_yoichi6
            k "Y-Yoichi..!"

            show keitaro worry1 at left2
            voice audio.keitaro_v_dontworry2
            k "Don’t worry… I’ll try and come up with a better treat for you…"

            show yoichi confident3 at right2
            voice audio.yoichi_v_conjunction1a1
            yi "Well, you better think quick since I’m gonna win this one in a flash!"
        "Marshmallows.":
            $ working = True
            $ score_yoichi += 1
            show keitaro talking1 at left2
            voice audio.keitaro_v_thinking1
            k "Why don't I sneak you a bag of marshmallows from the kitchen, hehe? "
            k "They’re your favorite, right?"

            show yoichi2 talking4 at right2
            voice audio.yoichi_v_conjunction1c
            yi "Guess that’ll do~"
            yi "I'll put anything you give me in my mouth, you know~"

            hide keitaro_pe
            hide keitaro talking1
            show keitaro2_pe_blush1 at left2
            show keitaro2 shy1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ahh…"
        "A handjob.":
            $ working = True
            $ score_yoichi += 2
            hide keitaro_pe
            hide keitaro talking1
            show keitaro2_pe at left2
            show keitaro2 talking1 at left2
            voice audio.keitaro_v_thinking1
            k "Umm… How about I take care of that morning 'problem' of yours…?"

            hide yoichi2_pe
            hide yoichi2 confused3
            show yoichi_pe at right2
            show yoichi excited1 at right2
            voice audio.yoichi_v_celebrate2
            yi "Hell yeah! I wouldn’t say no to a free jerk-off!"

            show yoichi grin1 at right2
            voice audio.yoichi_v_hah1
            yi "You sure know how to get me pumped up!"

            hide keitaro2_pe
            hide keitaro2 talking1
            show keitaro_pe_blush1 at left2
            show keitaro surprised1 at left2
            voice audio.keitaro_v_denial4
            k "A-Ah…! I meant I wanted to give you a bath not a-"

            show yoichi playful1 at right2
            voice audio.yoichi_v_disagree2
            yi "Nope. I know exactly what you meant, so don’t even bother trying to take it back!"

            hide keitaro_pe_blush1
            hide keitaro surprised1
            show keitaro2_pe_blush1 at left2
            show keitaro2 shy1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ahh…"

    show eduard_pe at p5_5
    show eduard angry1 at p5_5
    with dissolve

    hide yoichi2_pe
    hide yoichi2 talking4
    show yoichi_pe at right2
    show yoichi talking1 at right2
    voice audio.yoichi_v_thinking2
    yi "Anyway, it looks like I’m up against Spaghetti-boy there."

    show yoichi confident1 at right2
    voice audio.yoichi_v_hah2
    yi "This will be a piece of cake. Talk about a stolen win."

    hide keitaro_pe_blush1
    hide keitaro worry1
    hide keitaro2_pe_blush1
    hide keitaro2 shy1
    show keitaro2_pe at left2
    show keitaro2 talking1 at left2
    voice audio.keitaro_v_well1
    k "W-Well, don’t let your guard down, Yoichi. Just make sure to do your best and we’ll win for sure!"

    show yoichi talking2 at right2
    voice audio.yoichi_v_annoyed2
    yi "Pshhh! Like you need to be worried. I can handle myself just fine!"

    hide keitaro2_pe
    hide keitaro2 talking1
    show keitaro_pe_blush1 at left2
    show keitaro smile1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha! Alright! I believe in you, Yoichi!"

    hide keitaro_pe_blush1
    hide keitaro smile1
    with dissolve

    show yoichi_pe at center
    show yoichi talking2 at center
    with move

    hide yoichi_pe
    hide yoichi talking1
    show yoichi2_pe at center
    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_apology2
    yi "Hmph. That idiot… Why does he always have to say that weird stuff? "
    yi "I’m the one who’s supposed to annoy him, not the other way around. "

    hide yoichi2_pe
    hide yoichi2 annoyed1
    show yoichi_pe at center
    show yoichi confident1 at center
    voice audio.yoichi_v_sigh2
    yi "Oh well. Gotta focus. Don’t wanna embarrass myself by losing this round."

    show yoichi laugh1 at center

    yi "Gahaha! As if! I can’t believe I’m even thinking about losing!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ renpy.pause (2.0, hard=True)

    scene bg_obstacle_day with fade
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
    a "The first portion of this race will be the monkey bars! This course will definitely need you to get those muscles up and pumping!"

    hide aiden_camp
    hide aiden talking1
    with dissolve

    show yoichi_pe at left2
    show yoichi playful1 at left2
    show eduard_pe at right2
    show eduard angry1 at right2
    with dissolve

    voice audio.yoichi_v_hah2
    yi "Are you ready to lose, Spaghetti-boy?"

    show eduard surprised1 at right2
    voice audio.eduard_v_insult2b
    e "Spaghetti-boy?! Why I never! Are you insulting my fabulous hair?!"

    show yoichi angry1 at left2
    voice audio.yoichi_v_teasing1
    yi "You better not try any funny business or else I’m gonna straighten up those curls of yours."

    show eduard annoyed1 at right2
    voice audio.eduard_v_hashtag1a
    e "Wow, Mr. Cocky much? Don’t think you’re gonna win just because you have big, beefy… succulent… pecs… "

    show yoichi angry2 at left2
    voice audio.yoichi_v_hey1
    yi "HEY! Eyes are up here, you weirdo!"

    show eduard angry2 at right2
    voice audio.eduard_v_boastful2
    e "WHAT I’M SAYING IS… I’m a lot stronger that you might think! I’m a glamazon when it comes to competing!"

    hide yoichi_pe
    hide yoichi angry2
    show yoichi2_pe at left2
    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh, whatever. You’re not making any sense at all."

    hide yoichi2_pe
    hide yoichi2 annoyed1
    hide eduard_pe
    hide eduard angry2
    with dissolve

    show aiden2_camp at center
    show aiden2 excited1 at center
    with dissolve

    voice audio.aiden_v_onyourmark1
    a "Alright! On your marks!"

    voice audio.aiden_v_getset1b
    a "Get set..."

    play sound longwhistle
    voice audio.aiden_v_go1a
    a "GO!!!"

    scene cg yoichi4_1 with fade
    play bgsound crowdcheer loop

    voice audio.aiden_v_woah1
    a "Whoa! Would you look at those muscles go to work!"
    a "He’s swinging through those bars without breaking a sweat!"

    voice audio.hiro_v_celebrate1
    hi "Alright! Wolfboy’s totally kicking his butt! "

    voice audio.hunter_v_denial5
    hu "But... look how far ahead he is!"

    voice audio.natsumi_v_encourage1
    n "We'll win for sure at this rate!"

    voice audio.keitaro_v_rush3a
    k "Let’s keep cheering him on, guys! Yoichi, you got this! "

    voice audio.taiga_v_eduard20
    t "Eduard! What are you doing?!"

    voice audio.eduard_v_celebrate2
    e "I can’t really focus here…! Do you see those muscles?! They’re just so… juicy~! "

    voice audio.lee_v_eduard13
    l "You have to move your body like a pendulum, Eduard! Start generating forward momentum, quickly!"

    voice audio.aiden_v_impressed3c
    a "Looks like Eduard from Team Taiga has fallen behind! He’s no match for those biceps!"

    show cg yoichi4_2 with dissolve
    a "Yoichi has secured his position! The gap between the two is only getting bigger and bigger!"

    voice audio.aiden_v_rush1
    a "If this keeps up, Team Taiga can say goodbye to this round!"

    voice audio.taiga_v_idiot2
    t "Ugh, I shouldn’t have put Eduard in this race! He’s worthless!"

    voice audio.lee_v_eduard14
    l "Eduard! Come on, you have to counterbalance your weight properly!"

    voice audio.eduard_v_annoyed5b
    e "My arms can’t handle this anymore! I’m gonna f-"

    voice audio.eduard_v_pain1
    e "AHH!" with vpunch

    voice audio.aiden_v_worry3d
    a "ANNNDD Eduard from Team Taiga is down! He’s gotta get back up on those bars to finish the race!"
    a "But it looks like he won’t have the time! Yoichi is almost to the finish line!"

    show cg yoichi4_3 with dissolve
    voice audio.keitaro_v_yoichi7
    k "You're almost there, Yoichi! You can do it!"
    yi "{i}(Heh… I’ll show you what I can do, Keitaro!){/i}"

    play sound whistle
    scene cg white with dissolve
    voice audio.aiden_v_celebrate2
    a "And we have a winner! "

    voice audio.aiden_v_celebrate3b
    a "Congratulations to Yoichi Yukimura of Team Keitaro for winning the first round!"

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

    show yoichi_pe at center
    show yoichi playful1 at center
    voice audio.yoichi_v_boastful4b3
    yi "Hehe!"

    show yoichi_pe at left2
    show yoichi playful1 at left2
    with move

    show keitaro_pe at right2
    show keitaro excited1 at right2
    with moveinright

    voice audio.keitaro_v_yoichi7
    k "Yoichi, you did it!"

    show yoichi confident1 at left2
    voice audio.yoichi_v_boastful1
    yi "Hah! It was all a piece of cake! "

    show yoichi_pe at p5_4
    show yoichi confident1 at p5_4
    show keitaro_pe at p5_5
    show keitaro excited1 at p5_5
    with move

    show hunter_pe at p5_1
    show hunter excited1 at p5_1
    show natsumi_pe at p5_2
    show natsumi excited1 at p5_2
    show hiro_pe at p5_3
    show hiro laugh1 at p5_3
    with moveinleft

    voice audio.hiro_v_boastful3a
    hi "Way to go, Wolfboy! Didn’t know you were part monkey too."

    show yoichi annoyed1 at p5_4
    voice audio.yoichi_v_rage3
    yi "Shut up, Torch-head. "

    show hunter smile1 at p5_1
    voice audio.hunter_v_amazed2
    hu "Y-You did really great, Yoichi!"

    hide yoichi_pe
    hide yoichi annoyed1
    show yoichi2_pe at p5_4
    show yoichi2 confident1 at p5_4
    voice audio.yoichi_v_confident1
    yi "Psh. It was way too easy~ That stupid Spaghetti-boy didn’t stand a chance! He was all talk!"

    show natsumi surprised1 at p5_2
    voice audio.natsumi_v_surprised1
    n "Eduard hasn’t even crossed the finish line yet! If we keep this up, we’ll win in no time!"

    hide yoichi2_pe
    hide yoichi2 confident1
    show yoichi_pe at p5_4
    show yoichi talking1 at p5_4
    voice audio.yoichi_v_conjunction1e
    yi "Well, you guys better keep the pace up, got that?! Let’s go for a 5-0 shutout and show them how awesome we really are!"

    show hunter worry1 at p5_1
    voice audio.hunter_v_thinking2
    hu "I hope it’s possible. The rest of the competition looks tough! "

    show hiro talking1 at p5_3
    voice audio.hiro_v_conjunction2c
    hi "Well, Yoichi got lucky, going up against the weakest member of their team! Eduard falling off like that was pretty much a free win for him~"

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_hey2
    yi "Hey! I would’ve won no matter who I was paired up against!"

    show natsumi talking2 at p5_2
    voice audio.natsumi_v_thinking1
    n "Looking at Lee, Taiga, Seto and Felix, I’m not sure they’ll let the next match go so easily. They look pretty pumped up after that first loss…."

    show keitaro talking1 at p5_5
    voice audio.keitaro_v_rush3c
    k "Don’t say that, guys! Let’s just do our best and follow Yoichi’s lead on this one!"
    k "We already won the first round! Who says we can’t do it again? "

    show yoichi confident2 at p5_4
    voice audio.yoichi_v_agree9a1
    yi "Hell yeah! You dorks better listen to Keitaro here! "
    yi "Even though I know that the rest of you are wimps… I still think you guys can pull it off~"

    show yoichi grin1 at p5_4

    yi "After all, we can’t let our leader down, right?"

    show hunter_pe at p6_1
    show hunter surprised1 at p6_1
    show natsumi_pe at p6_2
    show natsumi surprised1 at p6_2
    show hiro_pe at p6_3
    show hiro surprised1 at p6_3
    show yoichi_pe at p6_5
    show yoichi annoyed1 at p6_5
    show keitaro_pe at p6_6
    show keitaro surprised1 at p6_6
    with move

    show yoshinori_camp at p6_4
    show yoshinori laugh1 at p6_4
    with dissolve

    voice audio.yoshinori_v_celebrate1
    yo "Great job on that race, Yoichi!"

    hide yoichi_pe
    hide yoichi annoyed1
    show yoichi2_pe at p6_5
    show yoichi2 annoyed1 at p6_5
    voice audio.yoichi_v_confused1
    yi "Who invited lame-o here?"

    show yoshinori smile1 at p6_4

    yo "*pats Yoichi’s head*"

    show yoichi2 angry1 at p6_5
    voice audio.yoichi_v_hey2
    yi "H-Hey! Don’t touch me!"

    show yoshinori talking1 at p6_4
    voice audio.yoshinori_v_amazed3
    yo "I’m actually surprised you even participated in this event."
    yo "Could it be because you had your friends this time to cheer you on?"

    show yoichi2 pout1 at p6_5
    voice audio.yoichi_v_apology5
    yi "Hmph! I would’ve won even if no one was watching me!"

    show yoshinori laugh1 at p6_4
    voice audio.yoshinori_v_laugh2
    yo "Haha! Alright, if you say so~"

    show yoichi2 angry3 at p6_5
    voice audio.yoichi_v_rage2
    yi "Shut up! Did you seriously just come here to annoy me?!"

    show hunter_pe at p7_1a
    show hunter surprised1 at p7_1a
    show natsumi_pe at p7_2a
    show natsumi surprised1 at p7_2a
    show hiro_pe at p7_3a
    show hiro surprised1 at p7_3a
    show yoshinori_camp at p7_4a
    show yoshinori laugh1 at p7_4a
    show yoichi2_pe at p7_5a
    show yoichi2 annoyed1 at p7_5a
    show keitaro_pe at p7_6a
    show keitaro surprised1 at p7_6a
    with move

    show aiden_camp at p7_7a
    show aiden talking1 at p7_7a
    with dissolve

    voice audio.aiden_v_rush2
    a "Participants of the next race, please take your positions! It’s time for the second ro-"

    show aiden surprised1 at p7_7a
    voice audio.aiden_v_surprised2b
    a "Oh, Yoshi! Do you need more time?"

    show yoshinori talking1 at p7_4a
    voice audio.yoshinori_v_surprised4a
    yo "Oh, no, no. I just came here to congratulate Yoichi for being such a good sport."

    show keitaro smile1 at p7_6a
    voice audio.keitaro_v_laugh4
    k "Scoutmaster Yoshi really keeps an eye out for you, huh Yoichi?"

    show yoichi2 angry3 at p7_5a
    voice audio.yoichi_v_whatever2
    yi "Whatever! Buttcheeks said to get ready for the second race, so get moving! "

    show keitaro laugh1 at p7_6a
    voice audio.keitaro_v_laugh1
    k "Hahaha! Right, right!"

    scene cg black with fade
    k "{i}With Yoichi having won the first race, Hunter was next in line…{/i}"


    $ persistent.sx_unlocked.append("Sportsfest")

    scene bg_hunterfx with fade
    show fx5_sportsfest_hunter at fx_pos with dissolve
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}Seeing Yoichi’s confidence win him the monkey bar race, Hunter actually gained a lot of courage of his own!{/i}"
    k "{i}Hunter didn't get scared at all! He was a completely different person when it was his turn to compete against Felix.{/i}"
    k "{i}With Hunter inspired and determined to win, he snatched the team its second victory!{/i}"
    k "{i}Everyone gave him a pat in the back for proving himself! I knew Hunter had it in him! {/i}"
    k "{i}He really made our team proud!{/i}"

    scene cg black with fade
    k "{i}With us taking a two-point lead, Hiro’s race was up next… {/i}"

    scene bg_hirofx with fade
    show fx5_sportsfest_hiro at fx_pos with dissolve

    k "{i}Hiro didn’t want to lose against Yoichi. So, he was determined to go all out in the hurdle race!{/i}"
    k "{i}But with our team ahead, it looked like Hiro got a bit overconfident in himself. {/i}"
    k "{i}Knowing it was 'just' Lee, Hiro underestimated his competition and started showing off to the crowd seconds away from the finish line.{/i}"
    k "{i}Little did Hiro know, Lee was just behind him and ran right past him at the very last moment! And our team lost its very first point.{/i}"
    k "{i}But in the end, we still thanked Hiro for doing such a good job.{/i}"

    scene cg black with fade
    k "{i}With one point lost, Natsumi was nervous over keeping our lead for his race… {/i}"

    scene bg_natsumifx with fade
    show fx5_sportsfest_natsumi at fx_pos with dissolve

    k "{i}Everyone was counting on him to earn our next point in his race… but the challenge was too much. {/i}"
    k "{i}The pressure to win the round got the best of him, and he was defeated by Seto, who, surprisingly, was an incredible swimmer too!{/i}"
    k "{i}Natsumi was really disappointed in himself for losing at something he excelled in…{/i}"
    k "{i}But, just like that, his frown turned upside down when everyone hugged him, and reminded him that he did his best just like everyone else.{/i}"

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

    show keitaro2_pe at center
    show keitaro2 sigh1 at center
    k "..."

    show keitaro2_pe at left2
    show keitaro2 sigh1 at left2
    with move

    play music summer_beetle loop
    show yoichi2_pe at right2
    show yoichi2 annoyed1 at right2
    with dissolve

    voice audio.yoichi_v_hey1
    yi "Hey."

    hide keitaro2_pe
    hide keitaro2 sigh1
    show keitaro_pe at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_yoichi9
    k "O-Oh…! Yoichi!"

    show yoichi2 talking1 at right2
    voice audio.yoichi_v_thinking2
    yi "You’re nervous, aren’t you?"

    show keitaro worry1 at left2
    voice audio.keitaro_v_unsure5a
    k "K-Kind of… I just don’t want to-"

    show yoichi2_pe at center
    show yoichi2 talking1 at center
    with move

    show yoichi2_pe at right2
    show yoichi2 grin1 at right2
    with move

    play sound punch
    yi "*punches Keitaro’s shoulder*"

    show keitaro pain1 at left2
    voice audio.keitaro_v_pain3
    k "O-Oww!"

    hide yoichi2_pe
    hide yoichi2 grin1
    show yoichi_pe at right2
    show yoichi grin1 at right2
    voice audio.yoichi_v_compassion1c
    yi "Don’t give me that! Weren’t you the one who kept cheering for me earlier?"

    show keitaro compassion1 at left2
    k "{i}(I guess this is Yoichi’s way of calming me down… I knew all along how nice of a person he was and that he just had trouble expressing himself.){/i}"

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_confused1
    yi "What the hell are you staring at me like that for?"

    show keitaro shy1 at left2
    voice audio.keitaro_v_aah2
    k "Ah… I was just-"

    play sound whistle
    a "Players for the final match, get into position!"

    show yoichi talking2 at right2
    voice audio.yoichi_v_conjunction1a1
    yi "That’s your cue. Now get out there and win this thing!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide yoichi_pe
    hide yoichi talking2
    with dissolve

    show keitaro angry1 at left2

    k "Alright! I’m really pumped up now thanks to Yoichi!"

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
    voice audio.keitaro_v_yessir1b
    k "Yes, sir!"

    show taiga angry3 at right
    voice audio.taiga_v_annoyed4b
    t "Tch! I swear I’m not gonna lose to you!"

    play music greatest_memories_sportsfest loop
    show aiden grin1 at center
    voice audio.aiden_v_agree3c
    a "Great! Get into position!"

    show keitaro_pe at p5_1
    show keitaro sad1 at p5_1
    show taiga_pe at p5_5
    show taiga angry1 at p5_5
    with move

    k "{i}(Taiga… Ever since I came to Camp Buddy you’ve hated me… But I still haven’t given up on you…){/i}"

    voice audio.aiden_v_onyourmark1b
    a "On your marks!"
    k "{i}(I know I can convince you that Camp Buddy is a great place… Both you and Sir Goro will see!){/i}"

    voice audio.aiden_v_getset1c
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
    k "That’s why I’m not giving up no matter what!"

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

    scene cg climby1
    voice audio.yoichi_vsy1_line1
    yi "Hey! Keitaro! "

    voice audio.keitaro_vsy1_line1
    k "Y-Yoichi…?!"

    voice audio.yoichi_vsy1_line2
    yi "I’m only gonna say this once so you better listen up, you hear me?!"

    voice audio.yoichi_vsy1_line3
    yi "Give it all you’ve got and show me what you’re really made of!"

    k "{i}(Yoichi’s cheering for me!){/i}"

    show cg climby2 with Dissolve(0.25)
    k "{i}(For Yoichi to say something like that out loud… It just shows how much he believes in me…!){/i}"

    k "{i}(I knew that under that delinquent act of his was a nice person all along!){/i}"

    k "{i}(That’s why I won’t ever stop believing in you either, Yoichi!){/i}"

    show cg climby3 with Dissolve(0.25)
    k "{i}(I’ll make sure I take home this victory for you!){/i}"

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

    show keitaro_pe at right2
    show keitaro_sweat1 at right2
    show keitaro panic1 at right2
    with move

    show yoichi_pe at left2
    show yoichi talking2 at left2
    with moveinleft

    voice audio.yoichi_v_celebrate3
    yi "Hah! You’re tougher than I thought. I’ll give you that!"

    hide keitaro_pe
    hide keitaro_sweat1
    hide keitaro panic1
    show keitaro2_pe at right2
    show keitaro2 talking1 at right2
    voice audio.keitaro_v_well2
    k "W-Well… When you cheered for me, it gave me the extra push I needed to reach the goal."

    show yoichi talking3 at left2
    voice audio.yoichi_v_unimpressed1
    yi "Don’t get the wrong idea! I only did that 'cause you looked like a total wimp out there."

    show yoichi talking1 at left2
    voice audio.yoichi_v_apology5
    yi "Besides, you really think I'd let you lose this whole competition for us after my awesome win earlier?"

    show keitaro2 smile1 at right2
    k "{i}(There he goes again, trying to cover up his sincerity for others…){/i}"
    k "{i}(It may get a bit confusing sometimes, but I think this side of Yoichi is kinda… cute.){/i}"

    voice audio.natsumi_v_keitaro1
    n "Keitaro!"

    show yoichi_pe at p5_2
    show yoichi grin1 at p5_2
    show keitaro2_pe at p5_3
    show keitaro2 smile1 at p5_3
    with move

    show hiro_pe at p5_1
    show hiro normal1 at p5_1
    with moveinleft

    show natsumi_pe_wet at p5_4
    show natsumi amazed1 at p5_4
    show hunter_pe at p5_5
    show hunter smile1 at p5_5
    with moveinright

    voice audio.natsumi_v_impressed2
    n "You were amazing out there!"

    show hiro talking2 at p5_1
    voice audio.hiro_v_agree4c
    hi "Yeah! We totally kicked their butts!"

    show hunter compassion2 at p5_5
    voice audio.hunter_v_celebrate2
    hu "I can’t believe we really did it!"

    show yoichi playful3 at p5_2
    voice audio.yoichi_v_hah2
    yi "Hah! If it weren’t for me, I know you lame-os would’ve lost!"

    hide hiro_pe
    hide hiro talking2
    show hiro2_pe at p5_1
    show hiro2 grin2 at p5_1
    voice audio.hiro_v_thinking2a
    hi "I’m sorry again for losing my part of the race, you guys. I didn’t mean to."

    show hunter shy1 at p5_5
    voice audio.hunter_v_laugh4
    hu "We understand, Hiro. What’s important is everything turned out alright in the end. "

    show natsumi laugh3 at p5_4
    voice audio.natsumi_v_agree3a
    n "Just having the opportunity to show the scoutmasters our very best out there today already feels like a win on its own!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.taiga_v_angry1b
    t "This is all your fault!!!"

    play music foolish_trio loop
    hide keitaro2_pe
    hide keitaro2 smile1
    hide hiro2_pe
    hide hiro2 sad1
    hide hunter_pe
    hide hunter compassion1
    hide yoichi_pe
    hide yoichi playful3
    hide natsumi_pe_wet
    hide natsumi talking1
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
    l "Taiga, I hope you can forgive Eduard for any of his shortcomings… I am certain he just miscalculated his opponent’s physical aptitude…"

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
    voice audio.natsumi_v_compassion4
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
    hi "It would've been so much more satisfying if we had made fun of them instead."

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
    k "In any case, I’m so glad to hear this from you, guys. It’s great that we all want to try and start over."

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

    show yoichi2 talking1 at p5_2
    voice audio.yoichi_v_disagree2
    yi "What if I say no?"

    hide natsumi2_pe_wet
    hide natsumi2 talking4
    show natsumi_pe_wet at p5_1
    show natsumi grin1 at p5_1
    voice audio.natsumi_v_comeon1
    n "Come on, Yoichi! You know you’re the only one strong enough to carry all those buckets!"

    show yoichi2 angry3 at p5_2
    voice audio.yoichi_v_annoyed2
    yi "You think I’d fall for that? No way am I doing your chores for you! Go get them yourselves!"

    show hiro talking1 at p5_4

    hi "Give it up, Natsumi. We should know by now that Wolfboy here never does any chores!"

    show hiro talking2 at p5_4

    hi "I’ll come help you guys out instead."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_gratitude1
    n "A-Ahh… Thank you, Hiro."

    show hunter2 talking1 at p5_3
    voice audio.hunter_v_doubt4
    hu "You should get changed as well, Natsumi. You’re still soaked from your race."

    show natsumi compassion5 at p5_1
    voice audio.natsumi_v_rush3
    n "Oh, that’s right! Haha! Let’s go then!"

    hide natsumi_pe_wet
    hide natsumi compassion5
    hide hunter2_pe
    hide hunter2 talking1
    hide hiro_pe
    hide hiro talking1
    with dissolve

    show yoichi2_pe at left2
    show yoichi2 talking1 at left2
    show keitaro_pe at right2
    show keitaro grin1 at right2
    with move

    voice audio.yoichi_v_confused1
    yi "What about you? Aren’t you going with them?"

    show keitaro talking2 at right2
    voice audio.keitaro_v_well1
    k "O-Oh… Well… they didn’t ask for my help. I guess I can just give them a hand when they come back."

    show yoichi2 talking4 at left2
    voice audio.yoichi_v_doubt2
    yi "You don’t have to do all these stupid chores if you don’t want to, you know!"

    show yoichi2 talking1 at left2
    yi "You already did enough today by winning us the competition. You probably changed those stupid scoutmasters’ minds too!"

    show yoichi2 angry3 at left2

    yi "So… yeah! I’m outta here before I get roped into something lame!"

    show yoichi2_pe at left
    show yoichi2 angry3 at left
    with move

    show keitaro talking1 at right2
    voice audio.keitaro_v_wait1
    k "W-Where are you going, Yoichi?"

    hide yoichi2_pe
    hide yoichi2 angry3
    show yoichi_pe at left
    show yoichi talking2 at left
    voice audio.yoichi_v_thinking2
    yi "I’m going to the woods! I’ve got important stuff to do! "

    $ shuffle_menu()
    $ working = False
    menu:
        yi "I’m going to the woods! I’ve got important stuff to do! {fast}"
        "I don't want to do chores either.":
            $ working = True
            $ score_yoichi += 2
            show keitaro talking2 at right2
            voice audio.keitaro_v_but2
            k "But I don’t want to do chores either… Can’t I come with you instead?"

            show yoichi laugh3 at left
            voice audio.yoichi_v_happy1
            yi "Haha! Now you’re speaking my language!"

            show yoichi talking2 at left
            voice audio.yoichi_v_apology5
            yi "You’re not so bad, you know."

            show yoichi talking4 at left
            yi "But it might not be a good idea for you to come with me, Keitaro."

            show yoichi talking1 at left
            voice audio.yoichi_v_doubt4c
            yi "You don’t know how dangerous it can get in there. Trust me."
        "Can I come with you?":
            $ working = True
            $ score_yoichi += 1
            show keitaro awkward2 at right2

            k "C-Can I come with you?"

            show yoichi excited1 at left
            voice audio.yoichi_v_hah2
            yi "Hah! I didn’t expect you to say that!"

            show yoichi confident2 at left

            yi "But no can do, Keitaro!"

            show yoichi confident3 at left
            voice audio.yoichi_v_hah1
            yi "You don’t really wanna go where I’m going anyway, trust me."
        "We'll get scolded by the scoutmasters.":
            $ working = True
            show keitaro worry1 at right2
            voice audio.keitaro_v_yoichi5
            k "I’m not sure about that, Yoichi…"
            k "The scoutmasters ordered us to clean up…"

            hide keitaro_pe
            hide keitaro worry1
            show keitaro2_pe at right2
            show keitaro2 worry1 at right2

            k "They might scold you if they find out that you-"

            show yoichi angry2 at left
            voice audio.yoichi_v_boastful2
            yi "That’s nothing new! They scold me for anything I do, anyways!"

            show yoichi annoyed4 at left
            hide keitaro2_pe
            hide keitaro2 worry1
            show keitaro_pe at right2
            show keitaro surprised1 at right2
            voice audio.yoichi_v_annoyed5b1
            yi "Ugh… And you’re starting to sound like Mr. Perfect too."

            show yoichi angry3 at left
            voice audio.yoichi_v_goodbye1
            yi "I guess I’ll just catch you later."

            show yoichi talking1 at left
            voice audio.yoichi_v_apology5
            yi "Oh, and don’t follow me, got that?"
        "We have to help clean.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro thinking2 at right2
            voice audio.keitaro_v_well2
            k "W-Well… The scoutmasters ordered us to clean up the place…"

            show keitaro worry1 at right2

            k "We might get in trouble if they find out that you-"

            show yoichi annoyed1 at left
            voice audio.yoichi_v_unsure1
            yi "Seriously? I thought you were cooler than that!"
            yi "If you wanna be like Mr. Perfect, I can’t stop you though."

            show yoichi angry3 at left
            voice audio.yoichi_v_goodbye1
            yi "Catch you later."

            show yoichi talking1 at left
            voice audio.yoichi_v_apology5
            yi "Oh, and don’t follow me, got that?"

    show yoichi_pe at left
    show yoichi annoyed1 at left
    show keitaro_pe at center
    show keitaro surprised1 at center
    with move

    show yoshinori_camp at right
    show yoshinori talking2 at right
    with dissolve

    voice audio.yoshinori_v_yoichi3
    yo "Off to the woods again, Yoichi?"

    hide yoichi_pe
    hide yoichi annoyed1
    show yoichi2_pe at left
    show yoichi2 angry1 at left
    voice audio.yoichi_v_annoyed1
    yi "That’s none of your business!"

    show keitaro panic2 at center
    voice audio.keitaro_v_aah2
    k "A-Ah…! Scoutmaster Yoshi! We were just-"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at right
    show yoshinori2 talking3 at right
    voice audio.yoshinori_v_keitaro3
    yo "No need to explain, Keitaro! I know exactly what’s going on!"

    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at right
    show yoshinori talking1 at right
    yo "You may go, Yoichi! Just don’t wander off too far, alright?"

    show yoichi2 angry3 at left
    voice audio.yoichi_v_whatever2
    yi "Whatever, Sheriff Brokeback!"

    hide yoichi2_pe
    hide yoichi2 angry3
    with dissolve

    show keitaro_pe at left2
    show keitaro panic2 at left2
    show yoshinori_camp at right2
    show yoshinori talking1 at right2
    with move

    hide keitaro_pe
    hide keitaro panic2
    show keitaro2_pe at left2
    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_surprised6
    k "S-Sheriff… Brokeback…?"

    show yoshinori talking3 at right2
    voice audio.yoshinori_v_laugh2
    yo "It’s quite the catchy nickname, isn’t it? I don’t really know what it means, but I like it! "

    hide keitaro2_pe
    hide keitaro2 awkward2
    show keitaro_pe at left2
    show keitaro sigh1 at left2
    voice audio.keitaro_v_isee1
    k "I see…"

    show yoshinori confused3 at right2
    voice audio.yoshinori_v_thinking1
    yo "Does it have any particular meaning, Keitaro?"

    show keitaro panic1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ahh… I-It’s really not important, Scoutmaster Yoshi!"
    k "{i}(I wonder why Scoutmaster Yoshi is so lenient with Yoichi? Letting him call him names and skip chores like that…){/i}"

    hide keitaro_pe
    hide keitaro panic1
    show keitaro2_pe at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_yoshinori3
    k "Scoutmaster Yoshi…? Do you know why Yoichi would want to go into the woods?"

    show yoshinori confident1 at right2
    voice audio.yoshinori_v_surprised4a
    yo "Ah! Worried about your friend, are you?"

    show yoshinori talking1 at right2

    yo "I’m sure you know by now that Yoichi is quite hard to control! But really, he doesn’t mean any harm!"
    yo "He’s always liked having his alone time in the woods! He’ll be back in an hour or so. There’s no need for you to worry! "

    hide keitaro2_pe
    hide keitaro2 confused3
    show keitaro_pe at left2
    show keitaro talking3 at left2
    voice audio.keitaro_v_isee1
    k "I see…"

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_impressed3
    yo "Anyway, great job with today’s activity, Keitaro! Your plan has worked wonders for us!"

    show yoshinori grin1 at right2

    yo "I really owe you one for this."

    show keitaro talking1 at left2
    voice audio.keitaro_v_response2
    k "O-Of course, Scoutmaster Yoshi! I’m glad I was able to help you out!"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_conjunction3a
    yo "Oh, and you have my permission to skip today’s cleanup duty if you want. You can consider it a little thank you for everything you’ve done today!"

    show yoshinori laugh2 at right2
    voice audio.yoshinori_v_laugh1
    yo "But don’t tell the other scouts, alright? Haha!"

    show keitaro shy2 at left2
    voice audio.keitaro_v_gratitude1
    k "A-Ah… Scoutmaster Yoshi… Thank you—"

    show keitaro_pe at left
    show keitaro surprised1 at left
    show yoshinori_camp at center
    show yoshinori surprised1 at center
    with move

    show yuri_camp_cap at right
    show yuri talking4 at right
    with dissolve

    voice audio.yuri_v_yoshinori8
    yu "Yoshi! I thought I told you to leave the supervision to me and Aiden!"

    voice audio.yoshinori_v_panic2a
    yo "A-Ah!"

    show yoshinori_camp at p5_4
    show yoshinori surprised1 at p5_4
    show yuri_camp_cap at p5_5
    show yuri angry1 at p5_5
    with move

    voice audio.yuri_v_angry1
    yu "What kind of scoutmaster can’t follow even the simplest order?!"

    show yoshinori pain2 at p5_4
    voice audio.yoshinori_v_panic2d
    yo "Ow! Ow! Ow! Yuri! That’s my good ear!"

    hide yoshinori_camp
    hide yoshinori pain2
    hide yuri_camp_cap
    hide yuri talking4
    with dissolve

    show keitaro_pe at center
    show keitaro thinking2 at center
    with move

    voice audio.keitaro_v_thinking5a
    k "Hmm… Now what should I do…?"

    show keitaro talking3 at center
    voice audio.keitaro_v_oh4
    k "Scoutmaster Yoshi didn’t really say why Yoichi would want to go to the woods…"

    show keitaro talking1 at center
    voice audio.keitaro_v_unsure3
    k "Maybe I should go follow him…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_forestsunset with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop

    if nature_yoichi == True:
        show keitaro2_pe at center
        show keitaro2 confused1 at center
        voice audio.keitaro_v_thinking1
        k "Hmm… Let’s see… Maybe Yoichi went this way…."

        voice audio.yuki_v_bark2
        y "*bark* *bark*"

        hide keitaro2_pe
        hide keitaro2 confused1
        show keitaro_pe at center
        show keitaro surprised1 at center
        voice audio.keitaro_v_surprised6
        k "T-That sound…"

        show keitaro_pe at left2
        show keitaro surprised1 at left2
        with move

        show yuki_normal at right2
        show yuki normal at right2
        with dissolve

        voice audio.keitaro_v_yuki5
        k "Y-Yuki!"

        voice audio.keitaro_v_thinking5b
        k "W-What are you doing out here? And why are you off your leash?"

        show yuki whimper at right2
        voice audio.yuki_v_whimper1
        y "*whimper*"

        show keitaro compassion3 at left2
        voice audio.keitaro_v_aww2
        k "Aww~ You’re so cute!!"

        show keitaro grin2 at left2
        voice audio.keitaro_v_laugh4
        k "You deserve a belly rub!"

        show yuki happy at right2
        voice audio.yuki_v_bark1
        y "*happy bark*"

        show keitaro talking1 at left2
        voice audio.keitaro_v_thinking1
        k "I guess you were just surprised by me the first time I saw you, huh?"

        show keitaro grin1 at left2
        voice audio.keitaro_v_laugh4
        k "You’re actually really nice! Just like someone else I know!"

        show keitaro thinking2 at left2
        voice audio.keitaro_v_thinking2
        k "Hmm… You must be hungry…"

        show keitaro worry1 at left2
        voice audio.keitaro_v_but2
        k "B-But I don’t have any food, Yuki…"

        voice audio.yoichi_v_conjunction1a1
        yi "Well, this is the first time I’ve seen Yuki be this friendly with someone."

        show keitaro_pe at left
        show keitaro surprised2 at left
        show yuki_normal at center
        show yuki normal at center
        with move

        show yoichi2_pe at right
        show yoichi2 annoyed1 at right
        with dissolve

        voice audio.keitaro_v_yoichi1
        k "Y-Yoichi!"

        show yoichi2 talking3 at right
        voice audio.yoichi_v_ignored1
        yi "What are you doing here? Didn’t I tell you not to follow me?"

        show keitaro panic2 at left
        voice audio.keitaro_v_well2
        k "W-Well… I was just curious to find out where you went, Yoichi…"

        show yoichi2 talking1 at right
        voice audio.yoichi_v_insult1
        yi "Curiosity killed the cat, you know. Good thing Yuki here isn’t mean to you."

        show yoichi2 talking2 at right
        yi "She likes to hunt, so I always set her loose before feeding her. "

        show keitaro talking2 at left
        voice audio.keitaro_v_oh4
        k "O-Oh… So that’s why she was off her leash…"

        hide yoichi2_pe
        hide yoichi2 talking2
        show yoichi_pe at right
        show yoichi talking1 at right
        voice audio.yoichi_v_yuki1a
        yi "Yuki, I scattered your food around the woods! "

        show yoichi talking3 at right

        yi "You can hunt for it now! Go!"

        show yuki happy at center
        voice audio.yuki_v_bark1
        y "*bark*"

        hide yuki_normal
        hide yuki happy
        with dissolve

        show keitaro_pe at left2
        show keitaro awkward1 at left2
        show yoichi_pe at right2
        show yoichi talking3 at right2
        with move

        hide yoichi_pe
        hide yoichi talking3
        show yoichi2_pe at right2
        show yoichi2 sigh1 at right2
        voice audio.yoichi_v_sigh2
        yi "I guess you really are as hard-headed as I am. "

        show yoichi2 worry2 at right2
        voice audio.yoichi_v_thinking2
        yi "If you keep sticking around me, people will think you’re a delinquent too, you know."

        show keitaro worry1 at left2
        voice audio.keitaro_v_denial4
        k "I don’t think you’re a delinquent, Yoichi…"

        hide yoichi2_pe
        hide yoichi2 worry2
        show yoichi_pe at right2
        show yoichi angry3 at right2
        voice audio.yoichi_v_rush4c
        yi "Oh come on. Everybody thinks I’m good for nothing but trouble here at camp."

        show yoichi angry2 at right2
        voice audio.yoichi_v_conjunction1a1
        yi "Well, not like I care anyway! Hmph! "

        show keitaro worry2 at left2
        voice audio.keitaro_v_but1
        k "But I’m telling the truth, Yoichi!"
    if nature_yoichi == False:
        show keitaro2_pe at center
        show keitaro2 confused1 at center
        voice audio.keitaro_v_thinking1
        k "Hmm... Now which way did Yoichi go?"

        show keitaro2 awkward1 at center
        k "I should be more careful. I don’t want to get lost like last time."

        play sound grassrustle
        mys "*rustle* *rustle*"

        hide keitaro2_pe
        hide keitaro2 awkward1
        show keitaro_pe at center
        show keitaro awkward2 at center
        voice audio.keitaro_v_surprised6
        k "Huh? Something is moving on that bush over there…"

        $ renpy.music.stop(channel='music', fadeout = 2.0)
        voice audio.keitaro_v_yoichi6
        k "Yoichi? Is that you?"

        show cg_fade
        show fx_yoichi2 at fx_pos
        with dissolve

        play music winter_wolf
        voice audio.yuki_v_growl1
        mys "Grrrrr!!"

        voice audio.keitaro_vs12c_line1
        k "W-Wah!!"

        voice audio.yuki_v_bark2
        mys "*bark* *bark*"

        voice audio.keitaro_vs12c_line2
        k "S-Stay calm, Keitaro. If you don’t move, it won’t bite you."

        voice audio.yuki_v_growl1
        mys "Grrr…"

        voice audio.keitaro_vs12c_line3
        k "G-Good dog, nice dog…"

        voice audio.keitaro_vs12c_line4
        k "D-Don’t hurt me, please."

        voice audio.keitaro_vs12c_line5
        k "I swear I'm not delicious!"

        $ renpy.music.stop(channel='music', fadeout = 2.0)
        play sound dogwhistle

        hide cg_fade
        hide fx_yoichi2
        with dissolve

        show keitaro_pe at left
        show keitaro surprised1 at left
        with move

        show yuki_normal at center
        show yuki normal at center
        show yoichi_pe at right
        show yoichi grin1 at right
        with dissolve

        voice audio.yoichi_v_yuki2c
        yi "Who’s a good girl? Who’s a good girl? You are! Yes, you are!"

        voice audio.keitaro_v_yoichi4
        k "Y-Yoichi…?!"

        show yoichi angry3 at right
        voice audio.yoichi_v_thinking2
        yi "What are you doing here?"

        hide keitaro_pe
        hide keitaro surprised1
        show keitaro2_pe at left
        show keitaro2 talking2 at left
        voice audio.keitaro_v_thinking2
        k "I-I was just curious to find out why you went to the woods…"

        show yoichi angry1 at right
        voice audio.yoichi_v_grr3
        yi "Didn’t I tell you not to follow me?!"

        show yoichi angry3 at right
        voice audio.yoichi_v_annoyed2
        yi "It’s a good thing she didn’t bite you, or else those stupid scoutmasters might have done something to her again…"

        hide yoichi_pe
        hide yoichi angry3
        show yoichi2_pe at right
        show yoichi2 talking1 at right

        yi "She likes to hunt so I always set her loose before feeding her. "

        hide keitaro2_pe
        hide keitaro2 talking2
        show keitaro_pe at left
        show keitaro surprised1 at left
        voice audio.keitaro_v_question2
        k "W-Wait a minute… That’s your dog?!"

        show yoichi2 talking2 at right
        voice audio.yoichi_v_yeah2
        yi "Yeah, her name is Yuki. Pretty, isn’t she?"

        show keitaro confused3 at left

        k "Hold on… If she’s your dog… Why isn’t she in the camp with us?"

        show yoichi2 angry2 at right
        voice audio.yoichi_v_thinking2
        yi "That stupid Yoshinori won’t let me keep Yuki there anymore just because she bit someone last year. "

        hide yoichi2_pe
        hide yoichi2 angry2
        show yoichi_pe at right
        show yoichi confident3 at right
        voice audio.yoichi_v_thinking2
        yi "I’m actually surprised she wasn’t as aggressive towards you."

        hide keitaro_pe
        hide keitaro confused3
        show keitaro2_pe at left
        show keitaro2 thinking1 at left
        voice audio.keitaro_v_thinking1
        k "Umm…"

        show yoichi talking1 at right
        voice audio.yoichi_v_yuki1a
        yi "Go, Yuki. Scram before someone sees you! I’ll get back to you as soon as I can, okay?"

        show yuki happy at center
        voice audio.yuki_v_bark1
        y "*bark*"

        hide yuki_normal
        hide yuki happy
        with dissolve

        show keitaro2_pe at left2
        show keitaro2 thinking1 at left2
        show yoichi_pe at right2
        show yoichi angry1 at right2
        with move

        voice audio.yoichi_v_keitaro13
        yi "And as for you, Keitaro!"
        yi "Don’t you dare tell anyone about Yuki or else I’m really gonna kick your butt!"

        hide keitaro2_pe
        hide keitaro2 thinking1
        show keitaro_pe at left2
        show keitaro talking1 at left2
        voice audio.keitaro_v_agree5e
        k "R-Right! I won’t tell a soul!"

        hide yoichi_pe
        hide yoichi angry1
        show yoichi2_pe at right2
        show yoichi2 talking2 at right2
        voice audio.yoichi_v_hah1
        yi "Heh! Good!"

        show keitaro talking2 at left2
        voice audio.keitaro_v_thinking5a
        k "I have to admit though…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_thinking3
    k "Knowing that you weren’t trying to avoid chores and just wanted to come feed Yuki was really sweet of you!"

    hide yoichi2_pe
    hide yoichi2 talking2
    show yoichi_pe at right2
    show yoichi talking4 at right2
    voice audio.yoichi_v_rage3
    yi "S-Shut up…. You’re making me barf."

    show keitaro talking1 at left2
    voice audio.keitaro_v_yoichi4
    k "Maybe you do have a soft spot after all, Yoichi…"

    show yoichi annoyed4 at right2
    voice audio.yoichi_v_hey1
    yi "H-Hey! Why the hell are you so mushy all of a sudden?! Are you trying to hit on me?!"

    hide keitaro_pe
    hide keitaro talking2
    show keitaro_pe_blush1 at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_question4
    k "W-What…? I’m just—"

    show yoichi playful1 at right2
    voice audio.yoichi_v_hah1
    yi "Heh, it’s obvious just by looking at your face, you know! You’re as red as a tomato!"
    yi "Don’t you think I’ve noticed how much you’ve been staring at my bod since the start of the sportsfest? "

    show yoichi confident3 at right2
    voice audio.yoichi_v_wanttodoit7
    yi "I know you want something from me. That’s why you followed me all the way here."

    show yoichi playful3 at right2
    voice audio.yoichi_v_hah2
    yi "Isn’t that right, Mr. Shower-Fapper?!"

    show keitaro surprised2 at left2
    voice audio.keitaro_v_yoichi8
    k "Y-Yoichi?! H-How did you-"

    hide yoichi_pe
    hide yoichi playful3
    show yoichi2_pe at right2
    show yoichi2 talking4 at right2
    voice audio.yoichi_v_rush4a
    yi "Oh come on. You really think I couldn’t smell the cum on you after you snuck out of the bathroom the other day?"

    show yoichi2 relief4 at right2

    yi "You’re really not good at keeping secrets like that, you know."

    show keitaro panic2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ahh…"

    show yoichi2 playful1 at right2
    voice audio.yoichi_v_thinking2
    yi "Plus, you were really taking your time back then… Do you even know how to fap?"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_surprised1b
    k "Y-Yoichi…!"

    hide yoichi2_pe
    hide yoichi2 playful1
    show yoichi_pe at right2
    show yoichi laugh3 at right2
    voice audio.yoichi_v_happy1
    yi "Hahaha! You should see how much you’re blushing right now! "

    show yoichi playful3 at right2
    voice audio.yoichi_v_howbout2
    yi "Since nobody’s around, why don’t I give you a little lesson~?"
    yi "Besides, don’t think I forgot that you still owe me a ‘treat’ for winning my race!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}Before I knew it, Yoichi had grabbed me by my arm and pulled down his pants to reveal his-{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop

    jump day8_yoichi_1

label day8_aftersx1y:

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_forestsunset with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show yoichi_pe at left2
    show yoichi playful1 at left2
    show keitaro_pe at right2
    show keitaro worry2 at right2
    voice audio.keitaro_v_yoichi4
    k "Y-Yoichi… we really made a mess…"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_unsure1
    k "M-Maybe we should go to the bathroom…"

    voice audio.yoichi_v_hehe6
    yi "Hehe, ready for another round, huh?"

    show keitaro panic2 at right2
    voice audio.keitaro_v_denial4
    k "N-No! That’s not what I meant!"

    hide keitaro_pe
    hide keitaro panic2
    show keitaro2_pe at right2
    show keitaro2 awkward2 at right2

    k "I mean to clean up all this… umm… cum… "

    hide yoichi_pe
    hide yoichi playful1
    show yoichi2_pe at left2
    show yoichi2 confident2 at left2
    voice audio.yoichi_v_annoyed2
    yi "Pfft! That’s so lame! I can always just wipe it off with my scarf!"

    show yoichi2_pe at left3
    show yoichi2 confident3 at left3
    show keitaro2_pe at right3
    show keitaro2 awkward2 at right3
    with move

    hide yoichi2_pe
    hide yoichi2 confident3
    show yoichi_pe_noscarf at left3
    show yoichi playful3 at left3
    with dissolve

    voice audio.yoichi_v_agree8c2
    yi "See? All clean~"

    show yoichi_pe_noscarf at left2
    show yoichi playful3 at left2
    show keitaro2_pe at right2
    show keitaro2 awkward2 at right2
    with move

    hide keitaro2_pe
    hide keitaro2 awkward2
    show keitaro_pe at right2
    show keitaro worry1 at right2
    voice audio.keitaro_v_yoichi5
    k "Yoichi… It’s still dripping from your scarf…"

    show keitaro talking2 at right2
    voice audio.keitaro_v_rush2
    k "Come on. Give me that. I can clean it for you."

    hide yoichi_pe_noscarf
    hide yoichi playful3
    show yoichi2_pe_noscarf at left2
    show yoichi2 shy4 at left2
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… Fine… "

    show yoichi2 talking4 at left2
    voice audio.yoichi_v_apology5
    yi "I don't get what everyone's deal is with cleaning up."

    show keitaro talking3 at right2
    voice audio.keitaro_v_well2
    k "W-Well…. it’s not bad to clean up just a little, Yoichi."

    show yoichi2 talking3 at left2
    voice audio.yoichi_v_whatever2
    yi "Whatever. "

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush2
    k "I’ll go back to the cabin to wash this and take a shower as well. Wanna come with me?"

    show yoichi2 confident3 at left2
    voice audio.yoichi_v_hah1
    yi "Me? Taking a shower? No freaking way."

    show keitaro grin1 at right2
    voice audio.keitaro_v_aah2
    k "Ah… I’ll go ahead then… "

    show keitaro_pe at right
    show keitaro surprised1 at right
    with move

    voice audio.keitaro_v_oh4
    k "Oh, and Yoichi. "

    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_what1
    yi "What?"

    show keitaro talking1 at right
    voice audio.keitaro_v_gratitude3d
    k "Thanks for the lesson... I’ll make sure to keep it all in mind."

    hide keitaro_pe
    hide keitaro talking1
    with dissolve

    show yoichi2_pe_noscarf at center
    show yoichi2 pout1 at center
    with move


    yi "..."

    hide yoichi2_pe_noscarf
    hide yoichi2 pout1
    show yoichi2_pe_noscarf_blush1 at center
    show yoichi2 worry2 at center
    voice audio.yoichi_v_apology5
    yi "That idiot… "

    hide yoichi2_pe_noscarf_blush1
    hide yoichi2 worry2
    show yoichi_pe_noscarf at center
    show yoichi sigh2 at center
    voice audio.yoichi_v_sigh3
    yi "*sigh* I guess it wouldn’t hurt to take a bath too."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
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

    show yoichi2_pe_noscarf at center
    show yoichi2 tired1 at center
    voice audio.yoichi_v_sigh2
    yi "*mumbles*"

    show yoichi2 angry3 at center
    voice audio.yoichi_v_apology5
    yi "That stupid… Keitaro…"

    show yoichi2_pe_noscarf at right
    show yoichi2 angry3 at right
    with move

    show lee_pe at left
    show lee normal1 at left
    show eduard_pe at center
    show eduard confident1 at center
    with dissolve

    voice audio.eduard_v_yoichi2
    e "Oh, hey~ Cleaning duty isn’t over yet! "

    show lee talking2 at left
    voice audio.lee_v_agree1c
    l "I-Indeed…! There is no valid reason for you to be returning to your cabin just yet!"

    show eduard annoyed1 at center
    voice audio.eduard_v_annoyed5a
    e "Ugh, hello!? We’re talking to you!"

    hide yoichi2_pe_noscarf
    hide yoichi2 angry3
    show yoichi_pe_noscarf at right
    show yoichi angry1 at right
    voice audio.yoichi_v_rage1
    yi "Out of my way."

    show yoichi_pe_noscarf at left
    show yoichi angry1 at left
    show lee_pe at right
    show lee surprised1 at right
    show eduard_pe at center
    show eduard surprised3 at center
    with move

    voice audio.eduard_v_pain2
    e "Eeek!"

    hide yoichi_pe_noscarf
    hide yoichi angry1
    with moveoutleft

    show lee_pe at left2
    show lee worry2 at left2
    show eduard_pe at right2
    show eduard surprised3 at right2
    with move

    voice audio.lee_v_worry2c
    l "Oh no, Ed…! If our purpose is discovered, the results will be disastrous!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu

    show yoichi_pe_noscarf at left2
    show yoichi angry1 at left2
    show taiga2_pe at right2
    show taiga2 awkward2 at right2
    t "...!"

    voice audio.yoichi_v_hey2
    yi "Hey?! What the hell are you doing here?!"

    show taiga2 angry3 at right2
    voice audio.taiga_v_rage1
    t "Ah, shit!"

    show taiga2 talking1 at right2
    voice audio.taiga_v_i1
    t "Oh, I thought this was our room..!"

    show taiga2 laugh3 at right2
    voice audio.taiga_v_goodbye2a
    t "See ya later, bye!"

    show taiga2_pe at p5_4
    show taiga2 laugh3 at p5_4
    with move

    show yoichi_pe_noscarf at p5_5
    show yoichi angry6 at p5_5
    with move

    voice audio.yoichi_v_insult7a1
    yi "You’re not going to get away that easy!"

    show yoichi angry1 at p5_5
    yi "Tell me why the hell you’re in my territory!"

    hide taiga2_pe
    hide taiga2 laugh3
    show taiga_pe at p5_4
    show taiga angry2 at p5_4
    voice audio.taiga_v_worry1a
    t "I told you! I just thought that this was our cabin!"

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_unimpressed1
    yi "You think I’m stupid enough to buy that, punk?!"

    show taiga angry3 at p5_4
    voice audio.taiga_v_angry2c
    t "Grr! L-Let go of me, you wild animal!"

    show taiga_pe at p5_3
    show taiga angry3 at p5_3
    show yoichi angry3 at p5_5
    voice audio.yoichi_v_annoyed2
    play sound fallingbody
    yi "Pathetic. Get out of my sight." with vpunch

    show taiga angry6 at p5_3
    voice audio.taiga_v_angry3a
    t "G-Grr…"

    play sound doorclose
    hide taiga_pe
    hide taiga angry6
    with dissolve

    show yoichi_pe_noscarf at center
    show yoichi angry2 at center
    with move

    voice audio.yoichi_v_apology5
    yi "Hmph. I’m not gonna let that twerp ruin this day, especially after everything Keitaro has worked for."

    show yoichi talking1 at center
    voice audio.yoichi_v_thinking3
    yi "Speaking of which…"
    hide yoichi_pe
    hide yoichi talking1

    show yoichi_pe_noscarf at right
    show yoichi angry6 at right
    with move
    voice audio.yoichi_v_hey1
    yi "Hey, Keitaro! Are you still in the bathroom?!"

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
    voice audio.eduard_v_taiga4
    e "We’re sorry, Taiga! We tried to stop that brute from going into the cabin!"

    show taiga angry3 at center
    voice audio.taiga_v_angry3b
    t "That animal tried to hurt me the second he saw me! Grr… I even had to make a stupid excuse to get myself off the hook!"

    show taiga angry6 at center
    voice audio.taiga_v_insult1a
    t "You dunderheads had one job!"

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

    show natsumi_sleep at p4_1
    show natsumi talking1 at p4_1
    show hiro_sleep at p4_2
    show hiro normal1 at p4_2
    show hunter_sleep at p4_3
    show hunter normal1 at p4_3

    show keitaro_sleep at p4_4
    show keitaro normal1 at p4_4
    with dissolve

    voice audio.natsumi_v_surprised1
    n "Oh, Keitaro! There you are."

    show hiro angry1 at p4_2
    voice audio.hiro_v_question1
    hi "Where have you been?! You ditched us right when we started cleaning!"

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p4_3
    show hunter2 talking1 at p4_3
    voice audio.hunter_v_conjunction2c
    hu "Hiro went looking all over for you, but you were nowhere to be found…"

    show hiro talking1 at p4_2
    voice audio.hiro_v_agree4c
    hi "Yeah, I thought you were just waiting for us to get the cleaning materials!"

    hide keitaro_sleep
    hide keitaro normal1
    show keitaro2_sleep at p4_4
    show keitaro2 awkward2 at p4_4
    voice audio.keitaro_v_well1
    k "O-Oh… Well…"

    show natsumi_sleep at p5_1
    show natsumi surprised1 at p5_1
    show hiro_sleep at p5_2
    show hiro annoyed1 at p5_2
    show hunter2_sleep at p5_3
    show hunter2 surprised1 at p5_3
    show keitaro2_sleep at p5_4
    show keitaro2 awkward2 at p5_4
    with move

    show yoichi_sleep at p5_5
    show yoichi annoyed1 at p5_5
    with dissolve

    voice audio.yoichi_v_vomit1a
    yi "Bleh.... That took longer than I wanted..."

    show natsumi surprised3 at p5_1
    voice audio.natsumi_v_yoichi4
    n "Y-Yoichi… you took a bath without me forcing you to? That’s a surprise!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_hey2
    hi "H-Hey! Were you two slacking off the entire time?!"

    show yoichi angry6 at p5_5
    voice audio.yoichi_v_soo1c
    yi "So what if we were, Torch-head?! "

    show natsumi angry5 at p5_1
    voice audio.natsumi_v_yoichi2
    n "Yoichi! You shouldn’t influence Keitaro with your habits!"

    hide keitaro2_sleep
    hide keitaro2 awkward2
    show keitaro_sleep at p5_4
    show keitaro panic2 at p5_4
    voice audio.keitaro_v_aah2
    k "A-Ah… It’s not like that, guys. Scoutmaster Yoshi actually gave me permission to take the day off."

    show hunter2 thinking1 at p5_3
    voice audio.hunter_v_conjunction4a1
    hu "Well, that makes sense… You did help him out with the sportsfest idea, Keitaro."

    hide hiro_sleep
    hide hiro angry1
    show hiro2_sleep at p5_2
    show hiro2 confused1 at p5_2
    voice audio.hiro_v_thinking1
    hi "What were you two doing all day then? I smell something fishy on you two!"

    hide yoichi_sleep
    hide yoichi angry6
    show yoichi2_sleep at p5_5
    show yoichi2 angry1 at p5_5
    voice audio.yoichi_v_annoyed5a2
    yi "Geez, you guys are so annoying! Would you stop asking us all these questions?!"

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_thinking1
    n "Now, now, we’re all tired. Let’s all just call it a day, shall we?"

    show keitaro talking2 at p5_4
    voice audio.keitaro_v_aah2
    k "A-Ahh… You guys can go ahead; I kinda wanted to update my journal first."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree6a
    n "Sure thing!"

    scene cg keitaro1_10 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    k "{i}(Whew… That was a really close one.){/i}"
    k "{i}(Hiro was getting suspicious enough to try and find out what happened today…){/i}"
    k "{i}(Thank goodness Yoichi was able to brush it off…){/i}"

    show cg keitaro1_1 with Dissolve(0.25)
    k "{i}(I think it’s a good idea to update my journal, though!){/i}"
    k "{i}(I have plenty of new things I should record! Today really was a blast!){/i}"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day8yoichi_afterjournal"
    $ journal_day = 7
    jump journal_start

    label day8yoichi_afterjournal:

        scene cg keitaro1_1 with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu

        k "{i}(Alright! I think that’s everything for now!){/i}"
        k "{i}(I wish we could have fun activities like the sportsfest more often!){/i}"

        show cg keitaro1_3 with Dissolve(0.25)
        k "{i}(I can’t wait for what the scoutmasters have in store for us!){/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day15_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
