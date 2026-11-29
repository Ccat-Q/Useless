label day341_hirobe:
    $ day = timeline_day341
    $ day_num = "Day 341"
    $ time = timeline_timeday
    $ location = location_hospital
    scene cg black with fade
    emp "Ten months later… "
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_hospital_day with fade

    show hina_hospital at left2
    show hina sick normal1 at left2
    show hiro_casual2 at right2
    show hiro talking2 at right2
    voice audio.hiro_v_greeting1
    hi "Hey, Mom! I’m back!"

    show hina sick talking1 at left2
    voice audio.hina_v_hiro2a
    hm "Welcome back, dear. How was school?"

    show hiro amazed2 at right2
    voice audio.hiro_v_surprised1a
    hi "It was great! I baked some cookies during our home economics class! Here you go!"

    show hina sick talking2 at left2
    voice audio.hina_v_amazed1a1
    hm "That’s splendid. It’s so nice to see you’re taking your studies so seriously there, Hiro."
    hm "You know… whenever you bake me these cookies, it always reminds me of when you visited me last year with Keitaro…"

    show hiro surprised1 at right2
    voice audio.hiro_v_amazed4
    hi "Whoa… It’s already been that long… "

    show hina sick confused1 at left2
    voice audio.hina_v_hiro4b
    hm "How is Keitaro by the way, dear? It’s been three months since his last visit…"

    hide hiro_casual2
    hide hiro surprised1
    show hiro2_casual2 at right2
    show hiro2 talking3 at right2
    voice audio.hiro_v_thinking3a
    hi "You know he’s just as busy as I am with school, Mom…"
    hi "It must have been so hard for him to travel from our hometown all the way to the capital… "

    show hina sick talking1 at left2
    voice audio.hina_v_agree2a3
    hm "Oh, that’s right… It’s at least six hours on the road just to get here… That must have been so taxing for a student like him…"

    show hina sick confused1 at left2
    voice audio.hina_v_thinking1c2
    hm "Do you at least contact each other from time to time?"

    show hiro2 awkward3 at right2
    voice audio.hiro_v_conjunction2c
    hi "W-Well… Not that much… I send him messages and try to call him every now and then to catch up…"
    hi "I understand him, though! He’ll come and visit us here when he has time! I’m sure of it!"

    hide hiro2_casual2
    hide hiro2 awkward3
    show hiro_casual2 at right2
    show hiro talking2 at right2
    voice audio.hiro_v_conjunction2
    hi "A-Anyway, I bought the medicine Auntie told me to buy."
    hi "She said that you should drink it before the end of the day. I guess I got here just in time!"

    show hina sick talking2 at left2
    voice audio.hina_v_gratitude1b3
    hm "Ah, right. Thank you, Hiro."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_hospital_sunset with fade
    $ location = location_hospital
    show screen location
    show screen timeline
    show screen quick_menu

    show hiro2_casual2 at right2
    show hiro2 serious1 at right2
    show hina_hospital at left2
    show hina sick normal1 at left2
    hi "..."

    show hina sick worry1 at left2
    voice audio.hina_v_hiro3b
    hm "H-Hiro, are you bored? You can play outside if you want…"

    show hina sick talking2 at left2
    voice audio.hina_v_thinking1c2
    hm "I can give you some money, and you can go buy whatever food you want."

    hide hiro2_casual2
    hide hiro2 serious1
    show hiro_casual2 at right2
    show hiro talking1 at right2
    voice audio.hiro_v_compassion2
    hi "N-No! I-It’s alright, Mom! I’m not really that hungry. "
    hi "A-And besides, I can’t leave you all alone here!"

    show hina sick sad1 at left2
    voice audio.hina_v_surprised1c2
    hm "Oh… Alright…"

    play sound phone
    hide hiro_casual2
    hide hiro talking1
    show hiro2_casual2 at right2
    show hiro2 confused1 at right2
    voice audio.hiro_v_question2
    hi "H-Huh? A new number?"
    hi "Who could this be?"

    show hina sick talking1 at left2
    voice audio.hina_v_thinking1b2
    hm "What are you waiting for? Go ahead and answer it!"

    play sound phonebutton
    show hiro2 talking2 at right2
    show hina sick normal1 at left2
    voice audio.hiro_v_thinking3a
    hi "H-Hello?!"

    voice audio.keitaro_v_hiro3
    k "Hey, Hiro! Long time no talk!"

    hide hiro2_casual2
    hide hiro2 talking2
    show hiro_casual2 at right2
    show hiro surprised1 at right2
    voice audio.hiro_v_surprised4b
    hi "Wah! Keitaro!? Is that you?!"

    voice audio.keitaro_v_agree2
    k "Yeah!"

    show hiro excited2 at right2
    voice audio.hiro_v_amazed1
    hi "I can’t believe it! I’ve missed you so much!"

    voice audio.keitaro_v_laugh2
    k "Haha! Me too! How are you and your mom doing there?"

    hide hiro_casual2
    hide hiro excited2
    show hiro2_casual2 at right2
    show hiro2 talking2 at right2
    voice audio.hiro_v_doubt4
    hi "W-We’re fine! Mom’s still recovering, and I baked some cookies!"
    hi "How come you're only calling now? I've been trying to reach you for days, you know!"

    voice audio.keitaro_v_apology2
    k "I’m really sorry about that, Hiro! I wasn’t able to tell you my phone broke a few days ago!"

    voice audio.keitaro_v_thinking5a
    k "I’m actually calling from my sister’s phone right now!"

    show hiro2 talking1 at right2
    voice audio.hiro_v_surprised1b
    hi "Oh, that explains the new number. But why have you only gotten to us now, though?"

    voice audio.keitaro_v_well2
    k "Well… I had a big project at school and my schedule got super strict because of it…"

    show hiro2 relief1 at right2
    voice audio.hiro_v_agree3f
    hi "Oh… I see…"

    voice audio.keitaro_v_conjunction1c
    k "A-Anyway, how have you been, Hiro?"

    show hiro2 laugh1 at right2
    voice audio.hiro_v_laugh2
    hi "I'm doing alright! I'm just about done watching over Mom for the day!"

    voice audio.keitaro_v_oh4
    k "Oh, did your aunt already leave?"

    show hiro2 talking2 at right2
    voice audio.hiro_v_agree2b
    hi "Yup! "
    hi "How about you? How have you been doing?"

    voice audio.keitaro_v_oh3
    k "Oh, I’m doing well! Like I said, I’ve been busy with school projects the last couple of weeks. But they’re all finished now!"

    voice audio.keitaro_v_apology1
    k "I’m sorry I haven’t been able to visit you and your mom there lately."

    show hiro2 confident2 at right2
    voice audio.hiro_v_compassion2
    hi "I-It’s alright..! I understand! It’s a long way after all~"

    k "By the way, the semester is about to end this week, which is why I’m calling you now!"

    voice audio.keitaro_v_happy2
    k "It’s summer vacation again! That means Camp Buddy is open for new enrollees!"
    k "Everyone we met was asking me if I’ll be going back with you to camp this term… "

    voice audio.keitaro_v_laugh4
    k "You don’t know how much they miss us already!"

    show hiro2 talking1 at right2
    voice audio.hiro_v_agree4c
    hi "Yeah… I actually miss everyone back at camp too…"

    voice audio.keitaro_v_thinking5a
    k "So…? Will you be able to join this year? "

    show hiro2 confused1 at right2
    voice audio.hiro_v_thinking1
    hi "U-Umm… About that… I don’t think I can, Keitaro… "

    show hiro2 talking3 at right2
    voice audio.hiro_v_conjunction2a
    hi "My mom is still sick, and you know that I have to take care of her…"
    hi "My aunt is gonna be away this summer too, so Mom really needs me to stay with her..."

    voice audio.keitaro_v_oh1
    k "Oh, I see… I’m so sorry to hear that…"

    voice audio.keitaro_v_well2
    k "Well… It’s not as fun if you’re not there… Maybe I won’t be joining either after all."

    show hiro2 compassion2 at right2
    voice audio.hiro_v_sad2
    hi "Aww, Keitaro…"

    show hiro2 talking2 at right2
    voice audio.hiro_v_thinking3a
    hi "But… I really do think you should go!"
    hi "Like you said, our friends really miss us… One of us should go at least!"

    show hiro2 confident3 at right2
    voice audio.hiro_v_compassion2
    hi "Don’t worry about me here! I’ll be fine!"

    voice audio.keitaro_v_but2
    k "But... you're the reason I went to Camp Buddy in the first place, Hiro. I want to spend all my time there with you!"

    show hiro2 talking2 at right2
    voice audio.hiro_v_keitaro9
    hi "No, Keitaro. I really insist!"
    hi "I can always catch up and join next year, as soon as my mom fully recovers!"

    voice audio.keitaro_v_aww1
    k "Aww…"

    show hiro2 compassion3 at right2
    voice audio.hiro_v_keitaro11
    hi "Don’t be sad, Keitaro… "

    show hiro2 talking2 at right2
    voice audio.hiro_v_thinking3a
    hi "H-How about this? I want you to take as many pictures as you can while you’re there!"
    hi "Then once camp is over, you can visit here and show them all to me!"

    voice audio.keitaro_v_unsure4b
    k "W-What…? Are you sure…?"

    show hiro2 talking1 at right2
    voice audio.hiro_v_agree2a
    hi "Yup! I’m sure! I’ll be looking forward to seeing those photos when we meet again, alright?!"

    voice audio.keitaro_v_but2
    k "B-But… "

    show hiro2 angry1 at right2
    voice audio.hiro_v_keitaro12
    hi "No ‘buts,’ Keitaro! "
    hi "Promise me that you’ll do your best to capture all this year’s memories for me."

    show hiro2 confused1 at right2
    voice audio.hiro_v_thinking3a
    hi "You can do that for me, right?"

    voice audio.keitaro_v_agree5a
    k "A-Alright… I’ll join Camp Buddy and take plenty of pictures for you, Hiro!"

    hide hiro2_casual2
    hide hiro2 confused1
    show hiro_casual2 at right2
    show hiro amazed2 at right2
    voice audio.hiro_v_amazed2
    hi "Awesome! "
    hi "Don’t have too much fun without me, alright?!"

    voice audio.keitaro_v_dontworry1
    k "D-Don’t worry, Hiro. I won’t."

    voice audio.keitaro_v_aah2
    k "A-Ah... S-Sorry, Hiro! But my sister needs her phone now!"

    voice audio.keitaro_v_agree5e
    k "I’ll try and call you again some other time, okay?"

    hide hiro_casual2
    hide hiro amazed2
    show hiro2_casual2 at right2
    show hiro2 talking1 at right2
    voice audio.hiro_v_compassion2
    hi "I-It’s alright, Keitaro! "

    voice audio.keitaro_v_thinking5a
    k "Please tell Mrs. Akiba I’m praying for her recovery! And make sure you’re always taking care of yourself too, Hiro!"

    show hiro2 talking2 at right2
    voice audio.hiro_v_agree3c
    hi "Of course! Thanks for calling, Keitaro! Bye!"

    play sound phonebutton
    show hiro2 normal1 at right2
    hi "..."

    show hina sick sad1 at left2
    voice audio.hina_v_hiro4b
    hm "Hiro…"

    show hina sick sad2 at left2
    voice audio.hina_v_thinking1a2
    hm "You should go to Camp Buddy with Keitaro…"

    hide hiro2_casual2
    hide hiro2 normal1
    show hiro_casual2 at right2
    show hiro compassion2 at right2
    voice audio.hiro_v_mom5b
    hi "Mom… As much as I want to, you know I can’t leave you behind here…"

    show hina sick compassion2 at left2
    voice audio.hina_v_hiro4b
    hm "You don’t have to worry about me, dear… I can ask your cousins to take care of me here then have your aunt send you to camp!"

    hide hiro_casual2
    hide hiro compassion2
    show hiro2_casual2 at right2
    show hiro2 confident3 at right2

    hi "Mom, I told you… It’s alright…"
    hi "There’s always next time! I’ll join Camp Buddy again once you’ve fully healed."

    show hiro2 talking2 at right2
    voice audio.hiro_v_thinking3a
    hi "Right now, what’s important is that you get better!"

    show hina sick sad1 at left2
    hm "..."

    show hiro2 confused1 at right2
    voice audio.hiro_v_mom5a
    hi "E-Eh? W-What’s wrong, Mom?!"

    show hina sick sad4 at left2
    voice audio.hina_v_sigh1a1
    hm "I’m sorry that your mom is so frail… I know how lonely you’ve been ever since we moved away from our home…"
    hm "I’m sorry that I’ve taken you away from Keitaro…"

    hide hiro2_casual2
    hide hiro2 confused1
    show hiro_casual2 at right2
    show hiro angry1 at right2
    voice audio.hiro_v_mom4
    hi "M-Mom..! Don’t think like that! It’s not good for you!"

    show hina sick sad1 at left2
    hm "..."

    hide hiro_casual2
    hide hiro angry1
    show hiro2_casual2 at right2
    show hiro2 sigh1 at right2
    voice audio.hiro_v_sigh1
    hi "And you heard what we were talking about, right? The next time Keitaro and I see each other, he'll have LOTS and LOTS of pictures to show me!"
    hi "I’m really excited about that!"

    hide hiro2_casual2
    hide hiro2 sigh1
    show hiro_casual2 at right2
    show hiro confident2 at right2

    hi "So, there’s really nothing to worry about!"

    scene cg black with fade

    voice audio.hiro_v_laugh2
    hi "I know we’ll meet again one day…"

    $ renpy.pause (2.0, hard=True)
    con "A few weeks later…"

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
    k "It’s much more crowded and busier now, unlike last year!"

    voice audio.keitaro_v_thinking5a
    k "I wonder if there are lots of new faces I’ll meet…"

    voice audio.keitaro_v_but1
    k "But no matter how busy it gets inside… it won’t be the same without Hiro around…"
    k "I guess… I’ll just have to keep my word and take plenty of pictures for him."

    voice audio.keitaro_v_hiro7
    k "Until we meet again, Hiro!"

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

    $ persistent.routes_completed.append("hiro")
    $ renpy.save_persistent()


    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    show screen gameover_screen with dissolve
    $ renpy.pause (5.0, hard=True)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
