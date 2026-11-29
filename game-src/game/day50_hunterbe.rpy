label day50_hunterbe:
    $ day = timeline_day40
    $ day_num = "Day 40"
    $ time = timeline_timeday
    $ location = location_keitaroroom
    show screen location
    show screen timeline
    show screen quick_menu
    emp "One week later…"
    scene bg_keitaroroom_day with fade
    play bgsound birds loop

    show keitaro_sleep at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn* It’s been so quiet ever since the camp term ended…."

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking5a
    k "I still kinda miss waking up to seeing Natsumi doing chores and Hiro and Yoichi arguing… "

    show keitaro shy1 at center
    k "And Hunter reading his books..."

    hide keitaro_sleep
    hide keitaro shy1
    show keitaro2_sleep at center
    show keitaro2 talking2 at center
    voice audio.keitaro_v_unsure2
    k "Hmm… Maybe I should call someone today...?"

    play sound phone
    hide keitaro2_sleep
    hide keitaro2 talking2
    show keitaro_sleep at center
    show keitaro confused1 at center
    voice audio.keitaro_v_surprised7
    k "E-Eh…? Who could this be…?"

    show keitaro surprised1 at center
    voice audio.keitaro_v_oh3
    k "Oh, it’s Hunter!"

    show keitaro talking1 at center
    voice audio.keitaro_v_greeting1
    k "Hello?"

    hu "Keitaro!"

    play music fireside loop
    show keitaro talking2 at center
    voice audio.keitaro_v_hunter4
    k "H-Hunter? Is that you?! Oh wow! It’s been a while since I heard your voice! "

    show keitaro talking1 at center

    k "How have you been?! "

    hu "Ah, I’m alright…! I’ve been pretty busy with a lot of my own stuff. Sorry if I’m calling a little late."
    hu "My parents have really wanted me focused on the family business without any distractions."

    show keitaro talking3 at center
    voice audio.keitaro_v_isee1
    k "Ah, I see…! How is it working out for you, though?"

    hu "Well… It’s kind of hard and a little foreign… but I’m working on improving myself everyday to make my parents proud."
    hu "But right now, things have calmed down a little on my end. So, not much stress at the moment."

    show keitaro surprised1 at center
    voice audio.keitaro_v_oh3
    k "Oh, I see! Wanna hang out, then? I’m free this weekend. If you want to come see me, I mean!"

    show keitaro talking1 at center
    voice audio.keitaro_v_well1
    k "Your parents don’t have to know about it! I’ll even treat you lunch!"

    hu "A-Ah… about that, Keitaro…"
    hu "I’m already back abroad in my home country. I’m afraid I won’t be coming back for a while… "
    hu "Not until my parents decide to let me, anyway…"
    hu "B-But don’t worry! I’ll work hard every day so that one day, they’ll see that I really can make my own decisions for myself. "
    hu "And I’ll visit you there for sure!"

    show keitaro sad1 at center
    voice audio.keitaro_v_thinking5b
    k "So… this means you might not be able to come back to camp next term, then?"
    hu "It doesn’t look like it, sadly… but maybe I can try to convince my parents…? I’m not sure if that’s the best idea, though…"

    show keitaro sad2 at center
    voice audio.keitaro_v_sad1
    k "Aww… Knowing that you might not be able to come to camp next term… I don’t think I wanna go now either."
    hu "Oh, Keitaro! Please, don’t worry about me! All our friends are waiting there for you! "
    hu "You know I’ll catch up eventually!"

    show keitaro sad2 at center
    voice audio.keitaro_v_oh4
    k "O-Oh…"
    hu "H-How about this, Keitaro? I want you to take as many pictures as you can the minute you get back to camp."
    hu "Then once the term is over, you can send me some postcards or even some letters and pictures! "
    hu "Or better yet? Show them to me in person, and we’ll talk about them all!"

    show keitaro sad1 at center
    voice audio.keitaro_v_unsure4b
    k "W-What…? Are you sure…?"
    hu "Of course, Keitaro! I’ll be looking forward to seeing those photos once we meet again! So, take a lot of them, alright?"

    show keitaro worry1 at center
    voice audio.keitaro_v_but2
    k "B-But… "
    hu "Keitaro, please? "
    hu "Promise me that you’ll do your best to capture all the great memories you can."
    hu "I know you can do that for me... "

    show keitaro sad4 at center
    voice audio.keitaro_v_agree5c
    k "A-Alright… I’ll join Camp Buddy next summer and take plenty of pictures for you, Hunter!"
    hu "Thank you, Keitaro! "
    hu "A-Ah, well, I better get going, Keitaro! It’s already late here, and I have to get up early to go to a meeting with my parents tomorrow!"

    show keitaro surprised1 at center
    voice audio.keitaro_v_oh3
    k "Oh! Please go ahead then, Hunter!"
    hu "We’ll talk again soon, Keitaro! Bye!"

    play sound phonebutton
    show keitaro thinking2 at center
    k "..."

    show keitaro sad1 at center
    voice audio.keitaro_v_thinking5a
    k "I wonder if we’ll ever meet again, Hunter…"

    scene cg black with fade
    k "{i}With Hunter overseas, things went back to normal for me through the school year as I started studying again.{/i}"
    k "{i}I could barely keep in touch with Hunter anymore who was too busy trying to make his parents proud.{/i}"
    k "{i}Every day I told myself that Hunter and I would meet again soon this summer and spend some time together as friends…{/i}"
    k "{i}Then before I knew it, it actually was summertime again. And I was back in Camp Buddy to keep my promise to Hunter.{/i}"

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


    k "I wonder if there are lots of new faces I’ll meet…"

    voice audio.keitaro_v_but1
    k "But no matter how busy it gets inside… it won’t be the same without Hunter around…"
    k "I guess… I’ll just have to keep my word and take plenty of pictures for him."

    voice audio.keitaro_v_hunter8
    k "Until we meet again, Hunter!"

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
