label day32_hunterpe:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)

    scene bg_fieldsunset with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy loop

    show keitaro_camp at left2
    show keitaro panic1 at left2
    show hunter2_camp at right2
    show hunter2 sad1 at right2
    voice audio.keitaro_vsu11_line1
    k "H-Hunter! There you are…!!"

    show hunter2 sad2 at right2
    voice audio.hunter_vsu11_line1
    hu "*sniff* Keitaro…"

    show keitaro worry1 at left2
    voice audio.keitaro_vsu11_line2
    k "I knew I’d find you here…"

    show hunter2 sad1 at right2
    voice audio.hunter_vsu11_line2
    hu "I’m sorry… I didn’t want anyone to see me like this… Especially you…"

    show keitaro compassion1 at left2
    voice audio.keitaro_vsu11_line3
    k "It’s alright… I understand…"

    show keitaro sad1 at left2
    voice audio.keitaro_vsu11_line4
    k "I heard about what happened…"

    show hunter2 sad2 at right2
    hu "..."

    show keitaro worry1 at left2
    voice audio.keitaro_vsu11_line5
    k "I was so worried, so I came after you…"

    play music sweet_sorrow loop
    scene cg hunter9_1 with dissolve
    voice audio.keitaro_vsu11_line6
    k "I'm so sorry, Hunter... I didn’t think your parents would go as far as pulling you out of camp…"

    show cg hunter9_2 with Dissolve(0.25)
    voice audio.hunter_vsu11_line3
    hu "This is so unfair, Keitaro…"

    voice audio.hunter_vsu11_line4
    hu "I… should have known better than to try and convince them about art school... "

    voice audio.hunter_vsu11_line5
    hu "Deep down, I always knew this would happen… It’s why I was always scared to tell them…"

    voice audio.hunter_vsu11_line6
    hu "There was never any chance of me being an artist… Why did I even think I could do it in the first place?"

    show cg hunter9_3 with Dissolve(0.25)
    voice audio.keitaro_vsu11_line7
    k "Hunter, you know that’s not true! Everyone in camp knows you’re a great artist! "

    show cg hunter9_4 with Dissolve(0.25)
    voice audio.hunter_vsu11_line7
    hu "Then why can’t my parents see that at all?!"

    voice audio.hunter_vsu11_line8
    hu "Were you lying to me all this time?!"

    show cg hunter9_5 with Dissolve(0.25)
    voice audio.hunter_vsu11_line9
    hu "W-Was… everyone lying to me all this time…?"

    voice audio.keitaro_vsu11_line8
    k "Of course not, Hunter…! "

    voice audio.keitaro_vsu11_line9
    k "I didn’t lie to you… Neither did anyone else…"

    voice audio.keitaro_vsu11_line10
    k "When we told you that you were an amazing artist, it was what we really saw in you."

    voice audio.keitaro_vsu11_line11
    k "And it’s what we thought you were happy with."

    show cg hunter9_6 with Dissolve(0.25)
    voice audio.keitaro_vsu11_line12
    k "Seeing you like this… so frustrated and confused…"

    voice audio.keitaro_vsu11_line13
    k "I want you to know that… it's not your fault your parents don't see what you can do."

    voice audio.keitaro_vsu11_line14
    k "Everyone here in Camp Buddy has seen just how talented and passionate you are. "

    voice audio.keitaro_vsu11_line15
    k "There’s no doubt that going after your dream is what will make you the happiest… and I want you to know that all of us really support that."

    voice audio.keitaro_vsu11_line16
    k "I still believe you are the most amazing artist I know… regardless of what your parents think about your future…"
    hu "..."

    show cg hunter9_7 with Dissolve(0.25)
    voice audio.hunter_vsu11_line10
    hu "I-I’m sorry for raising my voice…"

    voice audio.hunter_vsu11_line11
    hu "It’s just… I really can’t understand… "

    voice audio.hunter_vsu11_line12
    hu "Why can’t my parents see what you see in me too?"

    voice audio.hunter_vsu11_line13
    hu "I've done everything I can, Keitaro. And you were there for all of it."

    voice audio.hunter_vsu11_line14
    hu "I did my best on every piece I worked on here at camp, hoping I could somehow impress them."

    voice audio.hunter_vsu11_line15
    hu "I just wanted to make them realize that I'd grown enough to make my own decisions…"

    voice audio.hunter_vsu11_line16
    hu "With everyone here at camp, I’ve learned so much about myself and all the things I never knew I was capable of…"

    voice audio.hunter_vsu11_line17
    hu "And now my parents are going to take it all away just like that…?"

    voice audio.hunter_vsu11_line18
    hu "Why did they even send me here? What am I supposed to do now..? How am I supposed to feel…?"

    show cg hunter9_8 with Dissolve(0.25)
    voice audio.hunter_vsu11_line19
    hu "*cries*"

    voice audio.keitaro_vsu11_line17
    k "Hunter…"
    $ renpy.pause (2.0, hard=True)

    show cg hunter9_9 with Dissolve(0.25)
    voice audio.hunter_vsu11_line20
    hu "And now… I won’t be able to chase after my dreams with the one talent that gives me confidence…"

    voice audio.keitaro_vsu11_line18
    k "Don’t say that, Hunter… No one can ever take your passion away. It's a part of who you are…"

    voice audio.keitaro_vsu11_line19
    k "No matter what happens, your passion will never leave you as long as you keep fighting for it."

    show cg hunter9_10 with Dissolve(0.25)
    voice audio.hunter_vsu11_line21
    hu "What really scares me right now is that l have to leave everyone who believes in me too…"

    voice audio.hunter_vsu11_line22
    hu "Knowing my parents… They'll probably try to take me as far away as they can from you guys. They think you're all trying to make me go against their plans…"

    voice audio.hunter_vsu11_line23
    hu "I can’t imagine my life not ever seeing you again, Keitaro… "

    voice audio.hunter_vsu11_line24
    hu "There would be nothing left of what I became here at camp because of you."

    show cg hunter9_11 with Dissolve(0.25)
    voice audio.keitaro_vsu11_line20
    k "No one knows what the future is for any of us here in Camp Buddy, Hunter…"

    voice audio.keitaro_vsu11_line21
    k "Everyone is going to be separated from each other at some point after this summer."

    voice audio.keitaro_vsu11_line22
    k "But that doesn’t mean everything between all of us would be gone or forgotten."

    voice audio.keitaro_vsu11_line23
    k "There will always be a way for us to be together no matter how far apart we are."

    voice audio.keitaro_vsu11_line24
    k "Every moment and memory we shared here this summer is something that would never leave us…"
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    voice audio.keitaro_vsu11_line25
    k "And… just like those memories, there’s one last thing you should know that will always be there…"
    play music greatest_memories loop

    show cg hunter9_12 with Dissolve(0.25)
    voice audio.keitaro_vsu11_line26
    k "I love you, Hunter."
    k "{i}(There wasn’t anything else left to say, so I finally poured my heart out…){/i}"

    show cg hunter9_13 with Dissolve(0.25)
    k "{i}(In an instant, I felt Hunter kiss me back. From that moment on, I realized that he believed that there was nothing else to fear now that we were together here like this.){/i}"

    show cg hunter9_14 with Dissolve(0.25)
    voice audio.keitaro_vsu11_line27
    k "I know I’ve told you how much I like you before Hunter. But I want you to know that it's become so much more now..."

    voice audio.keitaro_vsu11_line28
    k "We’ve been together this summer, and I want nothing else but to see you happy."

    voice audio.keitaro_vsu11_line29
    k "It's why I always supported you and cared for you whenever I could…"

    voice audio.hunter_vsu11_line25
    hu "Keitaro…"

    voice audio.hunter_vsu11_line26
    hu "You mean so much to me too… "

    voice audio.hunter_vsu11_line27
    hu "And the reason why I worked so hard to become who I am now, is all because of you…"

    voice audio.hunter_vsu11_line28
    hu "I’ve spent so much of my life alone. I never thought I could feel something like this with anyone… "

    show cg hunter9_15 with Dissolve(0.25)
    voice audio.hunter_vsu11_line29
    hu "And I want you to know that..."

    voice audio.hunter_vsu11_line30
    hu "…I love you too, Keitaro."

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}Hunter and I hugged tightly, letting our worries fade away as we pressed our lips together again…{/i}"
    k "{i}We lay down on the grass, holding each other's bodies tightly and passionately… We were both ready for each other…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_musicbox loop
    play bgsound windy loop

    jump day32_hunter_11p

