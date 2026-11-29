label day32_taigage:
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu

    show taiga2_camp at center
    show taiga2 sad1 at center
    t "..."

    show taiga2_camp at left2
    show taiga2 sad4 at left2
    with move

    show keitaro2_camp at right2
    show keitaro2 worry1 at right2
    with dissolve

    voice audio.keitaro_vst16_line1
    k "Taiga…"

    play music sweet_sorrow loop
    scene cg taiga9_1 with fade
    t "..."

    voice audio.keitaro_vst16_line2
    k "I came to apologize to you again... "

    voice audio.keitaro_vst16_line3
    k "I shouldn’t have invaded your privacy and broken your trust like that... "

    voice audio.keitaro_vst16_line4
    k "You’ve chosen to bury your past from everyone, including yourself, for a reason…"

    voice audio.keitaro_vst16_line5
    k "Just like you said back then, you came back to Camp Buddy hoping to move forward and redeem yourself… "

    voice audio.keitaro_vst16_line6
    k "I told you to trust me over and over, but I was the one who kept doubting you..."

    voice audio.keitaro_vst16_line7
    k "Instead of being content with the things you shared with me, I found myself wanting more..."

    voice audio.keitaro_vst16_line8
    k "There's no way to describe how guilty I feel about what I've done… and I can only imagine just how disappointed you are right now..."

    voice audio.keitaro_vst16_line9
    k "I understand if you can’t forgive me… but I just want you to know how much I regret taking your faith in me for granted. "

    voice audio.keitaro_vst16_line10
    k "I’m very sorry, Taiga..."
    t "..."

    show cg taiga9_2 with Dissolve(0.25)
    voice audio.taiga_vst16_line1
    t "Keitaro, look..."

    voice audio.taiga_vst16_line2
    t "I was just really... confused... "

    voice audio.taiga_vst16_line3
    t "When Kieran confessed to me yesterday... I was so sure of my answer to him..."

    voice audio.taiga_vst16_line4
    t "But... as soon as it was over, I began to feel something that I couldn’t explain…"

    voice audio.taiga_vst16_line5
    t "I was so sure that I'd moved on from him and everything in my past... so what's this feeling in my chest that's making me so anxious?"

    voice audio.taiga_vst16_line6
    t "In the back of my head, I kept telling myself that I did the right thing and trusted my decision."

    voice audio.taiga_vst16_line7
    t "And then I found out that you did something like this to me... "

    show cg taiga9_3 with Dissolve(0.25)
    voice audio.taiga_vst16_line8
    t "It really hurts... "
    k "..."

    show cg taiga9_4 with Dissolve(0.25)
    voice audio.keitaro_vst16_line11
    k "I’m really sorry again, Taiga... Hurting you like this is the last thing I want…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    voice audio.taiga_vst16_line9
    t "Keitaro…"

    show cg taiga9_5 with Dissolve(0.25)
    play music red_tiger_slow loop
    voice audio.taiga_vst16_line10
    t "There’s no way I wouldn’t forgive you over this…"

    voice audio.taiga_vst16_line11
    t "When I found out that you’d been reading my journal while I was already at my lowest point… It caught me off guard…"

    voice audio.taiga_vst16_line12
    t "And it hurts so much to think that everything you learned in there about me would ruin what I worked so hard for..."

    voice audio.taiga_vst16_line13
    t "I’ve been trying so hard to change for the better, but the past keeps haunting me back…"

    voice audio.taiga_vst16_line14
    t "Will I always have to fear what's behind me? "

    voice audio.taiga_vst16_line15
    t "…And have I really come this far for nothing?"

    show cg taiga9_6 with Dissolve(0.25)
    voice audio.keitaro_vst16_line12
    k "N-No, Taiga... You've grown so much, and I was there for all of it..."

    voice audio.keitaro_vst16_line13
    k "I may have found out some things about you from your journal, but that's not why I chose to stay by your side all this time..."

    if score_taigabot > score_taigatop:
        show cg taiga9_7a with Dissolve(0.25)
        voice audio.taiga_vst16_line16a
        t "From the start, I’ve always wondered why you kept looking out for me…"

        voice audio.taiga_vst16_line17a
        t "Every hurdle I overcame that helped me grow as a person, I couldn’t help but be glad that you were a part of it…"

        voice audio.taiga_vst16_line18a
        t "It wasn’t long until I started to feel so much more… and it was something I couldn’t control…"

        voice audio.taiga_vst16_line19a
        t "But now… I finally understand what you mean to me…"

        show cg taiga9_8 with Dissolve(0.25)
        voice audio.keitaro_vst16_line14a
        k "T-Taiga…?"

        voice audio.taiga_vst16_line20a
        t "What I was most afraid of when you found out the truth was losing you..."

        $ renpy.music.stop(channel='music', fadeout = 2.0)
        voice audio.taiga_vst16_line21a
        t "And this feeling burning in my chest is all because…"

        play music greatest_memories_musicbox loop
        show cg taiga9_9a with Dissolve(0.25)
        voice audio.taiga_vst16_line22a
        t "I love you, Keitaro…"
        k "{i}(Tears began to fall from Taiga’s eyes as our lips touched… I felt his heart beating passionately from his chest.){/i}"
        k "{i}(All my doubts and fears disappeared… The only thing that mattered to me now was to let Taiga know what I felt for him too.){/i}"

        show cg taiga9_10a with Dissolve(0.25)
        voice audio.keitaro_vst16_line15a
        k "I love you too, Taiga…"
        k "{i}(Everything is finally clear… What we have for each other, it was mutual all along…){/i}"
    elif score_taigatop > score_taigabot:
        show cg taiga9_7b with Dissolve(0.25)
        voice audio.keitaro_vst16_line14b
        k "I know what I did to you was wrong, and I wish I had just been more honest from the start..."

        voice audio.keitaro_vst16_line15b
        k "It’s like there was this constant urge to know more about and help you..."

        voice audio.keitaro_vst16_line16b
        k "Every hurdle you overcame that helped you grow as a person made me so proud and happy to be a part of."

        voice audio.keitaro_vst16_line17b
        k "Before long, I started to feel so much more... and it was something I couldn't control..."

        voice audio.keitaro_vst16_line18b
        k "But now… I finally understand what you mean to me, Taiga…"

        show cg taiga9_8 with Dissolve(0.25)
        voice audio.taiga_vst16_line16b
        t "K-Keitaro…?"

        $ renpy.music.stop(channel='music', fadeout = 2.0)
        voice audio.keitaro_vst16_line19b
        k "I would do anything for you, because…"

        play music greatest_memories_musicbox loop
        show cg taiga9_9b with Dissolve(0.25)
        voice audio.keitaro_vst16_line20b
        k "I love you, Taiga…"
        k "{i}(Tears began to fall from Taiga’s eyes as our lips touched… I felt his heart beating passionately from his chest.){/i}"
        k "{i}(All my doubts and fears disappeared… The only thing that mattered to me now was for Taiga to feel how much I love him…){/i}"

        show cg taiga9_10b with Dissolve(0.25)
        voice audio.taiga_vst16_line17b
        t "I love you too, Keitaro…"
        k "{i}(Hearing Taiga say those words back to me made everything clear… What we felt for each other, it was mutual all along…){/i}"
    else:
        $ choicet = renpy.random.randint(1,2)
        if choicet == 1:
            show cg taiga9_7a with Dissolve(0.25)
            voice audio.taiga_vst16_line16a
            t "From the start, I’ve always wondered why you kept looking out for me…"

            voice audio.taiga_vst16_line17a
            t "Every hurdle I overcame that helped me grow as a person, I couldn’t help but be glad that you were a part of it…"

            voice audio.taiga_vst16_line18a
            t "It wasn’t long until I started to feel so much more… and it was something I couldn’t control…"

            voice audio.taiga_vst16_line19a
            t "But now… I finally understand what you mean to me…"

            show cg taiga9_8 with Dissolve(0.25)
            voice audio.keitaro_vst16_line14a
            k "T-Taiga…?"

            voice audio.taiga_vst16_line20a
            t "What I was most afraid of when you found out the truth was losing you..."

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            voice audio.taiga_vst16_line21a
            t "And this feeling burning in my chest is all because…"

            play music greatest_memories_musicbox loop
            show cg taiga9_9a with Dissolve(0.25)
            voice audio.taiga_vst16_line22a
            t "I love you, Keitaro…"
            k "{i}(Tears began to fall from Taiga’s eyes as our lips touched… I felt his heart beating passionately from his chest.){/i}"
            k "{i}(All my doubts and fears disappeared… The only thing that mattered to me now was to let Taiga know what I felt for him too.){/i}"

            show cg taiga9_10a with Dissolve(0.25)
            voice audio.keitaro_vst16_line15a
            k "I love you too, Taiga…"
            k "{i}(Everything is finally clear… What we have for each other, it was mutual all along…){/i}"
        elif choicet == 2:
            show cg taiga9_7b with Dissolve(0.25)
            voice audio.keitaro_vst16_line14b
            k "I know what I did to you was wrong, and I wish I had just been more honest from the start..."

            voice audio.keitaro_vst16_line15b
            k "It’s like there was this constant urge to know more about and help you..."

            voice audio.keitaro_vst16_line16b
            k "Every hurdle you overcame that helped you grow as a person made me so proud and happy to be a part of."

            voice audio.keitaro_vst16_line17b
            k "Before long, I started to feel so much more... and it was something I couldn't control..."

            voice audio.keitaro_vst16_line18b
            k "But now… I finally understand what you mean to me, Taiga…"

            show cg taiga9_8 with Dissolve(0.25)
            voice audio.taiga_vst16_line16b
            t "K-Keitaro…?"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            voice audio.keitaro_vst16_line19b
            k "I would do anything for you, because…"

            play music greatest_memories_musicbox loop
            show cg taiga9_9b with Dissolve(0.25)
            voice audio.keitaro_vst16_line20b
            k "I love you, Taiga…"
            k "{i}(Tears began to fall from Taiga’s eyes as our lips touched… I felt his heart beating passionately from his chest.){/i}"
            k "{i}(All my doubts and fears disappeared… The only thing that mattered to me now was for Taiga to feel how much I love him…){/i}"

            show cg taiga9_10b with Dissolve(0.25)
            voice audio.taiga_vst16_line17b
            t "I love you too, Keitaro…"
            k "{i}(Hearing Taiga say those words back to me made everything clear… What we felt for each other, it was mutual all along…){/i}"

    k "{i}(I know that from now on, nothing can ever break us apart!){/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}I couldn’t be happier to share this moment with Taiga… I knew it was something I’d never forget and always cherish in my memory… {/i}"
    k "{i}We stayed together on the pier, sitting close and holding hands until the sun had completely set…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_pier_night with fade
    $ location = location_pier
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music red_tiger_slow loop

    show taiga3_camp at left2
    show taiga compassion1 at left2
    show keitaro2_camp at right2
    show keitaro2 sad2 at right2
    voice audio.keitaro_v_taiga6
    k "Taiga…"

    show taiga surprised6 at left2
    voice audio.taiga2_v_confused1a
    t "Yeah…?"

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_apology1
    k "I know I said this a lot of times already, but I’m really sorry again for snooping through your journal…"

    show taiga compassion3 at left2
    voice audio.taiga2_v_keitaro1d
    t "I already forgave you, Keitaro…"
    t "And like I said, my mind was just cloudy after Kieran left… And I couldn’t figure out what my feelings were yet…"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at right2
    show keitaro compassion1 at right2
    voice audio.keitaro_v_gratitude3b
    k "I wasn't sure that you'd be able to forgive me, but I'm really glad that you were able to look past it..."

    hide taiga3_camp
    hide taiga compassion3
    show taiga2_camp at left2
    show taiga2 talking3 at left2
    voice audio.taiga2_v_conjunction2b
    t "It wasn’t all your fault though… I have some things to apologize for too… "
    t "If only I’d been a little more honest with you from the beginning, you wouldn't have felt left in the dark…"

    show keitaro panic2 at right2
    voice audio.keitaro_v_aah2
    k "A-Ahh… "
    k "W-Well… if it makes you feel any better, I never actually got to read all of your journal… "

    hide taiga2_camp
    hide taiga2 talking3
    show taiga3_camp at left2
    show taiga compassion3 at left2
    voice audio.taiga2_v_compassion2c
    t "It's fine, Keitaro. Even if you did, I’d still forgive you."

    hide keitaro_camp
    hide keitaro panic2
    show keitaro2_camp at right2
    show keitaro2 worry3 at right2
    voice audio.keitaro_v_denial4
    k "N-No, I mean… the last part of it was actually torn out. I only read up until the sportsfest…"

    hide taiga3_camp
    hide taiga compassion3
    show taiga2_camp at left2
    show taiga2 shy6 at left2
    voice audio.taiga2_v_response3b
    t "Oh… Right…"
    t "I remember doing that…"

    show keitaro2 confused3 at right2
    voice audio.keitaro_v_surprised7
    k "Y-You were the one who torn off that page…?"

    show taiga2 worry1 at left2
    voice audio.taiga2_v_agree3d
    t "Yeah, way back last year… "
    t "Ms. Yuri gave me this journal for the same reason she gave you yours. She wanted me to write down all the good memories I had here."

    show taiga2 shy5 at left2
    voice audio.taiga2_v_conjunction3c
    t "But as I got near the end, things took a turn for the worse, and it didn't feel right to leave them in there..."
    t "So, I tore it out… hoping to get rid of my worst memory for good…"

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_isee2
    k "I-I see…"

    show taiga2 sad3 at left2
    voice audio.taiga_v_i3
    t "I guess part of the reason I held on to the rest of the journal was because I couldn’t accept the way things ended up last year…"
    t "I kept telling myself that I’d moved on, but in reality, I wasn’t ready to let go of my past…"

    show taiga2 tired2 at left2
    voice audio.taiga2_v_sad1c
    t "But now... I realize how selfish it was for me to act like nothing happened, expecting it wouldn't affect the present... "
    t "And knowing that I wrote the journal from my point of view, it was even more unfair to the other people I wrote about in there..."

    hide taiga2_camp
    hide taiga2 tired2
    show taiga3_camp at left2
    show taiga worry1 at left2
    voice audio.taiga2_v_conjunction1c
    t "Especially Kieran... Anyone who reads the journal would think he was the bad guy."

    show keitaro2 worry2 at right2
    voice audio.keitaro_v_thinking5a
    k "I-I have to be honest… It did actually confuse me, Taiga… "
    k "When I first met Kieran, nothing really added up… especially not the way you described him in the journal."

    show taiga sigh1 at left2
    voice audio.taiga_v_sigh1
    t "I had plenty of shortcomings with Kieran… Even at the beginning of the journal, I never even mentioned that we were together…"
    t "I was so absorbed by how popular I’d gotten during my first days at camp that I didn’t want anyone to know about my relationship with him… "

    show taiga sad1 at left2
    voice audio.taiga2_v_thinking2a
    t "For some reason, I guess I thought if people knew we were a couple, it would make things awkward around us."
    t "Kieran is the kind of guy who just goes with the flow, so he didn’t really mind. "

    show taiga sad3 at left2
    voice audio.taiga2_v_annoyed1b
    t "But as the attention grew and I got closer to my new friends, I ended up enjoying myself so much that I really neglected him."
    t "Since he was my boyfriend at the time, it was only natural for Kieran to feel left out..."

    show taiga sigh1 at left2

    t "Eventually, it got so bad that I completely pushed him to the side in exchange for attention, and that made him take his frustrations out on me…"

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_taiga6
    k "Taiga…"

    hide taiga3_camp
    hide taiga sigh1
    show taiga2_camp at left2
    show taiga2 sigh2 at left2
    voice audio.taiga_v_sigh1
    t "It’s hard looking back on it… "
    t "But I’ve spent too long hiding it from everyone, including myself."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show taiga2 worry1 at left2
    voice audio.taiga2_v_keitaro3b
    t "It’s time that I told you the truth, Keitaro…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene cg resolution2_1 with fade
    $ location = location_pier
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music old_friend_slow loop

    voice audio.taiga_vst17_line1
    t "After having an argument with Kieran… my ego got the best of me and I decided not to team up with him."

    voice audio.taiga_vst17_line2
    t "But as soon as the sportsfest started, we were up against Kieran’s team…"



    voice audio.taiga_vst17_line3
    t "…Someone showed up covered in bruises, claiming that I threatened him not to participate so that our team would win by default."

    voice audio.taiga_vst17_line4
    t "That person even said that I'd been bullying him and warned him not to tell on anyone since the beginning of camp… which wasn’t true at all…"

    voice audio.taiga_vst17_line5
    t "Everyone there that day was shocked... And I didn't understand why someone would accuse me of something like that."

    voice audio.taiga_vst17_line6
    t "Kieran's teammates furiously approached me and demanded that I explain, and even though I tried to tell them that it wasn't me, it just made them angrier..."

    voice audio.taiga_vst17_line7
    t "No one was willing to hear me out, and things got even more heated the more I defended myself…"

    voice audio.taiga_vst17_line8
    t "Suddenly, someone hit me, and I found myself ganged up… I had to fight back, and that only made things worse."

    voice audio.taiga_vst17_line9
    t "The scoutmasters tried their best to control the situation, but nobody was willing to listen, so they did what they could to stop the violence. "

    show cg resolution2_2 with Dissolve(0.25)
    voice audio.taiga_vst17_line10
    t "They had to cancel the entire event and take care of those who got injured…"

    voice audio.taiga_vst17_line11
    t "After that, the staff's reputation took a big hit for failing to stop the bullying in time to prevent the mess..."

    show cg resolution2_3 with Dissolve(0.25)
    voice audio.taiga_vst17_line12
    t "But things didn’t stop there…"

    show cg resolution2_4 with Dissolve(0.25)
    voice audio.taiga_vst17_line13
    t "The camp went into turmoil as the event started spreading in the news, deeming the place unsafe and a bad influence on scouts…"

    voice audio.taiga_vst17_line14
    t "Even the scoutmasters had a falling out... Some of them wanted to avoid being involved in the scandal, while the rest tried to focus on damage control for the camp..."

    voice audio.taiga_vst17_line15
    t "Pretty much everyone involved, including me, was never punished for it – they were so busy trying to handle the public that they didn’t have time for the real cause of the problem."

    voice audio.taiga_vst17_line16
    t "Meanwhile, Kieran and I had been in a gray area until the guy who claimed to have been beaten up by me decided to leave camp… but not without telling me the truth…"

    voice audio.taiga_vst17_line17
    t "After seeing how everything had turned out, he couldn’t take the guilt of lying anymore, and told me that Kieran was the one who set me up."

    show cg_fade at truecenter
    show fx taiga20_1 at fx_pos with dissolve
    voice audio.taiga_vst17_line18
    t "I couldn’t believe what I heard, so I went straight to Kieran and confronted him about it."

    voice audio.taiga_vst17_line19
    t "Kieran was so afraid of how bad everything had gotten that he didn’t deny it… He never expected that it would end so violently…"

    voice audio.taiga_vst17_line20
    t "I was furious at that point, and in total disbelief that he would try to ruin me like that… That’s when things started to get heated."

    voice audio.taiga_vst17_line21
    t "Instead of trying to settle things, we just kept on pointing at each other, refusing to acknowledge our mistakes…"

    voice audio.taiga_vst17_line22
    t "Kieran kept trying to argue that he wouldn’t have done any of it if I hadn’t neglected him and taken our relationship for granted…"

    voice audio.taiga_vst17_line23
    t "Knowing that it was what drove him to betray me, I couldn’t contain myself and shoved him out of anger… "

    show fx taiga20_2 at fx_pos with dissolve
    voice audio.taiga_vst17_line24
    t "Kieran was so enraged that he fought back, and we both ended up hurting each other…"

    voice audio.taiga_vst17_line25
    t "That’s where the scar on my face came from…"

    show fx taiga20_3 at fx_pos with dissolve
    voice audio.taiga_vst17_line26
    t "Kieran was horrified at what he’d done… He backed away as soon as he saw my face bleeding…"

    voice audio.taiga_vst17_line27
    t "He immediately tried to apologize, but I couldn’t forgive him then… So I broke up with him."

    hide cg_fade
    hide fx taiga20_3 with dissolve
    voice audio.taiga_vst17_line28
    t "That was the last time I saw Kieran… The next day, he left without saying a word."

    show cg resolution2_5 with Dissolve(0.25)
    voice audio.keitaro_vst17_line1
    k "Taiga… I… didn’t know… That’s terrible…"

    show cg resolution2_4 with Dissolve(0.25)
    voice audio.taiga_vst17_line29
    t "Everything completely fell apart for me soon after that... "

    voice audio.taiga_vst17_line30
    t "As the situation at the camp got worse, I was involved in more fights with people who never knew the truth…"

    show cg resolution2_5 with Dissolve(0.25)
    voice audio.keitaro_vst17_line2
    k "B-But, if everyone at camp, even the scoutmasters, never even mentioned Kieran, does that mean that you-"

    show cg resolution2_4 with Dissolve(0.25)
    voice audio.taiga_vst17_line31
    t "Yeah… I had to keep it a secret… I wanted to take responsibility for what happened with me and Kieran…"

    voice audio.taiga_vst17_line32
    t "Knowing how it feels to have everyone against me… I couldn’t bear to put him in the same situation…"

    voice audio.taiga_vst17_line33
    t "And I plan to keep it that way…"

    show cg resolution2_4 with Dissolve(0.25)
    voice audio.keitaro_vst17_line3
    k "I see… Now I understand why you didn’t want to let anyone know..."

    show cg resolution2_6 with Dissolve(0.25)
    voice audio.keitaro_vst17_line4
    k "I’m really sorry I made you relive that memory…"

    show cg resolution2_7 with Dissolve(0.25)
    voice audio.taiga_vst17_line34
    t "It’s okay, Keitaro… I can’t just keep running away from my past…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    voice audio.taiga_vst17_line35
    t "I have to accept that it happened... and at the same time, not let it define me."

    play music greatest_memories_violin loop
    show cg resolution2_8 with Dissolve(0.25)
    voice audio.taiga_vst17_line36
    t "If anything, all of my mistakes have helped to shape me into who I am today. "

    show cg resolution2_9 with Dissolve(0.25)
    voice audio.taiga_vst17_line37
    t "And now that I’m with you… there’s much more in the future to look forward to…"

    show cg resolution2_10 with Dissolve(0.25)
    voice audio.keitaro_vst17_line5
    k "Taiga…"

    show cg resolution2_11 with Dissolve(0.25)
    voice audio.taiga_vst17_line38
    t "I think… this is the start of a new chapter in my life."

    voice audio.taiga_vst17_line39
    t "And I want you to be in it with me, Keitaro… "

    show cg resolution2_12 with Dissolve(0.25)
    voice audio.keitaro_vst17_line6
    k "Of course, Taiga. I’ll be with you through it all."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Now that Taiga’s finally let go of his past, we can truly start over…{/i}"
    k "{i}It's hard to believe that all this happened in just a few weeks.{/i}"
    k "{i}And in that short time I’ve known him, Taiga has changed from a bully… to a friend… and now to my lover… I can’t believe that we’ve come this far together…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day33_taigage
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
