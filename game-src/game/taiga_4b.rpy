label day17_taiga_4b:
    k "{i}I leaned closer to hold Taiga’s face, then-{/i}"

    scene cg taiga6b_1 with fade
    play music greatest_memories_musicbox loop
    k "{i}(All of a sudden I found myself on Taiga's lips.){/i}"
    k "{i}(I don’t know what came over me… but it was what I honestly felt.){/i}"

    show cg taiga6b_2 with Dissolve(0.25)
    k "{i}(Just from hearing him say my name that way, I knew exactly what he wanted to tell me…){/i}"
    k "{i}(Now everything I’ve done for the past weeks finally made sense…){/i}"
    k "{i}(I used to think I only wanted to help and understand Taiga… but I was feeling so much more.){/i}"

    scene cg black with fade
    k "{i}As we continued to kiss, we slowly took off each other’s clothes, caressing each other intimately…{/i}"
    k "{i}When we started to feel a little cold, Taiga took me by the hand, dipping both of our naked bodies into the warm pool beside us…{/i}"

    scene sx taiga4b_1 with fade
    voice audio.keitaro_vsxt4b_line1
    k "Mmmh…"
    k "{i}(I held Taiga close in my arms, continuing to kiss him as soon as we entered the water…){/i}"
    k "{i}(His cheeks were so warm and gentle in my hands, in total contrast to his tough body that was gently touching my skin…){/i}"
    k "{i}(Taiga couldn’t help but hold me back, trying to feel me even closer against him…){/i}"

    show sx taiga4b_2 with Dissolve(0.25)
    voice audio.taiga_vsxt4b_line1
    t "M-Mmm…!"
    k "{i}(I slid my tongue into Taiga’s mouth, caressing his lips softly as I entered…){/i}"

    show sx taiga4b_3 with Dissolve(0.25)
    voice audio.taiga_vsxt4a_line1
    t "Mmmhh…"
    k "{i}(Our eyes met, and I could tell Taiga knew what I felt as he looked at me with those burning red eyes...){/i}"
    k "{i}(Standing in this pool under the moonlight, as the waterfall crashed around us, felt more romantic than anything I could imagine…){/i}"

    show sx taiga4b_4 with Dissolve(0.25)
    voice audio.taiga_vsxt4b_line2
    t "Aahh…!"
    k "{i}(Taiga began to swirl his tongue along with mine… He wanted to let me know how much he felt too…){/i}"

    show sx taiga4b_5 with Dissolve(0.25)
    voice audio.keitaro_vsxt4b_line2
    k "Mmmhh…!"
    k "{i}(I locked my lips, refusing to let Taiga go…){/i}"
    k "{i}(Our breaths steamed out of our noses, the hot puffs of air gathering around our faces as we both let ourselves get carried away by the moment…){/i}"

    show sx taiga4b_6 with Dissolve(0.25)
    voice audio.keitaro_vsxt4b_line3
    k "Haaahhh…"

    voice audio.taiga_vsxt4b_line3
    t "A-Aaah…!"
    k "{i}(I opened my mouth wide, smothering Taiga’s tongue a little wilder than before…){/i}"
    k "{i}(The mood of the moment shifted, as Taiga and I began to lust for each other while we continued to make out…){/i}"

    show sx taiga4b_7 with Dissolve(0.25)
    voice audio.taiga_vsxt4b_line4
    t "Haaa… Haah…!"
    k "{i}(I felt his hands clutch onto my wrist tighter as I tried to push myself closer… I began to feel every edge and curve of his lean body against my skin…){/i}"
    k "{i}(A little below, his thin, damp bush tickled me as it rubbed against my crotch…){/i}"

    show sx taiga4b_8 with Dissolve(0.25)
    voice audio.keitaro_vsxt4b_line4
    k "Mmm…! Mmhh…!"
    k "{i}(Our tongues entwined in between our kisses… I could feel Taiga’s warmth coursing throughout my body, like a fire burning passionately…){/i}"
    k "{i}(I never thought I’d feel Taiga’s affection like this… I didn’t want the moment to ever end…){/i}"

    show sx taiga4b_9 with Dissolve(0.25)
    voice audio.keitaro_vsxt4b_line5
    k "I want you, Taiga…"

    voice audio.taiga_vsxt4b_line5
    t "Haahh… K-Keitaro…"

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
    jump day17_taiga_5b
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
