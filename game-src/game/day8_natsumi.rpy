label day8_natsumi:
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
    a "Awesome! This first match should be the swimming race. All participants please head to their respective diving boards! I’ll be overseeing the event from the lifeguard's seat over there!"

    hide aiden_camp
    hide aiden talking1
    with dissolve

    show natsumi_pe at p5_1
    show natsumi angry2 at p5_1
    show hiro_pe at p5_2
    show hiro normal1 at p5_2
    show keitaro_pe at p5_3
    show keitaro surprised1 at p5_3
    show hunter_pe at p5_4
    show hunter normal1 at p5_4
    show yoichi_pe at p5_5
    show yoichi normal1 at p5_5
    with move

    voice audio.keitaro_v_oh3
    k "Oh! That means you’re going first, Natsumi! Are you ready for your race?"

    show natsumi talking3 at p5_1
    voice audio.natsumi_v_pant1a
    n "*huff* *huff*"

    hide keitaro_pe
    hide keitaro surprised1
    show keitaro2_pe at p5_3
    show keitaro2 thinking1 at p5_3
    voice audio.keitaro_v_thinking2
    k "Um… What are you doing, Natsumi…?"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_oh1
    n "Oh, I’m pumping myself up for my race, Keitaro!"
    n "I’m about to do a couple stretches too! I don’t want to get cramps in the middle of the match!"

    show keitaro2 confused1 at p5_3
    voice audio.keitaro_v_surprised6
    k "D-Didn’t you just stretch a minute ago…?"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "Yeah, but I still have to make sure! I don’t want to lose because I was unprepared!"

    hide natsumi_pe
    hide natsumi talking1
    show natsumi2_pe at p5_1
    show natsumi2 thinking2 at p5_1
    voice audio.natsumi_v_thinking2c
    n "If I get cramps, I’ll slow down, and if I slow down, I’ll lose, and if I lose, I might disappoint everyone!"

    hide natsumi2_pe
    hide natsumi2 thinking2
    show natsumi_pe at p5_1
    show natsumi surprised2 at p5_1
    voice audio.natsumi_v_wait2
    n "A-Ah! I almost forgot to adjust my goggles! I have to make sure they're secured tight on my head just right before I swim."
    n "I hope the water isn’t too hot… or too cold! It might affect my performance!"

    hide keitaro2_pe
    hide keitaro2 confused1
    show keitaro_pe at p5_3
    show keitaro worry1 at p5_3
    voice audio.keitaro_v_natsumi4
    k "Natsumi, relax. You shouldn’t be panicking over this kind of stuff."

    show keitaro compassion3 at p5_3
    k "Just do your best, and that'll be enough~"

    hide yoichi_pe
    hide yoichi normal1
    show yoichi2_pe at p5_5
    show yoichi2 angry2 at p5_5
    voice audio.yoichi_v_apology3
    yi "Let him do what he wants, Frogboy. He's weird like that."

    show hunter smile2 at p5_4
    voice audio.hunter_v_confident3
    hu "Natsumi always gets the job done, anyways. I know he’ll win this one for us!"

    play sound whistle
    show natsumi confident1 at p5_1
    voice audio.natsumi_v_agree6a
    n "A-Ah, that’s my cue! I better go get into position!"

    show hiro talking1 at p5_2
    voice audio.hiro_v_alright3
    hi "We’ll be cheering you on from the bench! "

    show natsumi confident1 at p5_1
    voice audio.natsumi_v_relief1
    n "Right! I won’t let you guys down!"

    show hunter talking4 at p5_4
    voice audio.hunter_v_encourage3
    hu "Good luck, Natsumi!"

    hide hiro_pe
    hide hiro talking1
    hide hunter_pe
    hide hunter talking4
    hide yoichi2_pe
    hide yoichi2 angry2
    with dissolve

    show natsumi_pe at left2
    show natsumi normal1 at left2
    show keitaro_pe at right2
    show keitaro thinking2 at right2
    with move

    voice audio.keitaro_v_thinking1
    k "Umm…"

    show natsumi surprised1 at left2
    voice audio.natsumi_v_question1
    n "Hmm? What’s up, Keitaro?"

    $ shuffle_menu()
    $ working = False
    menu:
        n "Hmm? What’s up, Keitaro?{fast}"
        "Can you really do this?":
            $ working = True
            $ score_natsumi -= 2
            show keitaro worry1 at right2
            voice audio.keitaro_v_well1
            k "W-Well, I just wanted to ask... can you really do this, Natsumi? "

            show natsumi confused2 at left2
            voice audio.natsumi_v_question2
            n "What do you mean…?"

            show keitaro worry2 at right2
            voice audio.keitaro_v_apology2
            k "Ah, I'm sorry, Natsumi. It's just, I noticed you might've been overthinking a lot, and... well... "

            show natsumi surprised2 at left2
            voice audio.natsumi_v_surprised1
            n "O-Oh, I'm sorry if it came off that way to you, really! "
        "You better not overthink.":
            $ working = True
            show keitaro talking2 at right2
            voice audio.keitaro_v_oh3
            k "I just kinda wanted to make sure you weren't overthinking for your race."
        "We're all counting on you!":
            $ working = True
            $ score_natsumi += 1
            show keitaro talking1 at right2
            voice audio.keitaro_v_well1
            k "I just wanted to say that we’re all counting on you! "

            show natsumi laugh2 at left2
            voice audio.natsumi_v_gratitude1
            n "Oh! Thank you!! I appreciate it!"

            show keitaro compassion3 at right2
            voice audio.keitaro_v_response3
            k "No problem, Natsumi. Don’t think about anything else but the race, and I’m sure you’ll win it!"
        "I know you've got this.":
            $ working = True
            $ score_natsumi += 2
            show keitaro talking1 at right2
            voice audio.keitaro_v_natsumi1
            k "You got this, Natsumi! We all know you do! "

            show natsumi surprised2 at left2
            voice audio.natsumi_v_surprised1
            n "Oh! Thank you!! I appreciate it!"

            show keitaro grin1 at right2
            voice audio.keitaro_v_laugh6
            k "We’re sure you’ll keep your eyes on the prize and win this first round!"

    show natsumi confident1 at left2
    voice audio.natsumi_v_dontworry1
    n "You don’t need to worry, Keitaro! Once I'm in the water, I'll be a hundred percent focused on winning the race!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_agree5e
    k "Haha! Alright! I believe in you!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide keitaro_pe
    hide keitaro laugh1
    with dissolve

    show natsumi angry3 at left2
    voice audio.natsumi_v_inhale1b
    n "*inhales deeply*"

    play music greatest_memories_sportsfest loop
    show seto_pe at right2
    show seto talking3 at right2
    with dissolve

    voice audio.seto_v_natsumi1
    s "Haha, I knew I’d be going up against you for this race, Natsumi! "

    show natsumi talking1 at left2
    voice audio.natsumi_v_seto2
    n "Oh, Seto!"

    show seto smile1 at right2
    voice audio.seto_v_happy1c
    s "Best of luck to both of us, dude!"

    show natsumi smile2 at left2
    voice audio.natsumi_v_gratitude2
    n "Thank you! Let’s do our best!"

    hide natsumi_pe
    hide natsumi smile2
    hide seto_pe
    hide seto talking4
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

    scene cg natsumi4_1 with fade
    play bgsound crowdcheer loop

    voice audio.hiro_v_amazed2
    hi "Whoa, look at Natsumi go! It’s like watching a pro swimmer go for the gold!"

    voice audio.hunter_v_denial2
    hu "But Seto is right on his tail!"

    voice audio.eduard_v_celebrate8a
    e "I’m gagged! Who knew we had such a swimming wiz on our team?"

    voice audio.taiga_v_impatient2a
    t "He better win this one or else!"

    voice audio.yoichi_v_natsumi8
    yi "OI, Mr. Perfect! You gotta swim faster! Tech-geek’s gaining on you!"

    voice audio.hiro_v_hey2
    hi "Hey, don’t pressure him, Wolfboy! "

    voice audio.yoichi_v_rage3
    yi "Mr. Perfect runs on pressure. I’m actually helping him here!"

    voice audio.hunter_v_worry4c1
    hu "But Natsumi’s really acing this one so far! We’ll get our first win at this rate!"

    voice audio.keitaro_v_rush2
    k "Let’s keep cheering him on, guys! Natsumi’s got this! "

    n "{i}(Wow, I can hear everyone cheering me on from here! I have to pick up my pace and win this for my team!){/i}"

    voice audio.seto_v_surprised6d2
    s "!!!"

    voice audio.eduard_v_panic4
    e "W-Wha-? That stupid blueberry’s swimming like a dolphin! How's that possible?"

    voice audio.taiga_v_rush1a
    t "Seto! What are you doing?! HURRY UP! "

    voice audio.aiden_v_impressed3c
    a "Ohoho~ Looks like there’s no taking Natsumi from his lead. The gap between our two swimmers is only getting bigger and bigger!"
    a "If this keeps up, Team Taiga will have to say goodbye to this round!"

    voice audio.keitaro_v_natsumi5
    k "You're almost there, Natsumi! You can do it!"
    n "{i}(I know you’re counting on me, Keitaro! I won’t let you down!){/i}"

    play sound whistle
    scene cg white with dissolve
    voice audio.aiden_v_celebrate2
    a "And we have a winner! "

    voice audio.aiden_v_celebrate3b
    a "Congratulations to Natsumi Hamasaki of Team Keitaro for winning the first round!"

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

    show natsumi_pe_wet at center
    show natsumi sigh1 at center
    voice audio.natsumi_v_pant1b
    n "*pant* *pant*"

    show natsumi_pe_wet at left2
    show natsumi surprised1 at left2
    with move

    show keitaro_pe at right2
    show keitaro excited2 at right2
    with moveinright

    voice audio.keitaro_v_celebrate1
    k "Natsumi! You did it! "

    show natsumi surprised3 at left2
    voice audio.natsumi_v_panic1
    n "Ah, Keitaro…!"

    show natsumi_pe_wet at p5_1
    show natsumi surprised3 at p5_1
    show keitaro_pe at p5_2
    show keitaro excited2 at p5_2
    with move

    show yoichi_pe at p5_3
    show yoichi talking2 at p5_3
    show hiro_pe at p5_4
    show hiro grin1 at p5_4
    show hunter_pe at p5_5
    show hunter smile1 at p5_5
    with moveinright

    voice audio.yoichi_v_celebrate2
    yi "Way to go, Mr. Perfect! You kicked Tech-geek’s butt!"

    show hunter amazed2 at p5_5
    voice audio.hunter_v_agree4c1
    hu "Yeah! I still can’t believe we won the first round!"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_natsumi1
    k "Natsumi, that was incredible. I don't think I've ever seen anyone swim that fast!"

    show hiro laugh1 at p5_4
    voice audio.hiro_v_laugh1
    hi "Haha! For a second, I thought you were a fish, Natsumi!"

    show natsumi compassion1 at p5_1
    voice audio.natsumi_v_aww1
    n "Aww, stop it, guys! I wouldn’t have won if it weren’t for you all cheering me on!"

    show yoichi laugh1 at p5_3
    voice audio.yoichi_v_happy1
    yi "Haha! You probably only won because we were yelling at you like crazy!"

    show hunter talking1 at p5_5
    voice audio.hunter_v_conjunction4d1
    hu "Well, I guess that really helped Natsumi one way or another."

    hide natsumi_pe_wet
    hide natsumi compassion1
    show natsumi2_pe_wet at p5_1
    show natsumi2 talking1 at p5_1
    voice audio.natsumi_v_gratitude3
    n "It did! Thank you, everyone! I'm just happy I got the opportunity to help us win!"

    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_but3
    n "But the next round’s going to start soon! Let’s try to get as many points as we can and show the scoutmasters just how great our teamwork is!"

    show hunter thinking2 at p5_5
    voice audio.hunter_v_thinking1
    hu "I hope it’s possible. The rest of the competition looks tough! "

    show yoichi playful1 at p5_3
    voice audio.yoichi_v_hah1
    yi "Hah! What do you mean tough? Our next matches are with Spaghetti-boy, Four-eyes, and Snowball!"

    show yoichi talking1 at p5_3
    voice audio.yoichi_v_conjunction1a1
    yi "Besides that red-headed twerp, who else am I supposed to look out for exactly?"

    hide natsumi2_pe_wet
    hide natsumi2 talking2
    show natsumi_pe_wet at p5_1
    show natsumi angry1 at p5_1
    voice audio.natsumi_v_yoichi2
    n "Don’t say that, Yoichi! You should never underestimate your opponent!"

    show hunter talking2 at p5_5
    voice audio.hunter_v_agree4c1
    hu "Yeah… Eduard, Taiga, Lee and Felix look pretty pumped up after that first loss. I’m not sure they’ll let any of the other matches go so easily."

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree5d
    k "Then let’s just do our best and follow Natsumi’s lead on this one!"
    k "We already won the first round! Like Natsumi said, let’s just keep winning from here!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "Yeah, Keitaro’s right! We have to do our best not to let the scoutmasters or our team leader down!"

    voice audio.aiden_v_ready1d
    a "Participants of the next race, please take your positions! It’s now time for the second race!"

    show yoichi playful1 at p5_3
    voice audio.yoichi_v_hah1
    yi "Hah! My turn! Lemme show you guys how it’s done!"

    show hiro angry1 at p5_4
    voice audio.hiro_v_hmph2
    hi "You better not screw this up, Wolfboy!"


    $ persistent.sx_unlocked.append("Sportsfest")

    scene bg_yoichifx with fade
    show fx5_sportsfest_yoichi at fx_pos with dissolve
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}Yoichi had a really solid lead against Eduard in his monkey bar race!{/i}"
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
    k "{i}With the opposing team ahead, Hiro and Yoichi finally stopped bickering, embarrassed for losing the team's points.{/i}"
    k "{i}Natsumi talked with Hunter since he was feeling really pressured after Hiro and Yoichi lost and it was up to him.{/i}"

    scene bg_hunterfx with fade
    show fx5_sportsfest_hunter at fx_pos with dissolve
    k "{i}Hunter was really nervous about his race. It seemed like just seeing how high the wall was made him freeze in place.{/i}"
    k "{i}It seemed like Hunter was evenly matched with Felix, who was just as nervous as him, though.{/i}"
    k "{i}Knowing Hunter needed our support, we cheered him on until he managed to climb past Felix and finished the race first!{/i}"
    k "{i}When Hunter got back on the bench, everyone gave him a pat on the back for a job well done! {/i}"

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
    play music summer_beetle_slow loop

    show keitaro_pe at right2
    show keitaro sad1 at right2
    k "..."

    show natsumi_pe_wet at left
    show natsumi talking4 at left
    with dissolve

    play music summer_beetle loop
    voice audio.natsumi_v_keitaro1
    n "Keitaro!"

    show natsumi_pe_wet at left2
    show natsumi talking4 at left2
    with move

    show keitaro talking2 at right2
    voice audio.keitaro_v_natsumi6
    k "Oh hey, Natsumi! "

    show natsumi talking2 at left2
    voice audio.natsumi_v_thinking1
    n "Seems like everyone’s counting on you to win this last round for us now."

    hide keitaro_pe
    hide keitaro talking2
    show keitaro2_pe at right2
    show keitaro2 sad1 at right2
    voice audio.keitaro_v_agree4a
    k "Y-Yeah…"

    show natsumi shy2 at left2
    voice audio.natsumi_v_apology2
    n "I’m sorry Hiro and Yoichi weren’t able to stop bickering in time for their matches. They should have focused more. "

    show keitaro2 compassion1 at right2
    voice audio.keitaro_v_well1
    k "Well, at least Hunter managed to pull through in his race! I’m really glad he found the courage to climb so high!"

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh1
    n "Haha, I know what you mean, Keitaro. But if Hunter and I could win our races, so can you!"
    n "I know we can impress the scoutmasters by winning today. And you’re our best chance of doing just that!"

    show natsumi grin3 at left2
    voice audio.natsumi_v_encourage1
    n "I believe in you! Do your best and we all know you'll win this one for all of us!"

    hide keitaro2_pe
    hide keitaro2 compassion1
    show keitaro_pe at right2
    show keitaro compassion3 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah… thank you for that!"

    play sound whistle
    a "Players for the final match, get into position!"

    show natsumi surprised2 at left2
    voice audio.natsumi_v_surprised1
    n "Oh! It looks like they're calling you to get ready... I'll get back to the sidelines to cheer you on!"
    n "Good luck!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide natsumi_pe_wet
    hide natsumi surprised2
    with dissolve

    show keitaro_pe at center
    show keitaro thinking2 at center
    with move

    k "{i}(I knew Natsumi was really trying to encourage me just now…){/i}"
    k "{i}(But at the same time, I feel like he was just as worried as I was about winning this race so we could impress the scoutmasters like we planned.){/i}"
    k "{i}(And having to make that bet with Taiga... I really should take responsibility and take back a win for the team.){/i}"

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

    scene cg climbn1
    voice audio.natsumi_vsn1_line1
    n "Keitaro!"

    voice audio.keitaro_vsn1_line1
    k "N-Natsumi?!"

    voice audio.natsumi_vsn1_line2
    n "Give it your all! We’re counting on you!"

    k "{i}(Natsumi’s cheering for me!){/i}"

    show cg climbn2 with Dissolve(0.25)
    k "{i}(Ever since I arrived at Camp Buddy, I've always seen Natsumi as a good leader to everyone. He’s taught me so much ever since the moment I met him.){/i}"

    k "{i}(I’ve never known anyone who was as kind, understanding, and hardworking as him.){/i}"

    k "{i}(And I know I can count on someone like him no matter what happens.){/i}"

    show cg climbn3 with Dissolve(0.25)
    k "{i}(That’s why I've gotta to do my best and show Natsumi that he can count on me too!){/i}"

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
    voice audio.keitaro_v_relief4
    k "*pant* *pant*"

    show keitaro panic1 at center
    voice audio.keitaro_v_amazed4
    k "I… I can’t believe it… We really won…"

    show keitaro_pe at right2
    show keitaro panic1 at right2
    show keitaro_sweat1 at right2
    with move

    show natsumi_pe_wet at left2
    show natsumi amazed1 at left2
    with moveinleft

    voice audio.natsumi_v_celebrate1
    n "Keitaro, you did it! We won!"

    show keitaro surprised1 at right2
    hide keitaro_sweat1
    voice audio.keitaro_v_natsumi1
    k "Natsumi! "

    show natsumi_pe_wet at center
    show natsumi smile1 at center
    with move

    n "*hugs tight* "

    hide keitaro_pe
    hide keitaro surprised1
    show keitaro_pe_blush2 at right2
    show keitaro panic2 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah…!"

    show natsumi_pe_wet at left2
    show natsumi talking1 at left2
    with move

    voice audio.natsumi_v_amazed1
    n "You did absolutely amazing! We won the sportsfest!"
    n "Because of this, we can change our scoutmasters' minds and prove how well we can all work together!"

    hide keitaro_pe_blush2
    hide keitaro panic2
    show keitaro_pe at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_gratitude1
    k "Thank you for cheering me on like that! It really helped me get to the goal!"

    voice audio.hiro_v_keitaro1
    hi "Keitaro!"

    show natsumi_pe_wet at p5_2
    show natsumi grin1 at p5_2
    show keitaro_pe at p5_3
    show keitaro smile2 at p5_3
    with move

    show hunter_pe at p5_1
    show hunter laugh1 at p5_1
    with moveinleft

    show hiro_pe at p5_4
    show hiro grin1 at p5_4
    show yoichi_pe at p5_5
    show yoichi grin1 at p5_5
    with moveinright

    voice audio.hiro_v_laugh1
    hi "You were awesome out there!"

    voice audio.yoichi_v_hah1
    yi "Yeah! You totally kicked that twerp's butt!"

    show hunter laugh2 at p5_1
    voice audio.hunter_v_amazed3
    hu "We really won! I can't believe it!"

    show hunter laugh1 at p5_1
    voice audio.hunter_v_laugh2
    hu "I was so nervous we were going to lose because of those two points we lost."

    show hiro panic2 at p5_4
    voice audio.hiro_v_hey3
    hi "Hey! It's not my fault! Wolfboy here distracted me by calling me a bunch of names when I was so close to the finish line!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_rage2
    yi "Shut up, Torch-head! I lost my race ‘cuz you couldn’t keep your mouth shut either!"

    show natsumi sigh1 at p5_2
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

    show keitaro compassion3 at p5_3

    k "It’s alright, guys! We did have a great head start, thanks to Natsumi! "

    show natsumi compassion1 at p5_2
    voice audio.natsumi_v_aww1
    n "Aww, it’s nothing, guys! After all, every one of us did our best! That’s how we really won. "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.taiga_v_angry1b
    t "This is all your fault!!!"

    play music foolish_trio loop
    hide keitaro_pe
    hide keitaro normal1
    hide hiro2_pe
    hide hiro2 sad4
    hide hunter_pe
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

    hide natsumi2_pe_wet
    hide natsumi2 talking4
    show natsumi_pe_wet at p5_1
    show natsumi talking4 at p5_1
    voice audio.natsumi_v_guys1a
    n "Yoichi, Hiro! You can start helping out with cleanup by sweeping around the different obstacles."

    show yoichi2 angry1 at p5_2
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh. Gimme one good reason I should listen to you, Mr. Perfect. "

    hide natsumi_pe_wet
    hide natsumi talking4
    show natsumi2_pe_wet at p5_1
    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_unsure1
    n "Well... I don't know about you, Yoichi... but I did win my match, after all."

    show hiro playful1 at p5_4
    voice audio.hiro_v_scheming1
    hi "Oooh. Burn~!"

    hide yoichi2_pe
    hide yoichi2 angry1
    show yoichi_pe at p5_2
    show yoichi angry1 at p5_2
    voice audio.yoichi_v_rage3
    yi "Shut up, Torch-head. You lost yours too."

    hide hiro_pe
    hide hiro playful1
    show hiro2_pe at p5_4
    show hiro2 pout1 at p5_4
    voice audio.hiro_v_playful1b
    hi "Oh… right…"

    show hiro2 talking1 at p5_4
    voice audio.hiro_v_natsumi1
    hi "Natsumi, can’t we have the loser team do all the cleanup instead?"

    show hunter2 thinking2 at p5_3
    voice audio.hunter_v_doubt2
    hu "Umm, every other team is helping out with the cleanup too, guys… I think we should go and do our part as well…"

    hide yoichi_pe
    hide yoichi angry1
    show yoichi2_pe at p5_2
    show yoichi2 talking4 at p5_2
    voice audio.yoichi_v_disagree3
    yi "Nope. I’m outta here! "

    hide yoichi2_pe
    hide yoichi2 talking4
    with dissolve

    hide hiro2_pe
    hide hiro2 talking1
    show hiro_pe at p5_4
    show hiro angry2 at p5_4
    voice audio.hiro_v_hey2
    hi "H-Hey! Wolfboy, don’t you bail on us now! "

    hide hiro_pe
    hide hiro angry2
    with dissolve

    show natsumi2_pe_wet at left
    show natsumi2 sigh1 at left
    show hunter2_pe at center
    show hunter2 normal1 at center
    show keitaro_pe at right
    show keitaro normal1 at right
    with move

    voice audio.natsumi_v_sigh3
    n "*sigh* I suppose I should have expected something like this to happen. "

    hide hunter2_pe
    hide hunter2 normal1
    show hunter_pe at center
    show hunter thinking2 at center
    voice audio.hunter_v_thinking2
    hu "Maybe I can convince them to help with chores once I catch up to them, Natsumi…!"

    hide natsumi2_pe_wet
    hide natsumi2 sigh1
    show natsumi_pe_wet at left
    show natsumi confused2 at left
    voice audio.natsumi_v_unsure3
    n "Oh, are you sure, Hunter? "

    show hunter laugh1 at center
    voice audio.hunter_v_agree4b2
    hu "Haha yes, I think I can handle that much!"

    show natsumi talking1 at left
    voice audio.natsumi_v_agree5a
    n "O-Okay then…! Good luck! We’ll be here getting started on our chores!"

    hide hunter_pe
    hide hunter laugh1
    with dissolve

    show natsumi_pe_wet at left2
    show natsumi talking1 at left2
    show keitaro_pe at right2
    show keitaro normal1 at right2
    with move

    hide natsumi_pe_wet
    hide natsumi talking1
    show natsumi2_pe_wet at left2
    show natsumi2 sigh1 at left2
    voice audio.natsumi_v_sigh1
    n "*sigh* Yoichi is just so hard-headed, I think Hiro's starting to catch his stubbornness as well."
    n "I wonder how Hunter is even going to get them back here."

    show keitaro thinking2 at right2
    voice audio.keitaro_v_well1
    k "Well, after seeing how Hunter won his race, maybe we can count on him to make those two do some chores too!"

    hide natsumi2_pe_wet
    hide natsumi2 sigh1
    show natsumi_pe_wet at left2
    show natsumi laugh2 at left2
    voice audio.natsumi_v_laugh1
    n "Haha, I guess you’re right. "

    show natsumi surprised2 at left2
    voice audio.natsumi_v_surprised1
    n "Oh! And speaking of winning, congratulations again on the rope-climbing match, Keitaro! I knew you could do it!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh1
    k "Haha, well, you guys were counting on me! I couldn't just let all of you down."

    show natsumi_pe_wet at center
    show natsumi normal1 at center
    show keitaro_pe at right
    show keitaro normal1 at right
    with move

    show yoshinori_camp at left
    show yoshinori talking1 at left
    with dissolve

    voice audio.yoshinori_v_celebrate2
    yo "Well, look what we have here~ The winners of the swimming race and the rope-climbing competition! Congratulations, you two!"

    show natsumi smile2 at center
    voice audio.natsumi_v_gratitude2
    n "Thank you, Scoutmaster Yoshi!"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_keitaro1
    yo "Ah, Keitaro! I wanted to thank you formally for your idea to hold another sportsfest this year! I can tell our president was relieved by how it all turned out."

    show keitaro surprised1 at right
    voice audio.keitaro_v_oh3
    k "Ah, you don’t have to thank me, Scoutmaster Yoshi! The reason everything went so well was because of your dedication, sir!"

    show yoshinori laugh2 at left
    voice audio.yoshinori_v_laugh1
    yo "Hahaha! Why thank you so much! "

    show yoshinori talking1 at left
    voice audio.yoshinori_v_conjunction7e
    yo "Anyway, I’m really sorry if Yuri insisted that all of you scouts assist with the cleanup. If she'd only let me. I would’ve taken care of this myself."

    show natsumi talking1 at center
    voice audio.natsumi_v_response1
    n "That’s no problem at all, Scoutmaster Yoshi! We know just how much you worked to make this festival possible. It’s only fair we do our part as well!"
    n "In fact, I can get started by picking up the litter around the pool area. And oh! If you want, sir, I can even drain the pool itself while I’m at it!"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_compliment1a
    yo "That’d be great, Natsumi! I didn’t think anyone would volunteer to do such a grueling task!"

    show natsumi talking1 at center
    voice audio.natsumi_v_relief1
    n "Don’t worry, sir! You can count on me! I’ll get on it right away! "

    show yoshinori_camp at p4_2
    show yoshinori normal1 at p4_2
    show natsumi_pe_wet at p4_3
    show natsumi normal1 at p4_3
    show keitaro_pe at p4_4
    show keitaro normal1 at p4_4
    with move

    show aiden_camp at p4_1
    show aiden talking2 at p4_1
    with dissolve

    voice audio.aiden_v_yoshinori1
    a "There you are, Yoshi! Gramps is looking for ya!"

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_surprised4a
    yo "Oh, does he need me for something?"

    show aiden talking1 at p4_1
    voice audio.aiden_v_agree1a
    a "Yep! He told me to prep for a meeting after tonight’s dinner service!"

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_agree2a
    yo "Ah, of course! I’ll get the office area ready."
    yo "Now, if you’ll excuse me scouts, I’ll go ahead now! Good luck with the cleanup!"

    show natsumi talking4 at p4_3
    voice audio.natsumi_v_agree7a
    n "Yes, sir! "

    hide yoshinori_camp
    hide yoshinori talking1
    hide aiden_camp
    hide aiden talking1
    with dissolve

    show natsumi_pe_wet at left2
    show natsumi normal1 at left2
    show keitaro_pe at right2
    show keitaro talking2 at right2
    with move

    voice audio.keitaro_v_natsumi10
    k "Natsumi? If you’d like, I can help you out with the cleanup."

    show natsumi talking2 at left2
    voice audio.natsumi_v_unsure3
    n "Oh! Are you sure, Keitaro? Pool cleaning is a lot of work!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree2
    k "Exactly my point. I don’t think you can handle all these chores on your own... Especially after how worn out you are from the competition today."

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking1
    k "A-And… You’re still soaked from your swimming race too! Maybe you should change into something dry before we start cleaning up?"

    show natsumi talking1 at left2
    voice audio.natsumi_v_compassion6c1
    n "Don’t worry about this! I'll be dirty by the end of clean up, anyway. Besides, I'll just get wet again anyway once we wash the pool!"

    show natsumi talking1 at left2
    voice audio.natsumi_v_gratitude2
    n "Thanks for looking out for me though, Keitaro! I really appreciate your offer!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_response2
    k "No problem, Natsumi! Happy to help you anytime!"

    show natsumi talking2 at left2
    voice audio.natsumi_v_impatient3
    n "Now, let’s get started so we can finish it before the sun completely sets!"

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
    k "I can’t believe we managed to drain and clean up the whole thing! "

    show keitaro_pe at right2
    show keitaro normal2 at right2
    with move

    show natsumi_pe_wet at left2
    show natsumi relief5 at left2
    with dissolve

    voice audio.natsumi_v_relief2
    n "Phew! There we go! "

    hide keitaro_pe
    hide keitaro normal2
    show keitaro2_pe at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking2
    k "Umm… N-Natsumi? "
    k "What are those rags for?"

    hide natsumi_pe_wet
    hide natsumi relief5
    show natsumi2_pe_wet at left2
    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_unsure1
    n "Ah, well… I noticed the pool tiles weren’t really shiny enough after just scrubbing them with soap and water. "
    n "So, I figured I’d dry them by manually wiping each tile and make them look brand new!"

    hide keitaro2_pe
    hide keitaro2 thinking1
    show keitaro_pe at right2
    show keitaro confused1 at right2
    voice audio.keitaro_v_natsumi3
    k "I-Isn’t that a little too much?"
    k "You’re really putting a lot of extra effort into this, and that’s not to mention how tiring what you’re about to do is… "

    hide natsumi2_pe_wet
    hide natsumi2 thinking1
    show natsumi_pe_wet at left2
    show natsumi confident1 at left2
    voice audio.natsumi_v_dontworry1
    n "No worries. I really am used to working with chores like these, Keitaro!"
    n "Besides, it’s not like there aren’t any other scouts who’d volunteer to do this. That’s why the scoutmasters are always counting on me!"

    show natsumi talking3 at left2
    voice audio.natsumi_v_theresmore2
    n "And when the scoutmasters count on me, I make sure to go beyond their expectations and get it done, rain or shine!"

    show keitaro normal2 at right2
    voice audio.keitaro_v_agree5a
    k "Alright… As long as you’re not pushing yourself too much."

    show natsumi talking1 at left2
    voice audio.natsumi_v_agree4a
    n "Of course! Don’t worry about me!"
    n "Now, let me just get this wiping done and we can get on with the next task!"

    show natsumi_pe_wet at left
    show natsumi normal1 at left
    with move

    play sound scrub
    n "*scrub scrub*"

    play sound scrub
    show natsumi serious1 at left
    show natsumi_sweat1 at left
    n "*scrub scrub*"

    hide natsumi_pe_wet
    hide natsumi serious1
    hide natsumi_sweat1
    show natsumi2_pe_wet at left
    show natsumi2 confused1 at left
    show natsumi_sweat2 at left
    n "..."

    show natsumi2 tired1 at left
    voice audio.natsumi_v_exhale1b
    n "Uhn… "

    show keitaro_pe at left2
    show keitaro worry1 at left2
    with move

    voice audio.keitaro_v_natsumi5
    k "N-Natsumi! A-Are you alright…?"

    show natsumi2 compassion1 at left
    voice audio.natsumi_v_itsalright1
    n "I-I’m fine… I just got a bit dizzy for some reason…"

    hide keitaro_pe
    hide keitaro worry1
    show keitaro2_pe at left2
    show keitaro2 confused2 at left2
    voice audio.keitaro_v_agree5b
    k "Okay, that’s enough cleaning for today. Drop that rag and relax for a minute."
    k "You did too much. Anyone can see how exhausted you are. "

    hide keitaro2_pe
    hide keitaro2 confused2
    show keitaro_pe at left2
    show keitaro worry1 at left2
    voice audio.keitaro_v_well2
    k "And besides, you’ve already drained and cleaned up the pool like Scoutmaster Yoshi asked."

    show natsumi2 shy1 at left
    voice audio.natsumi_v_but4
    n "Oh, I see. But…"

    show keitaro angry2 at left2
    voice audio.keitaro_v_hmph1
    k "No buts! Please listen to me and just relax~ You’ve already done your part!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_rush2
    k "Now, come with me, so you can rest a little bit over here."

    show natsumi2 talking4 at left
    voice audio.natsumi_v_agree5a
    n "A-Alright…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade

    scene bg_campfence_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show keitaro2_pe at left2
    show keitaro2 normal2 at left2
    show natsumi2_pe_wet at right2
    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_thinking2a
    n "Umm…"
    n "So, I just stand here…? And breathe?"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_natsumi4
    k "Hngh… Natsumi…"

    show keitaro2 sigh2 at left2
    voice audio.keitaro_v_sigh5
    k "I can’t believe you don’t know how to relax."

    hide keitaro2_pe
    hide keitaro2 sigh2
    show keitaro_pe at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_rush3b
    k "Come on. Just chill with me for a bit! We can talk, take in some fresh air. You know, let off some steam!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "You almost look like you’re overheating, haha!"

    show natsumi2 thinking2 at right2
    voice audio.natsumi_v_thinking3a
    n "I… I guess you’re right… "

    show natsumi2 talking3 at right2
    voice audio.natsumi_v_inhale1a
    n "*inhales deeply*"

    show natsumi2 sigh1 at right2
    voice audio.natsumi_v_exhale1a
    n "*exhales*"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "You know… I think you might be the most hardworking person I’ve ever met."

    show natsumi2 awkward1 at right2
    voice audio.natsumi_v_apology2a
    n "Oh, umm, I’m sorry…! Is that weird, Keitaro?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_disagree3c
    k "N-No! Not at all! "

    if nature_natsumi == True:
        hide keitaro_pe
        hide keitaro talking2
        show keitaro2_pe at left2
        show keitaro2 thinking1 at left2
        voice audio.keitaro_v_thinking5a
        k "It just reminded me of that time we did an activity outdoors. You even went as far as sorting out the trash…"

        hide natsumi2_pe_wet
        hide natsumi2 awkward1
        show natsumi_pe_wet at right2
        show natsumi surprised2 at right2
        voice audio.natsumi_v_surprised1
        n "Oh! That! Come to think of it, that was kind of embarrassing to see."

        show keitaro2 talking3 at left2
        voice audio.keitaro_v_compassion7
        k "Well, I understand that you wanna make things as perfect as you can, but sometimes things really can go out of hand."
        k "There were times I thought you might be working yourself sick. Or getting yourself so stressed with normal everyday stuff…"

        show keitaro2 worry1 at left2
        voice audio.keitaro_v_natsumi3
        k "You’ve gotta take care of your health too…"

        hide natsumi_pe_wet
        hide natsumi surprised2
        show natsumi2_pe_wet at right2
        show natsumi2 sad2 at right2
        voice audio.natsumi_v_keitaro5
        n "You’re totally right about that, Keitaro…"
        n "It’s just, whenever I get a chance to prove to the scoutmasters how much they can count on me, I really can’t control myself."

        show keitaro2 worry1 at left2
        voice audio.keitaro_v_well2
        k "I don’t think you need to prove anything anymore. Everyone here at camp already thinks of you as the most dependable and diligent scout."
        k "Especially Scoutmaster Yoshi! He thinks really highly of you already! Every time he asks you to do something, you always go above and beyond what he wants."
    if nature_natsumi == False:
        hide keitaro_pe
        hide keitaro talking2
        show keitaro2_pe at left2
        show keitaro2 thinking1 at left2
        voice audio.keitaro_v_thinking5a
        k "I’m curious, though… Why do you work so hard?"

        show keitaro2 talking3 at left2
        voice audio.keitaro_v_well1
        k "I noticed that you usually try to make things as perfect as possible."

        hide natsumi2_pe_wet
        hide natsumi2 awkward1
        show natsumi_pe_wet at right2
        show natsumi surprised2 at right2
        voice audio.natsumi_v_surprised1
        n "Ah! It’s expected I perform my tasks with minimal mistakes!"

        hide natsumi_pe_wet
        hide natsumi surprised2
        show natsumi2_pe_wet at right2
        show natsumi2 talking2 at right2
        voice audio.natsumi_v_unsure1
        n "I can’t let Scoutmaster Yoshi down; especially because he always calls me the ‘best’ in front of everyone. "

        show natsumi2 thinking1 at right2
        voice audio.natsumi_v_conjunction2
        n "The scoutmasters expect great things from me."
        n "That’s why I have to do my best at all times and set a perfect example for the other scouts to follow!"

        show keitaro2 confused3 at left2
        voice audio.keitaro_v_surprised6
        k "Aren’t you stressed by all the pressure? "

        hide natsumi2_pe_wet
        hide natsumi2 thinking1
        show natsumi_pe_wet at right2
        show natsumi talking1 at right2
        voice audio.natsumi_v_dontworry1
        n "Oh, don’t worry about me! I can handle it!"
        n "It’s the least I can do for the recognition the scoutmasters have given me!"

        show natsumi laugh1 at right2
        voice audio.natsumi_v_laugh1
        n "It feels so rewarding to be praised for the good things that I do!"
        n "And what’s more is, I get to be useful to everyone! That’s a huge fulfilment on my part! "

        show keitaro2 talking2 at left2
        voice audio.keitaro_v_but1
        k "But you don’t have to be so strict on yourself."
        k "You need to take care of yourself too..."

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "Because the way I see things, you’re just exhausting yourself from trying too hard and doing too much."
    k "Just look at your feet, still fidgeting! I’m sure you’re just itching to do work, right now."

    hide natsumi2_pe_wet
    hide natsumi2 sad2
    show natsumi_pe_wet at right2
    show natsumi shy2 at right2
    voice audio.natsumi_v_surprised2
    n "O-Oh, I even didn’t notice I was doing that…!"

    show natsumi thinking1 at right2
    voice audio.natsumi_v_but1
    n "But you’re right, though… Whenever I’m just sitting still, I always feel like I should be doing a lot more by moving around!"

    hide keitaro2_pe
    hide keitaro2 thinking1
    show keitaro_pe at left2
    show keitaro thinking2 at left2
    voice audio.keitaro_v_unsure3
    k "Maybe you shouldn’t think of taking a break or chilling as unproductive."
    k "Taking little moments to relax can actually give you the energy you need for whatever you need to do next!"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking4a
    k "It's what I do whenever I feel like the work is too much."

    show natsumi talking4 at right2
    voice audio.natsumi_v_thinking3a
    n "Hmm… What do you usually do to blow off steam, Keitaro?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "Well, usually I just take some time to be alone and have a little privacy for myself."

    show natsumi talking2 at right2
    voice audio.natsumi_v_isee2
    n "Ah, I see! Hunter told me about it actually when you suddenly left our group shower the other day!"

    hide keitaro_pe
    hide keitaro talking2
    show keitaro_pe_blush1 at left2
    show keitaro panic2 at left2
    voice audio.keitaro_v_surprised7
    k "E-Eh?! Y-You guys talked about ‘that’?!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree3a
    n "Yeah! Hiro and Yoichi kept joking about it too!"

    show keitaro worry2 at left2
    k "{i}(Oh no! Don’t tell me everyone actually found out what I did back there in the showers?!){/i}"

    hide natsumi_pe_wet
    hide natsumi talking1
    show natsumi2_pe_wet at right2
    show natsumi2 laugh2 at right2
    voice audio.natsumi_v_laugh2
    n "They were talking and laughing about random stuff like ‘shower babies’ and ‘morning milk.' I really couldn’t get what was so funny. "
    n "Good thing Hunter was there to tell me that was how you and a lot of other guys 'relax.'"

    hide keitaro_pe_blush1
    hide keitaro worry2
    show keitaro2_pe_blush1 at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking1
    k "U-Umm… "

    hide natsumi2_pe_wet
    hide natsumi2 laugh2
    show natsumi_pe_wet at right2
    show natsumi talking4 at right2
    voice audio.natsumi_v_confused1b
    n "Did I get it wrong?"

    show keitaro2 shy1 at left2
    voice audio.keitaro_v_well2
    k "Ah, well… It’s true that you’ll feel a lot more relaxed after doing ‘that’…"
    k "B-But why are we talking about this again?"

    show natsumi thinking1 at right2
    voice audio.natsumi_v_conjunction2
    n "I was just wondering… "

    show natsumi smile1 at right2
    voice audio.natsumi_v_request3
    n "…Do you think we could try it together now?"

    hide keitaro2_pe_blush1
    hide keitaro2 shy1
    show keitaro_pe_blush2 at left2
    show keitaro panic2 at left2
    voice audio.keitaro_v_panic2
    k "WAH!" with vpunch

    show keitaro worry2 at left2
    k "{i}(Oh no... Is Natsumi really saying what I think he's saying?){/i}"
    k "{i}(I never thought I’d hear something like this from anyone… especially not from someone like Natsumi!){/i}"
    k "{i}(But come to think of it… I've been looking at his wet shirt for almost an hour now. I can barely resist him at this point.){/i}"

    show keitaro worry2 at left2
    k "{i}(Is this really happening? Am I really gonna do ‘it’ with Natsumi?!){/i}"

    hide natsumi_pe_wet
    hide natsumi smile1
    show natsumi2_pe_wet at right2
    show natsumi2 confused2 at right2
    voice audio.natsumi_v_keitaroalright1
    n "Umm… Keitaro? Are you alright?"

    show keitaro surprised1 at left2
    show keitaro_sweat1 at left2
    k "O-Oh, yeah! I am…! "

    hide keitaro_pe_blush2
    hide keitaro surprised1
    show keitaro_sweat1
    show keitaro2_pe_blush1 at left2
    show keitaro2 thinking1 at left2
    show keitaro_sweat2 at left2
    voice audio.keitaro_v_thinking5a
    k "About what you were asking…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "About what you were asking…{fast}"
        "I think you had the wrong idea.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 thinking2 at left2
            voice audio.keitaro_v_thinking2
            k "I think you got the wrong idea, Natsumi… "

            show natsumi2 sad2 at right2
            voice audio.natsumi_v_apology2a
            n "Ah… I’m sorry. I really was just curious. That’s all…"
            n "I’m sorry if I seemed like I was forcing you to do it with me."

            hide keitaro2_pe_blush1
            hide keitaro2 thinking2
            hide keitaro_sweat2
            show keitaro_pe_blush1 at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh! I didn’t mean anything like that, Natsumi…!"

            show keitaro_pe_blush1 at center
            show keitaro talking1 at center
            with move

            voice audio.keitaro_v_rush1
            k "O-Of course, we can do it now…!"
        "Do you know what exactly 'it' is?":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 thinking2 at left2
            voice audio.keitaro_v_thinking2
            k "Do you know what exactly ‘it’ is?"

            show natsumi2 sad2 at right2
            voice audio.natsumi_v_apology2a
            n "Ah, I'm sorry, Keitaro. Am I being too pushy?"
            n "We don't have to do anything you don't want to."

            hide keitaro2_pe_blush1
            hide keitaro2 thinking2
            hide keitaro_sweat2
            show keitaro_pe_blush1 at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh! I didn’t mean anything like that, Natsumi…!"

            show keitaro_pe_blush1 at center
            show keitaro talking1 at center
            with move

            voice audio.keitaro_v_rush1
            k "O-Of course, we can do it now…!"
        "Are you sure you want to?":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 thinking3 at left2
            voice audio.keitaro_v_unsure4b
            k "Are you sure you want to, Natsumi…?"

            hide natsumi2_pe_wet
            hide natsumi2 confused2
            show natsumi_pe_wet at right2
            show natsumi talking1 at right2
            voice audio.natsumi_v_agree4a
            n "Of course, Keitaro! I'd love to do it with you!"

            hide keitaro2_pe_blush1
            hide keitaro2 thinking3
            hide keitaro_sweat2
            show keitaro_pe_blush1 at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_agree5c
            k "A-Alright then…"

            show keitaro_pe_blush1 at center
            show keitaro playful1 at center
            with move

            k "H-Here. Let's start right now..."
        "I'd like to do 'it' with you.":
            $ working = True
            $ score_natsumi += 2
            show keitaro2 thinking3 at left2
            voice audio.keitaro_v_unsure4b
            k "I’d like to do ‘it’ with you as long as you don’t mind, Natsumi."

            hide natsumi2_pe_wet
            hide natsumi2 confused2
            show natsumi_pe_wet at right2
            show natsumi talking1 at right2
            voice audio.natsumi_v_agree4a
            n "Of course, Keitaro! I really want to do it with you too!"

            hide keitaro2_pe_blush1
            hide keitaro2 thinking3
            hide keitaro_sweat2
            show keitaro_pe_blush1 at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_agree5c
            k "A-Alright then…"

            show keitaro_pe_blush1 at center
            show keitaro playful1 at center
            with move

            k "H-Here. Let's start right now..."
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I glanced around to make sure no one was nearby to notice what Natsumi and I were about to do.{/i}"
    k "{i}Slowly getting on my knees, I placed my fingers around Natsumi’s shorts...{/i}"
    k "{i}Without wasting another second, I pulled down his shorts and saw what I never thought I’d see from Natsumi before.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade

    scene cg black with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop
    jump day8_natsumi_1

