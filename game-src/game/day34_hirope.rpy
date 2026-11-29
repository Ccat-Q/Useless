label day34_hirope:
    $ day = timeline_day34
    $ day_num = "Day 34"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 sigh1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"
    k "Oh, wow… I woke up pretty late again…"

    show keitaro2_sleep at left2
    show keitaro2 sigh1 at left2
    with move

    show hiro_sleep at right2
    show hiro talking2 at right2
    voice audio.hiro_v_keitaro11
    hi "Good morning, Keitaro~"

    hide keitaro2_sleep
    hide keitaro2 sigh1
    show keitaro_sleep at left2
    show keitaro panic2 at left2
    voice audio.keitaro_v_aah3
    k "Wah…! What are you doing in my bed, Hiro?"

    hide hiro_sleep
    hide hiro talking2
    show hiro2_sleep at right2
    show hiro2 laugh2 at right2
    voice audio.hiro_v_laugh2
    hi "We slept together, silly~ I was waiting for you to wake up!"

    show keitaro panic1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah..! Where’s everybody?"

    hide hiro2_sleep
    hide hiro2 laugh2
    show hiro_sleep at right2
    show hiro surprised1 at right2
    voice audio.hiro_v_surprised1a
    hi "Oh! They’re already at the mess hall having breakfast! I told them to let you sleep in a little longer, as always~"

    hide keitaro_sleep
    hide keitaro panic1
    show keitaro2_sleep at left2
    show keitaro2 compassion3 at left2
    voice audio.keitaro_v_aww1
    k "Aww, you didn’t have to do that. You keep spoiling me, Hiro."

    hide hiro_sleep
    hide hiro surprised1
    show hiro2_sleep at right2
    show hiro2 talking1 at right2
    voice audio.hiro_v_hey4
    hi "Hey, I’m just making the most of our time together! Like you said, we only have a little while left before we all leave camp."

    hide keitaro2_sleep
    hide keitaro2 compassion3
    show keitaro_sleep at left2
    show keitaro angry1 at left2
    voice audio.keitaro_v_hiro7
    k "Don’t say it like that, Hiro. I’m sure we’ll find a way to keep seeing each other even after Camp Buddy!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction1c
    k "Anyway, let’s get dressed and catch up with everybody else! I’m sure you’re hungry too!"

    hide hiro2_sleep
    hide hiro2 talking1
    show hiro_sleep at right2
    show hiro talking2 at right2
    voice audio.hiro_v_mykeitaro1
    hi "Haha, I guess you really do know me like the back of your hand! That’s my Keitaro~"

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

    show keitaro_camp at p4_1
    show keitaro normal1 at p4_1
    show hiro_camp at p4_2
    show hiro normal1 at p4_2
    show felix_camp at p4_4
    show felix talking3 at p4_4
    voice audio.felix_v_greeting3d
    f "Oh! Hi, guys."

    show keitaro_camp at left
    show keitaro talking1 at left
    show hiro_camp at center
    show hiro normal1 at center
    show felix_camp at right
    show felix talking3 at right
    with move

    voice audio.keitaro_v_greeting2
    k "Hello, Felix!"
    k "We’re heading over to the mess hall for breakfast. Do you want to come along with us?"

    show felix thinking1 at right
    voice audio.felix_v_apology3
    f "I’m sorry, but I can’t tag along right now. I’m waiting for my dad to show up."

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at center
    show hiro2 confused3 at center
    voice audio.hiro_v_question3
    hi "Eh? Is he gonna pick you up early? "

    show felix awkward1 at right
    voice audio.felix_v_thinking2c
    f "Umm… It’s not like that. My dad is actually just visiting to check out the camp. "
    f "I’ve been telling him stories about how much fun I’ve been having here. I figured it’d be nice to invite him here before the term ends so he can see for himself."

    show keitaro talking1 at left
    voice audio.keitaro_v_oh3
    k "Oh! That’s really nice, Felix!"

    show felix shy1 at right
    voice audio.felix_v_thinking1b
    f "I’m kind of worried, though… The scoutmasters aren’t here to welcome him… I don’t want my dad to think that the scoutmasters are lazy and don’t take care of the camp…"

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at center
    show hiro laugh1 at center
    voice audio.hiro_v_laugh2
    hi "Haha! I don’t think your dad will assume anything like that, Felix! "

    show keitaro surprised1 at left
    voice audio.keitaro_v_idea1
    k "Oh, I know! How about we go to the scoutmaster’s office and tell the scoutmasters about your dad’s visit?"

    show felix talking4 at right
    voice audio.felix_v_agree3c
    f "That sounds good, Keitaro!"

    show hiro laugh1 at center
    voice audio.hiro_v_laugh2
    hi "Haha! I guess you were just scared to go to the scoutmasters by yourself!"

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
    play music outdoors loop
    play bgsound birds loop

    show felix_camp at p4_1
    show felix normal1 at p4_1
    show hiro_camp at p4_2
    show hiro normal1 at p4_2
    show keitaro_camp at p4_3
    show keitaro talking1 at p4_3
    show goro_camp at p4_4
    show goro normal1 at p4_4
    voice audio.keitaro_v_greeting5a
    k "Good morning, sir!"

    show goro talking3 at p4_4
    voice audio.goro_v_greeting5
    g "Oh! Good morning, boys. What brings you here so early in the morning?"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_goro3
    k "Sir Goro, if you aren’t busy, Felix wanted to ask you something."

    show goro confused2 at p4_4
    voice audio.goro_v_question1
    g "Hmm? What is it, lad?"

    show felix talking4 at p4_1
    voice audio.felix_v_agree1a
    f "Ah..! Y-Yes..! Well…"
    f "I invited my dad to visit Camp Buddy today to check it out… And I was wondering if at least one of the scoutmasters could welcome him and give him a tour…"

    show goro normal2 at p4_4
    voice audio.goro_v_agree3a
    g "No problem, Felix. I’ll go and tell Yuri and the others to attend to your father, alright?"

    show goro talking7 at p4_4
    g "Let me just finish my morning coffee, and I’ll get on it right away."
    g "You boys run along and enjoy the rest of the day."

    show felix talking3 at p4_1
    voice audio.felix_v_gratitude1a
    f "T-Thank you, sir..!"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p4_2
    show hiro2 talking2 at p4_2
    voice audio.hiro_v_boastful2
    hi "See, Felix? There’s nothing to worry about after all~"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_gratitude3a
    k "Thank you again, sir! We’ll be on our way!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide felix_camp
    hide felix talking3
    hide hiro2_camp
    hide hiro2 talking2
    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show goro_camp at center
    show goro confused1 at center
    with move

    voice audio.goro_v_thinking1a
    g "A parental visit, eh? It’s been a while since that happened."
    g "I have to look at his data sheet first so I’ll know how to cater to him properly while we give them a tour…"

    show goro sigh2 at center
    play sound filecabinet
    g "*yawn*"

    show goro confused1 at center
    voice audio.goro_v_thinking2a
    g "Hmm… let’s see… Who was that scout again…?"
    g "Ah, Felix Clermont…"

    show goro confused2 at center
    voice audio.goro_v_confused3b
    g "Clermont…?"

    hide goro_camp
    hide goro confused2
    show goro2_camp at center
    show goro2 panic3 at center
    voice audio.goro_v_angry1c
    g "WHAT?!!!" with vpunch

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
    play music summer_beetle loop
    play bgsound birds loop

    show keitaro_camp at left
    show keitaro normal1 at left
    show hiro_camp at center
    show hiro normal1 at center
    show felix_camp at right
    show felix talking3 at right
    voice audio.felix_v_gratitude2b
    f "Thanks for coming with me, guys."

    show keitaro talking1 at left
    voice audio.keitaro_v_response2
    k "No problem, Felix!"

    show felix sad1 at right
    voice audio.felix_v_conjunction3b2
    f "I’m not used to talking up front to people like that. My dad can be just as intimidating as Sir Goro."
    f "Older people are always so serious and busy…"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at center
    show hiro2 confused1 at center
    voice audio.hiro_v_thinking3a
    hi "Hmm.. that makes me wonder. What does your dad do, Felix?"

    show felix talking1 at right
    voice audio.felix_v_conjunction2c
    f "Well… my dad is an author with his own publishing company."

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Wow! That’s awesome! I've always admired people who could write!"

    show hiro2 talking1 at center
    voice audio.hiro_v_surprised1a
    hi "Oh, so your dad is like famous or something?"

    show felix compassion2 at right
    voice audio.felix_v_agree1d
    f "I guess you could say that… He has sold over a million books worldwide and sponsored a lot of other independent authors as well."

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at center
    show hiro talking2 at center
    voice audio.hiro_v_surprised1b
    hi "Oh, so that explains why you’re so rich, Felix! "

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at center
    show hiro2 confused1 at center
    voice audio.hiro_v_conjunction5
    hi "Why did you join Camp Buddy, anyway? Someone like you should be in some kind of prestigious summer class, right?"

    show felix talking5 at right
    voice audio.felix_v_conjunction2c
    f "Well… I was always bullied at school for getting special treatment from the teachers, even though I went to an exclusive private school… "
    f "My dad thought it was best to have private tutors come over, so I’ve been taught at home for a really long time."

    show felix talking2 at right
    voice audio.felix_v_thinking1b
    f "I got so used to staying at home that I didn’t even go outside anymore… It made my dad worry so much that he thought he might have been depriving me of any fun."
    f "That’s when he came across an online article about this place and asked me if I wanted to spend my summer vacation here."

    show felix laugh1 at right
    voice audio.felix_v_laugh1a
    f "I thought trying something new like this may not be so bad, so I agreed to do it."

    show felix talking3 at right
    voice audio.felix_v_but1c
    f "However, I tried to keep my family profile a secret since I didn’t want the same thing that happened to me at school to happen here…"

    show keitaro confused1 at left
    voice audio.keitaro_v_oh4
    k "Oh… Are you sure it’s alright for you to tell us all of this, Felix?"

    show felix compassion1 at right
    voice audio.felix_v_compassion4d
    f "It’s okay. You guys are my friends. Even if you did know, I don’t think it would have changed the way you see me."
    f "I’m just happy to get the same treatment as everyone else and finally feel like a normal person."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at center
    show hiro laugh1 at center
    voice audio.hiro_v_laugh2
    hi "Haha! It must be really nice living the dream life though, Felix! You get to have whatever you want, anytime you want it!"

    show felix talking1 at right
    voice audio.felix_v_disagree1a
    f "That’s not true, Hiro… I never had real friends until I met all of you guys… "
    f "I know I’m not good at socializing… And on top of that I know I was obnoxious at first, complaining about almost everything…"

    show felix thinking1 at right
    voice audio.felix_v_thinking1b
    f "If it were any other people, they would’ve left me right away. In fact, the people who stuck around me back then were only after my money…"

    show felix compassion1 at right
    voice audio.felix_v_but1c
    f "Well… my father’s money…"
    f "But like I said..! Everything is different here! I couldn’t really ask for more."

    show keitaro talking1 at left
    voice audio.keitaro_v_laugh7
    k "I’m so glad that you think that way, Felix! All of us learned a lot from each other here!"

    show felix talking4 at right
    voice audio.felix_v_agree1a
    f "You’re right. That’s why I thought my dad should really see this place for himself!"
    f "He needs to see just how good of an investment Camp Buddy can be!"

    show keitaro confused3 at left
    voice audio.keitaro_v_surprised7
    k "Ehh…? What do you mean, Felix?"

    show felix grin2 at right
    voice audio.felix_v_conjunction2a
    f "Well… When everyone was busy with the fundraising and advertisement campaign, I wanted to help out in any way I could too…"

    show felix talking3 at right
    voice audio.felix_v_thinking1b
    f "I know the campaign was successful, but I still didn’t want to leave the camp without helping…"
    f "I explained the situation to my dad and asked him if he could help out the camp financially…"

    show hiro surprised3 at center
    voice audio.hiro_v_panic3
    hi "You did what?!"

    show keitaro amazed2 at left
    voice audio.keitaro_v_amazed4
    k "That’s unbelievable, Felix..! Did you tell the scoutmasters about this yet?"

    show felix talking1 at right
    voice audio.felix_v_conjunction2c
    f "I haven’t yet… I didn’t have enough time to explain it fully to Sir Goro before."
    f "That’s why I’m really worried about my dad’s visit. I wanted to impress him enough to persuade him to sponsor the camp."

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Oh wow, Felix, that’s great news! I’m sure the scoutmasters will impress him!"

    show felix worry1 at right
    voice audio.felix_v_thinking1b
    f "Let’s just hope we don’t run into any trouble…"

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
    play music outdoors loop
    play bgsound birds loop

    show yuri_camp at p4_1
    show yuri surprised1 at p4_1
    show goro2_camp at p4_2
    show goro2 amazed2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori surprised1 at p4_3
    show aiden2_camp at p4_4
    show aiden2 surprised1 at p4_4
    voice audio.goro_v_amazed3b
    g "I-I… I can’t believe this! I can’t believe HE is actually going to visit our camp!"

    show yuri angry3 at p4_1
    voice audio.yuri_v_goro1c
    yu "D-Dad! Calm down! Tell us what’s going on first!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_agree4a
    yo "Yeah, sir. I haven’t seen you this excited in a long time."

    show aiden2 annoyed2 at p4_4
    voice audio.aiden_v_sigh3c
    a "Sheesh, Gramps! Is that guy like a supermodel or something?"

    show goro2 angry2 at p4_2
    voice audio.goro_v_confused3c
    g "Weren’t you three listening? Mr. William Clermont will be visiting the camp!"

    show yuri surprised2 at p4_1
    voice audio.yuri_v_fear1
    yu "W-What?! The ‘Sir William Clermont’?!"

    show yoshinori confused2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "I’m sorry, but I’m not following. Who is this William Clermont?"

    show yuri talking1 at p4_1
    voice audio.yuri_v_conjunction5a
    yu "He’s an award-winning novel author and publisher! And if I’m not mistaken, he’s also one of the top ten wealthiest personalities in the world!"
    yu "My dad is an absolute, die-hard fan of Mr. Clermont!"

    show yuri talking3 at p4_1
    voice audio.yuri_v_conjunction2
    yu "Actually, I have to say, his works are really top-notch! I’ve read most of them from Dad’s collection!"

    show yoshinori confused1 at p4_3
    voice audio.yoshinori_v_worry1b
    yo "Are you sure this is the same person, sir?"

    show goro2 talking6 at p4_2
    voice audio.goro_v_agree6
    g "I’m definitely sure! I pulled up our records and it seems that Mr. Clermont’s only son is enrolled in this batch!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_surprised4a
    yo "Oh! You mean Felix?"

    show goro2 talking3 at p4_2
    voice audio.goro_v_agree5
    g "That’s right!"

    show yuri thinking1 at p4_1
    voice audio.yuri_v_suspicious1
    yu "Hmm… That explains why Felix seems to be new to everything that’s going on around here…"
    yu "I wonder why someone so wealthy would send their only son to such a run-down camp like this, though?"

    show yoshinori thinking1 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "To be fair, the camp had a great reputation up until last year! We’ve been an outstanding, model summer camp for the last two decades!"
    yo "I can understand Mr. Clermont entrusting his son to us! But what I’m not sure of is why he would want to visit us."

    show goro2 grin1 at p4_2
    voice audio.goro_v_laugh2
    g "I’m not sure either, but it doesn’t matter! I get to finally meet Mr. Clermont in person!"

    show yuri talking2 at p4_1
    voice audio.yuri_v_thinking1
    yu "Don’t get your hopes up too much, Dad. He’s probably here to visit his son, not the camp."

    show goro2 talking3 at p4_2
    voice audio.goro_v_cocky4
    g "I might actually get him to sign my collection of his books while he’s here! "
    g "I’ve actually just bought and finished his newest work!"

    hide aiden2_camp
    hide aiden2 annoyed2
    show aiden_camp at p4_4
    show aiden compassion5 at p4_4
    voice audio.aiden_v_goro16
    a "Relax, Gramps! "
    a "Now we know where Yuri's obsession over things came from…"

    show yoshinori compassion1 at p4_3
    voice audio.yoshinori_v_laugh2
    yo "I guess you could say that, Aiden."

    show goro2 talking5 at p4_2
    voice audio.goro_v_conjunction1c
    g "Anyway! Let’s make sure the entire camp is spotless and everything is in order before he arrives!"
    g "We have to make sure and impress him!"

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
    play music warm_touch loop
    play bgsound messhall loop

    show hiro_camp at p6_1
    show hiro normal1 at p6_1
    show keitaro_camp at p6_2
    show keitaro normal1 at p6_2
    show natsumi_camp at p6_4
    show natsumi surprised2 at p6_4
    show hunter_camp at p6_5
    show hunter normal1 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    voice audio.natsumi_v_surprised1
    n "Oh! There they are!"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_hey1
    yi "Oi, Frogboy, Torch-head! We’re over here!"


    show natsumi_camp at p5_1
    show natsumi surprised2 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show hunter_camp at p5_4
    show hunter talking2 at p5_4
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    with move

    voice audio.hunter_v_suspicious2
    hu "We got you two some lunch. Sorry, it’s gotten a bit cold already…"

    show keitaro smile1 at p5_3
    voice audio.keitaro_v_compassion9
    k "It’s alright, Hunter! Thank you!"

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_impressed2
    n "You two woke up later than usual!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_5
    show yoichi2 playful3 at p5_5
    voice audio.yoichi_v_hah1
    yi "Heh! They were probably fooling around in the cabin since no one else was around!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_shush1
    hi "Oh shut up, Wolfboy! We’re not as wild as you!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_well2
    k "We actually got caught up helping Felix on our way here."

    show natsumi shy2 at p5_1
    voice audio.natsumi_v_surprised2
    n "Oh, did he run into trouble?"

    show hiro talking3 at p5_2
    voice audio.hiro_v_disagree2
    hi "Nothing like that. He was just waiting for his dad to show up."

    show natsumi confused2 at p5_1
    voice audio.natsumi_v_doubt2
    n "His dad is going to visit the camp?"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p5_3
    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_agree4b
    k "Yeah. We actually visited the scoutmasters with him to let them know about the visit. "
    k "Apparently, his dad wants to check out our camp before this season ends!"

    show yoichi2 confused3 at p5_5
    voice audio.yoichi_v_confused1
    yi "Huh? Why would he wanna come here out of the blue?"

    hide hiro_camp
    hide hiro talking3
    show hiro2_camp at p5_2
    show hiro2 talking1 at p5_2
    voice audio.hiro_v_thinking1
    hi "Felix told us about his dad planning to do some investment thingy in Camp Buddy. Who knows, maybe Felix’s dad could really help the camp with its money problems!"

    show natsumi surprised3 at p5_1
    voice audio.natsumi_v_doubt1
    n "Whoa! Really?! Just who is Felix’s dad anyways?"

    show hunter talking3 at p5_4
    voice audio.hunter_v_surprised2
    hu "Oh, Mr. Clermont is one of the best-selling authors around the world. He’s a billionaire."

    show yoichi2 talking1 at p5_5
    voice audio.yoichi_v_confused1
    yi "H-How could you say that with a straight face?! "

    show natsumi surprised3 at p5_1
    voice audio.natsumi_v_question3c
    n "W-What? I never knew…"

    show hiro2 confused1 at p5_2
    voice audio.hiro_v_hunter5
    hi "How did you know about that, Hunter? Did Felix tell you before?"

    hide hunter_camp
    hide hunter talking3
    show hunter2_camp at p5_4
    show hunter2 talking2 at p5_4
    voice audio.hunter_v_boastful2
    hu "No. I’ve known about it since I heard Felix’s last name. I’ve read some of his father’s books."

    hide natsumi_camp
    hide natsumi surprised3
    show natsumi2_camp at p5_1
    show natsumi2 thinking1 at p5_1
    voice audio.natsumi_v_isee2
    n "Now, everything about Felix makes sense…"

    show yoichi2 talking1 at p5_5
    voice audio.yoichi_v_impressed1
    yi "We all knew he was rich. But not this rich!"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p5_4
    show hunter laugh1 at p5_4
    voice audio.hunter_v_laugh2
    hu "It’s great news that his father is a potential investor, though. If he offers a sponsorship, that would probably help liquidate all the camp’s financial liabilities."

    show yoichi2 sigh1 at p5_5
    voice audio.yoichi_v_sigh1
    yi "There we go again. Spouting business words that only you guys can understand."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_2
    show hiro compassion3 at p5_2
    voice audio.hiro_v_yoichi2
    hi "Heh~ I know, right Wolfboy? Let’s just pretend we understand! Haha!"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p5_3
    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh1
    k "Hahaha! All Hunter is saying is that we could really use the help Felix’s dad can give if he sees Camp Buddy as a worthwhile investment. "

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p5_1
    show natsumi talking1 at p5_1
    voice audio.natsumi_v_happy2a
    n "I’m not sure why Mr. Clermont would think otherwise! Camp Buddy is a great place after all!"

    hide hunter_camp
    hide hunter laugh1
    show hunter2_camp at p5_4
    show hunter2 confused3 at p5_4
    voice audio.hunter_v_suspicious4
    hu "Do the scoutmasters know about this already?"

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_denial7c2
    k "I don’t think so, but it shouldn’t matter! They treat all visitors with the same amount of respect, no matter who they are!"

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_agree3a
    n "That’s right! Mr. Clermont can also see for himself just how friendly and well mannered the campers are!"

    hide hunter2_camp
    hide hunter2 confused3
    show hunter_camp at p5_4
    show hunter confused1 at p5_4
    voice audio.hunter_v_conjunction1c2
    hu "By the way, if you don’t mind me asking… What happened between you and Hiro yesterday…? We were really worried about the two of you…"

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_agree3a
    n "Oh yeah… Hunter’s right! You two haven’t really told us anything! Now I’m really curious too!"

    hide hiro_camp
    hide hiro compassion3
    show hiro2_camp at p5_2
    show hiro2 awkward3 at p5_2
    voice audio.hiro_v_conjunction2d
    hi "Ahehe… Well… It’s kinda embarrassing…"

    show natsumi confused2 at p5_1
    voice audio.natsumi_v_comeon2
    n "Come on! You can tell us!"

    show hiro2 awkward1 at p5_2
    voice audio.hiro_v_keitaro10
    hi "K-Keitaro… help me out here, will you…?"

    hide keitaro_camp
    hide keitaro laugh2
    show keitaro2_camp_blush1 at p5_3
    show keitaro2 compassion3 at p5_3
    voice audio.keitaro_v_well2
    k "Ahh… Well… "
    k "Hiro and I are kinda together now…"

    show hunter surprised1 at p5_4
    voice audio.hunter_v_surprised1
    hu "*gasp*"

    show natsumi amazed1 at p5_1
    voice audio.natsumi_v_doubt1
    n "No way! You two are finally official?!"

    show yoichi2 annoyed3 at p5_5
    voice audio.yoichi_v_thinking1
    yi "Why am I not surprised?"

    show hunter amazed2 at p5_4
    voice audio.hunter_v_agree4b2
    hu "I’m so happy for you two! We were so worried about the both of you yesterday… Looks like everything went well."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_celebrate1
    n "We’ve been waiting for so long! So congratulations, you two!"

    hide keitaro2_camp_blush1
    hide keitaro2 compassion3
    show keitaro_camp_blush1 at p5_3
    show keitaro smile1 at p5_3
    voice audio.keitaro_v_gratitude3c
    k "T-Thank you, everyone…"

    hide yoichi2_camp
    hide yoichi2 annoyed3
    show yoichi_camp at p5_5
    show yoichi talking2 at p5_5
    voice audio.yoichi_v_hah2
    yi "You finally had the guts to confess, Torch-head!"

    hide hiro2_camp
    hide hiro2 awkward1
    show hiro_camp_blush1 at p5_2
    show hiro shy2 at p5_2
    voice audio.hiro_v_hey1
    hi "Don’t say it out loud, Wolfboy… It’s embarrassing…"

    show keitaro laugh1 at p5_3
    voice audio.keitaro_v_laugh4
    k "I don’t mind if everyone knows about us, Hiro. I’m proud to be your boyfriend."

    show natsumi compassion1 at p5_1
    voice audio.natsumi_v_aww1
    n "This is so romantic! I’m so happy for the two of you!"
    n "Ah~ I wonder if I’ll ever find romance like this…"

    hide yoichi_camp
    hide yoichi talking2
    show yoichi2_camp at p5_5
    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_natsumi7
    yi "I doubt that, Mr. Perfect. Unless you somehow find a way to hook up with a mop."

    show hiro_camp_blush1 at p5_1
    show hiro shy2 at p5_1
    show keitaro_camp_blush1 at p5_2
    show keitaro laugh1 at p5_2
    show hunter_camp at p5_3
    show hunter amazed2 at p5_3
    show natsumi_camp at p5_4
    show natsumi amazed1 at p5_4
    with move

    voice audio.natsumi_v_idea1
    n "Maybe we should be together like them, Yoichi!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_5
    show yoichi panic1 at p5_5
    voice audio.yoichi_v_doubt3a2
    yi "EW! What the hell?! Get away from me!"

    show natsumi playful1 at p5_4
    voice audio.natsumi_v_comeon2
    n "Come on, Yoichi! Just a hug!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_hey2
    yi "Don’t touch me, you weirdo! You’re creeping the hell out of me!"

    hide hunter_camp
    hide hunter amazed2
    show hunter2_camp at p5_3
    show hunter2 laugh2 at p5_3
    voice audio.hunter_v_err1b
    hu "Rejected."

    show hiro laugh3 at p5_1
    voice audio.hiro_v_laugh1
    hi "Hahaha!!!"

    scene cg black with fade
    k "{i}I’m so glad my friends are so supportive of me and Hiro.{/i}"
    k "{i}I’m really going to miss everyone here and the good times we spent together.{/i}"
    k "{i}Oh, and speaking of good times… I should really update my journal! I don’t think I’ll have any other day to write an entry! {/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show keitaro_camp_camera at center
    show keitaro smile1 at center
    voice audio.keitaro_v_agree5d
    k "There we go! I’ve finished updating my journal!"

    show cg_fade at truecenter
    show fx_newjournal at fx_pos with Dissolve(0.25)

    k "{i}(I can’t believe that this new journal is almost full as well.){/i}"
    k "{i}(When I first came to Camp Buddy, the only thing on my mind was to make as many great memories as possible.){/i}"
    k "{i}(I wanted to keep those memories forever with the pictures I took and everything I wrote in my journal.){/i}"
    k "{i}(But when my first journal was ruined, I thought the memories I tried to preserve were gone as well.){/i}"
    k "{i}(I was wrong.){/i}"
    k "{i}(Everyone put their heart into making this new journal. It’s proof that all the times we spent together were remembered and always will be.){/i}"
    k "{i}(To think that all of this happened in just the one month I’ve been staying here.){/i}"
    k "{i}(And now that there’s just a day left before the camp ends…){/i}"

    hide cg_fade
    hide fx_newjournal
    with dissolve

    show keitaro relief4 at center
    voice audio.keitaro_v_relief2
    k "Phew…! I guess I’m thinking about this a lot more than I should."

    show keitaro_camp_camera at p4_1
    show keitaro awkward1 at p4_1
    with move

    show goro2_camp at p4_2
    show goro2 talking3 at p4_2
    show william_casual at p4_3
    show william normal1 at p4_3
    show felix_camp at p4_4
    show felix normal1 at p4_4
    with dissolve

    voice audio.goro_v_william1
    g "And here’s one of the lodging cabins for our campers!"
    g "Complete with all basic facilities every camper needs and always well maintained!"

    show william smile1 at p4_3
    voice audio.william_v_amazed1a
    w "Interesting. It seems like everything is in good shape around here."

    show goro2 talking6 at p4_2
    voice audio.goro_v_agree5
    g "Yes, indeed! Ahaha…"

    show felix surprised1 at p4_4
    voice audio.felix_v_keitaro2
    f "Oh, Keitaro! You’re here!"

    show keitaro awkward2 at p4_1
    voice audio.keitaro_v_aah2
    k "A-Ah..!"

    show felix laugh2 at p4_4
    voice audio.felix_v_dad1d
    f "Dad! I’d like you to meet Keitaro! He’s one of my friends that I told you about!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_oh3
    k "Oh! It’s nice to meet you, Mr. Clermont!"

    show william talking3 at p4_3
    voice audio.william_v_keitaro1
    w "Ah, Keitaro! I’ve heard a lot of stories about you."

    show felix talking3 at p4_4
    voice audio.felix_v_conjunction3d1
    f "Keitaro here is like a leader among us! I can safely say that, if it weren’t for him, I wouldn’t be so close with everyone else!"

    show keitaro panic1 at p4_1
    voice audio.keitaro_v_aah2
    k "A-Ah, Felix. It’s not like that, really..."

    show felix laugh1 at p4_4
    voice audio.felix_v_dad1a1
    f "I really want to be like Keitaro, Dad! He listens to everyone’s opinions and always tries to understand his fellow campers!"

    hide goro2_camp
    hide goro2 talking6
    show goro_camp at p4_2
    show goro talking3 at p4_2
    voice audio.goro_v_agree6
    g "I can’t help but agree with you, Felix. Keitaro here is a shining example of the spirit of this camp."

    show william talking3 at p4_3
    voice audio.william_v_agree1a
    w "I can see that. I’ve never seen my son introduce someone with such confidence."
    w "Keitaro, please accept my personal gratitude for being a true friend to my son."

    hide keitaro_camp_camera
    hide keitaro panic1
    show keitaro2_camp_camera at p4_1
    show keitaro2 shy1 at p4_1
    voice audio.keitaro_v_aah3
    k "A-Aah… You’re welcome, sir. But really, I can’t take all the credit."

    show keitaro2 laugh2 at p4_1
    k "Here at Camp Buddy, we all work together, scoutmasters and scouts alike."

    show william laugh2 at p4_3
    voice audio.william_v_laugh2
    w "Hahaha! I admire your humility!"
    w "But if you’d pardon the shift in topic, I can’t help but notice that book you’re carrying, Keitaro."

    hide keitaro2_camp_camera
    hide keitaro2 laugh2
    show keitaro_camp_camera at p4_1
    show keitaro talking2 at p4_1
    voice audio.keitaro_v_oh3
    k "Oh! It’s my journal, Mr. Clermont! "

    show william excited2 at p4_3
    voice audio.william_v_thinking2b
    w "A journal, you say? I see we may have an aspiring writer here then."

    show keitaro laugh1 at p4_1
    voice audio.keitaro_v_laugh4
    k "It’s nowhere near as good as your professional works, Mr. Clermont! I usually just write about all the memories I’ve shared with everyone here in Camp Buddy!"
    k "I get a little help from all my friends too whenever I update my journal! So it’s really a team effort!"

    show felix excited1 at p4_4
    voice audio.felix_v_dad1b
    f "Dad! Keitaro here is quite the photographer as well! "

    show william talking3 at p4_3
    voice audio.william_v_isee1b
    w "Oh really? That explains that camera then."

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_yessir1a
    k "Yes, sir! It’s a little hobby of mine, and I use some of the pictures I take to decorate my journal like a scrapbook!"
    k "This journal was actually a welcoming gift from the scoutmasters too!"

    show william talking4 at p4_3
    voice audio.william_v_impressed1a
    w "Impressive. I didn’t know how nurturing you were of your scouts’ creativity here, Mr. Nomoru!"

    show goro confident2 at p4_2
    voice audio.goro_v_conjunction4a
    g "It’s not just creativity, Mr. Clermont! We let our campers engage in activities that fit all their interests in order for them to excel at what they are most passionate about!"

    show william talking2 at p4_3
    voice audio.william_v_isee1a
    w "I see!"
    w "I know it’s your personal article, Keitaro. But may I take a peek?"

    voice audio.keitaro_v_sure1
    k "Sure thing, Mr. Clermont! You’re just in time, since I finished updating it before you guys entered!"
    k "*hands over the journal*"

    show william_casual at p4_2
    show william normal1 at p4_2
    show goro_camp at p4_3
    show goro confident2 at p4_3
    with move

    play sound pageflip
    w "..."

    play sound pageflip
    show william smile1 at p4_2
    voice audio.william_v_thinking1a
    w "Mmmhhhmm…"

    play sound pageflip
    show william talking1 at p4_2
    voice audio.william_v_happy1a
    w "Very interesting."

    play sound pageflip
    show william normal2 at p4_2
    w "..."
    w "......"
    w "........."

    show goro talking3 at p4_3
    voice audio.goro_v_william2
    g "U-Umm… Mr. Clermont…? We can continue the tour now…"

    show william talking3 at p4_2
    voice audio.william_v_wait1a
    w "Hold on."

    play sound pageflip
    show william smile2 at p4_2
    w "..."

    play sound pageflip
    show william laugh2 at p4_2
    voice audio.william_v_laugh2
    w "Hahaha…"

    show william normal2 at p4_2
    w "..."

    show william_casual at p4_3
    show william normal2 at p4_3
    show goro_camp at p4_2
    show goro talking2 at p4_2
    with move

    voice audio.goro_v_calling3
    g "Hey… Mr. Clermont seems to be enjoying your journal… Just what did you write in there…?"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p4_1
    show keitaro2 thinking1 at p4_1
    voice audio.keitaro_v_thinking2
    k "U-Umm… Well—"

    show william laugh1 at p4_3
    voice audio.william_v_laugh3
    w "Haha! You’re quite a passionate writer, Keitaro!"
    w "I enjoyed the stories you put in your journal! They give off that innocent, boyhood expression that I feel is lacking in my own books."

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at p4_1
    show keitaro amazed1 at p4_1
    voice audio.keitaro_v_amazed1
    k "Wow! It’s an honor to hear that from you, Mr. Clermont!"

    show william talking3 at p4_3
    voice audio.william_v_impressed1a
    w "You and your friends have done well!"
    w "Ah, I really wish that I could just sit back and read what you’ve cooked up in this little book of yours!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_compassion9
    k "Oh I don’t really mind, Mr. Clermont! You can borrow it if you like!"
    k "I won’t be adding any entries for the rest of the day, anyway!"

    show william excited1 at p4_3
    voice audio.william_v_amazed1a
    w "Oh, splendid! You truly are one interesting boy!"

    voice audio.william_v_goro1
    w "Mr. Nomoru, is it possible that you escort me to a quarter where I can just enjoy this book with a nice cup of tea by my side?"

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_2
    show goro2 talking5 at p4_2
    voice audio.goro_v_william1
    g "But Mr. Clermont, the tour isn’t finished yet…!"

    show william laugh1 at p4_3
    voice audio.william_v_laugh1
    w "Hahaha! It’s quite alright. I’ve seen enough!"

    voice audio.william_v_keitaro1
    w "Keitaro, I will return your journal as soon as I finish reading it! Thank you very much again for lending it to me!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_response1
    k "You’re welcome, Mr. Clermont!"

    show william talking3 at p4_3
    voice audio.william_v_goodbye1a
    w "Now, if you’ll excuse us."

    show goro2 talking4 at p4_2
    voice audio.goro_v_agree3a
    g "This way, please."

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
    play music time_to_get_some_rest loop
    play bgsound night loop

    show yuri_camp at p4_1
    show yuri worry4 at p4_1
    show goro_camp at p4_2
    show goro sad1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    show aiden2_camp at p4_4
    show aiden2 normal1 at p4_4
    voice audio.yuri_v_worry1
    yu "What happened, Dad? Why do you look so down?"

    show goro sigh1 at p4_2
    voice audio.goro_v_sigh3
    g "*sigh* I’m just thinking about my tour with Mr. Clermont."

    show yuri confused2 at p4_1
    voice audio.yuri_v_thinking1
    yu "Oh, how did it go?"

    show goro sad4 at p4_2
    voice audio.goro_v_thinking2a
    g "I-It went alright… He just stopped halfway through the tour."

    show yuri confused3 at p4_1
    voice audio.yuri_v_question2
    yu "Huh…? What happened?"

    show goro talking1 at p4_2
    voice audio.goro_v_conjunction4a
    g "Well… I was just showing him around the camp the whole day. It was uneventful until we arrived at Cabin One."
    g "We met Keitaro inside, and he was holding his journal. Mr. Clermont was intrigued and asked Keitaro if he could borrow it for a while. "

    show goro confused1 at p4_2

    g "He then halted the tour just to rest and read Keitaro’s journal with some tea."

    show yoshinori confused3 at p4_3
    voice audio.yoshinori_v_disagree2
    yo "What’s wrong with that, sir? It sounds like it went well to me."

    show goro sad4 at p4_2
    voice audio.goro_v_conjunction4c
    g "I’m just afraid that I might have overworked him or something…"

    show yuri talking2 at p4_1
    voice audio.yuri_v_counsel3a
    yu "Dad, I think you’re being too paranoid about it! I’m sure he just really enjoyed Keitaro’s journal!"

    show aiden2 playful4 at p4_4
    voice audio.aiden_v_scheming2
    a "Or maybe he read something inappropriate! Like the time where Taiga snapped a photo of your butt!"

    hide goro_camp
    hide goro sad4
    show goro2_camp at p4_2
    show goro2 surprised3 at p4_2
    g "...!"

    show yuri angry2 at p4_1
    voice audio.yuri_v_annoyed2
    yu "Aiden! You’re not helping!"

    show yoshinori talking5 at p4_3
    voice audio.yoshinori_v_sir1a2
    yo "Let’s not worry about it too much, sir. Maybe he’s tired, just like you said. He’s a pretty busy man after all."

    show yuri talking1 at p4_1
    voice audio.yuri_v_agree1a
    yu "Yoshi’s right! And you’ve had a long day too!"
    yu "So, why don’t you go and get some sleep, Dad? We still have huge plans for the campers tomorrow after all!"

    hide goro2_camp
    hide goro2 surprised3
    show goro_camp at p4_2
    show goro sigh2 at p4_2
    voice audio.goro_v_sigh3
    g "*sigh* Maybe I should send him an email apologizing at lea-"

    show goro_camp at p10_10
    show goro sigh2 at p10_10
    show yuri_camp at p10_10
    show yuri angry1 at p10_10
    with move

    hide goro_camp
    hide goro sigh2
    with moveoutright

    voice audio.yuri_v_insult3
    yu "Sleeeeeeeep."

    show yuri_camp at left
    show yuri angry1 at left
    show yoshinori_camp at center
    show yoshinori talking5 at center
    show aiden2_camp at right
    show aiden2 playful2 at right
    with move

    voice audio.aiden_v_scheming1
    a "Hehe~ Your dad is a total fanboy of this Clermont guy, eh?"
    a "I guess it runs in the blood!"

    show yuri angry6 at left
    voice audio.yuri_v_fear1
    yu "You’re making it sound like it’s a bad thing, Aiden! Hmph!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, let’s all get some rest as well. We have to be ready tomorrow for our final activity with the scouts!"

    hide aiden2_camp
    hide aiden2 playful2
    show aiden_camp at right
    show aiden talking1 at right
    voice audio.aiden_v_agree5f
    a "Yeah, you’re right! I’m already beat from cleaning the entire place for that Clermont guy!"

    hide yoshinori_camp
    hide yoshinori talking1
    hide aiden_camp
    hide aiden talking1
    with dissolve

    show yuri_camp at center
    show yuri talking5 at center
    with move

    voice audio.yuri_v_conjunction5a
    yu "Well, I should close up this place before I head out—"

    play sound phone
    show yuri confused2 at center
    voice audio.yuri_v_surprised1b
    yu "Oh, who could that be…?"

    show yuri talking2 at center
    voice audio.yuri_v_surprised1a
    yu "E-Eh?! Mr. Clermont?!"

    show yuri talking1 at center
    voice audio.yuri_v_yessir1a
    yu "Y-Yes! I’ll go get my dad right away!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day35_hirope
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
