label day23_taiga:
    $ day = timeline_day23
    $ location = location_cabin
    $ time = timeline_timeday
    scene bg_cabin_taiga_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 tired1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show keitaro2 thinking2 at center
    k "{i}(It seems like everyone is still asleep…){/i}"
    k "{i}(Meanwhile, I barely got any sleep… I’m still thinking about what I found out about Taiga and Kieran…){/i}"

    show keitaro2 thinking1 at center
    k "{i}(Now that I know they were a couple, a lot of things make sense… especially the way they acted around each other…){/i}"
    k "{i}(But at the same time, there are just as many things that don't make sense either...){/i}"

    show keitaro2 normal2 at center
    k "{i}(If they're really no longer together, then why is Taiga getting closer to Kieran again? Haven't they both moved on already?){/i}"
    k "{i}(No matter how hard I try to put it all together, I can’t tell what’s going on with them now.){/i}"

    $ renpy.pause (2.0, hard=True)
    hide keitaro2_sleep
    hide keitaro2 normal2
    show keitaro_sleep at center
    show keitaro worry1 at center
    k "{i}(Gah! I need to snap out of it! If I let myself think about this all day, Taiga might realize I’m acting fishy... I can't let him find out I've been reading his journal secretly...){/i}"
    k "{i}(For now, I'll just have to keep a close eye on him and Kieran.){/i}"

    show keitaro_sleep at left2
    show keitaro normal2 at left2
    with move

    show kieran_sleep at right2
    show kieran talking6 at right2
    with dissolve

    voice audio.kieran_v_greeting1d
    ki "*yawn* Morning, Keitaro."

    show keitaro awkward2 at left2
    voice audio.keitaro_v_oh4
    k "O-Oh, good morning, Kieran. I just woke up too!"
    k "How did you sleep?"

    show kieran laugh1 at right2
    voice audio.kieran_v_laugh1b
    ki "Pretty good – this is my first time getting a solid eight hours in a while, haha!"

    hide keitaro_sleep
    hide keitaro awkward2
    show keitaro2_sleep at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised6
    k "Oh... Have you been having trouble sleeping?"

    show kieran compassion2 at right2
    voice audio.kieran_v_agree9c
    ki "Haha, yeah, so it's no wonder Yoichi calls me Eyebags! I'm gonna try and start fixing my sleeping habits, though!"
    ki "Speaking of fixing, I heard from Taiga yesterday that you really helped him out this year. "

    show keitaro2 shy1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah, I didn't do that much really..."

    show kieran talking2 at right2
    voice audio.kieran_v_isee2a
    ki "It sounds like he really needed someone like you around."
    ki "I’m glad you took care of him when I couldn’t."

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_agree4a
    k "R-Right…"

    show kieran talking3 at right2
    voice audio.kieran_v_conjunction1c
    ki "S-So anyway, on a less serious note, I noticed you had a camera with you last night! Are you into photography?"

    hide keitaro2_sleep
    hide keitaro2 talking2
    show keitaro_sleep at left2
    show keitaro awkward2 at left2
    voice audio.keitaro_v_well2
    k "Ah yeah, I like to take pictures for fun. The scoutmasters even let me use it here at camp. "

    show kieran amazed1 at right2
    voice audio.kieran_v_amazed1d
    ki "Wow, that’s cool! I’d love to look at what you’ve taken so far though! "

    show keitaro talking3 at left2
    voice audio.keitaro_v_conjunction2a
    k "I actually keep them all in my photo album here, but special ones I paste in my journal."

    show kieran thinking3 at right2
    voice audio.kieran_v_thinking1b
    ki "You have a journal too?"

    hide keitaro_sleep
    hide keitaro talking3
    show keitaro2_sleep at left2
    show keitaro2 confused2 at left2
    voice audio.keitaro_v_agree4a
    k "Yeah, Ms. Yuri gave it to me as a welcome gift before."

    show kieran laugh2 at right2
    voice audio.kieran_v_laugh1b
    ki "Man, you and Taiga sure do have a lot in common! No wonder he was talking about you so much last night!"
    ki "You guys seem as close as we were back then."

    hide keitaro2_sleep
    hide keitaro2 confused2
    show keitaro_sleep at left2
    show keitaro awkward1 at left2
    k "...!"

    show kieran thinking1 at right2
    voice audio.kieran_v_thinking1b
    ki "I’m curious though… Does he ever mention me…?"

    show keitaro awkward2 at left2
    voice audio.keitaro_v_well2
    k "W-Well, honestly... no."

    show kieran talking5 at right2
    voice audio.kieran_v_oh4a
    ki "O-Oh, I figured that would be the case."
    ki "Either way, I’m a little surprised that Taiga hasn’t told you much."

    hide keitaro_sleep
    hide keitaro awkward2
    show keitaro2_sleep at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "He has. He just doesn’t like to bring up last year much…"
    k "But I don’t mind. I’d rather not force him to tell me things he isn’t ready to talk about."

    show keitaro2_sleep at left
    show keitaro2 normal2 at left
    show kieran_sleep at center
    show kieran normal1 at center
    with move

    show taiga3_sleep at right
    show taiga confused1 at right
    with dissolve

    voice audio.taiga2_v_confused1a
    t "Huh, that’s new… You’re not usually up this early, Keitaro."

    hide keitaro2_sleep
    hide keitaro2 normal2
    show keitaro_sleep at left
    show keitaro talking1 at left
    voice audio.keitaro_v_greeting5a
    k "Good morning, Taiga…! I think it’s because I went to bed early last night, haha!"

    show taiga thinking2 at right
    t "What about you, Kieran? Shouldn’t you be getting more sleep?"

    show kieran talking3 at center
    voice audio.kieran_v_agree8b
    ki "I’m good! I was just telling Keitaro that I got way more hours than usual, and I plan on keeping that up!"

    show taiga talking2 at right
    voice audio.taiga2_v_agree2b
    t "Good. If you can do that and not skip meals too, then you’ll be fit again in no time."

    show kieran compassion5 at center
    voice audio.kieran_v_compassion5c
    ki "You two don’t have to worry that much about me, really! "
    ki "Speaking of food though, should we get dressed and get some breakfast before our activity?"

    show keitaro talking2 at left
    voice audio.keitaro_v_compliment2b
    k "Oh, I was thinking the same thing."

    show taiga talking4 at right
    voice audio.taiga2_v_rush2c
    t "Yeah, let’s go. I’m sure Scoutmaster Yoshi has a lot planned for today."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show keitaro2_camp at left
    show keitaro2 awkward1 at left
    show taiga3_camp at center
    show taiga munch2 at center
    show kieran_camp at right
    show kieran awkward2 at right
    t "*munch* *munch*"

    hide taiga3_camp
    hide taiga munch2
    show taiga_camp at center
    show taiga annoyed2 at center
    voice audio.taiga2_v_hey1e
    t "Hey, what are you staring at me like that for, Kieran? I’m not sharing these burgers if that’s what you’re thinking. "

    show kieran shy13 at right
    voice audio.kieran_v_disagree2c
    ki "Ah, no, that’s not it! I’ve just always wondered, Taiga… "
    ki "…How do you eat so much junk food and never gain any weight? "

    hide taiga_camp
    hide taiga annoyed2
    show taiga3_camp at center
    show taiga confident4 at center
    voice audio.taiga2_v_conjunction3b
    t "I never really stopped moving around and working out, you know. "

    show kieran talking7 at right
    voice audio.kieran_v_isee2b
    ki "Well, that makes sense – those abs have to come from something!"

    hide taiga3_camp
    hide taiga confident4
    show taiga_camp at center
    show taiga annoyed4 at center
    voice audio.taiga_v_disagree2
    t "W-Would you just shut up and eat your breakfast? I didn’t ask Aiden to whip up that adobo for you to let it get cold."

    show kieran laugh2 at right
    voice audio.kieran_v_laugh1b
    ki "Oh yeah…! You don’t know how much I missed Sir Aiden’s cooking! And I’m a bit surprised you still remember my favorite food too! "

    hide taiga_camp
    hide taiga annoyed4
    show taiga3_camp at center
    show taiga relief2 at center
    voice audio.taiga2_v_laugh1b
    t "How could I forget? That’s what you always ordered from Jollibug… "

    show kieran laugh3 at right
    voice audio.kieran_v_laugh3b
    ki "Hahaha!"

    show keitaro2 normal2 at left
    k "{i}(Kieran and Taiga are laughing and teasing each other so naturally... This must have been what it was like when they were together…){/i}"
    k "{i}(It’s like I’m seeing a whole new side of Taiga… Maybe I knew a lot less about him than I thought…?){/i}"

    show taiga talking3 at center
    voice audio.taiga2_v_hey1i
    t "Hey, Keitaro. "

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at left
    show keitaro surprised1 at left
    voice audio.keitaro_v_question3
    k "O-Oh…! What?"

    show taiga confused2 at center
    voice audio.taiga2_v_thinking1d
    t "Why aren’t you touching your food? "

    show taiga awkward2 at center
    show keitaro panic2 at left
    voice audio.keitaro_v_aah2
    k "A-Ah, I just don’t feel that hungry today."

    show taiga worry1 at center
    voice audio.taiga2_v_compassion2a
    t "You okay? You’re not feeling sick, are you?"

    show keitaro talking2 at left
    voice audio.keitaro_v_unsure2
    k "No, I’m fine! Maybe I’m still just feeling full from last night."

    show taiga talking2 at center
    voice audio.taiga2_v_conjunction3c
    t "We’re gonna work a lot later, but if you’re not up to it I can tell Scoutmaster Yoshi you’re gonna skip it today."

    show keitaro_sweat1 at left
    show kieran talking1 at right
    voice audio.kieran_v_agree8e
    ki "Yeah, Keitaro… You don’t have to force yourself to work if you’re not feeling well…"

    show keitaro worry1 at left
    voice audio.keitaro_v_compassion9
    k "Really, guys, I’m alright…! I’m ready to get started on our activity again today!"

    show taiga thinking2 at center
    voice audio.taiga2_v_thinking1f
    t "Hmm… If you’re sure, you’d better eat more. You’re gonna need a lot of energy for today!"

    show keitaro awkward2 at left
    voice audio.keitaro_v_okay1
    k "R-Right…!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}I quickly ate my breakfast to make sure Taiga didn’t worry… {/i}"
    k "{i}It’s still so hard to process everything… But I have to put it aside for now! I can’t lose focus on the fundraiser.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_broken2_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop

    show keitaro_camp at p4_1
    show keitaro normal2 at p4_1
    show taiga3_camp at p4_2
    show taiga normal1 at p4_2
    show kieran_camp at p4_3
    show kieran normal1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_greeting3a
    yo "Oh, hello boys!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_greeting5a
    k "Good morning, Scoutmaster Yoshi!"

    show taiga surprised3 at p4_2
    voice audio.taiga2_v_surprised3b
    t "Whoa, that’s a lot of wood."

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_agree4a
    yo "Yeah, I took the truck into town and bought some early this morning! "
    yo "I figured to make it up to you guys yesterday, I would get a head start on our activity!"

    show keitaro confused1 at p4_1
    voice audio.keitaro_v_thinking2
    k "Oh, what about Yoichi, sir?"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_conjunction4a
    yo "Don’t worry about him! Sir Goro offered to tag along to make sure there’s not a repeat of what happened yesterday. I’ll be focusing on you boys now!"

    show kieran thinking3 at p4_3
    voice audio.kieran_v_sir3a
    ki "What are we gonna work on today, sir?"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p4_4
    show yoshinori2 excited1 at p4_4
    voice audio.yoshinori_v_impressed4
    yo "Good to hear that you boys are eager! We actually still have a few more things to clean up before repairs."
    yo "I’m sure you all noticed the vandalisms on the wall, so we’re going to work on removing all of them!"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_oh7
    k "Oh? What are the piles of wood for then?"

    show taiga normal1 at p4_2
    voice audio.taiga2_v_thinking2b
    t "They're probably for the repairs."

    hide yoshinori2_camp
    hide yoshinori2 excited1
    show yoshinori_camp at p4_4
    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_agree4a
    yo "That’s very observant of you, Taiga! Yes, they are!"
    yo "They’re not quite ready for us yet, though – I still need to cut them into their proper sizes."

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, I tried cleaning the walls with water and soap a while ago, but that didn’t work."
    yo "We might have to use a stronger cleaning agent for them."

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_conjunction3a
    yo "Natsumi cleaned up some graffiti on the fence last year, so he might have an idea of how to remove them!"

    show yoshinori talking2 at p4_4

    yo "I want to ask you guys to get the cleaning solution from him, while I work on the wood."
    yo "In addition, Aiden dug up the old bed-frame plans for me from the camp records, but I wasn’t able to grab them from him this morning."

    show yoshinori talking3 at p4_4
    voice audio.yoshinori_v_gratitude2
    yo "If you boys could get those two items, it would be a great help!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_yessir1a
    k "Yes, sir! We’ll be happy to!"

    show taiga thinking2 at p4_2
    voice audio.taiga2_v_thinking2a
    t "Do we really need three people to get the stuff? If you want, I can stay here and help you with the woodwork."

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_compliment1a
    yo "Hmm… Good idea, Taiga! That will help me finish faster."

    show kieran talking3 at p4_3
    voice audio.kieran_v_agree1f
    ki "Alright! You can leave the errands to Keitaro and I, sir!"

    show yoshinori grin1 at p4_4
    voice audio.yoshinori_v_impressed5a
    yo "Great! See you boys later!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop
    play bgsound birds loop

    show keitaro_camp at left2
    show keitaro normal2 at left2
    show kieran_camp at right2
    show kieran talking6 at right2
    voice audio.kieran_v_conjunction9e
    ki "Alright, so we should probably go meet up with Natsumi first to get the solution."

    hide keitaro_camp
    hide keitaro normal2
    show keitaro2_camp at left2
    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_agree4a
    k "A-Ah, yeah."

    show kieran confused2 at right2
    voice audio.kieran_v_compassion7d
    ki "Umm… Are you sure you’re really alright, Keitaro? "
    ki "If your tummy’s still feeling upset, it’s not too late to sit out on this activity! I can handle the list while you rest up!"

    hide keitaro2_camp
    hide keitaro2 awkward2
    show keitaro_camp at left2
    show keitaro awkward1 at left2
    voice audio.keitaro_v_dontworry1
    k "N-No, Kieran, I’m fine…! You don’t have to do everything by yourself!"

    show kieran talking1 at right2
    voice audio.kieran_v_request1f
    ki "Then is something on your mind? I’m happy to listen to whatever’s bothering you!"

    $ shuffle_menu()
    $ working = False
    menu:
        ki "Then is something on your mind? I’m happy to listen to whatever’s bothering you!{fast}"
        "I don't think I should say.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot +=1
            hide keitaro_camp
            hide keitaro awkward1
            show keitaro2_camp at left2
            show keitaro2 worry2 at left2
            voice audio.keitaro_v_thinking5a
            k "I-I’m not sure I should say…"

            show kieran compassion2 at right2
            voice audio.kieran_v_compassion4a
            ki "A-Ah, it’s alright! You don’t have to tell me!"
            ki "I’m just glad we’re getting to spend some time together!"

            show kieran smile1 at right2
            voice audio.kieran_v_conjunction4b
            ki "Taiga's really proud to have you as a friend! He's said nothing but good things about you!"
        "It's nothing, I'm fine!":
            $ working = True
            $ score_taigatop +=1
            show keitaro awkward2 at left2
            voice audio.keitaro_v_oh4
            k "It’s nothing! I’m fine!"

            show kieran talking3 at right2
            voice audio.kieran_v_agree1f
            ki "Alright, if you’re sure!"
            ki "I’m just glad we’re getting to spend some time together!"

            show kieran smile1 at right2
            voice audio.kieran_v_conjunction4b
            ki "Taiga's really proud to have you as a friend! He's said nothing but good things about you!"
        "Don't worry about me!":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop +=1
            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah, it’s not a big deal, Kieran! You don’t have to worry about me!"

            show kieran_camp at center
            show kieran compassion5 at center
            with move

            voice audio.kieran_v_compassion4a
            ki "Aww, you don’t have to be shy around me, Keitaro! A friend of Taiga’s is a friend of mine!"
            ki "Honestly, this is why I want to have some alone time with you!"

            show kieran_camp at right2
            show kieran smile1 at right2
            with move

            voice audio.kieran_v_conjunction4b
            ki "Taiga's really proud to have you as a friend! He's said nothing but good things about you!"
        "I'm just a little uneasy...":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            hide keitaro_camp
            hide keitaro awkward1
            show keitaro2_camp at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_well2
            k "W-Well… To be honest, I’m a little uneasy…"

            show kieran_camp at center
            show kieran compassion5 at center
            with move

            voice audio.kieran_v_compassion4a
            ki "Aww, you don’t have to be shy around me, Keitaro! A friend of Taiga’s is a friend of mine!"
            ki "Honestly, this is why I want to have some alone time with you!"

            show kieran_camp at right2
            show kieran smile1 at right2
            with move

            voice audio.kieran_v_conjunction4b
            ki "Taiga's really proud to have you as a friend! He's said nothing but good things about you!"

    hide keitaro2_camp
    hide keitaro2 worry1
    hide keitaro2 worry2
    show keitaro_camp at left2
    show keitaro surprised2 at left2
    voice audio.keitaro_v_surprised6
    k "He said that?"

    show kieran talking7 at right2
    voice audio.kieran_v_agree8e
    ki "Yeah! So I wanted to see for myself, haha!"
    ki "You actually remind me of him back when we first met. He was friendly and nice, just like you!"

    hide keitaro_camp
    hide keitaro surprised2
    show keitaro2_camp at left2
    show keitaro2 compassion1 at left2
    voice audio.keitaro_v_conjunction2c
    k "A-Actually, you kinda remind me of my best friend Hiro too...! He’s carefree and energetic just like you."
    k "Well, maybe a little more energetic than you."

    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway, I’m sorry if I’m acting shy around you today."

    show kieran compassion1 at right2
    voice audio.kieran_v_compassion3g
    ki "It’s alright! This is the first time we’ve spent together without someone else around, so I understand if it’s a little awkward!"
    ki "And I realized it might’ve been a little insensitive of me to talk about Taiga all the time. It must’ve made you feel a little out of place."

    hide keitaro2_camp
    hide keitaro2 awkward2
    show keitaro_camp at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_disagree3a
    k "O-Oh, not at all! It’s fine! You two have a lot to catch up on anyway!"

    show kieran compassion3 at right2
    voice audio.kieran_v_request1d
    ki "But hey, I’m telling you, if you need someone to talk to, I’m always available!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left2
    show keitaro2 compassion1 at left2
    voice audio.keitaro_v_gratitude3a
    k "T-Thanks, Kieran…"

    show keitaro2_camp at p6_1
    show keitaro2 normal2 at p6_1
    show kieran_camp at p6_2
    show kieran normal1 at p6_2
    with move

    show natsumi_camp at p6_4
    show natsumi normal1 at p6_4
    show seto_camp at p6_5
    show seto_headphone1 at p6_5
    show seto normal1 at p6_5
    show lee_camp at p6_6
    show lee talking1 at p6_6
    with dissolve

    voice audio.lee_v_impressed1
    l "That’s perfect, Natsumi! You’ve finally gotten the hang of it!"

    show natsumi amazed1 at p6_4
    voice audio.natsumi_v_excited1
    n "At this rate, we’ll finish filming the rest of our scenes by the end of the day!"

    show kieran talking2 at p6_2
    voice audio.kieran_v_oh1c
    ki "Oh! Isn’t that Natsumi’s team over there?"

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at p6_1
    show keitaro talking2 at p6_1
    voice audio.keitaro_v_rush2
    k "Ah, yeah…! Let’s go talk to them!"

    show keitaro_camp at p5_1
    show keitaro talking1 at p5_1
    show kieran_camp at p5_2
    show kieran normal1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal1 at p5_3
    show seto_camp at p5_4
    show seto_headphone1 at p5_4
    show seto normal1 at p5_4
    show lee_camp at p5_5
    show lee normal1 at p5_5
    with move

    voice audio.keitaro_v_greeting2
    k "Hey guys!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_greeting2
    n "Oh, hello, Keitaro, Kieran! "

    show seto talking2 at p5_4
    voice audio.seto_v_surprised3e
    s "Ah, so you’re the new volunteer these guys were telling me about?"

    show kieran talking3 at p5_2
    voice audio.kieran_v_agree8c
    ki "Ah, yes, that’s me! Sorry, I don’t think I’ve met you before!"

    show seto talking5 at p5_4
    voice audio.seto_v_greeting3b
    s "My name is Shintaro but you can call me Seto for short. That’s what everyone calls me here anyway."

    show kieran grin1 at p5_2
    voice audio.kieran_v_hey7d
    ki "Nice to meet you, Seto! I’m Kieran!"

    show seto talking2 at p5_4
    voice audio.seto_v_apology2a
    s "Haha yeah, you were the talk yesterday. Sorry I missed out on dinner last night, I got really caught up on this boss fight I’m trying to beat."

    show kieran amazed1 at p5_2
    voice audio.kieran_v_impressed1d
    ki "Oh, cool! You play video games too!"

    show seto talking3 at p5_4
    voice audio.seto_v_agree3c
    s "Yeah, on my PnesP! "

    show kieran worry3 at p5_2
    voice audio.kieran_v_conjunction3c
    ki "I used to have one too, but sadly I had to sell it."

    show seto sad3 at p5_4
    voice audio.seto_v_sad1b
    s "Aww, that’s too bad. You can borrow mine sometime, if you want! We gotta keep it a secret though."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_3
    show natsumi2 sigh1 at p5_3
    voice audio.natsumi_v_sigh1
    n "*sigh* Seto, I’ve warned you about your gadgets. If any of the scoutmasters finds out about them, you’ll get in trouble."

    show seto talking5 at p5_4
    voice audio.seto_v_conjunction3a
    s "Haha well, it’s almost the end of the term, and I haven’t been caught yet."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at p5_3
    show natsumi talking2 at p5_3
    voice audio.natsumi_v_conjunction1
    n "Anyway, what are you guys up to? Shouldn’t you be working with Scoutmaster Yoshi?"

    show lee talking2 at p5_5
    voice audio.lee_v_agree1c
    l "Indeed. And if I recall correctly, Taiga was partaking in this activity as well. Why is he absent?"

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_conjunction2a
    k "Oh, he’s just back at the old cabin working! We’re running a few errands for now!"
    k "We actually need something from you, Natsumi."

    show natsumi confused1 at p5_3
    voice audio.natsumi_v_question1
    n "Oh? What is it?"

    show kieran talking1 at p5_2
    voice audio.kieran_v_conjunction4d
    ki "Well, there’s a bunch of old graffiti on the walls in the cabin, and we’re trying to get it removed."
    ki "Scoutmaster Yoshi mentioned you knew where some stronger cleaning supplies are?"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_agree4a
    n "Oh, of course! There’s a solvent in the shed I can get for you two, along with a rag and wire brush."
    n "Apply the solvent to the stained area with the rag, then scrub it off with the wire brush!"

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_agree3
    k "That’s exactly what we need! "

    show natsumi smile1 at p5_3
    voice audio.natsumi_v_wait4
    n "Let me just get it for you guys then!"

    hide natsumi_camp
    hide natsumi smile1
    with dissolve

    show keitaro_camp at p4_1
    show keitaro normal2 at p4_1
    show kieran_camp at p4_2
    show kieran normal1 at p4_2
    show seto_camp at p4_3
    show seto normal1 at p4_3
    show seto_headphone1 at p4_3
    show lee_camp at p4_4
    show lee sigh2 at p4_4
    with move

    voice audio.lee_v_sigh2
    l "*sigh*"

    show kieran confused2 at p4_2
    voice audio.kieran_v_confused1a
    ki "Why are you shaking your head, Lee?"

    show lee talking3 at p4_4
    voice audio.lee_v_conjunction2a
    l "I’m simply baffled over this detrimental approach to stain removal."

    show keitaro confused3 at p4_1
    voice audio.keitaro_v_thinking1
    k "O-Oh. Why’s that?"

    show lee tired3 at p4_4
    voice audio.lee_v_thinking1
    l "The procedure advised by Natsumi will result in multiple contusions and abrasions on the surface of the wall."
    l "You would be defacing the very property you are seeking to repair!"

    show seto talking6 at p4_3
    voice audio.seto_v_disagree3c
    s "I don't think anyone will notice scratches like that..."

    show lee thinking1 at p4_4
    voice audio.lee_v_thinking2b
    l "I’m just commenting on what is the most ideal solution to this predicament."

    show lee talking2 at p4_4
    voice audio.lee_v_idea2
    l "Never fear, as I have an alternate proposal for you all!"
    l "You should instead simply use a power washer, set with a twenty-five-degree multipurpose tip at 2000 psi and blasted at 24 inches away for maximum effect!"

    show kieran surprised4 at p4_2
    voice audio.kieran_v_question3a
    ki "Uhh… What?"

    show seto thinking3 at p4_3
    voice audio.seto_v_doubt2a
    s "*sigh* Come on, Lee, you know the camp doesn’t have anything fancy like that."
    s "We even had to call Natsumi’s brother for the camera that we needed."

    show lee talking2 at p4_4
    voice audio.lee_v_disagree4a2
    l "That is a completely valid argument. This camp is indeed poorly equipped with adequate tools…"

    show seto talking3 at p4_3
    voice audio.seto_v_idea3
    s "Can’t you just use a rag instead to wipe it off? Sure, it takes more time, but that shouldn’t leave any scratches, right?"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_oh4
    k "O-Oh… That makes sense."

    show kieran laugh1 at p4_2
    voice audio.kieran_v_laugh1b
    ki "Haha, I can’t believe we didn’t think of that! That’s really practical, Seto!"

    show lee talking3 at p4_4
    voice audio.lee_v_disagree3a
    l "If scrubbing the whole day is practical, then be my guest. My proposal is much more time and energy efficient."

    show seto annoyed3 at p4_3
    voice audio.seto_v_ugh1
    s "For the last time, Lee! We don’t have a power washer! "

    show keitaro_camp at p5_1
    show keitaro normal2 at p5_1
    show kieran_camp at p5_2
    show kieran normal1 at p5_2
    show seto_camp at p5_3
    show seto_headphone1 at p5_3
    show seto normal1 at p5_3
    show lee_camp at p5_4
    show lee normal1 at p5_4
    with move

    show natsumi_camp at p5_5
    show natsumi talking1 at p5_5
    with dissolve

    voice audio.natsumi_v_keitaro3
    n "Here you go, you two! These chemicals are a little strong, so be careful using them."

    show lee talking1 at p5_4
    voice audio.lee_v_agree2a
    l "I would advise wearing safety gear such as face masks to avoid unintentional inhalation of substances hazardous to your health."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_5
    show natsumi2 confused2 at p5_5
    voice audio.natsumi_v_doubt4a
    n "Oh… yeah… since you guys will be using this indoors, it’s kinda hard on the nose…"
    n "You guys should go and see Ms. Yuri for some paint masks! She has all of them right now!"

    show kieran smile1 at p5_2
    voice audio.kieran_v_agree7c
    ki "Sure! We’ll go and ask her!"

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_gratitude3a
    k "Thanks, guys~ Sorry to butt in on your activity!"

    show seto talking5 at p5_3
    voice audio.seto_v_response2b
    s "No problem! We should really keep filming though… The weather is perfect right now, so we’d better take advantage of it."

    show lee talking1 at p5_4
    voice audio.lee_v_agree1c
    l "Indeed! Good luck on your assignment, Kieran and Keitaro! Pass along my salutations to Taiga!"

    show keitaro smile2 at p5_1
    voice audio.keitaro_v_goodbye2
    k "Bye guys!"

    hide natsumi2_camp
    hide natsumi2 confused2
    hide lee_camp
    hide lee talking1
    hide seto_camp
    hide seto talking5
    hide seto_headphone1
    with dissolve

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show kieran_camp at right2
    show kieran laugh2 at right2
    with move

    voice audio.kieran_v_laugh1b
    ki "Haha, Lee and Natsumi are just like I remember… Natsumi was always going out of his way to help everyone."
    ki "Meanwhile Lee's as opinionated as always... But it seems like he's actually listening to other people's ideas now!"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_well1
    k "It's a good thing Seto's there to make sure they get along too."

    show kieran amazed1 at right2
    voice audio.kieran_v_agree8h
    ki "Yeah, he seems like a cool guy! It's really nice seeing some new and old faces!"

    show kieran compassion4 at right2
    ki "And it’s completely different from last year... Everyone had their own cliques and stayed away from each other’s groups as much as possible..."

    show keitaro awkward2 at left2
    voice audio.keitaro_v_oh4
    k "Oh yeah… I think Natsumi and Yoichi mentioned something like that before too…"

    show kieran compassion8 at right2
    voice audio.kieran_v_satisfied4e
    ki "That's why I'm glad that's not the case anymore!"

    show kieran talking1 at right2
    voice audio.kieran_v_conjunction1c
    ki "Anyway! I guess we need to go to… Ms. Yuri’s group? Isn’t she the camp president’s daughter?"

    hide keitaro_camp
    hide keitaro awkward2
    show keitaro2_camp at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_v_thinking1
    k "Oh, have you met her before? "

    show kieran talking1 at right2
    voice audio.kieran_v_disagree5a
    ki "I don’t think so… She wasn’t around the camp last year, at least not very often."
    ki "I think I might have seen her once or twice at events back then, but we never really interacted."

    show kieran talking5 at right2
    voice audio.kieran_v_conjunction3b
    ki "T-There were some interesting rumors about her though… even way back then."

    show keitaro2 laugh1 at left2
    voice audio.keitaro_v_scheming1b
    k "H-Hehe, well… You just have to meet her and see for yourself. She’s probably in our cabin with Hunter and Eduard."

    show kieran talking2 at right2
    voice audio.kieran_v_rush1h
    ki "Alright, let’s go!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside_fast loop

    show keitaro_camp at left
    show keitaro talking1 at left
    show kieran_camp at center
    show kieran normal1 at center
    show yuri_camp at right
    show yuri normal1 at right
    voice audio.keitaro_v_greeting2
    k "Hello, Ms. Yuri!"

    show yuri talking1 at right
    voice audio.yuri_v_greeting1
    yu "Hi, Keitaro! What brings you h— "

    voice audio.yuri_v_surprised1b
    yu "Oh my!"

    show yuri smile2 at right
    voice audio.yuri_v_laugh1c3
    yu "You must be the new volunteer!"

    show kieran talking3 at center
    voice audio.kieran_v_agree8d
    ki "Yes, ma'am! My name is Kieran Moreno! I used to be a camper here, but now I'm back to help with the fundraiser!"

    show yuri talking1 at right
    voice audio.yuri_v_agree3a2
    yu "I knew you looked familiar! How could I forget such a sweet-looking boy like you, Mr. Moreno~?"
    yu "Mr. Fitzpatrick wasn’t kidding about you being tall, dark, and handsome either~"

    show kieran talking2 at center
    voice audio.kieran_v_gratitude1d
    ki "A-Ah, thank you for your compliments, ma’am."

    show yuri smile1 at right
    voice audio.yuri_v_giggle1
    yu "Save the formalities~! Please call me Ms. Yuri!"

    show yuri compassion1 at right
    show keitaro awkward1 at left
    voice audio.yuri_v_conjunction1
    yu "Anyway, I also heard that you were a close friend of Taiga! Kyaaaaaa~! Yet another childhood-friend trope in the works!!"

    show yuri thinking1 at right
    voice audio.yuri_v_thinking1
    yu "But wait… why isn’t he with you then?"

    show yuri doom1 at right
    voice audio.yuri_v_surprised3a2
    yu "*gasp* Could it be?!! " with vpunch
    yu "Does this scenario contain the forbidden tag?!"

    show kieran talking5 at center
    voice audio.kieran_v_question1c
    ki "W-What…?"

    hide yuri_camp
    hide yuri doom1
    show yuri2_camp at right
    show yuri2 fangirl11 at right
    voice audio.yuri_v_fanfic2
    yu "What else could it be other than the controversial yet weirdly popular NTR genre…?!"

    show kieran surprised4 at center
    voice audio.kieran_v_question3b
    ki "T-The w-what…?"

    show yuri2 fangirl4 at right
    voice audio.yuri_v_keitaro14b
    yu "Keitaro!!! Have you forsaken your fiery passion for Mr. Akatora?!" with vpunch

    show keitaro surprised3 at left
    voice audio.keitaro_v_surprised1b
    k "Ack…!"

    show yuri2 fangirl9 at right
    voice audio.yuri_v_wait1c
    yu "Wait… Maybe I’m thinking of this in the wrong way… Maybe it’s much simpler than that… "
    yu "Something… something… that involves three people..."

    show yuri2 fangirl10 at right
    voice audio.yuri_v_kyaa3
    yu "…A love triangle!!!" with vpunch

    show keitaro panic2 at left
    voice audio.keitaro_v_disagree3b
    k "G-Gah! No, Ms. Yuri!"

    show yuri2 fangirl2 at right
    voice audio.yuri_v_omg1b
    yu "Oh my goodness, I can’t believe I’m finally getting the chance to witness it in real life!!!"
    yu "In come the complications and the frustrations, laced with intense happiness and a flow of bitterness!"
    yu "Such endeavor could only result in the inevitable, where one could succeed and the other left in pain and heartbreak! "

    show kieran confused2 at center
    voice audio.kieran_v_thinking4a
    ki "Uhh… I’m seriously confused… What’s going on?"

    show yuri2 fangirl4 at right
    voice audio.yuri_v_surprised1a
    yu "…Or better yet… this could be a polyamorous open relationship! "
    yu "Keitaro, you greedy boy, I never imagined you in a three-way! "

    show keitaro worry3 at left
    voice audio.keitaro_v_yuri12
    k "M-Ms. Yuri, no…!! What are you thinking?!"

    show kieran compassion6 at center
    voice audio.kieran_v_laugh2c
    ki "Hehe, I guess the rumors were true…"

    hide keitaro_camp
    hide keitaro worry3
    show keitaro2_camp at left
    show keitaro2 sigh2 at left
    voice audio.keitaro_v_sigh4
    k "*sigh* I told you… "

    show yuri2 fangirl6 at right
    voice audio.yuri_v_kyaa2
    yu "This is making me overflow with ideas! Ahh~ Why is forbidden love such a desirable genre?!"
    yu "I can just imagine all three of you burning with affection and exploding with rivalry as to who wins another's attention! "

    show kieran worry3 at center
    voice audio.kieran_v_keitaro7d
    ki "S-Shouldn’t we do something about this, Keitaro…?"

    show keitaro2 shy1 at left
    voice audio.keitaro_v_mnn1b
    k "Err…. "

    show yuri2 jizz3 at right
    voice audio.yuri_v_heavybreathing3
    yu "I just can’t!!!! There are so many possible outcomes!! " with vpunch

    show yuri2 jizz1 at right
    yu "*faints*"

    hide yuri2_camp
    hide yuri2 jizz1
    with moveoutbottom

    show kieran thinking1 at center
    ki "..."

    show keitaro2 thinking2 at left
    k "..."

    show kieran talking2 at center
    voice audio.kieran_v_conjunction5c
    ki "W-Well… that’s something you don’t see every day…"
    ki "Is she gonna be alright there?"

    show keitaro2 compassion2 at left
    voice audio.keitaro_v_agree4d
    k "This happens all the time… I think everyone’s already used to it."

    show kieran thinking2 at center
    voice audio.kieran_v_conjunction9c
    ki "S-So this is a normal thing?"

    hide keitaro2_camp
    hide keitaro2 compassion2
    show keitaro_camp at left
    show keitaro compassion1 at left
    voice audio.keitaro_v_agree6a
    k "Yes… Unfortunately."

    show kieran laugh2 at center
    voice audio.kieran_v_laugh3a
    ki "Hehe, it’s kinda funny though… She imagines the strangest things."

    show keitaro_camp at p5_1
    show keitaro normal2 at p5_1
    show kieran_camp at p5_2
    show kieran normal1 at p5_2
    with move

    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    show eduard_camp at p5_5
    show eduard talking4 at p5_5
    with dissolve

    voice audio.eduard_v_greeting5a
    e "We’re baaaack~! We're done with-"

    show eduard talking2 at p5_5
    voice audio.eduard_v_oh1c
    e "…Oh."

    show hunter surprised1 at p5_4
    voice audio.hunter_v_surprised1
    hu "Ms. Yuri’s drooling all over the floor… Did she get overwhelmed again?"

    show eduard smile1 at p5_5
    voice audio.eduard_v_agree5b
    e "Looks like it."

    show kieran talking3 at p5_2
    voice audio.kieran_v_greeting1c
    ki "Hello, Eduard and Hunter!"

    show eduard normal1 at p5_5
    voice audio.eduard_v_thinking1b
    e "I think we just found the culprits of this crime scene."

    show keitaro_camp at p4_1
    show keitaro normal2 at p4_1
    show kieran_camp at p4_2
    show kieran normal1 at p4_2
    show hunter_camp at p4_3
    show hunter talking4 at p4_3
    show eduard_camp at p4_4
    show eduard normal1 at p4_4
    with move

    voice audio.hunter_v_greeting2
    hu "Oh, hi, Keitaro and Kieran!"

    show eduard talking1 at p4_4
    voice audio.eduard_v_thinking2b
    e "What brings you two heartthrobs here? "

    show keitaro awkward2 at p4_1
    voice audio.keitaro_v_well1
    k "Ah, we were here to get some paint masks from Ms. Yuri. "
    k "W-Well… before she fainted."

    show kieran shy6 at p4_2
    voice audio.kieran_v_scared2c
    ki "I can’t believe we’re just letting her lie down on the floor passed out, though…"

    hide hunter_camp
    hide hunter talking4
    show hunter2_camp at p4_3
    show hunter2 compassion3 at p4_3
    voice audio.hunter_v_compassion1d
    hu "S-She’ll be fine… Believe it or not, she’s actually conscious…"

    show eduard talking4 at p4_4
    voice audio.eduard_v_conjunction3c
    e "From what I can see here, she probably said a bunch of stuff and spiraled into fantasyland."

    show hunter2 compassion5 at p4_3
    voice audio.hunter_v_request2
    hu "Hopefully she didn't make you feel uncomfortable, Kieran..."

    show kieran talking3 at p4_2
    voice audio.kieran_v_compassion3e
    ki "It’s alright, I really didn’t mind that much. She seems really entertaining, honestly."

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_conjunction4a1
    hu "I-It does start out that way, at least."

    show eduard talking2 at p4_4
    voice audio.eduard_v_conjunction2a
    e "Anyway, you guys can use the paint masks over there. We ended up not using spray paint, so we didn’t need them."

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p4_3
    show hunter talking1 at p4_3
    voice audio.hunter_v_doubt3
    hu "What do you guys need them for? Are you guys going to do an art project too?"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_conjunction2b
    k "Oh, actually the opposite, we’re gonna remove some paint on the wall of the old cabins."
    k "Then we’re going to refurnish the whole place! "

    show hunter talking4 at p4_3
    voice audio.hunter_v_isee1
    hu "Oh, I see! Then you guys will need these too."

    show hunter_camp at p4_2
    show hunter smile1 at p4_2
    with move

    show hunter_camp at p4_3
    show hunter smile1 at p4_3
    with move

    show kieran confused2 at p4_2
    voice audio.kieran_v_confused1a
    ki "Huh? What is this?"

    show hunter confident2 at p4_3
    voice audio.hunter_v_conjunction4a2
    hu "It’s wood varnish. You should apply this to the area where you remove the paint to make it look polished and brand new!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_gratitude3a
    k "Oh wow! Thank you, Hunter! "

    show hunter talking4 at p4_3
    voice audio.hunter_v_response2
    hu "No problem. "

    show kieran laugh2 at p4_2
    voice audio.kieran_v_laugh1f
    ki "You guys seem pretty busy with your fundraising activity too!"

    show hunter talking2 at p4_3
    voice audio.hunter_v_conjunction2a
    hu "Yes, we’re actually in charge of making the posters and brochures. We’ve already started printing our designs, so we’re just keeping that up!"

    show eduard laugh1 at p4_4
    voice audio.eduard_v_celebrate10b
    e "Yassss, just look at how beautiful they turned out, too! Hunter here is his own little Peek-ass-o~"

    show kieran amazed1 at p4_2
    voice audio.kieran_v_amazed2b
    ki "Oh, wow! That poster does look really good! "

    show hunter smile1 at p4_3
    voice audio.hunter_v_gratitude3
    hu "Eduard guided me along the way. Taiga and Keitaro helped some too!"

    show kieran talking1 at p4_2
    voice audio.kieran_v_wait1d
    ki "Wait… Is this the same one that Yoichi’s team has been posting around town?"

    show hunter talking4 at p4_3
    voice audio.hunter_v_agree4b2
    hu "Yes, it is! We worked hard to make them as eye-catching as possible!"

    show hunter compassion2 at p4_3
    voice audio.hunter_v_conjunction1c
    hu "A-Anyway, you guys should better get going before Ms. Yuri wakes up and freaks out again."

    show keitaro laugh1 at p4_1
    voice audio.keitaro_v_laugh6
    k "Haha, you’re probably right, Hunter."

    show kieran grin1 at p4_2
    voice audio.kieran_v_gratitude2a
    ki "Thanks for helping us get what we needed, guys!"

    show eduard laugh2 at p4_4
    voice audio.eduard_v_celebrate10c
    e "No problem, Mr. Handsome! "
    e "*wink*"

    show kieran compassion2 at p4_2
    voice audio.kieran_v_laugh4d
    ki "H-Hehe…"

    hide keitaro_camp
    hide keitaro laugh1
    hide kieran_camp
    hide kieran awkward14
    with dissolve

    show eduard talking4 at p4_4
    voice audio.eduard_v_conjunction2b
    e "So, what should we do with her?"

    show hunter sigh2 at p4_3
    voice audio.hunter_v_sigh1
    hu "*sigh* I’ll get the water bucket…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop

    show keitaro_camp at left2
    show keitaro smile1 at left2
    show kieran_camp at right2
    show kieran normal1 at right2
    voice audio.keitaro_v_laugh4
    k "How was your first meeting with Ms. Yuri, Kieran?"

    show kieran compassion1 at right2
    voice audio.kieran_v_conjunction4b
    ki "Well... it was definitely an experience."
    ki "It's good to see that Eduard is making friends just like Lee, though! I would have never expected to see him working together with someone."

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "Well, Hunter is really easy to get along with, but it’s true they didn’t start off as friends either."
    k "They don’t have a lot in common, but they’re both creative at least!"

    show kieran talking2 at right2
    voice audio.kieran_v_conjunction1a
    ki "Anyway, we got the varnish, masks, and paint solution… We just need the blueprints, right?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree4b
    k "Oh, yeah! Scoutmaster Yoshi said that Sir Aiden would have those… He should be in the kitchen with Hiro!"

    show kieran talking3 at right2
    voice audio.kieran_v_agree2b
    ki "Alright! Then let’s head over there!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_kitchen_day with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu

    show aiden_apron at p4_1
    show aiden normal1 at p4_1
    show hiro_apron at p4_2
    show hiro normal1 at p4_2
    show keitaro_camp at p4_3
    show keitaro talking1 at p4_3
    show kieran_camp at p4_4
    show kieran normal1 at p4_4
    voice audio.keitaro_v_greeting2
    k "Hello, Sir Aiden and Hi-"

    play music autumn_racoon loop
    show keitaro surprised1 at p4_3
    show kieran surprised1 at p4_4
    voice audio.keitaro_v_surprised1b
    k "WAH!" with vpunch

    show hiro talking2 at p4_2
    voice audio.hiro_v_greeting1
    hi "Oh, hey there, you two!"

    show keitaro confused3 at p4_3
    voice audio.keitaro_v_hiro4
    k "H-Hiro! What are you wearing?!"

    show hiro laugh1 at p4_2
    voice audio.hiro_v_laugh1
    hi "Isn’t it cool? Bro-Aiden had a spare apron for me! It’s just my size!"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_but1
    k "B-But you aren’t wearing any-"

    show aiden playful4 at p4_1
    voice audio.aiden_v_rush3e
    a "Aww, come on, Keitaro! The little dude just needed to cool off!"

    show kieran talking5 at p4_4
    voice audio.kieran_v_conjunction3d
    ki "Well… it is pretty hot in here… and… it’s probably not just the temperature."

    show aiden talking2 at p4_1
    voice audio.aiden_v_surprised2b
    a "Oh? Is that Kieran with you? Hey, buddy!"
    a "It’s been forever since I’ve seen you around! How have you been?"

    show kieran talking3 at p4_4
    voice audio.kieran_v_aiden1a
    ki "I’m good, Sir Aiden! I’m here volunteering for the fundraiser!"

    show aiden talking1 at p4_1
    voice audio.aiden_v_amazed1
    a "Yeah, Yoshi told me! That’s great to hear – we need all the help we can get!"
    a "Thanks for taking care of him, Keitaro! I’m sure Kieran appreciates having someone show him around the camp!"

    show hiro confused1 at p4_2
    voice audio.hiro_v_thinking1
    hi "What are you guys here for though? Lunch’s already served out there. "

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_conjunction2c
    k "A-Actually, we’re working on our fundraiser activity right now! Scoutmaster Yoshi sent us out to grab a few things we needed."
    k "He mentioned that you have some blueprints for us, Sir Aiden."

    show aiden talking3 at p4_1
    voice audio.aiden_v_agree5e
    a "Oh yeah! I grabbed them from the office this morning when I saw Yoshi had left them behind."
    a "I think I placed them on one of the cabinets in the storage. I’ll go get them for you guys real quick."

    hide aiden_apron
    hide aiden talking3
    with dissolve

    show hiro_apron at left
    show hiro talking1 at left
    show keitaro_camp at center
    show keitaro normal2 at center
    show kieran_camp at right
    show kieran normal1 at right
    with move

    voice audio.hiro_v_sooo2
    hi "So, how’s the activity going, guys? Don't tell me you have another new best friend, Keitaro!"

    hide keitaro_camp
    hide keitaro normal2
    show keitaro2_camp at center
    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* Hiro…"

    show kieran talking1 at right
    voice audio.kieran_v_thinking7b
    ki "Oh, I've been meaning to ask - how did you two get the idea to go to camp together?"

    show hiro talking2 at left
    voice audio.hiro_v_conjunction2c
    hi "I actually signed us both up for the entire summer! It’s a good thing Keitaro didn’t mind, haha~"

    hide keitaro2_camp
    hide keitaro2 sigh1
    show keitaro_camp at center
    show keitaro talking1 at center
    voice audio.keitaro_v_well1
    k "Well, I’m glad you did. It’s been a lot of fun so far!"

    show kieran laugh2 at right
    voice audio.kieran_v_laugh3c
    ki "Haha! Maybe I should have done it that way with Taiga – it took forever for me to convince him to come."
    ki "It’s cool how close you guys are, even when you’re not in the same cabin together."

    show hiro annoyed3 at left
    voice audio.hiro_v_hmph1
    hi "Hmph, if I had it my way, Keitaro would be right back in ours, but ever since that stupid sportsfest bet, he started to stay with Taiga!"

    show kieran surprised4 at right
    voice audio.kieran_v_agree8e
    ki "Oh yeah... Taiga told me about that too... I was actually surprised he asked something that unreasonable…"

    show hiro laugh1 at left
    voice audio.hiro_v_laugh1
    hi "I know right?! You’re lucky you didn’t see Taiga when he was a total douchebag!"

    show keitaro worry2 at center
    voice audio.keitaro_v_hiro4
    k "H-Hiro…!"

    show kieran shy6 at right
    voice audio.kieran_v_scared2a
    ki "I still find it hard to believe that Taiga would go around doing mean stuff like that… He never did things like that before…"

    show keitaro worry3 at center
    voice audio.keitaro_v_well2
    k "W-Well, I’m sure he had his reasons. What’s important now is that he’s learned and is making up for it!"

    show hiro playful1 at left
    voice audio.hiro_v_boastful2
    hi "See, Kieran? We had to deal with Keitaro being this protective about Taiga for the first half of the term."

    show kieran compassion2 at right
    voice audio.kieran_v_laugh3b
    ki "Haha, I guess Keitaro here is a really thoughtful person to look out for Taiga like that!"

    show hiro talking2 at left
    voice audio.hiro_v_mykeitaro1
    hi "That I can agree on! "

    hide keitaro_camp
    hide keitaro worry3
    show keitaro2_camp at center
    show keitaro2 shy1 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* Y-You guys…"

    show kieran talking2 at right
    voice audio.kieran_v_conjunction1a
    ki "Anyway, it smells delicious in here! What are you guys cooking? Isn’t lunch already served?"

    show hiro talking1 at left
    voice audio.hiro_v_surprised1a
    hi "Oh, we’re making cookies to sell for our part of the activity!"
    hi "And it’s going great so far! We’re finishing one more batch then opening up our booth again!"

    show kieran thinking1 at right
    voice audio.kieran_v_thinking6d
    ki "You’re not gonna go out there selling them dressed like that… right?"

    show hiro laugh1 at left
    voice audio.hiro_v_disagree1
    hi "Hahaha, of course not! We’d get arrested if we go around outside butt naked!"

    show hiro confused1 at left
    voice audio.hiro_v_thinking1
    hi "Although Bro-Aiden did say we’d get more sales looking like this…"

    show hiro_apron at p4_2
    show hiro normal1 at p4_2
    show keitaro2_camp at p4_3
    show keitaro2 normal2 at p4_3
    show kieran_camp at p4_4
    show kieran normal1 at p4_4
    with move

    show aiden_apron at p4_1
    show aiden talking1 at p4_1
    with dissolve

    voice audio.aiden_v_agree3m
    a "And here we go! One set of bed blueprints for our little carpenters!"

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at p4_3
    show keitaro talking2 at p4_3
    voice audio.keitaro_v_gratitude1
    k "Oh, thank you, sir! "

    show aiden laugh1 at p4_1
    voice audio.aiden_v_encourage3
    a "Great! Good luck building those! The plans are pretty old, but they should be pretty solid!"

    show kieran smile1 at p4_4
    voice audio.kieran_v_gratitude2a
    ki "Thanks, Sir Aiden! We’ll let you guys get back to cooking! "

    show aiden talking2 at p4_1
    voice audio.aiden_v_goodbye1
    a "Seeya later! Grab a cookie on your way out! "

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_agree5a
    k "Alright! Thank you again, Sir Aiden and Hiro!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}After getting everything we needed, Kieran and I made our way back to the cabin.{/i}"
    k "{i}Spending the whole morning with Kieran was actually fun… He even made sure to keep me from getting lost in thought.{/i}"
    k "{i}Somehow, it feels reassuring to get closer to someone Taiga used to be with…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campfence_day with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop

    show keitaro_camp at p5_1
    show keitaro talking1 at p5_1
    show kieran_camp at p5_2
    show kieran normal1 at p5_2
    show taiga3_camp at p5_3
    show taiga normal1 at p5_3
    show yoshinori_camp at p5_4
    show yoshinori normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    voice audio.keitaro_v_greeting2
    k "Hey guys, we’re back- "

    show keitaro confused2 at p5_1
    voice audio.keitaro_v_yoichi9
    k "…Oh, Yoichi! What are you doing here?"

    show yoichi annoyed5 at p5_5
    voice audio.yoichi_v_bored1a
    yi "I just got done putting those posters up with Gramps and it was soooo boring!"
    yi "He wouldn’t let me stick them anywhere fun, so breaking a bunch of wood like this is way more exciting!"

    show yoshinori talking5 at p5_4
    voice audio.yoshinori_v_yoichi5
    yo "Yoichi, I already told you…. we’re measuring and cutting the wood…"

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_ignored1
    yi "Meh, same thing. Besides, you needed my help here!"
    yi "How else are you gonna get it done with all these skinny weaklings?"

    show yoichi playful3 at p5_5
    voice audio.yoichi_v_hah2
    yi "Just look at Snoopy McDroopy over there! He’s all skin and bones!"

    show kieran talking6 at p5_2
    voice audio.kieran_v_nostalgia1b
    ki "Haha, you’re just as wild as I remember, Yoichi~ "

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p5_5
    show yoichi2 talking1 at p5_5
    voice audio.yoichi_v_conjunction1d
    yi "Hmph, well I don’t remember anything about you. Other than you following Dynamite around like a lost puppy."

    show kieran compassion2 at p5_2
    voice audio.kieran_v_laugh2c
    ki "Hehe, I guess I didn’t make much of an impression last year…"

    show yoshinori talking3 at p5_4
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, have you boys retrieved the supplies?"

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_yessir1a
    k "Oh, yes sir! We got the blueprints, paint-removing solution, some face masks, and varnish!"

    show yoshinori talking1 at p5_4
    voice audio.yoshinori_v_impressed5d
    yo "Great! Way to think a step ahead, you two!"
    yo "While you boys were gone, Taiga and I have been measuring and cutting these boards as well."

    show yoshinori talking3 at p5_4
    voice audio.yoshinori_v_conjunction8e
    yo "We finished right before you both arrived! Taiga is quite talented at this!"

    show taiga talking2 at p5_3
    voice audio.taiga_v_conjunction4a1
    t "I-It’s not that complicated, you know."

    show kieran laugh1 at p5_2
    voice audio.kieran_v_laugh1b
    ki "I’m not surprised. Taiga has always been a crafty guy."

    show yoshinori talking2 at p5_4
    voice audio.yoshinori_v_agree1b
    yo "Indeed, he is! He really made my work faster!"
    yo "That being said, I think we’re about ready to start the next steps!"

    show yoshinori talking2 at p5_4
    yo "We’re going to start removing the graffiti, repairing holes, and fixing the ceiling!"

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_question1a
    yi "What?! No more karate-chopping planks?"

    show yoshinori sigh1 at p5_4
    voice audio.yoshinori_v_yoichi4
    yo "Yoichi… I had to get rid of some of the good wood because of that…"
    yo "If you really want to help, then wipe the walls with us."

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_lame1
    yi "Count me out. That’s lame."
    yi "I’ll just go bug Torch-head for food. All that kapow-ing got me hungry."

    hide yoichi_camp
    hide yoichi annoyed1
    with dissolve

    show keitaro_camp at p4_1
    show keitaro laugh1 at p4_1
    show kieran_camp at p4_2
    show kieran laugh1 at p4_2
    show taiga3_camp at p4_3
    show taiga smile1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori angry2 at p4_4
    with move

    voice audio.yoshinori_v_yoichi6
    yo "W-Wait, Yoichi…!"

    show yoshinori sigh2 at p4_4
    voice audio.yoshinori_v_sigh2
    yo "*sigh* I thought he wanted to help…"

    show taiga laugh3 at p4_3
    voice audio.taiga2_v_laugh1a
    t "Haha, come on, you’re lucky you got him to stick around this long."
    t "You knew the second real work starts, he was gonna bail."

    show keitaro smile2 at p4_1
    voice audio.keitaro_v_laugh4
    k "Hehe, that is just like Yoichi."

    show kieran talking2 at p4_2
    voice audio.kieran_v_conjunction7e
    ki "And besides, we’re back now and ready to help too!"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_agree1b
    yo "That’s true, haha! "
    yo "Anyway, I was thinking of changing our plans a little."
    yo "Originally, we were going to clean up the walls first, but by the time we’re through, it’ll be too dark to work on the exterior repairs."
    yo "It’ll be better if we go up and fix the holes on the roof while it’s still daytime."
    yo "We’ll patch up any of the missing shingles before moving back inside! "

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_confident1
    yo "Alright! Follow me, boys!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop

    show kieran_camp at p4_1
    show kieran normal1 at p4_1
    show taiga3_camp at p4_2
    show taiga normal1 at p4_2
    show keitaro_camp at p4_3
    show keitaro normal2 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_agree6a
    yo "Alright, the ladder is all set up! I’ll go ahead and bring the tools and materials to the roof!"
    yo "You boys follow me, but be careful and don’t slip!"

    hide yoshinori_camp
    hide yoshinori talking2
    with dissolve

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_okay1
    k "I’ll go next!"

    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show kieran thinking1 at p4_1
    ki "..."

    show taiga3_camp at p4_3
    show taiga talking3 at p4_3
    with move

    voice audio.taiga_v_keiran6
    t "Are you coming?"

    show kieran fear1 at p4_1
    voice audio.kieran_v_thinking5f
    ki "U-Um… Maybe I can stay down here?"

    show taiga confused1 at p4_3
    voice audio.taiga_v_question2a
    t "W-What? Why?"

    show kieran fear2 at p4_1
    voice audio.kieran_v_taiga9b
    ki "D-Did you forget?"

    show taiga thinking3 at p4_3
    voice audio.taiga_v_sigh4
    t "Oh, right… You’re not really a fan of heights…"

    show kieran annoyed4 at p4_1
    voice audio.kieran_v_hey5e
    ki "H-Hey! You’re scared of plenty of things too, you know!"

    show taiga compassion2 at p4_3
    voice audio.taiga2_v_compassion2b
    t "Haha, it’s alright – just go up first, and I’ll follow right behind. "
    t "I’ll make sure you don’t fall."

    show kieran awkward2 at p4_1
    voice audio.kieran_v_agree15d
    ki "O-Okay… If you say so…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_taigafx with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu

    show fx taigafr_1 at fx_pos with dissolve
    voice audio.keitaro_v_amazed2
    k "Oh wow, the view up here is actually kinda nice! You can see the whole camp!"

    voice audio.yoshinori_v_laugh1
    yo "Haha, yeah! I remember back when we were scouts, we’d secretly climb up our cabin roof and watch the sunset to relax."
    yo "We had to be careful though, if Sir Goro found out, we would get in trouble!"

    voice audio.keitaro_v_surprised7
    k "Eh? I never thought you would break the rules like that, sir!"

    voice audio.yoshinori_v_conjunction8b
    yo "W-Well… I wasn’t exactly a model scout back then. Let’s just say I’ve learned a lot over the years!"

    voice audio.keitaro_v_isee1
    k "I see, hehe."

    show fx taigafr_2 at fx_pos with dissolve
    voice audio.taiga2_v_rush2b
    t "Come on, Kieran! Keep going! You’re not gonna feel any better till you’re off the ladder!"

    voice audio.kieran_v_taiga5b
    ki "I-I can’t help it, Taiga! M-My legs are shaking too much!"

    voice audio.taiga2_v_annoyed1b
    t "Ugh, fine. I guess I have to push you."

    show fx taigafr_3 at fx_pos with dissolve
    voice audio.kieran_v_surprised2a
    ki "Ack! Where are you grabbing, Taiga?!"

    voice audio.taiga_v_disagree3
    t "J-Just shut up and climb!"

    show fx taigafr_4 at fx_pos with dissolve
    voice audio.keitaro_v_surprised1b
    k "Wah! Taiga, Kieran, are you two alright?!"

    voice audio.taiga_v_pain3
    t "Hngh! Kieran's stuck over here...!"

    voice audio.keitaro_v_surprised6
    k "Stuck? What do you mean?"

    voice audio.kieran_v_scared1d
    ki "M-My legs won’t m-move…!!"

    voice audio.taiga2_v_rush1c
    t "Just grab his hand and pull him up there already!"

    voice audio.keitaro_v_okay1
    k "O-Okay…!"

    show fx taigafr_5 at fx_pos with dissolve
    voice audio.keitaro_v_annoyed3c
    k "Hngh!!"

    voice audio.taiga_v_angry3b
    t "Grrr..!"

    show fx taigafr_6 at fx_pos with dissolve
    voice audio.kieran_v_panic2g
    ki "Oof!"

    voice audio.taiga2_v_relief2c
    t "*huff* You know, for a skinny guy, your butt weighs a ton."

    voice audio.kieran_v_hey5e
    ki "H-Hey…! You were the one groping me!"

    voice audio.keitaro_v_compassion6
    k "Are you alright, Kieran? Can you stand now?"

    voice audio.kieran_v_agree9c
    ki "Y-Yeah, it’s not so bad anymore… I guess the shaky ladder just scared me."

    voice audio.taiga2_v_annoyed1e
    t "Ugh... Quit being such a baby, Kieran. I was there the whole time to catch you..."

    voice audio.keitaro_v_taiga6
    k "Come on, Taiga. Don't be so mean..."

    voice audio.kieran_v_rush1g
    ki "I'm really fine now, guys! Let's go get to work!"

    voice audio.keitaro_v_agree5a
    k "Alright! Scoutmaster Yoshi is setting up on the other side of the roof!"

    show fx taigafr_7 at fx_pos with dissolve
    voice audio.yoshinori_v_surprised4a
    yo "Oh, there you boys are! Did you have any trouble climbing?"

    voice audio.taiga2_v_conjunction3b
    t "Well, one of us did."

    voice audio.kieran_v_taiga5b
    ki "Shh, Taiga…!"

    voice audio.keitaro_v_amazed4
    k "Whoa, that hole is huge, sir! Was it really that big from the inside?"
    k "It looks like the bricks around it are crushed too – did the scouts really do this last year?!"

    voice audio.yoshinori_v_conjunction4a
    yo "Oh no, this was actually caused by a tree falling onto the roof."
    yo "And don’t worry, boys, it’s not as bad as it seems! We just have to remove the damaged pieces and lay down the new planks!"

    voice audio.yoshinori_v_rush2
    yo "Once we’re done with that, we’ll get started on the shingles! You boys ready to work?"

    all "Yes, sir!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound hammer
    $ time_transition_day_to_sunset()

    scene bg_taigafx with fade
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu

    show fx taigafr_8 at fx_pos with dissolve
    voice audio.keitaro_v_relief3
    k "Whew, we did it!"

    voice audio.kieran_v_agree8d
    ki "Yeah, it looks just like new! "

    voice audio.yoshinori_v_impressed3
    yo "Great work, everyone! We managed to get this task done just before sundown."
    yo "I guess we can take care of the broken windows tomorrow along with building the beds. "

    voice audio.yoshinori_v_thinking1
    yo "I’ll try to cut up some wood based on the blueprints before then."
    yo "If you boys still have energy, we can still work on the interior."

    voice audio.taiga2_v_rush2c
    t "I’m not tired at all. Bring it on."

    voice audio.keitaro_v_agree3
    k "Me too! It’d be nice if we can get more things done!"

    voice audio.yoshinori_v_encourage1
    yo "That’s the spirit! You boys ready to go down then?"

    voice audio.taiga_v_scheming2
    t "Hehe, I dunno, ask Kieran~ "

    voice audio.kieran_v_annoyed1d
    ki "J-Just keep your hands off my butt this time…"

    voice audio.keitaro_v_dontworry1
    k "Haha, don’t worry, Kieran, I’ll help you get down too!"

    voice audio.kieran_v_gratitude2d
    ki "T-Thanks, Keitaro… "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu

    scene bg_cabin_broken3_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop

    show kieran_camp at p4_1
    show kieran normal1 at p4_1
    show taiga3_camp at p4_2
    show taiga normal1 at p4_2
    show keitaro_camp at p4_3
    show keitaro normal1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori relief1 at p4_4
    voice audio.yoshinori_v_relief1
    yo "Whew, it’s a good thing I installed the light here earlier. "
    yo "It’s still probably too dark to work on any major repairs, but we can clean up the walls!"

    show keitaro worry1 at p4_3
    voice audio.keitaro_v_sympathy1
    k "All the stuff written on them is kinda unsettling... It was bothering me yesterday while we were working..."

    show kieran worry1 at p4_1
    voice audio.kieran_v_agree8f
    ki "Yeah… This graffiti is pretty vulgar… "

    show yoshinori sigh1 at p4_4
    voice audio.yoshinori_v_sigh1
    yo "*sigh* I’ve been wanting to remove it for a while now, but I’ve never had the time."
    yo "You both are correct though, we don’t want any new scouts to see, so let’s get rid of it!"

    show taiga talking4 at p4_2
    voice audio.taiga2_v_conjunction1a
    t "We have the cleaning materials from Natsumi ready over here."

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_impressed4
    yo "Good, I will take care of the ones inside the bathroom and leave you three here to work together."
    yo "Make sure you remove every trace of them! Also, don't forget to wear your masks!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    show yoshinori grin1 at p4_4
    voice audio.yoshinori_v_amazed1
    yo "Excellent! I’m counting on you three!"

    hide yoshinori_camp
    hide yoshinori grin1
    with dissolve

    show kieran_camp at left
    show kieran normal1 at left
    show taiga3_camp at center
    show taiga normal1 at center
    show keitaro_camp at right
    show keitaro thinking2 at right
    with move

    voice audio.keitaro_v_letssee1
    k "Now let’s see… Which one should we start with?"

    show taiga confused2 at center
    voice audio.taiga2_v_thinking1d
    t "How about the biggest eyesore right over there?"

    show cg_blur at truecenter
    show fx taigafr_9 at fx_pos with dissolve
    voice audio.keitaro_v_surprised9
    k "Y-You mean this one that says… “Camp Buddy Sux”? Why did they spell it like that?"

    voice audio.kieran_v_unsure2f
    ki "They probably thought it made them sound edgier…"

    voice audio.keitaro_v_thinking5a
    k "Why would somebody write that anyway?"

    voice audio.taiga2_v_conjunction3b
    t "You know about the shitshow last year – some of the scouts really hated the camp back then."

    voice audio.keitaro_v_sigh5
    k "Wouldn’t they just leave if they hated it so much?"

    voice audio.taiga2_v_disagree2b
    t "You’d think so, but I guess not…"

    voice audio.kieran_v_conjunction2b
    ki "Well, none of that matters anymore, right? They’re all gone now, so let's get rid of the last of those bad memories!"

    voice audio.keitaro_v_agree5e
    k "Okay, let’s clean this up then!"

    show fx taigafr_10 at fx_pos with dissolve
    play sound wiping
    $ renpy.pause (3.0, hard=True)
    show fx taigafr_11 at fx_pos with dissolve
    voice audio.keitaro_v_amazed2
    k "Wow, that came off pretty fast! This solution Natsumi gave sure is effective!"

    voice audio.kieran_v_agree8h
    ki "Yeah, you can’t even tell anything was there anymore."

    voice audio.taiga2_v_guys1a
    t "Ready to move on to the next one?"

    voice audio.keitaro_v_agree2
    k "Yeah!"

    show fx taigafr_12 at fx_pos with dissolve
    voice audio.keitaro_v_thinking3
    k "What about these umm… drawings?"

    voice audio.taiga2_v_laugh1c
    t "Pfft! That's a lot of dicks..."

    voice audio.kieran_v_thinking7e
    ki "I never really got why people draw dicks on walls all the time… Is it supposed to be offensive?"
    ki "I mean, we all have one, right?"

    voice audio.taiga2_v_agree3a
    t "Yeah, and that one over there looks like your self-portrait! It’s shaped just like yours!"

    voice audio.kieran_v_hey5b
    ki "H-Hey! Mine isn’t that weird-looking! And why are you staring at my junk, Taiga?!"

    voice audio.taiga_v_laugh4a
    t "And look at the size of that one! Why is it so long? You could wrap that around your waist and make it a belt! HAHAHA!!"

    voice audio.keitaro_v_taiga5
    k "Y-You seem to be enjoying this, Taiga…"

    voice audio.kieran_v_nostalgia3a
    ki "Yeah, he’s always had this kind of immature sense of humor with jokes. I guess some things never change."

    voice audio.taiga_v_laugh5b
    t "You two gotta admit this is funny! Especially that rocket-shaped one covered with hair! Hahaha!"

    voice audio.keitaro_v_rush1
    k "L-Let’s get these rubbed off before Scoutmaster Yoshi sees them..."

    voice audio.taiga_v_scheming3
    t "Pfft… Right… Rub…"

    voice audio.kieran_v_doubt2b
    ki "Come on, Taiga. Really?"

    show fx taigafr_13 at fx_pos with dissolve
    play sound wiping
    $ renpy.pause (3.0, hard=True)
    show fx taigafr_14 at fx_pos with dissolve
    voice audio.keitaro_v_agree5d
    k "And... gone! That’s the last of them!"

    voice audio.kieran_v_taiga5c
    ki "D-Did you really have to make it look like the dicks were shooting stuff out while we were cleaning...?"

    voice audio.taiga_v_scheming3
    t "Hehehe, come on, that was hilarious."

    voice audio.keitaro_v_laugh4
    k "I-It was pretty funny…"

    voice audio.kieran_v_sigh2
    ki "*sigh* Let’s go to the next one already…"

    voice audio.keitaro_v_agree5e
    k "Right! We have quite a few more to cover."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_cabin_broken4_night with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play music red_tiger_slow loop

    show kieran_camp at left
    show kieran tired1 at left
    show taiga3_camp at center
    show taiga tired1 at center
    show keitaro_camp at right
    show keitaro normal2 at right
    voice audio.taiga2_v_relief1c
    t "Whew… I think that’s the last of it…"

    show kieran tired2 at left
    voice audio.kieran_v_suspicious1a
    ki "I can’t believe there were so many of them… Did these people spend all their time drawing and writing in here?"

    show keitaro worry2 at right
    voice audio.keitaro_v_guys1a
    k "Hold on guys, I think there’s one more…"

    show cg_fade at truecenter
    show fx taiga14 at fx_pos with dissolve
    voice audio.kieran_v_confused1c
    ki "I-Is that supposed to be…?"
    k "...!"

    voice audio.taiga2_v_denial3c
    t "Haha, you’ve gotta be kidding me! They really made a mural of me too?"

    voice audio.keitaro_v_surprised7
    k "Eh? It doesn’t bother you…?"

    voice audio.taiga2_v_disagree1c
    t "Nah, it’s no big deal. You gotta admit I look pretty dope here."

    voice audio.keitaro_v_taiga6
    k "Taiga…"

    voice audio.taiga2_v_keitaro2d
    t "Come on, Keitaro! The past is the past, right? No reason to get upset over it now."

    voice audio.keitaro_v_agree4d
    k "You’re right…"

    hide cg_fade
    hide fx taiga14
    with dissolve

    show taiga talking4 at center
    voice audio.taiga2_v_here1c
    t "Here, let me wipe that off."

    show taiga3_camp at right
    show taiga normal3 at right
    show keitaro_camp at center
    show keitaro smile1 at center
    with move

    scene cg black with fade
    play sound wiping
    $ renpy.pause (2.0, hard=True)
    scene bg_cabin_fixed_night
    with dissolve

    show keitaro_camp at right
    show keitaro smile1 at right
    show taiga3_camp at center
    show kieran_camp at left
    show kieran normal1 at left
    show taiga grin1 at center
    voice audio.taiga2_v_laugh2c
    t "There, all clean!"

    show keitaro smile1 at right
    k "{i}(Watching Taiga wipe away that hateful doodle of himself makes me realize just how strong of a person he is...){/i}"
    k "{i}(To see him being able to move on from his past like this just shows how far he's come...){/i}"

    show kieran_camp at p4_1
    show kieran normal1 at p4_1
    show taiga3_camp at p4_2
    show taiga smile1 at p4_2
    show keitaro_camp at p4_3
    show keitaro smile1 at p4_3
    with move

    show yoshinori_camp at p4_4
    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_goodeve1a
    yo "Hey there! I just finished cleaning up the bathroom!"

    show yoshinori surprised1 at p4_4
    voice audio.yoshinori_v_surprised1b
    yo "Whoa! The walls are so spick and span! Great job, everyone!"

    show kieran talking3 at p4_1
    voice audio.kieran_v_gratitude1e
    ki "Thank you, sir! "

    show yoshinori amazed1 at p4_4
    voice audio.yoshinori_v_impressed5c
    yo "You boys have worked so hard today, so why don’t we call it an evening? You all must be hungry!"

    show taiga talking4 at p4_2
    voice audio.taiga2_v_agree3b
    t "Hell yeah, I’m starving after today."

    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "I also told Aiden to give you guys ice cream for dessert, as a little reward for all the hard work today!"

    show kieran amazed1 at p4_1
    voice audio.kieran_v_amazed2e
    ki "Wow, I love ice cream! I hope he has mango flavor! "

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_goodbye1
    yo "See you all tomorrow then! Enjoy your meal and get a good night’s rest!"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}As soon as we wrapped up, we went straight to the mess hall to grab dinner. We were hungry after such a busy day and ate plenty.{/i}"
    k "{i}After chilling and letting our food settle, we went back to our cabin to take a shower before getting ready for bed.{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}Honestly… I thought this day was gonna be awkward, especially after what I found out about Kieran and Taiga yesterday… but it ended up being really nice….{/i}"
    k "{i}I got to hang out with Kieran and learn more about him… {/i}"
    k "{i}Now I'm starting to see why Taiga and Kieran were together in the first place...{/i}"
    k "{i}Is it possible... that they're falling for each other again...?{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day24_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
