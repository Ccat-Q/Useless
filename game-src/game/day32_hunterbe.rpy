label day32_hunterbe:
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
    hu "I did my best on every piece I worked on here at camp, hoping I could somehow impress them..."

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

    show cg hunter9_16 with Dissolve(0.25)
    voice audio.hunter_vsu11_line31
    hu "What really scares me right now is that l have to leave everyone who believes in me too…"

    voice audio.hunter_vsu11_line32
    hu "Knowing my parents… they'll probably try to take me as far away as they can from you guys. They think you're all trying to make me go against their plans…"

    voice audio.hunter_vsu11_line33
    hu "I can’t imagine my life not ever seeing you again, Keitaro… "

    voice audio.hunter_vsu11_line34
    hu "There would be nothing left of what I became here at camp because of you."

    show cg hunter9_17 with Dissolve(0.25)
    voice audio.hunter_vsu11_line35
    hu "*cries*"
    k "{i}(I just stood there, at a loss for words as I watched Hunter break down like this in front of me.){/i}"
    k "{i}(Was there even anything I could do for Hunter, now that he feels like this?){/i}"

    voice audio.hunter_vsu11_line36
    hu "I… I’m sorry, Keitaro… I-I just don’t want to lie to myself anymore and just accept what my parents want for me… "

    scene cg black with fade
    $ renpy.pause (2.0, hard=True)
    k "{i}A part of me knows that there must have been something I could’ve said to make Hunter feel any better.{/i}"
    k "{i}But at that moment, I knew there was nothing else I could do to stop him. {/i}"
    k "{i}I thought that all this time, I would be able to make Hunter feel happy and get him through all this just like he did for me.{/i}"
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (2.0, hard=True)
    k "{i}In the end, the only thing I could do was hold his hand until he stopped crying as the sun completely set…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()

    scene bg_fields_night with fade
    $ location = location_fields
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music spring_bunny_slow loop

    show keitaro2_camp at left3
    show keitaro2 sad1 at left3
    show hunter2_camp at right3
    show hunter2 sad3 at right3
    voice audio.hunter_v_soo1b2
    hu "So, this is it, huh…? Our last night together here in Camp Buddy…"

    show keitaro2 sad1 at left3
    voice audio.keitaro_v_hunter5
    k "Hunter…"

    show keitaro2 sad4 at left3
    voice audio.keitaro_v_well2
    k "I just want you to know… that even though this may be the last time we get to be together like this…"

    show keitaro2 worry1 at left3
    voice audio.keitaro_v_confident1
    k "I’ll do my best to stay in touch with you as much as possible…"

    show hunter2 shy2 at right3
    voice audio.hunter_v_gratitude1
    hu "Thanks, Keitaro... I guess I’ll try too…"

    show keitaro2 sad1 at left3
    k "..."

    hide hunter2_camp
    hide hunter2 shy2
    show hunter_camp at right3
    show hunter thinking2 at right3
    hu "..."

    show hunter shy1 at right3
    voice audio.hunter_v_i1
    hu "I… actually feel a little better, letting all my frustrations out…"

    show hunter compassion1 at right3
    voice audio.hunter_v_gratitude2
    hu "Thank you for listening to me tonight… "

    show keitaro2 compassion3 at left3
    voice audio.keitaro_v_ofcourse1
    k "Of course, Hunter…"

    show hunter sad2 at right3
    voice audio.hunter_v_conjunction1a1
    hu "Let’s get back to the cabin… Everyone must be worrying about us by now."

    show keitaro2 thinking1 at left3
    voice audio.keitaro_v_agree5c
    k "Right…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Even though Hunter looked like he felt a little better… I could see the sadness in his eyes. From not being able to pursue his dream and having to leave me…{/i}"
    k "{i}I could see just how hard he was trying to keep everything bottled up inside him… {/i}"
    k "{i}Maybe it was best for him to follow his parents’ decisions rather than try to go against them and fall apart like this.{/i}"
    k "{i}Maybe this wasn’t the right time for him to do what he thinks makes him happy…{/i}"
    k "{i}Maybe… some things aren’t just meant to be…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day33_hunterbe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
