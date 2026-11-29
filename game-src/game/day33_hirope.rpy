label day33_hirope:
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

    voice audio.keitaro_vsh13_line1
    k "Hiro! There you are!"

    hide hiro2_camp
    hide hiro2 sad1
    show hiro_camp at right2
    show hiro surprised1 at right2
    voice audio.hiro_v_keitaro1
    voice audio.hiro_vsh13_line1
    hi "K-Keitaro! W-What are you-"

    show keitaro worry1 at left2
    voice audio.keitaro_vsh13_line2
    k "I… came here as fast as I could…"

    voice audio.keitaro_vsh13_line3
    k "I really need to talk to you, Hiro!"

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

    voice audio.keitaro_vsh13_line12
    k "It hurts to know that we’ll be separated after the summer, but we both know that you need to be with your mom now more than ever… "

    show cg hiro9_8 with Dissolve(0.25)
    voice audio.hiro_vsh13_line9
    hi "That’s true, Keitaro… But that wasn’t the only reason…"

    voice audio.hiro_vsh13_line10
    hi "The truth is I really don’t want to leave you…"

    voice audio.hiro_vsh13_line11
    hi "I don’t want to be away from you again…"

    voice audio.hiro_vsh13_line12
    hi "I’m so sorry I kept this a secret… You know I only wanted to spend the best summer I could with you, with no distractions…!"

    voice audio.hiro_vsh13_line13
    hi "Especially since this may be the last time we get to be together like this…"

    voice audio.hiro_vsh13_line14
    hi "I haven’t even told you how I’ve felt about you from the start…"

    voice audio.hiro_vsh13_line15
    hi "I can’t let us leave without telling you that…"
    $ renpy.pause (1.0, hard=True)

    show cg hiro9_9 with Dissolve(0.25)
    voice audio.hiro_vsh13_line16
    hi "I…"
    $ renpy.pause (1.0, hard=True)
    play music autumn_racoon_slow loop

    show cg hiro9_10 with Dissolve(0.25)
    voice audio.hiro_vsh13_line17
    hi "…I love you, Keitaro!"

    show cg hiro9_11 with Dissolve(0.25)
    voice audio.hiro_vsh13_line18
    hi "I’ve loved you for a really long time…"

    voice audio.hiro_vsh13_line19
    hi "And not just as a friend, but as someone that I want to be with for the rest of my life..!"
    k "...!"

    voice audio.hiro_vsh13_line20
    hi "I wasn’t sure if you felt the same way for me… That’s why I need to know."

    show cg hiro9_12 with Dissolve(0.25)
    voice audio.hiro_vsh13_line21
    hi "W-What am I to you, Keitaro? Do you really just see me as your best friend?"

    voice audio.keitaro_vsh13_line13
    k "Hiro..."
    k "..."

    show cg hiro9_13 with Dissolve(0.25)
    $ renpy.pause (1.0, hard=True)
    voice audio.keitaro_vsh13_line14
    k "I’m sorry if I hurt you with how clueless I was before…"

    voice audio.keitaro_vsh13_line15
    k "I was confused… and I didn’t know exactly what I felt…"

    show cg hiro9_14 with Dissolve(0.25)
    voice audio.keitaro_vsh13_line16
    k "But when we saw each other again at camp after so long, I realized how much I had missed you."

    voice audio.keitaro_vsh13_line17
    k "As the days went by and we began spending more time together, I started to feel something change in me as well."

    voice audio.keitaro_vsh13_line18
    k "I’ve always wanted you around me, and I always try my hardest to keep a smile on your face."

    voice audio.keitaro_vsh13_line19
    k "I was so happy to be with you that I didn’t even realize how much my feelings had grown…"

    show cg hiro9_15 with Dissolve(0.25)
    voice audio.keitaro_vsh13_line20
    k "I got so used to being with you that I thought every feeling I had for you was friendship…"

    voice audio.keitaro_vsh13_line21
    k "But then when you told me that you liked me, I realized how selfish it was to not realize my own feelings, or even give you a proper answer."

    voice audio.keitaro_vsh13_line22
    k "I was so content with the way things were, but that wasn’t fair to you – or to us. We were both feeling so much more."

    voice audio.keitaro_vsh13_line23
    k "I was afraid that if I told you my feelings before I was ready, it would ruin the relationship we had… That’s what I’ve been so afraid of this whole time…"

    show cg hiro9_16 with Dissolve(0.25)
    voice audio.keitaro_vsh13_line24
    k "And now that I know that we’ll be separated soon… I’m just so disappointed in myself for not making up my mind before this..."

    voice audio.keitaro_vsh13_line25
    k "That’s why I won’t miss this chance to tell you that…"
    $ renpy.pause (1.0, hard=True)
    show cg hiro9_17 with Dissolve(0.25)
    voice audio.keitaro_vsh13_line26
    k "…I love you too, Hiro. More than you can imagine."

    show cg hiro9_18 with Dissolve(0.25)
    k "{i}(It was at this moment that I realized what I should have done a long time ago…){/i}"
    k "{i}(And that was to let Hiro know that I loved him with all my heart, that he never had to worry about my feelings ever again.){/i}"

    show cg hiro9_19 with Dissolve(0.25)
    k "{i}(Having Hiro’s lips on mine, knowing how much we felt for each other, everything just felt so right.){/i}"
    k "{i}(We knew from now on nothing could ever tear us apart.){/i}"

    show cg hiro9_20 with Dissolve(0.25)
    voice audio.hiro_vsh13_line22
    hi "This whole time, I've been hesitating, afraid to tell you how I really feel... "

    voice audio.hiro_vsh13_line23
    hi "I never thought that I’d hear the same words from you..."

    show cg hiro9_21 with Dissolve(0.25)
    voice audio.hiro_vsh13_line24
    hi "I'm so happy to know that you love me too, Keitaro!"

    scene cg white with dissolve
    k "{i}As Hiro and I embraced, we both realized how much we wanted each other, and how different this was from every time before…{/i}"
    k "{i}There was more passion behind our lips than there had ever been - it was like I could feel how much Hiro really loved me.{/i}"
    k "{i}I wanted to show him I loved him as much as he did me!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music seagaze loop

    jump day33_hiro_11p