label day8_natsumiaftersx:

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Natsumi suddenly pulled his shorts up and used his shirt to wipe my face clean of his cum.{/i}"
    k "{i}He seemed really panicky after he realized he'd made a little mess after what we just did.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade

    scene bg_campfence_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show keitaro_pe at left3
    show keitaro normal1 at left3
    show natsumi_pe_wet at right3
    show natsumi talking1 at right3
    voice audio.natsumi_v_therewego1
    n "Ah…! There we go! All clean!"

    show keitaro compassion1 at left3
    voice audio.keitaro_v_but2
    k "B-But now, it’s all over your shirt, Natsumi…"

    show natsumi talking4 at right3
    voice audio.natsumi_v_compassion6a
    n "It’s okay, Keitaro! I’m already soaked anyway! I can always wash this sticky stuff away!"

    hide natsumi_pe_wet
    hide natsumi talking4
    show natsumi_pe_wet_blush1 at right3
    show natsumi sad2 at right3
    voice audio.natsumi_v_apology2
    n "I’m so sorry, though! I didn’t mean to make a mess like that…"
    n "This is so embarrassing…"

    hide keitaro_pe
    hide keitaro compassion1
    show keitaro2_pe at left3
    show keitaro2 compassion3 at left3
    voice audio.keitaro_v_compassion9
    k "It’s really alright… It’s not really a bad thing to… umm… cum like that."

    hide natsumi_pe_wet_blush1
    hide natsumi talking2
    show natsumi2_pe_wet at right3
    show natsumi2 sigh3 at right3
    voice audio.natsumi_v_sigh1
    n "I’m really sorry again. This is all so new to me…"
    n "Even though this was taught back in school… I've never really experienced it firsthand…"

    hide natsumi2_pe_wet
    hide natsumi2 talking3
    show natsumi_pe_wet_blush1 at right3
    show natsumi amazed1 at right3
    voice audio.natsumi_v_amazed3
    n "Although, one thing I can tell you for sure is that it felt amazing!"

    hide keitaro2_pe
    hide keitaro2 compassion3
    show keitaro_pe at left3
    show keitaro surprised2 at left3
    voice audio.keitaro_v_question4
    k "W-Wait…! So, you’re telling me that was the first time you came?!"

    show natsumi talking2 at right3
    voice audio.natsumi_v_unsure1
    n "W-Well… now that I've seen for myself how it looks like, I think I might've had it once or twice when I was younger."
    n "I just didn’t know what it was back then."

    show natsumi compassion1 at right3
    voice audio.natsumi_v_satisfied1
    n "But it’s nothing close to what you did for me just now!"
    n "It’s no wonder our friends have so much fun just talking about it!"

    hide keitaro_pe
    hide keitaro surprised2
    show keitaro_pe_blush1 at left3
    show keitaro confused1 at left3
    voice audio.keitaro_v_confused2
    k "You… You've never really tried… touching yourself? "

    show natsumi surprised2 at right3
    voice audio.natsumi_v_agree4a
    n "Well, of course I have, Keitaro!"
    n "I used to always wake up with my thing all hard and stuff!"

    hide natsumi_pe_wet_blush1
    hide natsumi surprised2
    show natsumi2_pe_wet at right3
    show natsumi2 awkward2 at right3
    voice audio.natsumi_v_but2
    n "But then whenever I tried to touch and play with it, my brother would always wake up and tell me to stop doing it!"

    show keitaro surprised3 at left3
    voice audio.keitaro_v_natsumi5
    k "O-OF COURSE…!! Stuff like that is meant to be private!"
    k "Haven’t you tried doing it in the bathroom before or something?"

    hide natsumi2_pe_wet
    hide natsumi2 awkward2
    show natsumi_pe_wet at right3
    show natsumi surprised2 at right3
    voice audio.natsumi_v_surprised1d
    n "OH THAT MAKES SENSE! That’s what you were doing in the showers the other day!! You were having an orgasm!" with vpunch

    hide keitaro_pe_blush1
    hide keitaro surprised3
    show keitaro_pe_blush2 at left3
    show keitaro panic2 at left3
    voice audio.keitaro_v_panic2
    k "GAH!! Don’t scream that out loud!"

    hide natsumi_pe_wet
    hide natsumi surprised2
    show natsumi_pe_wet_blush1 at right3
    show natsumi panic1 at right3
    voice audio.natsumi_v_surprised4a
    n "A-Ah…! I’m sorry! I got carried away again!"
    n "It’s just, all this time, whenever my... thing would harden and stick out, I would just pee it out like how my brother always taught me."

    hide natsumi_pe_wet_blush1
    hide natsumi panic1
    show natsumi2_pe_wet at right3
    show natsumi2 shy2 at right3
    voice audio.natsumi_v_unsure1
    n "I didn’t know that if I stimulate it enough on my own, it’d give me an awesome feeling like that…"

    hide natsumi2_pe_wet
    hide natsumi2 shy2
    show natsumi_pe_wet at right3
    show natsumi laugh1 at right3
    voice audio.natsumi_v_laugh2
    n "Haha! Thank you for teaching me this new life hack, Keitaro! I’ll play with myself more often from now on."

    show natsumi surprised2 at right3

    n "Oh! And I can always invite you to do it with me so we’ll be relaxed together~!"

    hide keitaro_pe_blush2
    hide keitaro panic2
    show keitaro2_pe_blush1 at left3
    show keitaro2 panic1 at left3
    voice audio.keitaro_v_surprised1b
    k "Wah! I didn’t mean anything like that!"

    hide keitaro2_pe_blush1
    hide keitaro2 panic1
    show keitaro2_pe at left3
    show keitaro_sweat2 at left3
    show keitaro2 laugh2 at left3
    voice audio.keitaro_v_conjunction1b
    k "A-Anyway! I think we should really take a bath and get changed! Your shirt’s all covered with cum…"

    show natsumi talking1 at right3
    voice audio.natsumi_v_agree4a
    n "Oh! Right! Of course!"

    hide keitaro2_pe
    hide keitaro2 laugh2
    hide keitaro_sweat2
    show keitaro_pe at left3
    show keitaro talking2 at left3
    voice audio.keitaro_v_rush2
    k "Let’s go back to the cabin and wash up while everybody’s still busy with their chores!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show natsumi_pe_wet at left2
    show natsumi talking1 at left2
    show keitaro_pe at right2
    show keitaro talking1 at right2
    voice audio.natsumi_v_request3
    n "You can go ahead and turn up the heaters in the shower, Keitaro. I’ll just get us some towels."

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "Alright! I’ll wait for you in the bathroom!"

    hide keitaro_pe
    hide keitaro talking1
    with dissolve

    show natsumi_pe_wet at center
    show natsumi relief4 at center
    with move

    voice audio.natsumi_v_sigh3
    n "Whew… "
    n "I still can’t get over the fact that I did something like that with Keitaro…"

    hide natsumi_pe_wet
    hide natsumi relief4
    show natsumi2_pe_wet at center
    show natsumi2 awkward3 at center
    voice audio.natsumi_v_thinking3a
    n "It’s kind of embarrassing I had to ask him so many questions about it, though…"

    show natsumi2 sigh1 at center
    voice audio.natsumi_v_sigh2
    n "*sigh* I wish I was more experienced or at least a little more educated about this stuff…"

    show natsumi2_pe_wet at right2
    show natsumi2 sigh1 at right2
    with move

    show taiga3_pe at left2
    show taiga awkward4 at left2
    with dissolve

    t "...!"

    hide natsumi2_pe_wet
    hide natsumi2 sigh1
    show natsumi_pe_wet at right2
    show natsumi surprised1 at right2
    voice audio.natsumi_v_confused3a
    n "T-Taiga?"
    n "What are you doing here…?"

    hide taiga3_pe
    hide taiga awkward4
    show taiga2_pe at left2
    show taiga2 shy3 at left2
    show taiga_sweat2 at left2
    voice audio.taiga_v_conjunction2c
    t "Err… Well… I thought this was our room…!"

    voice audio.taiga2_v_goodbye2a
    t "Obviously it’s not, so I’m outta here!"

    show natsumi angry2 at right2
    voice audio.natsumi_v_annoyed4b
    n "H-Hey!"

    hide taiga2_pe
    hide taiga2 shy3
    hide taiga_sweat2
    with dissolve

    show natsumi_pe_wet at center
    show natsumi angry2 at center
    with move

    hide natsumi_pe_wet
    hide natsumi thinking2
    show natsumi2_pe_wet at center
    show natsumi2 annoyed2 at center
    voice audio.natsumi_v_thinking3b
    n "Hmm? That’s weird. There’s no way Taiga could’ve mistaken our cabin for his…"
    n "I wonder what he was trying to do here…"

    voice audio.keitaro_v_natsumi1
    k "Natsumi! The shower’s ready!"

    hide natsumi2_pe_wet
    hide natsumi2 confused1
    show natsumi_pe_wet at center
    show natsumi surprised3 at center
    voice audio.natsumi_v_agree3b
    n "Oh, right! We need towels…! I’ll be right there!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsite_sunset with fade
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
    t "That kiss-ass lamppost who was always with Keitaro was just standing there! I had to make a stupid excuse to get myself off the hook! "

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

    show hunter_pe at left
    show hunter normal1 at left
    show hiro2_pe at center
    show hiro2 tired1 at center
    show yoichi2_pe at right
    show yoichi2 normal1 at right
    voice audio.hiro_v_relief6b
    hi "Whew, I’m exhausted!"

    show yoichi2 annoyed1 at right
    voice audio.yoichi_v_hiro9
    yi "You think you're the only one, Torch-head?"

    show yoichi2 angry4 at right
    voice audio.yoichi_v_annoyed5a2
    yi "After working our asses off in that competition, we had to spend hours cleaning that big-ass course! It's a miracle we're still even standing!"
    yi "I would’ve skipped the stupid cleanup if Twinkerbell here didn’t trick us into doing it!"

    hide hiro2_pe
    hide hiro2 tired1
    show hiro_pe at center
    show hiro talking1 at center
    voice audio.hiro_v_agree4c
    hi "Yeah! You totally got us there, Hunter! Making me and Wolfboy compete to see who could clean up the fastest!"

    hide hunter_pe
    hide hunter normal1
    show hunter2_pe at left
    show hunter2 talking2 at left
    voice audio.hunter_v_conjunction4c1
    hu "Well, I couldn’t just let Natsumi down after he trusted me with you guys. I was actually expecting him a little later on, but…"

    show hiro talking1 at center
    voice audio.hiro_v_surprised1b
    hi "Oh yeah, I noticed that too! He usually comes just in time to nag Wolfboy here and then take over the chore himself."

    hide hiro_pe
    hide hiro talking1
    show hiro2_pe at center
    show hiro2 confused3 at center
    voice audio.hiro_v_thinking3a
    hi "And I haven’t seen Keitaro either. Maybe they’re both still doing cleanup duty?"

    show hunter2_pe at p5_3
    show hunter2 normal1 at p5_3
    show hiro2_pe at p5_4
    show hiro2 normal2 at p5_4
    show yoichi2_pe at p5_5
    show yoichi2 normal1 at p5_5
    with move

    show natsumi_sleep at p5_1
    show natsumi normal1 at p5_1
    show keitaro_sleep at p5_2
    show keitaro talking1 at p5_2
    with dissolve

    voice audio.keitaro_v_greeting1
    k "Hey! You guys are back!"

    hide hunter2_pe
    hide hunter2 normal1
    show hunter_pe at p5_3
    show hunter talking1 at p5_3
    voice audio.hunter_v_surprised1
    hu "Oh! I didn’t realize you two were in the bathroom all this time."

    hide hiro2_pe
    hide hiro2 normal2
    show hiro_pe at p5_4
    show hiro panic1 at p5_4
    voice audio.hiro_v_panic1
    hi "You guys took a bath… TOGETHER?! WITHOUT ME?!"

    show yoichi2 confused1 at p5_5
    voice audio.yoichi_v_soo1b
    yi "So, that’s what you two were up to this whole time!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_unsure1d
    n "Well, Keitaro and I did something really interesting today! I can’t wait to tell you all about it actually!"

    show keitaro worry2 at p5_2
    k "*gulp*"

    hide hunter_pe
    hide hunter talking1
    show hunter2_pe at p5_3
    show hunter2 confused1 at p5_3
    voice audio.hunter_v_confused1
    hu "Huh? What did you guys do exactly?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "Huh? What did you guys do exactly?{fast}"
        "I gave him a blowjob!":
            $ working = True
            $ score_natsumi -= 2
            show keitaro surprised3 at p5_2
            k "{i}(GAH! I can’t say that! That’s exactly what I don’t want everyone to know!){/i}"

            show keitaro talking1 at p5_2
            show keitaro_sweat1
            voice audio.keitaro_v_well1
            k "Well, we just finished our chores, and then I taught Natsumi here how to relax!"
        "We ditched our chores!":
            $ working = True
            $ score_natsumi -= 1
            show keitaro talking1 at p5_2
            voice audio.keitaro_v_conjunction2b
            k "Actually, we just decided to ditch the cleanup earlier! "

            hide natsumi_sleep
            hide natsumi talking1
            show natsumi2_sleep at p5_1
            show natsumi2 confused3 at p5_1
            voice audio.natsumi_v_question1
            n "W-What? No, we didn't, Keitaro. "

            hide keitaro_sleep
            hide keitaro talking1
            show keitaro2_sleep at p5_2
            show keitaro2 awkward2 at p5_2
            show keitaro_sweat2 at p5_2
            voice audio.keitaro_v_aah2
            k "Ah, I didn't mean it like that!"
            k "I meant, we left the cleaning earlier because you were tired, and I taught you how to relax! "

            show keitaro2 compassion3 at p5_2
            voice audio.keitaro_v_question2
            k "I-Isn't that right, Natsumi?"
        "We finished our chores!":
            $ working = True
            show keitaro talking1 at p5_2
            voice audio.keitaro_v_conjunction2b
            k "We actually finished our chores earlier! The pool area should be sparkly clean now!"
            k "After that, I just taught Natsumi how to properly relax once he finished a chore!"
        "I taught Natsumi how to relax!":
            $ working = True
            $ score_natsumi += 1
            show keitaro talking1 at p5_2
            voice audio.keitaro_v_conjunction2b
            k "I found a way to make Natsumi more efficient in doing his tasks!"
            k "I taught him how to relax! You know, like taking breaks in between and just chilling like we all do~!"


    hide natsumi2_sleep
    hide natsumi2 confused3
    show natsumi_sleep at p5_1
    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "Yeah, that’s right!"

    hide hiro_pe
    hide hiro panic1
    show hiro2_pe at p5_4
    show hiro2 confused1 at p5_4
    voice audio.hiro_v_thinking1
    hi "Umm… That’s it?"

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh… This is Mr. Perfect we’re talking about, Torch-head. Anything is interesting to this lame guy."

    show natsumi talking3 at p5_1
    voice audio.natsumi_v_yoichi2
    n "But it really is, Yoichi! I just realized I’m a lot more productive if I don’t wear myself out like I usually do!"

    hide hunter2_pe
    hide hunter2 confused1
    show hunter_pe at p5_3
    show hunter thinking2 at p5_3
    voice audio.hunter_v_thinking2
    hu "Hmm… I did see Natsumi cleaning the entire pool a while ago. I can only imagine how exhausting that must’ve been."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree8d
    n "Yeah! It was a good thing Keitaro was there to help me! Right as I was about to polish all of the pool tiles too!"

    hide keitaro_sweat2
    hide keitaro2_sleep
    hide keitaro2 compassion3
    show keitaro_sleep at p5_2
    show keitaro talking1 at p5_2
    voice audio.keitaro_v_well1
    k "It was getting late, and we were both tired… so we decided to go and take a shower to cool off!"

    show yoichi2 annoyed4 at p5_5
    voice audio.yoichi_v_bored1a
    yi "Ugh… You guys are so boring. I don’t even have time to take a shower. I’m going straight to bed. "
    yi "Wake me up when you’re all done being lame."

    hide yoichi2_pe
    hide yoichi2 annoyed4
    with dissolve

    show natsumi angry2 at p5_1
    voice audio.natsumi_v_yoichi7
    n "Yoichi, you'll just dirty your sheets if you fall asleep now! Take a shower first!"

    voice audio.yoichi_v_whatever3
    yi "Whatever, Mr. Perfect!"

    hide hiro2_pe
    hide hiro2 confused1
    show hiro_pe at p5_4
    show hiro angry1 at p5_4
    voice audio.hiro_v_annoyed1
    hi "I’m definitely taking a shower after a day like that. I’m not as disgusting as Wolfboy over there…"

    show hiro talking1 at p5_4
    voice audio.hiro_v_hunter5
    hi "Hunter, wanna join in?"

    show hunter talking1 at p5_3
    voice audio.hunter_v_agree3a2
    hu "A-Ah! Sure thing, Hiro."

    hide hunter_pe
    hide hunter talking1
    hide hiro_pe
    hide hiro talking1
    with dissolve

    show natsumi_sleep at left2
    show natsumi normal1 at left2
    show keitaro_sleep at right2
    show keitaro relief4 at right2
    with move

    hide keitaro_sleep
    hide keitaro relief4
    show keitaro2_sleep at right2
    show keitaro2 sigh1 at right2
    voice audio.keitaro_v_relief4
    k "Whew… That was a close one…"

    show keitaro2 awkward2 at right2
    voice audio.keitaro_v_natsumi2
    k "Natsumi, for a second there, I thought you were going to tell everyone about what we did earlier."

    show natsumi talking1 at left2
    voice audio.natsumi_v_dontworry1
    n "Oh, don't worry, Keitaro. You told me that stuff like that was something people should do in private. "
    n "So, you can count on me to keep this our secret!"

    show keitaro2 awkward2 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah… Right… "

    hide keitaro2_sleep
    hide keitaro2 awkward2
    show keitaro_sleep at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_rush1
    k "Now, why don't we head to bed now? It is getting really late."

    show natsumi talking1 at left2
    voice audio.natsumi_v_agree6a
    n "Oh, right! You must be tired! I mean, you did go through a lot with me today! "

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh1
    k "Haha, yeah… Maybe a little…"

    show natsumi talking2 at left2
    voice audio.natsumi_v_unsure1d
    n "Well, you can turn in now if you want to, Keitaro. Let me just make Hiro's and Hunter’s beds so that they can get comfy after their shower~"

    show keitaro compassion3 at right2
    voice audio.keitaro_v_aww1
    k "Aww, that’s really thoughtful of you! But just make sure you take it easy, okay?"

    show natsumi talking1 at left2
    voice audio.natsumi_v_conjunction5
    n "To be fair, I find making beds and fluffing pillows a really relaxing chore to do."

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Oh, let me help you then!"

    show natsumi laugh2 at left2
    voice audio.natsumi_v_laugh1
    n "Haha! Don’t worry! This is super easy~ "

    show keitaro talking2 at right2
    voice audio.keitaro_v_well1
    k "In that case, maybe I’ll just update my journal while you finish!"

    show natsumi smile1 at left2
    voice audio.natsumi_v_compliment1b
    n "Ah, right! That sounds relaxing as well, Keitaro!"
    n "Well then, I’ll be here folding some sheets! If you need anything, just let me know, alright?"

    show keitaro smile1 at right2
    voice audio.keitaro_v_okay1
    k "Okay~! Thank you!"

    show natsumi smile2 at left2
    voice audio.natsumi_v_response1
    n "Haha, my pleasure. "

    scene cg keitaro1_10 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_minigame
    play bgsound night loop

    k "{i}(What a long day. After the sportsfest, who knew I'd actually be able to do something like that with Natsumi for the first time…){/i}"
    k "{i}(I still can't believe how innocent Natsumi really was about those kinds of things though.){/i}"

    show cg keitaro1_1 with Dissolve(0.25)
    k "{i}(I guess it’s a good idea to update my journal, though!){/i}"

    k "{i}(Today really was a blast!){/i}"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day8natsumi_afterjournal"
    $ journal_day = 15
    jump journal_start

    label day8natsumi_afterjournal:
        scene cg keitaro1_5 with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu

        k "{i}(Alright! I think that’s everything for now!){/i}"
        k "{i}(I wish we could have fun activities like the sportsfest more often!){/i}"

        show cg keitaro1_7 with Dissolve(0.25)
        k "{i}(I can’t wait for what the scoutmasters have in store for us!){/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day15_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
