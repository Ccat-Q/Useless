label day33_taigage:
    $ day = timeline_day33
    $ location = location_cabin
    $ time = timeline_timeday
    scene bg_cabin_taiga_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop

    show eduard_camp at left2
    show eduard surprised1 at left2
    show lee_camp at right2
    show lee surprised1 at right2
    voice audio.eduard_v_surprised1c
    e "*gasp* Are you seeing what I’m seeing, Lee…?"

    show lee surprised1 at right2
    voice audio.lee_v_agree1c
    l "I-Indeed… It appears that Taiga and Keitaro are huddled together in the same bed! How did we not notice this last night?!"

    show eduard talking4 at left2
    voice audio.eduard_v_omg1
    e "What in the world happened?! I thought they were having a fallout?!"

    show lee talking1 at right2
    voice audio.lee_v_idea1
    l "It seems they have resolved whatever issues they had yesterday…"

    show eduard laugh1 at left2
    voice audio.eduard_v_conjunction1d
    e "W-Well, I can believe that, but them cuddling?! Why weren’t we invited to the slumber party?!"

    show eduard surprised4 at left2
    show lee surprised3 at right2
    voice audio.taiga_v_disagree4
    t "Nnn… Shut up, you two… We’re trying to sleep here…"

    show lee talking1 at right2
    voice audio.lee_v_agree4b2
    l "O-Of course, Taiga..!"

    show eduard compassion2 at left2
    voice audio.eduard_v_sigh2
    e "*sigh* I guess this is better than seeing them argue…"

    show lee relief4 at right2
    voice audio.lee_v_agree1c
    l "Indeed. I am relieved that things have taken a good turn."

    voice audio.taiga2_v_annoyed1b
    t "Leave us alone…"

    show lee talking3 at right2
    voice audio.lee_v_rush1
    l "Come on, Ed. We should evacuate before Taiga throws a fit."

    show eduard confident3 at left2
    voice audio.eduard_v_agree5b
    e "Yeah, you’re right. I am so not gonna stress out this early. Let’s go."

    hide eduard_camp
    hide eduard talking1
    hide lee_camp
    hide lee talking3
    with dissolve

    show keitaro2_sleep at p4_1
    show keitaro2 worry1 at p4_1
    show taiga3_sleep at p4_2
    show taiga normal3 at p4_2
    with dissolve

    voice audio.keitaro_v_unsure4b
    k "A-Are you sure that was okay, Taiga…?"

    show taiga talking3 at p4_2
    voice audio.taiga2_v_compassion2b
    t "Yeah, don’t sweat it."

    show keitaro2 thinking2 at p4_1
    voice audio.keitaro_v_thinking2
    k "It was kinda embarrassing that they saw us cuddling though…"

    show taiga annoyed4 at p4_2
    voice audio.taiga_v_meh3
    t "Meh, they were gonna find out one way or the other, so it's not a big deal."
    t "Besides, they did leave us in here all alone now, you know."

    show taiga3_sleep at left2
    show taiga confident1 at left2
    with move

    voice audio.taiga2_v_thinking2c
    t "Now, where were we~?"

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep_blush1 at p4_1
    show keitaro surprised1 at p4_1
    voice audio.keitaro_v_surprised1b
    k "W-Wah…! Taiga, you’re-"

    hide taiga3_sleep
    hide taiga confident1
    show taiga3_sleep_blush1 at left2
    show taiga playful2 at left2
    voice audio.taiga_v_scheming8
    t "Rock hard? Hell yeah, I am."

    show keitaro pain2 at p4_1
    voice audio.keitaro_v_mnn1a
    k "Hngh…"

    show taiga talking1 at left2
    voice audio.taiga2_v_hey1e
    t "Hey, you’re one to talk. Last time we slept beside each other, you had your boner up against my ass."

    hide keitaro_sleep_blush1
    hide keitaro shy3
    show keitaro_sleep_blush2 at p4_1
    show keitaro surprised1 at p4_1
    voice audio.keitaro_v_question4
    k "G-Gah! You still remember that…?!"

    show taiga grin1 at left2
    voice audio.taiga2_v_laugh2a
    t "How could I forget? And who doesn’t get horny in the morning anyways? "

    hide keitaro_sleep_blush2
    hide keitaro surprised1
    show keitaro2_sleep_blush1 at p4_1
    show keitaro2 shy1 at p4_1
    voice audio.keitaro_v_mnn1b
    k "Nnn…"

    show taiga playful1 at left2
    voice audio.taiga2_v_rush1c
    t "Come on, let’s fool around a little. You’re my boyfriend now, after all~"

    hide keitaro2_sleep_blush1
    hide keitaro2 shy1
    show keitaro_sleep_blush2 at p4_1
    show keitaro compassion1 at p4_1
    voice audio.keitaro_v_taiga7
    k "Wah… Taiga…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)


    $ foreplay_bg = "cabin_taiga"
    $ character = "Taiga"
    $ char1 = "Keitaro"
    $ char2 = "Taiga"
    $ label_afterforeplay = "day33_taiga_afterforeplayge"
    $ foreplay_costume_char1 = "sleep2"
    $ foreplay_costume_char2 = "sleep"
    jump foreplay

label day33_taiga_afterforeplayge:
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    show screen location
    show screen timeline
    show screen quick_menu
    scene cg black with fade
    play music seagaze loop
    k "{i}Taiga and I continued to fondle each other in the bunk, desiring for one another with each touch...{/i}"

    if score_taigabot > score_taigatop:
        jump day33_taigage_8a
    elif score_taigatop > score_taigabot:
        jump day33_taigage_8b
    else:
        $ choicet = renpy.random.randint(1,2)
        if choicet == 1:
            jump day33_taigage_8a
        elif choicet == 2:
            jump day33_taigage_8b

