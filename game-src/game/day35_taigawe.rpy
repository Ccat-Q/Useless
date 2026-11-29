label day35_taigawe:
    $ day = timeline_day35
    $ day_num = "Day 35"
    $ time = timeline_timeday
    $ location = location_entrance
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}Ever since our talk at the pier, Taiga and I have been a little distant from each other... {/i}"
    k "{i}A few days have passed and the time came for me and the other campers to leave Camp Buddy…{/i}"

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music red_tiger_slow loop
    play bgsound birds loop

    show keitaro2_casual at center
    show keitaro2 sigh3 at center
    voice audio.keitaro_v_sigh4
    k "This is really it, huh…?"
    k "Almost everyone has left the camp already…"

    show keitaro2 sad3 at center
    voice audio.keitaro_v_mnn1a
    k "I never thought my summer would end like this… It’s really sad…"
    k "I wish Taiga and I didn’t have to leave each other like this."

    show keitaro2_casual at right
    show keitaro2 sad1 at right
    with move

    show taiga2_casual at left
    show taiga2 sad1 at left
    with dissolve

    t "..."

    hide keitaro2_casual
    hide keitaro2 sad1
    show keitaro_casual at right
    show keitaro worry2 at right
    k "...!"

    show taiga2_casual at left2
    show taiga2 sad1 at left2
    show keitaro_casual at right2
    show keitaro worry1 at right2
    with move

    hide keitaro_casual
    hide keitaro worry1
    show keitaro2_casual at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_taiga6
    k "T-Taiga…"
    k "I-Is it okay if we talk a little… at least before you leave?"

    show taiga2 sad3 at left2
    voice audio.taiga2_v_confused1a
    t "What is there left to talk about, Keitaro…?"

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_aah2
    k "I… I just want to know… Are we going to see each other after this?"

    show taiga2 worry4 at left2
    voice audio.taiga2_v_unsure1c
    t "I… don’t know… "
    t "I might take a break from camp for a while…"

    show taiga2 worry1 at left2
    voice audio.taiga2_v_conjunction1c
    t "There’s some stuff from the past that I need to fix."
    t "…And I have to be honest with myself this time…"

    show taiga2 sad3 at left2
    voice audio.taiga2_v_apology1c
    t "I… I’m really sorry, Keitaro…"
    t "But… thank you… for bearing with me."

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_agree4d
    k "It’s alright… I understand…."
    k "And I’m sorry too… for what I did…"

    show taiga2 sad1 at left2
    t "..."

    play sound busdoor
    show taiga2 talking2 at left2
    voice audio.taiga2_v_surprised2b
    t "Ah… There’s my ride."

    show taiga2 sad3 at left2
    voice audio.taiga2_v_keitaro1c
    t "Well… I guess this is goodbye, Keitaro."

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_taiga7
    k "G-Goodbye, Taiga."

    hide taiga2_casual
    hide taiga2 sad3
    with dissolve

    show keitaro2 sad1 at right2
    k "..."

    show keitaro2 sigh1 at right2
    voice audio.keitaro_v_sigh4
    k "I guess there was nothing else I could do to change your mind, Taiga..."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}All the time I spent here in Camp Buddy, I made plenty of wonderful memories, especially with Taiga.{/i}"
    k "{i}And to feel like everything ended with this… My heart was filled with nothing but sadness…{/i}"
    scene cg white with dissolve
    $ renpy.movie_cutscene("images/Credits Camp Buddy Resized.webm")
    $ renpy.pause (3.0, hard=True)
    k "{i}Almost a year has passed, and it’s almost time for summer vacation again…{/i}"
    k "{i}I received mail from Camp Buddy right after the school semester ended, inviting me to join again this summer.{/i}"
    k "{i}My friends urged me to join, so I decided to accept the offer.{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}As soon as I arrived at camp, I immediately looked for Taiga only to find out that he didn’t attend this term…{/i}"
    k "{i}None of my friends had heard anything from him either…{/i}"
    k "{i}Although, Scoutmaster Yoshi did tell me that he had seen him with Kieran one time in the capital…{/i}"
    k "{i}I’m happy for Taiga, but… it pains me to think that I wasn’t the one to fill the hole in his heart…{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}Taiga… I’m sorry that I wasn’t enough for you. {/i}"
    k "{i}Moving on will be hard… My affection for you only grew during our time together at Camp Buddy.{/i}"
    k "{i}But I guess… You were just the greatest memory I will someday forget… {/i}"

    $ persistent.routes_completed.append("taiga")
    $ renpy.save_persistent()


    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    show screen gameover_screen with dissolve
    $ renpy.pause (5.0, hard=True)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
