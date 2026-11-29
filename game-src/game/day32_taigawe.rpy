label day32_taigawe:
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
    t "..."

    show keitaro2 worry3 at right2
    voice audio.keitaro_v_rush3c
    k "Can we please talk about what happened...?"
    k "I don’t want to end the term like this…"

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_aah2
    k "What about everything we’ve been through…?"

    show taiga2 sigh2 at left2
    voice audio.taiga_v_sigh1
    t "*sigh* "
    t "Keitaro, look..."

    show taiga2 worry1 at left2
    voice audio.taiga_v_i1
    t "I’m really confused right now... "
    t "When Kieran confessed to me yesterday... I was so sure of my answer to him..."

    show taiga2 worry3 at left2
    voice audio.taiga_v_worry2d
    t "But... as soon as it was over, I began to feel something that I couldn’t explain…"
    t "I was so sure that I'd moved on from him and everything in my past... so what's this feeling in my chest that's making me so anxious?"
    t "In the back of my head, I kept telling myself that I did the right thing and trusted my decision."

    show taiga2 tired2 at left2
    voice audio.taiga_v_annoyed2a
    t "And then I found out that you did something like this to me…"
    t "It really hurts... "

    show keitaro2 sad1 at right2
    k "..."

    show keitaro2 sad5 at right2
    voice audio.keitaro_v_thinking1
    k "Is… there any way for me to fix this, Taiga…?"

    show taiga2 sad2 at left2
    voice audio.taiga2_v_confused1a
    t "How am I supposed to know, Keitaro….?"
    t "I can’t understand why you would even do this to me in the first place…"

    show taiga2 sad6 at left2
    voice audio.taiga2_v_sad2a
    t "Because I couldn’t accept all the things that happened to me, I tried to hide my past from everyone, including myself... "
    t "And to find out that you kept digging it up behind my back... It makes me feel like everything between us was just a lie..."

    hide keitaro2_camp
    hide keitaro2 sad5
    show keitaro_camp at right2
    show keitaro worry3 at right2
    voice audio.keitaro_v_denial7b1
    k "T-That’s not true, Taiga…!"

    show taiga2 sad2 at left2
    voice audio.taiga2_v_apology1b
    t "I’m really sorry, Keitaro… But now I feel like I made the wrong choice…"

    show keitaro worry2 at right2
    k "...!"

    show taiga2 sad4 at left2
    voice audio.taiga_v_i3
    t "I can’t shake this feeling in my heart… "

    hide keitaro_camp
    hide keitaro worry2
    show keitaro2_camp at right2
    show keitaro2 sad2 at right2
    voice audio.keitaro_v_taiga7
    k "Taiga… Do you… still have feelings for Kieran…?"

    show taiga2 worry3 at left2
    voice audio.taiga2_v_unsure1a
    t "I-I don’t know, Keitaro…"
    t "Some things are meant to be buried in the past and I tried my best to forget about it…"

    show taiga2 worry4 at left2
    voice audio.taiga_v_worry2b
    t "But when Kieran showed up… everything just came back… "
    t "It just proves that… just like Kieran, I wasn’t able to move on…"
    t "It made me realize why I was so broken and filled with hate before… "
    t "But… you came along and distracted me from all of it…"

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_isee2
    k "I… see…"
    k "If… that’s how you truly feel, Taiga… I… apologize… "

    show keitaro2 sigh2 at right2
    voice audio.keitaro_v_sigh4
    k "I just wish… I had known sooner…"

    show taiga2 sad6 at left2
    voice audio.taiga_v_apology2a
    t "I’m sorry, Keitaro, but… I need to be alone right now."

    show keitaro2 sad6 at right2
    voice audio.keitaro_v_agree5c
    k "I’ll… respect your decision, Taiga."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}In the end, the only thing I could do was turn my back and hear Taiga cry as I walked away…{/i}"
    k "{i}I can’t believe that, all this time… I was just a distraction to him…{/i}"
    k "{i}Deep inside, I was hoping that there was much more between us… but I guess that wasn’t possible from the start…{/i}"
    k "{i}I guess… we failed to be honest with each other after all…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day35_taigawe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
