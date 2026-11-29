label day8_hunter:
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
    a "Awesome! Then, will the first participants please proceed to their corresponding positions? The rock-climbing race is about to begin!"

    show keitaro talking2 at p7_5d
    voice audio.keitaro_v_hunter1
    k "That’s your cue, Hunter!"

    show hunter shy3 at p7_6d
    voice audio.hunter_v_surprised3b2
    hu "A-Ah…! I-I’m first…?"

    show natsumi talking2 at p7_3d
    voice audio.natsumi_v_encourage1
    n "I know you can win this, Hunter!"

    show yoichi talking2 at p7_7d
    voice audio.yoichi_v_agree9a1
    yi "Yeah! So, come on and grow a pair!"

    show keitaro laugh2 at p7_5d
    voice audio.keitaro_v_laugh2
    k "Haha! I think you guys are putting a bit too much pressure on Hunter."
    k "Hunter, what matters is that you do your best! That’s all!"

    show hunter worry1 at p7_6d
    voice audio.hunter_v_denial3
    hu "B-But what if I still lose…?"

    show keitaro smile2 at p7_5d
    voice audio.keitaro_v_compassion11
    k "None of us will think less of you, even if you do."

    show yoichi annoyed2 at p7_7d
    voice audio.yoichi_v_rush4c
    yi "Come on, Twinkerbell! You seriously think we’ll just leave you if you lose or something?"

    show hiro talking2 at p7_4d
    voice audio.hiro_v_agree4c
    hi "Yeah! We’re not Taiga’s team!"

    show natsumi talking2 at p7_3d
    voice audio.natsumi_v_unsure1
    n "You should listen to Keitaro, though. Just do your best, and you’ll be fine."

    show hunter smile1 at p7_6d
    voice audio.hunter_v_agree2a
    hu "R-Right… I better get into position then…"

    show natsumi talking1 at p7_3d
    voice audio.natsumi_v_encourage1
    n "We’ll be cheering you on from the bench! Best of luck, Hunter!"

    hide natsumi_pe
    hide natsumi talking1
    hide yoichi_pe
    hide yoichi annoyed2
    hide hiro_pe
    hide hiro talking2
    hide aiden_camp
    hide aiden talking1
    with dissolve

    show keitaro_pe at p6_5
    show keitaro normal1 at p6_5
    show hunter_pe at p6_6
    show hunter smile1 at p6_6
    with move

    hide hunter_pe
    hide hunter smile1
    show hunter2_pe at p6_6
    show hunter2 worry2 at p6_6
    hu "..."

    show keitaro confused3 at p6_5
    voice audio.keitaro_v_hunter4
    k "H-Hey, are you still nervous, Hunter?"

    show hunter2 worry1 at p6_6
    voice audio.hunter_v_unsure5
    hu "A bit… I just don’t know if I can do this… I’m not really the best at physical activities, after all…"
    hu "Nnn…! I should’ve read more about this activity when I had the chance—"

    show keitaro compassion3 at p6_5
    voice audio.keitaro_v_dontworry1
    k "Relax, Hunter. You don’t need to be too worried about this, you know. "
    k "I know we're all here to try and impress the scoutmasters today, but we can't do that if we let the pressure get the best of us."

    hide hunter2_pe
    hide hunter2 worry1
    show hunter_pe at p6_6
    show hunter sad2 at p6_6
    voice audio.hunter_v_i1
    hu "I-It’s just, if I don't win this… it’ll put us at a disadvantage, and we’ll end up losing the bet, and then the scoutmasters are going to be so disappointed... a-and—"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I-It’s just, if I don't win this… it’ll put us at a disadvantage, and you’ll end up losing the bet, and then the scoutmasters are going to be so disappointed-- and—and—{fast}"
        "Worrying won't solve anything.":
            $ working = True
            $ score_hunter -= 1
            show keitaro talking2 at p6_5
            voice audio.keitaro_v_hunter3
            k "Hunter, please calm down!"
            k "Worrying never solves anything!"

            hide hunter_pe
            hide hunter sad2
            show hunter2_pe at p6_6
            show hunter2 sigh2 at p6_6
            voice audio.hunter_v_agree4a2
            hu "I… I guess you’re right… The more I stress out about this, the more likely I’ll lose…"
        "There's no pressure.":
            $ working = True
            show keitaro talking2 at p6_5
            voice audio.keitaro_v_hunter3
            k "There’s no pressure, Hunter."
            k "Even if you do lose this round, I’m sure our team will manage just fine."

            hide hunter_pe
            hide hunter sad2
            show hunter2_pe at p6_6
            show hunter2 sigh2 at p6_6
            voice audio.hunter_v_agree4a2
            hu "I… I guess you’re right… The more I stress out about this, the more likely I’ll lose…"
        "We're your friends.":
            $ working = True
            $ score_hunter += 1
            show keitaro talking2 at p6_5
            voice audio.keitaro_v_hunter3
            k "It's really all going to be alright, Hunter. No matter how you do up there, we'll be here to welcome you once you're back."
            k "We’re your friends after all!"

            hide hunter_pe
            hide hunter sad2
            show hunter2_pe at p6_6
            show hunter2 compassion3 at p6_6
            voice audio.hunter_v_gratitude1
            hu "T-Thank you, Keitaro… You always know the right words to say."
        "Trust me.":
            $ working = True
            $ score_hunter += 2
            show keitaro talking2 at p6_5
            voice audio.keitaro_v_hunter3
            k "Hunter, do you trust me?"

            show hunter surprised1 at p6_6
            voice audio.hunter_v_surprised3b1
            hu "W-Wha… Of course I do, Keitaro!"

            show keitaro compassion3 at p6_5
            voice audio.keitaro_v_dontworry2
            k "Then trust me when I say, you’re going to be fine. "

            hide hunter_pe
            hide hunter surprised1
            show hunter2_pe at p6_6
            show hunter2 compassion3 at p6_6
            voice audio.hunter_v_gratitude1
            hu "T-Thank you, Keitaro… You always know the right words to say."
    show keitaro smile2 at p6_5
    voice audio.keitaro_v_laugh4
    k "I’m glad I got that off your chest."

    hide hunter2_pe
    hide hunter2 compassion3
    hide hunter2 sigh2
    show hunter_pe at p6_6
    show hunter smile1 at p6_6
    voice audio.hunter_v_keitaro2
    hu "You’re really a good friend, Keitaro. I wish I’d known you a lot earlier."

    show keitaro laugh2 at p6_5
    voice audio.keitaro_v_laugh2
    k "Haha! Better late than never, right? Just so you know, I'm glad I met you too."

    show keitaro_pe at p6_3
    show keitaro talking2 at p6_3
    show hunter_pe at p6_4
    show hunter surprised1 at p6_4
    with move

    show felix_pe at p6_6
    show felix normal1 at p6_6
    with dissolve

    voice audio.keitaro_v_oh3
    k "Oh! Looks like Felix is your opponent there."

    show hunter talking2 at p6_4
    voice audio.hunter_v_isee1
    hu "Ah, I see..."

    show keitaro thinking2 at p6_3
    voice audio.keitaro_v_hunter4
    k "Something the matter, Hunter?"

    show hunter talking3 at p6_4
    voice audio.hunter_v_conjunction4b1
    hu "Well, Felix and I get along quite well. He and I are on pretty much the same wavelength out of everyone else in camp… "
    hu "But... knowing neither of us are the sportiest campers around, I'm really not sure how this race will turn out for us."

    play sound whistle
    show hunter surprised2 at p6_4
    voice audio.hunter_v_surprised4d1
    hu "A-Ah…! That’s my cue, Keitaro. I have to go to the podium."

    show keitaro excited2 at p6_3
    voice audio.keitaro_v_agree5d
    k "Alright! Good luck, Hunter! We’re all counting on you!"
    k "We’ll be cheering you on from over here!"

    hide keitaro_pe
    hide keitaro excited2
    with dissolve

    show hunter smile1 at p6_4
    voice audio.hunter_v_gratitude3
    hu "Thank you, Keitaro. I promise to do my best!"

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
    a "For the first two competing teams, we have Cabin One. Team Keitaro versus Team Taiga!"
    a "The first portion of this race will be the dreaded rock-climbing competition!"

    hide aiden_camp
    hide aiden talking1
    with dissolve

    show hunter_pe at left2
    show hunter talking2 at left2
    show felix_pe at right2
    show felix normal1 at right2
    with dissolve

    voice audio.hunter_v_greeting2
    hu "Hello, Felix."

    show felix talking4 at right2
    voice audio.felix_v_greeting1c
    f "Oh hi, Hunter!"
    f "It’s such a surprise I’m competing against you. I’m kind of glad."

    show hunter talking1 at left2
    voice audio.hunter_v_agree1b
    hu "Me too, actually. If I was up against any of your other team members, I’d definitely lose."

    show felix laugh2 at right2
    voice audio.felix_v_laugh1b
    f "Haha, I was thinking the same thing…!"
    f "I wish the both of us luck, then. Our teams are counting on us, after all."

    show hunter smile2 at left2
    voice audio.hunter_v_agree2c
    hu "Right…!"
    hu "{i}(Felix is right… Even if we are about to do something neither of us are good at, our teams still trust us enough to do our best.){/i}"
    hu "{i}(Especially, Keitaro… I won’t let him down!){/i}"

    hide hunter_pe
    hide hunter smile2
    hide felix_pe
    hide felix laugh2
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

    scene cg hunter4_1 with fade
    play bgsound crowdcheer loop

    voice audio.aiden_v_agree3m
    a "It looks like our two climbers are off to a slow but sure start!"

    voice audio.aiden_v_compliment1c
    a "A smart choice! Rushing up these steep walls would make anyone slip and fall!"

    show cg hunter4_2 with Dissolve(0.25)
    voice audio.hiro_v_scared1b1
    hi "Hunter looks really tense…"

    voice audio.natsumi_v_worry4b
    n "He keeps looking down… He must be scared of falling."

    voice audio.yoichi_v_hunter6b
    yi "Oi, Twinkerbell! Don’t screw this up!"

    voice audio.keitaro_v_guys1e2
    k "Guys, it won’t help if we stress Hunter out! Let’s just keep cheering him on!"

    voice audio.aiden_v_impressed3c
    a "This race looks like it’s gonna be close! At this point, there seems to be no clear winner!"

    show cg hunter4_4 with Dissolve(0.25)
    voice audio.aiden_v_worry3b
    a "Uh-oh, it looks like the two of them have reached the toughest part of the climb!"

    voice audio.felix_v_worry1b
    f "A-ah… This is too scary, I can’t do it…!"

    voice audio.taiga2_v_rush1b
    t "COME ON, FELIX! Step on it! What the hell are you doing?!"

    voice audio.lee_v_scared4b
    l "His grasp is slipping! This could prove disastrous for us!"

    voice audio.eduard_v_annoyed5a
    e "UGH, don't let that little shrimp beat you! We can't let them win!"
    hu "{i}(Felix is falling behind... This is my chance!){/i}"
    hu "{i}(But…){/i}"
    hu "{i}(One slip can ruin everything, I don’t want that to happen, I don’t want Keitaro to-){/i}"

    show cg hunter4_3 with Dissolve(0.25)
    voice audio.keitaro_v_encourage1
    k "You’re almost there, Hunter! I know you can do it!"

    voice audio.hunter_v_surprised2
    hu "Ah…! That’s Keitaro’s voice…!"

    show cg hunter4_5 with Dissolve(0.25)
    hu "{i}(That’s right…! With Keitaro counting on me, there’s nothing I should be afraid of!){/i}"

    play sound whistle
    scene cg white with dissolve
    voice audio.aiden_v_celebrate2
    a "And we have a winner! "

    voice audio.aiden_v_celebrate3b
    a "Congratulations to Hunter Springfield of Team Keitaro for winning the first round!"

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

    show hunter_pe at center
    show hunter sigh1 at center
    voice audio.hunter_v_pant1b
    hu "*huff huff*"

    show hunter_pe at left2
    show hunter sigh1 at left2
    with move

    show keitaro_pe at right2
    show keitaro amazed2 at right2
    with moveinright

    voice audio.keitaro_v_hunter6b
    k "Hunter, you did it!"

    show hunter smile1 at left2
    voice audio.hunter_v_keitaro1
    hu "A-Ah…! Keitaro! Thank you for cheering for me! "

    show hunter_pe at p5_4
    show hunter smile1 at p5_4
    show keitaro_pe at p5_5
    show keitaro amazed2 at p5_5
    with move

    show hiro_pe at p5_1
    show hiro excited1 at p5_1
    show yoichi_pe at p5_2
    show yoichi grin1 at p5_2
    show natsumi_pe at p5_3
    show natsumi talking1 at p5_3
    with moveinleft

    voice audio.natsumi_v_celebrate1
    n "Great job, Hunter! We knew you could do it!"

    show yoichi confident3 at p5_2
    voice audio.yoichi_v_hah1
    yi "Heh! We got extra lucky ‘cause Snowball froze midway."

    show hiro talking2 at p5_1
    voice audio.hiro_v_agree4c
    hi "Yeah! Felix hasn’t even crossed the finish line yet! If we keep this up, we’ll win in no time!"

    show hunter talking1 at p5_4
    voice audio.hunter_v_agree4b
    hu "I hope so… The rest of the competition looks tough! We can’t let our guard down… "

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_agree3a
    n "That’s true… Eduard, Taiga, Seto and Lee look pretty pumped up after that first loss. I’m not sure they’ll let any of the other matches go so easily."

    show keitaro talking2 at p5_5
    voice audio.keitaro_v_guys1e2
    k "Don’t say that, guys! Let’s just do our best and follow Hunter’s lead on this one!"
    k "We already won the first round! So I’m sure we can do it again!"

    show hunter talking1 at p5_4
    voice audio.hunter_v_agree1c
    hu "K-Keitaro’s right…! The real reason I pushed myself to the limit is because I knew you guys were cheering for me…"

    show hunter smile2 at p5_4
    voice audio.hunter_v_laugh3
    hu "I just did what I could so I wouldn't let you guys down."

    show yoichi playful1 at p5_2
    voice audio.yoichi_v_hah2
    yi "Hah! You might have gotten us our first point, Twinkerbell, but you can bet on me to snatch the next one for us! "

    show hiro playful1 at p5_1
    voice audio.hiro_v_sarcastic2
    hi "Not if I get it first."

    hide yoichi_pe
    hide yoichi playful1
    show yoichi2_pe at p5_2
    show yoichi2 angry1 at p5_2
    voice audio.yoichi_v_unimpressed1
    yi "Don’t be stupid! My race is up next; obviously I’m the one getting the next point!"

    show hiro playful3 at p5_1
    voice audio.hiro_v_scheming2
    hi "That’s if you actually win."

    hide yoichi2_pe
    hide yoichi2 angry1
    show yoichi_pe at p5_2
    show yoichi confused3 at p5_2
    voice audio.yoichi_v_confused1
    yi "You’re actually asking me to lose? What the hell is wrong with you?"

    show hunter_pe at p6_5
    show hunter smile1 at p6_5
    show keitaro_pe at p6_6
    show keitaro normal1 at p6_6
    show hiro_pe at p6_1
    show hiro angry1 at p6_1
    show yoichi_pe at p6_2
    show yoichi angry1 at p6_2
    show natsumi_pe at p6_3
    show natsumi normal1 at p6_3
    with move

    show aiden_camp at p6_4
    show aiden talking1 at p6_4
    with dissolve

    voice audio.aiden_v_amazed1
    a "Well, lookie here! Congratulations Hunter for winning the first round! I—"

    show yoichi angry2 at p6_2
    voice audio.yoichi_v_apology5
    yi "I’m gonna win first!"

    voice audio.hiro_v_disagree1
    hi "No, me!"

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at p6_4
    show aiden2 confused2 at p6_4
    voice audio.aiden_v_confused2a
    a "Ehh? What’s wrong with those two?"

    hide natsumi_pe
    hide natsumi normal1
    show natsumi2_pe at p6_3
    show natsumi2 sigh1 at p6_3
    voice audio.natsumi_v_sigh4
    n "Ugh… They’re just bickering over who gets the next point first…"

    show hunter laugh1 at p6_5
    voice audio.hunter_v_compassion1b
    hu "Just leave them be, Sir Aiden. They’re always like that."

    show aiden2 laugh2 at p6_4
    voice audio.aiden_v_laugh1
    a "HAHAH! Right, right!"

    show aiden2 talking3 at p6_4
    voice audio.aiden_v_conjunction1b
    a "Anyway, I came here to congratulate you, Hunter! And also to ask the participants of the next race to please take your positions! It’s time for the second race!"

    scene cg black with fade
    k "{i}With the first race won by Hunter, Yoichi was next in line…{/i}"
    k "{i}Until the last second, Yoichi was arguing with Hiro and kept calling each other names...{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)


    $ persistent.sx_unlocked.append("Sportsfest")

    scene bg_yoichifx with fade
    show fx5_sportsfest_yoichi at fx_pos with dissolve
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}Yoichi managed to brush it off just in time for his race. He had a really solid lead against Eduard in his monkey bar race!{/i}"
    k "{i}But just as he was about to cross the finish line, he couldn’t help but shout “I told you so!” at Hiro.{/i}"
    k "{i}Hiro got really mad and started calling Yoichi names. And like the rough person Yoichi was, he started calling Hiro names right back.{/i}"
    k "{i}We tried to get them to put things aside, seeing Eduard catching up to Yoichi, but both of them were so hard-headed!{/i}"
    k "{i}It wasn’t long before Eduard managed to swing past Yoichi into the finish line, making this our first loss.{/i}"
    k "{i}Back at the bench, Yoichi was trying to hide how embarrassed he was, and continued bickering with Hiro.{/i}"

    scene cg black with fade

    k "{i}With the score tied, Hiro’s race was up next…{/i}"

    scene bg_hirofx with fade
    show fx5_sportsfest_hiro at fx_pos with dissolve
    k "{i}Eager to win, Hiro was ready to prove to Yoichi that he was better than him and ran as fast as he could in the hurdle race.{/i}"
    k "{i}He and Yoichi always competed with each other, and either one of them knew they did better in some activities than others.{/i}"
    k "{i}But with their rivalry at an all-time high, Yoichi started calling Hiro names just to make sure he wouldn't get shown up.{/i}"
    k "{i}Distracted, Hiro lost focus, tripping on one of the last hurdles. And our team lost its second point...{/i}"
    k "{i}Hiro was furious at Yoichi once he got back. The two really started going all out on each other.{/i}"
    k "{i}For some reason, I kinda expected it to happen…{/i}"

    scene cg black with fade
    k "{i}With the opposing team ahead, Natsumi scolded the two for bickering until finally, they both kept completely quiet, embarrassed for losing the team's points.{/i}"
    k "{i}And speaking of Natsumi, his race was next in line…{/i}"

    scene bg_natsumifx with fade
    show fx5_sportsfest_natsumi at fx_pos with dissolve
    k "{i}Natsumi told himself that he couldn’t possibly lose the race, that one more win from the enemy would settle the score. So, he pushed himself to his limits! To him, losing was just not an option!{/i}"
    k "{i}He battled against Seto who we learned was an incredible swimmer as well.{/i}"
    k "{i}But Natsumi was too fast! Before we realized it, the match had finished and Sir Aiden declared Natsumi the winner!{/i}"
    k "{i}Knowing the whole team still had a chance, everyone hugged Natsumi for his amazing performance.{/i}"

    scene cg black with fade
    k "{i}But now the pressure’s on me…{/i}"
    k "{i}I didn’t expect it to turn out like this… But this is no time to back out!{/i}"
    k "{i}I can't let my teammates' efforts go to waste!{/i}"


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
    play music spring_bunny loop
    play bgsound birds loop

    show keitaro2_pe at right2
    show keitaro2 shy1 at right2
    k "..."

    show hunter2_pe at left2
    show hunter2 talking2 at left2
    with dissolve

    voice audio.hunter_v_keitaro2
    hu "U-Umm, Keitaro...?"

    hide keitaro2_pe
    hide keitaro2 sad5
    show keitaro_pe at right2
    show keitaro surprised1 at right2
    voice audio.keitaro_v_oh3
    k "O-Oh! Hunter! S-Sorry, I was just getting ready for the match...! What’s up?"

    hide hunter2_pe
    hide hunter2 talking2
    show hunter_pe at left2
    show hunter worry1 at left2
    voice audio.hunter_v_worry3
    hu "Ah, I just noticed that you look a little nervous…"

    hide keitaro_pe
    hide keitaro surprised1
    show keitaro2_pe at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_unsure5b
    k "W-Well, a little bit... I know if we lose this match, we'll lose our bet..."
    k "I guess the pressure is really on, huh?"

    show hunter compassion3 at left2
    voice audio.hunter_v_compassion3b
    hu "Don't worry Keitaro, I'm sure you'll win!"

    voice audio.hunter_v_compassion1d
    hu "A-And even if you don't, it doesn't matter! We'll all know you've done your best!"

    show hunter smile2 at left2
    hu "…Just like you said to me!"

    hide keitaro2_pe
    hide keitaro2 worry1
    show keitaro_pe at right2
    show keitaro compassion3 at right2
    voice audio.keitaro_v_agree3
    k "Haha! That’s right, Hunter!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    play sound whistle
    voice audio.aiden_v_rush3c
    a "Players for the final match, get into position!"

    show hunter surprised1 at left2
    voice audio.hunter_v_surprised1
    hu "O-Oh! It looks like they're calling you to get ready... I'll go back to the sides to cheer you on!"

    show hunter excited1 at left2
    voice audio.hunter_v_encourage3
    hu "Good luck, Keitaro!"

    hide hunter_pe
    hide hunter excited1
    with dissolve

    show keitaro compassion3 at right2
    voice audio.keitaro_v_hunter7
    k "Hunter..."

    show keitaro_pe at left2
    show keitaro worry1 at left2
    with move

    play music foolish_trio loop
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

    scene cg climbu1
    voice audio.hunter_vsu1_line1
    hu "K-Keitaro!"

    voice audio.keitaro_vsu1_line1
    k "H-Hunter?!"

    voice audio.hunter_vsu1_line2
    hu "I-I believe in you, Keitaro! You can do it!"

    k "{i}(Hunter’s cheering for me!){/i}"

    show cg climbu2 with Dissolve(0.25)
    k "{i}(When I first got to Camp Buddy, Hunter was so shy… He never seemed to speak up, or share his thoughts...){/i}"

    k "{i}(But now, I'm hearing him yell out my name, just to cheer me on! Hunter has really come out of his shell since then…){/i}"

    k "{i}(I know we've only known each other for a week, but the moments Hunter and I shared together have felt really... special.){/i}"

    show cg climbu3 with Dissolve(0.25)
    k "{i}(That's why I'm going to give this everything I've got! I'll prove just how much how far you've come means to me, Hunter!){/i}"

    scene cg white with Dissolve(2.0)

    a "GOAL!"

    a "And the winner is…"

    a "Team Keitaro!"


    scene bg_obstacle_day with fade
    play music greatest_memories_full loop
    play bgsound birds loop
    show keitaro_pe at center
    show keitaro_sweat1 at center
    show keitaro sigh3 at center
    voice audio.keitaro_v_relief5c
    k "*pant* *pant*"

    show keitaro panic1 at center
    voice audio.keitaro_v_amazed4
    k "I… I can’t believe it… We really won…"

    show keitaro_pe at right2
    show keitaro panic1 at right2
    show keitaro_sweat1 at right2
    with move

    show hunter_pe at left2
    show hunter excited1 at left2
    with moveinleft

    voice audio.hunter_v_keitaro3
    hu "Keitaro, you did it!"

    show hunter_pe at center
    show hunter smile2 at center
    with move

    hu "*hugs Keitaro*"

    hide keitaro_pe
    hide keitaro_sweat1
    hide keitaro panic1
    show keitaro_pe_blush1 at right2
    show keitaro shy2 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah…!"

    show keitaro compassion1 at right2
    k "{i}(Hunter is hugging me... I guess I wasn't wrong about how he really feels about me...){/i}"
    k "{i}(Ahh… He is so warm… It feels so nice!){/i}"

    show hunter_pe at left2
    show hunter smile2 at left2
    with move

    hide keitaro_pe_blush1
    hide keitaro surprised2
    show keitaro_pe at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_gratitude1
    k "Thank you so much, Hunter! I have to say, hearing you cheer me on like that was really what helped me get ahead."

    show hunter surprised3 at left2
    voice audio.hunter_v_surprised4a3
    hu "Ah...! I'm surprised you even heard that...!"

    show hunter smile2 at left2
    voice audio.hunter_v_laugh3
    hu "I’m really glad I was able to help you from here!"

    show hunter compassion2 at left2
    hu "A-And… I want to thank you. If it wasn’t for you, I’m not sure I would’ve even been able to finish like I did…."

    voice audio.hunter_v_conjunction4c
    hu "I just want you to know that… that you were a big part of the reason I could win my race too. "

    show hunter laugh1 at left2
    voice audio.hunter_v_conjunction2c
    hu "Somehow I knew that I could keep on going! Just hearing you cheer for me… It gave me everything I needed to push myself forward. "

    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "You did amazing too, Hunter!"
    k "*pats Hunter’s head*"

    voice audio.natsumi_v_keitaro3
    n "Keitaro!"

    show hunter_pe at p5_2
    show hunter laugh1 at p5_2
    show keitaro_pe at p5_3
    show keitaro smile2 at p5_3
    with move

    show natsumi_pe_wet at p5_1
    show natsumi amazed1 at p5_1
    with moveinleft

    show hiro_pe at p5_4
    show hiro grin1 at p5_4
    show yoichi_pe at p5_5
    show yoichi grin1 at p5_5
    with moveinright

    voice audio.natsumi_v_amazed1
    n "You were amazing out there!"

    voice audio.yoichi_v_agree9a2
    yi "Yeah! You totally kicked that twerp's butt!"

    show hiro amazed2 at p5_4
    voice audio.hiro_v_celebrate1
    hi "We really won! I can't believe it!"

    show natsumi shy2 at p5_1
    voice audio.natsumi_v_relief2
    n "I was so nervous we were going to lose because of those two points we lost."

    show hiro panic2 at p5_4
    voice audio.hiro_v_hey3
    hi "Hey! It's not my fault! Wolfboy here distracted me by calling me a bunch of names when I was so close to the finish line!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_rage2
    yi "Shut up, Torch-head! I lost my race ‘cuz you couldn’t keep your mouth shut too!"

    show natsumi sigh1 at p5_1
    voice audio.natsumi_v_sigh3
    n "*sigh* Would you two please stop bickering already?"

    hide yoichi_pe
    hide yoichi angry1
    show yoichi2_pe at p5_5
    show yoichi2 pout1 at p5_5
    hide hiro_pe
    hide hiro panic2
    show hiro2_pe at p5_4
    show hiro2 pout1 at p5_4
    hi "..."

    show hiro2 sad4 at p5_4
    voice audio.hiro_v_apology2
    hi "Hnn… I’m sorry."

    show yoichi2 angry5 at p5_5
    voice audio.yoichi_v_grr3
    yi "Grrr… What Torch-head said."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_itsalright2
    n "It’s alright, guys! We did have a great head start, thanks to Hunter! "

    show hunter surprised3 at p5_2
    voice audio.hunter_v_disagree4
    hu "W-What, no... I was just lucky, really. "

    show natsumi grin1 at p5_1
    voice audio.natsumi_v_compassion5
    n "It's alright, Hunter! You don’t have to be so modest! "
    n "We know how physical activities like this are out of your comfort zone. We’re all just so proud you were able to rise to the challenge!"

    hide hunter_pe
    hide hunter surprised3
    show hunter_pe_blush2 at p5_2
    show hunter shy3 at p5_2
    voice audio.hunter_v_gratitude2
    hu "T-Thank you…!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.taiga_v_angry1b
    t "This is all your fault!!!"

    play music foolish_trio loop
    hide keitaro_pe
    hide keitaro normal1
    hide hiro2_pe
    hide hiro2 sad4
    hide hunter_pe_blush2
    hide hunter shy3
    hide yoichi2_pe
    hide yoichi2 angry5
    hide natsumi_pe_wet
    hide natsumi laugh3
    with dissolve

    show lee_pe at p5_1
    show lee angry1 at p5_1
    show taiga_pe at p5_2
    show taiga angry2 at p5_2
    show eduard_pe at p5_3
    show eduard angry1 at p5_3
    show seto_pe at p5_4
    show seto hum4 at p5_4
    show felix_pe at p5_5
    show felix sad3 at p5_5
    with dissolve

    voice audio.taiga_v_impatient2a
    t "If you two just stepped up your game, we wouldn't have lost those two points!"

    show eduard angry2 at p5_3
    voice audio.eduard_v_agree1b
    e "Yeah~! Like, who do you think you are, dragging us down like this?"

    show lee talking2 at p5_1
    voice audio.lee_v_unimpressed1
    l "If you two really aren't going to expend your full potential in a competition such as this, why even bother?"

    show felix worry2 at p5_5
    voice audio.felix_v_apology2
    f "I'm sorry, everyone... but I really tried to-"

    show seto angry2 at p5_4
    voice audio.seto_v_felix4
    s "Save it, Felix. You don't need to apologize to them! We did our best back there!"

    show taiga angry6 at p5_2
    voice audio.taiga_v_sarcastic1
    t "Oh, yeah?! For all I know, you two were sabotaging us and just let them win!"

    show seto angry3 at p5_4
    voice audio.seto_v_angry4c
    s "Hey! You don’t get to point your finger at us! You lost your part of the race too!"

    show felix worry3 at p5_5
    voice audio.felix_v_seto5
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

    show lee shy1 at p10_6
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
    show hunter2 worry1 at p7_2a
    voice audio.hunter_v_angry5c1
    hu "Guys, please don’t forget what Keitaro said."

    hide hunter2_pe
    hide hunter2 worry1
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

    show keitaro amazed2 at p7_3a
    voice audio.keitaro_v_compliment1b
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

    show hiro2 talking2 at p7_4a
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
    yo "I see… Thanks, Yuri."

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
    show natsumi amazed1 at p5_1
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
    voice audio.yoichi_v_celebrate2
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

    show keitaro talking1 at p5_5
    voice audio.keitaro_v_agree3
    k "T-That’s right...!"

    hide natsumi_pe_wet
    hide natsumi talking1
    show natsumi2_pe_wet at p5_1
    show natsumi2 talking4 at p5_1
    voice audio.natsumi_v_conjunction1
    n "Anyway, the day isn’t over just yet! We need to help the scoutmasters clean up!"

    voice audio.natsumi_v_request3
    n "Yoichi! Could you help me get the cleaning equipment? "

    hide yoichi2_pe
    hide yoichi2 confident2
    show yoichi_pe at p5_2
    show yoichi annoyed1 at p5_2
    voice audio.yoichi_v_unsure4
    yi "Why don't you get Twinkerbell and Frogboy to do it?"

    hide natsumi2_pe_wet
    hide natsumi2 talking4
    show natsumi_pe_wet at p5_1
    show natsumi thinking1 at p5_1
    voice audio.natsumi_v_unsure1
    n "A-Ah, well... I just thought I could use your muscles to carry some of the heavier things, Yoichi."

    show hiro talking1 at p5_4
    voice audio.hiro_v_surprised1a
    hi "Oh! Oh! I can do it, Natsumi!"

    show hiro playful3 at p5_4
    voice audio.hiro_v_scheming1
    hi "We all saw from the monkey bar race that Wolfboy's guns here are just for show anyway~"

    show yoichi angry1 at p5_2
    voice audio.yoichi_v_rage3
    yi "Shut up, Torch-head! You probably can't even carry anything heavy with those lanky-ass legs of yours!"

    show yoichi angry5 at p5_2
    voice audio.yoichi_v_grr3
    yi "I'll do it! Y'all just wait here! "

    hide yoichi_pe
    hide yoichi angry5
    with dissolve

    show hiro angry1 at p5_4
    voice audio.hiro_v_hey2
    hi "H-Hey! I already said I'd do it first! "

    hide hiro_pe
    hide hiro angry1
    with dissolve

    show natsumi_pe_wet at left
    show natsumi sigh1 at left
    show hunter2_pe at center
    show hunter2 compassion2 at center
    show keitaro_pe at right
    show keitaro grin1 at right
    with move

    voice audio.natsumi_v_sigh3
    n "*sigh* Those two never run out of energy, do they?"

    show natsumi compassion2 at left
    voice audio.natsumi_v_thinking1
    n "Please excuse me, guys. I'll just make sure those two don't break anything on the way back."

    show keitaro talking2 at right
    voice audio.keitaro_v_sure2
    k "Sure, Natsumi! We’ll stay right here and find something else to help with cleaning up!"

    show natsumi smile1 at left
    voice audio.natsumi_v_agree5a
    n "Alright! Be right back then!"

    hide natsumi_pe_wet
    hide natsumi smile1
    with dissolve

    show hunter2_pe at left
    show hunter2 compassion2 at left
    show keitaro_pe at center
    show keitaro talking2 at center
    with move

    show yuri_camp_cap at right
    show yuri confused2 at right
    with dissolve

    voice audio.yuri_v_fear2
    yu "What’s this? Has the dynamic shifted?"
    yu "The best friend has been cast aside, and his lover has fallen into the grasps of the mysterious foreigner!"

    voice audio.keitaro_v_surprised12
    k "Oh! Scoutmaster Yuri!"

    hide hunter2_pe
    hide hunter2 compassion2
    show hunter_pe at left
    show hunter confused3 at left
    voice audio.hunter_v_keitaro2
    hu "What is she talking about, Keitaro?"

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking4a
    k "I think it’s just one of Ms. Yuri’s little episodes."

    show hunter confused2 at left
    voice audio.hunter_v_confused2
    hu "Episodes…?"

    show yuri talking1 at right
    voice audio.yuri_v_giggle2
    yu "The shy foreigner being protected from malicious intent by his strong and handsome friend~"

    hide yuri_camp_cap
    hide yuri talking1
    show yuri2_camp_cap at right
    show yuri2 fangirl8 at right
    voice audio.yuri_v_kyaa1
    yu "It’s so… KYAAAA!!!"

    show yuri2 fangirl9 at right
    yu "I bet I know who’s on ‘top’ in this relationship~"

    hide hunter_pe
    hide hunter confused2
    show hunter2_pe at left
    show hunter2 confused2 at left
    voice audio.hunter_v_suspicious4
    hu "On top...?"

    hide keitaro_pe
    hide keitaro thinking2
    show keitaro2_pe at center
    show keitaro2 awkward2 at center
    voice audio.keitaro_v_yuri3
    k "U-Umm... Ms. Yuri? Did you actually need our help with something?"

    hide yuri2_camp_cap
    hide yuri2 fangirl9
    show yuri_camp_cap at right
    show yuri surprised1 at right
    voice audio.yuri_v_surprised1b
    yu "Oh, that’s right~! Well, Aiden’s just finished draining the pool."
    yu "Could you two help mop up the tile beds? There’s a lot of leaves and trash down there that need picking up."

    hide keitaro2_pe
    hide keitaro2 thinking1
    show keitaro_pe at center
    show keitaro talking1 at center
    voice audio.keitaro_v_yesmaam1a
    k "Okay, Ms. Yuri! Leave it to us!"
    k "Let's go, Hunter!"

    hide hunter2_pe
    hide hunter2 confused2
    show hunter_pe at left
    show hunter smile1 at left
    voice audio.hunter_v_agree2b
    hu "R-Right...!"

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

    show keitaro_pe at left2
    show keitaro sigh1 at left2
    show hunter_pe at right2
    show hunter smile1 at right2
    voice audio.keitaro_v_relief2
    k "Whew! I think that does it, Hunter!"

    voice audio.hunter_v_agree1a
    hu "Yeah! I think we’ve cleaned up everything here."

    show keitaro talking1 at left2
    voice audio.keitaro_v_gratitude3c
    k "Thanks for helping me out!"

    show hunter smile2 at right2
    voice audio.hunter_v_response1
    hu "You’re welcome, Keitaro."

    show keitaro talking2 at left2
    voice audio.keitaro_v_hunter4
    k "Aren't you feeling tired, by the way? I didn't know you were such a hard worker!"

    show hunter laugh1 at right2
    voice audio.hunter_v_compassion1b
    hu "I'm fine, Keitaro. I'm just happy to be able to help you."

    hide keitaro_pe
    hide keitaro confused3
    show keitaro2_pe at left2
    show keitaro2 worry2 at left2
    voice audio.keitaro_v_oh4
    k "It looks like we’ve gotten all gross and dirty from cleaning the pool too."

    show hunter talking1 at right2
    voice audio.hunter_v_agree4d1
    hu "Yeah… Maybe we should go and take a shower together…?"

    show hunter confused1 at right2
    hu "If you’re not too embarrassed, I mean…"

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised6
    k "Huh? What do you mean, Hunter?"

    hide hunter_pe
    hide hunter confused1
    show hunter2_pe at right2
    show hunter2 talking2 at right2
    voice audio.hunter_v_conjunction4c1
    hu "Well… When we were all in the shower the other day, you did kind of run out…"
    hu "I wasn’t sure why… I thought maybe something was wrong…"

    show keitaro2 thinking1 at left2
    k "{i}(I guess Hunter doesn’t realize what I did back then…){/i}"
    k "{i}(But wait a minute... Did Hunter just invite me to take a shower with him?){/i}"

    show keitaro2 thinking3 at left2
    k "{i}(C-Could it be... that Hunter--){/i}"

    show hunter2 talking2 at right2
    voice audio.hunter_v_keitaro2
    hu "Umm… Keitaro?"

    hide keitaro2_pe
    hide keitaro2 thinking3
    show keitaro_pe at left2
    show keitaro awkward2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah! S-Sure! Come on, let’s go take a shower!"

    hide hunter2_pe
    hide hunter2 talking2
    show hunter_pe at right2
    show hunter smile1 at right2
    voice audio.hunter_v_agree3a1
    hu "A-Alright…!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music time_to_get_some_rest loop

    show keitaro2_pe at left2
    show keitaro2 normal2 at left2
    show hunter2_pe at right2
    show hunter2 thinking1 at right2
    voice audio.hunter_v_thinking1
    hu "Hmm… I guess nobody else is back yet."

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_well2
    k "They must still be finishing their cleaning duties…"
    k "That's okay, I'd like it if maybe just the two of us took a shower together."

    show hunter2 talking2 at right2
    voice audio.hunter_v_really1
    hu "R-Really? Why’s that…?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "R-Really? Why’s that…?{fast}"
        "I wanna see that cute butt again.":
            $ working = True
            $ score_hunter -= 1
            show keitaro2 playful1 at left2
            voice audio.keitaro_v_laugh4
            k "I kinda wanna see that cute butt of yours again…"

            hide hunter2_pe
            hide hunter2 talking2
            show hunter_pe at right2
            show hunter worry1 at right2
            voice audio.hunter_v_question3a1
            hu "E-Eh?! M-My butt?!"

            hide keitaro2_pe
            hide keitaro2 playful1
            show keitaro_pe at left2
            show keitaro panic2 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah, I was just kidding!"

            show hunter shy2 at right2
            voice audio.hunter_v_isee1
            hu "R-Right…"

            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking3
            k "I… uhh… actually wanted to ask you about something…"
        "It'll be less crowded with the two of us.":
            $ working = True
            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking5a
            k "It’ll be less crowded with just the two of us!"
            k "We can finish up before everyone else gets back!"

            hide hunter2_pe
            hide hunter2 talking2
            show hunter_pe at right2
            show hunter shy1 at right2
            voice audio.hunter_v_agree4d1
            hu "Of course…"
            hu "That makes sense!"

            hide keitaro2_pe
            hide keitaro2 thinking1
            show keitaro_pe at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_hunter5
            k "By the way, Hunter..."
        "We get to spend some alone time together!":
            $ working = True
            $ score_hunter += 1
            hide keitaro2_pe
            hide keitaro2 talking2
            show keitaro_pe at left2
            show keitaro smile2 at left2
            voice audio.keitaro_v_laugh4
            k "I’m just happy I get to spend more alone time with you!"

            hide hunter2_pe
            hide hunter2 talking2
            show hunter_pe at right2
            show hunter smile1 at right2
            voice audio.hunter_v_conjunction2b
            hu "M-Me too, Keitaro."

            show hunter smile2 at right2
            voice audio.hunter_v_laugh3
            hu "I really like being with you."

            show keitaro talking2 at left2
            voice audio.keitaro_v_hunter5
            k "By the way, Hunter..."
        "I don't mind taking a bath if it's just with you!":
            $ working = True
            $ score_hunter += 2
            hide keitaro2_pe
            hide keitaro2 talking2
            show keitaro_pe at left2
            show keitaro compassion1 at left2
            voice audio.keitaro_v_well1
            k "Well… I was embarrassed the other day, but…."
            k "I don’t mind taking a shower if it’s just with you!"

            hide hunter2_pe
            hide hunter2 talking2
            show hunter_pe at right2
            show hunter talking1 at right2
            voice audio.hunter_v_really1
            hu "R-Really? I just thought you were really shy last time."

            show keitaro talking2 at left2
            voice audio.keitaro_v_agree1
            k "Yeah, well that was because I was with a lot of other people."

            show keitaro compassion1 at left2
            voice audio.keitaro_v_conjunction2c
            k "For some reason, I’m really comfortable with just you around! I don’t feel shy at all!"

            show hunter surprised3 at right2
            voice audio.hunter_v_surprised2
            hu "O-Oh… I’m so glad you feel that way around me, Keitaro…"

            show keitaro talking2 at left2
            voice audio.keitaro_v_hunter5
            k "By the way, Hunter..."

    show hunter talking2 at right2
    voice audio.hunter_v_keitaro2
    hu "What is it, Keitaro?"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_well2
    k "I was just thinking about what you said before… about how you’d wished you met me a lot earlier."

    show keitaro confused1 at left2
    k "What did you mean by that?"

    hide hunter_pe
    hide hunter talking2
    show hunter2_pe at right2
    show hunter2 shy4 at right2
    voice audio.hunter_v_thinking1
    hu "O-Oh... It's just... You know I’ve never really had friends as close as you before.."
    hu "And knowing that you see me as your friend as well… it made me think of all the fun times we could've had if I'd met you sooner."

    hide keitaro_pe
    hide keitaro confused1
    show keitaro2_pe at left2
    show keitaro2 thinking1 at left2
    k "{i}(Ah... I don't think he understood what my question meant...){/i}"
    k "{i}(Maybe he'll get it if I tell him... about how I really felt about him when we were in the showers a few days ago...){/i}"
    k "{i}(He was wondering about it a while ago, anyway...){/i}"

    show keitaro2_pe at left3
    show keitaro2 shy1 at left3
    with move

    voice audio.keitaro_v_hunter5
    k "H-Hunter… I have a confession to make…."

    show hunter2 confused3 at right2
    voice audio.hunter_v_confused2
    hu "H-Huh...?"
    hu "W-What is it…?"

    hide keitaro2_pe
    hide keitaro2 shy1
    show keitaro_pe_blush1 at left3
    show keitaro talking2 at left3
    voice audio.keitaro_v_well2
    k "It's about the other day when we were showering all together and I ran away all embarrassed..."

    hide hunter2_pe
    hide hunter2 confused3
    show hunter_pe_blush1 at right2
    show hunter talking1 at right2
    voice audio.hunter_v_surprised1
    hu "O-Oh, that…"

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction2c
    hu "Actually, that really made us scratch our heads. We just assumed that we were going too far with our jokes."
    hu "Is that why you ran away?"

    show keitaro shy2 at left3
    voice audio.keitaro_v_well1
    k "Well… It wasn’t just that..."

    hide hunter_pe_blush1
    hide hunter talking2
    show hunter2_pe_blush1 at right2
    show hunter2 surprised1 at right2
    voice audio.hunter_v_confused3
    hu "Huh...?"

    hide keitaro_pe_blush1
    hide keitaro shy2
    show keitaro2_pe_blush1 at left3
    show keitaro2 shy4 at left3
    voice audio.keitaro_v_perv2b
    k "It’s just… seeing you naked…"

    hide keitaro2_pe_blush1
    hide keitaro2 shy4
    show keitaro_pe_blush1 at left3
    show keitaro shy2 at left3
    k "Well… It turned me on."

    hide hunter2_pe_blush1
    hide hunter2 surprised1
    show hunter_pe_blush2 at right2
    show hunter surprised2 at right2
    voice audio.hunter_v_surprised4a3
    hu "W-Wah?! T-Turned you on...? Y-You mean l-like...?"

    hide keitaro_pe_blush1
    hide keitaro shy2
    show keitaro2_pe_blush1 at left3
    show keitaro2 shy1 at left3
    voice audio.keitaro_v_agree6a
    k "Y-Yeah… Well, it's embarrassing saying all of this to you now."
    k "Do you… you know… ever feel like that too sometimes…?"

    hide hunter_pe_blush2
    hide hunter surprised2
    show hunter2_pe_blush2 at right2
    show hunter2 worry1 at right2
    voice audio.hunter_v_i1
    hu "I-I guess… but-"

    show keitaro2_pe_blush1 at center
    show keitaro2 compassion1 at center
    with move

    k "*puts his hand on Hunter’s crotch*"

    hide hunter2_pe_blush2
    hide hunter2 worry1
    show hunter_pe_blush2 at right2
    show hunter surprised2 at right2
    voice audio.hunter_v_keitaro8a
    hu "A-Ah! Keitaro!"

    hide keitaro2_pe_blush1
    hide keitaro2 compassion1
    show keitaro_pe_blush2 at center
    show keitaro surprised2 at center
    k "{i}(I can feel Hunter’s bulge twitching in my hand…){/i}"
    k "{i}(I knew it! He's into it as well!){/i}"

    scene cg black with fade
    k "{i}I yanked Hunter’s pants down, and pulled his shirt up to reveal his body…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    show screen location
    show screen timeline
    show screen quick_menu
    play music seagaze loop

    jump day8_hunter_1

