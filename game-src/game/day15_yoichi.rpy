label day15_yoichi:
    scene cg black
    $ day = timeline_day15
    $ day_num = "Day 15"
    $ time = timeline_timeday
    $ location = location_cabin

    k "{i}A full week has passed since the sportsfest.{/i}"
    k "{i}The following days went by normally. We had a couple of activities that made us all busy.{/i}"
    k "{i}But something was definitely happening today.{/i}"
    k "{i}It was still dark outside when I suddenly heard a loud whistling sound.{/i}"

    scene bg_cabin_night_lightsoff with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play sound whistle

    show keitaro2_sleep at center
    show keitaro2 tired3 at center
    voice audio.keitaro_v_mnn1a
    k "Ughh… What’s going on…?"

    show hiro2_sleep at left
    show hiro2 tired2 at left
    show hunter2_sleep at right
    show hunter2 sigh3 at right
    with dissolve
    voice audio.hiro_v_annoyed4
    hi "…Could someone turn that off please?"

    voice audio.hunter_v_sad1
    hu "Mnn..."

    show keitaro2 worry1 at center
    voice audio.keitaro_v_worry2b
    k "Oh no… Is there an emergency?"

    show hiro2_sleep at p4_1
    show hiro2 tired2 at p4_1
    show keitaro2_sleep at p4_2
    show keitaro2 worry1 at p4_2
    show hunter2_sleep at p4_3
    show hunter2 sigh3 at p4_3
    with move

    show natsumi2_sleep at p4_4
    show natsumi2 confused1 at p4_4
    with dissolve
    voice audio.natsumi_v_idea1
    n "I believe that’s Scoutmaster Yoshi waking everyone up."

    show keitaro2 confused2 at p4_2
    voice audio.keitaro_v_question6
    k "Ah, Natsumi..! Why would Scoutmaster Yoshi wake us all up this early?"

    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_thinking3c
    n "Hmm… I’m not quite sure. This is definitely pretty unusual."

    $ renpy.music.stop(channel='bgsound2', fadeout = 1.0)

    scene bg_cabin_night_lightson
    show hiro2_sleep at p7_1b
    show hiro2 tired2 at p7_1b
    show keitaro2_sleep at p7_2b
    show keitaro2 confused2 at p7_2b
    show hunter2_sleep at p7_3b
    show hunter2 sigh3 at p7_3b
    show natsumi2_sleep at p7_4b
    show natsumi2 thinking1 at p7_4b
    show yoshinori_camp at p7_6b
    show yoshinori normal1 at p7_6b
    voice audio.yoshinori_v_greeting1
    yo "Attention!"
    with flash

    play audio doublewhistle
    play music camping_time loop
    hide yoshinori_camp
    hide yoshinori normal
    show yoshinori2_camp at p7_6b
    show yoshinori2 talking1 at p7_6b
    yo "Wake up, everyone! Wake up!"

    show yoichi_sleep at p7_5b
    show yoichi pain1 at p7_5b
    voice audio.yoichi_v_surprised2b
    yi "GOD DAMN IT!" with vpunch

    voice audio.yoichi_v_rage2
    yi "WOULD YOU SHUT THE HELL UP?!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p7_6b
    show yoshinori grin1 at p7_6b
    voice audio.yoshinori_v_impressed4
    yo "Good! Everyone’s awake here now!"
    yo "I’d like you all to pack your bags! We’ll all be going on a trip!"

    show yoshinori talking1 at p7_6b
    voice audio.yoshinori_v_rush2
    yo "Be finished preparing your things within ten minutes! Don’t forget to pack extra clothes and your swimwear!"
    yo "I will be waiting for all of you outside!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show hiro2_sleep at p5_1
    show hiro2 serious3 at p5_1
    show keitaro2_sleep at p5_2
    show keitaro2 confused2 at p5_2
    show hunter2_sleep at p5_3
    show hunter2 sigh3 at p5_3
    show natsumi2_sleep at p5_4
    show natsumi2 thinking1 at p5_4
    show yoichi_sleep at p5_5
    show yoichi pain1 at p5_5
    with move

    voice audio.hiro_v_question1
    hi "Pack what now..?"

    show hunter2 tired2 at p5_3
    voice audio.hunter_v_sad1
    hu "...Mmmm."

    hide natsumi2_sleep
    hide natsumi2 thinking1
    show natsumi_sleep at p5_4
    show natsumi angry1 at p5_4
    voice audio.natsumi_v_rush2
    n "Guys, let’s go start preparing! We don’t have much time left!"

    hide yoichi_sleep
    hide yoichi pain1
    show yoichi2_sleep at p5_5
    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_whatever1
    yi "Screw this, I’m going back to sleep."

    show keitaro2 worry2 at p5_2
    voice audio.keitaro_v_yoichi6
    k "Yoichi, you can’t be left alone here..!"

    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_agree3a
    yi "FINE! FINE! You people just don’t know when to give up!"

    show hunter2 confused1 at p5_3
    voice audio.hunter_v_worry2b
    hu "Where are we going, Natsumi..?"
    hu "I don’t know what exactly I should pack."

    hide natsumi_sleep
    hide natsumi angry1
    show natsumi2_sleep at p5_4
    show natsumi2 thinking2 at p5_4
    voice audio.natsumi_v_thinking3b
    n "Scoutmaster Yoshi told us to pack extra clothing. We must be going on another camping trip."
    n "I’m really not sure where, but I’m sure they’ll tell us in the assembly!"

    hide yoichi2_sleep
    hide yoichi2 annoyed2
    show yoichi_sleep at p5_5
    show yoichi confused3 at p5_5
    voice audio.yoichi_v_ignored1
    yi "How am I supposed to prepare my things if I don’t even know where I’ll be going?!"

    hide natsumi2_sleep
    hide natsumi2 thinking2
    show natsumi_sleep at p5_4
    show natsumi grin1 at p5_4
    voice audio.natsumi_v_relief1
    n "Don’t worry, Yoichi! I can help you prepare your things if you’re still feeling sleepy!"

    show yoichi annoyed6 at p5_5
    voice audio.yoichi_v_grr3
    yi "Grr! I don’t need your help, Mr. Perfect! I can take care of myself."

    hide yoichi_sleep
    hide yoichi annoyed6
    with dissolve

    show natsumi surprised2 at p5_4
    voice audio.natsumi_v_panic1
    n "A-Ah..! How about you, Hunter? Need my help?"

    show hunter2 compassion1 at p5_3
    voice audio.hunter_v_agree2a
    hu "Yes, please..."

    show natsumi normal1 at p5_4
    voice audio.natsumi_v_encourage1
    n "I’ll leave Hiro to you then, Keitaro! I think he’s still half-asleep! Haha!"

    hide natsumi_sleep
    hide natsumi normal1
    hide hunter2_sleep
    hide hunter2 compassion1
    with dissolve

    show hiro2_sleep at left2
    show hiro2 serious3 at left2
    show keitaro2_sleep at right2
    show keitaro2 talking2 at right2
    with move
    voice audio.keitaro_v_hiro9
    k "Hiro?"

    voice audio.keitaro_v_hiro3
    k "Wake up, Hiro. It’s time to go! We’re going on a trip!"

    show hiro2 tired2 at left2
    voice audio.hiro_v_request2
    hi "I wanna sleep more, Keitaro… Come here, sleep beside me…"

    show keitaro2 compassion1 at right2
    voice audio.keitaro_v_aww1
    k "Aww… You must be really tired from yesterday, huh?"
    k "I’ll go prepare your things for you. But you have to promise me you’ll wake up and get dressed, okay?"

    show hiro2 tired3 at left2
    voice audio.hiro_v_agree3b
    hi "Okay, Keitaro..."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play audio bagdrop
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_morning with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop

    show aiden_camp at left
    show aiden normal1 at left
    show yoshinori_camp2 at center
    show yoshinori normal1 at center
    show yuri_camp_cap at right
    show yuri normal1 at right
    voice audio.yoshinori_v_assemble1
    yo "Alright! Is everybody here?"

    show yuri compassion2 at right
    voice audio.yuri_v_apology1
    yu "We're sorry we had to wake all of you up this early!"

    show aiden laugh2 at left
    voice audio.aiden_v_compassion3c
    a "Don’t worry, guys! It will be all worth it since we’re going to the beach!"

    hide aiden_camp
    hide aiden laugh2
    hide yoshinori_camp2
    hide yoshinori normal1
    hide yuri_camp_cap
    hide yuri compassion2
    with dissolve

    show hunter_camp_cap at p5_5
    show hunter surprised3 at p5_5
    show natsumi_camp at p5_3
    show natsumi normal2 at p5_3
    show keitaro_camp_camera at p5_4
    show keitaro amazed1 at p5_4
    show hiro_camp at p5_2
    show hiro grin2 at p5_2
    show yoichi_camp at p5_1
    show yoichi smile1 at p5_1
    with dissolve

    voice audio.keitaro_v_amazed2
    k "Wow! The beach?!"

    voice audio.hiro_v_excited3
    hi "That sounds exciting! It’s been so long since we last went to an ocean, Keitaro!"

    hide natsumi_camp
    hide natsumi normal2
    show natsumi2_camp at p5_3
    show natsumi2 laugh3 at p5_3
    voice audio.natsumi_v_worry2b
    n "Don’t get too excited, you two! I bet we’ll be going there for an activity, not for leisure."

    hide yoichi_camp
    hide yoichi smile1
    show yoichi2_camp at p5_1
    show yoichi2 confused3 at p5_1
    voice audio.yoichi_v_natsumi2
    yi "There you go again, Mr. Perfect. Could you stop being a killjoy just for once?"

    hide hunter_camp_cap
    hide hunter surprised3
    show hunter2_camp_cap at p5_5
    show hunter2 smile3 at p5_5
    voice audio.hunter_v_laugh1
    hu "No wonder they asked us to bring our swimwear."

    show keitaro excited2 at p5_4
    voice audio.keitaro_v_excited1
    k "I’m so excited! Imagine all the activities we can do there!"

    hide hunter2_camp_cap
    hide hunter2 smile3
    hide natsumi2_camp
    hide natsumi2 laugh3
    hide keitaro_camp_camera
    hide keitaro excited2
    hide hiro_camp
    hide hiro grin2
    hide yoichi2_camp
    hide yoichi2 confused3
    with dissolve

    show aiden_camp at left
    show aiden normal1 at left
    show yoshinori_camp2 at center
    show yoshinori laugh1 at center
    show yuri_camp_cap at right
    show yuri normal1 at right
    with dissolve

    voice audio.yoshinori_v_encourage1
    yo "I’m glad to hear that all of you are pumped up for this!"
    yo "The beach is exclusively reserved for us for a couple days! Isn’t that exciting?!"

    show yuri playful1 at right
    voice audio.yuri_v_excited2
    yu "I know I’m excited! I will get to see all of you half-na-"

    show yoshinori awkward1 at center
    voice audio.yoshinori_v_yuri5a
    yo "Yuri…!"

    show yoshinori awkward2 at center
    voice audio.Yoshinori_v_conjunction1b
    yo "Anyway...! This is all thanks to our camp president, Sir Goro, for arranging this trip with his business partner!"

    show aiden surprised2 at left
    voice audio.aiden_v_surprised2b
    a "Oh! Speaking of which, is Gramps going to come along?"

    show aiden_camp at p4_1
    show aiden surprised2 at p4_1
    show yoshinori_camp2 at p4_2
    show yoshinori awkward2 at p4_2
    show yuri_camp_cap at p4_4
    show yuri playful1 at p4_4
    with move

    show goro2_camp at p4_3
    show goro2 talking7 at p4_3
    with dissolve

    voice audio.goro_v_agree6
    g "Yes. ‘Gramps’ is indeed going to come along."
    g "I was just having a hard time gearing up in this uniform… It’s been quite a while."

    show yuri compassion1 at p4_4
    voice audio.yuri_v_surprised2b
    yu "Wow! It’s been a while since I last saw you wear that uniform, Dad."

    show yoshinori confident1 at p4_2
    voice audio.yoshinori_v_sir1a1
    yo "You look good in it, sir!"

    show goro2 thinking4 at p4_3
    voice audio.goro_v_ignored1
    g "*clears throat*"

    hide aiden_camp
    hide aiden surprised2
    show aiden2_camp at p4_1
    show aiden2 grin1 at p4_1
    voice audio.aiden_v_happy1
    a "Yeah! You look a lot less scary this way, Gramps!"

    show goro2 talking2 at p4_3
    voice audio.goro_v_conjunction1c
    g "ANYWAY!"

    voice audio.goro_v_assemble1b
    g "I want you all to listen!"
    g "When we arrive at our destination, the beach will be clean, and we will leave with it clean."

    show goro2 talking8 at p4_3
    voice audio.goro_v_conjunction3a
    g "No gadgets are allowed, no loitering, no staying up any later than 8:00 PM, no wandering off too far, no-"

    show goro2 surprised3 at p4_3
    show yuri angry1 at p4_4
    voice audio.yuri_v_goro1b
    yu "Dad, you’re being way too strict… We already talked about this."

    show goro2 sigh2 at p4_3
    voice audio.goro_v_sigh3
    g "*sigh* Fine…"

    show goro2 thinking2 at p4_3
    voice audio.goro_v_yoshinori1
    g "Yoshinori, carry on."

    show aiden2 normal1 at p4_1
    show yoshinori surprised1 at p4_2
    hide goro2_camp
    hide goro2 thinking2
    show goro_camp at p4_3
    show goro normal1 at p4_3
    show yuri normal1 at p4_4
    voice audio.yoshinori_v_agree4a
    yo "R-Right..!"

    hide yoshinori_camp2
    hide yoshinori surprised1
    show yoshinori2_camp2 at p4_2
    show yoshinori2 talking2 at p4_2
    yo "So, all of us are going to head towards the beach by foot! I must warn you that it won’t be a walk in the park!"
    yo "We’ll be passing through the forest then through the fields!"
    yo "No one should separate from the main course for any reason! I have assigned a leader for each group to keep an eye on each and every one of you for this hike!"
    yo "Is that clear?!"

    hide yoshinori2_camp2
    hide yoshinori2 talking2
    show yoshinori_camp2 at p4_2
    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_confident1
    yo "We’ll be embarking now! Follow my lead!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound trekking
    $ renpy.pause (2.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show hiro_camp at p4_1
    show hiro normal1 at p4_1
    show keitaro_camp_camera at p4_2
    show keitaro excited1 at p4_2
    show hunter_camp at p4_3
    show hunter normal1 at p4_3
    show natsumi_camp at p4_4
    show natsumi normal2 at p4_4
    voice audio.keitaro_v_excited1
    k "Ahh~ This is so exciting!"

    show natsumi laugh2 at p4_4
    voice audio.natsumi_v_laugh1
    n "Keitaro is adorable when he’s excited like this."

    show hiro laugh2 at p4_1
    voice audio.hiro_v_laugh1
    hi "Haha! He’s always like that, Natsumi! Especially when he tries something new."

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_rush3c
    k "I can’t help it, Hiro! I’ve never taken pictures of the ocean before! I can’t even remember the last time I went to the beach!"

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_agree5a
    n "I’m sure you’re gonna take lots of photos then, Keitaro! This is the perfect time to go to the ocean! "

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p4_3
    show hunter2 thinking1 at p4_3
    voice audio.hunter_v_doubt2
    hu "Umm, guys…? Sorry to interrupt, but I think we’re getting left behind..."

    show natsumi surprised2 at p4_4
    voice audio.natsumi_v_agree3a
    n "Oh, you’re right, Hunter! Let’s pick up the pace! We can’t afford to get lost!"

    show natsumi_camp at p7_7d
    show natsumi surprised2 at p7_7d
    with move

    show hiro talking1 at p4_1
    voice audio.hiro_v_hey2
    hi "Hey, don’t leave us!"

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p4_3
    show hunter talking1 at p4_3
    voice audio.hunter_v_wait2
    hu "Y-Yeah! Wait for me…!"

    show hunter_camp at p7_6d
    show hunter talking1 at p7_6d
    show hiro_camp at p7_5d
    show hiro talking1 at p7_5d
    with move

    show keitaro_camp_camera at p7_4d
    show keitaro talking2 at p7_4d
    with move


    k "Hey, guys! What about Yoichi?!"

    show yoichi_camp at p7_1d
    show yoichi normal1 at p7_1d
    with dissolve

    show keitaro talking1 at p7_4d
    voice audio.keitaro_v_surprised1
    k "Ah, there he is..!"

    hide yoichi_camp
    hide yoichi normal1
    with dissolve

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p7_4d
    show keitaro2 talking2 at p7_4d

    k "W-Where is he going…? He’s headed in a different direction!"

    show keitaro2 confused2 at p7_4d
    k "I should follow him!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show yoichi_camp at left
    show yoichi surprised1 at left
    show keitaro_camp_camera at right
    show keitaro talking2 at right
    voice audio.keitaro_v_wait2
    k "Y-Yoichi, wait up!"

    show yoichi_camp at left2
    show yoichi surprised1 at left2
    show keitaro_camp_camera at right2
    show keitaro talking2 at right2
    with move

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at left2
    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_confused1
    yi "Huh?! You followed me again?!"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at right2
    show keitaro2 awkward2 at right2
    voice audio.keitaro_v_well1
    k "W-Well… the group is heading in the opposite direction… "

    show keitaro2 confused2 at right2
    voice audio.keitaro_v_thinking5b
    k "Don’t tell me you’re planning to go back to camp?"

    show yoichi2 talking4 at left2
    voice audio.yoichi_v_disagree4
    yi "No, stupid! "

    show yuki_normal at left
    show yuki happy at left
    with dissolve

    voice audio.yuki_v_bark1
    y "*bark*"

    if nature_yoichi == True:
        hide keitaro2_camp_camera
        hide keitaro2 confused2
        show keitaro_camp_camera at right2
        show keitaro surprised1 at right2
        voice audio.keitaro_v_surprised6
        k "E-Eh…? Yuki?"

        hide yoichi2_camp
        hide yoichi2 talking4
        show yoichi_camp at left2
        show yoichi annoyed1 at left2
        voice audio.yoichi_v_agree5
        yi "There’s your answer. I sensed Yuki following us, so I had to go after her."
    if nature_yoichi == False:
        show yuki_normal at right3
        show yuki whimper at right3
        with move

        voice audio.yuki_v_whimper1
        y "*whimper*"

        hide keitaro2_camp_camera
        hide keitaro2 confused2
        show keitaro_camp_camera at right2
        show keitaro compassion3 at right2
        voice audio.keitaro_v_aww2
        k "Aww~ You’re so cute!!"

        show keitaro grin2 at right2
        k "You deserve a belly rub!"

        show yuki happybark at right3
        voice audio.yuki_v_bark1
        y "*happy bark*"

        show keitaro talking1 at right2
        voice audio.keitaro_v_laugh4
        k "I guess you were just surprised seeing me the first time, huh?"

        show yoichi2 thinking2 at left2
        voice audio.yoichi_v_thinking2
        yi "Maybe she's going soft on me."

        show keitaro laugh2 at right2
        voice audio.keitaro_v_laugh8
        k "Hehe... I don't mind her being sweet like this~"

        hide keitaro_camp_camera
        hide keitaro laugh2
        show keitaro2_camp_camera at right2
        show keitaro2 confused2 at right2
        voice audio.keitaro_v_confused2
        k "Why is she here though, Yoichi?"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at left2
    show yoichi2 talking3 at left2
    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at right2
    show keitaro surprised1 at right2
    voice audio.yoichi_v_conjunction1a1
    yi "She must’ve broken off her leash when she found out that we were leaving."
    yi "I just need to make sure she’ll stay someplace safe while we’re away."

    show yuki_normal at left
    show yuki happy at left
    with move

    voice audio.yuki_v_bark2
    y "*bark* *bark*"

    show yoichi2 talking1 at left2
    voice audio.yoichi_v_confused1
    yi "H-Huh…? What is it, girl??"

    show yoichi2 sniff1 at left2
    voice audio.yoichi_v_sniff1
    yi "*sniff* *sniff*"

    show yoichi2 thinking1 at left2
    voice audio.yoichi_v_thinking1
    yi "Wait a minute… That smells familiar..."

    show yuki_normal at p4_2
    show yuki normal at p4_2
    show yoichi2_camp at p4_3
    show yoichi2 thinking1 at p4_3
    show keitaro_camp_camera at p4_4
    show keitaro surprised2 at p4_4
    with move

    show yoshinori_camp at p4_1
    show yoshinori surprised1 at p4_1
    with dissolve

    voice audio.yoshinori_v_yoichi2
    yo "Ah! Yoichi! "

    hide yoichi2_camp
    hide yoichi2 thinking1
    show yoichi_camp at p4_3
    show yoichi surprised1 at p4_3
    voice audio.yoichi_v_surprised2
    yi "...!"

    show yuki happy at p4_2
    voice audio.yuki_v_bark3
    y "*bark* "

    show yoshinori laugh2 at p4_1
    voice audio.yoshinori_v_laugh1
    yo "Hahaha! D-Down, girl! "

    voice audio.yuki_v_whimper1
    y "*drool*"

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_doubt1
    yi "What the…?! First Keitaro and now you, Sheriff Brokeback?"

    show yoichi confused1 at p4_3
    voice audio.yoichi_v_worry1a
    yi "What’s wrong, girl? Why are you being so friendly with them?!"

    show yoshinori talking5 at p4_1
    voice audio.yoshinori_v_thinking1
    yo "She must’ve sensed we were going out, Yoichi. That’s probably why she broke off her leash."

    hide yoichi_camp
    hide yoichi confused1
    show yoichi2_camp at p4_3
    show yoichi2 playful2 at p4_3
    voice audio.yoichi_v_sarcastic2
    yi "Thanks for pointing that out, Captain Obvious."

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway! You two really shouldn’t stray off from the group like that! You might get lost!"

    hide yoichi2_camp
    hide yoichi2 playful2
    show yoichi_camp at p4_3
    show yoichi angry2 at p4_3
    voice audio.yoichi_v_apology2
    yi "Pfft! I know this place way better than anyone else at camp! How would I get lost?"

    show yoshinori talking3 at p4_1
    voice audio.yoshinori_v_agree1b
    yo "Well, I guess that’s true… "

    show yoshinori talking6 at p4_1
    yo "But Yoichi, you know the beach we’re heading to is private property, right?"
    yo "If Sir Goro sees Yuki there, he won’t be happy."

    show yoichi annoyed2 at p4_3
    voice audio.yoichi_v_annoyed1
    yi "Tsk! I know that! I’m already trying to get her to go back!"

    show yoichi angry1 at p4_3
    voice audio.yoichi_v_annoyed5e2
    yi "Can’t you understand that she just wants to come with us?! She shouldn’t be left alone for this long in the first place!"

    show yoichi angry5 at p4_3
    yi "Heck! We wouldn’t even need to worry about her if you would just let her stay in the camp!"

    show yoshinori talking5 at p4_1
    voice audio.yoshinori_v_disagree2
    yo "As much as I want to, Yoichi… you know I can’t do that…"

    hide yoichi_camp
    hide yoichi angry5
    show yoichi2_camp at p4_3
    show yoichi2 angry3 at p4_3
    voice audio.yoichi_v_annoyed2
    yi "Tch! Why does Yuki still like you?! You’re the one who threw her out!"

    show yoshinori sigh3 at p4_1
    voice audio.yoshinori_v_sigh1
    yo "*sigh* I knew you’d say something like that…"

    show yoshinori talking3 at p4_1
    voice audio.yoshinori_v_idea1
    yo "How about this, Yoichi – Since it’s already too far for you to bring Yuki back to her usual spot, I’ll let you bring her with us to the beach."

    show yoshinori talking2 at p4_1
    yo "But you have to be extra careful not to let anyone see her, especially Sir Goro."

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_rush2
    yo "Find somewhere safe to put her, and we’ll check up on her when we have time. That should be fine with you, right?"

    show yoichi2 talking4 at p4_3
    voice audio.yoichi_v_agree2a
    yi "That’s fine… I guess…"

    show yoshinori talking3 at p4_1
    voice audio.yoshinori_v_thinking1
    yo "It’s a good thing she didn’t attack Mr. Nagame here, though…"

    show yoichi2 talking1 at p4_3
    voice audio.yoichi_v_conjunction1a1
    yi "Actually, I’m more surprised that she didn’t attack you. She even seemed excited to see you."

    show yoshinori talking1 at p4_1

    yo "W-Well… maybe I just have the same charm with animals that you do! "

    show yoichi2 annoyed1 at p4_3
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh! Whatever! I’ll go find someplace to keep her for now."

    hide yuki_normal
    hide yuki happy
    hide yoichi2_camp
    hide yoichi2 annoyed1
    with dissolve

    show yoshinori_camp at left2
    show yoshinori talking1 at left2
    show keitaro_camp_camera at right2
    show keitaro confused3 at right2
    with move

    voice audio.keitaro_v_yoshinori4
    k "S-Scoutmaster Yoshi… Are you sure it’s okay for Yoichi to wander off alone in the woods like that…?"

    show yoshinori confident1 at left2
    voice audio.yoshinori_v_laugh1
    yo "Don’t worry about him, Keitaro! He’ll be fine! I’ve known Yoichi for a very long time, and I’m confident that he’ll be back with us before you know it!"

    show yoshinori talking1 at left2
    voice audio.yoshinori_v_conjunction5a
    yo "In the meantime, we should regroup with the others. Sir Goro might notice that a couple of people are missing."

    show keitaro talking2 at right2
    voice audio.keitaro_v_yessir1c
    k "Y-Yes, sir!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}After passing through the forest, the team reached the open fields where Scoutmaster Yoshi gathered everyone for an announcement.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_fields_day with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop
    play bgsound windy loop

    show yoshinori_camp at center
    show yoshinori talking1 at center
    voice audio.yoshinori_v_greeting2
    yo "Alright, everyone! We’re going to take a short break! We’re halfway to our destination!"
    yo "Please enjoy the snacks Sir Aiden has prepped for all of you!"

    show yoshinori smile1 at center
    voice audio.yoshinori_v_conjunction6a
    yo "Make sure to replenish your energy! We’ll be continuing our trek after several minutes!"

    hide yoshinori_camp
    hide yoshinori smile1
    with dissolve

    show keitaro_camp_camera at p4_1
    show keitaro normal1 at p4_1
    show hiro2_camp at p4_2
    show hiro2 normal1 at p4_2
    show natsumi_camp at p4_3
    show natsumi talking4 at p4_3
    show hunter_camp at p4_4
    show hunter normal1 at p4_4
    with dissolve

    voice audio.natsumi_v_keitaro1
    n "There you are, Keitaro! You suddenly disappeared a while ago… "

    show hiro2 talking1 at p4_2
    voice audio.hiro_v_agree4c
    hi "Yeah! I thought you were right behind us!"

    show hunter talking3 at p4_4
    voice audio.hunter_v_doubt2
    hu "It’s not Keitaro’s fault that you guys were moving so fast… Even I had trouble keeping up…"

    show natsumi shy2 at p4_3
    voice audio.natsumi_v_compassion4
    n "We were worried about you though, so we told Scoutmaster Yoshi that you got separated from us."

    show hiro2 worry1 at p4_2
    voice audio.hiro_v_thinking3a
    hi "Where did you run off to anyway, Keitaro? "

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at p4_1
    show keitaro2 confused2 at p4_1
    k "{i}(Oh, no! I can’t tell them about Yuki… I promised Yoichi not to tell anyone about that. What should I say?){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Oh, no! I can’t tell them about Yuki… I promised Yoichi not to tell anyone about that. What should I say?){fast}{/i}"
        "I saw Yoichi heading somewhere else.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro2 talking3 at p4_1
            voice audio.keitaro_v_well1
            k "Well, I saw Yoichi heading somewhere else…"

            show keitaro2 talking1 at p4_1
            k "So, I went ahead and followed him…"

            show natsumi talking4 at p4_3
            voice audio.natsumi_v_agree3a
            n "Oh, yeah! I don’t think I remember seeing Yoichi after we left the camp!"

            show hiro2 talking1 at p4_2
            voice audio.hiro_v_panic3
            hi "What? You went looking for that stupid Wolfboy, Keitaro?"

            hide hiro2_camp
            hide hiro2 talking1
            show hiro_camp at p4_2
            show hiro talking3 at p4_2
            hi "You know how wild he is. You could’ve gotten lost looking for him!"

            show natsumi talking2 at p4_3
            voice audio.natsumi_v_but3
            n "It’s a good thing Scoutmaster Yoshi was able to bring you back safe and sound!"

            show hunter talking3 at p4_4
            voice audio.hunter_v_apology5
            hu "We’re sorry again for running off like that… We didn’t mean to leave you behind…"

            hide keitaro2_camp_camera
            hide keitaro2 talking1
            show keitaro_camp_camera at p4_1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_compassion9
            k "It’s okay. I was just worried about Yoichi is all."
        "I was looking for Yoichi.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro2 talking3 at p4_1
            voice audio.keitaro_v_well1
            k "Well… I noticed that Yoichi was gone too…"

            show natsumi talking4 at p4_3
            voice audio.natsumi_v_agree3a
            n "Oh, yeah! I don’t think I saw him after we left the camp!"

            hide keitaro2_camp_camera
            hide keitaro2 talking3
            show keitaro_camp_camera at p4_1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_agree4b
            k "That’s why I went to look for him…"

            show hiro2 talking1 at p4_2
            voice audio.hiro_v_panic3
            hi "What? You went looking for that stupid Wolfboy, Keitaro?"

            hide hiro2_camp
            hide hiro2 talking1
            show hiro_camp at p4_2
            show hiro talking3 at p4_2
            hi "You know how wild he is. You could’ve gotten lost looking for him!"

            show natsumi talking2 at p4_3
            voice audio.natsumi_v_but3
            n "It’s a good thing Scoutmaster Yoshi was able to bring you back safe and sound!"

            show hunter talking3 at p4_4
            voice audio.hunter_v_apology5
            hu "We’re sorry again for running off like that… We didn’t mean to leave you behind…"

            show keitaro talking1 at p4_1
            voice audio.keitaro_v_compassion9
            k "It’s okay. I was just worried about Yoichi is all."
        "I got lost.":
            $ working = True
            $ score_yoichi += 1
            hide keitaro2_camp_camera
            hide keitaro2 confused2
            show keitaro_camp_camera at p4_1
            show keitaro awkward2 at p4_1
            voice audio.keitaro_v_aah2
            k "Ah, it’s just like Hunter said… You guys were moving so fast that I couldn’t keep up."

            show keitaro talking1 at p4_1
            k "Next thing I knew, I was lost."

            hide hiro2_camp
            hide hiro2 worry1
            show hiro_camp at p4_2
            show hiro shy2 at p4_2
            voice audio.hiro_v_playful1a
            hi "Oops! We’re really sorry about that!"

            show natsumi talking3 at p4_3
            voice audio.natsumi_v_but3
            n "It’s a good thing Scoutmaster Yoshi was able to find you, Keitaro."

            show hunter talking2 at p4_4
            voice audio.hunter_v_thinking1
            hu "I just realized, though… Do you guys happen to know where Yoichi is? I don’t think I saw him after we left the camp…"

            hide hiro_camp
            hide hiro shy2
            show hiro2_camp at p4_2
            show hiro2 confident3 at p4_2
            voice audio.hiro_v_compassion2
            hi "Don’t worry about him, Hunter! He’s probably marking his territory in the woods or something! "

            show natsumi laugh1 at p4_3
            voice audio.natsumi_v_laugh2
            n "Haha! That does sound like something Yoichi would do, Hiro."

            show hiro2 talking2 at p4_2
            voice audio.hiro_v_conjunction2c
            hi "Who knows? Maybe he decided not to come on this trip after all!"

            show keitaro talking3 at p4_1
            voice audio.keitaro_v_disagree2
            k "Yoichi wouldn’t do anything like that, I’m sure…"
        "I wanted to take a photo of something.":
            $ working = True
            $ score_yoichi += 1
            show keitaro2 awkward2 at p4_1
            voice audio.keitaro_v_well2
            k "W-Well… I saw something interesting while we were hiking."

            hide keitaro2_camp_camera
            hide keitaro2 awkward2
            show keitaro_camp_camera at p4_1
            show keitaro talking1 at p4_1
            voice audio.hiro_v_laugh2
            hi "Haha! That is so you, Keitaro!"

            show natsumi talking3 at p4_3
            voice audio.natsumi_v_but3
            n "It’s a good thing Scoutmaster Yoshi was able to find you, Keitaro."

            show hunter talking2 at p4_4
            voice audio.hunter_v_thinking1
            hu "I just realized, though… Do you guys happen to know where Yoichi is? I don’t think I saw him after we left the camp…"

            show hiro2 confident3 at p4_2
            voice audio.hiro_v_compassion2
            hi "Don’t worry about him, Hunter! He’s probably marking his territory in the woods or something! "

            show natsumi laugh1 at p4_3
            voice audio.natsumi_v_laugh2
            n "Haha! That does sound like something Yoichi would do, Hiro."

            show hiro2 talking2 at p4_2
            voice audio.hiro_v_conjunction2c
            hi "Who knows? Maybe he decided not to come on this trip after all!"

            show keitaro talking3 at p4_1
            voice audio.keitaro_v_disagree2
            k "Yoichi wouldn’t do anything like that, I’m sure…"

    hide hiro_camp
    hide hiro talking3
    show hiro2_camp at p4_2
    show hiro2 confused1 at p4_2
    voice audio.hiro_v_unimpressed2
    hi "Huh? What’s with you lately, Keitaro? You’ve been so defensive of Wolfboy lately!"

    show hiro2 annoyed2 at p4_2
    hi "And I think you’ve even started to act like him too! Did he brainwash you or something?"

    show keitaro panic2 at p4_1
    voice audio.keitaro_v_hiro5
    k "Eh?! Nothing like that, Hiro! What makes you say that…?"

    show hunter talking2 at p4_4
    voice audio.hunter_v_conjunction4d1
    hu "Well, ever since the sportsfest, they have been spending more time with each other…"

    show hunter talking3 at p4_4
    hu "They must have become better friends since then."

    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at p4_2
    show hiro angry3 at p4_2
    voice audio.hiro_v_ugh2
    hi "Ugh… Keitaro might become a bully like him at this rate!"

    hide hunter_camp
    hide hunter talking3
    show hunter2_camp at p4_4
    show hunter2 shy2 at p4_4
    voice audio.hunter_v_hiro1
    hu "I think you’re overreacting, Hiro… I really can’t imagine Keitaro being like that."

    show hunter2 compassion3 at p4_4
    voice audio.hunter_v_suspicious2
    hu "Maybe Keitaro just really knows how to deal with Yoichi."

    show hiro laugh1 at p4_2
    voice audio.hiro_v_laugh2
    hi "Haha, Keitaro is really good at taming wild animals after all!"

    show hiro talking1 at p4_2
    hi "I know I don’t have the patience to deal with Wolfboy most of the time! "

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_unsure1
    k "I’m not sure about that, Hiro – you and Yoichi actually get along pretty well!"

    show hiro angry1 at p4_2
    voice audio.hiro_v_panic3
    hi "What?! No way! "
    hi "He pisses me off all the time, you know! "

    show natsumi talking1 at p4_3
    voice audio.natsumi_v_unsure2
    n "Well, some people say opposites do attract each other after all!"

    show hiro talking1 at p4_2
    voice audio.hiro_v_annoyed1
    hi "No way I’d ever be attracted to that!"

    show keitaro_camp_camera at p5_2
    show keitaro surprised1 at p5_2
    show hiro_camp at p5_3
    show hiro surprised1 at p5_3
    show natsumi_camp at p5_4
    show natsumi surprised1 at p5_4
    show hunter2_camp at p5_5
    show hunter2 surprised1 at p5_5
    with move

    show aiden_camp at p5_1
    show aiden talking1 at p5_1
    with dissolve

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro_camp_camera at p5_2
    show keitaro surprised1 at p5_2
    voice audio.aiden_v_greeting2
    a "What’s up, scouts?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_greeting2
    k "Hello, Sir Aiden!"

    show aiden thinking1 at p5_1
    voice audio.aiden_v_thinking1
    a "Hmm… Aren’t you guys missing someone?"

    show aiden talking2 at p5_1
    voice audio.aiden_v_surprised2b
    a "Oh! Yoichi isn’t with the squad today~"

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_compassion11
    k "Don’t worry, sir! I’m sure he’ll catch up to us shortly! "

    show hiro annoyed4 at p5_3
    voice audio.hiro_v_scheming1
    hi "Oh, come on! He’s probably out there digging holes or something!"

    show aiden grin2 at p5_1
    voice audio.aiden_v_conjunction1b
    a "Anyway~! I’m sure you’re all exhausted from our trek so far, so I have some refreshments here!"

    hide hunter2_camp
    hide hunter2 surprised1
    show hunter_camp at p5_5
    show hunter talking1 at p5_5
    voice audio.hunter_v_agree2a
    hu "Oh yeah! Some water sounds really nice right now…"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_surprised11
    k "Oh! Can I have two bottles please?"

    show aiden talking1 at p5_1
    voice audio.aiden_v_orderup2
    a "Here you go, buddy! You must be really thirsty, huh?"

    show keitaro smile1 at p5_2
    voice audio.keitaro_v_laugh4
    k "Ah! The other one’s for Yoichi, sir!"

    show aiden wink3 at p5_1
    voice audio.aiden_v_agree3a
    a "Gotcha!"

    show hiro angry1 at p5_3
    voice audio.hiro_v_unimpressed2
    hi "Seriously, Keitaro? You're spoiling him way too much!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p5_3
    show hiro2 angry3 at p5_3
    voice audio.hiro_v_hmph2
    hi "You're doing that on purpose, aren't you?"

    show keitaro panic1 at p5_2
    voice audio.keitaro_v_hiro5
    k "W-What? N-No I’m not, Hiro!"

    show aiden confident2 at p5_1
    voice audio.aiden_v_impressed3a
    a "Oh? Looks like my little chef here is cranky from all that walking! I have just the thing~!"

    hide hiro2_camp
    hide hiro2 angry3
    show hiro_camp at p5_3
    show hiro amazed2 at p5_3
    voice audio.hiro_v_amazed1
    hi "Oh, wow! Sandwiches! You really are the best, Bro-Aiden!"

    show hunter talking2 at p5_5
    voice audio.hunter_v_laugh1
    hu "Your mood sure changes quick when it comes to food, Hiro…"

    hide aiden_camp
    hide aiden confident2
    show aiden2_camp at p5_1
    show aiden2 playful2 at p5_1
    voice audio.aiden_v_scheming2
    a "Hehe~ I made lots of different kinds too, so pick whichever you like~"

    show hunter talking1 at p5_5
    voice audio.hunter_v_doubt2
    hu "Oh, do you have any sweeter sandwiches on you, sir?"

    show aiden2 talking1 at p5_1
    voice audio.aiden_v_agree1a
    a "Of course! I made some PB&Js, and there are even hazelnut-chocolate ones!"

    show hiro craving2 at p5_3
    voice audio.hiro_v_mmm3
    hi "You really are a super-cook, Bro-Aiden! *munch* *munch*"

    show natsumi talking4 at p5_4
    voice audio.natsumi_v_hiro1
    n "Chew your food well, Hiro! You might choke!"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_compassion11
    k "Don’t worry, Natsumi! I’m sure Hiro will be fine! He chows down like this all the time!"

    show aiden2 thinking5 at p5_1
    voice audio.aiden_v_disagree2
    a "But don’t eat too much, little chef. These are for everyone, after all!"

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_idea1
    n "I just had an idea, Sir Aiden! How about we help you distribute them to the other campers?"

    show aiden2 talking4 at p5_1
    voice audio.aiden_v_agree2a
    a "That’d be great, Natsumi! The other scouts are probably hungry as well!"

    hide aiden2_camp
    hide aiden2 talking5
    show aiden_camp at p5_1
    show aiden talking2 at p5_1

    a "Now, follow me, and let’s distribute all these sandwiches!"

    hide aiden_camp
    hide aiden talking2
    hide hiro_camp
    hide hiro craving2
    hide natsumi_camp
    hide natsumi talking1
    hide hunter_camp
    hide hunter talking1
    with moveoutright

    show keitaro_camp_camera at center
    show keitaro smile1 at center
    with move

    show yoshinori2_camp at right2
    show yoshinori2 talking2 at right2
    with dissolve

    voice audio.yoshinori_v_keitaro1
    yo "Keitaro! "

    show keitaro surprised1 at center
    voice audio.keitaro_v_yoshinori1
    k "Ah! Scoutmaster Yoshi!"

    show keitaro_camp_camera at left2
    show keitaro surprised1 at left2
    with move

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at right2
    show yoshinori talking1 at right2
    voice audio.yoshinori_v_thinking1
    yo "Could you hold onto these sandwiches? They’re for Yoichi when he comes back."

    show yoshinori talking3 at right2

    yo "I know he’ll throw a tantrum if he comes back here and there’s no food left."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Sure thing, Scoutmaster Yoshi! I actually have some water for him too!"

    show yoshinori laugh1 at right2
    voice audio.yoshinori_v_impressed5a
    yo "Good, good! I’m sure he’ll appreciate that! Haha!"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_thinking1
    k "Though he sure is taking his time in the woods… Do you think he’s alright?"

    show yoshinori smile1 at right2
    voice audio.yoshinori_v_conjunction4a
    yo "Ah! I-I’m sure he’s on his way back as we speak. "

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_isee2
    k "I see…"

    show yoshinori talking5 at right2
    voice audio.yoshinori_vsy2_line1
    yo "You always seem to be worried about Yoichi, Keitaro. "

    show keitaro2 shy1 at left2
    voice audio.keitaro_vsy2_line1
    k "A-Ahh… Well…"

    show yoshinori panic1 at right2
    voice audio.yoshinori_vsy2_line2
    yo "I don’t mean it in a bad way, though! I just find it unusual for someone to care for Yoichi as much as you do."

    show yoshinori talking5 at right2
    voice audio.yoshinori_vsy2_line3
    yo "He’s not really one of the friendlier campers, after all."

    show yoshinori talking3 at right2
    voice audio.yoshinori_vsy2_line4
    yo "That’s why it’s quite a relief to see him making friends this term!"

    show keitaro2 relief1 at left2
    voice audio.keitaro_vsy2_line2
    k "Ah… It’s true that Yoichi has a unique way of dealing with people… "

    hide keitaro2_camp_camera
    hide keitaro2 relief1
    show keitaro_camp_camera at left2
    show keitaro talking1 at left2
    voice audio.keitaro_vsy2_line3
    k "But it’s just like you told me before, Scoutmaster Yoshi. He’s not a bad guy at all once you get to know him! "

    show yoshinori talking1 at right2
    voice audio.yoshinori_vsy2_line5
    yo "That is true, especially when he’s around his dog! "

    show yoshinori talking6 at right2
    voice audio.yoshinori_vsy2_line6
    yo "It’s too bad Yuki is forbidden inside the camp after her incident last year..."

    show keitaro worry2 at left2
    voice audio.keitaro_vsy2_line4
    k "Oh… Yoichi did tell me about that… He said Yuki bit someone at camp…"

    show yoshinori serious1 at right2
    voice audio.yoshinori_vsy2_line7
    yo "To be honest, it’s really not her fault… Yuki used to be really tame and friendly."

    show yoshinori angry2 at right2
    voice audio.yoshinori_vsy2_line8
    yo "However, I caught some campers throwing rocks at her and she bit one of them in self-defense."

    show keitaro sad2 at left2
    voice audio.keitaro_vsy2_line5
    k "Eh? Why would they do that?!"

    show yoshinori sad2 at right2
    voice audio.yoshinori_vsy2_line9
    yo "Well… Yoichi has always been a bit of a troublemaker. It’s due in part to his attitude he made some enemies at camp last year."

    show yoshinori sad1 at right2
    voice audio.yoshinori_vsy2_line10
    yo "So, those same campers did it out of their spite for Yoichi…"

    hide keitaro_camp_camera
    hide keitaro sad2
    show keitaro2_camp_camera at left2
    show keitaro2 sad4 at left2
    voice audio.keitaro_vsy2_line6
    k "That’s horrible…"

    show yoshinori angry6 at right2
    voice audio.yoshinori_vsy2_line11
    yo "As scoutmaster, I really had no choice but to evict Yuki out of the camp..."

    show yoshinori talking5 at right2
    voice audio.yoshinori_vsy2_line12
    yo "I know it’s been hard for Yoichi to be away from his only friend ever since that day… That’s why I let him visit Yuki from time to time."

    voice audio.yoshinori_vsy2_line13
    yo "Yoichi gets very lonely without her…"

    show keitaro2 sad2 at left2
    voice audio.keitaro_vsy2_line7
    k "I see…"

    show yoshinori talking1 at right2
    voice audio.yoshinori_vsy2_line14
    yo "Anyway, don’t think too much about it, Keitaro! I’m sure you being around him makes him very happy!"

    show yoshinori grin1 at right2
    voice audio.yoshinori_vsy2_line15
    yo "It’s nice that he finally has someone to talk to!"

    show yoichi_camp at p10_1a
    show yoichi normal1 at p10_1a
    with dissolve

    show yoshinori excited1 at right2
    yo "Ah, speaking of the devil, there he is! Why don’t you go and bring him his refreshments?"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_rush2
    yo "And don’t forget to eat your meal too! You’ll need your strength for the rest of the hike!"

    hide keitaro2_camp_camera
    hide keitaro2 sad2
    show keitaro_camp_camera at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_yessir1a
    k "R-Right! Yes, sir!"

    scene cg black with fade
    k "{i}We continued our hike towards the beach as soon as me and Yoichi finished with our snacks… {/i}"
    k "{i}But on the way, I kept thinking about what Scoutmaster Yoshi said about Yoichi and Yuki…{/i}"
    k "{i}It seemed like there’s more to their relationship than I thought…{/i}"
    k "{i}I wondered what else I didn’t know about Yoichi yet…{/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    k "{i}After another hour of walking, the group finally arrived at the destination.{/i}"

    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_beach_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show aiden_camp at p4_1
    show aiden normal1 at p4_1
    show yoshinori_camp2 at p4_2
    show yoshinori normal1 at p4_2
    show yuri_camp_cap at p4_3
    show yuri normal1 at p4_3
    show goro_camp at p4_4
    show goro normal1 at p4_4
    voice audio.yoshinori_v_greeting1
    yo "Attention, scouts! We have officially arrived at our destination!"

    show aiden grin2 at p4_1
    voice audio.aiden_v_amazed2
    a "Awesome! It’s just how I imagined it would be!"

    show yuri laugh2 at p4_3
    voice audio.yuri_v_laugh1a3
    yu "Isn’t this place truly marvelous?!"

    hide aiden_camp
    hide aiden grin2
    hide yoshinori_camp2
    hide yoshinori normal1
    hide yuri_camp_cap
    hide yuri laugh2
    hide goro_camp
    hide goro normal1
    with dissolve

    show hunter_camp_cap at p5_1
    show hunter surprised3 at p5_1
    show natsumi_camp at p5_2
    show natsumi normal2 at p5_2
    show keitaro_camp_camera at p5_3
    show keitaro amazed2 at p5_3
    show hiro_camp at p5_4
    show hiro amazed1 at p5_4
    show yoichi_camp at p5_5
    show yoichi smile1 at p5_5
    with dissolve

    voice audio.keitaro_v_amazed1
    k "This place is amazing!!!"

    show keitaro wink2 at p5_3
    k "I need to take a picture!!!"

    play sound camerashot
    with flash

    voice audio.keitaro_v_goodshot3
    k "What a good shot!"

    hide hiro_camp
    hide hiro amazed1
    show hiro2_camp at p5_4
    show hiro2 compassion3 at p5_4
    voice audio.hiro_v_laugh2
    hi "Haha! Don’t take too many pictures, Keitaro! You don’t wanna run out of film! "

    show natsumi talking1 at p5_2
    voice audio.natsumi_v_agree3a
    n "Yeah! I’m sure there are plenty of amazing things you’ll get to take pictures of!"

    show hunter smile2 at p5_1
    voice audio.hunter_v_laugh2
    hu "This is my first time going to an actual beach…"

    hide yoichi_camp
    hide yoichi smile1
    show yoichi2_camp at p5_5
    show yoichi2 confused1 at p5_5
    show hunter shy2 at p5_1
    voice audio.yoichi_v_unsure2
    yi "Seriously, Twinkerbell? Just what kind of godforsaken place did you come from?"
    yi "Did your parents trap you in the basement all these years or something?"

    show natsumi angry1 at p5_2
    voice audio.natsumi_v_yoichi1
    n "Don’t be mean to Hunter, Yoichi!"

    show yoichi2 tired3 at p5_5
    voice audio.yoichi_v_whatever1
    yi "Ugh! He was asking for it!"

    show keitaro excited2 at p5_3
    voice audio.keitaro_v_excited3
    k "Guys! I can’t wait to take a swim..!"

    show hunter_camp_cap at p7_1a
    show hunter shy2 at p7_1a
    show natsumi_camp at p7_2a
    show natsumi confused1 at p7_2a
    show hiro2_camp at p7_4a
    show hiro2 compassion3 at p7_4a
    show keitaro_camp_camera at p7_3a
    show keitaro excited2 at p7_3a
    show yoichi2_camp at p7_5a
    show yoichi2 tired3 at p7_5a
    with move

    show seto_camp at p7_6a
    show seto talking3 at p7_6a
    show felix_camp at p7_7a
    show felix normal3 at p7_7a
    with dissolve

    voice audio.seto_v_amazed1
    s "I know, right?! I never thought they’d bring us to an actual beach!"

    show keitaro grin2 at p7_3a
    voice audio.keitaro_v_greeting4a
    k "Oh hey, guys!"

    show natsumi talking1 at p7_2a
    voice audio.natsumi_v_laugh2
    n "All that walking sure paid off, huh?"

    show felix tired1 at p7_7a
    voice audio.felix_v_unwell1
    f "I can’t feel my legs anymore…"
    f "I wish they’d provide us a cottage to stay in for a while, or maybe even a villa!"

    show yoichi2 annoyed3 at p7_5a
    voice audio.yoichi_v_unimpressed3
    yi "Don’t be stupid! We’re campers! Not tourists!"

    show felix confused2 at p7_7a
    voice audio.felix_v_surprised1b
    f "But isn’t this a resort…?"

    show seto talking2 at p7_6a
    voice audio.seto_v_disagree1b
    s "This is just a regular seaside, Felix. Don’t expect civilization here."

    show felix worry2 at p7_7a
    voice audio.felix_v_sad1
    f "Aww… I wanna go home now… "
    f "It’s so hot here… I miss my air-conditioning back at home…"

    show yoichi2 annoyed2 at p7_5a
    voice audio.yoichi_v_ignored1
    yi "Oh my god, would somebody shut Snowball up?! He sounds like a spoiled brat!"

    show felix sad3 at p7_7a
    voice audio.felix_v_thinking1c
    f "If only I knew it would be this hot out here, I would’ve brought my sunblock with me."

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p7_5a
    show yoichi rage2 at p7_5a
    voice audio.yoichi_v_rage1
    yi "WOULD YOU STOP COMPLAI-"

    show hiro2_camp at p7_5a
    show hiro2 compassion3 at p7_5a
    show yoichi_camp at p7_4a
    show yoichi rage2 at p7_4a
    with move

    hide hiro2_camp
    hide hiro2 compassion3
    show hiro_camp at p7_5a
    show hiro_sweat1 at p7_5a
    show hiro talking1 at p7_5a
    hide yoichi_camp
    hide yoichi rage2
    show yoichi2_camp at p7_4a
    show yoichi2 pain1 at p7_4a

    voice audio.yoichi_v_cringe1a2
    yi "Mmngkk!!"

    voice audio.hiro_v_felix3
    hi "Don’t listen to him, Felix! He’s just cranky because he didn’t get enough sleep! Isn’t that right, Wolfboy?"

    show yoichi2 pain1 at p7_4a
    voice audio.yoichi_v_surprised2a
    yi "GAH! Let go of me, Torch-head!"

    show seto laugh1 at p7_6a
    voice audio.seto_v_laugh1b
    s "HAHAHA! You two are funny!"

    hide hunter_camp_cap
    hide hunter shy2
    show hunter2_camp_cap at p7_1a
    show hunter2 sigh2 at p7_1a
    voice audio.hunter_v_sigh1
    hu "*sigh* They’re always like that."

    hide hiro_sweat1
    show hiro grin3 at p7_5a
    voice audio.hiro_v_yoichi1
    hi "That’s a good Wolfboy! Now, sit!"

    hide yoichi2_camp
    hide yoichi2 pain1
    show yoichi_camp at p7_4a
    show yoichi pain1 at p7_4a
    voice audio.yoichi_v_rage3
    yi "Shut up, Torch-head, or I’ll bury you six feet under the ground!"

    show hiro playful2 at p7_5a
    voice audio.hiro_v_sarcastic3
    hi "Try it then!"

    show keitaro compassion1 at p7_3a
    voice audio.keitaro_v_worry1c
    k "Calm down, you two."

    show keitaro grin1 at p7_3a
    k "We’re here to have fun together!"

    hide hiro_camp
    hide hiro playful2
    show hiro2_camp at p7_5a
    show hiro2 talking2 at p7_5a
    voice audio.hiro_v_rush3
    hi "Oh yeah! What are we all waiting for? Let’s go swim!"

    hide natsumi_camp
    hide natsumi confused1
    show natsumi2_camp at p7_2a
    show natsumi2 talking3 at p7_2a
    voice audio.natsumi_v_wait4
    n "Not so fast, Hiro. We’re here to do some serious activity, remember?"
    n "The scoutmasters haven’t given us any new orders yet. We’ll still have to set up a camp before we take a dip."

    voice audio.goro_v_assemble1b
    g "Listen! All of you!"

    hide hunter2_camp_cap
    hide hunter2 sigh2
    hide natsumi2_camp
    hide natsumi2 talking3
    hide keitaro_camp_camera
    hide keitaro grin1
    hide hiro2_camp
    hide hiro2 talking2
    hide yoichi_camp
    hide yoichi pain1
    hide seto_camp
    hide seto laugh1
    hide felix_camp
    hide felix sad3
    with dissolve

    show aiden_camp at p4_1
    show aiden normal1 at p4_1
    show yoshinori_camp2 at p4_2
    show yoshinori normal1 at p4_2
    show goro2_camp at p4_3
    show goro2 talking5 at p4_3
    show yuri_camp_cap at p4_4
    show yuri normal1 at p4_4
    with dissolve

    g "I want all of you to be reminded that this place is privately owned! So that means we’re going to take care of it! I don’t want to see any litter scattered around!"

    show goro2 talking8 at p4_3
    voice audio.goro_v_request1
    g "Remember that no one should wander off away from our campsite! "
    g "The waters may look shallow and calm, but extra precautions must be observed! No swimming beyond thirty meters away from the shorelines!"

    voice audio.goro_v_conjunction3c
    g "Night swimming is most definitely not allowed! And-"

    show goro2 surprised3 at p4_3
    show yuri compassion2 at p4_4
    voice audio.yuri_v_goro1b
    yu "Dad…! Let the campers have fun!"

    voice audio.yuri_v_btw1
    yu "We’re glad to announce to all of you that there will be no activity for this trip!"

    hide yoshinori_camp2
    hide yoshinori normal1
    show yoshinori2_camp2 at p4_2
    show yoshinori2 talking1 at p4_2
    voice audio.yoshinori_v_happy4b1
    yo "This is a full, fun-only vacation that we, your scoutmasters, have prepared for all of you!"
    yo "Since you’ve all shown true sportsmanship and unity through our last major activity. We’ve decided to give all of you this vacation!"

    hide aiden_camp
    hide aiden normal1
    show aiden2_camp at p4_1
    show aiden2 pain2 at p4_1
    voice audio.aiden_v_surprised3a
    a "GAH! I can’t wait any longer! "

    voice audio.aiden_v_goodbye1
    a "Imma go ahead and strip off now! I wanna be the first one to take a dip!"

    show yuri fangirl6 at p4_4
    voice audio.yuri_v_yesplease1a
    yu "YES! GO AHEAD, AIDEN! PLEASE!"

    hide yoshinori2_camp2
    hide yoshinori2 talking1
    show yoshinori_camp2 at p4_2
    show yoshinori awkward2 at p4_2
    show yoshinori_sweat1 at p4_2
    voice audio.yoshinori_v_thinking1
    yo "Aren’t you two far more excited than the campers?"

    hide yuri_camp_cap
    hide yuri fangirl6
    show yuri2_camp_cap at p4_4
    show yuri2 fangirl2 at p4_4
    voice audio.yuri_v_kyaa2
    yu "How can I not be?! I can already imagine all the boys in their skimpy swimsuits!"

    show aiden2 excited1 at p4_1
    voice audio.aiden_v_rush3a
    a "C’mon, Yuri! Let’s get changed!"

    show goro2 surprised4 at p4_3
    voice audio.goro_v_hey1b
    g "Wait! You can’t change clothes with my daughter! What are you thinking?!"

    show aiden2 annoyed4 at p4_1
    voice audio.aiden_v_sigh3c
    a "Fine, fine… You don’t have to yell… Sheeesh."

    hide aiden2_camp
    hide aiden2 annoyed4
    with dissolve

    show yuri2 fangirl9 at p4_4
    voice audio.yuri_v_wait1c
    yu "NO, AIDEN! WAIT FOR ME! I WANT TO SEE!!!"

    show yoshinori surprised1 at p4_2
    voice audio.yoshinori_v_surprised1b
    yo "W-Wait! Who will help me with setting up the ten-"

    hide yuri2_camp_cap
    hide yuri2 fangirl9
    with dissolve

    hide goro2_camp
    hide goro2 surprised4
    show goro_camp at p4_3
    show goro sigh3 at p4_3
    voice audio.goro_v_sigh3
    g "*sigh* Those two still act like children…"

    show goro talking1 at p4_3
    voice audio.goro_v_yoshinori7
    g "Yoshinori, I’ll help you with setting up the tents."

    hide yoshinori_sweat1
    show yoshinori surprised1 at p4_2
    voice audio.yoshinori_v_sir1a2
    yo "A-Alright, sir! I appreciate the help!"

    show yoshinori talking4 at p4_2
    voice audio.yoshinori_v_panic1
    yo "*clears throat*"

    hide yoshinori_camp2
    hide yoshinori talking4
    show yoshinori2_camp2 at p4_2
    show yoshinori2 talking1 at p4_2
    voice audio.Yoshinori_v_conjunction1b
    yo "As I was saying! All of you campers may change into your swimwear now and enjoy the place!"
    yo "I will set up a spot where you can leave all your belongings!"

    show yoshinori2 grin1 at p4_2
    voice audio.yoshinori_v_goodbye3a
    yo "That will be all for now! Dismissed!"

    hide yoshinori2_camp2
    hide yoshinori2 talking1
    hide goro_camp
    hide goro talking1
    with dissolve

    show hunter_camp_cap at p7_1d
    show hunter surprised3 at p7_1d
    show natsumi_camp at p7_2d
    show natsumi surprised1 at p7_2d
    show keitaro_camp_camera at p7_3d
    show keitaro amazed2 at p7_3d
    show hiro_camp at p7_4d
    show hiro amazed1 at p7_4d
    show yoichi_camp at p7_5d
    show yoichi smile1 at p7_5d
    show seto_camp at p7_6d
    show seto normal1 at p7_6d
    show felix_camp at p7_7d
    show felix normal1 at p7_7d
    with dissolve

    voice audio.keitaro_v_amazed4
    k "I can’t believe it! This was a surprise vacation all along?!"

    show yoichi playful3 at p7_5d
    voice audio.yoichi_v_hah2
    yi "Hah! In your face, Mr. Perfect!"

    show natsumi surprised2 at p7_2d
    voice audio.natsumi_v_impressed1
    n "T-This has never happened before…!"

    show hunter talking5 at p7_1d
    voice audio.hunter_v_isee1
    hu "The scoutmasters must have really recognized our efforts during the sportsfest."
    hu "It’s all thanks to you, Keitaro."

    show keitaro compassion3 at p7_3d
    voice audio.keitaro_v_stopit1
    k "I already told you guys, we all did this together!"

    show hiro grin1 at p7_4d
    voice audio.hiro_v_amazed3
    hi "So, this was the prize after all! In the end, everyone gets to be the winner!"

    show yoichi grin1 at p7_5d
    voice audio.yoichi_v_impatient2
    yi "Enough with the small talk! Let’s go have some fun!"

    show keitaro grin1 at p7_3d
    voice audio.keitaro_v_rush2
    k "Alright! Let’s go get changed then!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_beach_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesday loop

    show yoichi_swim at right2
    show yoichi playful1 at right2
    show keitaro_swim at left2
    show keitaro normal1 at left2
    voice audio.yoichi_v_hah2
    yi "Hah! Looks like we’re the first ones to get changed!"

    show yoichi confident3 at right2
    yi "They’re probably busy trying to get those baggy swimsuits on, unlike mine! "

    hide keitaro_swim
    hide keitaro normal1
    show keitaro2_swim_blush1 at left2
    show keitaro2 shy1 at left2
    k "{i}(Just when I thought I wouldn’t see Yoichi any more exposed than he was during the sportsfest… He’s barely wearing anything!){/i}"
    k "{i}(Though I have to admit… his swimwear is so sexy that I can’t help but look..!){/i}"
    k "{i}(From his big arms and chest, rock-hard abs, down to that purple bush peeking out of his swimwear…){/i}"
    k "{i}(And those trunks are really tight on him too! I can see his—){/i}"

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_hey2
    yi "Hey! My eyes are up here!"

    hide keitaro2_swim_blush1
    hide keitaro2 shy1
    show keitaro_swim_blush1 at left2
    show keitaro panic2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah! I’m sorry, Yoichi! W-What were you saying?"

    show yoichi playful3 at right2
    voice audio.yoichi_v_annoyed5b1
    yi "Jeez, it’s so obvious that you were staring at my crotch."

    hide yoichi_swim
    hide yoichi playful3
    show yoichi2_swim at right2
    show yoichi2 playful1 at right2
    yi "If you wanted to screw around, you could just ask!"

    show keitaro shy2 at left2
    voice audio.keitaro_v_question5
    k "W-What?! I-It’s not like that…! I-I was just looking at… umm…"

    hide yoichi2_swim
    hide yoichi2 playful1
    show yoichi_swim at right2
    show yoichi annoyed4 at right2
    voice audio.yoichi_v_unsure1
    yi "Oh, come on! Don’t try and make up some lame excuse!"

    hide yoichi_swim
    hide yoichi annoyed4
    show yoichi2_swim at right2
    show yoichi2 talking3 at right2
    voice audio.yoichi_v_hehe1
    yi "I can’t blame you for spacing out when you’re looking at a body like mine~"

    show keitaro worry2 at left2
    voice audio.keitaro_v_yoichi5
    k "Not that I’m complaining but… your swimsuit looks really small on you… I can see almost everything… "

    show yoichi2 playful3 at right2
    voice audio.yoichi_v_hah2
    yi "Hah! If you look this good, you’ve gotta show it off!"

    hide yoichi2_swim
    hide yoichi2 playful3
    show yoichi_swim at right2
    show yoichi playful1 at right2
    yi "Heck, if those scoutmasters would let me I’d just go full-on nude!"

    show keitaro awkward2 at left2
    voice audio.keitaro_v_thinking1
    k "I don’t think I’d know what to do if they let you…"

    show yoichi playful3 at right2
    voice audio.yoichi_v_conjunction1a1
    yi "Well, since you obviously can’t take your eyes off me - I’ll let you do way more than touch~! "

    show yoichi playful1 at right2
    voice audio.yoichi_v_howbout2
    yi "So… wanna taste my sausage this time?"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "So… wanna taste my sausage this time?{fast}"
        "Free sample?":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro_swim_blush1
            hide keitaro awkward2
            show keitaro2_swim_blush1 at left2
            show keitaro2 grin2 at left2
            voice audio.keitaro_v_sure1
            k "Free sample?"

            hide yoichi_swim
            hide yoichi playful1
            show yoichi2_swim at right2
            show yoichi2 annoyed2 at right2
            voice audio.yoichi_v_sarcastic2
            yi "Duh!"

            show keitaro2 talking1 at left2

            k "O-Okay then…"

            show keitaro2 talking2 at left2

            k "*opens mouth* Aaah…."

            hide yoichi2_swim
            hide yoichi2 annoyed2
            show yoichi_swim at right2
            show yoichi annoyed1 at right2
            voice audio.yoichi_v_cringe1c2
            yi "Hngh! What the hell, Keitaro?! You’re making me cringe!"
        "Hotdog!":
            $ working = True
            $ score_yoichi += 1
            show keitaro talking1 at left2
            voice audio.keitaro_v_sure1
            k "Hotdog~!"

            show yoichi laugh3 at right2
            voice audio.yoichi_v_happy1
            yi "HAHAHA! What the hell, Keitaro?!" with vpunch

            show yoichi talking1 at right2
            yi "Man, you might just be a lot more pervy than I thought you are!"

            show keitaro angry1 at left2
            voice audio.keitaro_v_hey2
            k "H-Hey…! I was just trying to play along…"

            show keitaro angry3 at left2

            k "A-And you offered it to me, didn’t you?!"
        "If you say so.":
            $ score_yoichi += 1
            $ working = True
            show keitaro thinking2 at left2
            voice audio.keitaro_v_agree5c
            k "Umm… W-Well… if you say so…"

            hide keitaro_swim_blush1
            hide keitaro thinking2
            show keitaro2_swim_blush1 at left2
            show keitaro2 thinking2 at left2
            voice audio.keitaro_v_thinking1
            k "I guess… Umm…"

            show yoichi laugh1 at right2
            voice audio.yoichi_v_happy1
            yi "GAHAHAHA!!!" with vpunch

            show yoichi talking2 at right2
            voice audio.yoichi_v_omg2
            yi "You’re so predictable, Keitaro! "
        "Stuff it in my mouth please.":
            $ working = True
            $ score_yoichi += 2
            show keitaro talking1 at left2
            voice audio.keitaro_v_agree2
            k "Yes! Stuff it in my mouth please!"

            show yoichi talking1 at right2
            voice audio.yoichi_v_doubt2
            yi "What the- I knew you were perverted but I didn’t know you were this thirsty."

            show keitaro angry1 at left2

            k "H-Hey! Come on! You offered, didn’t you?!"

            show yoichi laugh1 at right2
            voice audio.yoichi_v_happy1
            yi "GAHAHAHA!!!" with vpunch

            show yoichi talking2 at right2
            voice audio.yoichi_v_omg2
            yi "You’re so predictable, Keitaro! "
    show yoichi talking4 at right2
    voice audio.yoichi_v_insult2
    yi "Did you forget we’re out in the open here? Or maybe you’re the type that wants everyone to see?"

    hide keitaro_swim_blush1
    hide keitaro2_swim_blush1
    hide keitaro angry1
    hide keitaro angry3
    hide keitaro2 thinking2
    hide keitaro2 talking2
    show keitaro_swim at left2
    show keitaro angry1 at left2
    voice audio.keitaro_v_hey1
    k "H-Hey! Stop messing with me, Yoichi!"

    hide yoichi_swim
    hide yoichi talking4
    show yoichi2_swim at right2
    show yoichi2 grin1 at right2
    voice audio.yoichi_v_conjunction1a1
    yi "Well, like I said – I can’t blame you~ You’re like a dog without a bone!"

    hide keitaro_swim
    hide keitaro angry1
    show keitaro2_swim at left2
    show keitaro2 sigh2 at left2
    voice audio.keitaro_v_sigh5
    k "*sigh* Now, I’m the dog?"

    show yoichi2 playful1 at right2
    voice audio.yoichi_v_hehe3
    yi "Don’t worry~ Just be a good boy, and I’ll give you your treat later~!"

    show keitaro2 shy1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ahh…"

    show keitaro2_swim at p5_2
    show keitaro2 shy1 at p5_2
    show yoichi2_swim at p5_3
    show yoichi2 playful1 at p5_3
    with move

    show hiro_swim at p5_1
    show hiro normal2 at p5_1
    show natsumi_swim at p5_4
    show natsumi normal1 at p5_4
    show hunter_swim at p5_5
    show hunter smile1 at p5_5
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Hey, there! You guys ready to swim?"

    hide keitaro2_swim
    hide keitaro2 shy1
    show keitaro_swim at p5_2
    show keitaro surprised1 at p5_2
    voice audio.keitaro_v_surprised11
    k "Oh! Natsumi! Hunter!"

    show hunter compassion2 at p5_5
    voice audio.hunter_v_apology5
    hu "I’m sorry we took so long. I had to put on some sunscreen before swimming."

    show yoichi2 playful3 at p5_3
    voice audio.yoichi_v_hah2
    yi "What a bunch of sissies! A little sunlight wouldn’t kill you."

    show natsumi talking4 at p5_4
    voice audio.natsumi_v_yoichi3
    n "Yoichi, it’s only natural to put on some sunscreen before going to the beach. Getting sunburnt can be very painful!"

    hide yoichi2_swim
    hide yoichi2 playful3
    show yoichi_swim at p5_3
    show yoichi grin1 at p5_3
    voice audio.yoichi_v_apology2
    yi "Psh! You wouldn’t have to worry about sunburn if you actually spent time outside like me! You guys are like a bunch of old ladies!"

    show hunter talking1 at p5_5
    voice audio.hunter_v_laugh1
    hu "It seems like Yoichi always has a comeback for whatever you say, Natsumi…"

    show hiro angry1 at p5_1
    voice audio.hiro_v_ugh2
    hi "Just ignore that stupid Wolfboy! That’s probably all there is in that animal brain of his."

    show yoichi angry1 at p5_3
    voice audio.yoichi_v_hey2
    yi "Hey! At least I actually have a brain! You’re the real airhead around here!"

    show hiro angry4 at p5_1
    voice audio.hiro_v_angry3
    hi "Why you! Grr!!"

    play music foolish_trio loop
    show hiro_swim at p8_1
    show hiro surprised2 at p8_1
    show keitaro_swim at p8_3
    show keitaro surprised1 at p8_3
    show yoichi_swim at p8_5
    show yoichi normal1 at p8_5
    show natsumi_swim at p8_2
    show natsumi surprised1 at p8_2
    show hunter_swim at p8_4
    show hunter normal1 at p8_4
    with move

    show taiga_swim at p8_7
    show taiga normal3 at p8_7
    with dissolve

    voice audio.taiga_v_greeting1b
    t "Hey, dweebs!"

    voice audio.keitaro_v_taiga2
    k "Taiga...!"

    hide hiro_swim
    hide hiro surprised2
    show hiro2_swim at p8_1
    show hiro2 confused1 at p8_1
    voice audio.hiro_v_question1
    hi "Huh? What do you want from us?"

    hide taiga_swim
    hide taiga normal3
    show taiga2_swim at p8_7
    show taiga2 confused1 at p8_7
    voice audio.taiga2_v_doubt1b
    t "Is that how you greet your new ‘friend’?"

    hide hiro2_swim
    hide hiro2 confused1
    show hiro_swim at p8_1
    show hiro pout1 at p8_1
    voice audio.hiro_v_hmph2
    hi "Hmph! You started it by calling us dweebs!"

    hide hunter_swim
    hide hunter normal1
    show hunter2_swim at p8_4
    show hunter2 confused2 at p8_4
    voice audio.hunter_v_confused3
    hu "What does ‘dweeb’ even mean…?"

    show hiro pout2 at p8_1
    voice audio.hiro_v_annoyed4
    hi "I dunno either. But it sounds annoying."

    show yoichi laugh1 at p8_5
    voice audio.yoichi_v_hah2
    yi "Hah! I know why this guy is here! He’s trying to impress Keitaro with that flashy swimsuit!"

    hide taiga2_swim
    hide taiga2 confused1
    show taiga3_swim at p8_7
    show taiga panic4 at p8_7
    voice audio.taiga2_v_denial1a
    t "W-What...?! That’s not...!"

    hide yoichi_swim
    hide yoichi laugh1
    show yoichi2_swim at p8_5
    show yoichi2 playful2 at p8_5
    voice audio.yoichi_v_agree8c1
    yi "I have to admit, even though you’re thin, you got some good muscles too!"
    yi "I guess I can consider you as competition!"

    show eduard_swim at p8_6
    show eduard annoyed1 at p8_6
    show lee_swim at p8_8
    show lee swim5 at p8_8
    with dissolve

    voice audio.eduard_v_doubt1
    e "Seriously?! Taiga won’t be competing with the likes of you!"

    voice audio.lee_v_insult1a
    l "You inferior creatures don’t even deserve Taiga’s presence!"

    hide natsumi_swim
    hide natsumi shy2
    show natsumi2_swim at p8_2
    show natsumi2 sigh1 at p8_2
    voice audio.natsumi_v_sigh1
    n "*sigh* Here we go again…"

    show eduard confused2 at p8_6
    voice audio.eduard_v_agree4b
    e "Can’t you all see how magnificent Taiga’s physique is?!"

    show lee swim2 at p8_8
    voice audio.lee_v_taigaisthebest2
    l "He’s got the right amount of muscles balanced all throughout his lean body…!"

    show eduard laugh6 at p8_6
    voice audio.eduard_v_impressed2
    e "Let’s not forget the intricate detail on his premium swimwear. It truly displays Taiga’s boldness and fierceness!"

    show eduard relief3 at p8_6
    voice audio.eduard_v_hashtag2b
    e "How can someone be graced with such perfection?!"


    hide taiga3_swim
    hide taiga panic4
    show taiga2_swim at p8_7
    show taiga2 shy3 at p8_7
    voice audio.taiga_v_edlee6
    t "E-Eduard! Lee!! "

    show keitaro grin1 at p8_3
    voice audio.keitaro_v_agree2
    k "I agree, Taiga. You do look good in those trunks!"

    hide taiga2_swim
    hide taiga2 shy2

    show taiga2_swim_blush1 at p8_7
    show taiga2 pain1 at p8_7

    voice audio.taiga_v_disagree3
    t "WHAT?! SHUT UP!"
    t "I didn’t come here to get stupid compliments!"

    hide taiga2_swim_blush1

    hide taiga2 panic4
    show taiga2_swim at p8_7
    show taiga2 awkward2 at p8_7

    hide hiro_swim
    hide hiro pout2
    show hiro2_swim at p8_1
    show hiro2 annoyed2 at p8_1
    voice audio.hiro_v_conjunction5
    hi "Speaking of which, what in the world are those two minions wearing?"

    hide yoichi2_swim
    hide yoichi2 playful2
    show yoichi_swim at p8_5
    show yoichi relief2 at p8_5
    voice audio.yoichi_v_happy7
    yi "BWAHAHA! I was just going to say that!!!"

    show natsumi2 compassion2 at p8_2
    show hunter2 compassion2 at p8_4
    voice audio.hunter_v_laugh2
    hu "*giggle*"

    show eduard surprised2 at p8_6
    voice audio.eduard_v_surprised1c
    e "*gasp* Are you people mocking ME?!"

    hide yoichi_swim
    hide yoichi relief2
    show yoichi2_swim at p8_5
    show yoichi2 playful1 at p8_5
    voice audio.yoichi_v_eduard1a1
    yi "Not just you, Spaghetti-boy! Four-eyes too!"

    show eduard surprised1 at p8_6
    voice audio.eduard_v_rage2
    e "W-Wha! HOW DARE YOU?!"
    e "My swimsuit is premium fabric, fully embellished with prismatic glitter!"

    show eduard confident4 at p8_6
    voice audio.eduard_v_boastful1
    e "With just minimal light, it reflects the fabulous colors of the rainbow!"

    voice audio.eduard_v_insult1b
    e "I understand how people like you who have zero fashion sense would not be able to see the beauty of my astonishing swimsuit!"

    show natsumi2 thinking1 at p8_2
    voice audio.natsumi_v_thinking1
    n "Did you just say glitter? Won’t that come off if you stay in the water too long?"

    show eduard angry4 at p8_6
    voice audio.eduard_v_celebrate2
    e "Oh my god! Can you not see that is exactly why I’m bringing this trendy flamingo float?"

    show hiro2 compassion3 at p8_1
    voice audio.hiro_v_laugh1
    hi "That’s not trendy at all. Only babies use floats!"

    hide yoichi2_swim
    hide yoichi2 playful1
    show yoichi_swim at p8_5
    show yoichi grin2 at p8_5
    voice audio.yoichi_v_happy6
    yi "HAHAHA! High five, Torch-head!"

    show eduard surprised1 at p8_6
    voice audio.eduard_v_apology1
    e "Why you little!"

    show yoichi_swim at p8_5
    show yoichi playful3 at p8_5
    show natsumi2_swim at p8_2
    show natsumi2 thinking1 at p8_2
    show hunter2_swim at p8_4
    show hunter2 compassion2 at p8_4
    with move

    voice audio.yoichi_v_unsure4
    yi "Little...? Are you sure about that, Spaghetti-boy?"

    show eduard surprised3 at p8_6
    voice audio.eduard_v_surprised1b
    e "*gasp*"


    show yoichi playful1 at p8_5
    voice audio.yoichi_v_hehe1
    yi "You want a taste of how big this is, huh?"

    voice audio.eduard_v_panic2
    e "Oh no… He’s hot...!"

    hide yoichi_swim
    hide yoichi playful1
    show yoichi2_swim at p8_5
    show yoichi2 playful3 at p8_5
    show eduard pain1 at p8_6
    voice audio.eduard_v_lee4
    e "L-Lee...! Help me out here!"

    show lee_swim at p8_6
    show lee swim5 at p8_6
    show eduard_swim at p8_8
    show eduard pain1 at p8_8
    with move

    voice audio.lee_v_angry5a2
    l "B-Back o-off f-f-from E-Eduard...!"

    show yoichi2 sigh1 at p8_5
    voice audio.yoichi_v_sigh1
    yi "*sigh* Being you two must be so sad."

    show lee swim6 at p8_6
    voice audio.lee_v_unimpressed1
    l "You buffoons just aren’t able to comprehend our aesthetic and logic!"

    show yoichi2 annoyed4 at p8_5
    voice audio.yoichi_v_ignored2
    yi "Aesthetic? You look twice as lame as Spaghetti-boy in that clown costume of yours."


    voice audio.lee_v_thinking2b
    l "Why, this swimwear is 100 percent polyester! It’s very durable and very resistant to shrinkage!"
    l "It dries quickly, and is quite resistant to abrasion! And to top all of that, it protects my skin from ultraviolet rays!"

    show natsumi2 compassion2 at p8_2
    voice audio.natsumi_v_unsure2
    n "That sounds high quality indeed… Though, maybe you could’ve chosen a different design…?"

    hide yoichi2_swim
    hide yoichi2 annoyed4
    show yoichi_swim at p8_5
    show yoichi laugh5 at p8_5
    voice audio.yoichi_v_happy5
    yi "HAHAHAHA! I can’t with these guys anymore! HAHAHA!"

    hide taiga2_swim
    hide taiga2 panic4

    show taiga_swim_blush1 at p8_7
    show taiga angry3 at p8_7

    voice audio.taiga_v_edlee7
    t "YOU TWO! Why did you wear these fucking lame-ass suits?!"

    show taiga pain2 at p8_7
    voice audio.taiga_v_thefuck1
    t "I’m out of here! You guys are so fucking embarrassing!!!"

    hide taiga_swim_blush1
    hide taiga pain2

    with dissolve

    show eduard worry2 at p8_8
    voice audio.eduard_v_wait3
    e "Taiga...! Where are you going?!"

    show lee swim5 at p8_6
    voice audio.lee_v_wait1
    l "D-Don’t leave us!"

    hide eduard_swim
    hide eduard worry2
    hide lee_swim
    hide lee swim5
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show hiro2_swim at p5_1
    show hiro2 sigh1 at p5_1
    show keitaro_swim at p5_3
    show keitaro grin1 at p5_3
    show natsumi2_swim at p5_2
    show natsumi2 compassion2 at p5_2
    show hunter2_swim at p5_4
    show hunter2 compassion2 at p5_4
    show yoichi_swim at p5_5
    show yoichi laugh5 at p5_5
    with move

    voice audio.hiro_v_ugh2
    hi "Ugh… Thank goodness they’re gone."

    show hunter2 confused1 at p5_4
    voice audio.hunter_v_unsure5
    hu "Is it just me or was Taiga being friendly to us...?"

    show natsumi2 confused1 at p5_2
    voice audio.natsumi_v_thinking3a
    n "Hmm… You’re right. Perhaps he really changed ever since the sportsfest, huh?"

    hide yoichi_swim
    hide yoichi laugh3
    show yoichi2_swim at p5_5
    show yoichi2 confused1 at p5_5
    voice audio.yoichi_v_confused1
    yi "Huh? No one changes that fast!"

    show keitaro compassion1 at p5_3
    voice audio.keitaro_v_laugh6
    k "It’s a good start, though! I hope we can have fun with him on this vacation!"

    play music coastal_groove loop
    hide hiro2_swim
    hide hiro2 sigh1
    show hiro_swim at p6_2
    show hiro surprised2 at p6_2
    show keitaro_swim at p6_4
    show keitaro surprised3 at p6_4
    hide natsumi2_swim
    hide natsumi2 confused1
    show natsumi_swim at p6_3
    show natsumi surprised1 at p6_3
    show hunter2_swim at p6_5
    show hunter2 normal1 at p6_5
    hide yoichi2_swim
    hide yoichi2 confused1
    show yoichi_swim at p6_6
    show yoichi normal1 at p6_6
    show yuri2_swim at p6_1
    show yuri2 fangirl16 at p6_1
    voice audio.yuri_v_kyaa3
    yu "KYAAAAA!!!!" with vpunch

    voice audio.keitaro_v_panic3
    k "WAH!"

    voice audio.natsumi_v_yuri3
    n "Ms. Yuri...?!"

    hide yuri2_swim
    hide yuri2 fangirl16
    show yuri2_swim_blush1 at p6_1
    show yuri2 fangirl2 at p6_1
    voice audio.yuri_v_relief1b
    yu "I can’t believe my eyes! Am I dead?! Is this heaven?!"
    yu "So many delicious boys served right in front of me!"

    show hunter2 shy2 at p6_5
    voice audio.hunter_v_question3a1
    hu "D-Delicious…?"

    hide yoichi_swim
    hide yoichi normal1
    show yoichi2_swim at p6_6
    show yoichi2 tired2 at p6_6
    voice audio.yoichi_v_sigh3
    yi "*sigh* Am I seriously gonna be part of this mess?"

    hide hiro_swim
    hide hiro surprised2
    show hiro2_swim at p6_2
    show hiro2 tired1 at p6_2
    voice audio.hiro_v_conjunction2d
    hi "We all know where this is going…"

    hide yuri2_swim_blush1
    hide yuri2 fangirl2
    show yuri2_swim at p6_1
    show yuri2 fangirl9 at p6_1
    voice audio.yuri_v_kyaa2
    yu "So much skin glistening under the hot summer sun! This is truly my favorite season!"

    show yuri2 fangirl8 at p6_1
    yu "I’m in paradise!!!"

    show keitaro compassion2 at p6_4
    show keitaro_sweat1 at p6_4
    voice audio.keitaro_v_worry1b
    k "Calm down, Ms. Yuri. You might pass out again..."

    show hiro2_swim at p6_1
    show hiro2 tired1 at p6_1
    show natsumi_swim at p6_2
    show natsumi surprised1 at p6_2
    show yuri2_swim at p6_3
    show yuri2 fangirl16 at p6_3
    with move

    voice audio.yuri_v_kyaa1
    yu "KYAAA!! Cutie Keitaro! You’re two-hundred times cuter in those shorts!"
    yu "You and Hiro almost have the same body! You two must really be made for each other!!!"

    show hiro2 pain3 at p6_1
    voice audio.hiro_v_yuri1
    hi "Ms. Yuri…!"

    show keitaro_swim at p6_4
    show keitaro compassion2 at p6_4
    show yuri2_swim at p6_3
    show yuri2 fangirl10 at p6_3
    with move

    voice audio.yuri_v_relief1b
    yu "Fwah! My dear Natsumi! You’ve really grown up to have such a manly body! A brilliant product of puberty!"
    yu "Those broad shoulders are so hot!!! It totally gives you the perfect seme, senpai vibe! "

    show natsumi laugh1 at p6_2
    voice audio.natsumi_v_gratitude3
    n "Thank you, Ms. Yuri!"

    show natsumi thinking2 at p6_2
    voice audio.natsumi_v_hunter6a
    n "*whispers* Hunter, what’s a seme?"

    hide hunter2_swim
    hide hunter2 shy2
    show hunter2_swim_blush1 at p6_5
    show hunter2 shy4 at p6_5
    voice audio.hunter_v_doubt1
    hu "Y-You don’t need to know that, Natsumi…"

    show keitaro_swim at p6_3
    show keitaro compassion2 at p6_3
    show yuri2_swim at p6_4
    show yuri2 fangirl11 at p6_4
    with move

    voice audio.yuri_v_toocute1
    yu "On the other hand, Hunter’s body totally screams, “I’m an uke! Please be gentle with me!!!”"
    yu "How can a petite body have such plump and bouncy buns?! You’re definitely asking for ‘it’, my little Hunter!"

    hide hunter2_swim_blush1
    hide hunter2 shy4
    show hunter2_swim at p6_5
    show hunter2 shy3 at p6_5
    voice audio.hunter_v_natsumi2
    hu "Natsumi… I’m scared…"

    show hunter2_swim at p6_4
    show hunter2 shy3 at p6_4
    show yuri2_swim at p6_5
    show yuri2 fangirl13 at p6_5
    with move

    voice audio.yuri_v_omg1a
    yu "And last but not the least… our virile beast boy! I have one word for you!"

    show yuri2 fangirl9 at p6_5
    voice audio.yuri_v_laugh2a2
    yu "T. H. I. C. C!"

    show yuri2 fangirl7 at p6_5
    voice audio.yuri_v_heavybreathing3
    yu "I can’t help but get seduced by your rock-hard abs, biceps, thighs, calves… KYAAA! Everything is covered with thick muscles!!! "
    yu "And that package! Oh my god! I don’t think it can breathe, Yoichi!"

    show yuri2 fangirl6 at p6_5
    voice audio.yuri_v_icanttake3
    yu "Even your fluffy bush is peeking out, desperately crying for help!"
    yu "Such asphyxiation must be relieved immediately! Let me come to your aid as your caring scoutmaster!"

    show yuri2_swim at right
    show yuri2 fangirl8 at right
    with move

    hide yoichi2_swim
    hide yoichi2 tired2
    show yoichi_swim at p6_6
    show yoichi panic1 at p6_6
    voice audio.yoichi_v_surprised2b
    yi "GWAHH!! Get off of me, you crazy lady!"
    yu "Everyone! Quick! Touch his abs and see if he’s ticklish!"


    yi "Let go of me!!"

    show yoichi pain1 at p6_6
    voice audio.yoichi_v_argh1
    yi "ARGH! Why is this woman so strong?! "

    show hiro2_swim at p7_1b
    show hiro2 tired1 at p7_1b
    show keitaro_swim at p7_3b
    show keitaro compassion2 at p7_3b
    show keitaro_sweat1 at p7_3b
    show natsumi_swim at p7_2b
    show natsumi thinking2 at p7_2b
    show hunter2_swim at p7_4b
    show hunter2 shy3 at p7_4b
    show yuri2_swim at p7_5b
    show yuri2 fangirl8 at p7_5b
    show yoichi_swim at p7_6b
    show yoichi pain1 at p7_6b
    with move

    show yoshinori_swim at p7_7b
    show yoshinori angry2 at p7_7b
    voice audio.yoshinori_v_yuri3
    yo "Y-Yuri...?! What are you doing?!" with vpunch

    show yuri2_swim at p7_6b
    show yuri2 fangirl5 at p7_6b
    show yoichi_swim at p7_5b
    show yoichi pain1 at p7_5b
    with move

    voice audio.yuri_v_surprised1b
    yu "Wah! D-Daddy...?"

    show yoshinori awkward3 at p7_7b
    voice audio.yoshinori_v_surprised1b
    yo "No, Yuri. It’s me, Yoshinori."

    show yuri2 fangirl6 at p7_6b
    voice audio.yuri_v_relief1b
    yu "Fwah… What a daddy…"

    show yoshinori annoyed2 at p7_7b
    voice audio.yoshinori_v_surprised3a
    yo "What…? I’m not old at all!"

    show hiro2_swim at p8_1
    show hiro2 tired1 at p8_1
    show keitaro_swim at p8_3
    show keitaro compassion2 at p8_3
    show keitaro_sweat1 at p8_3
    show natsumi_swim at p8_2
    show natsumi thinking2 at p8_2
    show hunter2_swim at p8_4
    show hunter2 shy3 at p8_4
    show yoichi_swim at p8_5
    show yoichi pain1 at p8_5
    show yuri2_swim at p8_6
    show yuri2 fangirl6 at p8_6
    show yoshinori_swim at p8_7
    show yoshinori awkward3 at p8_7
    with move

    show aiden_swim at p8_8
    show aiden normal1 at p8_8
    with dissolve

    show yuri2_swim at p8_6
    show yuri2 fangirl6 at p8_6
    voice audio.aiden_v_yoshinori1
    a "Hey, Yoshi! I just finished preparing the grill! We can relax and take a swim now!"

    hide aiden_swim
    hide aiden normal
    show aiden2_swim at p8_8
    show aiden2 confused1 at p8_8
    voice audio.aiden_v_surprised2b
    a "Oh...! Is Yuri having one of her episodes again?"

    show yuri2_swim at p8_7
    show yuri2 fangirl6 at p8_7
    show yoshinori_swim at p8_6
    show yoshinori awkward1 at p8_6
    with move

    show aiden2 surprised1 at p8_8
    voice audio.yuri_v_kyaa2
    yu "KYAAAAAAAAAA!!!" with vpunch

    show yuri2 jizz4 at p8_7
    yu "*ovaries explode*"

    hide yuri2_swim
    hide yuri2 jizz4
    show yuri2_swim_blush1 at p8_7
    show yuri2 jizz1 at p8_7
    voice audio.yuri_v_icanttake3
    yu "What have I done to deserve all these gifts from heaven?!"
    yu "It’s as if an ancient statue has come to life!"

    show yuri2 jizz2 at p8_7
    voice audio.yuri_v_aiden1
    yu "Aiden, you are a masterpiece! A true work of art!!!"

    show aiden2 grin1 at p8_8
    voice audio.aiden_v_gratitude1
    a "Thanks, Yuri! I’m wearing my favorite swimsuit after all!"

    show yuri2 fangirl16 at p8_7
    voice audio.yuri_v_request2
    yu "Flex your muscles for me, Aiden~!"

    hide aiden2_swim
    hide aiden2 grin1
    show aiden_swim at p8_8
    show aiden confident6 at p8_8
    voice audio.aiden_v_playful1
    a "Hehe! You mean like this~?"

    show yuri2 fangirl13 at p8_7
    voice audio.yuri_v_omg1a
    yu "ASJHDKJSAHKDJAS!!!!" with vpunch

    show yoshinori_sweat1 at p8_6
    show yoshinori tired1 at p8_6
    voice audio.yoshinori_v_aiden4
    yo "You’re not making the situation any better, Aiden!"
    yo "Could you help me out here?"

    hide aiden_swim
    hide aiden confident6
    show aiden2_swim at p8_8
    show aiden2 shy4 at p8_8
    voice audio.aiden_v_sad1
    a "Aww, do I have to? Yuri will calm down soon anyway!"

    show aiden2_swim at p8_7
    show aiden2 shy4 at p8_7
    show yuri2_swim_blush1 at p8_8
    show yuri2 fangirl13 at p8_8
    with move

    hide aiden2_swim
    hide aiden2 shy4
    show aiden_swim at p8_7
    show aiden talking1 at p8_7
    show yuri2_swim_blush1 at p8_8
    show yuri2 fangirl13 at p8_8
    show yoshinori awkward1 at p8_6
    voice audio.aiden_v_rush3a
    a "Let’s just go swim already! I can’t wait any longer! Come with me!"

    show yuri2 jizz2 at p8_8
    voice audio.yuri_v_yoshinori2
    yu "Yoshinori, GO! ‘COME’ WITH AIDEN ALREADY!!!"

    show yoshinori awkward2 at p8_6
    voice audio.yoshinori_v_panic2a
    yo "A-Ah..! A-Aiden, you’re t-too close..!"

    show yuri2 fangirl14 at p8_8
    voice audio.yuri_v_kyaa3
    yu "KYAAAA!!! Where are your hands going, Daddy Yoshi?!"

    show hiro2_swim at p10_1
    show hiro2 tired1 at p10_1
    show keitaro_swim at p10_2
    show keitaro compassion2 at p10_2
    show keitaro_sweat1 at p10_2
    show natsumi_swim at p10_3
    show natsumi thinking2 at p10_3
    show hunter2_swim at p10_4
    show hunter2 shy3 at p10_4
    show yoichi_swim at p10_5
    show yoichi pain1 at p10_5
    show goro_swim at p9_6
    show goro talking2 at p9_6
    show yoshinori_swim at p9_7
    show yoshinori awkward2 at p9_7
    show yoshinori_sweat1 at p9_7
    show aiden_swim at p9_8
    show aiden surprised1 at p9_8
    show yuri2_swim_blush1 at p9_9
    show yuri2 fangirl14 at p9_9
    with move

    show yuri2_swim_blush1 at p9_9
    show yuri2 fangirl14 at p9_9
    voice audio.goro_v_confused3a
    g "What is this ruckus about?!"

    hide yuri2_swim_blush1
    hide yuri2 fangirl14
    show yuri_swim_blush1 at p9_9
    show yuri fangirl2 at p9_9
    voice audio.yuri_v_goro2
    yu "Daddy! I mean… literal Daddy!"

    show yoshinori awkward3 at p9_7
    voice audio.yoshinori_v_panic2a
    yo "Ah, there’s nothing to worry about here, sir!"
    yo "Yuri is just playing around with the campers!"

    show yoichi rage2 at p10_5
    voice audio.yoichi_v_doubt1
    yi "Playing?! She was straight up hara-!"

    show natsumi_swim at p10_5
    show natsumi compassion1 at p10_5
    show natsumi_sweat1 at p10_5
    show yoichi_swim at p10_4
    show yoichi pain1 at p10_4
    show hunter2_swim at p10_3
    show hunter2 shy3 at p10_3
    show keitaro_swim at p10_2
    show keitaro compassion2 at p10_2
    show keitaro_sweat1 at p10_2
    with move

    voice audio.yoichi_v_cringe1a1
    yi "MNGH!"

    voice audio.natsumi_v_goro2
    n "Ms. Yuri was just telling us some harmless jokes, sir!"

    show goro talking1 at p9_6
    voice audio.goro_v_agree1a
    g "I see."
    g "Is everything going okay so far, Yoshinori?"

    show yoshinori awkward1 at p9_7
    yo "..."

    show goro talking8 at p9_6
    voice audio.goro_v_greeting4
    g "The tents are all set up, right? Lunch needs to be prepared soon as well!"
    a "..."

    hide goro_swim
    hide goro talking8
    show goro2_swim at p9_6
    show goro2 confused2 at p9_6
    voice audio.goro_v_confused3a
    g "What...? Why are you all suddenly speechless?"

    show aiden confident5 at p9_8
    voice audio.aiden_v_woah1
    a "DAYUM! Didn’t know Gramps here had such a huge packa-"

    show yoshinori panic4 at p9_7
    voice audio.yoshinori_v_aiden6
    yo "A-Aiden! Shhh!!!"

    hide yuri_swim_blush1
    hide yuri fangirl2
    show yuri_swim at p9_9
    show yuri compassion1 at p9_9
    voice audio.yuri_v_sad2b
    yu "Aww~ You granted my request, Dad!"
    yu "You wore the swimsuit I got for you!"

    voice audio.goro_v_confident2
    g "Ah...!"

    show yuri surprised1 at p9_9
    voice audio.yuri_v_surprised1b
    yu "Oh! And isn’t that the flower garland Yoshi made for me?"

    show yoshinori shy3 at p9_7
    voice audio.yoshinori_v_yuri2
    yo "Y-Yuri...! Y-You made your dad wear that?"

    show goro2 panic2 at p9_6
    voice audio.goro_v_confused3c
    g "T-This was made by Yoshi...?! I thought you said you made this for me?!"

    show yuri worry3 at p9_9
    voice audio.yuri_v_insult3
    yu "Ah, ah, ah! Don’t take it off, Dad! That would be mean to Yoshi!"

    show yoshinori sigh1 at p9_7
    voice audio.yoshinori_v_sigh1
    yo "*sigh* You’re totally having fun aren’t you, Yuri?"

    show aiden confused2 at p9_8
    voice audio.aiden_v_confused1a
    a "What’s with the grumpy face though, Gramps?"
    a "You’ll get more wrinkles if you get angry!"

    show goro2 angry2 at p9_6
    voice audio.goro_v_angry1c
    g "WHAT?! NO! And stop calling me Gramps, you… you... UGH!"

    show yoshinori compassion2 at p9_7
    voice audio.yoshinori_v_goro3
    yo "It’s good to see you having fun with us for a change, sir."

    show goro2 angry2 at p9_6
    voice audio.goro_v_cocky4
    g "Does it look like I’m having fun?! I’m being called names by this juvenile!"

    show yoshinori compassion1 at p9_7
    voice audio.yoshinori_v_agree1b
    yo "He’s right, Aiden… Maybe you should stop calling him Gramps. Sir Goro isn’t that old anyway!"

    show aiden pout1 at p9_8
    voice audio.aiden_v_agree3a
    a "Alright, fine! "

    show aiden confident3 at p9_8
    voice audio.aiden_v_goro14
    a "But I have to say, Gramps here has a rocking bod too!"
    a "No doubt he’s got the biggest ‘everything’ around here!"

    hide yoshinori_sweat1
    show yoshinori thinking1 at p9_7
    yo "..."

    show goro2 angry9 at p9_6
    voice audio.goro_v_sigh4
    g "You still called me Gramps!"

    show yoshinori_sweat1 at p9_7
    show yoshinori compassion3 at p9_7
    voice audio.yoshinori_v_conjunction7b
    yo "A-Anyway..! Let’s make the most of our time and enjoy this vacation."

    show yoshinori talking1 at p9_7
    yo "Since everything is all set, why don’t we all go take a dip?"

    show aiden tired2 at p9_8
    voice audio.aiden_v_rush4a
    a "That’s what I’ve been saying!"

    show yuri smile1 at p9_9
    voice audio.yuri_v_scheming2
    yu "Everyone’s dismissed then! Have fun, buddies~!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene cg beach_1 with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesday

    voice audio.hiro_v_laugh1
    hi "Take that, Keitaro!"

    show cg beach_2 with Dissolve(0.1)
    voice audio.keitaro_v_hey1
    k "Hey, no fair! Where did you get that water gun?!"

    voice audio.hiro_v_scheming1
    hi "I borrowed it from Bro-Aiden! Hehe!"

    show cg beach_3 with Dissolve(0.1)
    voice audio.hunter_v_natsumi2
    hu "Natsumi… Don’t drop me, alright…? I really can’t swim…"

    voice audio.natsumi_v_dontworry1
    n "Don’t worry, I got you! The water isn’t really that deep anyway."
    n "And besides, you have us around here, so there's nothing to be afraid of!"

    show cg beach_4 with Dissolve(0.1)
    voice audio.hiro_v_agree4c
    hi "Yeah and now you’re an easy target for my water gun!"

    voice audio.hunter_v_hiro9a
    hu "W-What?! Hiro! No!"

    voice audio.hiro_v_laugh2
    hi "Haha! I’m just messing with you, Hunter!"

    show cg beach_5 with Dissolve(0.1)
    voice audio.keitaro_v_thinking5c
    k "By the way, where’s Yoichi? I haven’t seen him around."

    voice audio.hiro_v_ugh2
    hi "Who cares about that, Keitaro?"
    hi "It’s much better without him around anyway!"

    voice audio.yoichi_v_hah1
    yi "Did somebody call my name?!"

    show cg beach_6 with Dissolve(0.1)
    voice audio.yoichi_v_celebrate3
    yi "Woohoo!" with vpunch

    voice audio.hiro_v_hey3
    hi "Hey!"

    scene cg white with dissolve
    play sound splash

    scene bg_beach3_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesday loop

    show hiro_swim at p5_1
    show hiro normal1 at p5_1
    show yoichi_swim at p5_2
    show yoichi laugh2 at p5_2
    show natsumi_swim at p5_3
    show natsumi shy2 at p5_3
    show hunter_swim at p5_4
    show hunter worry1 at p5_4
    show keitaro_swim at p5_5
    show keitaro smile1 at p5_5
    voice audio.hunter_v_yoichi4
    hu "Wah... Yoichi...! You got me all wet!"

    show yoichi confused3 at p5_2
    voice audio.yoichi_v_sarcastic2
    yi "We’re on a beach! What did you expect?! "

    show natsumi panic2 at p5_3
    voice audio.natsumi_v_yoichi2
    n "H-Hey, Yoichi! "

    voice audio.natsumi_v_angry1b
    n "Stop pulling down my pants...!"

    show hiro pout1 at p5_1
    voice audio.hiro_v_yoichi2
    hi "Hey, you stupid Wolfboy! Can’t you go make trouble somewhere else?!"

    show yoichi playful1 at p5_2
    show hiro serious1 at p5_1
    play sound splash
    yi "*splashes Hiro with water*" with flash
    hi "..."

    voice audio.yoichi_v_hiro9
    yi "That’s my response, you stupid Torch-head!"

    show hiro angry4 at p5_1
    voice audio.hiro_v_angry3
    hi "Grr!!"

    hide natsumi_swim
    hide natsumi panic2
    show natsumi2_swim at p5_3
    show natsumi2 sigh1 at p5_3
    voice audio.natsumi_v_sigh2
    n "*sigh* He’s being a troublemaker like always."

    show yoichi_swim at p5_3
    show yoichi playful1 at p5_3
    with move

    show yoichi_swim at p5_2
    show yoichi playful1 at p5_2
    with move

    hide natsumi2_swim
    hide natsumi2 sigh1
    show natsumi_swim2 at p5_3
    show natsumi panic1 at p5_3
    voice audio.natsumi_v_annoyed2
    n "H-Hey! My goggles! Give them back!"


    voice audio.yoichi_v_natsumi2
    yi "You snooze you lose, Mr. Perfect!"

    show natsumi angry5 at p5_3
    voice audio.natsumi_v_angry2b
    n "Yoichi! Your behavior is very inappropriate! You’re being so immature!"

    hide yoichi_swim
    hide yoichi playful2
    show yoichi2_swim at p5_2
    show yoichi2 annoyed1 at p5_2
    voice audio.yoichi_v_ignored1
    yi "Oh, come on! Loosen up a little would you? I’m just trying to have fun!"

    hide natsumi_swim2
    hide natsumi angry5
    show natsumi2_swim2 at p5_3
    show natsumi2 shy2 at p5_3
    voice audio.natsumi_v_agree8c
    n "A-Alright, but could you please give back my goggles?"

    show yoichi2 playful1 at p5_2
    voice audio.yoichi_v_hehe3
    yi "You want them so much? "

    hide yoichi2_swim
    hide yoichi2 playful1
    show yoichi_swim at p5_2
    show yoichi excited2 at p5_2
    voice audio.yoichi_v_takethis2
    yi "Then go fetch!"

    show hunter compassion1 at p5_4
    voice audio.hunter_v_insult2d
    hu "Yoichi...! That’s so mean!"
    hu "You threw them so far away. How are we going to get them now?"

    hide yoichi_swim
    hide yoichi excited2
    show yoichi2_swim at p5_2
    show yoichi2 confused1 at p5_2
    voice audio.yoichi_v_hunter3
    yi "Oh, quit your whining, Twinkerbell!"

    show natsumi2 sigh1 at p5_3
    voice audio.natsumi_v_sigh4
    n "*sigh* Don’t worry, Hunter. I’ll just go get them myself."

    hide natsumi2_swim2
    hide natsumi2 sigh1
    with moveoutright

    show keitaro surprised2 at p5_5
    show hiro serious2 at p5_1
    voice audio.keitaro_v_amazed2
    k "Whoa! I almost forgot how good Natsumi is at swimming."

    show hunter surprised2 at p5_4
    voice audio.hunter_v_amazed2
    hu "Yeah… He doesn’t even have his goggles on...!"

    show natsumi_swim at p5_3
    show natsumi talking4 at p5_3
    with moveinright

    voice audio.natsumi_v_relief2
    n "*huff* *huff*"

    show keitaro excited1 at p5_5
    voice audio.keitaro_v_impressed1
    k "Wow! Natsumi, you’re so cool!!!"
    k "It always amazes me to see Natsumi swim! He’s like a pro!"

    hide yoichi2_swim
    hide yoichi2 confused1
    show yoichi_swim at p5_2
    show yoichi tired1 at p5_2
    voice audio.yoichi_v_apology3
    yi "Hmph! More like a sissy mermaid! He’s not that cool! "
    yi "If he’s so cool, then why did he lose in the swimming competition to that Tech-Geek?!"

    show hiro_swim at p7_1d
    show hiro surprised1 at p7_1d
    show yoichi_swim at p7_2d
    show yoichi normal2 at p7_2d
    show natsumi_swim at p7_3d
    show natsumi surprised1 at p7_3d
    show hunter_swim at p7_4d
    show hunter surprised1 at p7_4d
    show keitaro_swim at p7_5d
    show keitaro surprised1 at p7_5d
    with move

    show seto_swim at p7_6d
    show seto playful1 at p7_6d
    show felix_swim at p7_7d
    show felix normal2 at p7_7d
    with dissolve

    voice audio.seto_v_laugh2a
    s "Hehe~ Did someone call for me?"

    show keitaro talking2 at p7_5d

    k "Oh, Seto! Felix! Come join us! The water’s great!"

    show seto talking3 at p7_6d
    voice audio.seto_v_agree4b
    s "Haha! Sure! "

    show seto talking4 at p7_6d
    voice audio.seto_v_thinking2d
    s "So, what were you guys talking about?"

    show hiro talking1 at p7_1d
    voice audio.hiro_v_thinking3a
    hi "We were talking about how you kicked Natsumi’s butt back at the sportsfest! "

    show seto laugh1 at p7_6d
    voice audio.seto_v_laugh2c
    s "Haha! Well, I can’t say it was a fair race… I had a pretty huge head start ahead of him after all."

    show hiro excited1 at p7_1d
    voice audio.hiro_v_idea6
    hi "Oh! I know! Why don’t you guys have a rematch right now!"

    show seto excited1 at p7_6d
    voice audio.seto_v_surprised3d
    s "Ooh~ That sounds like a good idea! I’d love another good race!"

    show natsumi laugh3 at p7_3d
    voice audio.natsumi_v_laugh2
    n "Haha, I don’t mind. I’m willing to go for round two!"

    show hiro amazed2 at p7_1d
    voice audio.hiro_v_surprised1a
    hi "Oh! I’ll be the referee! "

    show natsumi talking1 at p7_3d
    voice audio.natsumi_v_agree6a
    n "Sure! Let’s go over there by the rocks. That could be our starting point!"

    hide hiro_swim
    hide hiro amazed2
    hide natsumi_swim
    hide natsumi talking1
    hide seto_swim
    hide seto excited1
    with dissolve

    show hunter talking1 at p7_4d
    voice audio.hunter_v_wait2
    hu "H-Hey, guys! Don’t leave us here again! "

    hide hunter_swim
    hide hunter talking1
    with dissolve

    show yoichi_swim at left
    show yoichi normal1 at left
    show keitaro_swim at center
    show keitaro talking1 at center
    show felix_swim at right
    show felix normal1 at right
    with move

    voice audio.keitaro_v_laugh4
    k "They’re really having fun, aren’t they?"

    hide yoichi_swim
    hide yoichi normal1
    show yoichi2_swim at left
    show yoichi2 annoyed1 at left
    voice audio.yoichi_v_annoyed3
    yi "Psh. What’s the point in a rematch? We already won."

    show felix shy2 at right
    f "..."

    show keitaro surprised1 at center
    voice audio.keitaro_v_felix4
    k "Oh! Felix? Why don’t you come play in the water with us?"

    show felix confused2 at right
    voice audio.felix_v_thinking2c
    f "Um… Is it deep…?"

    show keitaro talking1 at center
    voice audio.keitaro_v_disagree3c
    k "No, not at all! Why, though? Don’t you know how to swim…?"

    show felix shy4 at right
    voice audio.felix_v_thinking1b
    f "I-I do… I have a private swimming tutor back at home. "

    show keitaro talking2 at center
    voice audio.keitaro_v_rush2
    k "Then come with us!"

    show yoichi2 annoyed3 at left
    show felix worry2 at right
    voice audio.felix_v_thinking2c
    f "Umm… There aren’t any sharks there, right?"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh4
    k "W-We wouldn’t be here if there were any sharks, Felix…"
    k "And sharks only thrive in the deeper parts of the ocean, anyway."

    show felix worry3 at right
    voice audio.felix_v_agree5d
    f "O-Okay… But what if I get stung by a jellyfish? I heard those are pretty common in shallow waters…"

    show yoichi2 annoyed2 at left
    show felix shy6 at right
    voice audio.felix_v_conjunction2a
    f "I know they sting when you touch them, and I also don’t like how icky and slimy they are…"

    show keitaro compassion3 at center
    voice audio.keitaro_v_compassion9
    k "Don’t worry… I don’t see any jellyfish around here either… So it’s totally safe!"

    show yoichi2 angry5 at left
    show felix relief2 at right
    voice audio.felix_v_agree5b
    f "O-Okay… "

    show felix_swim at right2
    show felix relief2 at right2
    with move

    show felix_swim at right
    show felix pain2 at right
    with move

    voice audio.felix_v_surprised4a2
    f "Ahh!!"

    show keitaro worry3 at center
    voice audio.keitaro_v_compassion6
    k "E-Eh…? What happened? Are you alright?"

    show felix shy6 at right
    voice audio.felix_v_thinking1b
    f "T-The water is too cold… "

    hide yoichi2_swim
    hide yoichi2 angry5
    show yoichi_swim at left
    show yoichi angry6 at left
    voice audio.yoichi_v_impatient3
    yi "GRAHHH!!! This is so annoying!!! Are you gonna swim or not?! "

    show felix talking1 at right
    voice audio.felix_v_conjunction2c
    f "W-Well... I… Uh…"
    f "I want to but…"

    show yoichi angry1 at left
    voice audio.yoichi_v_angry3
    yi "Then stop acting like a spoiled princess, and get in the damn water!"

    show felix worry1 at right
    voice audio.felix_v_yoichi5
    f "But… there might be sharks-"

    show yoichi angry6 at left
    voice audio.yoichi_v_grr1
    yi "ARGHHH!!! That’s IT!" with vpunch

    show yoichi_swim at right2
    show yoichi angry6 at right2
    with move

    show felix_swim at left
    show felix pain1 at left
    show yoichi_swim at right
    show yoichi angry6 at right
    with move

    play sound splash
    voice audio.felix_v_surprised4a1
    f "Ackk!!!" with flash

    show keitaro angry1 at center
    voice audio.keitaro_v_yoichi7
    k "Y-Yoichi! "

    show felix sad4 at left
    f "..."

    hide keitaro_swim
    hide keitaro angry1
    show keitaro2_swim at center
    show keitaro2 worry3 at center

    k "A-Are you alright, Felix…?"

    show felix sad5 at left
    voice audio.felix_v_compassion4b
    f "Y-Yes… I’m alright, Keitaro…"

    hide yoichi_swim
    hide yoichi angry6
    show yoichi2_swim at right
    show yoichi2 pout1 at right
    voice audio.yoichi_v_confident5b
    yi "See?! It’s not that bad, right?! "

    hide yoichi2_swim
    hide yoichi2 pout1
    show yoichi_swim at right
    show yoichi talking4 at right
    voice audio.yoichi_v_annoyed5b1
    yi "You know, you better stop freaking out about every little thing!"
    yi "Just because something’s inconvenient doesn’t mean you shouldn’t do it!"

    show yoichi talking1 at right
    voice audio.yoichi_v_annoyed2
    yi "You’re not in your gigantic mansion anymore, you whiney little princess!"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "You’re not in your gigantic mansion anymore, you whiney little princess!{fast}"
        "Yoichi is right.":
            $ working = True
            $ score_yoichi += 1
            show keitaro2 sigh2 at center
            voice audio.keitaro_v_yoichi5
            k "Yoichi is right, Felix…"

            hide keitaro2_swim
            hide keitaro2 sigh2
            show keitaro_swim at center
            show keitaro talking3 at center
            voice audio.keitaro_v_conjunction2c
            k "You should at least try doing something first before you quit on it…"

            show keitaro talking1 at center
            k "You never know! You might actually enjoy doing it if you give it a chance!"

            show felix talking1 at left
            voice audio.felix_v_compassion2d
            f "I see…"
        "What Yoichi is trying to say is...":
            $ working = True
            $ score_yoichi += 2
            hide keitaro2_swim
            hide keitaro2 worry3
            show keitaro_swim at center
            show keitaro talking3 at center
            voice audio.keitaro_v_thinking2
            k "What Yoichi is trying to say is… you should at least try doing something first before you quit on it…"

            show keitaro talking1 at center
            k "You never know! You might actually enjoy doing it if you give it a chance!"

            show felix talking1 at left
            voice audio.felix_v_compassion2d
            f "I see…"
        "Don't be mean to Felix!":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro2_swim
            hide keitaro2 worry3
            show keitaro_swim at center
            show keitaro angry1 at center
            voice audio.keitaro_v_yoichi7
            k "Y-Yoichi! Don’t be mean to Felix!"

            hide yoichi_swim
            hide yoichi talking1
            show yoichi2_swim at right
            show yoichi2 angry2 at right
            voice audio.yoichi_v_apology3
            yi "Hmph! "

            show felix talking3 at left
            voice audio.felix_v_compassion2c
            f "I-It’s alright, Keitaro…"

            show felix talking1 at left
            f "I kinda get what Yoichi means…"
        "Apologize to Felix!":
            $ working = True
            $ score_yoichi -= 2

            hide keitaro2_swim
            hide keitaro2 worry3
            show keitaro_swim at center
            show keitaro angry1 at center
            voice audio.keitaro_v_yoichi7
            k "Yoichi! That’s not a nice thing to say! Apologize to Felix this instant!"

            hide yoichi_swim
            hide yoichi talking1
            show yoichi2_swim at right
            show yoichi2 angry1 at right
            voice audio.yoichi_v_confused1
            yi "Huh?! Why should I?!"

            show keitaro talking2 at center
            voice audio.keitaro_v_rush3b
            k "Come on, Yoichi! "

            show felix talking3 at left
            voice audio.felix_v_compassion2c
            f "I-It’s alright, Keitaro…"

            show felix talking1 at left
            f "I kinda get what Yoichi means…"

    show felix talking3 at left
    voice audio.felix_v_conjunction2c
    f "Well… it was my decision to try something new by joining this camp, after all… "
    f "I should at least try and learn how to enjoy it…"

    show felix grin1 at left
    voice audio.felix_v_laugh1c
    f "A-And besides, it’s not that bad… like Yoichi said."

    hide yoichi_swim
    hide yoichi talking1
    show yoichi2_swim at right
    show yoichi2 annoyed3 at right
    voice audio.yoichi_v_apology2
    yi "Hmph! "

    show keitaro talking1 at center
    voice audio.keitaro_v_conjunction1b
    k "A-Anyway! That’s good to hear, Felix! So are you ready to swim with everyone else now?"

    show felix talking3 at left
    voice audio.felix_v_agree5a
    f "Y-Yes…! I need some sunscreen before I actually start to have fun though!"
    f "Let me just go get some and then I’ll catch up! Bye!"

    hide felix_swim
    hide felix talking3
    with dissolve

    show keitaro_swim at left2
    show keitaro relief1 at left2
    show yoichi2_swim at right2
    show yoichi2 annoyed3 at right2
    with move

    voice audio.keitaro_v_relief2
    k "T-That… went smoother than I expected…"

    show yoichi2 angry3 at right2
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… sometimes, I can’t stand that stupid Snowball!"

    show keitaro worry1 at left2

    k "B-But still, throwing him in the ocean like that could’ve hurt him, Yoichi…"

    hide yoichi2_swim
    hide yoichi2 angry3
    show yoichi_swim at right2
    show yoichi annoyed5 at right2
    voice audio.yoichi_v_annoyed3
    yi "But that’s the reason he isn’t enjoying this place at all! Everybody’s spoiling him too much! Sometimes you got to force someone a little to change for the better!"

    show yoichi angry3 at right2
    yi "It’s every man for himself in the real world. He won’t survive if he keeps acting like that."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_laugh4
    k "I-I’m surprised you care about Felix so much, Yoichi…"

    show yoichi angry1 at right2
    voice audio.yoichi_v_what3
    yi "WHAT?! You got it all wrong! I don’t give a damn about the guy!"

    show yoichi angry6 at right2
    voice audio.yoichi_v_apology3
    yi "His rich boy problems just piss me off! He doesn’t know what it’s like to really struggle."

    hide keitaro_swim
    hide keitaro compassion3
    show keitaro2_swim at left2
    show keitaro2 talking1 at left2
    voice audio.keitaro_v_well2
    k "Well… at least he said that he’s trying to learn how to enjoy camp…"

    show yoichi annoyed5 at right2
    voice audio.yoichi_v_conjunction1d
    yi "Well, he better! "

    hide keitaro2_swim
    hide keitaro2 talking1
    show keitaro_swim at left2
    show keitaro smile1 at left2
    k "{i}(Even though Yoichi sounded really irritated with Felix, I felt like he only did it because he wanted to help him…){/i}"

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_soo1a
    yi "So, are we all just gonna stand here? Let’s go see how their race went! We can’t let them have all the fun without us!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Right…!"

    scene cg black with fade
    play sound splash
    k "{i}After playing on the beach all day, we were all tired and hungry!{/i}"
    k "{i}We came back to the campsite together to rest while we waited on dinner…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_beach_sunset with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesnight loop

    show natsumi_swim at p4_1
    show natsumi normal2 at p4_1
    show hunter2_swim at p4_2
    show hunter2 tired2 at p4_2
    show hiro2_swim at p4_3
    show hiro2 tired1 at p4_3
    show keitaro_swim at p4_4
    show keitaro sigh1 at p4_4
    voice audio.hunter_v_sigh5a3
    hu "*sigh* I’m so tired… "

    show keitaro sigh2 at p4_4
    voice audio.keitaro_v_agree4d
    k "Me too… Who knew playing around in the water would be so tiring…"

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_conjunction2
    n "Actually, swimming is great exercise! The heat can’t get to you, and time passes by so quickly!"

    show hiro2 craving2 at p4_3
    voice audio.hiro_v_hungry1
    hi "You can say that again… I’m so hungry already…"

    show natsumi_swim at p5_1
    show natsumi surprised1 at p5_1
    show hunter2_swim at p5_2
    show hunter2 worry2 at p5_2
    show hiro2_swim at p5_3
    show hiro2 surprised1 at p5_3
    show keitaro_swim at p5_4
    show keitaro surprised1 at p5_4
    with move

    show yoichi2_swim_burn at p5_5
    show yoichi2 tired1 at p5_5
    with moveinright

    voice audio.yoichi_v_cringe1b1
    yi "Hnnnn…"

    show keitaro surprised2 at p5_4
    voice audio.keitaro_v_yoichi4
    k "Y-Yoichi! What happened to you?!"

    show yoichi2 angry1 at p5_5
    voice audio.yoichi_v_denial7
    yi "D-Don’t touch m—"

    show keitaro_swim at right1
    show keitaro worry1 at right1
    with move

    show yoichi2 pain1 at p5_5
    voice audio.yoichi_v_pain4
    yi "OWWWWW!!!" with vpunch

    voice audio.keitaro_v_worry2b
    k "Y-You got sunburnt…"

    hide natsumi_swim
    hide natsumi surprised1
    show natsumi2_swim at p5_1
    show natsumi2 shy2 at p5_1
    voice audio.natsumi_v_compassion4
    n "Yoichi… I told you… you should’ve put some sunscreen on… "

    hide hiro2_swim
    hide hiro2 surprised1
    show hiro_swim at p5_3
    show hiro laugh2 at p5_3
    voice audio.hiro_v_laugh1
    hi "HAHAHA! That’s what you get for not listening to us!"

    show hunter2 worry2 at p5_2
    voice audio.hunter_v_worry3
    hu "That sunburn looks really painful…"

    show yoichi2 angry3 at p5_5
    voice audio.yoichi_v_insult2
    yi "Psh! I’m not sunburnt! This is nothing! "

    show keitaro_swim at right3
    show keitaro worry1 at right3
    show yoichi2_swim_burn at right2
    show yoichi2 angry3 at right2
    show hiro_swim at right
    show hiro playful3 at right
    with move

    play sound slap
    hi "*slap*" with vpunch

    hide yoichi2_swim_burn
    hide yoichi2 angry3
    show yoichi_swim_burn at right2
    show yoichi pain1 at right2
    voice audio.yoichi_v_argh3
    yi "OWWWW!!! GOD DAMN IT, YOU FRIKKING, STUPID TORCH-HEAD!!! "

    show hiro confident3 at right
    voice audio.hiro_v_compassion1c
    hi "What’s wrong? That was just a friendly pat on the back! Besides, you said you weren’t sunburnt!"

    hide yoichi_swim_burn
    hide yoichi pain1
    show yoichi2_swim_burn at right2
    show yoichi2 angry1 at right2
    voice audio.yoichi_v_teasing1
    yi "I swear once this wears off I’m gonna singe your face like the stupid Torch-head you are…!"

    show hiro playful1 at right
    voice audio.hiro_v_sarcastic3
    hi "Oh really? Hmm… Why do I feel like I wanna give someone a really tight bear hug right now?"

    show keitaro angry1 at right3
    voice audio.keitaro_v_hiro5
    k "H-Hiro, you shouldn’t make it worse…"

    show hiro angry5 at right
    voice audio.hiro_v_hmph2
    hi "Hmph. You’re too soft on Yoichi, Keitaro."

    hide keitaro_swim
    hide keitaro angry1
    show keitaro2_swim at right3
    show keitaro2 worry3 at right3
    voice audio.keitaro_v_yoichi5
    k "Yoichi… How about we put a little bit of ointment on it?"

    hide hunter2_swim
    hide hunter2 worry2
    show hunter_swim at p5_2
    show hunter talking2 at p5_2
    voice audio.hunter_v_surprised2
    hu "Oh. I have some really effective aloe gel here, Keitaro."

    hide keitaro2_swim
    hide keitaro2 worry3
    show keitaro_swim at right3
    show keitaro talking1 at right3
    voice audio.keitaro_v_amazed2
    k "That’s awesome, Hunter! Thanks! "

    show keitaro talking2 at right3
    k "Would you like me to apply some on you, Yoichi? It'll really ease the pain~"

    show yoichi2 talking3 at right2
    voice audio.yoichi_v_agree3c
    yi "F-Fine…"

    show yoichi2 talking1 at right2
    voice audio.yoichi_v_apology2
    yi "B-But I don’t really need it! You got that?! "

    show keitaro talking2 at right3
    show keitaro_sweat2 at right3
    voice audio.keitaro_v_agree5b
    k "R-Right, Yoichi."

    show hiro annoyed2 at right
    voice audio.hiro_v_ugh2
    hi "Oh, for the love of… "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach_sunset with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesnight loop

    show natsumi_swim at p5_1
    show natsumi compassion1 at p5_1
    show hunter2_swim at p5_2
    show hunter2 compassion1 at p5_2
    show keitaro_swim at p5_3
    show keitaro talking1 at p5_3
    show yoichi2_swim_lotion at p5_4
    show yoichi2 angry3 at p5_4
    show hiro_swim at p5_5
    show hiro grin1 at p5_5
    voice audio.keitaro_v_relief2
    k "There we go~ Feeling any better?"

    voice audio.yoichi_v_agree9d
    yi "Y-Yeah…"

    show hiro laugh3 at p5_5
    voice audio.hiro_v_laugh1
    hi "Gahahaha!! You look so stupid, Yoichi! It looks like someone jizzed all over your face!"

    show yoichi2 angry4 at p5_4
    voice audio.yoichi_v_grr2
    yi "Grrr! If you don’t shut up, I’ll be the one jizzing on your face, you stupid Torch-head!"

    show hiro annoyed1 at p5_5
    voice audio.hiro_v_ugh2
    hi "Eww! Gross!!! "

    show hunter2 talking1 at p5_2
    voice audio.hunter_v_conjunction2b
    hu "What you applied on your skin is actually an ultra-effective ointment, Yoichi! You just have to wait around ten minutes, and you’ll be good as new."

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_rush3b
    k "You should thank Hunter, Yoichi. You’d probably still be rolling in pain if it weren’t for him."

    show yoichi2 angry2 at p5_4
    voice audio.yoichi_v_agree3c
    yi "Hmph… Fine… "

    show yoichi2 talking4 at p5_4
    voice audio.yoichi_v_gratitude1
    yi "Thanks, Twinkerbell… I guess…"

    voice audio.yoshinori_v_greeting1
    yo "Attention, campers!"

    show natsumi surprised2 at p5_1
    voice audio.natsumi_v_rush3
    n "Oh! Looks like the scoutmasters have an announcement! Let’s go, guys!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach_sunset_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesnight loop

    show aiden_swim at left
    show aiden normal1 at left
    show yoshinori_swim at center
    show yoshinori normal1 at center
    show yuri_swim at right
    show yuri normal1 at right

    voice audio.yoshinori_v_campers1b
    yo "As you may have noticed, we, your scoutmasters, have finished setting up all the tents for everyone’s lodging tonight!"
    yo "Each tent can fit up to five people! It’s up to all of you which tent to join into, alright?"

    show yuri smile1 at right
    voice audio.yuri_v_giggle1
    yu "Hihi! I know you boys are extra stimulated from being half-naked all day! So try to keep it down if you’re gonna do a fiveso-"

    voice audio.yoshinori_v_conjunction3a
    yo "AND I would like all of you to bring your belongings to your respective tents!"

    show yoshinori talking3 at center
    voice audio.yoshinori_v_compassion1a
    yo "Once you’ve picked a tent, we need some volunteers to help out with setting up the campfire and dinner preparation!"

    show aiden grin1 at left
    voice audio.aiden_v_conjunction2b
    a "Yup! Just approach me, and I’ll tell you guys what you can help me with!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_agree1a
    yo "That’s right! And don’t forget to change your clothes too! It’s going to be a little cold tonight!"

    voice audio.yoshinori_v_goodbye3a
    yo "That will be all for now!"

    hide aiden_swim
    hide aiden grin1
    hide yoshinori_swim
    hide yoshinori talking1
    hide yuri_swim
    hide yuri smile1
    with dissolve

    show felix_swim at p10_1a
    show felix normal1 at p10_1a
    show seto_swim at p10_2a
    show seto normal1 at p10_2a
    show natsumi_swim at p10_3a
    show natsumi normal1 at p10_3a
    show hunter_swim at p10_4a
    show hunter normal1 at p10_4a
    show keitaro_swim at p10_5a
    show keitaro normal1 at p10_5a
    show hiro_swim at p10_6a
    show hiro normal1 at p10_6a
    show yoichi_swim_lotion at p10_7a
    show yoichi normal1 at p10_7a
    show lee_swim at p10_8a
    show lee normal1 at p10_8a
    show taiga3_swim at p10_9a
    show taiga normal1 at p10_9a
    show eduard_swim at p10_10a
    show eduard normal1 at p10_10a
    with dissolve

    voice audio.keitaro_v_letssee1
    k "So which tent should we choose?"

    voice audio.hiro_v_idea1
    hi "How about that one? That’s the closest to the gathering area! I’m sure we’ll always be on time for assembly and meals!"

    voice audio.natsumi_v_compliment1a
    n "Good idea, Hiro! Let’s choose that one then!"

    show taiga confused1 at p10_9a
    voice audio.taiga2_v_surprised1a
    t "Oh, I’m sorry guys. But we’ve already got dibs on this tent! "
    t "But don’t worry, the tent beside it is free and is about the same distance to the gathering area!"

    show taiga grin3 at p10_9a
    voice audio.taiga2_v_laugh2a
    t "And the best thing about it~ We’re gonna be neighbors!"

    voice audio.taiga2_v_excited1b
    t "Isn’t that fun?"

    hide hiro_swim
    hide hiro normal1
    show hiro2_swim at p10_6a
    show hiro2 pout4 at p10_6a
    voice audio.hiro_v_suspicious1
    hi "Something smells fishy…"

    hide hunter_swim
    hide hunter normal1
    show hunter2_swim at p10_4a
    show hunter2 shy4 at p10_4a
    voice audio.hunter_v_unsure5
    hu "Maybe it isn’t such a good idea to listen to what he says, Keitaro…"

    show taiga confused1 at p10_9a
    voice audio.taiga_v_surprised2c
    t "Why not? Aren’t we all friends now?"

    show yoichi angry4 at p10_7a
    voice audio.yoichi_v_teasing1
    yi "You idiots better not be scheming or else I’ll give you each a taste of my fist!"

    show eduard angry4 at p10_10a
    voice audio.eduard_v_celebrate3
    e "Oh my god, what on earth happened to your skin?!"
    e "And how dare you accuse us of such brutish behavior!"


    voice audio.lee_v_agree1c
    l "I could not agree more! Is it not normal to socialize with our fellow campers!"

    show taiga thinking1 at p10_9a
    voice audio.taiga2_v_agree3b
    t "Yeah~! I’m just doing what Keitaro asked me to! "
    t "And it’s for everyone’s sake after all. Isn’t that right, Keitaro?"

    hide keitaro_swim
    hide keitaro normal1
    show keitaro2_swim at p10_5a
    show keitaro2 awkward1 at p10_5a
    voice audio.keitaro_v_agree4b
    k "Yeah..."

    show lee thinking1 at p10_8a
    voice audio.lee_v_thinking2a
    l "Hmm… We still need two more members in our tent, Taiga."

    show eduard confused1 at p10_10a
    voice audio.eduard_v_thinking1a
    e "How about that ‘Headphones guy’ and that ‘Rich-what‘s-his-name-again’?"

    show felix angry1 at p10_1a
    voice audio.felix_v_angry3d
    f "H-Hey! We have names!"

    show seto annoyed1 at p10_2a
    voice audio.seto_v_angry1a
    s "It’s alright, Felix."

    show seto angry3 at p10_2a
    voice audio.seto_v_annoyed2a
    s "And no thanks, you guys! We’re good! We don’t want to share tents, anyway!"

    show felix worry1 at p10_1a
    voice audio.felix_v_doubt1
    f "But then if we don’t tag along with them, it’ll be just the two of us in our tent…"

    show seto hum4 at p10_2a
    voice audio.seto_v_compassion4b
    s "I don’t mind! I’d rather share a tent alone with you than be with any of these guys."

    show taiga confused3 at p10_9a
    voice audio.taiga_v_agree3b
    t "Well, suit yourselves! More room for us!"
    t "Okay, squad! Let’s go!"

    hide taiga3_swim
    hide taiga confused3
    hide eduard_swim
    hide eduard confused1
    hide lee_swim
    hide lee swim6
    with dissolve

    show felix_swim at p7_1c
    show felix worry1 at p7_1c
    show seto_swim at p7_2c
    show seto hum4 at p7_2c
    show natsumi_swim at p7_3c
    show natsumi normal1 at p7_3c
    show hunter2_swim at p7_4c
    show hunter2 shy4 at p7_4c
    show keitaro2_swim at p7_5c
    show keitaro2 awkward1 at p7_5c
    show hiro2_swim at p7_6c
    show hiro2 confused2 at p7_6c
    show yoichi_swim_lotion at p7_7c
    show yoichi angry4 at p7_7c
    with move

    voice audio.hiro_v_suspicious1
    hi "Hmm… What’s going on with Taiga..? It sounded like he was actually trying to be friendly…"

    show natsumi smile1 at p7_3c
    voice audio.natsumi_v_excited1
    n "Isn’t this exciting? We all get to be friends with each other!"

    hide yoichi_swim_lotion
    hide yoichi angry4
    show yoichi2_swim_lotion at p7_7c
    show yoichi2 annoyed4 at p7_7c
    voice audio.yoichi_v_natsumi1
    yi "Dream on, Mr. Perfect. I’m not convinced by his sloppy acting."

    show hunter2 worry2 at p7_4c
    voice audio.hunter_v_yoichi4
    hu "Yoichi… Maybe you should believe Taiga even just a little. He actually seems serious about being friends with us…"

    hide keitaro2_swim
    hide keitaro2 awkward1
    show keitaro_swim at p7_5c
    show keitaro smile1 at p7_5c
    voice audio.keitaro_v_agree3
    k "Hunter is right! We should be happy that Taiga is trying his best at least!"

    show yoichi2 annoyed1 at p7_7c
    voice audio.yoichi_v_whatever3
    yi "Whatever. I’m telling you I know bullshit when I smell it."

    show natsumi angry4 at p7_3c
    voice audio.natsumi_v_yoichi2
    n "Yoichi! Watch your profanity!"

    hide keitaro_swim
    hide keitaro smile1
    show keitaro2_swim at p7_5c
    show keitaro2 talking1 at p7_5c
    voice audio.keitaro_v_conjunction1c
    k "Anyway! Seto, Felix! You should join our tent instead if you aren’t tagging along with anyone!"

    show seto talking6 at p7_2c
    voice audio.seto_v_disagree4b
    s "Nah-uh! No way. If we joined you guys, we’d be like a fully packed can of sardines!"

    show hiro2 awkward4 at p7_6c
    voice audio.hiro_v_agree1
    hi "Yeah, Keitaro. The scoutmasters just said that each tent can only fit up to five people."

    show seto talking4 at p7_2c
    voice audio.seto_v_thinking1c
    s "I don’t think any of us will be able to get any sleep if we’re all crammed together."

    show felix surprised1 at p7_1c
    voice audio.felix_v_oh2
    f "Oh…! Will our tent have a king-sized bed just like in my room, Seto?"

    show seto compassion2 at p7_2c
    voice audio.seto_v_felix5
    s "I already told you before, Felix. We’re not staying in a hotel."

    show felix worry4 at p7_1c
    voice audio.felix_v_sad2
    f "Aww..."

    show yoichi2 confused3 at p7_7c
    voice audio.yoichi_v_felix1
    yi "You really live in your own little world, huh Snowball?"

    hide natsumi_swim
    hide natsumi angry4
    show natsumi2_swim at p7_3c
    show natsumi2 angry1 at p7_3c
    voice audio.natsumi_v_angry2
    n "Yoichi, don’t tease Felix! He’s just shy and not used to going out on raw camping trips like this. "

    show seto laugh2 at p7_2c
    voice audio.seto_v_conjunction1c
    s "Anyway! Now that everything is decided, we’ll be heading to our tent, okay?"

    show seto talking3 at p7_2c
    voice audio.seto_v_felix1
    s "Come with me, Felix. Let’s get you changed!"

    show felix talking1 at p7_1c
    voice audio.felix_v_agree5b
    f "O… Okay."

    hide felix_swim
    hide felix talking1
    hide seto_swim
    hide seto talking3
    with dissolve

    show natsumi2_swim at p5_1
    show natsumi2 normal1 at p5_1
    show hunter2_swim at p5_2
    show hunter2 worry2 at p5_2
    show keitaro2_swim at p5_3
    show keitaro2 normal1 at p5_3
    show hiro2_swim at p5_4
    show hiro2 awkward4 at p5_4
    show yoichi2_swim_lotion at p5_5
    show yoichi2 confused3 at p5_5
    with move

    play sound stomachgrowl
    hide hiro2_swim
    hide hiro2 awkward4
    show hiro_swim at p5_4
    show hiro craving2 at p5_4

    hi "Ugh… Swimming all day really made me hungry…"

    hide natsumi2_swim
    hide natsumi2 sigh3
    show natsumi_swim at p5_1
    show natsumi talking1 at p5_1
    voice audio.natsumi_v_unsure2
    n "Well, they did say Sir Aiden still needs help preparing dinner. Perhaps we should go see what we can do to speed things up!"

    show yoichi2 pout1 at p5_5
    voice audio.yoichi_v_nyeh1a1
    yi "Nyeh! “Perhaps we should go see what we can do to speed things up!” Nyeh!"

    show yoichi2 talking1 at p5_5
    voice audio.yoichi_v_goodbye1
    yi "No way you guys are gonna make me do chores! I’m outta here!"

    show hiro angry1 at p5_4
    voice audio.hiro_v_panic8
    hi "What the hell, Wolfboy?! You’re gonna ditch us again?!"

    hide yoichi2_swim_lotion
    hide yoichi2 talking1
    show yoichi_swim_lotion at p5_5
    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_sarcastic1
    yi "Duh! I have way more important stuff to do!"

    show hiro angry5 at p5_4
    voice audio.hiro_v_unimpressed2
    hi "What the hell would you be busy with?! "

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_hiro9
    yi "It’s none of your business, Torch-head! "

    show hiro angry2 at p5_4
    voice audio.hiro_v_ugh2
    hi "Ugh... Can’t you admit that you’re just gonna laze around? You’ve been making up excuses over and over again!"

    show hiro angry5 at p5_4
    voice audio.hiro_v_keitaro9
    hi "Come on, Keitaro! Tell him!"

    hide keitaro2_swim
    hide keitaro2 normal1
    show keitaro_swim at p5_3
    show keitaro thinking2 at p5_3
    k "{i}(Yoichi must be leaving to check up on and feed Yuki again since it’s getting so late…){/i}"
    k "{i}(Yoichi wouldn’t want me to tell anyone, though… Should I cover up for him again?){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Yoichi wouldn’t want me to tell anyone, though… Should I cover up for him again?){fast}{/i}"
        "Just let him go.":
            $ working = True
            show keitaro talking3 at p5_3
            voice audio.keitaro_v_unsure1
            k "Maybe you guys should just let him go…"
        "He just needs to take a dump.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro talking2 at p5_3
            voice audio.keitaro_v_well2
            k "Yoichi just needs to take a dump, guys!"
        "The scoutmasters gave him an order.":
            $ working = True
            $ score_yoichi += 1
            show keitaro talking3 at p5_3
            voice audio.keitaro_v_compassion1
            k "It’s alright, guys…"

            show keitaro talking2 at p5_3
            voice audio.keitaro_v_unsure3
            k "Maybe the scoutmasters just gave him an order!"
        "He's telling the truth.":
            $ working = True
            $ score_yoichi += 2
            show keitaro talking2 at p5_3
            voice audio.keitaro_v_agree2
            k "He’s telling the truth, guys!"

            show keitaro talking1 at p5_3
            voice audio.keitaro_v_laugh4
            k "Yoichi has some important things to do!"
    show hiro angry1 at p5_4
    voice audio.hiro_v_panic1
    hi "W-What?! Come on! I can’t believe you’re just gonna let him off the hook like that!"

    show hiro angry5 at p5_4
    voice audio.hiro_v_thatsucks2
    hi "It’s already unfair he’s skipping the chores, but now you’re siding with him again, Keitaro?!"

    show yoichi annoyed4 at p5_5
    voice audio.yoichi_v_annoyed5b1
    yi "Geez, what the hell are you so mad about?! Are you sure you're not just jealous that Keitaro is hanging out with me more often?"

    show hiro angry4 at p5_4
    voice audio.hiro_v_angry3
    hi "Grrr! "

    show yoichi laugh3 at p5_5
    voice audio.yoichi_v_happy3
    yi "Haha! Well, to be honest, I’m not surprised that Keitaro wants me more than you!"

    show natsumi angry2 at p5_1
    voice audio.natsumi_v_angry1b
    n "N-Now, now, you two… I don’t think you should get so worked up over something small like this…"

    show natsumi talking2 at p5_1
    n "Besides, it’s alright! We can do the chores ourselves…! There are plenty of other campers who can help too!"

    show hiro annoyed1 at p5_4
    voice audio.hiro_v_hmph2
    hi "Hmph! I’m not mad about the chores! "

    show hiro angry1 at p5_4
    hi "I’m mad that Yoichi’s influencing my best friend! Who knows? One of these days Keitaro might end up a troublemaker just like him!"

    hide keitaro_swim
    hide keitaro talking1
    hide keitaro talking2
    hide keitaro talking3
    show keitaro2_swim at p5_3
    show keitaro2 worry2 at p5_3
    voice audio.keitaro_v_hiro5
    k "I-It’s not like that, Hiro… I-I just believe that Yoichi here has a good reason for why he’s skipping chores so often…"

    hide keitaro2_swim
    hide keitaro2 worry2
    show keitaro_swim at p5_3
    show keitaro confused3 at p5_3
    voice audio.keitaro_v_disagree3b
    k "A-And I don’t think that he’s a bad influence on me at all… He’s our friend, right?"
    k "I mean… sometimes you and him get along fine too."

    hide hiro_swim
    hide hiro angry1
    show hiro2_swim at p5_4
    show hiro2 annoyed3 at p5_4
    voice audio.hiro_v_hmph2
    hi "Hmph…"

    show hiro2 sigh3 at p5_4
    voice audio.hiro_v_agree3c
    hi "Fine! I guess I can’t change your mind, Keitaro."

    show hiro2 talking1 at p5_4
    hi "But as your best friend, I just have to watch out for you! "

    show keitaro compassion1 at p5_3
    voice audio.keitaro_v_compassion8
    k "I… I understand…"

    hide yoichi_swim_lotion
    hide yoichi laugh3
    show yoichi2_swim_lotion at p5_5
    show yoichi2 angry3 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Tch… You sound just like a nagging mom, Torch-head!"

    hide hiro2_swim
    hide hiro2 talking1
    show hiro_swim at p5_4
    show hiro annoyed4 at p5_4
    voice audio.hiro_v_shush1
    hi "Shush, Wolfboy!"

    show keitaro normal1 at p5_3
    voice audio.keitaro_v_rush2
    k "W-Well… Now that’s all settled, I guess we should start moving as well."

    hide hiro_swim
    hide hiro annoyed4
    show hiro2_swim at p5_4
    show hiro2 tired1 at p5_4
    voice audio.hiro_v_hungry3
    hi "Now that you mention it, I’m actually really hungry…"
    hi "I guess I’ll go help Bro-Aiden so we can have our dinner sooner."

    show hiro2 talking2 at p5_4
    voice audio.hiro_v_goodbye1
    hi "I’ll see you guys later, alright?"

    hide hiro2_swim
    hide hiro2 talking2
    with dissolve

    show natsumi_swim at p4_1
    show natsumi normal1 at p4_1
    show hunter2_swim at p4_2
    show hunter2 talking2 at p4_2
    show keitaro_swim at p4_3
    show keitaro normal1 at p4_3
    show yoichi2_swim_lotion at p4_4
    show yoichi2 annoyed1 at p4_4
    with move

    voice audio.hunter_v_agree1c
    hu "Hmm... I want to get changed too, it’s getting cold already."

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_thinking1
    n "I guess I can help set up the campfire… It’s already getting dark…"

    show natsumi talking4 at p4_1
    voice audio.natsumi_v_comeon2
    n "You should come with me after we get changed, Hunter! I’m sure the fire will warm you up!"

    hide hunter2_swim
    hide hunter2 talking2
    show hunter_swim at p4_2
    show hunter talking1 at p4_2
    voice audio.hunter_v_laugh2
    hu "A-Ah, that sounds really nice, Natsumi!"

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_goodbye1
    n "Then I guess we’ll head out too! See you guys later! "

    hide natsumi_swim
    hide natsumi talking1
    hide hunter_swim
    hide hunter talking1
    with dissolve

    show keitaro_swim at left2
    show keitaro thinking2 at left2
    show yoichi2_swim_lotion at right2
    show yoichi2 annoyed1 at right2
    with move

    k "..."

    show yoichi2 talking3 at right2
    voice audio.yoichi_v_hey1
    yi "Come on. Speak up."

    hide keitaro_swim
    hide keitaro thinking2
    show keitaro2_swim at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_surprised3
    k "E-Eh…?"

    show yoichi2 angry3 at right2
    voice audio.yoichi_v_apology2
    yi "You really don’t think I noticed what you did back there?"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_well2
    k "W-Well… I just thought you might have wanted to leave without having to explain yourself…"
    k "And they were starting to accuse you of stuff that wasn’t true…"

    show yoichi2 confused3 at right2
    voice audio.yoichi_v_confused1
    yi "So, you’re gonna defend me even though you know they won’t believe you?"

    show yoichi2 annoyed4 at right2
    voice audio.yoichi_v_annoyed2
    yi "If you keep this up, they’ll really be convinced that you’re a delinquent just like me."

    show keitaro2 worry2 at left2
    voice audio.keitaro_v_yoichi5
    k "Yoichi, you’re not a-"

    hide yoichi2_swim_lotion
    hide yoichi2 annoyed4
    show yoichi_swim_lotion at right2
    show yoichi talking5 at right2
    voice audio.yoichi_v_sigh1
    yi "Look! It’s not that I don’t appreciate what you’re trying to do, but maybe it’d be best if you stopped trying to hang out with me."

    hide keitaro2_swim
    hide keitaro2 worry2
    show keitaro_swim at left2
    show keitaro sad2 at left2
    voice audio.keitaro_v_but2
    k "B-But Yoichi-"

    show yoichi angry1 at right2
    voice audio.yoichi_v_apology3
    yi "No buts! I’m not interested in hanging out with you, anyway."

    hide keitaro_swim
    hide keitaro sad2
    show keitaro2_swim at left2
    show keitaro2 sad1 at left2
    k "..."

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_goodbye1
    yi "I’m off to the woods, and I don’t want you following me. You got that?!"

    hide keitaro2_swim
    hide keitaro2 sad1
    show keitaro_swim at left2
    show keitaro sad4 at left2
    voice audio.keitaro_v_agree5b
    k "O-Okay…"

    hide yoichi_swim_lotion
    hide yoichi annoyed1
    with dissolve

    show keitaro sad1 at left2
    k "..."

    show hunter2_sleep at right2
    show hunter2 talking2 at right2
    with dissolve

    voice audio.hunter_v_doubt1
    hu "Umm… Keitaro?"

    show keitaro surprised2 at left2
    voice audio.keitaro_v_panic2
    k "A-Ah! Hunter! You scared me!"

    show hunter2 shy2 at right2
    voice audio.hunter_v_apology3
    hu "S-Sorry about that…"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_thinking2
    k "How long have you been standing there?!"

    show hunter2 talking2 at right2
    voice audio.hunter_v_thinking1
    hu "Not too long… I just finished changing."

    show keitaro serious1 at left2
    voice audio.keitaro_v_isee2
    k "I-I see…"

    hide hunter2_sleep
    hide hunter2 talking2
    show hunter_sleep at right2
    show hunter shy3 at right2

    hu "I don’t mean to be a snoop, but… I overheard what you and Yoichi were talking about…"

    show keitaro panic2 at left2
    voice audio.keitaro_v_question3
    k "W-What?! Y-You did?! H-How?!"

    show hunter thinking2 at right2
    voice audio.hunter_v_conjunction4a1
    hu "Well… our tent is just right over there… I could hear you guys talking while I was getting changed…"

    show hunter worry2 at right2
    hu "And I wanted to check up on you to make sure you’re alright."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_isee2
    k "A-Ahh… I see… That’s really nice of you, Hunter, but really, I’m alright!"

    hide hunter_sleep
    hide hunter worry2
    show hunter2_sleep at right2
    show hunter2 talking1 at right2

    hu "Y-Yoichi can say a lot of mean things but… I don’t really think he means most of it…"

    hide hunter2_sleep
    hide hunter2 talking1
    show hunter_sleep at right2
    show hunter talking3 at right2
    voice audio.hunter_v_thinking1
    hu "From what I’ve been hearing from him… I think there’s a lot more reasons behind his insults and teasing…"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh1
    k "O-Oh! I thought that I was the only one who noticed that!"

    show keitaro confused3 at left2
    voice audio.keitaro_v_well2
    k "I thought you would have been mad at Yoichi too, since he kind of bullied you when I first saw you two together…"

    hide hunter_sleep
    hide hunter talking3
    show hunter2_sleep at right2
    show hunter2 thinking1 at right2
    voice audio.hunter_v_conjunction4a2
    hu "Well… for some reason, Yoichi stopped bullying me… I think it was because we spent time together as friends and got to know each other more…"
    hu "In fact, I don’t see him bullying anyone anymore for that matter… he just calls us by our nicknames."

    hide hunter2_sleep
    hide hunter2 thinking1
    show hunter_sleep at right2
    show hunter talking1 at right2
    voice audio.hunter_v_doubt2
    hu "And from what I can see, you’re not becoming a delinquent at all either, despite hanging out with him more often… In fact, I think it’s actually the other way around. "

    show hunter relief2 at right2
    voice audio.hunter_v_thinking2
    hu "I think you spending time with Yoichi has actually improved his attitude."
    hu "I realized that when you defended him from everyone else back there…"
    hu "Even if Yoichi is like that, I know words can hurt him sometimes too…"

    show keitaro sad2 at left2
    voice audio.keitaro_v_hunter5
    k "H-Hunter…"

    show hunter sad6 at right2
    voice audio.hunter_v_apology5
    hu "Ah, I’m sorry for saying all of this out of the blue…"

    show hunter shy3 at right2
    hu "My point is… I hope you won’t stop trying to see through the meaning behind his words… "

    show hunter compassion3 at right2
    voice audio.hunter_v_encourage2
    hu "I know it’s difficult, but you’re the only one here who gives him so much patience. So, please don’t give up on him!"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    k "{i}I was so surprised to hear all of those words from Hunter… But I’m really glad that he was able to say them!{/i}"
    k "{i}Hunter must have been watching and observing me and Yoichi all this time… {/i}"
    k "{i}It’s nice to know that someone else is trying to see through Yoichi for who he really is!{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}After my talk with Hunter, I decided to go back to our tent and add the day’s events in my journal while we waited for dinner!{/i}"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day15yoichi_afterjournal"
    $ journal_day = 8
    jump journal_start

    label day15yoichi_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        scene bg_tent_night_camping with fade

        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_night loop

        show hunter_sleep at p4_1
        show hunter normal1 at p4_1
        show hiro_sleep at p4_2
        show hiro talking1 at p4_2
        show natsumi_sleep at p4_3
        show natsumi normal1 at p4_3
        show keitaro_sleep at p4_4
        show keitaro normal1 at p4_4
        voice audio.hiro_v_keitaro9
        hi "Dang, Keitaro. You’re updating your journal even at the beach?"

        show keitaro talking1 at p4_4
        voice audio.keitaro_v_agree2
        k "Of course! Don’t you think it would be fun to re-read our adventures here someday? I’m sure it’ll be a lot of laughs!"

        show hunter_sleep at p5_1
        show hunter normal1 at p5_1
        show hiro_sleep at p5_2
        show hiro talking1 at p5_2
        show natsumi_sleep at p5_3
        show natsumi normal1 at p5_3
        show keitaro_sleep at p5_4
        show keitaro talking1 at p5_4
        with move

        show yoichi2_sleep at p5_5
        show yoichi2 normal1 at p5_5
        yi "..."

        show keitaro talking2 at p5_4
        voice audio.keitaro_v_yoichi2
        k "Oh hey, Yoichi! You’re back! Looks like your sunburn’s all gone now!"

        show hiro confused1 at p5_2
        voice audio.hiro_v_panic3
        hi "How in the world did you recover so fast, Wolfboy?! Are you in your shedding season or something?!"

        hide yoichi2_sleep
        hide yoichi2 normal1
        show yoichi_sleep at p5_5
        show yoichi grin1 at p5_5
        voice audio.yoichi_v_annoyed2
        yi "Psh. I told you it was no big deal!"

        show natsumi talking1 at p5_3
        voice audio.natsumi_v_unsure2
        n "Well, it’s all thanks to Hunter’s ointment that you’re okay now!"

        show yoichi annoyed1 at p5_5
        voice audio.yoichi_v_agree3
        yi "Yeah, yeah, I know! I already said thanks, remember?!"

        hide hiro_sleep
        hide hiro confused1
        show hiro2_sleep at p5_2
        show hiro2 sigh3 at p5_2
        voice audio.hiro_v_sigh3a
        hi "*sigh* "

        show yoichi angry1 at p5_5
        voice audio.yoichi_v_hiro3
        yi "Hey, Torch-head! Isn’t it time for dinner yet?! I’m freaking hungry!"

        hide hiro2_sleep
        hide hiro2 sigh3
        show hiro_sleep at p5_2
        show hiro angry1 at p5_2
        voice audio.hiro_v_angry3
        hi "Don’t you dare complain, Wolfboy! You already ditched chores!"

        hide yoichi_sleep
        hide yoichi angry1
        show yoichi2_sleep at p5_5
        show yoichi2 confused3 at p5_5
        voice audio.yoichi_v_confused1
        yi "What are you doing sitting around here? I thought you were gonna help cook? "

        show hiro angry3 at p5_2
        voice audio.hiro_v_hey2
        hi "I already did! Bro-Aiden is just waiting on the food to finish cooking! Cooking food for lots of people isn’t as fast as you think!"

        show natsumi talking4 at p5_3
        voice audio.natsumi_v_dontworry1
        n "Just hold on a little longer, Yoichi. I’m sure it’ll be done soon."

        show yoichi2 annoyed4 at p5_5
        voice audio.yoichi_v_annoyed5b1
        yi "Ugh… All this waiting is making me bored! There’s nothing else to do outside at this point."

        show hunter talking1 at p5_1
        voice audio.hunter_v_well1
        hu "Well… there are plenty of things you can do indoors… Just take a look at Keitaro for example!"

        show yoichi2 confused1 at p5_5
        voice audio.yoichi_v_confused1
        yi "Huh? What has he been doing?"

        show keitaro surprised1 at p5_4
        voice audio.keitaro_v_oh3
        k "Oh! I was just updating my journal, Yoichi!"

        hide natsumi2_sleep
        hide natsumi2 relief1
        show natsumi_sleep at p5_3
        show natsumi talking1 at p5_3
        voice audio.natsumi_v_agree5a
        n "I see! Have you taken plenty of pictures to attach in your journal today?"

        show keitaro excited2 at p5_4
        voice audio.keitaro_v_excited2
        k "Yes, of course! I’m so excited to finish today’s entry!"

        show hunter smile3 at p5_1
        voice audio.hunter_v_question2
        hu "What did you write in it so far?"

        hide keitaro_sleep
        show keitaro2_sleep at p5_4
        hide keitaro excited2
        show keitaro2 thinking1 at p5_4
        voice audio.keitaro_v_thinking5a
        k "Hmm… Mostly stuff that happened during the past week!"

        hide yoichi2_sleep
        hide yoichi2 confused1
        show yoichi_sleep at p5_5
        show yoichi playful3 at p5_5
        voice audio.yoichi_v_confident2
        yi "I bet it’s all about me and how dreamy I am!"

        hide hiro2_sleep
        hide hiro2 talking1
        show hiro_sleep at p5_2
        show hiro annoyed2 at p5_2
        voice audio.hiro_v_disagree1
        hi "No way! If anyone shows up a bunch in Keitaro’s journal, it would have to be me!"

        show natsumi grin3 at p5_3
        voice audio.natsumi_v_iguaranteeit2
        n "I’m sure everyone has their fair share of parts in Keitaro’s journal!"

        hide keitaro2_sleep
        hide keitaro2 thinking1
        show keitaro_sleep at p5_4
        show keitaro grin2 at p5_4
        voice audio.keitaro_v_agree3
        k "That’s right! Every moment I share with you guys is precious to me! I don’t ever want to forget about it!"
        k "That’s why I always bring my camera wherever I go! And this journal Ms. Yuri gave me helps me record every great memory I can share with everyone!"

        show keitaro smile2 at p5_4
        voice audio.keitaro_v_laugh4
        k "These two are the most precious things to me!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

        scene bg_beach_night_tent with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound sfxloop_wavesnight loop
        play bgsound2 bonfire loop

        show lee_sleep at left
        show lee worry1 at left
        show taiga2_sleep at center
        show taiga2 angry1 at center
        show eduard_sleep at right
        show eduard sad1 at right
        t "{i}(Is that so, Keitaro..?){/i}"

        show eduard worry1 at right

        e "T-Taiga... If we really want to hang out with them, can’t we just go inside and greet them normally?"

        show lee worry3 at left
        voice audio.lee_v_agree2a
        l "Y-Yeah… There’s a high possibility that someone will catch us if we keep peeking into their tent like this."

        hide taiga2_sleep
        hide taiga2 angry1
        show taiga_sleep at center
        show taiga annoyed4 at center
        voice audio.taiga_v_felseto7
        t "Shut up, you two! They’ll hear us!"

        show taiga angry1 at center
        t "{i}(I’ll prove that everything here isn’t as you believe it to be, Keitaro!){/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day16_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