label day32_hunteraftersxp:

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()

    scene cg hunter6_21 with fade
    $ location = location_fields
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music fireside loop

    hu "..."

    voice audio.hunter_v_thinking1
    hu "You know, even though this may be the last time we get to be together like this…"


    hu "I just want to tell you that I’ll do my best to stay in touch with you as much as possible. "
    hu "It may not be easy but, watching the stars with you right now… I‘ll always remember we’re under the same sky. "
    k "..."

    show cg hunter6_22 with Dissolve(0.25)
    voice audio.hunter_v_keitaro5b
    hu "K-Keitaro? "

    show cg hunter6_23 with Dissolve(0.25)
    voice audio.keitaro_v_oh4
    k "O-Oh…"
    k "S-Sorry… It’s just… it’s all starting to sink in now…"
    k "You’re leaving tomorrow…"
    k "And right after I told you how much I love you…"

    show cg hunter6_24 with Dissolve(0.25)
    voice audio.hunter_v_keitaro6a
    hu "Keitaro…"
    hu "Like you said a while ago, we'll always find a way to be together."

    show cg hunter6_25 with Dissolve(0.25)
    voice audio.keitaro_v_laugh7
    k "Haha… now you’re throwing my words back at me?"

    voice audio.hunter_v_conjunction4b1
    hu "Well… this is what lovers do, right? When one of them is having a hard time, the other should be strong enough for both of them. "

    voice audio.hunter_v_laugh2
    hu "Just like how you were for me a minute ago."
    hu "And I do appreciate everything you’ve done for me, really. "

    voice audio.keitaro_v_agree4a
    k "You are right, though, Hunter - this isn’t the end. It’s just something we have to get through together. "

    voice audio.keitaro_v_well1
    k "Things might seem bad now, but just like the stars, there’s always light in the darkest times."
    k "There’s hope, Hunter. And we’ve always gotta hold onto it. "

    voice audio.hunter_v_laugh2
    hu "That’s… the cheesiest thing I’ve ever heard you say to me, Keitaro."

    voice audio.keitaro_v_laugh1
    k "Haha! Well… maybe I did go a bit overboard on that one."

    show cg hunter6_26 with Dissolve(0.25)
    voice audio.hunter_v_laugh1
    hu "Hahaha!"

    voice audio.keitaro_v_hey1
    k "Haha, hey! You’re laughing again."

    $ renpy.pause (1.0, hard=True)
    show cg hunter6_27 with Dissolve(0.25)
    voice audio.keitaro_v_hunter3d
    k "I'm sorry again things turned out this way, Hunter..."
    k "If I hadn’t pushed you so hard, you wouldn’t have gotten hurt like that…"

    show cg hunter6_28 with Dissolve(0.25)
    voice audio.hunter_v_keitaro2
    hu "It’s not your fault, Keitaro! You were only trying to help me fulfill my dreams."
    hu "It’s just my parents… I wish they weren’t so closed-minded about this… "

    show cg hunter6_29 with Dissolve(0.25)
    voice audio.keitaro_v_but1
    k "But I think you can look at it this way, Hunter… Whenever someone decides to do something, they only ever choose what they think is best. "
    k "Kind of like how I want you to pursue art, or how your parents think you should follow their steps in business."

    voice audio.keitaro_v_thinking1
    k "When you think things through like that and set them for someone, it’s usually only because you care and want what’s best for them."

    voice audio.keitaro_v_well1
    k "Unfortunately, the only ones who can really tell what’s best for us… is ourselves."


    k "That’s why it’s important to stand up for your own happiness, Hunter. "

    voice audio.keitaro_v_conjunction2c
    k "If you try to understand others first, they’ll try to see things from your point of view too… "

    hu "..."

    show cg hunter6_30 with Dissolve(0.25)
    voice audio.keitaro_v_aah2
    k "Ah, I-I’m not really making a lot of sense, am I?"

    voice audio.hunter_v_disagree1
    hu "N-No, Keitaro… You actually are."

    voice audio.keitaro_v_unsure1
    k "Maybe there’s just so much going on in my head that I started blurting out random things all at once, haha. "

    show cg hunter6_31 with Dissolve(0.25)
    voice audio.hunter_v_compassion1b
    hu "It’s okay, really… I think I’m starting to understand what you mean."

    voice audio.hunter_v_laugh2
    hu "I’m just happy we got to spend time together like this before I left…"

    voice audio.hunter_v_gratitude2
    hu "You don’t know how grateful I am to have met you, Keitaro…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Even though Hunter looked like he felt a little better… I knew how hard this all was on him. Not being able to pursue his dream, having to leave me…{/i}"
    k "{i}But I could see the look on his face, like he'd accepted everything that was going to come…{/i}"
    k "{i}And I realized he would be okay. In the end, Hunter was just as strong as he was passionate about his art, and I knew that he would never give up hope. {/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day33_hunterpe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
