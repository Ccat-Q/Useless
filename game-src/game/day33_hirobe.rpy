label day33_hirobe:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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

    show hiro2_camp at center
    show hiro2 sad1 at center
    hi "..."

    show hiro2_camp at right2
    show hiro2 sad1 at right2
    with move

    show keitaro_camp at left2
    show keitaro talking1 at left2
    with dissolve

    voice audio.keitaro_v_hiro1
    voice audio.keitaro_vsh13_line1
    k "Hiro! There you are!"

    hide hiro2_camp
    hide hiro2 sad1
    show hiro_camp at right2
    show hiro surprised1 at right2
    voice audio.hiro_vsh13_line1
    hi "K-Keitaro! W-What are you-"

    scene cg hiro9_1 with dissolve
    voice audio.keitaro_vsh13_line4
    k "H-Hiro… Please tell me the truth…"

    voice audio.keitaro_vsh13_line5
    k "A-Are…. Are you really going to leave for the capital after camp?"

    show cg hiro9_2 with Dissolve(0.25)
    voice audio.hiro_vsh13_line2
    hi "W-What?! Who told you that...?!"

    voice audio.keitaro_vsh13_line6
    k "Nobody told me! I… I just figured it out by myself…"

    voice audio.hiro_vsh13_line3
    hi "I… U-Uh…"

    voice audio.keitaro_vsh13_line7
    k "Hiro… Please tell me…"

    show cg hiro9_3 with Dissolve(0.25)
    hi "..."
    $ renpy.pause (2.0, hard=True)

    show cg hiro9_4 with Dissolve(0.25)
    voice audio.hiro_vsh13_line4
    hi "Yes… I-I’ll be moving to the capital with my mom after the summer…"

    show cg hiro9_5 with Dissolve(0.25)
    voice audio.hiro_vsh13_line5
    hi "I really was going to tell you! I swear! I just… couldn’t find the right time…"

    voice audio.keitaro_vsh13_line8
    k "Hiro… Why didn’t you tell me sooner? Don’t you trust me?"

    voice audio.hiro_vsh13_line6
    hi "I do, but… I was just so afraid that, if you knew, it would only ruin our time at camp…"

    voice audio.hiro_vsh13_line7
    hi "I also didn’t want to admit that… that I might never see you again…"

    show cg hiro9_6 with Dissolve(0.25)
    voice audio.hiro_vsh13_line8
    hi "I’m really sorry, Keitaro! "

    show cg hiro9_7 with Dissolve(0.25)
    voice audio.keitaro_vsh13_line9
    k "Hiro… Do you really think that I can’t understand why you have to leave?"

    voice audio.keitaro_vsh13_line10
    k "*sigh* It all makes sense now… This must be why you seemed so desperate from the start."

    voice audio.keitaro_vsh13_line11
    k "All this time I thought you were just missing me, but it was so much more…"

    show cg hiro9_8 with Dissolve(0.25)
    voice audio.hiro_vsh13_line12
    hi "I’m so sorry I kept this a secret… You know I only wanted to spend the best summer I could with you, with no distractions…!"

    voice audio.hiro_vsh13_line13
    hi "Especially since this may be the last time we get to be together like this…"
    hi "..."

    voice audio.hiro_vsh13_line27
    hi "It really doesn’t make much of a difference if I tell you now…"

    voice audio.keitaro_vsh13_line27
    k "Hiro…"

    voice audio.hiro_vsh13_line28
    hi "I still have to leave either way… "
    k "..."

    voice audio.hiro_vsh13_line29
    hi "But… I just want you to promise me instead…"

    voice audio.hiro_vsh13_line30
    hi "…Promise me that you’ll never stop being my friend… "

    voice audio.keitaro_vsh13_line28
    k "I… promise… "

    voice audio.hiro_vsh13_line31
    hi "T-Thank you, Keitaro…"

    scene cg black with fade
    $ renpy.pause (2.0, hard=True)
    k "{i}I felt Hiro’s sadness as I held his hands. {/i}"
    k "{i}I was certain that he was still holding something back… {/i}"
    k "{i}But… I knew I should have said something then… I knew he couldn’t bring himself to say what he wanted…{/i}"
    k "{i}Instead… I just stood there…{/i}"
    k "{i}I guess… in the very end… neither of us were ready after all.{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}At a loss for words, the two of us just held each other’s hands until the sun had completely set…{/i}"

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

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show keitaro2_camp at p5_1
    show keitaro2 sad1 at p5_1
    show hiro2_camp at p5_2
    show hiro2 sad1 at p5_2
    show natsumi_camp at p5_3
    show natsumi talking4 at p5_3
    show hunter_camp at p5_4
    show hunter worry1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5

    n "Ah, there you are, Keitaro and Hiro!"

    show hunter talking2 at p5_4
    voice audio.hunter_v_suspicious2
    hu "We were so worried about you two… How did your talk go?"

    show keitaro2 confused2 at p5_1
    voice audio.keitaro_v_aah2
    k "Ahh… I guess it went alright…"
    k "Hiro here was just worried that we weren’t going to see each other after the summer."

    show keitaro2 talking2 at p5_1
    voice audio.keitaro_v_but2
    k "But we’ve cleared that all up with each other. Isn’t that right, Hiro?"

    show hiro2 talking1 at p5_2
    voice audio.hiro_v_apology1
    hi "Y-Yeah...! I’m sorry if I made you guys worry!"

    show natsumi laugh1 at p5_3
    voice audio.natsumi_v_laugh2
    n "We’re just glad it’s all cleared up now! "

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p5_1
    show keitaro talking1 at p5_1
    voice audio.keitaro_v_thinking5a
    k "Anyway! Do you guys mind if I take a quick shower first?"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_agree6a
    n "S-Sure! We’ll be right here!"

    voice audio.keitaro_v_agree5a
    k "Okay!"

    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show hiro2_camp at p4_1
    show hiro2 talking1 at p4_1
    show natsumi_camp at p4_2
    show natsumi talking1 at p4_2
    show hunter_camp at p4_3
    show hunter talking2 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 talking3 at p4_4
    with move

    voice audio.yoichi_v_hiro3
    yi "Hey, Torch-head. What did he mean by ‘cleared that all up’? "

    show hiro2 sigh1 at p4_1
    voice audio.hiro_v_sigh1
    hi "*sigh*"

    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_annoyed5a2
    yi "You didn’t tell him how you feel, did you?"

    show hiro2 sad2 at p4_1
    voice audio.hiro_v_disagree2
    hi "N-No…"

    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_sigh3
    yi "*facepalm* In the end, you’re still a spineless coward."

    hide hiro2_camp
    hide hiro2 sad2
    show hiro_camp at p4_1
    show hiro angry1 at p4_1
    voice audio.hiro_v_hey4
    hi "H-Hey! H-He didn’t say anything either…"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 thinking1 at p4_2

    n "It is kind of off that Keitaro didn’t mention his feelings at all."

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p4_3
    show hunter2 talking2 at p4_3
    voice audio.hunter_v_doubt4
    hu "Did Keitaro change his mind…?"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_1
    show hiro2 sad2 at p4_1
    voice audio.hiro_v_unsure3
    hi "M-Maybe he was just overwhelmed by the news that I’ll be leaving…"

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p4_4
    show yoichi angry1 at p4_4
    voice audio.yoichi_v_annoyed5a2
    yi "Quit being delusional, Torch-head! That was the perfect chance for you two to say how you feel about each other!"
    yi "I can’t believe you came back to us with your tail between your legs!"

    hide hiro2_camp
    hide hiro2 sad2
    show hiro_camp at p4_1
    show hiro angry5 at p4_1
    voice audio.hiro_v_yoichi1
    hi "It’s not as easy as you think, Wolfboy! "

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p4_4
    show yoichi2 angry3 at p4_4
    voice audio.yoichi_v_whatever3
    yi "Ugh, whatever! You’ve been making one bad decision after the other from the start."

    show natsumi2 angry2 at p4_2
    voice audio.natsumi_v_sigh3
    n "C-Come on, guys… Let’s not spoil our appetite… Do we really want to spend our last few days here like this?"

    show hiro angry3 at p4_1
    voice audio.hiro_v_hmph2
    hi "This stupid Wolfboy started it! He’s always picking fights with me."

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p4_4
    show yoichi angry3 at p4_4
    voice audio.yoichi_v_what3
    yi "I’m only trying to tell you the truth!"
    yi "I’m just making sure you don’t make the same mistakes in the future."

    hide natsumi2_camp
    hide natsumi2 angry2
    show natsumi_camp at p4_2
    show natsumi compassion1 at p4_2
    voice audio.natsumi_v_aww1
    n "Aww~ Just goes to show you that Yoichi here really cares about you."

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p4_3
    show hunter laugh3 at p4_3
    voice audio.hunter_v_laugh2
    hu "Maybe you two should end up together instead?"

    show hiro panic1 at p4_1
    voice audio.hiro_v_panic1
    hi "Ew! No way! I wouldn’t last a day with this annoying guy!"

    hide yoichi_camp
    hide yoichi angry3
    show yoichi2_camp at p4_4
    show yoichi2 pout1 at p4_4
    yi "..."

    show yoichi2 angry1 at p4_4
    voice audio.yoichi_v_apology3
    yi "Same goes for me! I’m too good for you, anyways! Hmph!"

    show hiro_camp at p5_2
    show hiro panic1 at p5_2
    show natsumi_camp at p5_3
    show natsumi compassion1 at p5_3
    show hunter_camp at p5_4
    show hunter laugh3 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 angry1 at p5_5
    with move

    show keitaro_sleep at p5_1
    show keitaro relief1 at p5_1
    voice audio.keitaro_v_relief5a
    k "Fwah~ I’m back, guys! Did I miss anything?"

    show hunter talking2 at p5_4
    voice audio.hunter_v_disagree2
    hu "Not really, Keitaro. We were just chatting as usual!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_unsure1
    n "I guess it’s about time that we all head to bed as well! I’m sure Keitaro and Hiro are exhausted!"

    show hiro talking2 at p5_2
    voice audio.hiro_v_agree4c
    hi "Yeah! I was about to say that too!"

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_thinking5a
    k "I guess, it’s good night then?"

    voice audio.hiro_v_agree2a
    hi "Yup! Good night, everyone!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_night_to_day()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time = timeline_timenight

    jump day34_hirobe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
