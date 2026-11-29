label day33_hirowe:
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
    k "Hiro! There you are!"

    hide hiro2_camp
    hide hiro2 sad1
    show hiro_camp at right2
    show hiro surprised1 at right2
    voice audio.hiro_v_keitaro1
    hi "K-Keitaro! W-What are you-"

    show keitaro sad5 at left2
    voice audio.keitaro_v_hiro7
    k "H-Hiro… Please tell me the truth…"
    k "A-Are…. Are you really going to leave for the capital after camp?"

    show hiro panic2 at right2
    voice audio.hiro_v_panic1
    hi "W-What?! Who told you that...?!"

    show keitaro angry1 at left2
    voice audio.keitaro_v_surprised8
    k "Nobody told me! I… I just figured it out by myself…"

    hide hiro_camp
    hide hiro panic2
    show hiro2_camp at right2
    show hiro2 shy2 at right2
    voice audio.hiro_v_thinking1
    hi "I… U-Uh…"

    show keitaro confused3 at left2
    voice audio.keitaro_v_well1
    k "Well? Say something…"

    show hiro2 sad1 at right2
    hi "..."

    $ renpy.pause (2.0, hard=True)
    show hiro2 sad2 at right2

    hi "Yes… I-I’ll be moving to the capital with my mom after the summer…"
    hi "I really was going to tell you! I swear! I just… couldn’t find the right time…"

    show keitaro worry3 at left2
    voice audio.keitaro_v_hiro7
    k "Hiro… Why didn’t you tell me sooner? Don’t you trust me?"
    k "If you had only let me know sooner, maybe we could’ve done something about it…"

    show keitaro sad2 at left2
    voice audio.keitaro_v_thinking5a
    k "I don’t understand… Why didn’t you tell me the truth?"

    show hiro2 sigh3 at right2
    voice audio.hiro_v_sigh1
    hi "I was so afraid that, if you knew I was leaving, it would only ruin our time together…"
    hi "I also didn’t want to admit… that I might never see you again…"

    hide keitaro_camp
    hide keitaro sad2
    show keitaro2_camp at left2
    show keitaro2 sad5 at left2
    voice audio.keitaro_v_sigh3
    k "It all makes sense now… This must be why you were acting so desperate from the start."

    show hiro2 sad2 at right2
    voice audio.hiro_v_apology2
    hi "I’m so sorry I kept this a secret… But you know it’s only because I wanted to spend the best summer I could with you!"

    show hiro2 sad5 at right2
    voice audio.hiro_v_thinking3a
    hi "I thought that I should at least have one last great memory with you before we separated for good…"
    hi "That’s the reason why I asked you to come here with me…"

    hide keitaro2_camp
    hide keitaro2 sad5
    show keitaro_camp at left2
    show keitaro sad1 at left2
    k "..."

    show keitaro angry2 at left2
    voice audio.keitaro_v_hmph1
    k "What’s the point of everything we did together if you were just going to leave me in the end…?"
    k "You kept telling me that you wanted to be more than just friends… "

    hide keitaro_camp
    hide keitaro angry2
    show keitaro2_camp at left2
    show keitaro2 sigh3 at left2
    voice audio.keitaro_v_sigh5
    k "I really thought you meant it too…"

    hide hiro2_camp
    hide hiro2 sad5
    show hiro_camp at right2
    show hiro panic1 at right2
    voice audio.hiro_v_but1b
    hi "I… I do…! B-But…"
    hi "I… I was so afraid that you wouldn’t understand what I felt… I didn’t want to lose you!"

    show keitaro2 sad1 at left2
    k "..."

    hide hiro_camp
    hide hiro panic1
    show hiro2_camp at right2
    show hiro2 confused1 at right2
    voice audio.hiro_v_keitaro11
    hi "A-Are you mad at me, Keitaro…?"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_disagree3a
    k "I-I’m not…"
    k "You know I can’t be mad at you for something like that…"

    show keitaro2 sad5 at left2
    voice audio.keitaro_v_but1
    k "But I’m just disappointed that you hid something so big from me for so long…"
    k "I honestly thought that we were connecting better than ever… I kept giving you all of my attention to make up for all the time I was busy before camp…"

    show keitaro2 shy1 at left2
    voice audio.keitaro_v_thinking5a
    k "Now you’re just gonna leave me hanging? "
    k "Are you just trying to get even with me?"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at right2
    show hiro worry1 at right2
    voice audio.hiro_v_disagree1
    hi "N-No, Keitaro! I wouldn’t do something like that, especially to you…!"
    hi "I’m your best friend, right?!"

    hide keitaro2_camp
    hide keitaro2 shy1
    show keitaro_camp at left2
    show keitaro surprised2 at left2
    k "...!"

    hide keitaro_camp
    hide keitaro surprised2
    show keitaro2_camp at left2
    show keitaro2 sigh3 at left2
    voice audio.keitaro_v_agree4d
    k "…Of course."
    k "I’m sorry… I just got carried away…"

    hide hiro_camp
    hide hiro worry1
    show hiro2_camp at right2
    show hiro2 sad2 at right2
    voice audio.hiro_v_agree3d
    hi "I understand, Keitaro…"

    show hiro2 sad6 at right2
    voice audio.hiro_v_ugh1
    hi "I’ve been so selfish this whole time… I even made you promise to visit me and my mom after the camp despite knowing we were gonna be separated…"
    hi "We both know that the capital is a long way from our hometown, and you’ll be so busy with school once camp is over…"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_well2
    k "W-Well… We can still send messages, call each other… "
    k "And I’m sure this isn’t going to be last time we’ll see each other either! We’ll find a way somehow!"

    show hiro2 talking2 at right2
    voice audio.hiro_v_agree3b
    hi "I see…"
    show hiro2 sad1 at right2
    k "..."

    $ renpy.pause (2.0, hard=True)
    show keitaro2 sigh4 at left2
    k "{i}(Best friends…){/i}"
    k "{i}(I was so certain Hiro felt something more for me than just that, especially after everything we’d been through…){/i}"
    k "{i}(But then when I heard those words from him… I was mistaken all along…){/i}"

    show keitaro2 sad3 at left2
    k "{i}(When I looked at him, I could see the regret in his eyes…){/i}"
    k "{i}(I wanted to say something, hoping things would be better between us before we separate, but I was too afraid…){/i}"

    show keitaro2 sad5 at left2
    k "{i}(Maybe Hiro and I were just meant to be friends…){/i}"
    k "{i}(I guess… this is what I get for making him wait for too long…){/i}"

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
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop


    show keitaro2_camp at left2
    show keitaro2 sad1 at left2
    show hiro2_camp at right2
    show hiro2 sad1 at right2
    hi "..."
    k "..."

    show keitaro2_camp at p5_1
    show keitaro2 sad1 at p5_1
    show hiro2_camp at p5_2
    show hiro2 sad1 at p5_2
    with move

    show natsumi_camp at p5_3
    show natsumi talking4 at p5_3
    show hunter_camp at p5_4
    show hunter worry1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve


    n "Keitaro! Hiro! "

    show hunter talking2 at p5_4
    voice audio.hunter_v_suspicious2
    hu "We were so worried about you two… How did your talk go?"
    hi "..."
    k "..."

    show yoichi2 talking3 at p5_5
    voice audio.yoichi_v_thinking1
    yi "Guessing by that response, it went pretty bad, huh?"

    show natsumi worry2 at p5_3
    voice audio.natsumi_v_worry4b
    n "Oh no… Don’t tell me you two had a fight…?"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at p5_1
    show keitaro panic2 at p5_1
    k "A-Ah! No, Natsumi…! Not at all…!"

    show hiro2 sad2 at p5_2
    voice audio.hiro_v_agree4a
    hi "Keitaro is right… We’re fine… "

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed1
    yi "Come on. You’re not fooling anybody."

    show hiro2 confused1 at p5_2
    voice audio.hiro_v_thinking2a
    hi "Umm…"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_5
    show yoichi angry3 at p5_5
    voice audio.yoichi_v_apology3
    yi "Would you two get over your drama already? We only have a day left before camp’s over, so don’t spoil the fun for everyone else!"

    show natsumi talking4 at p5_3
    voice audio.natsumi_v_agree3a
    n "Y-Yeah! Imagine all the fun we can still have together!"

    show hunter worry1 at p5_4
    voice audio.hunter_v_agree1c
    hu "That’s right. So, please cheer up, you two!"

    show hiro2 compassion2 at p5_2
    voice audio.hiro_v_gratitude2
    hi "T-Thanks, everyone..."

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_thinking1
    n "Now, how about we get some rest? I’m sure you two are already exhausted!"

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_agree5b
    k "R-Right… Good night, everyone!"

    hide keitaro_camp
    hide keitaro talking2
    with dissolve

    show hiro2 sad1 at p5_2
    hi "..."

    hide hiro2_camp
    hide hiro2 sad1
    with dissolve

    show natsumi_camp at left
    show natsumi talking2 at left
    show hunter_camp at center
    show hunter worry1 at center
    show yoichi_camp at right
    show yoichi angry3 at right
    with move

    hide hunter_camp
    hide hunter worry1
    show hunter2_camp at center
    show hunter2 sad2 at center

    hu "I-I’m really worried about those two…"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at left
    show natsumi2 sad5 at left
    voice audio.natsumi_v_thinking1
    n "Was Keitaro that disappointed by how Hiro said his goodbye?"

    hide yoichi_camp
    hide yoichi angry3
    show yoichi2_camp at right
    show yoichi2 talking4 at right
    voice audio.yoichi_v_disagree2
    yi "I doubt it’s just that. Keitaro had already slowly realized Hiro’s feelings for him."
    yi "And to think that Hiro would just drop him like that… it’s freaking stupid."

    show yoichi2 talking3 at right
    voice audio.yoichi_v_thinking1
    yi "Both of them made mistakes, and they probably settled them in their talk."
    yi "But meh! Just give those two some time to cool down, and I’m sure they’ll be fine!"

    hide natsumi2_camp
    hide natsumi2 sad5
    show natsumi_camp at left
    show natsumi sad2 at left
    voice audio.natsumi_v_yoichi5
    n "Y-Yoichi… "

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

    jump day35_hirowe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
