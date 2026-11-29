label day17_taiga_4a:
    k "{i}Taiga leaned closer to hold my face, then-{/i}"

    scene cg taiga6a_1 with fade
    play music greatest_memories_musicbox loop
    k "{i}(All of a sudden, I found Taiga’s lips on mine…){/i}"

    show cg taiga6a_2 with Dissolve(0.25)
    k "{i}(He didn’t even say anything, but I knew exactly what he was trying to tell me as we kissed…){/i}"
    k "{i}(Now everything I’ve done for the past weeks finally made sense…){/i}"
    k "{i}(I used to think I only wanted to help and understand Taiga… but I was feeling so much more.){/i}"

    scene cg black with fade
    k "{i}As we continued to kiss, we slowly took off each other’s clothes, caressing each other intimately…{/i}"
    k "{i}When we started to feel a little cold, Taiga took me by the hand, dipping both of our naked bodies into the warm pool beside us…{/i}"

    scene sx taiga4a_1 with fade
    voice audio.taiga_vsxt4a_line1
    t "Mmmh…"
    k "{i}(Taiga held me close in his arms, continuing to kiss me as soon as we entered the water…){/i}"
    k "{i}(His hands were so warm and gentle on my cheeks, in total contrast to his tough body that was gently touching my skin…){/i}"
    k "{i}(I couldn’t help but hold him back, trying to feel him even closer against me…){/i}"

    show sx taiga4a_2 with Dissolve(0.25)
    voice audio.keitaro_vsxt4a_line1
    k "M-Mmm…!"
    k "{i}(Suddenly, I felt Taiga’s tongue slide into my mouth, caressing my lips softly with it…){/i}"

    show sx taiga4a_3 with Dissolve(0.25)
    voice audio.taiga_vsxt4a_line2
    t "Mmmhh…"
    k "{i}(Our eyes met, and I knew he was trying to tell me something just from the look in his burning red eyes…){/i}"
    k "{i}(Standing in this pool under the moonlight, as the waterfall crashed around us, felt more romantic than anything I could imagine…){/i}"

    show sx taiga4a_4 with Dissolve(0.25)
    voice audio.keitaro_vsxt4a_line2
    k "Aahh…!"
    k "{i}(I began to swirl my tongue along with Taiga’s… I wanted to let him know how much I felt too…){/i}"

    show sx taiga4a_5 with Dissolve(0.25)
    voice audio.taiga_vsxt4a_line3
    t "Mmmhh…!"
    k "{i}(Taiga locked his lips, refusing to let me go…){/i}"
    k "{i}(Our breaths steamed out of our noses, the hot puffs of air gathering around our faces as we both let ourselves get carried away by the moment…){/i}"

    show sx taiga4a_6 with Dissolve(0.25)
    voice audio.taiga_vsxt4a_line4
    t "Haaahhh…"

    voice audio.keitaro_vsxt4a_line3
    k "A-Aaah…!"
    k "{i}(All of a sudden, Taiga opened his mouth wide, smothering my tongue a little wilder than before…){/i}"
    k "{i}(The mood of the moment shifted, turning lustful as we continued to make out…){/i}"

    show sx taiga4a_7 with Dissolve(0.25)
    voice audio.keitaro_vsxt4a_line4
    k "Haaa… Haah…!"
    k "{i}(I felt his arms clutching onto my back tighter, trying to pull me in closer… I began to feel every edge and curve of his lean body against my skin…){/i}"
    k "{i}(A little below, his thin, damp bush tickled me as it rubbed against my crotch…){/i}"

    show sx taiga4a_8 with Dissolve(0.25)
    voice audio.taiga_vsxt4a_line5
    t "Mmm…! Mmhh…!"
    k "{i}(Our tongues entwined in between our kisses… I could feel Taiga’s warmth coursing throughout my body, like a fire burning passionately…){/i}"
    k "{i}(I never thought I’d feel Taiga’s affection like this… I didn’t want the moment to ever end…){/i}"

    show sx taiga4a_9 with Dissolve(0.25)
    voice audio.taiga_vsxt4a_line6
    t "I want you, Keitaro…"

    voice audio.keitaro_vsxt4a_line5
    k "Haahh… T-Taiga…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music seagaze loop
    $ renpy.pause (4.0, hard=True)

    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    jump day17_taiga_5a
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
