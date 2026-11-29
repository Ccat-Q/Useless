label day50_natsumibe:
    $ day = timeline_day63
    $ day_num = "Day 63"
    $ time = timeline_timeday
    $ location = location_keitaroroom
    show screen location
    show screen timeline
    show screen quick_menu
    emp "Almost a month later… "
    scene bg_keitaroroom_day with fade
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 tired1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn* It’s been so quiet ever since the camp term ended…."

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Even though we all still keep in touch from time to time, I still kinda miss waking up to seeing everyone at camp…"
    k "With Hunter reading his books, Hiro and Yoichi arguing… and Natsumi asking everyone to get ready…"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at center
    show keitaro sigh2 at center
    voice audio.keitaro_v_sigh3
    k "*sigh* I wonder what happened to Natsumi…"

    play sound phone
    show keitaro confused1 at center
    voice audio.keitaro_v_surprised7
    k "E-Eh…? Who could this be…?"

    play sound phonebutton
    show keitaro talking2 at center
    voice audio.keitaro_v_greeting4c
    k "Hello?"

    voice audio.natsumi_v_greeting1
    n "Hi there, Keitaro."

    show keitaro talking1 at center
    voice audio.keitaro_v_natsumi5
    k "Wah, Natsumi! Is that you?! It’s been so long since I last heard your voice!"

    voice audio.natsumi_v_agree3a
    n "Ah, yes. I’m sorry if I called out of nowhere. I’m not bothering you, am I?"

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at center
    show keitaro2 talking2 at center
    voice audio.keitaro_v_disagree3a
    k "N-No, of course not! It’s the weekend, and I don’t have any school today!"
    k "How are you, by the way?"

    voice audio.natsumi_v_unsure1c
    n "Ah… Well, things are actually a little shaky here at home…"

    show keitaro2 confused2 at center
    voice audio.keitaro_v_surprised7
    k "Eh? Did something bad happen?"

    voice audio.natsumi_v_conjunction8b
    n "Well… my brother moved out yesterday because of an argument we had."

    show keitaro2 worry1 at center
    voice audio.keitaro_v_worry2b
    k "Oh no…"

    voice audio.natsumi_v_sigh2
    n "I know… It sounds really bad."

    voice audio.natsumi_v_but4
    n "But the reason I called is actually to tell you something worse related to it…"

    show keitaro2 worry2 at center
    voice audio.keitaro_v_surprised6
    k "W-Worse…?"

    voice audio.natsumi_v_thinking2b
    n "My parents…. "

    voice audio.natsumi_v_sigh2
    n "They… don’t want me to come back to Camp Buddy ever again."

    hide keitaro2_sleep
    hide keitaro2 worry2
    show keitaro_sleep at center
    show keitaro panic1 at center
    voice audio.keitaro_v_panic2
    k "What?! W-Why?! "

    voice audio.natsumi_v_unsure1a
    n "Well… Ever since my brother and I got back from camp, we’ve been having a lot of misunderstandings and fights."
    n "It looks like we really couldn’t get along anymore after what happened between us."

    voice audio.natsumi_v_sigh2
    n "Our parents would always try to fix things but Naoto’s departure yesterday was the last straw…"


    n "They started blaming the camp because it was the last place we were both together before this all started happening."
    n "That’s why they’ve decided it’s best if I don’t enroll again for next summer… "

    hide keitaro_sleep
    hide keitaro panic1
    show keitaro2_sleep at center
    show keitaro2 sad2 at center
    voice audio.keitaro_v_sympathy1
    k "That’s terrible…"

    voice audio.natsumi_v_i1
    n "As much as I want to go back and spend time with everyone again, I don’t want to make things worse by disobeying my parents and enrolling without their consent…"
    n "I believe I have to fix things with my family first… Especially with my brother."

    show keitaro2 talking2 at center
    voice audio.keitaro_v_agree2
    k "Of course, Natsumi! I’m sure everyone will understand."

    voice audio.natsumi_v_dontworry1
    n "I’ll be sure to let you know if things do get better over here."
    n "Who knows? Maybe my parents will change their minds once I make up with Naoto."


    n "I’m going to do my best to make that happen… so I can join Camp Buddy again."

    show keitaro2 worry1 at center
    voice audio.keitaro_v_natsumi4
    k "J-Just take it easy, alright Natsumi? You don’t have to worry so much about enrolling again!"

    voice audio.natsumi_v_request3
    n "I do have a favor to ask, though…"

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at center
    show keitaro confused1 at center
    voice audio.keitaro_v_surprised6
    k "What is it?"

    voice audio.natsumi_v_request1
    n "Please don’t let all this change your plans of attending next year’s camp term!"
    n "It would be really nice if you could be there with everyone… even if I can’t."

    show keitaro sad2 at center
    voice audio.keitaro_v_agree5c
    k "O-Of course, Natsumi…! I can do that!"

    voice audio.keitaro_v_promise1
    k "I promise I’ll take plenty of pictures for you and call you from time to time too!"

    voice audio.natsumi_v_gratitude2
    n "That’d be wonderful, Keitaro. Thank you so much."

    show keitaro talking2 at center
    voice audio.keitaro_v_but1
    k "But please don’t ever give up, okay? "

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking1
    k "Even if your chances don’t look good right now, I still hope you can come back next year so we can spend the summer again together!"

    voice audio.natsumi_v_confident1
    n "I won’t. Like I said, I’ll keep doing my best."

    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh1
    k "Haha! That’s the spirit!"

    voice audio.natsumi_v_gratitude2
    n "Thanks again, Keitaro…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}After that day, things went back to normal for me, and I started studying again through the school year.{/i}"
    k "{i}Once in a while, I would call Natsumi to check up on him. And each time, he would tell me that things were getting better at least.{/i}"
    k "{i}But even if they were, I guess there were just some things that couldn’t be fixed.{/i}"
    k "{i}Natsumi’s parents could no longer approve of him coming back to camp. They were too afraid that it would only do him more bad than good.{/i}"
    k "{i}No matter how sad it was, we had to face the truth. All I could do now was keep my promise to Natsumi once it was summertime again.{/i}"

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

    voice audio.keitaro_v_sigh2
    k "Ah… Looks like I’m back here again."
    k "..."

    voice audio.keitaro_v_sigh3
    k "It feels so nostalgic."
    k "It’s much more crowded and livelier now! Unlike last year!"

    voice audio.keitaro_v_thinking5a
    k "I wonder if there are lots of new faces I’ll meet…"

    voice audio.keitaro_v_but1
    k "But no matter how busy it gets inside… it won’t be the same without Natsumi around…"
    k "I guess… I’ll just have to keep my word and take as many pictures as I can for him!"

    voice audio.keitaro_v_natsumi6
    k "Until we meet again, Natsumi!"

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
