label day32_taigabe:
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
    voice audio.keitaro_vst16_line21
    k "Is… there any way for me to fix this, Taiga…?"

    voice audio.keitaro_vst16_line22
    k "Camp is almost over… Are we really going to end things this way?"

    show cg taiga9_11 with Dissolve(0.25)
    voice audio.taiga_vst16_line23
    t "How am I supposed to know, Keitaro….?"

    voice audio.taiga_vst16_line24
    t "I can’t understand why you would even do this to me in the first place…"

    voice audio.taiga_vst16_line25
    t "Because I couldn’t accept all the things that happened to me, I tried to hide my past from everyone, including myself..."

    voice audio.taiga_vst16_line26
    t "And to find out that you kept digging it up behind my back... It makes me feel like everything between us was just a lie..."

    show cg taiga9_12 with Dissolve(0.25)
    voice audio.keitaro_vst16_line23
    k "T-That’s not true, Taiga…!"

    voice audio.taiga_vst16_line27
    t "Then tell me, Keitaro! Why did you stay by my side this whole time…?!"

    show cg taiga9_13 with Dissolve(0.25)
    k "...!"

    voice audio.taiga_vst16_line28
    t "Everything that we shared here… What did all of it mean to you…?"

    show cg taiga9_14 with Dissolve(0.25)
    voice audio.keitaro_vst16_line24
    k "A-All I want now is to go back to how things were between us… Before all of this happened…"

    voice audio.taiga_vst16_line29
    t "That’s such a selfish thing to ask, Keitaro…"

    voice audio.taiga_vst16_line30
    t "Do you really think we can pretend like nothing happened? You'll just keep doubting me from now on..."

    voice audio.keitaro_vst16_line25
    k "What else can I do, Taiga…? You couldn't trust me before either, and you still can't right now..."

    voice audio.keitaro_vst16_line26
    k "I don’t know what the future holds for us if we stop believing in each other…"

    show cg taiga9_15 with Dissolve(0.25)
    t "..."
    k "..."

    show cg taiga9_16 with Dissolve(0.25)
    voice audio.taiga_vst16_line31
    t "You’re right… It looks like we can’t trust each other after all…"

    voice audio.taiga_vst16_line32
    t "I hoped that if we talked again we could fix this, but I guess I was wrong…"
    k "..."

    voice audio.taiga_vst16_line33
    t "I don’t think there’s anything else left to say…"

    show cg taiga9_17 with Dissolve(0.25)
    voice audio.keitaro_vst16_line27
    k "I… understand, Taiga."

    voice audio.keitaro_vst16_line28
    k "I’m sorry again for what I did… I really regret hurting you like this… "
    t "..."

    show cg taiga9_18 with Dissolve(0.25)
    voice audio.taiga_vst16_line34
    t "I’m sorry, Keitaro, but… I need to be alone right now."

    voice audio.keitaro_vst16_line29
    k "I’ll… respect your decision, Taiga."

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro2_camp at left2
    show keitaro2 worry2 at left2
    show taiga2_camp at right2
    show taiga2 sad1 at right2
    $ renpy.pause (1.0, hard=True)

    hide keitaro2_camp
    hide keitaro2 worry2
    with dissolve

    show taiga2_camp at center
    show taiga2 angry3 at center
    with move

    voice audio.taiga_v_angry3b
    t "I’m so stupid…"

    show taiga2 sad4 at center

    t "I can't believe I thought we had more than this, Keitaro..."

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}In the end, the only thing I could do was turn my back and hear Taiga cry as I walked away…{/i}"
    k "{i}I really wish we would’ve been more honest with each other from the start, but I guess it’s too late now…{/i}"
    k "{i}I’ve really broken his trust… {/i}"
    k "{i}But a part of me thinks that there was something else I could’ve said…{/i}"
    k "{i}What was it that I missed…? What went wrong…?{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_cabin_taiga_night lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music winter_wolf_slow loop

    show lee_camp at left2
    show lee sad1 at left2
    show eduard_camp at right2
    show eduard sad3 at right2
    $ renpy.pause (1.0, hard=True)

    show lee_camp at left
    show lee sad1 at left
    show eduard_camp at center
    show eduard worry1 at center
    with move

    show keitaro2_camp at right
    show keitaro2 sad1 at right
    with dissolve

    voice audio.eduard_v_keitaro1
    e "Oh, Keitaro! You’re back…!"

    show lee thinking1 at left
    voice audio.lee_v_thinking2b
    l "W-Where is Taiga? We thought he’d return with you…?"
    k "..."

    show keitaro2 sigh1 at right
    voice audio.keitaro_v_apology2
    k "I’m sorry, guys… Things didn’t end well…"

    show keitaro2 sad2 at right
    k "I didn’t know what to say to him… He wanted to be alone. "

    show eduard worry2 at center
    voice audio.eduard_v_scared1
    e "Oh no…"

    show lee sigh2 at left
    voice audio.lee_v_sigh2
    l "Then there is really not much we can do at this point…"

    show eduard sad4 at center
    voice audio.eduard_v_keitaro5
    e "I’m sorry, Keitaro… I wish there was something we could’ve done to help you two…"

    show keitaro2 sigh3 at right
    voice audio.keitaro_v_sigh4
    k "It’s really my fault… I shouldn’t have betrayed him like that…"

    show lee shy1 at left
    voice audio.lee_v_conjunction2a
    l "We understand you had your reasons, and it’s a good step forward that you’ve acknowledge your mistake, but…"
    l "It might be best right now for you and Taiga to give each other time and space to process everything…"

    show keitaro2 sad1 at right
    k "..."

    show eduard sad1 at center
    voice audio.eduard_v_thinking1a
    e "If it makes you feel any better, we’re here for you… You’re our friend too…"

    show keitaro2 worry1 at right
    voice audio.keitaro_v_gratitude3b
    k "Thank you, guys…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Even though Eduard and Lee tried to comfort me, I couldn’t help but feel disappointed in myself…{/i}"
    k "{i}I went to bed feeling anxious, wondering how Taiga and I would be for the rest of camp…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day33_taigabe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
