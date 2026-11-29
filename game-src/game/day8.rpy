label day8:
    $ day = timeline_day08
    $ day_num = "Day 8"
    $ time = timeline_timeday
    $ location = location_cabin
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    voice audio.hiro_v_keitaro4
    hi "Keitaro, wake up..!"

    voice audio.yoichi_v_howbout2
    yi "Want me to lick his ear? Works every time with Mr. Perfect."

    voice audio.natsumi_v_annoyed2
    n "You know how inappropriate that is, Yoichi. I don’t think Keitaro would like that at all. "

    voice audio.hunter_v_keitaro2
    hu "Keitaro?"

    scene bg_cabin_day with fade
    play music outdoors loop

    show hunter2_sleep at p6_1
    show hunter2 normal2 at p6_1
    show hiro_sleep at p6_2
    show hiro talking1 at p6_2
    show keitaro2_sleep at p6_3
    show keitaro2 pain1 at p6_3
    show yoichi_sleep at p6_4
    show yoichi normal1 at p6_4
    show natsumi_sleep at p6_5
    show natsumi normal1 at p6_5
    show yoshinori_camp2 at p6_6
    show yoshinori normal1 at p6_6
    voice audio.keitaro_v_panic3
    k "W-Wah!! What’s going on?!"

    show keitaro2 awkward1 at p6_3
    voice audio.hiro_v_greeting1
    hi "Hey, sleepy-head! Scoutmaster Yoshi’s here! Looks like he’s got something to announce!"

    show natsumi relief4 at p6_5
    voice audio.natsumi_v_relief2
    n "The power is back, so that probably means we’ll be able to resume to our daily activities."

    show hiro normal2 at p6_2
    show yoshinori talking2 at p6_6
    voice audio.yoshinori_v_greeting2
    yo "Alright! Now that Keitaro is awake, I’d like you all to listen to an important announcement! "

    show yoshinori talking3 at p6_6
    yo "I’m sure you all had a long rest after that intense storm and that dreadful power outage!"

    hide yoshinori_camp2
    hide yoshinori talking3
    show yoshinori2_camp2 at p6_6
    show yoshinori2 confident1 at p6_6
    voice audio.yoshinori_v_request2
    yo "So, I’ve decided to give you all a very special activity today to have your blood pumping and running again!"

    show natsumi surprised2 at p6_5
    voice audio.natsumi_v_yoshinori3
    n "What’s the activity, Scoutmaster Yoshi?"

    show yoshinori2 laugh1 at p6_6
    voice audio.yoshinori_v_excited1
    yo "We will be having a teambuilding activity!"

    show natsumi surprised3 at p6_5
    voice audio.natsumi_v_question2
    n "A… what?"

    show yoshinori2 talking1 at p6_6
    voice audio.yoshinori_v_right1
    yo "A friendly competition to see which teams best exhibit Camp Buddy teamwork!"

    show yoichi angry1 at p6_4
    voice audio.yoichi_v_hey1
    yi "Hey, old man! Are you looking for a repeat of what happened before?!"
    yi "Didn’t you learn your lesson back then?!"

    hide natsumi_sleep
    hide natsumi surprised3
    show natsumi2_sleep at p6_5
    show natsumi2 worry2 at p6_5
    voice audio.natsumi_v_unsure3
    n "A-Are you sure about this, Scoutmaster Yoshi?"

    hide hiro_sleep
    hide hiro normal2
    show hiro2_sleep at p6_2
    show hiro2 confused2 at p6_2
    voice audio.hiro_v_question1
    hi "What? What happened back then?"

    show yoshinori2 talking6 at p6_6
    voice audio.yoshinori_v_idea2
    yo "I’ve already made up my mind!"

    show yoshinori2 talking1 at p6_6
    voice audio.yoshinori_v_gratitude2
    yo "All thanks to Keitaro here!"

    show natsumi2 confused3 at p6_5
    voice audio.natsumi_v_keitaro4
    n "Keitaro...?"

    hide yoshinori2_camp2
    hide yoshinori2 talking1
    show yoshinori_camp2 at p6_6
    show yoshinori confident1 at p6_6
    voice audio.yoshinori_v_compassion2b
    yo "I’ve provided you all with new uniforms for this activity! So, please get changed as soon as possible!"

    voice audio.yoshinori_v_rush2
    yo "I’ll meet you all in the obstacle course within thirty minutes!"

    hide yoshinori_camp2
    hide yoshinori confident1
    with dissolve

    show hunter2_sleep at p5_1
    show hunter2 normal2 at p5_1
    show hiro2_sleep at p5_2
    show hiro2 confused2 at p5_2
    show keitaro2_sleep at p5_3
    show keitaro2 awkward1 at p5_3
    show yoichi_sleep at p5_4
    show yoichi angry1 at p5_4
    show natsumi2_sleep at p5_5
    show natsumi2 confused3 at p5_5
    with move

    show natsumi2 worry2 at p5_5
    voice audio.natsumi_v_confused1a
    n "I can’t believe Scoutmaster Yoshi is making us do this again…"

    show yoichi angry2 at p5_4
    voice audio.yoichi_v_apology3
    yi "And it’s pretty low of him to use Keitaro as an excuse!"

    show keitaro2 worry3 at p5_3
    voice audio.keitaro_v_conjunction2c
    k "He’s actually telling the truth Yoichi… I—"

    hide hiro2_sleep
    hide hiro2 confused2
    show hiro_sleep at p5_2
    show hiro angry5 at p5_2
    voice audio.hiro_v_worry2
    hi "WOULD SOMEONE PLEASE TELL ME WHAT’S GOING ON?!" with vpunch

    show keitaro2 pain2 at p5_3
    voice audio.keitaro_v_hiro5
    k "W-Wah! H-Hiro, calm down…!"

    show hunter2 worry2 at p5_1
    voice audio.hunter_v_unsure6
    hu "I’m quite confused as well…"

    show keitaro2 sad2 at p5_3
    voice audio.keitaro_v_thinking2
    k "Natsumi and Yoichi were talking about last year’s incident…"

    hide natsumi2_sleep
    hide natsumi2 worry2
    show natsumi_sleep at p5_5
    show natsumi surprised1 at p5_5
    voice audio.natsumi_v_keitaro4
    n "H-How did you know about that, Keitaro?"

    show hunter2 thinking1 at p5_1
    voice audio.hunter_v_suspicious2
    hu "I saw him talking with Scoutmaster Yoshi last night… It looked serious."

    show keitaro2 sigh1 at p5_3
    voice audio.keitaro_v_well1
    k "Yes, Hunter. Scoutmaster Yoshi told me everything yesterday…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide hiro_sleep
    hide hiro angry5
    show hiro2_sleep at p5_2
    show hiro2 angry4 at p5_2
    voice audio.hiro_v_ugh1
    hi "How come no one told us about this? "

    play music summer_beetle_slow loop fadein 2.0

    show keitaro2 sad1 at p5_3
    show hunter2 sad3 at p5_1
    hide natsumi_sleep
    hide natsumi surprised1
    show natsumi2_sleep at p5_5
    show natsumi2 sad2 at p5_5
    voice audio.natsumi_v_unsure1
    n "Well… It’s not a pretty story… "

    show natsumi2 sigh1 at p5_5
    voice audio.natsumi_v_conjunction2
    n "We had a similar activity last summer that didn’t end so well…"
    n "Everyone thought that it was just a friendly competition, but I guess some campers took it really seriously because of the prize..."

    show natsumi2 sad2 at p5_5
    voice audio.natsumi_v_thinking1
    n "Me and Yoichi were on the same team as Taiga that time."
    n "He wanted our team to win the competition so bad…"

    show natsumi2 tired1 at p5_5
    voice audio.natsumi_v_sigh2
    n "We won first place, not knowing that Taiga actually sabotaged the other teams."

    hide yoichi_sleep
    hide yoichi angry2
    show yoichi2_sleep at p5_4
    show yoichi2 confused2 at p5_4
    voice audio.yoichi_v_thinking3
    yi "I don’t know what he did that had the other teams fighting against each other."

    show yoichi2 thinking2 at p5_4
    voice audio.yoichi_v_apology5
    yi "But it sure did end up nasty. People were suddenly hitting each other in the face."
    yi "All for a stupid prize that Yoshinori teased everyone with."

    show hiro2 confused1 at p5_2
    voice audio.hiro_v_surprised2a
    hi "What was the prize anyway?"

    show yoichi2 annoyed1 at p5_4
    voice audio.yoichi_v_insult1
    yi "Just some stupid exclusive trip to the amusement park."

    show natsumi2 sad2 at p5_5
    voice audio.natsumi_v_scared2
    n "I’m not sure why Taiga wanted that prize so much…"

    show natsumi2 worry3 at p5_5
    voice audio.natsumi_v_sigh3
    n "What’s worse is that, shortly after the competition… some of the campers found out Taiga was behind all of it…"
    n "He got bullied almost every day because of it…"

    show hiro2 pout3 at p5_2
    voice audio.hiro_v_hmph2
    hi "Isn’t that just karma? I mean, that Taiga guy is a real asshole you know!"

    show natsumi2 sad2 at p5_5
    voice audio.natsumi_v_disagree3a
    n "No, Hiro… "

    show natsumi2 shy1 at p5_5
    n "Taiga was so sorry for the things he did… He tried his best to please everyone again."

    show hiro2 annoyed2 at p5_2
    voice audio.hiro_v_doubt1
    hi "Huh? That doesn’t sound like the Taiga I know."

    voice audio.natsumi_v_hiro4
    n "He wasn’t always like that, Hiro… "

    show natsumi2 sad5 at p5_5
    n "Eventually, the other campers started pointing fingers at him for every bad thing that happened in the camp."
    n "It went on and on until everyone became so divided, they started separating into groups that simply disliked each other."

    show yoichi2 relief4 at p5_4
    voice audio.yoichi_v_hah2
    yi "Hah! They should’ve called this place Gangster Camp last year."

    voice audio.natsumi_v_conjunction3b
    n "At some point, the news spread outside the camp, and scouts started dropping out of the program…"
    n "Pretty soon, so did the scoutmasters and the rest of the staff…"

    show natsumi2 compassion1 at p5_5
    voice audio.natsumi_v_conjunction4
    n "I was kind of relieved to find out Camp Buddy was still open this year and still accepting new applicants."

    show natsumi2 sigh3 at p5_5
    voice audio.natsumi_v_sigh1
    n "Unfortunately, there weren’t that many new people who joined this year’s batch."
    n "The rumors will fade in time… I hope…"

    show keitaro2 sad1 at p5_3
    voice audio.keitaro_v_but1
    k "B-But Scoutmaster Yoshi told me that we may be the last batch Camp Buddy ever has…"

    hide natsumi2_sleep
    hide natsumi2 sigh3
    show natsumi_sleep at p5_5
    show natsumi panic1 at p5_5
    voice audio.natsumi_v_panic2
    n "Wh-What...?"

    show keitaro2 sigh2 at p5_3
    voice audio.keitaro_v_sigh5
    k "Yeah… The camp might close down after this summer…"

    show natsumi panic2 at p5_5
    voice audio.natsumi_v_worry1a
    n "I didn’t know about that…! What’s going on?"

    show keitaro2 sad2 at p5_3
    voice audio.keitaro_v_conjunction2c
    k "That’s why Sir Goro is still in Camp Buddy… He’s evaluating Scoutmaster Yoshi for the camp one last time…"

    show yoichi2 angry3 at p5_4
    voice audio.yoichi_v_goodbye1
    yi "I knew this place was done for anyway! Well, it was nice knowing you guys."

    hide keitaro2_sleep
    hide keitaro2 sad2
    show keitaro_sleep at p5_3
    show keitaro surprised3 at p5_3
    voice audio.keitaro_v_but1
    k "B-But! This is why we’re having a teambuilding activity today!"

    show keitaro surprised2 at p5_3
    k "I pushed Scoutmaster Yoshi to make a good impression on Sir Goro!"

    show keitaro excited1 at p5_3
    voice audio.keitaro_v_compassion10
    k "We just have to impress him and avoid making a mess like last year!"

    show natsumi worry2 at p5_5
    voice audio.natsumi_v_disagree3a
    n "Keitaro, it’s really easier said than done… I don’t think everyone is going to participate accordingly…"

    show hunter2 sad2 at p5_1
    voice audio.hunter_v_panic1
    hu "I didn’t know that it was this bad already… "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show hiro2 sigh3 at p5_2
    voice audio.hiro_v_thatsucks1
    hi "I know, right? Why are we even here to begin with...? Maybe we should’ve picked a different summer camp, Keitaro!"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "I know, right? Why are we even here to begin with...? Maybe we should’ve picked a different summer camp, Keitaro!{fast}"
        "I want to spend the best summer here! ":
            $ score_hiro +=1
            $ working = True
            play music fireside_fast loop fadein 2.0
            show keitaro angry1 at p5_3
            voice audio.keitaro_v_but2
            k "But I want to spend my best summer with all of you!"

            show keitaro worry1 at p5_3
            voice audio.keitaro_v_thinking1
            k "Isn’t that the reason we came here, Hiro?"

            hide hiro2_sleep
            hide hiro2 sigh3
            show hiro_sleep at p5_2
            show hiro surprised2 at p5_2
            voice audio.hiro_v_keitaro10
            hi "Keitaro…!"
        "I don’t want to lose any of my friends!":
            $ score_hunter += 1
            $ working = True
            play music fireside_fast loop fadein 2.0
            show keitaro angry1 at p5_3
            voice audio.keitaro_v_but1
            k "But I don’t want to lose any of my friends!"

            voice audio.keitaro_v_cheerup1
            k "Thanks to this place, I was able to meet all of you!"

            hide hunter2_sleep
            hide hunter2 sad2
            show hunter_sleep at p5_1
            show hunter surprised3 at p5_1
            voice audio.hunter_v_keitaro1
            hu "Keitaro…"
        "You’re all like a family to me now!":
            $ score_yoichi += 1
            $ working = True
            play music fireside_fast loop fadein 2.0
            show keitaro angry1 at p5_3
            voice audio.keitaro_v_but2
            k "But you’re all like a family to me now!"

            show keitaro worry1 at p5_3
            voice audio.keitaro_v_cheerup1
            k "Don’t you all feel the same way?"

            hide yoichi2_sleep
            hide yoichi2 angry3
            show yoichi_sleep at p5_4
            show yoichi surprised1 at p5_4
            voice audio.yoichi_v_keitaro10
            yi "A family, huh…?"
        "Everyone is working hard!":
            $ score_natsumi += 1
            $ working = True
            play music fireside_fast loop fadein 2.0
            show keitaro angry1 at p5_3
            voice audio.keitaro_v_but1
            k "But everyone is working hard to make this place better for all of us!"

            voice audio.keitaro_v_cheerup1
            k "So giving up is not an option!"

            show natsumi surprised1 at p5_5
            voice audio.natsumi_v_keitaro5
            n "Keitaro…"
    show keitaro angry1 at p5_3
    hide hiro2_sleep
    hide hiro2 sigh3
    show hiro_sleep at p5_2
    show hiro surprised2 at p5_2
    hide hunter2_sleep
    hide hunter2 sad2
    show hunter_sleep at p5_1
    show hunter surprised3 at p5_1
    hide yoichi2_sleep
    hide yoichi2 angry3
    show yoichi_sleep at p5_4
    show yoichi surprised1 at p5_4
    show natsumi surprised1 at p5_5
    voice audio.keitaro_v_perv2b
    k "We can't worry about being the last batch right now!"
    k "Instead, we have to focus everything we can on making the scoutmasters change their minds!"

    show keitaro angry3 at p5_3
    k "I know we haven’t been together for a long time, but you’re all very important to me!"

    hide keitaro_sleep
    hide keitaro angry3
    show keitaro2_sleep at p5_3
    show keitaro2 worry3 at p5_3
    voice audio.keitaro_v_confident2
    k "I don’t want to lose everything we’ve shared with each other here in Camp Buddy!"
    k "If the scoutmasters haven’t given up on this place, then why should we?"

    hide hunter_sleep
    hide hunter surprised2
    show hunter2_sleep at p5_1
    show hunter2 shy3 at p5_1
    voice audio.hunter_v_agree1a
    hu "Keitaro’s right…"

    show hunter2 sad2 at p5_1
    voice audio.hunter_v_conjunction2c
    hu "To be honest… I’m surprised that I’ve actually made any friends here…"
    hu "When I enrolled here, I always wanted the day to end as quickly as it began just to get it all over with."

    show keitaro2 compassion1 at p5_3
    hide hunter2_sleep
    hide hunter2 sad2
    show hunter_sleep at p5_1
    show hunter compassion2 at p5_1
    voice audio.hunter_v_denial5
    hu "But… It’s different now… I’m actually enjoying myself…"

    show hunter smile2 at p5_1
    voice audio.hunter_v_laugh1
    hu "It feels really good to have friends."

    hide yoichi_sleep
    hide yoichi surprised1
    show yoichi2_sleep at p5_4
    show yoichi2 thinking1 at p5_4
    voice audio.yoichi_v_thinking1
    yi "Hmm… Well, I guess it’s worth a shot. I don’t have anywhere else to go to anyway…"

    show yoichi2 shy4 at p5_4
    yi "I don’t think I’d be able to forgive myself if I let this place kick the bucket."

    hide yoichi2_sleep
    hide yoichi2 shy4
    show yoichi_sleep at p5_4
    show yoichi confident1 at p5_4
    voice audio.yoichi_v_hehe5
    yi "And besides, this place has free food!"

    show natsumi surprised2 at p5_5
    voice audio.natsumi_v_impressed1
    n "I can’t believe I’m hearing those words from you two!"

    hide hiro_sleep
    hide hiro surprised2
    show hiro2_sleep at p5_2
    show hiro2 confused1 at p5_2
    show yoichi normal1 at p5_4
    show hunter normal1 at p5_1
    voice audio.hiro_v_thinking1
    hi "Okay, I know everyone is pumped up…"
    hi "But how are we going to impress Sir Goro with this team building activity?"

    hide keitaro2_sleep
    hide keitaro2 compassion1
    show keitaro_sleep at p5_3
    show keitaro talking2 at p5_3
    voice audio.keitaro_v_unsure2
    k "If Sir Goro sees how well we work as a team, it’ll show him all the great lessons that Scoutmaster Yoshi has taught us! "
    k "Then Sir Goro will finally see how great a leader Scoutmaster Yoshi really is."

    show hiro2 confused2 at p5_2
    voice audio.hiro_v_sooo3
    hi "So that means that every other team needs to work together as well…"

    show hiro2 annoyed4 at p5_2
    voice audio.hiro_v_conjunction2b
    hi "And as far as we all know, Taiga doesn’t believe in the word “teamwork”."

    show hiro2 confused2 at p5_2
    voice audio.hiro_v_confused1
    hi "So how are we going to make them participate?"

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at p5_3
    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_well1
    k "From what I heard from his friends, Eduard and Lee… and what Natsumi said a while ago… I think… Taiga is just misunderstood…"

    voice audio.keitaro_v_idea1
    k "I might have an idea to make Taiga participate!"

    voice audio.hiro_v_doubt4
    hi "Really? How would you even get into that thick skull of his? He’s as stubborn as a rock!"

    hide keitaro2_sleep
    hide keitaro2 talking2
    show keitaro_sleep at p5_3
    show keitaro excited1 at p5_3
    voice audio.keitaro_v_dontworry2
    k "Don’t worry, just leave it to me!"
    k "Just focus on showing Scoutmaster Yoshi and Sir Goro how great we work as a team!"

    hide yoichi_sleep
    hide yoichi normal1
    show yoichi2_sleep at p5_4
    show yoichi2 confident3 at p5_4
    voice audio.yoichi_v_happy2
    yi "Heh, sounds like you already have a plan! We’re definitely not gonna screw up like last year, anyway! Hahaha!"

    show natsumi talking2 at p5_5
    voice audio.natsumi_v_rush3
    n "Now that it’s all settled, let’s get changed! Everyone must be waiting for us already."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ location = location_training
    scene bg_obstacle_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound crowd loop
    play music exploration loop

    show hiro_pe at left2
    show hiro talking1 at left2
    show keitaro_pe at right2
    show keitaro excited1 at right2
    voice audio.keitaro_v_amazed1
    k "Wow! Looks like everyone in the camp is here…"

    voice audio.hiro_v_conjunction2c
    hi "Looks like Scoutmaster Yoshi made sure no one misses this activity."

    voice audio.keitaro_v_impressed2
    k "Everyone’s geared up for the special activity as well!"

    voice audio.hiro_v_agree1
    hi "Yeah. This place looks a lot livelier than when we first saw it."

    hide hiro_pe
    hide hiro talking1
    show hiro2_pe at left2
    show hiro2 talking2 at left2
    voice audio.hiro_v_surprised1a
    hi "Not a cloud in the sky either! It definitely won’t be raining this time!"

    show hiro2_pe at p4_1
    show hiro2 talking2 at p4_1
    show keitaro_pe at p4_2
    show keitaro surprised1 at p4_2
    with move

    show seto_pe at p4_3
    show seto talking3 at p4_3
    show felix_pe at p4_4
    show felix normal1 at p4_4
    with dissolve

    voice audio.seto_v_greeting3c
    s "Hi, Keitaro!"

    voice audio.keitaro_v_oh3
    k "Oh! It’s Seto and Felix!"

    show keitaro talking1 at p4_2
    k "Looks like you two are ready for this activity as well, huh?"

    show seto thinking4 at p4_3
    voice audio.seto_v_thinking2a
    s "Well... I’d rather stay in our cabin and play my PnesP."

    show felix sigh1 at p4_4
    voice audio.felix_v_sigh2
    f "It’s really hot out here, isn’t it? I don’t want my skin to burn…"

    show hiro2_pe at p7_4b
    show hiro2 talking2 at p7_4b
    show keitaro_pe at p7_5b
    show keitaro surprised1 at p7_5b
    show seto_pe at p7_6b
    show seto amazed2 at p7_6b
    show felix_pe at p7_7b
    show felix surprised6 at p7_7b
    with move

    show natsumi_pe at p7_1b
    show natsumi talking1 at p7_1b
    show hunter_pe at p7_2b
    show hunter normal1 at p7_2b
    show yoichi_pe at p7_3b
    show yoichi smile1 at p7_3b
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Hi, everyone! We’re ready!"

    show hiro2 confused1 at p7_4b
    voice audio.hiro_v_impatient4
    hi "What took you guys so long?"

    show hunter sigh3 at p7_2b
    voice audio.hunter_v_sigh3
    hu "Natsumi was trying his best to get Yoichi dressed up for this activity…"

    show keitaro surprised3 at p7_5b
    voice audio.keitaro_v_yoichi2
    k "Y-Yoichi..?! Why aren’t you in your uniform yet?"

    hide yoichi_pe
    hide yoichi smile1
    show yoichi2_pe at p7_3b
    show yoichi2 confused1 at p7_3b
    voice audio.yoichi_v_confused1
    yi "What are you talking about? I’m already dressed up."

    show hiro2 annoyed2 at p7_4b
    voice audio.hiro_v_yoichi1
    hi "Yeah. Just from your waist down, Wolfboy."

    hide yoichi2_pe
    hide yoichi2 confused1
    show yoichi_pe at p7_3b
    show yoichi angry3 at p7_3b
    voice audio.yoichi_v_hah2
    yi "Hah! There’s no way anyone’s going to make me wear that shirt! That size is for babies!"

    show hiro2 playful2 at p7_4b
    voice audio.hiro_v_idea5
    hi "Why not go completely naked while you’re at it? Dogs don’t wear clothes, do they?"

    hide yoichi_pe
    hide yoichi angry3
    show yoichi2_pe at p7_3b
    show yoichi2 playful2 at p7_3b
    show natsumi sigh2 at p7_1b
    voice audio.yoichi_v_sigh2
    yi "I would if Mr. Perfect here wasn’t such a nagger."

    hide hiro2_pe
    hide hiro2 playful2
    show hiro_pe at p7_4b
    show hiro pout2 at p7_4b
    voice audio.hiro_v_hmph2
    hi "Hmph! Showoff!"

    hide hunter_pe
    hide hunter sigh3
    show hunter2_pe at p7_2b
    show hunter2 awkward1 at p7_2b
    show hunter_sweat2 at p7_2b
    voice audio.hunter_v_doubt2
    hu "Umm… I think we’re making this kind of awkward for Seto and Felix…"

    show natsumi surprised2 at p7_1b
    voice audio.natsumi_v_surprised1
    n "Oh! I didn’t know that you were friends with Seto and Felix, Keitaro!"

    show hiro grin2 at p7_4b
    voice audio.hiro_v_well1
    hi "Keitaro’s friends are our friends too! Isn’t that right?"

    show seto surprised6 at p7_6b
    voice audio.seto_v_thinking3b
    s "Hmm? I don’t mind! You guys are cool."

    show seto laugh1 at p7_6b
    voice audio.seto_v_laugh1c
    s "Like they say, the more the merrier!"

    show keitaro excited2 at p7_5b
    voice audio.keitaro_v_laugh6
    k "Say! What do you guys think about today’s activity? "

    voice audio.keitaro_v_excited2
    k "That obstacle course looks exciting! I’m sure we’re gonna have tons of fun!"

    show seto surprised1 at p7_6b
    voice audio.seto_v_excited1
    s "I see a swimming pool! I think I’ll do well there."

    show natsumi laugh1 at p7_1b
    voice audio.natsumi_v_yeah1
    n "Oh! Me too, Seto! I love swimming!"

    show seto talking3 at p7_6b
    voice audio.seto_v_conjunction3a
    s "That’s the only outdoor activity I find fun to be honest."

    show seto thinking3 at p7_6b
    s "Probably because my big brother used to toss me into the ocean."

    show natsumi talking1 at p7_1b
    voice audio.natsumi_v_laugh2
    n "I totally get what you mean! My big brother used to do that to me as well!"

    show seto relief4 at p7_6b
    voice audio.seto_v_laugh1d
    s "It’s like we had no choice but to learn how to swim, right?"

    show natsumi laugh3 at p7_1b
    voice audio.natsumi_v_laugh1
    n "Yeah! Hahaha!"

    show hunter2 worry2 at p7_2b
    voice audio.hunter_v_unsure5
    hu "I’m not sure if I’m gonna do well in any of the courses. I’m not really good with sports…"

    show felix worry2 at p7_7b
    voice audio.felix_v_hunter4
    f "I’m not good with sports either, Hunter… "

    show felix sigh2 at p7_7b
    voice audio.felix_v_conjunction3b2
    f "Actually… I don’t think I'll do well with anything that has to do with the outdoors…"

    hide yoichi2_pe
    hide yoichi2 playful2
    show yoichi_pe at p7_3b
    show yoichi confident2 at p7_3b
    voice audio.yoichi_v_confident3
    yi "Heh! This is all easy for me! You sissies can just sit down and watch my muscles do all the work!"

    show hiro annoyed3 at p7_4b
    voice audio.hiro_v_insult2
    hi "Don’t get so cocky, you meathead."

    show felix worry1 at p7_7b
    voice audio.felix_v_thinking2a
    f "D-Do Hiro and Yoichi really hate each other…?"

    show keitaro laugh2 at p7_5b
    voice audio.keitaro_v_laugh7
    k "Ah! No! Not at all! That’s how they always talk! You don’t have to worry, they’re really good friends!"

    hide hunter_sweat2
    show hunter2 compassion2 at p7_2b
    voice audio.hunter_v_compassion1b
    hu "You’ll get used to them too, Felix."

    voice audio.yoshinori_v_greeting1
    yo "ATTENTION!"

    show natsumi surprised3 at p7_1b
    voice audio.natsumi_v_surprised4c
    n "Ah! Scoutmaster Yoshi’s calling us for assembly!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_obstacle_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop

    show yuri_camp_cap at p4_1
    show yuri normal1 at p4_1
    show aiden_camp at p4_2
    show aiden normal1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show goro2_casual at p4_4
    show goro2 normal1 at p4_4

    voice audio.yoshinori_v_assemble1
    yo "Attention, everyone!"
    yo "Today is a wonderful day! A perfect day to have a very special activity!"

    show yoshinori excited1 at p4_3
    voice audio.yoshinori_v_excited1
    yo "To commemorate the completion of our new and improved obstacle course, we’ll be having our Camp Buddy Sportsfest!"
    yo "You will all be separated into teams of five and compete with other teams according to your cabin designations!"

    show yuri talking1 at p4_1
    voice audio.yuri_v_show1
    yu "We believe that all of you have gotten along well enough with your respective cabin-mates that we expect everyone today to work together as a team!"
    yu "All of you will be participating in a five-part race across the entire obstacle course!"

    show yuri grin1 at p4_1
    voice audio.yuri_v_giggle2
    yu "And you’ll be assigning an individual member to each specific race!"

    hide yoshinori_camp
    hide yoshinori excited1
    show yoshinori2_camp at p4_3
    show yoshinori2 talking2 at p4_3
    voice audio.yoshinori_v_conjunction5a
    yo "There won’t be any prize for this competition, so I’d like you all to take this opportunity to have fun with your buddies instead!"

    voice audio.yoshinori_v_conjunction3a
    yo "And last but not the least… Our president and owner of Camp Buddy, Goro Nomoru, is here with us today for this wonderful event!"

    show yoshinori2 excited1 at p4_3
    voice audio.yoshinori_v_aimforbest1
    yo "So, we’re expecting all of you to have a fair and orderly competition! Show us what you’ve learned, and work together as a team!"

    show yoshinori2 grin1 at p4_3
    voice audio.yoshinori_v_aiden3
    yo "Your coach, Aiden Flynn here will be the overseer for this contest of physical prowess!"
    yo "He will give you all a short briefing regarding this competition!"

    show aiden grin1 at p4_2
    voice audio.aiden_v_confident2
    a "Alright, Yoshi! I’ll take it from here!"

    show aiden talking1 at p4_2
    voice audio.aiden_v_conjunction1a
    a "This relay race will be composed of a hurdle race, wall climbing, swimming, monkey bars and rope climbing!"

    voice audio.aiden_v_needtodo1
    a "Like Ms. Yuri said, each member will be designated to a specific race! And the person to do the assigning will also be your assigned team leader!"
    a "Each group should pick a team leader based on who they all agree can lead them to victory!"

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at p4_2
    show aiden2 excited2 at p4_2
    voice audio.aiden_v_rush2
    a "You all have ten minutes to decide on your leaders, team setup and do some warm-up exercises before we officially begin!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_obstacle_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    show natsumi_pe at p5_1
    show natsumi normal1 at p5_1
    show hiro_pe at p5_2
    show hiro normal1 at p5_2
    show keitaro_pe at p5_3
    show keitaro confused1 at p5_3
    show hunter_pe at p5_4
    show hunter normal2 at p5_4
    show yoichi_pe at p5_5
    show yoichi normal1 at p5_5
    voice audio.keitaro_v_thinking5a
    k "I wonder who we’ll be competing with."

    voice audio.hunter_v_doubt1
    hu "They did mention that it’s based on our cabin designations."

    hide natsumi_pe
    hide natsumi normal1
    show natsumi2_pe at p5_1
    show natsumi2 thinking3 at p5_1
    voice audio.natsumi_v_thinking1
    n "Then that means the group on the other side of our cabin is our competition."

    show keitaro surprised1 at p5_3
    voice audio.keitaro_v_oh1
    k "That’s Taiga’s group, isn’t it?"

    hide natsumi2_pe
    hide natsumi2 thinking3
    show natsumi_pe at p5_1
    show natsumi normal1 at p5_1
    show hiro playful1 at p5_2
    voice audio.hiro_v_scheming1
    hi "They only have three members. And I bet no one else wants to team up with them."

    play music foolish_trio loop

    show natsumi_pe at p10_1
    show natsumi surprised1 at p10_1
    show hiro_pe at p10_2
    show hiro surprised2 at p10_2
    show keitaro_pe at p10_3
    show keitaro surprised2 at p10_3
    show hunter_pe at p10_4
    show hunter surprised4 at p10_4
    show yoichi_pe at p10_5
    show yoichi normal1 at p10_5
    with move

    show seto_pe at p10_6
    show seto normal2 at p10_6
    show lee_pe at p10_7
    show lee normal3 at p10_7
    show taiga_pe at p10_8
    show taiga talking4 at p10_8
    show eduard_pe at p10_9
    show eduard normal1 at p10_9
    show felix_pe at p10_10
    show felix normal3 at p10_10
    with dissolve


    voice audio.taiga_v_heh2
    t "Hah! This is our competition?"

    voice audio.taiga_v_insult1a
    t "What a bunch of dweebs! It's gonna be a piece of cake kicking your ass!"

    show eduard playful3 at p10_9
    voice audio.eduard_v_laugh2
    e "I’m sure it'll be easy for Taiga to beat them!"

    show lee normal3 at p10_7
    voice audio.lee_v_thinking1
    l "I calculate the probability of us winning to be at 99.99%% with Taiga on our team!"

    show hiro angry2 at p10_2
    voice audio.hiro_v_annoyed2
    hi "Can you believe this nerd!? He is so annoying! "
    hi "Let’s beat them up already, Wolfboy!"

    hide yoichi_pe
    hide yoichi normal1
    show yoichi2_pe at p10_5
    show yoichi2 confused3 at p10_5
    voice audio.yoichi_v_unimpressed3
    yi "Did you already forget why we’re here?"

    show yoichi2 angry2 at p10_5
    voice audio.yoichi_v_hiro9
    yi "You’re so dumb, Torch-head!"

    show natsumi confused2 at p10_1
    voice audio.natsumi_v_hiro4
    n "We’re here to show a great example of teamwork for Sir Goro, remember?"

    hide hiro_pe
    hide hiro angry2
    show hiro2_pe at p10_2
    show hiro2 sad2 at p10_2
    voice audio.hiro_v_surprised1b
    hi "Oh... Yeah…"

    show hiro2 worry1 at p10_2
    voice audio.hiro_v_worry2
    hi "And Seto, Felix? Why are you on Taiga’s team?! I thought we were friends!"

    show seto thinking1 at p10_6
    voice audio.seto_v_apology2b
    s "Sorry, dude. We had no choice. Yoshi assigned us here."

    show felix worry2 at p10_10
    voice audio.felix_v_thinking2c
    f "Our cabin only has the two of us in it... And Taiga's group needed two more."

    hide taiga_pe
    hide taiga talking4
    show taiga2_pe at p10_8
    show taiga2 relief3 at p10_8
    voice audio.taiga_v_happy1a
    t "I felt so bad for them I just had to take them in!"

    hide taiga2_pe
    hide taiga2 relief3
    show taiga_pe at p10_8
    show taiga talking4 at p10_8
    t "Don’t worry, you two are in good hands!"

    show taiga grin1 at p10_8
    voice audio.taiga_v_boastful1
    t "With the great Taiga leading this team, we’ll definitely win!"

    show yoichi2 normal1 at p10_5
    show keitaro talking2 at p10_3
    voice audio.keitaro_v_idea1
    k "How about we make a bet then, Taiga?"

    hide taiga_pe
    hide taiga grin1
    show taiga2_pe at p10_8
    show taiga2 confused1 at p10_8
    voice audio.taiga_v_question1b
    t "A what?"

    show keitaro angry1 at p10_3
    voice audio.keitaro_v_letssee1
    k "A bet. Whoever loses this race will have to do one thing the other team says."

    show natsumi panic1 at p10_1
    voice audio.natsumi_v_wait1
    n "W-Wait a minute, K-Keitaro! Are you sure about this?"

    hide taiga2_pe
    hide taiga2 confused1
    show taiga_pe at p10_8
    show taiga laugh1 at p10_8
    voice audio.taiga_v_agree2b
    t "HAHA! I accept your challenge! NO TAKEBACKS!"

    show taiga playful1 at p10_8
    t "You’ve just dug your own grave!"

    show taiga laugh2 at p10_8
    voice audio.taiga_v_laugh2b
    t "I knew you were dumb, but I didn’t know you were this DUMB! HAHAHA!!!"

    $ shuffle_menu()
    $ working = False
    menu:
        t "I knew you were dumb, but I didn’t know you were this DUMB! HAHAHA!!!{fast}"
        "We will win!":
            $ working = True
            show keitaro grin1 at p10_3
            voice audio.keitaro_v_laugh1
            k "We will win, Taiga."

            show taiga excited1 at p10_8
            voice audio.taiga_v_boastful2
            t "Hah! In your dreams, Keitaro!"

            show lee angry2 at p10_7
            voice audio.lee_v_confident1
            l "You are way too confident for your own good."
        "Let's have a clean competition!":
            $ working = True
            show keitaro grin1 at p10_3
            voice audio.keitaro_v_laugh1
            k "Let’s have a clean competition!"

            show eduard angry2 at p10_9
            voice audio.eduard_v_rage5
            e "How dare you imply that we’re cheaters!"

            show taiga playful2 at p10_8
            voice audio.taiga_v_scheming1
            t "No matter! Dirty or not, we’re gonna win for sure!!"
        "We'll show you the power of teamwork!":
            $ working = True
            show keitaro grin1 at p10_3
            voice audio.keitaro_v_confident2
            k "We’ll show you what teamwork can do!"

            show taiga playful1 at p10_8
            voice audio.taiga_v_worry1c
            t "Haha! Don’t be ridiculous!"

            hide taiga_pe
            hide taiga playful1
            show taiga2_pe at p10_8
            show taiga2 confused6 at p10_8
            t "You seriously think those people around you are your friends?"
        "Let's do our best and have fun!":
            $ score_taiga += 5
            $ working = True
            show keitaro talking1 at p10_3
            voice audio.keitaro_v_confident2
            k "Let’s just do our best and have fun! I believe in you!"

            show taiga surprised1 at p10_8
            voice audio.taiga_v_i3
            t "I-I always do my best!"

            hide taiga_pe
            hide taiga surprised1
            show taiga_pe_blush1 at p10_8
            show taiga angry6 at p10_8
            voice audio.taiga_v_angry3c1
            t "GRR! You’re really annoying!" with vpunch
    hide taiga2_pe
    hide taiga_pe_blush1
    hide taiga angry6
    hide taiga2 confused6
    show taiga_pe at p10_8
    show taiga panic6 at p10_8
    voice audio.taiga_v_insult3a
    t "I’ll fucking beat your ass to the ground! "

    show taiga grin2 at p10_8
    voice audio.taiga_v_goodbye1c
    t "See you at the finish line, losers!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)

    hide seto_pe
    hide seto thinking1
    hide lee_pe
    hide lee normal3
    hide taiga_pe
    hide taiga grin2
    hide eduard_pe
    hide eduard angry2
    hide eduard playful3
    hide felix_pe
    hide felix worry2
    with dissolve

    show natsumi_pe at p5_1
    show natsumi shy1 at p5_1
    show hiro2_pe at p5_2
    show hiro2 worry1 at p5_2
    show keitaro_pe at p5_3
    show keitaro normal1 at p5_3
    show hunter_pe at p5_4
    show hunter surprised4 at p5_4
    show yoichi2_pe at p5_5
    show yoichi2 normal1 at p5_5
    with move

    play music spring_bunny loop
    voice audio.natsumi_v_keitaro9a
    n "K-Keitaro, why did you make that bet?"

    voice audio.natsumi_v_unsure3
    n "Are you that sure we can even beat Taiga’s team?"

    show yoichi2 confident3 at p5_5
    voice audio.yoichi_v_hah2
    yi "Hah! I’m surprised Keitaro even had the guts to do it!"

    show hiro2 awkward3 at p5_2
    voice audio.hiro_v_relief1
    hi "I’m sure Keitaro has a plan on how to beat them."
    hi "So what’s our plan, Keitaro?"

    hide keitaro_pe
    hide keitaro normal1
    show keitaro2_pe at p5_3
    show keitaro2 compassion2 at p5_3
    voice audio.keitaro_v_apology1
    k "S-Sorry, but I don’t. Having a bet with him was my plan."

    show hiro2 panic2 at p5_2
    voice audio.hiro_v_panic1
    hi "Whattttt??!!!"
    hi "How the heck are we going to beat Taiga’s team?"

    voice audio.hiro_v_doubt4
    hi "Didn’t you see him? He looked so sure he’d win!"

    hide keitaro2_pe
    hide keitaro2 compassion2
    show keitaro_pe at p5_3
    show keitaro excited1 at p5_3
    voice audio.keitaro_v_dontworry2
    k "Then that means we just have to try harder."

    show hiro2 tired1 at p5_2
    voice audio.hiro_v_sigh1
    hi "Noooo…"

    hide keitaro_pe
    hide keitaro excited1
    show keitaro2_pe at p5_3
    show keitaro2 compassion1 at p5_3
    show hunter compassion1 at p5_4
    voice audio.hunter_v_sympathy4
    hu "Calm down, Hiro. Winning isn’t impossible."

    hide hunter_pe
    hide hunter compassion1
    show hunter2_pe at p5_4
    show hunter2 thinking1 at p5_4
    hu "Yes, Taiga is a formidable opponent but… "

    hide hunter2_pe
    hide hunter2 thinking1
    show hunter_pe at p5_4
    show hunter smile1 at p5_4
    voice audio.hunter_v_doubt2
    hu "We have a musclehead on our team."

    hide yoichi2_pe
    hide yoichi2 confident3
    show yoichi_pe at p5_5
    show yoichi pout1 at p5_5
    voice audio.yoichi_v_hey1
    yi "H-Hey!!"

    voice audio.hunter_v_natsumi1
    hu "…A-And Natsumi who was awarded with the swimming badge."

    show hunter sigh1 at p5_4
    voice audio.hunter_v_i1
    hu "And I might not be the best at sports, but I promise to do my best."

    show hiro2 surprised2 at p5_2
    show natsumi surprised1 at p5_1
    show yoichi confused2 at p5_5
    show hunter compassion3 at p5_4
    voice audio.hunter_v_confident2
    hu "I’m sure if we all just do our best, we have a really good shot at winning this race."

    voice audio.hunter_v_conjunction2a
    hu "If Keitaro is this confident in our teamwork, then we have nothing to be afraid of..."

    hide hiro2_pe
    hide hiro2 surprised2
    show hiro_pe at p5_2
    show hiro surprised1 at p5_2
    voice audio.hiro_v_amazed4
    hi "Wow! That’s a mouthful coming from you, Hunter!"

    show yoichi surprised1 at p5_5
    voice audio.yoichi_v_impressed2
    yi "Whoa! Who knew Twinkerbell could speak full sentences like that?"

    hide natsumi_pe
    hide natsumi surprised1
    show natsumi2_pe at p5_1
    show natsumi2 compassion2 at p5_1
    voice audio.natsumi_v_isee2
    n "I-I never thought of it that way…"

    show keitaro2 talking1 at p5_3
    voice audio.keitaro_v_agree3
    k "Everyone! Let’s just focus on winning this race."
    k "We need to decide on who’s going to be our team leader!!"

    hide natsumi2_pe
    hide natsumi2 compassion2
    show natsumi_pe at p5_1
    show natsumi confident1 at p5_1
    voice audio.natsumi_v_idea1
    n "It’s quite obvious who’s most suited for the job, right?"

    show natsumi laugh3 at p5_1
    voice audio.natsumi_v_laugh1
    n "I have the “Outstanding Leader” badge, so it should be me!"

    show yoichi annoyed3 at p5_5
    voice audio.yoichi_v_hey1
    yi "Hey! How come you get to be the leader all the time?! "

    voice audio.yoichi_v_natsumi2
    yi "You’re already a leader in everything!"

    show yoichi confident2 at p5_5
    voice audio.yoichi_v_confident4
    yi "I think that I should be the leader since this is a strength and stamina competition!"

    show yoichi laugh3 at p5_5
    yi "We all know who’s the strongest among us!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_hey2
    hi "H-Hey, there are more important things than that in this challenge!"

    show hiro annoyed4 at p5_2
    voice audio.hiro_v_disagree2
    hi "You can’t just use brute strength in everything, Wolfboy!"

    show hunter talking1 at p5_4
    voice audio.hunter_v_thinking4
    hu "How about we let Keitaro decide on who the leader should be."

    show natsumi normal1 at p5_1
    voice audio.natsumi_v_agree5a
    n "Fair enough."

    hide yoichi_pe
    hide yoichi laugh3
    show yoichi2_pe at p5_5
    show yoichi2 talking3 at p5_5
    voice audio.yoichi_v_agree2a
    yi "Alright."

    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_thinking1
    k "Our leader should be…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Our leader should be…{fast}"
        "Someone who is dedicated and reliable!":
            $ score_natsumi += 1
            $ working = True
            hide keitaro2_pe
            hide keitaro2 talking2
            show keitaro_pe at p5_3
            show keitaro talking2 at p5_3
            voice audio.keitaro_v_letssee1
            k "I think our team leader should be someone we can totally rely on."

            show yoichi2 pout1 at p5_5
            voice audio.yoichi_v_agree3b
            yi "Fine. Just say you want Natsumi to be our leader."

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide natsumi_pe
            hide natsumi normal1
            show natsumi2_pe at p5_1
            show natsumi2 compassion1 at p5_1
            voice audio.natsumi_v_thinking1
            n "I think what Keitaro is trying to say is, a good leader must be responsible."

            play music fireside_fast loop
            hide natsumi2_pe
            hide natsumi2 compassion1
            show natsumi_pe at p5_1
            show natsumi talking1 at p5_1
            voice audio.natsumi_v_idea1
            n "I for one think that Keitaro has what it takes to be a great leader as well."

            show natsumi laugh1 at p5_1
            voice audio.natsumi_v_encourage1
            n "Maybe you should go give it a try, Keitaro!"

            hide natsumi_pe
            hide natsumi laugh1
            show natsumi2_pe at p5_1
            show natsumi2 compassion1 at p5_1
            voice audio.natsumi_v_laugh1
            n "You’re the reason why we’re all united after all…"

            show hiro smile1 at p5_2
            voice audio.hiro_v_agree1
            hi "Ooh! I agree!"

            show hunter smile2 at p5_4
            voice audio.hunter_v_conjunction2c
            hu "I also think Keitaro would be a great leader for us."

            show yoichi2 confident1 at p5_5
            voice audio.yoichi_v_whatever2
            yi "I’m also fine taking orders from Keitaro only."
        "Someone who is physically strong!":
            $ score_yoichi += 1
            $ working = True
            hide keitaro2_pe
            hide keitaro2 talking2
            show keitaro_pe at p5_3
            show keitaro talking2 at p5_3
            voice audio.keitaro_v_letssee1
            k "I think our team leader should be someone who's really strong."
            k "This is a physical activity after all!"

            show natsumi thinking2 at p5_1
            voice audio.natsumi_v_thinking1
            n "Yoichi is clearly the strongest among us."

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show yoichi2 confused3 at p5_5
            voice audio.yoichi_v_gratitude3
            yi "Being a leader is good and all… But you know what?"

            play music fireside_fast loop
            hide yoichi2_pe
            hide yoichi2 confused3
            show yoichi_pe at p5_5
            show yoichi talking5 at p5_5
            voice audio.yoichi_v_encourage1
            yi "I think Keitaro is better off as a leader than me."

            show yoichi confident1 at p5_5
            voice audio.yoichi_v_hehe1
            yi "I don’t mind him ordering me around."

            show hiro smile1 at p5_2
            voice audio.hiro_v_agree1
            hi "Ooh! I agree!"

            hide natsumi_pe
            hide natsumi thinking2
            show natsumi2_pe at p5_1
            show natsumi2 smile1 at p5_1
            voice audio.natsumi_v_agree6a
            n "I have no objections either."

            show hunter smile2 at p5_4
            voice audio.hunter_v_agree1c
            hu "I also think Keitaro would be a great leader for us."
        "Someone who is calm and composed.":
            $ score_hunter += 1
            $ working = True
            hide keitaro2_pe
            hide keitaro2 talking2
            show keitaro_pe at p5_3
            show keitaro talking2 at p5_3
            voice audio.keitaro_v_letssee1
            k "I think someone calm and composed should be our team leader!"
            k "Someone who can handle any situation calmly without buckling under the pressure."

            hide hiro_pe
            hide hiro annoyed4
            show hiro2_pe at p5_2
            show hiro2 confused3 at p5_2
            voice audio.hiro_v_conjunction2c
            hi "Hunter analysed the situation calmly before."

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide hunter_pe
            hide hunter talking1
            show hunter2_pe at p5_4
            show hunter2 shy2 at p5_4
            voice audio.hunter_v_really1
            hu "I may be calm, but I don’t know if I’m fit to be the leader…"

            play music fireside_fast loop
            show hunter2 shy1 at p5_4
            voice audio.hunter_v_encourage1
            hu "I appreciate that you see my potential, Keitaro. But I think that you should be the team leader."

            hide hunter2_pe
            hide hunter2 shy1
            show hunter_pe at p5_4
            show hunter laugh3 at p5_4
            voice audio.hunter_v_laugh1
            hu "You’re always the one who unites us after all!"

            hide hiro2_pe
            hide hiro2 confused3
            show hiro_pe at p5_2
            show hiro smile1 at p5_2
            voice audio.hiro_v_agree1
            hi "Ooh! I agree!"

            hide natsumi_pe
            hide natsumi normal1
            show natsumi2_pe at p5_1
            show natsumi2 smile1 at p5_1
            voice audio.natsumi_v_agree6a
            n "I have no objections as well."

            show yoichi2 confident1 at p5_5
            voice audio.yoichi_v_whatever2
            yi "I’m also fine taking orders from Keitaro only."
        "Someone who communicates well!":
            $ score_hiro += 1
            $ working = True
            hide keitaro2_pe
            hide keitaro2 talking2
            show keitaro_pe at p5_3
            show keitaro talking2 at p5_3
            voice audio.keitaro_v_letssee1
            k "I think communication is the key to winning this competition."

            show natsumi talking2 at p5_1
            voice audio.natsumi_v_hiro3
            n "So, you mean someone like Hiro?"

            show yoichi2 playful2 at p5_5
            voice audio.yoichi_v_agree1
            yi "Yeah, he’s the blabber mouth in our group."

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show hiro surprised3 at p5_2
            voice audio.hiro_v_disagree2
            hi "M-Me? N-no! I’m not a very good leader…"

            play music fireside_fast loop
            show hiro relief4 at p5_2
            voice audio.hiro_v_encourage3
            hi "Thank you for believing in me Keitaro. But I think that you should be our leader!"

            show hiro grin1 at p5_2
            voice audio.hiro_v_laugh1
            hi "You’re obviously the reason why all of us are united!"

            hide natsumi talking2
            hide natsumi_pe
            show natsumi2_pe at p5_1
            show natsumi2 smile1 at p5_1
            voice audio.natsumi_v_agree3a
            n "I have no objections."

            show hunter smile2 at p5_4
            voice audio.hunter_v_agree1c
            hu "I also think Keitaro would be a great leader for us."

            show yoichi2 confident1 at p5_5
            voice audio.yoichi_v_whatever2
            yi "I’m also fine taking orders from Keitaro only."
    hide natsumi2_pe
    hide natsumi2 smile1
    hide natsumi2 compassion1
    show natsumi_pe at p5_1
    show natsumi grin1 at p5_1
    voice audio.natsumi_v_agree5a
    n "It’s decided then! Keitaro will be our team leader!"

    hide keitaro_pe
    hide keitaro talking2
    show keitaro2_pe at p5_3
    show keitaro2 compassion3 at p5_3
    voice audio.keitaro_v_gratitude1
    k "Ahhh… T-Thanks everyone!"
    k "I never thought all of you looked up to me this way."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_encourage1
    n "We do, Keitaro!"

    show hiro laugh1 at p5_2
    voice audio.hiro_v_laugh1
    hi "Haha! Today is your chance to prove yourself, Keitaro!"

    hide hunter_pe
    hide hunter smile2
    hide hunter laugh3
    show hunter2_pe at p5_4
    show hunter2 talking2 at p5_4
    voice audio.hunter_v_keitaro2
    hu "Where should we start, Keitaro?"

    hide keitaro2_pe
    hide keitaro2 compassion3
    show keitaro_pe at p5_3
    show keitaro awkward2 at p5_3
    voice audio.keitaro_v_aah2
    k "Ah, right...! So…"
    k "It's like Sir Aiden said: There's gonna be a hurdle race, wall climbing, a swimming match, a monkey bars race, and rope climbing."

    show keitaro talking2 at p5_3

    k "I have to assign each of you guys a role in the competing categories. But I want to know which ones you guys are most comfortable with first."

    hide hunter2_pe
    hide hunter2 talking2
    show hunter_pe at p5_4
    show hunter talking2 at p5_4
    voice audio.hunter_v_well1
    hu "W-Well, as long as it’s not too physical, I think I can pull it off…"

    hide hiro_pe
    hide hiro grin1
    hide hiro smile1
    show hiro2_pe at p5_2
    show hiro2 confused1 at p5_2
    voice audio.hiro_v_hunter5
    hi "What are you talking about, Hunter? This is a sports contest, all activities here are gonna be physical."

    hide yoichi_pe
    hide yoichi confident1
    show yoichi2_pe at p5_5
    show yoichi2 confident3 at p5_5
    voice audio.yoichi_v_hunter6e
    yi "Twinkerbell here is obviously the weakest link, so just give me the toughest one and my muscles will have this in the bag!"

    hide natsumi_pe
    hide natsumi talking1
    show natsumi2_pe at p5_1
    show natsumi2 sad2 at p5_1
    voice audio.natsumi_v_comeon1
    n "You guys don’t have to put it that way… "

    show hunter sad2 at p5_4
    voice audio.hunter_v_conjunction2c
    hu "No, I actually agree…! I don’t excel in any of these categories…"

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_guys1d
    k "Guys! Don’t say that! The race hasn’t even started yet. We should all believe in Hunter a little more!"
    k "Besides, we shouldn't argue over who's the best on our team! We all have to work together!"

    hide natsumi2_pe
    hide natsumi2 sad2
    show natsumi_pe at p5_1
    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "Keitaro's right! Besides, all that matters is that we have fun together!"

    show yoichi2 annoyed3 at p5_5
    voice audio.yoichi_v_apology3
    yi "Hmph. You won't be saying that if we lose this bet!"

    hide hiro2_pe
    hide hiro2 confused1
    show hiro_pe at p5_2
    show hiro talking1 at p5_2
    voice audio.hiro_v_keitaro1
    hi "Hey, Keitaro! Tell me any race you want me to be in and I’ll do it! You know how I’m pretty good at everything! "

    show yoichi2 annoyed4 at p5_5
    voice audio.yoichi_v_yeah3
    yi "Yeah, especially at being annoying."

    show hiro annoyed2 at p5_2
    voice audio.hiro_v_yoichi2
    hi "Whatever, Wolfboy!"

    hide yoichi2_pe
    hide yoichi2 annoyed4
    show yoichi_pe at p5_5
    show yoichi playful1 at p5_5
    voice audio.yoichi_v_confident2
    yi "If there's anyone here who's gonna ace this competition, it's gonna be me!"
    yi "This bod of mine will carry our team all the way to victory!"

    show hiro playful3 at p5_2
    voice audio.hiro_v_laugh3a
    hi "Pfft, your bod isn't anywhere near as big as your head."

    show keitaro confused1 at p5_3
    voice audio.keitaro_v_guys1e2
    k "Guys, we can’t be bickering like this. We gotta work together!"
    k "We should start deciding which roles each of us are gonna be participating in."

    show natsumi confident1 at p5_1
    voice audio.natsumi_v_confident1
    n "I volunteer for the swimming course, Keitaro! I’ve been swimming my entire life and I’m sure I’m fast enough when it comes to water!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_compliment1b
    k "Oh yeah! That’s great, Natsumi! "

    hide natsumi_pe
    hide natsumi confident1
    show natsumi2_pe at p5_1
    show natsumi2 talking4 at p5_1
    voice audio.natsumi_v_conjunction4
    n "Though if there is anyone who thinks they can do better, I can gladly give the position to them."

    hide yoichi_pe
    hide yoichi playful1
    show yoichi2_pe at p5_5
    show yoichi2 angry3 at p5_5
    voice audio.yoichi_v_disagree2
    yi "Nah, I hate getting wet."

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_agree5e
    k "Well, that settles it! Natsumi will be our official swimmer for the course!"

    hide natsumi2_pe
    hide natsumi2 talking4
    show natsumi_pe at p5_1
    show natsumi worry3 at p5_1
    voice audio.natsumi_v_unsure1
    n "F-Fair warning, though. In case I do lose my part of the race, I hope you guys will be able to forgive me..."

    show keitaro compassion3 at p5_3
    voice audio.keitaro_v_natsumi3
    k "What are you saying, Natsumi? Everyone knows you’re the best here! We’re sure you’ll win this one! "

    hide yoichi2_pe
    hide yoichi2 angry3
    show yoichi_pe at p5_5
    show yoichi playful3 at p5_5
    voice audio.yoichi_v_hah1
    yi "Hah! I wouldn’t say that if I were you, Keitaro. You don’t know how nervous Mr. Perfect over here gets when people expect so much from him."

    show natsumi angry2 at p5_1
    voice audio.natsumi_v_yoichi1
    n "Stop that, Yoichi…! "

    show keitaro surprised1 at p5_3
    voice audio.keitaro_v_idea1
    k "Oh! Speaking of Yoichi, I know two courses that could use his physical strength the most."
    k "The monkey bars and rope climbing. Is it okay if I place you in either one of those races?"

    hide yoichi_pe
    hide yoichi playful3
    show yoichi2_pe at p5_5
    show yoichi2 talking2 at p5_5
    voice audio.yoichi_v_agree2
    yi "Hmm… The monkey bars sound good to me. I can’t even imagine any of you doing that better than me."

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_okay1
    k "Okay, great! So, that leaves the hurdle race, wall climbing and rope climbing."

    show yoichi2 confused1 at p5_5
    voice audio.yoichi_v_hiro7
    yi "Why not give Torch-head the hurdle race? That needs stamina and endurance. And we all know he never runs out of that."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "Yeah, Hiro is an energetic guy. I’m sure he can outrun any opponent no matter who it is."

    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_annoyed5b2
    yi "The only downside is, he never shuts up. "

    show hiro angry1 at p5_2
    voice audio.hiro_v_hey2
    hi "Aww! Thank you, guys— HEY!"

    show keitaro laugh3 at p5_3
    voice audio.keitaro_v_laugh6
    k "Haha! If you think you can do it, then the hurdle race is all yours, Hiro!"

    show hiro grin3 at p5_2
    voice audio.hiro_v_confident2
    hi "Sure! I can handle that, no problem! "
    hi "I’m gonna ace this one for you, Keitaro~!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_conjunction1c
    k "Okay, now all that leaves us with is… "

    hide hunter_pe
    hide hunter sad2
    show hunter2_pe at p5_4
    show hunter2 shy2 at p5_4
    voice audio.hunter_v_mnn1c2
    hu "U-Um…"
    hu "Both of the remaining tasks involve… Heights…"

    show hunter2 worry2 at p5_4
    voice audio.hunter_v_i1
    hu "I’m scared of heights."

    hide yoichi2_pe
    hide yoichi2 annoyed2
    show yoichi_pe at p5_5
    show yoichi annoyed4 at p5_5
    voice audio.yoichi_v_hunter6c
    yi "Oh, come on, Twinkerbell! You should’ve said that in the first place! Not when everyone’s already picked a race!"

    show natsumi sad2 at p5_1
    voice audio.natsumi_v_hunter2a
    n "Do you want to switch courses with anyone, Hunter? "

    show hunter2 sad2 at p5_4
    voice audio.hunter_v_conjunction4a1
    hu "W-Well… To be honest, I’d probably underperform in any of the sports you guys chose too…"

    show keitaro worry1 at p5_3
    voice audio.keitaro_v_hunter7
    k "Don't say that, Hunter! I'm sure you can do it if you try!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_encourage1
    n "Yeah! If we all do our best, I'm sure it'll all turn out perfect!"

    show hiro talking1 at p5_2
    voice audio.hiro_v_idea2
    hi "If you want, you can switch races with me since mine doesn't involve any heights!"

    show hunter2 worry1 at p5_4
    voice audio.hunter_v_hiro10
    hu "N-No, it's alright Hiro! You should stick with the course that you're best at!"

    show natsumi sad1 at p5_1
    voice audio.natsumi_v_unsure3
    n "Are you sure you don’t want to switch, Hunter?"

    hide hunter2_pe
    hide hunter2 worry1
    show hunter_pe at p5_4
    show hunter laugh2 at p5_4
    voice audio.hunter_v_confident2
    hu "Y-Yeah, I'll be fine! I'm sure I'll be able to manage it, thanks to you guys!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree5a
    k "Alright! Then that just leaves me the rope climbing! I think I can handle that!"

    show hiro talking2 at p5_2
    voice audio.hiro_v_impressed1
    hi "Cool! Now that we have a plan all laid out, I think I’m starting to have a good feeling about this race."
    hi "We might really have a shot at this!"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_amazed2
    n "Keitaro is a great leader! I can see how well he's thought all of our tasks through!"

    show keitaro smile1 at p5_3
    k "{i}(Everyone looked up to me as their leader... they were all really relying on me...){/i}"
    k "{i}(While I was assigning roles, I noticed that everyone had their own strengths and weaknesses, but there was one person who looked like they really needed my help before we got started...){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(While I was assigning roles, I noticed that everyone had their own strengths and weaknesses, but there was one person who looked like they really needed my help before we got started...){fast}{/i}"
        "We're doing this for each other!":
            $ working = True
            $ score_hiro += 1
            show keitaro talking2 at p5_3
            show hiro compassion1 at p5_2
            voice audio.keitaro_v_guys1d
            k "Remember, guys! We’re doing this for each other, for everyone here in Camp Buddy!"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show keitaro grin1 at p5_3
            voice audio.keitaro_v_rush2
            k "I want to spend my greatest summer with all of you, so let’s give it all we’ve got!"
        "There's nothing to be afraid of!":
            $ working = True
            $ score_hunter += 1
            show keitaro talking2 at p5_3
            show hunter compassion2 at p5_4
            voice audio.keitaro_v_guys1a
            k "I know the thought of having this place close down and not being able to spend our summer here with our friends can be scary…"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show keitaro grin1 at p5_3
            voice audio.keitaro_v_dontworry2
            k "But there’s nothing we should be afraid of, knowing that we’re gonna give it all we’ve got!"
        "Let's work together like a family!":
            $ working = True
            $ score_yoichi += 1
            show keitaro talking2 at p5_3
            show yoichi relief3 at p5_5
            voice audio.keitaro_v_guys1d
            k "It’s time to prove to the scoutmasters that we see each other as a family already!"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show keitaro grin1 at p5_3
            voice audio.keitaro_v_rush2
            k "So let’s all work together and give it all we’ve got!"
        "Winning or losing doesn't matter!":
            $ working = True
            $ score_natsumi += 1
            show keitaro talking2 at p5_3
            show natsumi compassion2 at p5_1
            voice audio.keitaro_v_guys1a
            k "Winning or losing doesn’t matter as long as we do our best!"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show keitaro grin1 at p5_3
            voice audio.keitaro_v_dontworry2
            k "We can prove to the scoutmasters how much we’ve all grown, so let’s just give it all we’ve got!"

    if score_hiro > score_yoichi and score_hiro > score_natsumi and score_hiro > score_hunter and score_hiro > score_taiga:
        jump day8_hiro
    if score_yoichi > score_hiro and score_yoichi > score_natsumi and score_yoichi > score_hunter and score_yoichi > score_taiga:
        jump day8_yoichi
    if score_hunter > score_hiro and score_hunter > score_natsumi and score_hunter > score_yoichi and score_hunter > score_taiga:
        jump day8_hunter
    if score_natsumi > score_hiro and score_natsumi > score_hunter and score_natsumi > score_yoichi and score_natsumi > score_taiga:
        jump day8_natsumi
    if score_taiga > score_hiro and score_taiga > score_natsumi and score_taiga > score_hunter and score_taiga > score_yoichi:
        jump day8_taiga
    else:
        $ route = renpy.random.randint(1,5)
        if route == 1:
            jump day8_hiro
        if route == 2:
            jump day8_natsumi
        if route == 3:
            jump day8_yoichi
        if route == 4:
            jump day8_hunter
        if route == 5:
            jump day8_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
