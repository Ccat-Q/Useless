label day32_natsumiwe:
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
    voice audio.keitaro_v_natsumi5
    k "N-Natsumi…! There you are!"

    show natsumi2_camp at right2
    show natsumi2 sad1 at right2
    show keitaro_camp at left2
    show keitaro sad1 at left2
    with move

    k "I’ve been looking everywhere for you! "
    n "..."

    hide keitaro_camp
    hide keitaro sad1
    show keitaro2_camp at left2
    show keitaro2 worry2 at left2
    voice audio.keitaro_v_natsumi4
    k "Natsumi… P-Please talk to me…"

    show natsumi2 sigh1 at right2
    voice audio.natsumi_v_sigh2
    n "What else is there left to say, Keitaro…?"
    n "You heard everything back there already… And so did our friends…"

    show natsumi2 angry3 at right2
    voice audio.natsumi_v_annoyed3a
    n "This is all my brother’s fault…!"
    n "The reputation and image I worked hard to build for all those years are now ruined because of him!"

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_natsumi4
    k "Natsumi… Why would I believe what your brother said back there?"
    k "I know you’re not like that!"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_conjunction2c
    k "And we both know you didn’t join Camp Buddy just to show off, right?"
    k "You just wanted to help everyone out because you cared about the camp."

    show keitaro2 worry2 at left2
    voice audio.keitaro_v_sigh1
    k "I’ve been with you the entire summer and I know you wouldn’t have done any of these things selfishly. "

    show natsumi2 sad1 at right2
    n "..."

    show natsumi2 sigh2 at right2
    voice audio.natsumi_v_i1
    n "I… I don’t know anymore, Keitaro…"

    show natsumi2 sad6 at right2
    voice audio.natsumi_v_doubt3
    n "Maybe it really is the truth, Keitaro… Maybe this is why I’ve always worked so hard…"
    n "I kept saying that I didn’t know what my reasons were at first…"

    show natsumi2 sad5 at right2
    voice audio.natsumi_v_but4
    n "But I guess I always knew and… I just didn’t accept it… "
    n "Growing up being compared to Naoto all the time, I always felt like I was the lesser one… "

    show natsumi2 tired2 at right2
    voice audio.natsumi_v_annoyed3c
    n "It sucked… and I just wanted to get as far away from him as possible."

    show natsumi2 worry3 at right2
    n "But when I got the taste of attention and recognition here at Camp Buddy, I just kept wanting more of it…"
    n "I got so addicted to it, I didn’t realize it became the only thing that gave me any validation. "

    show natsumi2 sigh1 at right2
    voice audio.natsumi_v_sigh2
    n "I wanted everyone to depend on me. It made me feel so… useful. "
    n "And hearing Naoto say those things made me realize… I hated him not because he was a bad person…"

    show natsumi2 shy3 at right2
    voice audio.natsumi_v_i2
    n "I hated him because he was telling the truth... "
    n "He gave me exactly the answer I was looking for… And it hurt me so much."

    show natsumi2 sad5 at right2
    voice audio.natsumi_v_conjunction7
    n "My brother was right… I’m selfish. I’m the one who only cared about myself. "
    n "Even now, with me telling you all of this, I’m scared to know what you now think of me."

    show natsumi2 tired1 at right2
    voice audio.natsumi_v_scared1
    n "How am I supposed to face everyone when I can’t even look at you in the eye right now?"
    n "Soon, everyone will find out that the time I spent in camp was all a lie."

    show keitaro2 sigh1 at left2
    voice audio.keitaro_v_sigh3
    k "So, it is true…"

    show keitaro2 sad1 at left2

    k "All this time, I never knew you saw me and everyone else this way…"

    show natsumi2 sad1 at right2
    n "..."

    show natsumi2 sad2 at right2
    voice audio.natsumi_v_apology2
    n "I’m sorry, Keitaro, but…"

    show natsumi2 sigh1 at right2
    show keitaro2 sad3 at left2
    voice audio.natsumi_v_sigh3
    n "…please just leave me alone for now."

    show keitaro2 thinking2 at left2
    k "..."

    k "{i}(I found myself at a loss for words as I watched Natsumi break down like this in front of me.){/i}"
    k "{i}(At that point, I knew I had no choice but to give him the space he asked for.){/i}"

    scene cg black with fade
    $ renpy.pause (2.0, hard=True)
    k "{i}A part of me knows that there must have been something I could’ve said to make Natsumi feel any better.{/i}"
    k "{i}I thought that after all this time, I would be able to make Natsumi feel happy and get him through all this just like he did for me.{/i}"
    k "{i}But I was wrong. Without knowing about this side of him, I actually made things worse by giving him the idea of becoming a scoutmaster in the first place…{/i}"
    k "{i}I was just so disappointed in myself…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)
    k "{i}In the end, the only thing I could do was turn my back and hear him cry as I walked away…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day35_natsumiwe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
