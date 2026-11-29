label day35_yoichiwe:
    $ day = timeline_day35
    $ day_num = "Day 35"
    $ time = timeline_timeday
    $ location = location_cabin
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}Yoichi and I weren’t able to talk to each other at all after that…{/i}"
    k "{i}I thought it would be best to leave Yoichi alone after what happened at the pier... even if it meant I wouldn’t get to spend time with him before I left the camp…{/i}"
    k "{i}A few days had passed, and the time had come for me and the other campers to leave Camp Buddy…{/i}"

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show keitaro2_casual at center
    show keitaro2 talking2 at center
    voice audio.keitaro_v_agree5e
    k "Alright… That should be the last of my stuff."

    show keitaro2_casual at p4_3
    show keitaro2 talking2 at p4_3
    with move

    show natsumi_casual at p4_4
    show natsumi talking2 at p4_4
    with dissolve

    voice audio.natsumi_v_keitaro1
    n "Looks like you’re ready to go, Keitaro~! Don’t forget to double-check your things, alright?"

    show hunter2_casual at p4_1
    show hunter2 sad1 at p4_1
    show hiro_casual at p4_2
    show hiro talking1 at p4_2
    with dissolve

    voice audio.hiro_v_hey2
    hi "Hey, Keitaro! Let’s go home together~"

    show keitaro2 worry1 at p4_3
    voice audio.keitaro_v_thinking5a
    k "Guys…? W-What about Yoichi…? "

    show hunter2 talking2 at p4_1
    voice audio.hunter_v_thinking2
    hu "He’s been avoiding us these last few days… And it doesn’t look like he’s going to see us off the camp either…"
    hu "He’s been devastated ever since Yuki passed away…"

    show natsumi sad2 at p4_4
    voice audio.natsumi_v_unsure1
    n "He hasn’t let any of us help him… We would’ve been able to spend the remaining days of the camp together if he did…."
    n "Speaking of which, you never told us how your talk with Yoichi went that day, Keitaro…"

    show hiro angry3 at p4_2
    voice audio.hiro_v_rush4
    hi "Oh come on, you guys! We shouldn’t be talking about that anymore!"
    hi "We all agreed to give him time and space to recover, didn’t we?"

    show hiro talking2 at p4_2
    voice audio.hiro_v_compassion2
    hi "I’m sure Yoichi will pull himself up, even if it is after we leave Camp Buddy! "

    show natsumi compassion1 at p4_4
    voice audio.natsumi_v_agree3a
    n "Oh, yeah…! He’ll be staying with the scoutmasters after all! I’m sure they’ll take good care of him!"

    show hunter2 talking3 at p4_1
    voice audio.hunter_v_thinking3
    hu "I guess all we can do is trust him and hope for the best…"

    show hiro talking2 at p4_2
    voice audio.hiro_v_agree2a
    hi "Yeah! Besides, we all know that Keitaro here tried his best to help Yoichi! Isn’t that right, Keitaro?"

    show keitaro2 shy1 at p4_3
    voice audio.keitaro_v_aah3
    k "Ah…"

    play sound busstop
    hide hunter2_casual
    hide hunter2 talking3
    show hunter_casual at p4_1
    show hunter surprised1 at p4_1
    voice audio.hunter_v_surprised1
    hu "Oh…! There’s our ride…!"

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_agree5a
    n "I’ll go load our luggage! "

    hide hiro_casual
    hide hiro talking2
    show hiro2_casual at p4_2
    show hiro2 talking1 at p4_2
    voice audio.hiro_v_keitaro9
    hi "Keitaro… You have to promise us you’ll be alright after the summer…"

    show keitaro2 talking2 at p4_3
    voice audio.keitaro_v_confident2
    k "I’ll try my best…"

    show natsumi talking4 at p4_4
    voice audio.natsumi_v_laugh1
    n "We’ll definitely keep in touch! "

    show hunter talking2 at p4_1
    voice audio.hunter_v_surprised1
    hu "Oh…! We can even try to contact Yoichi during off-season to check up on him too!"

    hide hiro2_casual
    hide hiro2 talking1
    show hiro_casual at p4_2
    show hiro talking2 at p4_2
    voice audio.hiro_v_agree1
    hi "That’s right! Everything will be alright!"

    hide keitaro2_casual
    hide keitaro2 talking2
    show keitaro_casual at p4_3
    show keitaro talking2 at p4_3
    voice audio.keitaro_v_agree3
    k "R-Right…!"

    show hiro talking2 at p4_2
    voice audio.hiro_v_rush3
    hi "Good! Now, let’s help Natsumi load our bags!"

    hide hunter_casual
    hide hunter talking2
    hide natsumi_casual
    hide natsumi talking4
    hide hiro_casual
    hide hiro talking2
    with dissolve

    show keitaro_casual at center
    show keitaro talking2 at center
    with move

    hide keitaro_casual
    hide keitaro talking2
    show keitaro2_casual at center
    show keitaro2 thinking3 at center
    k "{i}(Yoichi…){/i}"
    k "{i}(You’re really not coming to, at least, see me go…?){/i}"

    show keitaro2_casual at right2
    show keitaro2 thinking3 at right2
    with move

    show yoshinori_camp at left2
    show yoshinori talking2 at left2
    with dissolve

    voice audio.yoshinori_v_keitaro1
    yo "Keitaro! "

    hide keitaro2_casual
    hide keitaro2 talking2
    show keitaro_casual at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_yoshinori1
    k "Scoutmaster Yoshi…!"

    show yoshinori talking5 at left2
    voice audio.yoshinori_v_thinking1
    yo "Your ride’s here… but your face is telling me you’re not ready to leave…"

    hide keitaro_casual
    hide keitaro talking2
    show keitaro2_casual at right2
    show keitaro2 worry3 at right2
    voice audio.keitaro_v_aah3
    k "Ah…"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction5a
    yo "You must be thinking about Yoichi…"

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_agree4a
    k "Y-Yes, Scoutmaster Yoshi… Will he really be alright?"

    show yoshinori talking3 at left2
    voice audio.yoshinori_v_thinking1
    yo "It will take time, but I know he can pull through this!"
    yo "You don’t have to worry about him. We’ll definitely take care of him here."

    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_gratitude3b
    k "…Thank you, Scoutmaster Yoshi."

    hide yoshinori_camp
    hide yoshinori talking3
    show yoshinori2_camp at left2
    show yoshinori2 talking1 at left2
    voice audio.yoshinori_v_response1
    yo "The pleasure is mine! I will miss having you and all the other campers around here."
    yo "Please don’t let this overtake all of the great things you have done for the camp throughout the summer."
    yo "You’ve done everything you can to help everyone here, especially Yoichi."

    show yoshinori2 confident1 at left2
    voice audio.yoshinori_v_whatmatters1
    yo "So, please try and face tomorrow with a smile! Buddy Law number three!"

    show keitaro2 talking2 at right2
    voice audio.keitaro_v_agree4a
    k "You’re right, Scoutmaster Yoshi…"

    play sound busbeep
    show yoshinori2 talking2 at left2
    voice audio.yoshinori_v_surprised4a
    yo "Ah! You should go ahead now, Keitaro! You don’t want to be left behind!"

    hide keitaro2_casual
    hide keitaro2 talking2
    show keitaro_casual at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_goodbye3
    k "Alright, Scoutmaster Yoshi! See you next summer!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade

    k "{i}As I watched Camp Buddy slowly vanish from my sight, I couldn’t help but begin to miss Yoichi already…{/i}"
    k "{i}My heart was filled with so much regret, knowing I could’ve done or said something more to help him during the time we were together…{/i}"
    k "{i}Maybe things were meant to be like this… Maybe there really was nothing I could do to help him recover…{/i}"
    k "{i}Once again… I’m sorry, Yoichi…{/i}"

    scene cg black with fade
    $ renpy.movie_cutscene("images/Credits Camp Buddy Resized.webm")
    $ renpy.pause (3.0, hard=True)
    k "{i}Almost a year has passed, and it was almost time for summer vacation again…{/i}"
    k "{i}I was so busy with my school life that it’s been rare for me to keep in touch with Yoichi or any of the friends I met in Camp Buddy.{/i}"
    k "{i}I did keep trying to call, but I was never able to talk with Yoichi…{/i}"
    k "{i}Yoichi didn’t seem to have moved on at all… He never wanted to talk to me, or even have me visit…{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}I received mail from Camp Buddy right after the school semester ended, inviting me to join again this summer.{/i}"
    k "{i}But I thought to myself…{/i}"
    k "{i}Would Yoichi even want to see me again…?{/i}"
    k "{i}I was so afraid to see him still broken, especially knowing that I could have done something to help him…{/i}"
    k "{i}And with that, I decided to decline the offer, and let things stay as they were.{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}I guess everything that happened last summer… {/i}"
    k "{i}May have just been the greatest memory that I will someday forget… {/i}"

    $ persistent.routes_completed.append("yoichi")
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