label day8_afterhunter1:

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom_sunset with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop

    show hunter2_pe_blush1 at left2
    show hunter2 thinking2 at left2
    show keitaro2_pe_blush1 at right2
    show keitaro2 thinking1 at right2
    hu "..."

    k "{i}(Hunter’s still recovering from what we just did…){/i}"
    k "{i}(I really hope he’s not upset with me for doing that with him.){/i}"
    k "{i}(But… for the past few days after seeing him so exposed… I just couldn’t help myself…){/i}"

    show keitaro2 talking2 at right2
    voice audio.keitaro_v_hunter4
    k "H-Hunter…?"

    hide hunter2_pe_blush1
    hide hunter2 thinking2
    show hunter_pe_blush1 at left2
    show hunter surprised1 at left2
    voice audio.hunter_v_keitaro7a
    hu "O-Oh! Keitaro! S-Sorry, I-"

    show keitaro2 worry2 at right2
    voice audio.keitaro_v_compassion6
    k "It’s okay, Hunter – Is everything alright?"

    show hunter worry1 at left2
    voice audio.hunter_v_agree5f
    hu "Y-Yes… I-I’m fine…"

    voice audio.hunter_v_i1
    hu "I-It’s just… that I…"

    show hunter shy2 at left2
    hu "I can’t believe that just happened, Keitaro…"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I can’t believe that just happened, Keitaro…{fast}"
        "I’m sorry if I rushed things with you.":
            $ working = True
            $ score_hunter += 2
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_apology2
            k "I’m sorry if I rushed things with you."

            show hunter sad2 at left2
            voice audio.hunter_v_disagree4
            hu "N-No, Keitaro… It’s not that I-"
        "Did I go too far?":
            $ working = True
            $ score_hunter += 1
            show keitaro2 worry2 at right2
            voice audio.keitaro_v_hunter5
            k "Did I go too far, Hunter…?"

            show hunter sad2 at left2
            voice audio.hunter_v_disagree4
            hu "N-No, Keitaro… It’s not that I-"
        "Do you want to do more?":
            $ working = True
            $ score_hunter -= 1
            hide keitaro2_pe_blush1
            hide keitaro2 worry2
            show keitaro_pe_blush1 at right2
            show keitaro worry1 at right2
            voice audio.keitaro_v_hunter4
            k "Do you want to do more, Hunter?"

            show hunter surprised1 at left2
            voice audio.hunter_v_surprised3c1
            hu "A-Ah…! I-"
        "You looked like you liked it.":
            $ working = True
            $ score_hunter -= 2
            hide keitaro2_pe_blush1
            hide keitaro2 worry2
            show keitaro_pe_blush1 at right2
            show keitaro confused1 at right2
            voice audio.keitaro_v_thinking5a
            k "But you liked it… didn’t you?"

            show hunter surprised1 at left2
            voice audio.hunter_v_surprised3c1
            hu "A-Ah…! I-"

    play sound doorclose
    show hunter surprised2 at left2
    hu "!!!"

    show hunter worry2 at left2
    voice audio.hunter_v_panic2
    hu "O-Oh no! The rest of the group must be back!"

    show hunter worry1 at left2
    voice audio.hunter_v_keitaro1
    hu "Keitaro! P-Please go clean up! W-We’ll get in trouble if they found out what we just did!"

    hide keitaro_pe_blush1
    hide keitaro worry1
    hide keitaro confused1
    hide keitaro2_pe_blush1
    hide keitaro2 worry2
    hide keitaro2 sad2
    show keitaro_pe at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_question6
    k "W-What… I don’t think they’re—"

    show hunter surprised2 at left2
    voice audio.hunter_v_idea1a2
    hu "I’ll go and stall them, okay? You go ahead. Catch up to me as soon as you finish washing up, okay?"

    hide hunter_pe_blush1
    hide hunter surprised2
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    show keitaro_pe at center
    show keitaro thinking2 at center
    with move

    k "{i}(Hunter looked really flustered… I probably did go too far…){/i}"
    k "{i}(But then, I didn’t feel like he got mad at me for that… Maybe he really does feel the same way…?){/i}"
    k "{i}(Either way, I’m just glad that I got to have my own special time with him.){/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show hunter_pe_blush1 at p6_6
    show hunter worry1 at p6_6
    voice audio.hunter_v_pant1b
    hu "*pant* *pant*"

    show hunter worry2 at p6_6
    hu "Ahh… My heart won't stop pounding…"

    voice audio.hunter_v_mnn1a1
    hu "That was the first time anything like that has happened to me."

    show hunter sigh1 at p6_6
    voice audio.hunter_v_relief4b
    hu "Whew… I’ve got to calm down…"
    hu "..."

    show hunter shy3 at p6_6
    voice audio.hunter_v_mnn1b
    hu "I can’t believe that Keitaro felt that way about me…"

    hide hunter_pe_blush1
    hide hunter shy3
    show hunter_pe at p6_6
    show hunter surprised3 at p6_6
    voice audio.hunter_v_surprised1
    hu "O-Oh, that’s right! Everybody must be back from cleaning duty…!"

    show hunter_pe at center
    show hunter surprised3 at center
    with move

    play sound fallingbody
    show taiga_pe at center
    show taiga panic4 at center
    with vpunch

    show taiga_pe at left
    show taiga panic4 at left
    show hunter_pe at right
    show hunter surprised1 at right
    with move

    t "...!"

    show hunter surprised3 at right
    voice audio.hunter_v_taiga4f2
    hu "T-Taiga! Why are you here?!"

    show taiga angry6 at left
    voice audio.taiga_v_conjunction2c
    t "Err… Well… I thought this was our room…!"

    voice audio.taiga_v_goodbye2b
    t "Obviously it’s not, so I’m outta here!"

    show hunter angry1 at right
    voice audio.hunter_v_angry5a2
    hu "H-Hey!"

    hide taiga_pe
    hide taiga angry6
    with dissolve

    show hunter_pe at center
    show hunter angry1 at center
    with move

    hide hunter_pe
    hide hunter angry1
    show hunter2_pe at center
    show hunter2 angry2 at center
    voice audio.hunter_v_suspicious2
    hu "Something doesn’t feel right here… There’s no way Taiga would’ve mistaken our cabin for his…"
    hu "I wonder what he was trying to do here…"

    hide hunter2_pe
    hide hunter2 angry2
    show hunter_pe_blush2 at center
    show hunter surprised2 at center
    voice audio.hunter_v_panic3
    hu "Oh no…! He didn’t see what Keitaro and I were doing, did he?!"
    hu "But I’m pretty sure that the bathroom doors were locked… I don’t think anyone would have been able to see us…"

    show hunter thinking2 at center
    voice audio.hunter_v_thinking1
    hu "And Taiga would have said something if he saw anything…"
    hu "..."

    show hunter shy3 at center
    voice audio.hunter_v_mnn1c
    hu "M-Mnn… I still can’t get over what Keitaro did to me…"

    show hunter talking2 at center
    hu "I’ve read about stuff like this before, but experiencing it was a whole different thing…"
    hu "S-So this is what it feels like…"
    hu "I-It feels so…"

    show hunter shy1 at center
    hu "..."

    show hunter sad2 at center
    voice audio.hunter_v_denial5
    hu "But then again… it makes me think…"

    show hunter confused2 at center
    voice audio.hunter_v_thinking1
    hu "Is this really something friends do for each other…? "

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
    t "That stuck-up blonde who was always with Keitaro was just standing there! I had to make a stupid excuse to get myself off the hook!"

    show taiga angry6 at center
    voice audio.taiga_v_insult1a
    t "You dunderheads didn’t even look to see if someone was already inside!"

    show lee shy1 at left
    voice audio.lee_v_worry2b
    l "How are we going to get ‘it’ then?"

    show taiga annoyed2 at center
    voice audio.taiga_v_surprised2b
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
    play music opposites_attract loop
    play bgsound sfxloop_shower loop

    show keitaro_naked_hard_blush2 at center
    show keitaro relief3 at center
    voice audio.keitaro_v_relief2
    k "Ahh, the water feels so nice… But I just can’t seem to relax now…"

    show keitaro worry2 at center
    k "After doing all that with Hunter, mine just won’t calm down…"

    show keitaro confused3 at center
    voice audio.keitaro_v_unsure3
    k "Maybe I should take care of it myself again?"

    show keitaro_naked_hard_blush2 at p4_1
    show keitaro talking2 at p4_1
    with move

    show hunter_pe_blush2 at p4_4
    show hunter shy1 at p4_4
    with dissolve

    voice audio.keitaro_v_oh3
    k "Oh! You’re back, Hunter!"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Oh! You’re back, Hunter!{fast}"
        "Why don't we finish what we started?":
            $ working = True
            $ score_hunter -= 2
            show keitaro playful1 at p4_1
            voice audio.keitaro_v_thinking3
            k "Why don’t we finish what we started?"

            show hunter surprised2 at p4_4
            voice audio.hunter_v_disagree3
            hu "Ah! N-No, Keitaro…! I w-wasn’t back here for that…!"

            hide keitaro_naked_hard_blush2
            hide keitaro playful1
            show keitaro2_naked_hard_blush2 at p4_1
            show keitaro2 talking2 at p4_1
            voice audio.keitaro_v_apology2
            k "Ah…! I’m sorry, Hunter. I meant that we should get cleaned up…!"

            voice audio.keitaro_v_agree3
            k "Yeah…! That’s right…! We need to get a shower after today’s activities, right?"

            show hunter shy2 at p4_4
            voice audio.hunter_v_isee1
            hu "R-Right…"

            hide hunter_pe_blush2
            hide hunter shy2
            show hunter2_pe_blush2 at p4_4
            show hunter2 shy2 at p4_4
            voice audio.hunter_v_request2
            hu "I hope you don’t mind if I wash up in the other cubicle, though…"

            hide hunter2_pe_blush2
            hide hunter2 talking3
            show hunter_pe at p4_4
            show hunter worry1 at p4_4
            voice audio.hunter_v_conjunction4e
            hu "T-The others might think that something strange is going on with us if they saw us showering together… "
        "Come here and I'll scrub your back!":
            $ working = True
            $ score_hunter -= 1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_thinking3
            k "You must be here to wash up too!"

            voice audio.keitaro_v_rush2
            k "Come here and I’ll scrub your back!"

            show hunter talking2 at p4_4
            voice audio.hunter_v_disagree2
            hu "Oh… N-No. That’s okay… I can do it myself…"

            show hunter worry1 at p4_4
            voice audio.hunter_v_conjunction4e
            hu "T-The others might think that something strange is going on with us if they saw us showering together… "
        "You should wash up too!":
            $ working = True
            show keitaro talking2 at p4_1
            voice audio.keitaro_v_hunter1
            k "You must be here to wash up too!"
            k "We got pretty dirty from today’s activities, after all!"

            show hunter shy3 at p4_4
            voice audio.hunter_v_agree4d1
            hu "A-Ah… Yeah, Keitaro…"

            hide keitaro_naked_hard_blush2
            hide keitaro talking2
            show keitaro2_naked_hard_blush2 at p4_1
            show keitaro2 thinking1 at p4_1
            k "..."
            k "{i}(Hunter still seems really out of it from what we did a while ago…){/i}"

            show hunter talking2 at p4_4
            voice audio.hunter_v_conjunction1c
            hu "A-Anyway, Keitaro… I hope you don’t mind if I wash up in the other cubicle…"

            hide keitaro2_naked_hard_blush2
            hide keitaro2 thinking1
            show keitaro_naked_hard_blush2 at p4_1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_oh4
            k "Oh. Do you want me to help you, Hunter? I can scrub your back for you."

            show hunter sad2 at p4_4
            voice audio.hunter_v_err1a3
            hu "Oh… N-No. That’s okay… You’re almost finished, anyway…"

            show hunter worry1 at p4_4
            voice audio.hunter_v_conjunction4e
            hu "T-The others might think something strange was going on with us if they saw that as well…"
        "I thought everyone was already outside!":
            $ working = True
            $ score_hunter += 1
            show keitaro confused2 at p4_1
            voice audio.keitaro_v_thinking5a
            k "I thought everyone was already back from cleaning duty!"

            hide hunter_pe_blush2
            hide hunter shy1
            show hunter2_pe_blush1 at p4_4
            show hunter2 talking2 at p4_4
            voice audio.hunter_v_well1
            hu "W-Well… It was just Taiga."

            show keitaro confused3 at p4_1
            voice audio.keitaro_v_surprised6
            k "Taiga? That’s weird…"

            hide hunter2_pe_blush1
            hide hunter2 talking2
            show hunter_pe_blush1 at p4_4
            show hunter talking2 at p4_4
            voice audio.hunter_v_agree4d1
            hu "Y-Yeah…"

            show keitaro confused3 at p4_1
            voice audio.keitaro_v_confused2
            k "Why did he come in our cabin, though? Was he looking for me?"

            show hunter talking1 at p4_4
            voice audio.hunter_v_disagree1
            hu "W-Well, not really… He said he mistook our cabin for theirs and just left."

            show keitaro pout1 at p4_1
            voice audio.keitaro_v_suspicious2
            k "I guess that is a bit odd…"

            show hunter talking2 at p4_4
            voice audio.hunter_v_conjunction1c
            hu "A-Anyway, Keitaro… I hope you don’t mind if I wash up in the other cubicle…"

            hide keitaro2_naked_hard_blush2
            hide keitaro2 thinking1
            show keitaro_naked_hard_blush2 at p4_1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_oh4
            k "Oh. Do you want me to help you, Hunter? I can scrub your back for you."

            show hunter sad2 at p4_4
            voice audio.hunter_v_err1a3
            hu "Oh… N-No. That’s okay… You’re almost finished, anyway…"

            show hunter worry1 at p4_4
            voice audio.hunter_v_conjunction4e
            hu "T-The others might think something strange was going on with us if they saw that as well…"


    hide keitaro2_naked_hard_blush2
    hide keitaro2 talking2
    show keitaro_naked_hard_blush2 at p4_1
    show keitaro awkward1 at p4_1
    voice audio.keitaro_v_ofcourse1
    k "O-Of course…"

    hide hunter_pe
    hide hunter_pe_blush2
    hide hunter_pe_blush1
    hide hunter worry1
    with dissolve

    show keitaro_naked_hard_blush2 at center
    show keitaro thinking2 at center
    with move

    k "..."

    hide keitaro_naked_hard_blush2
    hide keitaro thinking2
    show keitaro_naked_hard at center
    show keitaro sad1 at center
    k "{i}(You blew it, Keitaro! Hunter obviously feels awkward around you now…){/i}"
    k "{i}(Maybe I shouldn’t have been so forward with him…){/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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

    show hunter_sleep at p5_1
    show hunter shy1 at p5_1
    show keitaro_sleep at p5_2
    show keitaro normal1 at p5_2
    show yoichi2_sleep at p5_3
    show yoichi2 normal1 at p5_3
    show natsumi_sleep at p5_4
    show natsumi normal1 at p5_4
    show hiro2_sleep at p5_5
    show hiro2 tired1 at p5_5
    voice audio.hiro_v_relief6b
    hi "Whew, I’m exhausted!"

    show yoichi2 annoyed1 at p5_3
    voice audio.yoichi_v_hiro9
    yi "You think you're the the only one, Torch-head?"

    voice audio.yoichi_v_annoyed5a2
    yi "After working our asses off in that competition, we had to spend hours cleaning that big-ass course! It's a miracle we're still even standing!"

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_isntitgreat1
    n "But wasn't that fulfilling, guys? Not only did we impress the scoutmasters today, we also got to help with the cleanup as a bonus~!"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree2
    k " R-Right! And now we have the rest of the night to just lay back and relax!"

    hide hiro2_sleep
    hide hiro2 tired1
    show hiro_sleep at p5_5
    show hiro pout3 at p5_5
    voice audio.hiro_v_hmph2
    hi "Hmph! Like you get to say that, Keitaro! You and Hunter ran off before we even finished cleaning up."

    show hunter worry2 at p5_1
    hu "..."

    show keitaro worry1 at p5_2
    voice audio.keitaro_v_denial4
    k "N-No, we cleaned up the pool area like Ms. Yuri asked us to!"
    k "But cleaning it out got us all grimy, so we had to take a shower."

    show hunter shy3 at p5_1
    voice audio.hunter_v_keitaro4
    hu "K-Keitaro… I don’t think you should-"

    hide hiro_sleep
    hide hiro pout3
    show hiro2_sleep at p5_5
    show hiro2 confused1 at p5_5
    voice audio.hiro_v_question2
    hi "Ehhhhh? You and Hunter took a shower together?! No fair!"
    hi "How come you guys didn’t wait for us?! "

    show yoichi2 playful1 at p5_3
    voice audio.yoichi_v_sarcastic1
    yi "Duh! Obviously they were up to something~! I've been smelling something funny from these two ever since we got here! "

    show hunter surprised3 at p5_1
    hu "...!"

    show natsumi talking3 at p5_4
    voice audio.natsumi_v_comeon2
    n "Come on, you guys! I don’t think Keitaro and Hunter here should’ve waited any longer either. Pool cleaning is such a hard and sticky task, after all…"

    show natsumi laugh1 at p5_4
    n "I would’ve wanted to take a shower immediately, if I were in their place~"

    show natsumi grin3 at p5_4
    voice audio.natsumi_v_keitaro1b
    n "Isn’t that right, Keitaro?"

    show keitaro talking1 at p5_2
    show keitaro_sweat1 at p5_2
    voice audio.keitaro_v_agree2
    k "R-Right… Exactly, Natsumi."

    show natsumi talking3 at p5_4
    voice audio.natsumi_v_compassion7b
    n "As for you two, Hiro and Yoichi, don’t think I’d let you two go to bed without taking a bath!"

    show hiro2 sad2 at p5_5
    voice audio.hiro_v_sad1
    hi "Aww… Can I not take one please? I’m feeling so lazy!"

    show yoichi2 angry3 at p5_3
    voice audio.yoichi_v_disagree2
    yi "Nope. Not gonna get one either. Smell you guys later~"

    hide yoichi2_sleep
    hide yoichi2 angry3
    with dissolve

    show natsumi angry4 at p5_4
    voice audio.natsumi_v_annoyed2
    n "H-Hey, Yoichi! Come back here!"

    show natsumi_sleep at right1
    show natsumi angry2 at right1
    with move

    voice audio.natsumi_v_hiro1
    n "Hiro! You’ve got to help me catch him!"

    hide hiro2_sleep
    hide hiro2 sad2
    show hiro_sleep at p5_5
    show hiro angry1 at p5_5
    voice audio.hiro_v_hey2
    hi "H-Hey…! I don’t want to-"

    hide natsumi_sleep
    hide natsumi angry2
    hide hiro_sleep
    hide hiro angry1
    with dissolve

    show hunter_sleep at left2
    show hunter compassion1 at left2
    show keitaro_sleep at right2
    show keitaro relief1 at right2
    hide keitaro_sweat1
    with move

    voice audio.hunter_v_sigh4
    hu "Whew…"

    show keitaro worry1 at right2
    voice audio.keitaro_v_compassion6
    k "Are you alright, Hunter?"

    show hunter sad2 at left2
    voice audio.hunter_v_agree4d1
    hu "Y-Yeah…"

    show keitaro compassion1 at right2
    voice audio.keitaro_v_compassion1
    k "Why don’t you go to your bed and get some rest? You must be exhausted! We had a long day, after all."

    show hunter sigh1 at left2
    voice audio.hunter_v_yawn1a2
    hu "*yawn* I guess I am…"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "Please go ahead! I’ll stay up for a little while to update my journal!"
    k "I wanna make sure I remember all the amazing things that happened today!"

    show hunter smile1 at left2
    voice audio.hunter_v_goodnight1a2
    hu "Alright, Keitaro…"

    show keitaro smile2 at right2
    voice audio.keitaro_v_greeting6b
    k "Good night, Hunter~!"

    scene cg keitaro1_3 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    k "{i}(Whew… That was a really close one.){/i}"
    k "{i}(I could tell from Hunter’s face that he was so nervous about Yoichi and Hiro’s questions…){/i}"
    k "{i}(Thankfully, Natsumi was able to save us back there…){/i}"

    show cg keitaro1_1 with Dissolve(0.25)
    k "{i}(It’s a good idea to update my journal, though!){/i}"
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

    $ label_afterjournal = "day8hunter_afterjournal"
    $ journal_day = 11
    jump journal_start

    label day8hunter_afterjournal:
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

        jump day10_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
