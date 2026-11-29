label day34_hunterge:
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
    show keitaro2 tired1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show keitaro2 awkward1 at center
    k "Oh, wow… Looks like I fell asleep while I was writing in my journal…"

    show keitaro2_sleep at left2
    show keitaro2 sigh1 at left2
    with move

    show hunter_sleep at right2
    show hunter thinking2 at right2
    with dissolve

    hu "..."

    hide keitaro2_sleep
    hide keitaro2 sigh1
    show keitaro_sleep at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "O-Oh… Hunter fell asleep beside me…"

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at left2
    show keitaro2 smile1 at left2
    voice audio.keitaro_v_laugh4
    k "Aww, he’s so cute…"

    hide hunter_sleep
    hide hunter thinking2
    show hunter2_sleep at right2
    show hunter2 tired2 at right2
    voice audio.hunter_v_yawn1b2
    hu "*yawn* Good morning, Keitaro."

    hide keitaro2_sleep
    hide keitaro2 smile1
    show keitaro_sleep at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_greeting5a
    k "Good morning, Hunter~ "
    k "It’s so nice to wake up and see you right next to me in the morning~"

    hide hunter2_sleep
    hide hunter2 tired2
    show hunter_sleep at right2
    show hunter surprised2 at right2
    voice audio.hunter_v_panic7d1
    hu "Ah, I fell asleep right in the middle of writing in your journal…!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha, it’s okay, Hunter! I fell asleep too."

    show hunter shy1 at right2
    voice audio.hunter_v_conjunction4b1
    hu "I guess both of us were really tired after yesterday…"

    hide keitaro_sleep
    hide keitaro laugh2
    show keitaro2_sleep at left2
    show keitaro2 talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah, yesterday was kind of a huge emotional roller coaster, wasn’t it?"

    show hunter laugh1 at right2
    voice audio.hunter_v_laugh1
    hu "Haha, yeah…"

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "Hmm… Where is everyone, though?"

    hide hunter_sleep
    hide hunter laugh1
    show hunter2_sleep at right2
    show hunter2 thinking1 at right2
    voice audio.hunter_v_thinking1
    hu "Ah… They’re probably getting some breakfast right about now."

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at left2
    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking2
    k "I wonder why they didn’t wake us up?"

    show hunter2 awkward1 at right2
    voice audio.hunter_v_doubt2
    hu "Umm… maybe it’s because… they saw us sleeping together and didn’t want to disturb us?"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_oh3
    k "Oh...! Haha, right…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "Well, it can’t be helped! We are boyfriends now, aren’t we, Hunter?"

    hide hunter2_sleep
    hide hunter2 awkward1
    show hunter_sleep_blush1 at right2
    show hunter shy1 at right2
    voice audio.hunter_v_agree5a
    hu "A-Aah… Yes… But… that’s embarrassing, Keitaro…"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh1
    k "Haha! But it’s true~! Don’t you like getting called my boyfriend?"

    show hunter compassion4 at right2
    voice audio.hunter_v_conjunction4b2
    hu "W-Well… I guess I’m just not used to hearing it, haha!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Hunter. I’m sure you will!"

    hide hunter_sleep_blush1
    hide hunter compassion4
    show hunter_sleep at right2
    show hunter laugh1 at right2
    voice audio.hunter_v_laugh3
    hu "Hahaha… I never imagined having a boyfriend… I’m so glad that it’s you, Keitaro."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_aww1
    k "Aww~ Me too, Hunter!"

    show hunter compassion4 at right2
    voice audio.hunter_v_laugh2
    hu "If Yoichi was here, he’d probably yell at us for being so cheesy again."

    show keitaro laugh1 at left2
    voice audio.keitaro_v_oh3
    k "Oh, definitely! Hahaha!"

    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking5a
    k "I guess we should both get changed and join everyone for breakfast, huh?"

    show hunter smile1 at right2
    voice audio.hunter_v_agree3d1
    hu "Alright!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show keitaro_camp at p4_1
    show keitaro normal1 at p4_1
    show hunter_camp at p4_2
    show hunter normal1 at p4_2
    show felix_camp at p4_4
    show felix talking3 at p4_4
    voice audio.felix_v_greeting3d
    f "Oh! Hi, guys."

    show keitaro_camp at left
    show keitaro talking1 at left
    show hunter_camp at center
    show hunter normal1 at center
    show felix_camp at right
    show felix talking3 at right
    with move

    voice audio.keitaro_v_greeting2
    k "Hello, Felix!"
    k "We’re heading over to the mess hall for lunch. Do you wanna come along with us?"

    show felix thinking1 at right
    voice audio.felix_v_apology3
    f "I’m sorry, but I can’t tag along right now. I’m waiting for my dad to show up."

    show hunter surprised1 at center
    voice audio.hunter_v_surprised1
    hu "Oh, right. You were talking about him yesterday."
    hu "I hope he’s not here to pick you up…"

    show felix awkward1 at right
    voice audio.felix_v_thinking2c
    f "Haha… It’s nothing like that at all, Hunter. My dad is actually just visiting to check out the camp. "
    f "I’ve been telling him stories about how much fun I’ve been having here. I figured it’d be nice to invite him here before the term ends so he can see for himself."

    show keitaro talking1 at left
    voice audio.keitaro_v_oh3
    k "Oh! That’s really nice, Felix!"

    show felix shy1 at right
    voice audio.felix_v_thinking1b
    f "I’m kind of worried, though… The scoutmasters aren’t here to welcome him… I don’t want my dad to think that the scoutmasters are lazy and don’t take care of the camp…"

    show hunter shy1 at center
    voice audio.hunter_v_thinking1
    hu "I don’t think your dad will assume anything like that, Felix! "

    show keitaro surprised1 at left
    voice audio.keitaro_v_idea1
    k "Oh, I know! How about we go to the scoutmaster’s office and tell the scoutmasters about your dad’s visit?"

    show felix talking4 at right
    voice audio.felix_v_agree3c
    f "That sounds good, Keitaro!"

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
    show hunter_camp at p4_2
    show hunter normal1 at p4_2
    show keitaro_camp at p4_3
    show keitaro talking1 at p4_3
    show goro_camp at p4_4
    show goro normal1 at p4_4
    voice audio.keitaro_v_greeting5a
    k "Good morning, sir!"

    show goro talking3 at p4_4
    voice audio.goro_v_greeting5
    g "Good morning, scouts!"

    hide goro_camp
    hide goro talking3
    show goro2_camp at p4_4
    show goro2 talking5 at p4_4
    voice audio.goro_v_hunter1d
    g "And welcome back Mr. Springfield. I heard the good news. I’m so relieved to hear you’re finishing the camp term with us."

    show hunter smile1 at p4_2
    voice audio.hunter_v_yessir1a
    hu "A-Ah…! Yes, sir! And it’s all my pleasure!"

    show goro2 talking6 at p4_4
    voice audio.goro_v_impressed2a
    g "We’re all so proud of you for telling your parents everything they needed to hear! "

    show goro2 talking8 at p4_4
    voice audio.goro_v_conjunction2a
    g "And even though they haven’t fully decided on letting you go to art school, I’m glad to hear they’re considering it at least."
    g "Yuri told me all about it last night! "

    show hunter talking1 at p4_2
    voice audio.hunter_v_gratitude2
    hu "I guess I have you to thank for the opportunity too, sir!"

    hide goro2_camp
    hide goro2 talking8
    show goro_camp at p4_4
    show goro confused2 at p4_4
    voice audio.goro_v_conjunction1c
    g "So? What brings you all here at the office? "

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_goro3
    k "Ah, Sir Goro, if you aren’t busy, Felix here actually wanted to ask you something."

    show goro confused2 at p4_4
    voice audio.goro_v_question1
    g "Hmm? What is it, lad?"

    show felix talking4 at p4_1
    voice audio.felix_v_agree1a
    f "Ah..! Y-Yes..! Well…"
    f "I invited my dad to visit Camp Buddy today to check it out… And I was wondering if at least one of the scoutmasters could welcome him and give him a tour…"

    show goro normal2 at p4_4
    voice audio.goro_v_thinking2a
    g "No problem, Felix. I’ll go and tell Yuri and the others to attend to your father, alright?"

    show goro talking7 at p4_4
    g "Let me just finish my morning coffee, and I’ll get on it right away."
    g "You boys run along and enjoy the rest of the day."

    show felix talking3 at p4_1
    voice audio.felix_v_gratitude1a
    f "T-Thank you, sir..!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_gratitude3d
    k "Thank you again, sir! We’ll be on our way!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide felix_camp
    hide felix talking3
    hide hunter_camp
    hide hunter talking1
    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show goro_camp at center
    show goro confused1 at center
    with move

    voice audio.goro_v_thinking1a
    g "Another visit from a parent, I see. "
    g "I’ll have to take a quick glance at the scout’s data first, so we know how to cater to his father properly once we give them the tour…"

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
    show hunter_camp at center
    show hunter normal1 at center
    show felix_camp at right
    show felix talking3 at right
    voice audio.felix_v_gratitude2b
    f "Thanks for coming with me, guys."

    show keitaro talking1 at left
    voice audio.keitaro_v_response2
    k "No problem, Felix!"

    show hunter laugh2 at center
    voice audio.hunter_v_laugh2
    hu "See, Felix? There’s nothing to worry about~ Sir Goro can actually be one of the nicest people around!"

    show felix sad1 at right
    voice audio.felix_v_conjunction3b2
    f "I’m just not used to talking to people so up front like that. My dad can be just as intimidating as Sir Goro sometimes."
    f "Older people are always so serious and busy…"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at left
    show keitaro2 thinking1 at left
    voice audio.keitaro_v_thinking5a
    k "Hmm… it really makes me wonder, though. What does your dad do, Felix?"

    show felix talking1 at right
    voice audio.felix_v_conjunction2c
    f "Well… my dad is an author with his own publishing company."

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at left
    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Wow! That’s awesome! I've always admired people who could write!"

    show hunter amazed1 at center
    voice audio.hunter_v_amazed2
    hu "It’s really nice of Mr. William Clermont to come and visit. Would it be alright if I got his signature?"

    show keitaro surprised1 at left
    voice audio.keitaro_v_question5
    k "W-What? You know Felix’s father?! "

    show hunter talking2 at center
    voice audio.hunter_v_agree4d1
    hu "Y-Yeah, he’s the author of one of my favorite books."

    show felix amazed1 at right
    voice audio.felix_v_amazed1c
    f "O-Oh, wow! You knew who I was this whole time, Hunter?"

    show hunter smile1 at center
    voice audio.hunter_v_conjunction2b
    hu "Well, actually, I didn’t… I just figured it out for myself recently. Hahaha!"

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Whoa! So, your father’s famous, Felix?"

    show felix compassion2 at right
    voice audio.felix_v_agree1d
    f "I guess you could say that… He has sold over a million books worldwide and sponsored a lot of other independent authors as well."

    show keitaro laugh2 at left
    voice audio.keitaro_v_oh4
    k "Oh, so that explains why you’re so rich, Felix! "

    hide keitaro_camp
    hide keitaro laugh2
    show keitaro2_camp at left
    show keitaro2 thinking1 at left
    voice audio.keitaro_v_thinking5a
    k "Why did you join Camp Buddy, anyway? Shouldn’t someone like you be in some kind of prestigious summer class?"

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

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at left
    show keitaro confused1 at left
    voice audio.keitaro_v_oh4
    k "Oh… Are you sure it’s alright for you to tell us all of this, Felix?"

    show felix compassion1 at right
    voice audio.felix_v_compassion4d
    f "It’s okay. You guys are my friends. Even if you did know, I don’t think it would have changed the way you see me."
    f "And Hunter already knows either way. He’s just choosing not to make a big deal about it…"
    f "I’m just happy to get the same treatment as everyone else and finally feel like a normal person."

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh1
    k "Haha! It must be really nice living that kind of dream life though, Felix! You get to have whatever you want, anytime you want it!"

    show felix talking1 at right
    voice audio.felix_v_disagree1a
    f "That’s not true, Keitaro… I never had real friends until I met all of you guys…"
    f "I know I’m not good at socializing… And on top of that I know I was obnoxious at first, complaining about almost everything… "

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
    f "You’re right. That’s why I thought my dad should really see this place for himself! "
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

    show hunter talking2 at center
    voice audio.hunter_v_surprised2
    hu "Oh… So that's why Mr. Clermont is visiting…"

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
    voice audio.goro_v_agree5
    g "I’m definitely sure! I pulled up our records and it seems that Mr. Clermont’s only son is enrolled in this batch!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_surprised4a
    yo "Oh! You mean Felix?"

    show goro2 talking3 at p4_2
    voice audio.goro_v_agree6
    g "That’s right!"

    show yuri thinking1 at p4_1
    voice audio.yuri_v_suspicious1
    yu "Hmm… That explains why Felix seems to be new to everything that’s going on around here…"
    yu "I wonder why someone so wealthy would send their only son to such a run-down camp like this, though?"

    show yoshinori thinking1 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "To be fair, the camp had a great reputation up until last year! We’ve been an outstanding model summer camp for the last two decades!"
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

    show hunter_camp at p6_1
    show hunter normal1 at p6_1
    show keitaro_camp at p6_2
    show keitaro normal1 at p6_2
    show natsumi_camp at p6_4
    show natsumi surprised2 at p6_4
    show hiro_camp at p6_5
    show hiro normal1 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    voice audio.natsumi_v_surprised1
    n "Oh! There they are!"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_hey1
    yi "Oi, Frogboy, Twinkerbell! Over here!"

    show natsumi_camp at p5_1
    show natsumi laugh2 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show hunter_camp at p5_4
    show hunter talking2 at p5_4
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    with move

    voice audio.natsumi_v_laugh2
    n "You two just looked so adorable sleeping together, we didn’t bother to wake you guys up~"
    n "Seeing you guys all cuddled up and hugging each other~ It was just so cute!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_5
    show yoichi2 annoyed4 at p5_5
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh, gimme a break, Mr. Perfect! I feel like I’m gonna barf just from watching these two get all mushy with each other. "

    show hiro confused1 at p5_2
    voice audio.hiro_v_impatient2
    hi "What took you guys so long, anyway? We got you two some lunch… but it might be a little cold by now."

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_gratitude3a
    k "Oh! Thank you, Hiro! "

    show hunter talking2 at p5_4
    voice audio.hunter_v_apology6b2
    hu "I’m sorry if we’re a little late. We actually got caught up helping Felix on our way here."

    show natsumi shy2 at p5_1
    voice audio.natsumi_v_surprised2
    n "Oh, did he run into trouble?"

    show hunter talking3 at p5_4
    voice audio.hunter_v_disagree2
    hu "Nothing like that. He was just waiting for his dad to show up."

    show yoichi2 confused1 at p5_5
    voice audio.yoichi_v_confused1
    yi "Huh? Don’t tell me he’s gonna get pulled out too. If there’s gonna be drama again, count me out."

    show keitaro thinking2 at p5_3
    voice audio.keitaro_v_thinking5a
    k "We thought that was the case too, but he told us it was just going to be a visit."

    show natsumi confused2 at p5_1
    voice audio.natsumi_v_doubt2
    n "His dad is going to visit the camp?"

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at p5_3
    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_agree4b
    k "Yeah. We actually visited the scoutmasters with him to let them know about the visit. "
    k "Apparently, his dad wants to check out our camp before this season ends!"

    hide hiro_camp
    hide hiro confused1
    show hiro2_camp at p5_2
    show hiro2 confused1 at p5_2
    voice audio.hiro_v_question1
    hi "Huh? Why would he wanna come here out of the blue?"

    show hunter smile1 at p5_4
    voice audio.hunter_v_conjunction4b1
    hu "Felix told us that his dad was actually planning to invest in Camp Buddy. "

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at p5_4
    show hunter2 thinking1 at p5_4
    voice audio.hunter_v_doubt2
    hu "I think he’s here to evaluate the camp’s status, right now…"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p5_3
    show keitaro talking2 at p5_3
    voice audio.keitaro_v_well1
    k "Who knows? Maybe Felix’s dad really could help the camp with its money problems!"

    show natsumi surprised3 at p5_1
    voice audio.natsumi_v_doubt1
    n "Whoa! Really?! Just who is Felix’s dad anyways?"

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p5_4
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

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh1
    k "Hahaha! All Hunter is saying is that we could really use the help Felix’s dad can give if he sees Camp Buddy as a worthwhile investment. "

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p5_1
    show natsumi talking1 at p5_1
    voice audio.natsumi_v_happy2a
    n "I’m not sure why Mr. Clermont would think otherwise! Camp Buddy is a great place after all!"

    hide hiro_camp
    hide hiro compassion3
    show hiro2_camp at p5_2
    show hiro2 confused3 at p5_2
    voice audio.hiro_v_confused1
    hi "Do the scoutmasters know about this already?"

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_disagree3c
    k "I don’t think so. But it shouldn’t be a problem, though! They treat all visitors with the same amount of respect, no matter who they are!"

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_agree3a
    n "That’s right! Mr. Clermont can also see for himself just how friendly and well mannered the campers are!"

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p5_2
    show hiro talking2 at p5_2
    voice audio.hiro_v_keitaro1
    hi "Hey, Keitaro! Since Hunter’s back, isn’t it time you tell him all about ‘you-know-what’?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_1
    show natsumi2 angry2 at p5_1
    voice audio.natsumi_v_hiro5
    n "H-Hiro! Please don’t say stuff like that out loud in front of so many people! It’s embarrassing for Keitaro!"

    show hiro talking1 at p5_2
    voice audio.hiro_v_rush4
    hi "Oh, come on! I just wanna clear the air already and get this over with! "

    hide yoichi2_camp
    hide yoichi2 sigh1
    show yoichi_camp at p5_5
    show yoichi talking1 at p5_5
    voice audio.yoichi_v_agree9a1
    yi "Yeah! These two literally slept, cuddling each other! Just freaking tell Twinkerbell already!"

    hide natsumi2_camp
    hide natsumi2 angry2
    show natsumi_camp at p5_1
    show natsumi sigh1 at p5_1
    voice audio.natsumi_v_sigh1
    n "Geez! You two are so straightforward…"

    show hunter confused1 at p5_4
    voice audio.hunter_v_confused1
    hu "H-Huh? What are you guys talking about?"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p5_3
    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_conjunction2b
    k "Guys… I’ve actually already told Hunter."

    show natsumi panic2 at p5_1
    voice audio.natsumi_v_panic1
    n "*gasp*"

    show hiro amazed1 at p5_2
    voice audio.hiro_v_amazed2
    hi "Awesome!! So, you two are finally official?!"

    show yoichi confident2 at p5_5
    voice audio.yoichi_v_hah1
    yi "It’s about time, you two!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_celebrate1
    n "We’ve been waiting for so long! Congratulations! "

    show hunter shy1 at p5_4
    voice audio.hunter_v_keitaro4
    hu "W-Wah… Keitaro…"
    hu "You mean all this time, our friends have been waiting for us to be… together?"

    show keitaro2 awkward1 at p5_3
    voice audio.keitaro_v_unsure5b
    k "W-Well… kinda."

    hide hunter_camp
    hide hunter talking2
    show hunter_camp_blush1 at p5_4
    show hunter shy1 at p5_4
    hu "..."

    show natsumi compassion1 at p5_1
    voice audio.natsumi_v_aww1
    n "Aww, Hunter is so flustered! It’s so cute!!"

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at p5_3
    show keitaro smile1 at p5_3
    voice audio.keitaro_v_gratitude3a
    k "T-Thank you for being so supportive of us for so long, everyone."

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hah2
    yi "Hah! Didn’t think you’d actually have the guts to confess, Frogboy!"

    show natsumi compassion1 at p5_1
    voice audio.natsumi_v_aww1
    n "This is so romantic! I’m so happy for the two of you!"

    show hiro tired3 at p5_2
    voice audio.hiro_v_hngh1a
    hi "Hngh! My best friend has a boyfriend now! Aw, I wanna get one too!"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh3
    n "How about Yoichi here? You two seem like a good match~"

    show hiro panic1 at p5_2
    voice audio.hiro_v_panic1
    hi "EEW! NO! NOT IN A MILLION YEARS! I’d rather die than date Wolfboy!" with vpunch

    hide yoichi_camp
    hide yoichi plafyul1
    show yoichi2_camp at p5_5
    show yoichi2 annoyed4 at p5_5
    voice audio.yoichi_v_annoyed5a2
    yi "Like I want you either, Torch-head! Ew!"
    yi "Don’t start pairing us up like that crazy lady, Mr. Perfect!!"

    hide natsumi_camp
    hide natsumi laugh1
    show natsumi2_camp at p5_1
    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_but5
    n "But this really is inspiring! It makes me wonder if I’ll ever find romance like that…"

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_natsumi7
    yi "I doubt it, Mr. Perfect. Unless you find some way to hook up with a mop!"

    show hiro_camp at p5_1
    show hiro normal1 at p5_1
    show keitaro_camp at p5_2
    show keitaro laugh1 at p5_2
    show hunter_camp_blush1 at p5_3
    show hunter smile1 at p5_3
    show natsumi2_camp at p5_4
    show natsumi2 talking2 at p5_4
    with move

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_4
    show natsumi amazed1 at p5_4
    voice audio.natsumi_v_idea1
    n "Maybe we should be together like them, Yoichi!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_5
    show yoichi panic1 at p5_5
    voice audio.yoichi_v_surprised2a
    yi "EW! What the hell?! Get away from me!"

    show natsumi playful1 at p5_4
    voice audio.natsumi_v_comeon2
    n "Come on, Yoichi! Just a hug!"

    show hiro laugh3 at p5_1
    voice audio.hiro_v_laugh1
    hi "Hahaha!!!"

    scene cg black with fade
    k "{i}Now that Hunter and I were finally an official couple, I was so happy to hear that everyone was actually supporting us the whole time! {/i}"
    $ renpy.pause (1.0, hard=True)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    k "{i}Once breakfast was done, it was just another day in camp for us, having fun without anything to worry about at all…{/i}"
    k "{i}I knew this was all something I was definitely going to miss once the summer was over…{/i}"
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

    show keitaro_camp_camera at left2
    show keitaro normal1 at left2
    show hunter_camp at right2
    show hunter laugh1 at right2
    voice audio.hunter_v_laugh2
    hu "Ah, today was so fun~"
    hu "I can’t believe how much I was going to miss if I left yesterday, Keitaro!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree4b
    k "It’s just like old times, isn’t it? With Natsumi out there still trying to stop Hiro and Yoichi from running all over the camp. Haha!"

    show hunter talking1 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Well, I wouldn’t expect anything less!"

    show hunter talking2 at right2
    voice audio.hunter_v_keitaro2
    hu "Anyway, Keitaro. I’ll just wash up in the bathroom really quick. It’s been a long, fun day!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree5a
    k "Alright, Hunter!"

    hide hunter_camp
    hide hunter talking2
    with dissolve

    show keitaro_camp_camera at center
    show keitaro awkward1 at center
    with move

    voice audio.keitaro_v_thinking5a
    k "Hmm… While I’m waiting, maybe I can write about what happened today in my journal!"

    show cg_fade at truecenter
    show fx_newjournal at fx_pos with Dissolve(0.25)

    k "{i}(I can’t believe that this new journal is almost full as well.){/i}"
    k "{i}(When I first came to Camp Buddy, the only thing on my mind was to make as many great memories as possible.){/i}"
    k "{i}(I wanted to keep those memories forever with the pictures I took and everything I wrote in my journal.){/i}"
    k "{i}(But when my first journal was ruined, I thought the memories I tried to preserve were gone as well.){/i}"
    k "{i}(I was wrong.){/i}"
    k "{i}(Everyone put their heart and soul into making this new journal. It’s proof that all the times we spent together were remembered and always will be.){/i}"
    k "{i}(To think that all of this happened in just the one month I’ve been staying here.){/i}"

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

    hide goro2_camp
    hide goro2 talking4
    hide felix_camp
    hide felix excited1
    hide william_casual
    hide william talking3
    with dissolve

    show keitaro_camp_camera at right2
    show keitaro normal1 at right2
    with move

    show hunter_camp at left2
    show hunter smile1 at left2
    with dissolve

    voice audio.hunter_v_greeting1
    hu "I’m back, Keitaro."

    show keitaro talking1 at right2
    voice audio.keitaro_v_greeting1
    k "Oh, hey, Hunter! Did you have a good shower?"

    show hunter talking2 at left2
    voice audio.hunter_v_conjunction2b
    hu "Actually, I’ve only just gotten the hot water to work, haha."

    show hunter confused1 at left2
    voice audio.hunter_v_doubt2
    hu "Did something happen while I was gone?"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_well1
    k "Oh, well, Sir Goro, Felix and his dad happened to drop by the cabin just now."
    k "Sir Goro was giving Felix’s dad a tour of the cabins, when he saw me finishing up writing in my journal."

    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction2b
    k "As an author, he seemed really interested in what I had to write, so I lent it to him for a little bit!"

    show hunter amazed1 at left2
    voice audio.hunter_v_amazed2
    hu "Oh, wow, Keitaro! That sounds exciting! "

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Haha, I just hope he likes what he finds in there, including your scribbles, Hunter!"

    show hunter smile1 at left2
    voice audio.hunter_v_conjunction4b1
    hu "Well, I’m sure he’ll love your writing, Keitaro."
    hu "The water should be plenty warm now, by the way, Keitaro. Do you want to wash up with me?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_sure1
    k "Oh, that sounds great, Hunter! Sure!"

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

    yu "Y-Yes! I’ll go get my dad right away!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day35_hunterge
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