label day33_hirosxpe:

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

    scene bg_pier_night with fade
    $ location = location_pier
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro_camp at left3
    show keitaro relief1 at left3
    show hiro_camp at right3
    show hiro relief3 at right3
    voice audio.hiro_v_relief4
    hi "That was the most beautiful sunset I’ve ever seen in my life…"
    hi "I’m so glad I got to spend it with you, Keitaro."

    hide hiro_camp
    hide hiro relief3
    show hiro2_camp at right3
    show hiro2 sigh3 at right3
    voice audio.hiro_v_sigh1
    hi "*sigh* Now, I really, really don’t want to leave you…."
    hi "Time flew by so fast, huh? We only have two days left and summer camp will be over…"

    hide keitaro_camp
    hide keitaro relief1
    show keitaro2_camp at left3
    show keitaro2 compassion3 at left3
    voice audio.keitaro_v_well2
    k "We really can’t do anything about that, Hiro… Let’s just make the most of the time we have left."
    k "And why do you keep saying that we’re not gonna see each other anymore? I mean, I’m sure I’ll find a way to visit you and your mom in the capital!"

    show hiro2 sad2 at right3
    voice audio.hiro_v_agree4b
    hi "I know… But it’s going to be a lot different compared to what we have right now… Spending our every day with each other…"
    hi "I guess we really can’t get everything we want, huh?"

    show keitaro2 sad2 at left3
    voice audio.keitaro_v_apology2
    k "I’m really sorry, Hiro…"

    show hiro2 sad4 at right3
    voice audio.hiro_v_keitaro10
    hi "It’s not your fault, Keitaro. It’s just that I can’t help but feel sad when I think about the future…"

    show hiro2 compassion2 at right3
    voice audio.hiro_v_thinking3a
    hi "But in the end, I'm really grateful that I was able to tell you how I feel."
    hi "I was even able to make my wish come true… I got to spend my whole summer with you!"

    show hiro2 confused1 at right3
    voice audio.hiro_v_sooo3
    hi "So I guess I really have nothing left to complain about… especially since I knew this was going to happen…"
    hi "I just wish my mom could get better soon… then we can be together again, just like the way we are now…"

    play music greatest_memories_sad loop
    show cg_fade at truecenter
    show fx_hiro10 at fx_pos with Dissolve(0.25)

    voice audio.keitaro_vsh14_line1
    k "Hiro, look! A shooting star!"

    voice audio.keitaro_vsh14_line2
    k "It passed by right after you made your wish!"

    voice audio.keitaro_vsh14_line3
    k "Maybe that’s a good sign!"

    voice audio.hiro_vsh14_line1
    hi "Haha! Maybe it is! It would be amazing if it worked… then we wouldn’t have to leave each other!"

    voice audio.keitaro_vsh14_line4
    k "Hehe! Maybe if I make the same wish, it’ll double the chances!"

    voice audio.hiro_vsh14_line2
    hi "You totally should, Keitaro! But hurry! The star’s almost gone!"

    voice audio.keitaro_vsh14_line5
    k "I wish for Hiro’s mom to get better… and for the two of us to be together forever!"

    hide cg_fade
    hide fx_hiro10
    with dissolve

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left3
    show keitaro talking1 at left3
    voice audio.keitaro_v_agree4b
    k "There we go!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at right3
    show hiro laugh1 at right3
    voice audio.hiro_v_laugh1
    hi "Hahaha! You made two wishes at once on the same shooting star!"

    show hiro grin1 at right3
    hi "I really hope they both come true!"

    show keitaro compassion3 at left3
    voice audio.keitaro_v_aww1
    k "I’ll do anything to be with you like this again, Hiro. I promise you!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_night_to_day()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    jump day34_hirope
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
