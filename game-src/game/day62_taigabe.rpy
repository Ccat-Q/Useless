label day62_taigabe:
    $ day = timeline_day62
    $ day_num = "Day 62"
    $ time = timeline_timeday
    $ location = location_keitaroroom
    show screen location
    show screen timeline
    show screen quick_menu
    emp "A month later… "
    scene bg_keitaroroom_sunset with fade
    play music time_to_get_some_rest loop

    show keitaro_school at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_relief4
    k "Whew, finally home… School was so busy this week… "
    k "Oh… and my room looks cleaner today. I guess my sister cleaned it for me."

    show keitaro confused1 at center
    voice audio.keitaro_v_surprised6
    k "Huh…? What’s that on my nightstand?"

    show keitaro_school at right3
    show keitaro surprised1 at right3
    with move

    voice audio.keitaro_v_oh3
    k "This is… my friendship bracelet with Taiga…"
    k "It turns out I wasn’t able to give it to him…"

    show keitaro confused1 at right3
    voice audio.keitaro_v_thinking5a
    k "That reminds me… I haven’t really heard from anyone at camp since summer vacation ended…"
    k "More importantly, I wonder how Taiga’s been doing?"

    show keitaro thinking2 at right3
    k "..."

    show keitaro talking2 at right3
    voice audio.keitaro_v_idea1
    k "I guess I should go give him a call… just to check up on him."

    play sound dialing
    $ renpy.pause (1.0, hard=True)
    voice audio.taiga2_v_greeting2b
    t "Hello?"

    show keitaro talking1 at right3
    voice audio.keitaro_v_taiga1
    k "H-Hey! Taiga! It’s me, Keitaro…!"

    voice audio.taiga2_v_keitaro5b
    t "Oh, wow, Keitaro! It’s been a while!"

    show keitaro excited1 at right3
    voice audio.keitaro_v_agree4c
    k "Yeah… I’m sorry I wasn’t able to call - I’ve been busy with school…!"

    voice audio.taiga2_v_compassion3b
    t "It’s alright, I’ve got my hands full here at the camp anyway."

    show keitaro confused1 at right3
    voice audio.keitaro_v_surprised6
    k "C-Camp…? You mean you’re at Camp Buddy right now?!"

    voice audio.taiga2_v_conjunction1a
    t "Oh yeah, I never got the chance to tell you! I actually volunteered here a few days after the camp ended!"
    t "I figured it’d be the best way to make myself productive and give something back to the camp!"

    show keitaro amazed2 at right3
    voice audio.keitaro_v_amazed2
    k "O-Oh…! That’s amazing to hear, Taiga! "
    k "I was actually gonna ask if you’re planning to enroll next year?"

    voice audio.taiga2_v_agree3b
    t "Yeah, for sure! How ‘bout you?"

    show keitaro talking2 at right3
    voice audio.keitaro_v_agree3
    k "O-Of course, I’ll be back!"

    voice audio.taiga_v_thinking3a
    t "I guess I’ll see you next summer then?"

    show keitaro excited1 at right3
    voice audio.keitaro_v_agree5a
    k "Y-Yeah…!"

    voice audio.taiga2_v_surprised2b
    t "Ah, Keitaro, sorry to cut our chat short, but I’m kinda finishing some construction work with Scoutmaster Yoshi while there’s still daylight! "

    show keitaro talking1 at right3
    voice audio.keitaro_v_agree5a
    k "O-Oh, okay…! I’ll talk to you sometime later…!"

    voice audio.taiga2_v_goodbye1a
    t "Sure thing! Bye, Keitaro!"

    show keitaro talking2 at right3
    voice audio.keitaro_v_goodbye3
    k "Bye, Taiga…!"

    play sound phonebutton
    show keitaro smile1 at right3
    voice audio.keitaro_v_laugh4
    k "It’s nice to know that Taiga’s doing well…"
    k "I was really surprised that he’s working in the camp too…! That’s really good for him!"

    show keitaro thinking2 at right3
    k "..."

    show keitaro confused1 at right3
    voice audio.keitaro_v_thinking5a
    k "It seems like everything between Taiga and I is back to normal."
    k "But at the same time, I feel as if something’s completely different now…"

    show keitaro sigh1 at right3
    voice audio.keitaro_v_sigh4
    k "I know I shouldn’t ask for more knowing how hard Taiga is trying to move on from everything…"
    k "I have to do my part as well…! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Throughout the year, I was really busy with my studies… But I made sure to call and check on Taiga every now and then!{/i}"
    k "{i}It seems like we were able to remain good friends, and just like that, time flew by and it was summer vacation again…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg badending with fade
    $ day = timeline_day01
    $ day_num = "Day 1"
    $ time = timeline_timeday
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_sad loop

    voice audio.keitaro_v_well1
    k "Well, here I am…"
    k "I know it’s only been a year, but it feels so nostalgic."
    k "And seeing how crowded and busy it is inside, it looks like everything we worked hard for last year really paid off."
    k "I’m sure there’ll be lots of new faces I’ll meet this term…"

    voice audio.keitaro_v_thinking5a
    k "But the one I’m most looking forward to see… is Taiga."
    k "Just being able to spend time with him again will make me happy."

    voice audio.keitaro_v_but1
    k "I know I shouldn’t expect anything and let whatever happened last year stay in the past…"
    k "I have to do whatever I can to show you I’ve moved on too, Taiga…!"

    window hide

    hide screen location
    hide screen timeline
    hide screen quick_menu
    show cg badending:
        yalign 1.0 xalign 0.5
        linear 10 yalign 0.0

    $ renpy.pause(9, hard=True)
    scene cg black with dissolve
    $ renpy.pause(5, hard=True)

    $ persistent.routes_completed.append("hunter")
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