label day33_taigaaftersxge:
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_cabin_taiga_day with fade
    play music outdoors loop
    play bgsound birds loop

    show keitaro_naked at left3
    show keitaro worry1 at left3
    show taiga3_naked at right3
    show taiga relief1 at right3
    voice audio.keitaro_v_worry2a
    k "Looks like we made a mess… It’s all over the sheets…"

    show taiga relief2 at right3
    voice audio.taiga2_v_relief2a
    t "Heh… That felt really good though…"

    show keitaro talking2 at left3
    voice audio.keitaro_v_rush3b
    k "We better get dressed and change the sheets before anyone comes in here…"

    show taiga relief2 at right3
    voice audio.taiga2_v_compassion3b
    t "Come on, you’re always in such a hurry after we finish."
    t "Chill here with me a little… Cuddling after sex is the best, you know."

    show taiga3_naked at right4
    show taiga relief2 at right4
    with move

    show keitaro panic2 at left3
    voice audio.keitaro_v_aah2
    k "W-Wah…! I-It’s sticky, Taiga…!"

    show taiga playful2 at right4
    voice audio.taiga_v_scheming8
    t "So what? Hehehe…"

    show keitaro sigh1 at left3
    voice audio.keitaro_v_sigh4
    k "*sigh*"

    $ renpy.pause (2.0, hard=True)
    show taiga talking2 at right4
    voice audio.taiga2_v_keitaro4d
    t "Hey, Keitaro…"

    show keitaro confused1 at left3
    voice audio.keitaro_v_question1
    k "Y-Yes, Taiga…?"

    show taiga smile1 at right4
    show keitaro shy1 at left3
    t "*kisses Keitaro on the lips*"

    hide keitaro_naked
    hide keitaro shy1
    show keitaro_naked_blush1 at left3
    show keitaro surprised1 at left3
    k "...!"

    show taiga3_naked at right3
    show taiga compassion3 at right3
    with move

    voice audio.taiga_v_i2
    t "I’m really glad I met you."

    show keitaro compassion3 at left3
    voice audio.keitaro_v_taiga6
    k "Taiga…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}Taiga’s like a whole new person today… He’s romantic and sweet, and I can tell he couldn’t be any happier than he is now.{/i}"
    k "{i}We cuddled in bed for a little while longer before eventually deciding to clean up, take a shower and get dressed.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_campsiteday with fade
    play music adventure loop
    play bgsound birds loop

    show keitaro_camp_camera at left2
    show keitaro amazed1 at left2
    show taiga3_camp at right2
    show taiga smile1 at right2
    voice audio.keitaro_v_amazed2
    k "Wow, the weather today is really nice! I wonder what everyone else is up to?"

    show taiga talking3 at right2
    voice audio.taiga2_v_unsure1a
    t "I’m not sure either. It looks like the scoutmasters aren’t gonna give us any activities either."

    show keitaro_camp_camera at p5_1
    show keitaro normal1 at p5_1
    show taiga3_camp at p5_2
    show taiga normal4 at p5_2
    with move

    show felix_camp at p5_5
    show felix worry1 at p5_5
    with dissolve

    f "..."

    show keitaro confused1 at p5_1
    voice audio.keitaro_v_surprised6
    k "Huh? Isn’t that Felix? "

    show taiga talking2 at p5_2
    voice audio.taiga2_v_agree3a
    t "Oh yeah. He looks like he’s worried about something, though."

    show keitaro confused3 at p5_1
    voice audio.keitaro_v_unsure2
    k "Maybe we should go talk to him?"

    show taiga laugh1 at p5_2
    voice audio.taiga2_v_laugh2a
    t "Hehe… You never change, Keitaro. Always sticking your nose in other people’s business."

    hide keitaro_camp_camera
    hide keitaro confused3
    show keitaro2_camp_camera at p5_1
    show keitaro2 annoyed1 at p5_1
    voice audio.keitaro_v_hey2
    k "H-Hey… I just want to help…"

    show taiga talking3 at p5_2
    voice audio.taiga2_v_agree2a
    t "Haha! I know, I know! I’m just messing with you. Let’s go check up on him."

    show keitaro2_camp_camera at left
    show keitaro2 talking1 at left
    show taiga3_camp at center
    show taiga normal4 at center
    show felix_camp at right
    show felix worry1 at right
    with move

    hide keitaro2_camp_camera
    hide keitaro2 talking1
    show keitaro_camp_camera at left
    show keitaro talking1 at left
    voice audio.keitaro_v_greeting2
    k "Hello, Felix! "

    show felix talking2 at right
    voice audio.felix_v_greeting2a
    f "Oh… Keitaro, Taiga… Good morning."

    show taiga confused2 at center
    voice audio.taiga2_v_thinking2b
    t "You look sulkier than usual. Is something bothering you?"

    show keitaro panic2 at left
    voice audio.keitaro_v_taiga5
    k "T-Taiga…!"

    show felix talking1 at right
    voice audio.felix_v_conjunction2c
    f "W-Well… Taiga’s not wrong, Keitaro… I actually am worried right now… My dad's arriving anytime now…"

    show keitaro confused3 at left
    voice audio.keitaro_v_surprised6
    k "Your dad? Is he gonna pick you up early?"

    show felix talking5 at right
    voice audio.felix_v_denial2a
    f "Umm… It’s not like that. He’s just visiting to check out the camp. "
    f "I’ve been telling him stories about how much fun I’ve been having here."

    show felix talking2 at right
    voice audio.felix_v_conjunction3b1
    f "I figured it’d be nice to invite him before the camp ends so he can see for himself."

    show taiga talking3 at center
    voice audio.taiga2_v_impressed3a
    t "Oh, that’s neat. What does your dad do, even?"

    show felix talking1 at right
    voice audio.felix_v_conjunction2b
    f "He’s an author who owns his own publishing company."

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Wow! That’s awesome…! I didn’t expect that at all!"

    show taiga thinking2 at center
    voice audio.taiga2_v_thinking2a
    t "So, is your dad like famous or something?"

    show felix talking2 at right
    voice audio.felix_v_agree1b
    f "I guess you could say that… He has sold over a million books worldwide and sponsored a lot of other independent authors as well."

    show taiga surprised1 at center
    voice audio.taiga_v_confused3a
    t "W-What?! How can you say that so casually?!"

    show felix talking1 at right
    voice audio.felix_v_conjunction2c
    f "I thought everyone knew... The company’s name is Clermont Media, after all. "

    show keitaro talking2 at left
    voice audio.keitaro_v_oh4
    k "Oh, no wonder your last name sounded so familiar!"
    k "I’m curious though, Felix… What are you doing in Camp Buddy then?"

    show felix confused2 at right
    voice audio.felix_v_confused1
    f "W-What do you mean?"

    show taiga talking2 at center
    voice audio.taiga2_v_conjunction1b
    t "He means that this place is kinda trashy and run-down for a rich person like you."

    show keitaro panic1 at left
    voice audio.keitaro_v_denial4
    k "A-Ack, that’s not what I meant, Taiga! I-I’m just surprised there isn’t other stuff your family would rather have you do during the summer."

    show felix talking1 at right
    voice audio.felix_v_denial2a
    f "Hmm… I don’t think so… I mean, even I wouldn’t want to be anywhere else."

    show keitaro confused1 at left
    voice audio.keitaro_v_confused1
    k "What makes you say that, Felix…?"

    show felix talking5 at right
    voice audio.felix_v_conjunction2c
    f "Well… I was always bullied at school for getting special treatment by the teachers, even though I went to an exclusive private school… "
    f "My dad thought it was best to have private tutors come over, so I’ve really just been homeschooled for a long time."

    show felix shy1 at right
    voice audio.felix_v_thinking1b
    f "I got so used to staying at home that I didn’t even go outside anymore… It made my dad worry so much that he thought he might have been depriving me of any fun."

    show felix talking1 at right
    f "That’s when he came across an online article about this place and asked me if I wanted to spend my summer vacation here."

    show felix laugh1 at right
    voice audio.felix_v_laugh1a
    f "I didn’t think trying something new like this would be so bad, so I agreed to do it. "

    show felix talking2 at right
    f "However, I tried to keep my family profile a secret since I didn’t want the same thing that happened to me at school to happen here…"

    show keitaro confused1 at left
    voice audio.keitaro_v_oh4
    k "Oh… Are you sure it’s alright for you to tell us all of this, Felix?"

    show felix talking3 at right
    voice audio.felix_v_compassion4d
    f "It’s okay. You guys are my friends. Even if you did know, I don’t think it would have changed the way you see me."
    f "I’m just happy to get the same treatment as everyone else and finally feel like a normal person. "

    show taiga talking4 at center
    voice audio.taiga2_v_compliment2a
    t "Must be nice living the dream life though. You get to have whatever you want, anytime you want it!"

    show felix talking1 at right
    voice audio.felix_v_disagree1a
    f "That’s not true, Taiga… I never had real friends until I met all of you guys… "
    f "I know I’m not good at socializing… And on top of that I know I was obnoxious at first, complaining about almost everything… "

    show felix thinking1 at right
    voice audio.felix_v_thinking1b
    f "If it were any other people, they would’ve left me right away. In fact, the people who stuck around me back then were only after my money…"

    show felix talking5 at right
    voice audio.felix_v_conjunction2b
    f "Well… my father’s money…"

    show felix compassion2 at right
    f "But like I said..! Everything is different here! I couldn’t really ask for more."

    show keitaro smile1 at left
    voice audio.keitaro_v_laugh4
    k "I’m so glad that you think that way, Felix! All of us learned a lot from each other here!"

    show felix talking4 at right
    voice audio.felix_v_agree1a
    f "You’re right. That’s why I thought my dad should really see this place for himself! "

    show taiga confused2 at center
    voice audio.taiga2_v_thinking2a
    t "Is he just gonna drop by to say hi or something?"

    show felix talking2 at right
    voice audio.felix_v_denial2a
    f "Oh no, I plan to give him a tour around the camp. He was interested to see what goes on here when I asked for some help during the fundraising."

    show taiga confused1 at center
    voice audio.taiga2_v_confused1a
    t "Help? "

    show felix talking3 at right
    voice audio.felix_v_agree1b
    f "Yeah! I asked him to invest in Camp Buddy!"

    show taiga surprised1 at center
    voice audio.taiga_v_confused3a
    t "You did what?! "

    show felix sad4 at right
    voice audio.felix_v_conjunction2a
    f "Well… When everyone was busy with the fundraising and advertisement campaign, I wanted to help out in any way I could too…"
    f "I know the campaign was successful, but I still didn’t want to leave the camp without helping…"
    f "I explained the situation to my dad and asked him if he could help out the camp financially…"

    show taiga talking5 at center
    voice audio.taiga2_v_doubt1b
    t "For real?! "

    show keitaro talking2 at left
    voice audio.keitaro_v_felix3
    k "Have you told the scoutmasters any of this yet, Felix?"

    show felix talking2 at right
    voice audio.felix_v_disagree2a
    f "N-No… He didn’t want the scoutmasters to show him around… He said that he wants a personal tour from me…"
    f "He’s afraid that if the scoutmasters realize who he is, they might give him a biased tour."

    show taiga thinking2 at center
    voice audio.taiga2_v_agree4b
    t "I guess that makes sense…"

    show felix worry4 at right
    voice audio.felix_v_conjunction3b2
    f "It actually makes me really nervous that I haven’t informed the scoutmasters of his visit…"

    show taiga surprised2 at center
    voice audio.taiga2_v_surprised1c
    t "Oh, I’m sure they won’t care. Your dad’s a potential investor, after all."

    show felix talking3 at right
    voice audio.felix_v_agree1c
    f "T-That’s what I thought too… But I’m more worried that I won’t be able to give him a proper tour…"

    show keitaro confused1 at left
    voice audio.keitaro_v_surprised7
    k "Eh? Why?"

    show felix talking6 at right
    voice audio.felix_v_conjunction2a
    f "I’m not really a chatty person… even with my father…"
    f "If you think about it, it’s like the whole camp’s future financial situation rests in my hands."

    hide keitaro_camp_camera
    hide keitaro confused1
    show keitaro2_camp_camera at left
    show keitaro2 compassion3 at left
    voice audio.keitaro_v_worry1c
    k "C-Calm down, Felix... I think you’re stressing about this too much… It’s your father after all…"

    show felix talking1 at right
    voice audio.felix_v_conjunction3b2
    f "Well, even if he is my father, it takes professional business skills to promote the camp for something as huge as a sponsorship grant."

    hide keitaro2_camp_camera
    hide keitaro2 compassion3
    show keitaro_camp_camera at left
    show keitaro worry1 at left
    voice audio.keitaro_v_sad1
    k "Aww, Felix… I wish we could help you somehow…"

    show felix thinking1 at right
    f "..."

    show felix talking4 at right
    voice audio.felix_v_idea2
    f "Actually! You guys can!"

    show taiga confused1 at center
    voice audio.taiga2_v_confused1b
    t "W-What…? How?"

    show felix confused2 at right
    voice audio.felix_v_request1
    f "Maybe you could help me show him around instead?!"

    show taiga surprised3 at center
    voice audio.taiga_v_confused3a
    t "W-What?! Isn’t that like, a ton of pressure?!"

    show felix sigh1 at right
    voice audio.felix_v_sigh4
    f "Now you understand how I’m feeling…?"

    hide taiga3_camp
    hide taiga surprised3
    show taiga2_camp at center
    show taiga2 worry1 at center
    voice audio.taiga2_v_agree3d
    t "I… guess…"

    show felix compassion2 at right
    voice audio.felix_v_request2
    f "I-I think it would be a good idea…! Y-You guys are my friends, after all! "

    show keitaro worry1 at left
    voice audio.keitaro_v_well2
    k "I-I’m not sure we can impress him like you want though…"

    show felix talking2 at right
    voice audio.felix_v_conjunction2c
    f "Well… I think we still have a better chance than me doing it by myself…"
    f "I’d rather not risk myself freezing up or accidentally saying something bad about the camp."

    show keitaro confused1 at left
    voice audio.keitaro_v_unsure1
    k "I guess we can try… What do you think, Taiga…?"

    show taiga2 worry3 at center
    voice audio.taiga2_v_unsure1a
    t "S-Should we really get in the middle of something as big as a sponsor?"

    play sound carpark
    show felix surprised5 at right
    voice audio.felix_v_surprised4b3
    f "A-Ah! That’s probably him! I’m counting on you guys! You guys are lifesavers!"

    hide felix_camp
    hide felix surprised5
    with dissolve

    hide taiga2_camp
    hide taiga2 worry3
    show taiga3_camp at center
    show taiga panic4 at center
    voice audio.taiga2_v_wait1c
    t "W-Wait! I—"

    voice audio.taiga2_v_keitaro5b
    t "Are we seriously doing this, Keitaro?!"

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh6
    k "Haha, I guess we don’t have a choice… I mean… we don’t have anything to do today anyway…"

    hide taiga3_camp
    hide taiga panic4
    show taiga2_camp at center
    show taiga2 sigh2 at center
    voice audio.taiga_v_sigh1
    t "*sigh* I’m not really good at stuff like this…"

    show keitaro awkward1 at left
    voice audio.keitaro_v_compassion9
    k "I-I’m sure it’ll be fine… We just have to stay calm and relax…"

    show taiga2 annoyed4 at center
    voice audio.taiga2_v_keitaro5c
    t "The way you’re stuttering isn’t making things any better, Keitaro…"

    show keitaro_camp_camera at p4_1
    show keitaro normal1 at p4_1
    show taiga2_camp at p4_2
    show taiga2 awkward1 at p4_2
    with move

    show felix_camp at p4_3
    show felix talking4 at p4_3
    show william_casual at p4_4
    show william normal1 at p4_4
    with dissolve

    voice audio.felix_v_dad1c
    f "W-Well, here we are, Dad! Camp Buddy! W-Welcome! "

    show william talking1 at p4_4
    voice audio.william_v_happy1c
    w "Uh-huh… It’s a little quiet in here… I expected summer camps to be livelier."

    show felix excited1 at p4_3
    voice audio.felix_v_agree1d
    f "F-Fun?! Of course! It's fun! What are you talking about!? It’s totally fun here! H-Hahaha… "

    show taiga2 sigh2 at p4_2
    voice audio.taiga_v_sigh1
    t "*sigh*"

    show felix laugh2 at p4_3
    voice audio.felix_v_laugh1b
    f "Dad! I’d like you to meet Keitaro and Taiga! They’re some of my friends that I told you about!"

    hide taiga2_camp
    hide taiga2 sigh2
    show taiga3_camp at p4_2
    show taiga talking3 at p4_2
    voice audio.taiga2_v_greeting1b
    t "H-Hey there…!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_greeting2
    k "It’s nice to meet you, Mr. Clermont! Welcome to Camp Buddy!"

    show william talking3 at p4_4
    voice audio.william_v_keitaro2
    w "Ah, you must be Keitaro! I’ve heard some stories about you."
    w "And Taiga? It’s nice to meet you as well!"

    show felix talking2 at p4_3
    voice audio.felix_v_dad1e
    f "D-Dad, is it okay if I let my friends come with us on the tour? "

    show william talking3 at p4_4
    voice audio.william_v_agree1c
    w "Of course! Any friends of my son are always welcome! "

    show felix talking4 at p4_3
    voice audio.felix_v_conjunction3a2
    f "T-They know their way around here, s-so they’ll be better tour guides than me for sure…!"

    show william talking3 at p4_4
    voice audio.william_v_happy1a
    w "Huh… I’ve never seen my son introduce people with such confidence."
    w "Both of you, please accept my personal gratitude for being friends with him."

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_response2
    k "A-Ah, it’s our pleasure, Mr. Clermont!"

    show william talking2 at p4_4
    voice audio.william_v_amazed1a
    w "Shall we start then? "

    show felix talking2 at p4_3
    voice audio.felix_v_agree4c
    f "Of course! "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}We began giving Felix’s dad a tour around the campgrounds… He was pretty quiet most of the time, almost as if he was rating the camp…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_messhall_day_crowd with fade
    play music warm_touch loop
    play bgsound messhall loop

    show taiga3_camp at p4_1
    show taiga normal1 at p4_1
    show keitaro_camp_camera at p4_2
    show keitaro talking2 at p4_2
    show william_casual at p4_3
    show william normal1 at p4_3
    show felix_camp at p4_4
    show felix normal1 at p4_4
    voice audio.keitaro_v_agree5e
    k "…And here’s the mess hall! This is where we have our meals…!"

    show taiga talking6 at p4_1
    voice audio.taiga2_v_laugh2a
    t "Hehe, did you think he couldn’t figure that out himself?"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at p4_2
    show keitaro2 pain1 at p4_2
    voice audio.keitaro_v_taiga8a
    k "S-Sshh, Taiga…!"

    show william talking3 at p4_3
    voice audio.william_v_surprised2b
    w "It seems we’ve arrived at the perfect time. Looks like everyone is having their lunch."

    show felix confident1 at p4_4
    voice audio.felix_v_conjunction3a2
    f "O-Our chef here actually serves the same, if not better, quality of food than any of the restaurants we’ve been to, Dad…!"

    show taiga talking3 at p4_1
    voice audio.taiga2_v_agree3b
    t "Oh yeah, ask anyone here and they’d agree with that."

    show william talking4 at p4_3
    voice audio.william_v_impressed1a
    w "If Felix says so, that’s actually very impressive. My son here has a palate for fine dining after all!"

    show taiga3_camp at p7_4d
    show taiga panic1 at p7_4d
    show keitaro2_camp_camera at p7_5d
    show keitaro2 worry1 at p7_5d
    show william_casual at p7_6d
    show william normal1 at p7_6d
    show felix_camp at p7_7d
    show felix normal1 at p7_7d
    with move

    show aiden_apron at p7_1d
    show aiden talking1 at p7_1d
    with dissolve

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    show keitaro_camp_camera at p7_5d
    show keitaro panic1 at p7_5d
    voice audio.aiden_v_greeting2
    a "Oh hey! I didn’t know we had a visito-"

    show taiga3_camp at p7_2d
    show taiga panic2 at p7_2d
    with move

    hide taiga3_camp
    hide taiga panic2
    show taiga_camp at p7_2d
    show taiga panic2 at p7_2d
    voice audio.taiga_v_aiden6
    t "Gah! Not now, Aiden! "

    show aiden confused2 at p7_1d
    voice audio.aiden_v_confused1a
    a "E-Eh? What’s going on?"

    show taiga talking2 at p7_2d
    voice audio.taiga2_v_conjunction3c
    t "That guy’s a potential investor, if he sees your butt, it’s over!"

    show aiden laugh1 at p7_1d
    voice audio.aiden_v_amazed3c
    a "Whoa! How did you guys hook one into coming here?!"

    hide taiga_camp
    hide taiga talking2
    show taiga3_camp at p7_2d
    show taiga talking1 at p7_2d
    voice audio.taiga_v_rush1c
    t "W-We’ll explain later! Just go away before he thinks you’re a streaker!"

    show aiden playful2 at p7_1d
    voice audio.aiden_v_scheming2
    a "Hehe, who knows, if he sees my junk, maybe he’ll toss more money our way~"

    hide taiga3_camp
    hide taiga talking1
    show taiga_camp at p7_2d
    show taiga annoyed4 at p7_2d
    voice audio.taiga_v_aiden4
    t "J-Just get out of here!"

    show aiden talking2 at p7_1d
    voice audio.aiden_v_agree3o
    a "Fine, fine…"

    hide aiden_apron
    hide aiden talking2
    with dissolve

    show taiga_camp at p4_1
    show taiga sigh1 at p4_1
    show keitaro_camp_camera at p4_2
    show keitaro awkward1 at p4_2
    show william_casual at p4_3
    show william confused2 at p4_3
    show felix_camp at p4_4
    show felix normal1 at p4_4
    with move

    hide taiga_camp
    hide taiga sigh1
    show taiga3_camp at p4_1
    show taiga sigh1 at p4_1
    voice audio.william_v_thinking2b
    w "What was that?"

    show taiga awkward3 at p4_1
    voice audio.taiga2_v_compassion2b
    t "N-Nothing…! I was just checking the lunch counter to see if the sausages and eggs are still warm! "

    show taiga compassion3 at p4_1
    t "G-Gotta make sure everything’s at its top game around here…! H-Hahaha…!"

    show william talking3 at p4_3
    voice audio.william_v_agree1a
    w "Ah, of course!"

    hide keitaro_camp_camera
    hide keitaro awkward1
    show keitaro2_camp_camera at p4_2
    show keitaro2 relief1 at p4_2
    voice audio.keitaro_v_relief4
    k "Phew…"

    show william thinking1 at p4_3
    voice audio.william_v_thinking2b
    w "Anyway, I expected that it’d be more crowded here during these hours."

    hide keitaro2_camp_camera
    hide keitaro2 relief1
    show keitaro_camp_camera at p4_2
    show keitaro talking2 at p4_2
    voice audio.keitaro_v_thinking2
    k "Umm… There’s actually not many campers this year… B-But a lot have already applied for the next term!"

    show william talking1 at p4_3
    voice audio.william_v_thinking1b
    w "Oh? How so?"

    show felix talking2 at p4_4
    voice audio.felix_v_dad1e
    f "I-It’s like I told you, Dad. We just had a fundraising activity where all the campers and scoutmasters worked together to help raise funds and advertise the camp."

    show william talking3 at p4_3
    voice audio.william_v_isee1b
    w "How did it go then?"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_conjunction2b
    k "It actually went really well…! We baked some cookies for sale, went door-to-door and posted ads around town! "
    k "…We even made a small video commercial and posted it online!"

    show william talking3 at p4_3
    voice audio.william_v_happy1a
    w "That’s interesting. Who was responsible for organizing this event?"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_well1
    k "Well… the scoutmasters thought it would be both a fun and productive activity. We were welcome to help in any way we could."
    k "Everyone, including Taiga and I, was really busy!"

    show william talking3 at p4_3
    voice audio.william_v_isee1b
    w "I see. What kind of activity did you two participate in?"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_oh3
    k "Oh, since the advertising team was successful in getting the word out, we actually had a lot of pre-registration mail."
    k "Since we were expecting more campers, we thought it would be nice to expand the lodgings. "

    show keitaro laugh1 at p4_2
    voice audio.keitaro_v_laugh4
    k "We decided to help repair some old run-down cabins. And we managed to restore three of them! "

    show william confused2 at p4_3
    voice audio.william_v_thinking2a
    w "Really? You two successfully rebuilt three entire cabins?!"

    show taiga talking5 at p4_1
    voice audio.taiga2_v_conjunction1a
    t "Well… we weren’t alone, there were three of us, and a scoutmaster to supervise. "

    show william talking1 at p4_3
    voice audio.william_v_thinking2b
    w "And all of this without any budget? "

    show taiga thinking1 at p4_1
    voice audio.taiga2_v_thinking1b
    t "We pretty much improvised. Our scoutmaster bought some lumber, but other than that, we cut and worked everything ourselves. "
    t "We had tools, adhesives and paints already in stock, so we ended up using those too."

    show william talking4 at p4_3
    voice audio.william_v_amazed1b
    w "Incredible…!"
    w "I cannot fathom how four people could successfully renovate three buildings with no professional help."

    show taiga talking3 at p4_1
    voice audio.taiga2_v_conjunction3c
    t "Well, our scoutmasters are all pretty good carpenters. They even had blueprints made to make the work easier."

    show william talking3 at p4_3
    voice audio.william_v_happy1a
    w "That’s very interesting! Would you mind giving me a tour of one of these cabins?"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree5a
    k "Oh, of course! Just follow us, Mr. Clermont!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_cabin_fixed_day_beds with fade
    play music greatest_memories_casual loop
    play bgsound birds loop

    show felix_camp at p4_1
    show felix normal1 at p4_1
    show william_casual at p4_2
    show william normal1 at p4_2
    show taiga3_camp at p4_3
    show taiga normal1 at p4_3
    show keitaro_camp_camera at p4_4
    show keitaro talking1 at p4_4
    voice audio.keitaro_v_william1
    k "Here it is, Mr. Clermont! If you wanna see what it looked like before, I actually took a picture!"

    show william talking4 at p4_2
    voice audio.william_v_impressed1b
    w "I couldn’t believe it at first, but seeing it now is truly impressive! You really outdid yourselves with this! "
    w "And judging from this picture you showed me, Keitaro, it must’ve taken at least two weeks to finish just one cabin…"

    show taiga talking3 at p4_3
    voice audio.taiga2_v_conjunction1a
    t "Actually, it just took us eight days to finish all three… "

    show william laugh2 at p4_2
    voice audio.william_v_laugh2
    w "You two just keep on impressing me, huh?!"

    show felix_camp at p8_1a
    show felix normal1 at p8_1a
    show william_casual at p8_2a
    show william normal1 at p8_2a
    show taiga3_camp at p8_3a
    show taiga normal1 at p8_3a
    show keitaro_camp_camera at p8_4a
    show keitaro normal1 at p8_4a
    with move

    show natsumi_camp at p8_5a
    show natsumi talking4 at p8_5a
    show hunter_camp at p8_6a
    show hunter normal1 at p8_6a
    show hiro_camp at p8_7a
    show hiro normal1 at p8_7a
    show yoichi_camp at p8_8a
    show yoichi normal1 at p8_8a
    with dissolve

    voice audio.natsumi_v_surprised1
    n "O-Oh, a visitor!"

    show yoichi confident3 at p8_8a
    voice audio.yoichi_v_confident5c2
    yi "I told you I picked up a new scent!"

    show hiro talking2 at p8_7a
    voice audio.hiro_v_compliment1a
    hi "Guess Wolfboy’s nose is always on point."

    show hunter talking2 at p8_6a
    voice audio.hunter_v_apology7b2
    hu "We’re sorry, a-are we interrupting something?"

    show william confused2 at p8_2a
    voice audio.william_v_thinking2a
    w "And who are these fine lads?"

    show felix talking2 at p8_1a
    voice audio.felix_v_oh3
    f "O-Oh, they’re my friends too, Dad! This is Natsumi, Hunter, Hiro and Yoichi!"

    show william talking3 at p8_2a
    voice audio.william_v_happy2a
    w "I’m surprised to see you’ve made a lot of acquaintances here, Felix!"

    show felix talking1 at p8_1a
    voice audio.felix_v_apology3
    f "I’m sorry guys, this is my dad! We’re showing him around camp…!"

    show natsumi talking1 at p8_5a
    voice audio.natsumi_v_isee2
    n "Oh, I see! I wasn’t aware that we would be having guests… Please excuse us—"

    show william talking3 at p8_2a
    voice audio.william_v_wait1a
    w "No, no! Please stay. Don’t let my presence bother you."

    show taiga confused3 at p8_3a
    voice audio.taiga2_v_confused1b
    t "Why are you all here anyway?"

    show natsumi talking2 at p8_5a
    voice audio.natsumi_v_unsure2
    n "Well… Since the scoutmasters are busy planning for next year, we decided to be productive and furnish the new cabins more!"
    n "I brought some extra sheets, pillows, and towels so that the cabins you guys fixed will be ready for new campers."

    show hunter talking1 at p8_6a
    voice audio.hunter_v_surprised2
    hu "I also brought some posters and picture frames to hang as decorations."

    show william talking4 at p8_2a
    voice audio.william_v_amazed1b
    w "Those are lovely paintings, lad!"

    show natsumi talking1 at p8_5a
    voice audio.natsumi_v_conjunction2
    n "They’re actually original works of his, sir!"

    show hunter angry1 at p8_6a
    voice audio.hunter_v_natsumi5
    hu "N-Natsumi! That’s embarrassing…!"

    show william talking3 at p8_2a
    voice audio.william_v_impressed1a
    w "No need to be shy. These artworks are beautiful, you should be proud of them!"

    show hunter talking4 at p8_6a
    voice audio.hunter_v_gratitude2
    hu "T-Thank you..."

    show william thinking1 at p8_2a
    voice audio.william_v_thinking2b
    w "It looks like there’s quite a lot of stuff you boys have brought in here too."

    show yoichi playful1 at p8_8a
    voice audio.yoichi_v_hah2
    yi "These dorks can’t hold shit with their noodle arms. Good thing I’m here to carry stuff around."

    show natsumi angry1 at p8_5a
    voice audio.natsumi_v_yoichi2
    n "Yoichi! Language! We have a guest here!"

    show william laugh1 at p8_2a
    voice audio.william_v_laugh2
    w "Haha, It’s quite alright."
    w "It looks like your scoutmasters have made sure that everyone is productive at all times."

    show natsumi talking1 at p8_5a
    voice audio.natsumi_v_agree3a
    n "Normally, yes! But today’s actually a free day, and we just volunteered!"

    hide yoichi_camp
    hide yoichi playful1
    show yoichi2_camp at p8_8a
    show yoichi2 talking3 at p8_8a
    voice audio.yoichi_v_disagree2
    yi "Not me. I just got dragged here."

    show hiro angry3 at p8_7a
    voice audio.hiro_v_annoyed2
    hi "Ugh… Don’t listen to him, mister. He’s just cranky when it comes to chores. "

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p8_8a
    show yoichi angry1 at p8_8a
    voice audio.yoichi_v_hey2
    yi "Hey! You’re just as lazy too! Go back to the kitchen and make me that sandwich!"

    show natsumi angry2 at p8_5a
    voice audio.natsumi_v_angry2b
    n "Stop it, you two! "
    n "And Yoichi, you should be grateful that Hiro’s still here helping even after working in the kitchen all morning."

    show hiro playful1 at p8_7a
    voice audio.hiro_v_scheming1
    hi "Bleeeeh~ "

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p8_8a
    show yoichi2 pout1 at p8_8a
    voice audio.yoichi_v_apology3
    yi "Hmph."

    show william talking2 at p8_2a
    voice audio.william_v_wait1b
    w "W-Wait… So you’re the one who cooks the meals that my son was praising so highly!"

    show hiro talking3 at p8_7a
    voice audio.hiro_v_conjunction2c
    hi "O-Oh, kinda…! I just help out – Bro-Aiden’s the real chef!"

    show william thinking1 at p8_2a
    voice audio.william_v_thinking2b
    w "I'm assuming you volunteer to work there too?"

    show hiro talking2 at p8_7a
    voice audio.hiro_v_agree2b
    hi "Yup! Cooking is one of my passions, so I’m really glad they let me help around here~"

    show william excited1 at p8_2a
    voice audio.william_v_impressed1b
    w "Hahaha! That is very impressive!"

    show felix talking4 at p8_1a
    voice audio.felix_v_amazed2a
    f "This is a huge compliment, Hiro…! M-My dad's tried plenty of upscale restaurants!"

    show hiro amazed2 at p8_7a
    voice audio.hiro_v_amazed1
    hi "Oh wow… I’m honored! I hope you get to try my cooking for yourself! "

    show william talking3 at p8_2a
    voice audio.william_v_agree1a
    w "I definitely am looking forward to that!"
    w "What industrious, gifted, and helpful scouts you are! "

    show william talking4 at p8_2a
    voice audio.william_v_happy2a
    w "I’m glad to see that this camp allows its scouts to explore their own talents and specialties!"

    show natsumi talking1 at p8_5a
    voice audio.natsumi_v_gratitude2
    n "Your compliments and kindness are greatly appreciated, Mr. Clermont."

    show william talking3 at p8_2a
    voice audio.william_v_goodbye1b
    w "It’s my pleasure. Although I have bothered you lads enough and it looks like you have a lot to finish around here! "
    w "We’ll be on our way! "

    show natsumi grin1 at p8_5a
    voice audio.natsumi_v_agree4a
    n "Of course! It was nice to meet you, Mr. Clermont."

    show hiro talking2 at p8_7a
    voice audio.hiro_v_goodbye1
    hi "See you later, Felix’s dad!"

    show keitaro talking1 at p8_4a
    voice audio.keitaro_v_goodbye2
    k "We’ll keep showing him around, so we’ll see you guys later too! "

    show hunter talking4 at p8_6a
    voice audio.hunter_v_agree2b
    hu "Sure thing, Keitaro!"

    hide keitaro_camp_camera
    hide keitaro talking1
    hide taiga3_camp
    hide taiga confused3
    hide william_casual
    hide william talking3
    hide felix_camp
    hide felix talking4
    with dissolve

    show natsumi_camp at p4_1
    show natsumi normal1 at p4_1
    show hunter_camp at p4_2
    show hunter amazed2 at p4_2
    show hiro_camp at p4_3
    show hiro normal1 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 normal1 at p4_4
    with move

    voice audio.hunter_v_amazed2
    hu "It’s so cool that Mr. Clermont is visiting the camp… I’ve always wanted to meet him. "

    hide yoichi2_camp
    hide yoichi2 normal1
    show yoichi_camp at p4_4
    show yoichi confused1 at p4_4
    voice audio.yoichi_v_question1c1
    yi "What, you know that old geezer?"

    show hunter talking4 at p4_2
    voice audio.hunter_v_agree4b2
    hu "Yeah, it’s Mr. William Clermont. He’s one of the best-selling authors around the world. He’s a billionaire."

    show yoichi surprised1 at p4_4
    voice audio.yoichi_v_confused1
    yi "H-How could you say that with a straight face?! "

    show natsumi talking4 at p4_1
    voice audio.natsumi_v_question3c
    n "W-What? I never knew…"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p4_3
    show hiro2 confused1 at p4_3
    voice audio.hiro_v_confused1
    hi "How did you know about that, Hunter? Did Felix tell you before?"

    hide hunter_camp
    hide hunter talking4
    show hunter2_camp at p4_2
    show hunter2 talking2 at p4_2
    voice audio.hunter_v_boastful2
    hu "No. I’ve known about it since I heard Felix’s last name. I’ve read some of his father’s books."

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at p4_1
    show natsumi2 thinking1 at p4_1
    voice audio.natsumi_v_thinking3a
    n "Now, Felix’s attitude all makes sense…."

    show yoichi playful3 at p4_4
    voice audio.yoichi_v_agree8c2
    yi "Maybe we can score some dough if we hold Snowball for ransom!"

    show natsumi2_camp at p4_4
    show natsumi2 angry1 at p4_4
    with move

    play sound headbonk
    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p4_4
    show yoichi2 pain1 at p4_4
    with vpunch

    show natsumi2_camp at p4_1
    show natsumi2 angry1 at p4_1
    with move

    hide natsumi2_camp
    hide natsumi2 angry1
    show natsumi_camp at p4_1
    show natsumi angry2 at p4_1
    n "*bonks Yoichi’s head*"

    voice audio.yoichi_v_pain3
    yi "Ow!!!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_3
    show hiro playful2 at p4_3
    voice audio.hiro_v_scheming2
    hi "Hehehe… Serves you right, Wolfboy."

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p4_2
    show hunter talking2 at p4_2
    voice audio.hunter_v_conjunction1b2
    hu "A-Anyway, I hope he enjoys the tour…"

    show hiro talking2 at p4_3
    voice audio.hiro_v_relief2
    hi "Hehe, since Keitaro’s the one giving it, I’m sure it’ll be fine."

    show natsumi talking4 at p4_1
    voice audio.natsumi_v_rush3
    n "Exactly! Now come on, we need to get started working!"

    hide yoichi2_camp
    hide yoichi2 pain1
    show yoichi_camp at p4_4
    show yoichi talking1 at p4_4
    voice audio.yoichi_v_goodbye2
    yi "If you need me, I’ll be sleeping in one of the beds."

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p4_3
    show hiro2 angry3 at p4_3
    voice audio.hiro_v_ugh2
    hi "Ugh… "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_obstacle_day with fade
    play music camping_time loop
    play bgsound birds loop

    show taiga3_camp at p4_1
    show taiga normal1 at p4_1
    show keitaro_camp_camera at p4_2
    show keitaro talking1 at p4_2
    show felix_camp at p4_3
    show felix normal1 at p4_3
    show william_casual at p4_4
    show william normal1 at p4_4
    voice audio.keitaro_v_william1
    k "I think this is the last place you haven’t seen, Mr. Clermont!"

    show william talking4 at p4_4
    voice audio.william_v_surprised2b
    w "Ah, so this is where the sportsfest that Felix was talking about was held?"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_agree3
    k "Yes, we also have most of our physical activities here too! "

    show william talking3 at p4_4
    voice audio.william_v_impressed1a
    w "No wonder all of you look so healthy and fit!"

    show taiga3_camp at p9_1
    show taiga normal1 at p9_1
    show keitaro_camp_camera at p9_2
    show keitaro normal1 at p9_2
    show felix_camp at p9_3
    show felix normal1 at p9_3
    show william_casual at p9_4
    show william normal1 at p9_4
    with move

    show yoshinori_camp at p9_6
    show yoshinori confused2 at p9_6
    show seto_camp at p9_7
    show seto_headphone1 at p9_7
    show seto normal1 at p9_7
    show eduard_camp at p9_8
    show eduard normal1 at p9_8
    show lee_camp at p9_9
    show lee normal1 at p9_9
    with dissolve

    voice audio.yoshinori_v_thinking1
    yo "So, do you really think it would be a good idea if we put more streamers here, Eduard?"

    show eduard playful1 at p9_8
    voice audio.eduard_v_sarcastic1
    e "Duh! This place is where physical stuff happens! Colorfulness gives more energy, you know! Plus, streamers make people pumped up~!"

    voice audio.yoshinori_v_agree6d
    yo "I guess that makes sense…"

    show lee thinking1 at p9_9
    voice audio.lee_v_thinking3a1
    l "Perhaps now we can consider my suggestion about including more educational and brain-centric activities?"

    show yoshinori talking2 at p9_6
    voice audio.yoshinori_v_worry2b
    yo "As long as it’s enjoyable for everyone, then we’ll definitely consider it!"

    show seto thinking4 at p9_7
    voice audio.seto_v_thinking2a
    s "Umm… Guys? I think someone’s over there…"

    show yoshinori surprised3 at p9_6
    voice audio.yoshinori_v_surprised4a
    yo "Oh..!"

    show taiga3_camp at p8_1a
    show taiga normal1 at p8_1a
    show keitaro_camp_camera at p8_2a
    show keitaro normal1 at p8_2a
    show felix_camp at p8_3a
    show felix normal1 at p8_3a
    show william_casual at p8_4a
    show william normal1 at p8_4a
    show yoshinori_camp at p8_5a
    show yoshinori talking1 at p8_5a
    show seto_camp at p8_6a
    show seto_headphone1 at p8_6a
    show seto normal1 at p8_6a
    show eduard_camp at p8_7a
    show eduard normal1 at p8_7a
    show lee_camp at p8_8a
    show lee normal1 at p8_8a
    with move

    voice audio.yoshinori_v_goro2
    yo "Good morning, sir! I didn’t realize we were having a guest today…!"

    show william talking3 at p8_4a
    voice audio.william_v_surprised2a
    w "Oh, I apologize for showing up without proper notice. I am Mr. William Clermont, Felix’s father."

    show yoshinori laugh1 at p8_5a
    voice audio.yoshinori_v_myduty2
    yo "It’s a pleasure to meet you, Mr. Clermont. I am one of the head scoutmasters, Yoshinori Nagira."

    show william talking4 at p8_4a
    voice audio.william_v_goodbye1a
    w "The pleasure is mine! My son invited me to tour around your campgrounds. I hope we didn’t cause any trouble."

    show yoshinori talking1 at p8_5a
    voice audio.yoshinori_v_agree2b
    yo "Oh, not at all! Anyone is welcome to visit Camp Buddy and have a look around!"
    yo "Though I wish I could’ve prepared a proper welcome! "

    show william laugh1 at p8_4a
    voice audio.william_v_laugh2
    w "Haha, don’t worry, I’ve been well taken care of by Keitaro, Taiga, and my son here! I’ve been enjoying myself so far!"

    show yoshinori laugh1 at p8_5a
    voice audio.yoshinori_v_gratitude3a
    yo "Ah, thank you so much for handling it, boys! "

    show william excited1 at p8_4a
    voice audio.william_v_amazed1b
    w "You have guided and trained them very well! Your leadership truly shows in their discipline!"

    show yoshinori grin1 at p8_5a
    voice audio.yoshinori_v_gratitude1
    yo "Thank you for the compliments, sir! But I can’t take all the credit – these boys have worked hard to be excellent scouts on their own!"

    show yoshinori talking1 at p8_5a
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, is there anything you’d like to know more about the camp? I’m happy to give you any information you might need!"

    show william thinking1 at p8_4a
    voice audio.william_v_thinking2b
    w "In fact, there is, Mr. Nagira! May I know what kind of activity you are currently engaged in with your scouts?"

    show yoshinori talking3 at p8_5a
    voice audio.yoshinori_v_conjunction8e
    yo "Oh, well… since the camp term is about to end, we’re coming up with new and better activities for next year’s curriculum. "
    yo "I’ll admit that I’m not very up to date on what the new generation finds 'fun,' so I thought I’d get some ideas from them directly!"

    show william talking3 at p8_4a
    voice audio.william_v_happy2a
    w "That’s really ingenious and inclusive of you, Mr. Nagira!"

    show yoshinori talking1 at p8_5a
    voice audio.yoshinori_v_gratitude3a
    yo "Thank you! We’re in the middle of brainstorming which activities should be rendered obsolete while also proposing more modern ones!"


    show taiga3_camp at p9_1
    show taiga normal1 at p9_1
    show keitaro_camp_camera at p9_2
    show keitaro normal1 at p9_2
    show felix_camp at p9_3
    show felix normal1 at p9_3
    show seto_camp at p9_4
    show seto_headphone1 at p9_4
    show seto talking3 at p9_4
    show eduard_camp at p9_5
    show eduard normal1 at p9_5
    show lee_camp at p9_6
    show lee normal1 at p9_6
    show william_casual at p9_8
    show william talking3 at p9_8
    show yoshinori_camp at p9_9
    show yoshinori talking1 at p9_9
    with move

    voice audio.seto_v_felix2
    s "Didn’t know your dad was gonna come, Felix. It’s awesome to finally see him."

    show felix talking2 at p9_3
    voice audio.felix_v_conjunction3a3
    f "I've been telling you that he might come soon… But you were too busy playing your game to listen, as usual."

    show eduard talking1 at p9_5
    voice audio.eduard_v_celebrate7b
    e "I guess bougie-ness runs in the family… I can’t believe he’s wearing a limited-edition Kucci designer suit! "

    show lee talking2 at p9_6
    voice audio.lee_v_conjunction2b
    l "On top of that, the way he articulates himself makes him appear as a seasoned intellectual…"

    show felix talking1 at p9_3
    voice audio.felix_v_seto3
    f "I was actually gonna ask for your help too, Seto… but you seemed busy a while ago."

    show seto talking5 at p9_4
    voice audio.seto_v_agree3b
    s "Yeah, I really wanted Scoutmaster Yoshi to add some techie activities for next year, since this place is so behind."
    s "I know this place is a summer camp, but they can’t seriously expect to avoid using stuff like phones and the internet forever."


    show taiga3_camp at p8_1a
    show taiga normal1 at p8_1a
    show keitaro_camp_camera at p8_2a
    show keitaro normal1 at p8_2a
    show felix_camp at p8_3a
    show felix normal1 at p8_3a
    show seto_camp at p8_4a
    show seto_headphone1 at p8_4a
    show seto normal1 at p8_4a
    show eduard_camp at p8_5a
    show eduard normal1 at p8_5a
    show lee_camp at p8_6a
    show lee normal1 at p8_6a
    show william_casual at p8_7a
    show william confused1 at p8_7a
    show yoshinori_camp at p8_8a
    show yoshinori normal1 at p8_8a
    with move

    voice audio.william_v_felix2
    w "Are these your friends too, Felix?"

    show felix talking3 at p8_3a
    voice audio.felix_v_agree1c
    f "A-Ah, yes, Dad! Seto is my closest friend here at camp! "

    show william talking2 at p8_7a
    voice audio.william_v_surprised2b
    w "Oh!! I’ve heard so many wonderful things about you, Seto!"
    w "Felix here couldn’t stop talking about you every time we chatted on the phone."

    show william talking4 at p8_7a
    voice audio.william_v_amazed1b
    w "You’re a really fine lad, and thank you for taking exceptional care of my son!"

    show seto talking3 at p8_4a
    voice audio.seto_v_response2a
    s "A-Ah, yeah… No prob…"

    show felix talking1 at p8_3a
    voice audio.felix_v_conjunction1b
    f "Eduard and Lee here are also my friends! I just recently started hanging out with them!"

    show william talking3 at p8_7a
    voice audio.william_v_happy2a
    w "I am truly relieved that Felix has made so many friends here at camp!"
    w "I have been nothing but impressed by everything that was shown to me. "

    show yoshinori talking1 at p8_8a
    voice audio.yoshinori_v_conjunction6a
    yo "If you’d like, Mr. Clermont, I can finish the tour with you and introduce you to the camp president!"

    show william talking3 at p8_7a
    voice audio.william_v_surprised2c
    w "No need! I wouldn’t want to interrupt your current activities."

    voice audio.william_v_goodbye1b
    w "I have also seen everything that I needed, so I think it would be best to be on my way as well."

    show yoshinori smile1 at p8_8a
    voice audio.yoshinori_v_agree2b
    yo "Ah, of course! We were glad to have you here!"

    show william laugh1 at p8_7a
    voice audio.william_v_keitaro1
    w "Keitaro, Taiga, thank you very much for the lovely tour. You two have been very hospitable and honest about everything in the camp. "

    show keitaro talking1 at p8_2a
    voice audio.keitaro_v_response3
    k "You’re welcome, Mr. Clermont!"

    show william talking1 at p8_7a
    voice audio.william_v_felix2
    w "Felix, would you mind sending me off? I would like to have a father-son talk with you as well!"

    show felix talking3 at p8_3a
    voice audio.felix_v_agree3a
    f "S-Sure, Dad…! "
    f "See you later, guys!"

    hide felix_camp
    hide felix talking3
    hide william_casual
    hide william talking1
    with dissolve

    show taiga3_camp at p6_1
    show taiga normal1 at p6_1
    show keitaro_camp_camera at p6_2
    show keitaro normal1 at p6_2
    show seto_camp at p6_3
    show seto_headphone1 at p6_3
    show seto normal1 at p6_3
    show eduard_camp at p6_4
    show eduard normal1 at p6_4
    show lee_camp at p6_5
    show lee normal1 at p6_5
    show yoshinori_camp at p6_6
    show yoshinori talking1 at p6_6
    with move

    voice audio.yoshinori_v_conjunction8a
    yo "Well, Mr. Clermont was a very nice man, and it seems like he really enjoyed his tour here."
    yo "Thank you both for showing him around! I’m so glad I can count on you two."

    show keitaro smile2 at p6_2
    voice audio.keitaro_v_response2
    k "No problem, Scoutmaster Yoshi! "

    show taiga laugh1 at p6_1
    voice audio.taiga2_v_laugh2a
    t "Didn’t think it’d go that well, to be honest."

    show yoshinori laugh1 at p6_6
    voice audio.yoshinori_v_laugh1
    yo "Hahaha! You two make the perfect team!"
    yo "And I have to mention… I’m really glad you’ve settled whatever differences you had…"

    show taiga surprised1 at p6_1
    voice audio.taiga_v_surprised4c
    t "G-Gah! Can we not talk about that?!"

    show eduard talking4 at p6_4
    voice audio.eduard_v_rush5c
    e "Hey! We wanna know what happened too! Spill the tea!"

    show lee talking3 at p6_5
    voice audio.lee_v_agree2b
    l "My curiosity has peaked as well. Please impart to us how the events have turned around for the better between you two!"

    show seto confused2 at p6_3
    voice audio.seto_v_confused1c
    s "Wait, what’s going on?"

    hide taiga3_camp
    hide taiga surprised1
    show taiga_camp at p6_1
    show taiga annoyed4 at p6_1
    voice audio.taiga_v_donteventhink1
    t "Mind your own business, you dweebs!"

    hide keitaro_camp_camera
    hide keitaro smile2
    show keitaro2_camp_camera at p6_2
    show keitaro2 playful1 at p6_2
    voice audio.keitaro_v_laugh6
    k "Hehe, it's been a while since you called us dweebs, Taiga~"

    show taiga annoyed2 at p6_1
    voice audio.taiga_v_apology1a
    t "Whatever!!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I'm really glad Felix's dad enjoyed the tour we gave him! {/i}"
    k "{i}Maybe he'll consider giving us the sponsorship Felix mentioned... That would be huge for the camp!{/i}"
    $ renpy.pause (1.0, hard=True)
    k "{i}While we were there, we joined Scoutmaster Yoshi’s group and brainstormed some camp activities for the next term. {/i}"
    k "{i}We had a lot of amazing and exciting ideas, and we ended up being productive for the rest of the day.{/i}"
    k "{i}A little while later, everyone headed to the mess hall for a group dinner.{/i}"
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ time_transition_day_to_sunset()

    scene bg_messhall_sunset_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_mymremix loop
    play bgsound messhall loop

    show hunter_camp at p8_1a
    show hunter normal1 at p8_1a
    show natsumi_camp at p8_2a
    show natsumi normal1 at p8_2a
    show yoichi_camp at p8_3a
    show yoichi normal1 at p8_3a
    show hiro_camp at p8_4a
    show hiro amazed2 at p8_4a
    show keitaro_camp_camera at p8_5a
    show keitaro normal1 at p8_5a
    show taiga3_camp at p8_6a
    show taiga normal4 at p8_6a
    show eduard_camp at p8_7a
    show eduard normal1 at p8_7a
    show lee_camp at p8_8a
    show lee normal1 at p8_8a
    voice audio.hiro_v_amazed3
    hi "I still can’t believe that we’re gonna get sponsored by Felix’s dad!"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p8_2a
    show natsumi2 talking4 at p8_2a
    voice audio.natsumi_v_hiro5
    n "D-Don’t jinx it, Hiro… We don’t even know that yet…"

    show keitaro talking2 at p8_5a
    voice audio.keitaro_v_well1
    k "Well, he seemed really impressed a while ago!"

    show lee talking3 at p8_8a
    voice audio.lee_v_conjunction1b
    l "He did leave abruptly to have a clandestine meeting with Felix, however."

    show eduard annoyed1 at p8_7a
    voice audio.eduard_v_lee4
    e "Ugh, Lee! Can’t you just be positive about this?!"

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at p8_2a
    show natsumi thinking2 at p8_2a
    voice audio.natsumi_v_thinking2a
    n "Aside from that, what other interesting things have we missed? It’s been a few days since we’ve had each other’s company after all!"

    show hunter talking2 at p8_1a
    voice audio.hunter_v_agree4c3
    hu "Yeah, the last time we saw you guys, Kieran was here - I didn't even realize he left."

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p8_3a
    show yoichi2 playful1 at p8_3a
    voice audio.yoichi_v_happy1
    yi "Hehe… Eyebags probably got fed up with all the lame chores around here."

    show hiro talking3 at p8_4a
    voice audio.hiro_v_unimpressed1
    hi "But seriously, what’s up with that? I was wondering why Kieran left without saying anything."

    show taiga talking2 at p8_6a
    voice audio.taiga2_v_conjunction3b
    t "Let’s just say that he didn’t wanna make a fuss leaving here."
    t "Although he did have a great time volunteering and hanging out with everyone here at camp."

    show hunter relief2 at p8_1a
    voice audio.hunter_v_relief4a1
    hu "That’s a relief… "

    show hiro talking1 at p8_4a
    voice audio.hiro_v_surprised1a
    hi "Oh, speaking of leaving! "
    hi "It’s almost the end of the camp term, Keitaro. Aren’t you gonna come back to our cabin now?"

    show lee talking1 at p8_8a
    voice audio.lee_v_agree1c
    l "Indeed, that is something that I have been pondering about…"
    l "I was positive that Keitaro would take the first opportunity to leave our cabin, yet he has stayed with us the entire term."

    show eduard playful1 at p8_7a
    voice audio.eduard_v_question3
    e "Hello? The answer’s obvious, Lee! Clearly, Brunette here enjoyed bunking with us~!"

    show yoichi2 confident2 at p8_3a
    voice audio.yoichi_v_hehe4
    yi "Pfft. More like enjoyed being with Dynamite~"

    show taiga annoyed4 at p8_6a
    voice audio.taiga_v_confused3a
    t "W-What?! C-Come on, guys, aren’t you gonna ever let that stupid bet go?!"

    hide yoichi2_camp
    hide yoichi2 confident2
    show yoichi_camp at p8_3a
    show yoichi playful3 at p8_3a
    voice audio.yoichi_v_hah2
    yi "Oh here’s another bet. I BET you two have been up to something this whole time! "

    show keitaro surprised1 at p8_5a
    voice audio.keitaro_v_aah2
    k "Ack…!"

    hide taiga3_camp
    hide taiga annoyed4
    show taiga2_camp at p8_6a
    show taiga2 annoyed2 at p8_6a
    voice audio.taiga2_v_annoyed1a
    t "Ugh… Would you all stop teasing us already?"

    show yoichi talking1 at p8_3a
    voice audio.yoichi_v_disagree3
    yi "No way, this is fun!"

    show hiro confused1 at p8_4a
    voice audio.hiro_v_suspicious1
    hi "Come to think of it… you two never tell us anything that’s going on between you."

    show eduard annoyed1 at p8_7a
    voice audio.eduard_v_agree2a
    e "Ugh. Tell me about it! One day these two are fighting and the next they're like hashtag besties!"

    show keitaro_camp_camera at p9_6
    show keitaro confused3 at p9_6
    with move

    hide keitaro_camp_camera
    hide keitaro confused3
    show keitaro2_camp_camera at p9_6
    show keitaro2 confused3 at p9_6
    voice audio.keitaro_v_taiga6
    k "D-Do you think we should tell them…?"

    show natsumi confused1 at p8_2a
    show hunter confused1 at p8_1a
    show hiro confused2 at p8_4a
    show yoichi confused1 at p8_3a
    show eduard confused1 at p8_7a
    show lee confused1 at p8_8a
    hide taiga2_camp
    hide taiga2 annoyed2
    show taiga3_camp_blush1 at p8_6a
    show taiga talking1 at p8_6a
    voice audio.taiga2_v_denial3b
    t "W-What?! N-No way! I don’t want to!"

    show keitaro2 talking2 at p9_6
    voice audio.keitaro_v_well2
    k "W-Well… They’re our friends… Didn’t we say we should be more open from now on…?"

    show taiga annoyed4 at p8_6a
    voice audio.taiga_v_dummy1
    t "…To each other, you dummy! If you really want to, then you say it!"

    show keitaro2 shy4 at p9_6
    voice audio.keitaro_v_agree5c
    k "O-Okay… "

    show keitaro2_camp_camera at p8_5a
    show keitaro2 shy4 at p8_5a
    with move

    hide keitaro2_camp_camera
    hide keitaro2 shy4
    show keitaro_camp_camera at p8_5a
    show keitaro shy1 at p8_5a
    voice audio.keitaro_v_thinking2
    k "I hope you guys won’t be shocked with what I’m about to say… but…"
    k "Taiga and I… are dating now."

    show hunter normal1 at p8_1a
    show natsumi serious1 at p8_2a
    show yoichi normal1 at p8_3a
    show hiro serious1 at p8_4a
    show eduard sad3 at p8_7a
    show lee normal2 at p8_8a
    all "..."

    show hiro talking3 at p8_4a
    voice audio.hiro_v_agree3a
    hi "Oh, alright. That’s nice."
    all "*continues eating*"

    show keitaro surprised1 at p8_5a
    voice audio.keitaro_v_question6
    k "W-What…? You guys aren’t surprised…? "

    hide natsumi_camp
    hide natsumi serious1
    show natsumi2_camp at p8_2a
    show natsumi2 thinking2 at p8_2a
    voice audio.natsumi_v_conjunction2
    n "I think everyone in the camp already assumed that you guys were…"

    hide taiga3_camp_blush1
    hide taiga annoyed4
    show taiga_camp at p8_6a
    show taiga surprised1 at p8_6a
    voice audio.taiga_v_what13
    t "W-WHAT?! "
    t "Even you two?!"

    show eduard playful1 at p8_7a
    voice audio.eduard_v_question2
    e "H-Hey, why'd you think Lee and I always get out of the cabin so quickly?"

    show lee talking3 at p8_8a
    voice audio.lee_v_conjunction2b
    l "It's common knowledge that you should give a couple privacy, after all."

    hide taiga_camp
    hide taiga surprised1
    show taiga3_camp_blush1 at p8_6a
    show taiga angry3 at p8_6a
    voice audio.taiga_v_angry3c1
    t "Argh! Fuck…!!!"

    show lee talking2 at p8_8a
    voice audio.lee_v_taiga4
    l "P-Please don’t be mad, Taiga…! I-If you want, you can redo the reveal and we’ll make the appropriate flabbergasted reactions!"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p8_1a
    show hunter2 thinking1 at p8_1a
    voice audio.hunter_v_doubt2
    hu "I-I think that only makes it worse, Lee…"

    hide taiga3_camp_blush1
    hide taiga angry3
    show taiga2_camp_blush1 at p8_6a
    show taiga2 annoyed4 at p8_6a
    voice audio.taiga2_v_annoyed1c
    t "Ugh…"

    show yoichi annoyed1 at p8_3a
    voice audio.yoichi_v_rush4a
    yi "Come on, this is old news already, Dynamite. I'm more surprised that you thought we didn't know already."

    hide taiga2_camp_blush1
    hide taiga2 annoyed4
    show taiga3_camp_blush1 at p8_6a
    show taiga confused3 at p8_6a
    voice audio.taiga2_v_confused1b
    t "Why'd you all pretend not to know anything then?!"

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p8_2a
    show natsumi talking3 at p8_2a
    voice audio.natsumi_v_conjunction3a
    n "I guess we couldn’t say for sure until you guys confirmed it. "

    show hiro talking1 at p8_4a
    voice audio.hiro_v_conjunction2d
    hi "If it makes you feel any better, it took me a while to catch up on what was going on with you two."

    show yoichi annoyed1 at p8_3a
    voice audio.yoichi_v_unsure1
    yi "I mean, come on, you and Frogboy have been stuck together like glue for weeks now!"
    yi "Only a dumbass wouldn’t assume you guys are dating."

    show keitaro shy1 at p8_5a
    voice audio.keitaro_v_taiga7
    k "They do have a point, Taiga… We were pretty obvious…"

    show yoichi talking1 at p8_3a
    voice audio.yoichi_v_agree9a1
    yi "Damn right, you are! You two have had that funky scent ever since the beach!"

    show natsumi confused2 at p8_2a
    voice audio.natsumi_v_confused3a
    n "They started sharing perfumes?"

    show hunter2 sigh2 at p8_1a
    voice audio.hunter_v_sigh5a1
    hu "Y-You don’t want to know, Natsumi…"

    show yoichi laugh3 at p8_3a
    voice audio.yoichi_v_happy1
    yi "Pfft, even right now I can smell that stuff from-"

    hide taiga3_camp_blush1
    hide taiga confused3
    show taiga_camp_blush1 at p8_6a
    show taiga angry2 at p8_6a
    voice audio.taiga_v_disagree1
    t "ARGH! SHUT UP, ALL OF YOU!" with vpunch

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera_blush1 at p8_5a
    show keitaro2 shy1 at p8_5a
    voice audio.keitaro_v_mnn1a
    k "Hngh… This is so embarrassing…"

    hide hunter2_camp
    hide hunter2 sigh2
    show hunter_camp at p8_1a
    show hunter talking2 at p8_1a
    voice audio.hunter_v_conjunction4c2
    hu "W-Well either way, congratulations you two! Even though it's way overdue..."

    hide taiga_camp_blush1
    hide taiga angry2
    show taiga2_camp_blush1 at p8_6a
    show taiga2 sigh2 at p8_6a
    voice audio.taiga2_v_unwell1a
    t "Fuck… I suddenly feel sick…"

    show lee talking3 at p8_8a
    voice audio.lee_v_thinking1
    l "I believe that the figure of speech you are looking for is 'butterflies in your stomach.'"

    show eduard annoyed1 at p8_7a
    voice audio.eduard_v_annoyed1
    e "Eeew! Don’t you dare compare the magic of love with airborne worms!"
    e "Love is the most fabulous thing ever~! Keitaro is so lucky to have the most perfect boyfriend in the world!"

    show hiro angry3 at p8_4a
    voice audio.hiro_v_hey1
    hi "Hey, Taiga’s the one who hit the jackpot here! My best friend is the sweetest, nicest guy you’ll ever meet!"

    show keitaro2 talking2 at p8_5a
    voice audio.keitaro_v_hiro4
    k "H-Hiro…!"

    show yoichi angry3 at p8_3a
    voice audio.yoichi_v_lame1
    yi "Tch, lame! Everyone knows it's all about the D. And it's obvious who's got the best one around here!"

    show hiro angry2 at p8_4a
    voice audio.hiro_v_annoyed1
    hi "Ugh, gross! Nobody wants anything to do with that fat hairy snake between your legs!"

    show yoichi playful1 at p8_3a
    voice audio.yoichi_v_doubt4c
    yi "How would you know? You’ve been staring at my junk, haven’t you?"

    show hiro angry5 at p8_4a
    voice audio.hiro_v_panic3
    hi "W-What?! N-No, I-"

    show yoichi laugh4 at p8_3a
    voice audio.yoichi_v_happy5
    yi "WAHAHAHAHAHA!!! You should’ve seen your face! God damn, you're too easy to mess with, Torch-head!"

    show hiro angry2 at p8_4a
    voice audio.hiro_v_angry3
    hi "GRRR, you stupid dog! "

    show natsumi laugh1 at p8_2a
    voice audio.natsumi_v_laugh1
    n "Haha, being in a relationship does seem fun, you get to support each other’s hobbies and be there for each other."

    show eduard talking2 at p8_7a
    voice audio.eduard_v_disagree2
    e "Not for me! I think it’s too much work! I would prefer to pursue my dreams first before doing that!"

    show lee talking3 at p8_8a
    voice audio.lee_v_conjunction2b
    l "W-Well... does a relationship with a fictional character count? I have had a couple of those."

    show eduard annoyed1 at p8_7a
    voice audio.eduard_v_lee4
    e "No, being in love with your anime characters doesn’t count."

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p8_1a
    show hunter2 talking2 at p8_1a
    voice audio.hunter_v_conjunction4c1
    hu "I-I think it's common to get a crush on a fictional character... I've had a couple of those in manga and novels I've read..."

    show yoichi angry3 at p8_3a
    voice audio.yoichi_v_bored1a
    yi "Boringggggg! How would that be any fun? You can’t even touch them!"
    yi "You better not be shoving a book up your ass, if that’s what you mean, Twinkerbell!"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p8_1a
    show hunter angry1 at p8_1a
    voice audio.hunter_v_yoichi4
    hu "Y-Yoichi! That’s disturbing!!!"

    show hiro angry3 at p8_4a
    voice audio.hiro_v_ugh2
    hi "Ugh... Just ignore him. All Wolfboy thinks about is humping, just like the dog he is!"

    show natsumi thinking2 at p8_2a
    voice audio.natsumi_v_thinking3a
    n "Ah~ I am a little jealous! I wonder if I’ll ever find romance like this…"

    show natsumi_camp at left
    show natsumi grin1 at left
    with move

    voice audio.natsumi_v_laugh4b
    n "Maybe we should be together like them, Yoichi!"

    show yoichi panic1 at p8_3a
    voice audio.yoichi_v_question1c2
    yi "EW! What the hell?! Get away from me!"

    show natsumi playful1 at left
    voice audio.natsumi_v_yoichi3
    n "If you’re really into humping like Hiro said, I can do that, no problem~!"

    show yoichi angry1 at p8_3a
    voice audio.yoichi_v_hey2
    yi "Don’t touch me, you weirdo! You’re creeping the hell out of me!"

    hide hunter_camp
    hide hunter angry1
    show hunter2_camp at p8_1a
    show hunter2 talking3 at p8_1a
    voice audio.hunter_v_mnn1b1
    hu "Rejected."

    show hiro laugh3 at p8_4a
    voice audio.hiro_v_laugh1
    hi "Hahaha!!!"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}I’m so glad my friends are so supportive of me and Taiga.{/i}"
    k "{i}I'm going to miss all these crazy times here at camp!{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_sunset_to_night()
    $ time = timeline_timenight

    scene bg_office_night_lightson with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    show goro_camp at p4_2
    show goro talking2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    voice audio.goro_v_agree3b
    g "…Alright, that concludes our daily report. We’re making stable progress, so let’s keep it up! "

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_goro9b
    yo "Ah, sir… I almost forgot to tell you about something that happened today while you and Yuri were out buying supplies."

    show goro talking8 at p4_2
    voice audio.goro_v_surprised1
    g "Oh, I hope it wasn’t something bad."

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_conjunction8a
    yo "No, no. It’s just an unexpected visit from a camper’s family member who requested for a tour."

    show goro confused2 at p4_2
    voice audio.goro_v_thinking2a
    g "I assume you’ve taken care of it?"

    show yoshinori talking3 at p4_3
    voice audio.yoshinori_v_disagree2
    yo "Not exactly, I was busy with a task at the obstacle course when he arrived."
    yo "Luckily, Taiga and Keitaro were able to greet him and conduct the tour themselves."

    show goro talking3 at p4_2
    voice audio.goro_v_happy1a
    g "That’s good enough. We all know that those two are perfectly capable of that."

    show aiden talking1 at p4_4
    voice audio.aiden_v_agree5f
    a "Oh yeah, they came by the mess hall too! There was a huge, tall guy in a white suit! He looked pretty sharp!"

    show yuri confused2 at p4_1
    voice audio.yuri_v_yoshinori5
    yu "Whose parent was it, Yoshi?"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_surprised4a
    yo "Oh, it was Felix’s. If I remember correctly, his name was Mr. William Clermont."

    hide goro_camp
    hide goro talking3
    show goro2_camp at p4_2
    show goro2 surprised1 at p4_2
    show aiden surprised1 at p4_4
    show yuri surprised1 at p4_1
    voice audio.goro_v_question4b
    g "WHAT?!!!" with vpunch

    show yoshinori panic1 at p4_3
    voice audio.yoshinori_v_panic2a
    yo "D-Did I say something wrong…?"

    show goro2 angry8 at p4_2
    voice audio.goro_v_annoyed4a
    g "So you’re telling me I was out grocery shopping when William Clermont decided to visit our camp?!!! "

    show yoshinori confused3 at p4_3
    voice audio.yoshinori_v_apology1
    yo "I’m sorry, but I’m not following. Who is this William Clermont?"

    show yuri talking1 at p4_1
    voice audio.yuri_v_conjunction5a
    yu "He’s an award-winning novel author and publisher! And if I’m not mistaken, he’s also one of the top ten wealthiest personalities in the world!"
    yu "My dad is an absolute, die-hard fan of Mr. Clermont!"

    show yuri talking3 at p4_1
    voice audio.yuri_v_conjunction2
    yu "Actually, I have to say, his works are really top-notch! I’ve read most of them from Dad’s collection!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_worry1b
    yo "Are you sure this is the same person, sir?"

    show goro2 sad4 at p4_2
    voice audio.goro_v_conjunction4a
    g "Mr. Clermont only has one child, and now that I think about it, he heavily resembled Felix in his younger days! How could I be so ignorant this whole time?! "

    show yuri thinking1 at p4_1
    voice audio.yuri_v_suspicious1
    yu "Hmm… That explains why Felix seems to be new to everything that’s going on around here…"
    yu "But why would someone so affluent and prominent send their only son to a camp like ours, though?"

    show aiden laugh2 at p4_4
    voice audio.aiden_v_scheming2
    a "Hehe, maybe Felix was grounded and this was his punishment."

    show yoshinori sad1 at p4_3
    voice audio.yoshinori_v_compassion4c
    yo "Come on, everyone. Our camp isn’t that bad…"

    show goro2 angry3 at p4_2
    voice audio.goro_v_angry4
    g "ARGH!!! I can’t believe I missed the opportunity to get him to sign my collection of books!!!"
    g "I actually just bought and finished his newest work too! "

    show aiden compassion2 at p4_4
    voice audio.aiden_v_sigh3c
    a "Sheesh… Relax, Gramps! Now we know where Yuri's obsession over things came from…"

    show yoshinori awkward3 at p4_3
    voice audio.yoshinori_v_aiden2
    yo "I guess you could say that, Aiden. He didn’t even hear what we were talking about…"

    hide goro2_camp
    hide goro2 angry3
    show goro_camp at p4_2
    show goro sigh1 at p4_2
    voice audio.goro_v_sigh3
    g "Ugh… I hope Mr. Nagame and Mr. Akatora did a good job touring him around…"
    g "I don’t want Camp Buddy to leave a bad impression in his eyes…"

    show goro worry3 at p4_2
    voice audio.goro_v_thinking2a
    g "What if he was here to inspect?!"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_goro9b
    yo "Let’s not worry about it too much, sir. Maybe he really just wanted to visit his son…"

    show yuri talking1 at p4_1
    voice audio.yuri_v_agree1e2
    yu "Yoshi’s right! You've had a long day, so you don't need to worry about this now!"
    yu "Why don’t you go and get some sleep, Dad? We still have huge plans for the campers tomorrow after all!"

    show goro sigh2 at p4_2
    voice audio.goro_v_sigh3
    g "*sigh* Maybe I should send him an email at lea-"

    show goro_camp at p5_5
    show goro sigh2 at p5_5
    show yuri_camp at p5_5
    show yuri angry1 at p5_5
    with move

    hide goro_camp
    hide goro sigh2
    with moveoutright

    voice audio.yuri_v_insult3
    yu "Sleeeeeeeep."

    show yuri_camp at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori normal1 at center
    show aiden_camp at right
    show aiden normal1 at right
    with move

    hide aiden_camp
    hide aiden normal1
    show aiden2_camp at right
    show aiden2 playful1 at right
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

    jump day34_taigage
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
