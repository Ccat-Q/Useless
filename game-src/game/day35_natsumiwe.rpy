label day35_natsumiwe:
    $ day = timeline_day35
    $ day_num = "Day 35"
    $ time = timeline_timeday
    $ location = location_cabin
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}Natsumi and I weren’t able to talk to each other at all ever since… And the tension between him and his brother only got worse. {/i}"
    k "{i}But like my friends said, I made sure to give Natsumi his space until he was ready to talk... even if it meant I couldn’t spend time with him before I left camp…{/i}"
    k "{i}A few days have passed and the time had come for me and the other campers to leave Camp Buddy…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_sad loop

    show keitaro2_casual at center
    show keitaro2 talking2 at center
    voice audio.keitaro_v_agree5e
    k "Alright… That should be the last of my stuff."

    show keitaro2_casual at p4_4
    show keitaro2 normal2 at p4_4
    with move

    show yoichi2_casual at p4_1
    show yoichi2 normal1 at p4_1
    show hunter2_casual at p4_2
    show hunter2 normal1 at p4_2
    show hiro_casual at p4_3
    show hiro confused1 at p4_3
    with dissolve

    voice audio.hiro_v_thinking1
    hi "Looks like you’re ready to go, Keitaro~! Don’t forget to double-check your stuff, alright?"

    show keitaro2 worry1 at p4_4
    voice audio.keitaro_v_guys1a
    k "Guys…? W-What about Natsumi…? "

    show hunter2 thinking1 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "We saw him outside with his brother. Looks like they’re just waiting for their ride."

    hide hiro_casual
    hide hiro confused1
    show hiro2_casual at p4_3
    show hiro2 sigh1 at p4_3
    voice audio.hiro_v_annoyed2
    hi "Sheesh… He’s been avoiding us these last few days… And it doesn’t look like he’s gonna even say bye to us."

    show yoichi2 angry3 at p4_1
    voice audio.yoichi_v_apology2
    yi "Hmph. Not our fault, really. He didn’t let any of us help him. Would’ve had more fun these last few days if he just talked."

    show hunter2 thinking1 at p4_2
    voice audio.hunter_v_thinking1
    hu "Speaking of which, you never told us how your talk with Natsumi went that day, Keitaro…"

    hide hiro2_casual
    hide hiro2 sigh1
    show hiro_casual at p4_3
    show hiro angry3 at p4_3
    voice audio.hiro_v_rush4
    hi "Oh come on, you guys! We shouldn’t be talking about that anymore!"
    hi "We all said we’d give him his time and space, right? "

    show hiro talking2 at p4_3
    voice audio.hiro_v_compassion2
    hi "I’m sure he’ll be back to the same old Natsumi, even if it’s after we leave Camp Buddy! "

    show yoichi2 talking1 at p4_1
    voice audio.yoichi_v_conjunction1a1
    yi "Well, yeah, I guess. I mean, it’s Mr. Perfect we’re talking about here."

    show hunter2 thinking2 at p4_2
    voice audio.hunter_v_doubt3
    hu "B-Besides, we all know that Keitaro here tried his best to help him! Isn’t that right, Keitaro?"

    show keitaro2 shy1 at p4_4
    voice audio.keitaro_v_aah2
    k "Ah…"

    play sound busbeep
    hide hunter2_casual
    hide hunter2 thinking2
    show hunter_casual at p4_2
    show hunter surprised1 at p4_2
    voice audio.hunter_v_surprised1
    hu "Oh…! There’s our ride…!"

    hide yoichi2_casual
    hide yoichi2 talking1
    show yoichi_casual at p4_1
    show yoichi playful1 at p4_1
    voice audio.yoichi_v_hah1
    yi "Heh~ Need my muscles to carry all your stuff?"

    show hunter smile1 at p4_2
    voice audio.hunter_v_agree2a
    hu "Yes please, Yoichi…!"

    hide hiro_casual
    hide hiro talking2
    show hiro2_casual at p4_3
    show hiro2 talking1 at p4_3
    voice audio.hiro_v_keitaro9
    hi "Keitaro… You have to promise us you’ll be alright after the summer…"

    show keitaro2 talking2 at p4_4
    voice audio.keitaro_v_confident2
    k "I’ll try my best…"

    hide hiro2_casual
    hide hiro2 talking1
    show hiro_casual at p4_3
    show hiro laugh1 at p4_3
    voice audio.hiro_v_laugh2
    hi "We’ll definitely keep in touch! "

    show hunter surprised1 at p4_2
    voice audio.hunter_v_surprised1
    hu "Oh…! We can even try to contact Natsumi during off-season to check up on him too!"

    show hiro talking2 at p4_3
    voice audio.hiro_v_agree1
    hi "That’s right! Everything will be alright!"

    hide keitaro2_casual
    hide keitaro2 talking2
    show keitaro_casual at p4_4
    show keitaro talking2 at p4_4
    voice audio.keitaro_v_agree3
    k "R-Right…!"

    show yoichi confused1 at p4_1
    voice audio.yoichi_v_thinking1
    yi "You guys still need me to carry your bags or what?"

    show hunter surprised3 at p4_2
    voice audio.hunter_v_agree2b
    hu "O-Oh…! Okay!"

    show hiro talking1 at p4_3
    voice audio.hiro_v_yoichi1
    hi "Hey, carry mine too, Wolfboy!"

    hide yoichi_casual
    hide yoichi confused1
    hide hunter_casual
    hide hunter surprised3
    hide hiro_casual
    hide hiro talking1
    with dissolve

    show keitaro_casual at center
    show keitaro normal2 at center
    with move

    hide keitaro_casual
    hide keitaro normal2
    show keitaro2_casual at center
    show keitaro2 thinking2 at center
    k "{i}(Natsumi…){/i}"
    k "{i}(You’re really not gonna say goodbye to everyone…?){/i}"

    show keitaro2_casual at left2
    show keitaro2 thinking2 at left2
    with move

    show naoto_casual at right2
    show naoto surprised3 at right2
    with dissolve

    voice audio.naoto_v_keitaro6
    na "A-Ah… Keitaro! "

    hide keitaro2_casual
    hide keitaro2 thinking2
    show keitaro_casual at left2
    show keitaro surprised2 at left2
    voice audio.keitaro_v_naoto2
    k "Naoto…!"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking1
    k "W-Where’s Natsumi?"

    show naoto talking4 at right2
    voice audio.naoto_v_surprised1b
    na "Oh… I sent him home just now… I just came back here to pick up some of the stuff I left."

    hide keitaro_casual
    hide keitaro thinking2
    show keitaro2_casual at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_aah2
    k "Ah…"

    show naoto thinking1 at right2
    voice audio.naoto_v_thinking1b
    na "You must be worried about him, huh?"

    show keitaro2 worry2 at left2
    voice audio.keitaro_v_agree2
    k "Yes… Did you two ever make up?"

    show naoto thinking2 at right2
    voice audio.naoto_v_thinking2c
    na "Hmm… Not yet… But we’re working on it."

    show naoto talking2 at right2
    voice audio.naoto_v_conjunction2a
    na "I actually withdrew from the scoutmaster job, if that helped at all…"

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_surprised6
    k "Y-You did…?"

    show naoto talking2 at right2
    voice audio.naoto_v_agree3e
    na "Yeah… I thought it would be best if I took every measure to patch things up with Natsumi…"
    na "Even if it means that he’ll have to avoid this place from now on."

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_question4
    k "W-What…? You mean he won’t come back to Camp Buddy ever again?"

    show naoto sad2 at right2
    voice audio.naoto_v_agree3c
    na "Yes. He did say that himself."

    show naoto sad5 at right2
    voice audio.naoto_v_apology1a
    na "I’m sorry, Keitaro, but I should get moving now. It was nice meeting all of you! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I just stood there… completely stunned from hearing Naoto telling me about Natsumi’s decision.{/i}"
    k "{i}I didn’t want to believe it… But I would only be fooling myself if I expected things to be the other way around.{/i}"
    k "{i}My heart was filled with so much regret, knowing I could’ve done or said something more to help him during the time we were together…{/i}"
    k "{i}Maybe things were meant to be like this… Maybe there really was nothing I could do to truly help him in the end…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.movie_cutscene("images/Credits Camp Buddy Resized.webm")
    $ renpy.pause (3.0, hard=True)

    scene cg white with dissolve
    k "{i}Almost a year has passed, and it’s almost time for summer vacation again…{/i}"
    k "{i}I was so busy with my school life that it’s been rare for me to keep in touch with any of the friends I met in Camp Buddy.{/i}"
    k "{i}And sadly, I haven’t heard from Natsumi since then either… {/i}"
    k "{i}I guess… he really stood by his decision to avoid seeing everyone again…even me…{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}I received mail from Camp Buddy right after the school semester ended, inviting me to join again this summer.{/i}"
    k "{i}But I thought to myself…{/i}"
    k "{i}What’s the point of coming back if Natsumi won’t be there with me…?{/i}"
    k "{i}Things will never be the same without him…{/i}"
    k "{i}And with that, I decided to decline the offer and let things stay as they are.{/i}"

    $ renpy.pause (2.0, hard=True)
    k "{i}I guess everything that happened last summer… {/i}"
    k "{i}May have just been the greatest memory I will someday forget…{/i}"

    $ persistent.routes_completed.append("natsumi")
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
