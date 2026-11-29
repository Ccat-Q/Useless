label day32_natsumibe:
    scene bg_obstacle_gloom with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy loop

    show natsumi2_camp at p5_5
    show natsumi2 sad1 at p5_5
    show keitaro_camp at p5_1
    show keitaro panic1 at p5_1
    voice audio.keitaro_vsn12_line1
    k "N-Natsumi…! There you are!"

    show natsumi2_camp at right2
    show natsumi2 sad1 at right2
    show keitaro_camp at left2
    show keitaro sad1 at left2
    with move

    voice audio.keitaro_vsn12_line2
    k "I’ve been looking everywhere for you! "

    scene cg natsumi9_1 with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music sweet_sorrow loop

    n "..."

    voice audio.keitaro_vsn12_line3
    k "Natsumi… P-Please talk to me…"

    show cg natsumi9_2 with Dissolve(0.25)
    voice audio.natsumi_vsn12_line1
    n "What else is there left to say, Keitaro…?"

    voice audio.natsumi_vsn12_line2
    n "You heard everything back there already… And so did our friends…"

    show cg natsumi9_3 with Dissolve(0.25)
    voice audio.natsumi_vsn12_line3
    n "This is all my brother’s fault…!"

    voice audio.natsumi_vsn12_line4
    n "The reputation and image I worked hard to build for all those years are now ruined because of him!"

    show cg natsumi9_4 with Dissolve(0.25)
    voice audio.keitaro_vsn12_line4
    k "Natsumi… Why would I believe what your brother said back there?"

    voice audio.keitaro_vsn12_line5
    k "I know you’re not like that!"

    show cg natsumi9_5 with Dissolve(0.25)
    voice audio.keitaro_vsn12_line6
    k "And we both know you didn’t join Camp Buddy just to show off, right?"

    voice audio.keitaro_vsn12_line7
    k "You just wanted to help everyone out because you cared about the camp."

    voice audio.keitaro_vsn12_line8
    k "I’ve been with you the entire summer and I know you wouldn’t have done any of these things selfishly. "
    n "..."

    show cg natsumi9_6 with Dissolve(0.25)
    voice audio.natsumi_vsn12_line5
    n "I… I don’t know anymore, Keitaro…"

    voice audio.natsumi_vsn12_line6
    n "Maybe it really is the truth, Keitaro… Maybe this is why I’ve always worked so hard…"

    voice audio.natsumi_vsn12_line7
    n "I kept saying that I didn’t know what my reasons were at first…"

    voice audio.natsumi_vsn12_line8
    n "But I guess I always knew and… I just didn’t accept it… "

    show cg natsumi9_7 with Dissolve(0.25)
    voice audio.natsumi_vsn12_line9
    n "Growing up being compared to Naoto all the time, I always felt like I was the lesser one… "

    voice audio.natsumi_vsn12_line10
    n "It sucked… and I just wanted to get as far away from him as possible."

    show cg natsumi9_8 with Dissolve(0.25)
    voice audio.natsumi_vsn12_line11
    n "But when I got the taste of attention and recognition here at Camp Buddy, I just kept wanting more of it…"

    voice audio.natsumi_vsn12_line12
    n "I got so addicted to it, I didn’t realize it became the only thing that gave me any validation."

    voice audio.natsumi_vsn12_line13
    n "I wanted everyone to depend on me. It made me feel so… useful."

    show cg natsumi9_9 with Dissolve(0.25)
    voice audio.natsumi_vsn12_line14
    n "And hearing Naoto say those things made me realize… I hated him not because he was a bad person…"

    voice audio.natsumi_vsn12_line15
    n "I hated him because he was telling the truth... "

    voice audio.natsumi_vsn12_line16
    n "He gave me exactly the answer I was looking for… And it hurt me so much."

    show cg natsumi9_10 with Dissolve(0.25)
    voice audio.natsumi_vsn12_line17
    n "My brother was right… I’m selfish. I’m the only one who cared about myself."

    voice audio.natsumi_vsn12_line18
    n "Even now, with me telling you all of this, I’m scared to know what you now think of me."

    voice audio.natsumi_vsn12_line19
    n "How am I supposed to face everyone when I can’t even look at you in the eye right now?"

    voice audio.natsumi_vsn12_line20
    n "Soon, everyone will find out that the time I spent in camp was all a lie."

    show cg natsumi9_11 with Dissolve(0.25)
    voice audio.keitaro_vsn12_line9
    k "Natsumi… Is this what you really feel…?"

    voice audio.keitaro_vsn12_line10
    k "Are you saying… all those moments you shared with everyone here at camp… "

    voice audio.keitaro_vsn12_line11
    k "…don’t mean anything to you? "

    show cg natsumi9_12 with Dissolve(0.25)
    voice audio.keitaro_vsn12_line12
    k "Even me…?"

    voice audio.keitaro_vsn12_line13
    k "Do ‘I’ mean nothing to you…?"
    n "..."

    show cg natsumi9_25 with Dissolve(0.25)
    voice audio.keitaro_vsn12_line27
    k "So, it is true…"

    voice audio.keitaro_vsn12_line28
    k "All this time, I never knew you saw me and everyone else this way…"

    voice audio.keitaro_vsn12_line29
    k "But I still accept you, Natsumi… I know this is something you’ve just learned about yourself as well…"

    voice audio.keitaro_vsn12_line30
    k "I want you to know that I’ll still be here as your friend… And everyone else will too…"

    show cg natsumi9_26 with Dissolve(0.25)
    voice audio.natsumi_vsn12_line37
    n "I’m sorry, Keitaro, but…"

    voice audio.natsumi_vsn12_line38
    n "…please just leave me alone for now."
    k "..."
    k "{i}(I found myself at a loss for words as I watched Natsumi break down like this in front of me.){/i}"
    k "{i}(At that point, I knew I had no choice but to give him the space he asked for.){/i}"

    show cg natsumi9_27 with Dissolve(0.25)
    voice audio.keitaro_vsn12_line31
    k "Alright, Natsumi… I’ll leave."

    scene cg black with fade
    $ renpy.pause (2.0, hard=True)
    k "{i}A part of me knows that there must have been something I could’ve said to make Natsumi feel any better.{/i}"
    k "{i}I thought that after all this time, I would be able to make Natsumi feel happy and get him through all this just like he did for me.{/i}"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)
    k "{i}In the end, the only thing I could do was turn my back and hear him cry as I walked away…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music summer_beetle_slow loop
    play bgsound night loop

    show keitaro2_camp at p4_1
    show keitaro2 sad1 at p4_1
    show hunter2_camp at p4_2
    show hunter2 surprised1 at p4_2
    show hiro_camp at p4_3
    show hiro surprised1 at p4_3
    show yoichi_camp at p4_4
    show yoichi surprised1 at p4_4
    voice audio.yoichi_v_hey2
    yi "Hey, Frogboy’s back…!"

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at p4_3
    show hiro2 worry1 at p4_3
    voice audio.hiro_v_worry1
    hi "What happened out there? We were worried sick…!"

    show hunter2 worry2 at p4_2
    voice audio.hunter_v_keitaro2
    hu "A-And… where’s Natsumi?"

    show keitaro2 sad1 at p4_1
    k "..."

    show keitaro2 sigh1 at p4_1
    voice audio.keitaro_v_apology1
    k "I’m sorry, guys… Things didn’t end well…"

    show keitaro2 sad2 at p4_1

    k "I didn’t know what to say to him… He wanted to be alone. "

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at p4_4
    show yoichi2 sigh1 at p4_4
    voice audio.yoichi_v_sigh1
    yi "*sigh* Let him be… At least for now."

    show hunter2 sad1 at p4_2
    voice audio.hunter_v_agree4a1
    hu "Yeah… Maybe Natsumi just needs some time and space…"

    show hiro2 confused2 at p4_3
    voice audio.hiro_v_thinking3a
    hi "But what happened, though? Was the stuff we heard from him and Naoto really true?"

    show keitaro2 sad4 at p4_1
    voice audio.keitaro_v_agree4d
    k "Unfortunately, yes… But I also know it’s something he just found out about himself…! This isn’t completely his fault."

    show keitaro2 thinking2 at p4_1

    k "At this point, I’m sure Naoto has made some mistakes in all this too…"

    show yoichi2 talking1 at p4_4
    voice audio.yoichi_v_conjunction1a2
    yi "Well, it’s not like we can just butt in between them. It’s a family matter now."

    show hunter2 worry1 at p4_2
    voice audio.hunter_v_unsure2
    hu "But I’m more worried about Natsumi, guys… He must be thinking we all hate him now…"

    show keitaro2 sad5 at p4_1
    voice audio.keitaro_v_well2
    k "He did say something like that, Hunter… That’s why I’m really upset I couldn’t convince him it wasn’t true… "

    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "Psh! We’re not the kind of guys who’ll just kick him out for doing something wrong once."

    hide hunter2_camp
    hide hunter2 worry1
    show hunter_camp at p4_2
    show hunter talking1 at p4_2
    voice audio.hunter_v_agree1a
    hu "That’s right. We’re his friends, and we’ll try to be there for him no matter what."

    show hiro2 talking1 at p4_3
    voice audio.hiro_v_well2
    hi "But at the same time, if he’s asking to be alone, we gotta do that for him too!"

    show keitaro2 sigh1 at p4_1
    voice audio.keitaro_v_sigh5
    k "*sigh*"

    show keitaro2 sad1 at p4_1
    voice audio.keitaro_v_apology1
    k "I’m really sorry, guys… I wish I knew how I could help him better…"

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p4_2
    show hunter2 talking1 at p4_2
    voice audio.hunter_v_keitaro4
    hu "You’ve done what you can, Keitaro… I think we should just be patient until he’s finally calmed down…"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p4_3
    show hiro talking1 at p4_3
    voice audio.hiro_v_agree4e
    hi "Yeah! Once he’s feeling better, I’m sure he’ll talk this out with us!"

    show keitaro2 talking2 at p4_1
    voice audio.keitaro_v_agree5c
    k "Alright… I hope things get better tomorrow…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Even after everything my friends tried to tell me about Natsumi, I couldn’t help but feel disappointed in myself…{/i}"
    k "{i}I thought I knew Natsumi well enough to know how I could help him out of this…{/i}"
    k "{i}Maybe I shouldn’t have given him the idea of becoming a scoutmaster in the first place…{/i}"
    k "{i}What I thought was going to give him passion is the same thing that’s destroying him now…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day33_natsumibe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
