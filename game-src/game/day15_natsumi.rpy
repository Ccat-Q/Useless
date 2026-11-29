label day15_natsumi:
    scene cg black
    show screen location
    show screen timeline
    show screen quick_menu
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
    voice audio.keitaro_v_annoyed3b
    k "Ughh… What’s going on…?"

    show keitaro2_sleep at left2
    show keitaro2 tired3 at left2
    with move

    show natsumi_sleep at right2
    show natsumi talking1 at right2
    with dissolve

    voice audio.natsumi_v_everyone1a
    n "Alright, everyone! Time to get up! "

    show keitaro2_sleep at p4_2
    show keitaro2 tired3 at p4_2
    show natsumi_sleep at p4_4
    show natsumi normal1 at p4_4
    with move

    show hiro2_sleep at p4_1
    show hiro2 tired1 at p4_1
    show hunter2_sleep at p4_3
    show hunter2 tired2 at p4_3
    with dissolve

    voice audio.hiro_v_question3
    hi "What’s going on…?"

    voice audio.hunter_v_sad1
    hu "Mnn…"

    show keitaro2 worry1 at p4_2
    voice audio.keitaro_v_worry2b
    k "…Is there an emergency or something, Natsumi?"

    hide natsumi_sleep
    hide natsumi normal1
    show natsumi2_sleep at p4_4
    show natsumi2 confused1 at p4_4
    voice audio.natsumi_v_idea1
    n "I believe the whistle a second ago was Scoutmaster Yoshi calling us for assembly."

    show keitaro2 confused2 at p4_2
    voice audio.keitaro_v_question6
    k "Why would Scoutmaster Yoshi ask us to assemble this early?"

    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_thinking3a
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
    voice audio.yoshinori_v_impressed5a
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
    voice audio.yoichi_v_agree8d2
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
    voice audio.natsumi_v_hiro3
    n "A-Ah..! How about you, Hiro? Need my help?"

    show hiro2 tired2 at p5_1
    voice audio.hiro_v_hngh1c
    hi "Nnnn..."

    hide hiro2_sleep
    hide hiro2 tired2
    with dissolve

    show keitaro2_sleep at left
    show keitaro2 normal2 at left
    show hunter2_sleep at center
    show hunter2 tired1 at center
    show natsumi_sleep at right
    show natsumi surprised2 at right
    with move

    hide natsumi_sleep
    hide natsumi surprised2
    show natsumi2_sleep at right
    show natsumi2 thinking1 at right
    voice audio.natsumi_v_thinking2a
    n "O-Okay. I should’ve known he wasn’t a morning person either."

    hide keitaro2_sleep
    hide keitaro2 normal2
    show keitaro_sleep at left
    show keitaro talking1 at left
    voice audio.keitaro_v_well1
    k "Well, Hiro can get pretty cranky in the morning sometimes, haha."

    show natsumi2 talking4 at right
    voice audio.natsumi_v_agree5a
    n "Alright, then! I can just help you two pack your stuff! "

    hide hunter2_sleep
    hide hunter2 tired1
    show hunter_sleep at center
    show hunter surprised3 at center
    voice audio.hunter_v_natsumi2
    hu "O-Oh… It’s okay, Natsumi! I can handle myself. Maybe you should start packing your own things instead."

    show natsumi2 surprised3 at right
    voice audio.natsumi_v_panic1
    n "Ah. You’re right, Hunter…! I still have to fix the beds and make sure we leave the cabin spotless before we go on a trip! "

    hide natsumi2_sleep
    hide natsumi2 surprised3
    with dissolve

    show keitaro_sleep at left2
    show keitaro normal2 at left2
    show hunter_sleep at right2
    show hunter thinking2 at right2
    with move

    hide hunter_sleep
    hide hunter thinking2
    show hunter2_sleep at right2
    show hunter2 worry2 at right2
    voice audio.hunter_v_thinking1
    hu "Hmm… Natsumi's a little jumpier than usual. I hope he's not stressing too much."

    show keitaro talking2 at left2
    voice audio.keitaro_v_dontworry1
    k "D-Don’t worry, Hunter! I’m sure he’s just excited for the trip!"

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

    show hiro2_camp at p5_1
    show hiro2 normal2 at p5_1
    show yoichi_camp at p5_2
    show yoichi normal1 at p5_2
    show natsumi_camp at p5_3
    show natsumi talking1 at p5_3
    show keitaro_camp_camera at p5_4
    show keitaro normal1 at p5_4
    show hunter2_camp_cap at p5_5
    show hunter2 normal1 at p5_5
    voice audio.natsumi_v_guys1a
    n "Alright, guys! Have you all double-checked your stuff?"

    show yoichi annoyed4 at p5_2
    voice audio.yoichi_v_annoyed5b2
    yi "For the last time, Mr. Perfect, we’re all freaking fully packed! "

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p5_2
    show yoichi2 angry4 at p5_2
    voice audio.yoichi_v_grr1
    yi "You even packed my things up when I told you not to!"

    show hiro2 talking1 at p5_1
    voice audio.hiro_v_agree4c
    hi "Y-Yeah, Natsumi… I mean… you’ve checked our bags like three times already as well..."

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_unsure1
    n "Well, it doesn’t hurt to make sure we've got all the camping essentials! I have a feeling this is going to be a long trip after all!"
    n "Although, I wonder why Scoutmaster Yoshi hasn’t made the announcement yet. It’s already thirty minutes past the time he assigned for the assembly."

    show hunter2 thinking1 at p5_5
    voice audio.hunter_v_doubt2
    hu "Umm… I think Scoutmaster Yoshi only said 'ten minutes' just so we’d move faster."

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at p5_4
    show keitaro2 compassion3 at p5_4
    voice audio.keitaro_v_worry3a
    k "Y-Yeah, Natsumi. Take it easy!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_unsure2
    n "Well, I'm just following what the scoutmasters want! Their orders are absolute!"

    show yoichi2 annoyed1 at p5_2
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, I can’t deal with you this early. You’re such a dork."

    voice audio.yoshinori_v_greeting1
    yo "Attention!"

    show natsumi surprised2 at p5_3
    voice audio.natsumi_v_surprised4c
    n "Ah! It’s time! The scoutmasters are here! Settle down, everyone!"

    show hiro2 sigh1 at p5_1
    voice audio.hiro_v_sigh3a
    hi "*sigh* You’re the only who hasn't, Natsumi."

    hide hiro2_camp
    hide hiro2 sigh1
    hide yoichi2_camp
    hide yoichi2 annoyed1
    hide natsumi_camp
    hide natsumi surprised2
    hide keitaro2_camp_camera
    hide keitaro2 talking1
    hide hunter2_camp_cap
    hide hunter2 thinking1
    with dissolve

    play music camping_time loop

    show aiden_camp at left
    show aiden normal1 at left
    show yoshinori_camp2 at center
    show yoshinori normal1 at center
    show yuri_camp_cap at right
    show yuri normal1 at right
    with dissolve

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

    show yoichi_camp at p5_1
    show yoichi normal1 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show hunter_camp_cap at p5_3
    show hunter normal1 at p5_3
    show keitaro_camp_camera at p5_4
    show keitaro normal1 at p5_4
    show natsumi_camp at p5_5
    show natsumi excited1 at p5_5
    voice audio.natsumi_v_followme2
    n "Okay, please fall in line and follow my lead, guys. The last thing we want is for anyone to get lost on our way to the beach."

    show natsumi talking4 at p5_5
    voice audio.natsumi_v_yoichi2
    n "Yoichi! You’re behind me. Hunter, get behind Yoichi and make sure he doesn’t go astray."

    show natsumi talking1 at p5_5
    voice audio.natsumi_v_hiro2
    n "Hiro, you stay behind Hunter to keep Yoichi and Hunter at a steady pace."

    show natsumi amazed1 at p5_5
    voice audio.natsumi_v_keitaro1
    n "And Keitaro you stay at the back. You’re the one I trust the most to watch our group to make sure no one wanders off anywhere!"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at p5_4
    show keitaro2 talking2 at p5_4
    voice audio.keitaro_v_agree5a
    k "A-Alright, Natsumi..."

    show keitaro2 thinking1 at p5_4
    voice audio.keitaro_v_thinking1
    k "Umm… Guys, let’s get into position."

    show keitaro2_camp_camera at p5_1
    show keitaro2 normal2 at p5_1
    show hiro_camp at p5_2
    show hiro serious1 at p5_2
    show hunter_camp_cap at p5_3
    show hunter normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show natsumi_camp at p5_5
    show natsumi normal1 at p5_5
    with move

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_4
    show yoichi2 angry3 at p5_4
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, pushing us around again Mr. Perfect? Why don't you go bother some other group for once?"

    show natsumi angry5 at p5_5
    voice audio.natsumi_v_yoichi6
    n "I heard that, Yoichi! It’s only natural that you at least listen to what I have to say. "
    n "I’m your leader and Scoutmaster Yoshi has assigned me to do this so I will do it as thorough as I can."

    show yoichi2 angry1 at p5_4
    voice audio.yoichi_v_rush4c
    yi "Come on! You know you're the only one taking it all this seriously, right? It's embarrassing!"
    yi "You don't see the other group leaders yapping their mouths as much as you are!"

    hide natsumi_camp
    hide natsumi angry5
    show natsumi2_camp at p5_5
    show natsumi2 confused2 at p5_5
    voice audio.natsumi_v_question3a
    n "W-What…? "

    show hiro_camp at p5_4
    show hiro annoyed1 at p5_4
    show hunter_camp_cap at p5_2
    show hunter surprised1 at p5_2
    with move

    play sound headbonk

    show hiro_camp at p5_3
    show hiro annoyed1 at p5_3
    with move

    hide yoichi2_camp
    hide yoichi2 angry1
    show yoichi_camp at p5_4
    show yoichi rage2 at p5_4
    voice audio.yoichi_v_pain2
    yi "Ow! What the hell, Torch-head!"

    hide hiro_camp
    hide hiro annoyed1
    show hiro2_camp at p5_3
    show hiro2 talking2 at p5_3
    voice audio.hiro_v_natsumi1
    hi "N-Natsumi, I think all Wolfboy is saying is that you gotta learn to ease up on yourself a little."

    show hunter talking2 at p5_2
    voice audio.hunter_v_well1
    hu "Well... I do get Natsumi is only trying to get us as organized as possible… "
    hu "After all, we do have a little history of getting separated. Like on our first camping trip together..."

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p5_5
    show natsumi talking1 at p5_5
    voice audio.natsumi_v_confident3c
    n "That’s exactly my point! See, guys? Hunter gets it! "

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_what3
    yi "Oh, please! I can take care of myself! With or without you and all these stupid bags!"

    show keitaro2 awkward1 at p5_1
    k "{i}(It looks like everyone's getting a little impatient with Natsumi… I should say something to shift the topic.){/i}"

    show keitaro2 thinking1 at p5_1
    voice audio.keitaro_v_thinking1
    k "Umm… I guess we’re just not all used to having like an older brother figure like Natsumi."

    show hunter surprised3 at p5_2
    voice audio.hunter_v_surprised2
    hu "Oh, does that mean Natsumi is an older brother in his family?"

    show natsumi talking2 at p5_5
    voice audio.natsumi_v_conjunction2
    n "Actually, I'm the one with the older brother at home. Haven't I ever told you guys?"

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at p5_3
    show hiro confused3 at p5_3
    voice audio.hiro_v_question2
    hi "Whoa. I’ve only heard of him just now."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_4
    show yoichi2 annoyed1 at p5_4
    voice audio.yoichi_v_nyeh1a2
    yi "Meh. He’s probably just a lamer version of this dork over here."

    show natsumi talking2 at p5_5
    voice audio.natsumi_v_denial1
    n "No, Yoichi. My brother’s actually really cool! If you guys saw him, you’d see just how big and muscly he is!"
    n "And he’s really talented in everything he does too. I’m not sure what he's up to now, though."

    show hiro talking1 at p5_3
    voice audio.hiro_v_sooo2
    hi "So, he is like an older version of you! Haha!"

    show hunter smile1 at p5_2
    voice audio.hunter_v_natsumi3
    hu "We’d love to meet him someday, Natsumi! "

    show natsumi laugh2 at p5_5
    voice audio.natsumi_v_laugh1
    n "Haha! You guys can probably meet him after the term's over if you'd like!"
    n "But for now, let’s just proceed to the hiking. We’re already falling behind!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}I actually forgot that Natsumi mentioned that he has a big brother… {/i}"
    k "{i}From the way he described him, Natsumi’s brother sounded like an awesome person we all wanted to meet.{/i}"
    k "{i}It really made me curious to find out if he was as careful and hard-working as Natsumi was.{/i}"
    $ renpy.pause (3.0, hard=True)
    k "{i}After passing through the forest, the team reached the open fields where the scoutmasters decided to give everyone a break from hiking.{/i}"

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
    yo "Please enjoy the snacks Aiden has prepped for all of you!"

    show yoshinori smile1 at center
    voice audio.yoshinori_v_conjunction6a
    yo "Make sure to replenish your energy! We’ll be continuing our trek after several minutes!"


    show yoshinori_camp at right2
    show yoshinori smile1 at right2
    with move

    show natsumi_camp at left2
    show natsumi talking1 at left2
    with dissolve

    voice audio.natsumi_v_yoshinori1
    n "Ah, Scoutmaster Yoshi! Do you need help with anything? I can do a head count for you if you would like!"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_natsumi2
    yo "Oh, Natsumi! It’s alright! You don’t have to!~"
    yo "I just did a head count of my own before we entered the fields, and I can safely say we’re all complete here."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at left2
    show natsumi2 confused2 at left2
    voice audio.natsumi_v_thinking2a
    n "How about a double check, sir? I always bring a checklist of the campers to call one by one!"

    show yoshinori awkward3 at right2
    voice audio.yoshinori_v_conjunction8b
    yo "Well…"

    show natsumi2_camp at center
    show natsumi2 normal1 at center
    show yoshinori_camp at right
    show yoshinori thinking1 at right
    with move

    show keitaro_camp_camera at left
    show keitaro talking1 at left
    with dissolve

    voice audio.keitaro_v_natsumi1
    k "There you are, Natsumi…! I thought we were gonna take a break for now? We’ve been walking for a while…."

    show yoshinori talking2 at right
    voice audio.yoshinori_v_agree1b
    yo "Keitaro’s right, Natsumi! You've gotta make sure you save your energy for the rest of our march!"

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at center
    show natsumi talking1 at center
    voice audio.natsumi_v_agree7a
    n "Yes, sir!"

    hide yoshinori_camp
    hide yoshinori talking2
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro worry1 at left2
    show natsumi_camp at right2
    show natsumi thinking3 at right2
    with move

    voice audio.natsumi_v_thinking3a
    n "Hmm… Maybe I should find something else to do in the meantime~! "

    hide keitaro_camp_camera
    hide keitaro worry1
    show keitaro2_camp_camera at left2
    show keitaro2 talking2 at left2
    voice audio.keitaro_v_wait3
    k "N-Natsumi, wait! D-Don’t you think you’re overworking again?"

    show natsumi confused2 at right2
    voice audio.natsumi_v_confused3a
    n "Overworking? But the day's just started, and I’m not even tired at all!"

    $ shuffle_menu()
    $ working = False
    menu:
        n "Overworking? But the day's just started, and I’m not even tired at all!{fast}"
        "I was hoping you could relax with me again.":
            $ working = True
            $ score_natsumi += 2
            show keitaro2 talking3 at left2
            voice audio.keitaro_v_well1
            k "W-What I mean is… I was hoping you could relax with me… just like we did a week ago."

            show natsumi surprised1 at right2
            voice audio.natsumi_v_surprised1
            n "Oh…!"

            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking5a
            k "I kinda noticed that you’ve started getting a little carried away with the scoutmaster’s orders again this morning…"
            k "And also how jumpy you were with getting everyone in line for the march earlier."
        "I need to tell you about something.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 talking3 at left2
            voice audio.keitaro_v_well1
            k "What I’m trying to say is that…"

            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking5a
            k "I kinda noticed that you’ve started getting a little carried away with the scoutmaster’s orders again this morning…"
            k "And also how jumpy you were with getting everyone in line for the march earlier."
        "You forgot about what we talked about last week.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 talking2 at left2
            voice audio.keitaro_v_natsumi3
            k "Did you forget what we talked about last week…?"

            show natsumi surprised1 at right2
            voice audio.natsumi_v_surprised1
            n "O-Oh…!"
        "You're making everyone feel uncomfortable.":
            $ working = True
            $ score_natsumi -= 2
            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_well1
            k "Well, it’s about what Yoichi said when we were marching together a while ago…"

            show natsumi talking4 at right2
            voice audio.natsumi_v_surprised1
            n "Oh, you don’t need to worry about that! Yoichi just loves to kid around~ "

            show keitaro2 worry1 at left2
            voice audio.keitaro_v_denial4
            k "N-No, what I mean is… maybe he had a point…"

            hide natsumi_camp
            hide natsumi talking4
            show natsumi2_camp at right2
            show natsumi2 worry2 at right2
            voice audio.natsumi_v_question2
            n "W-What do you mean…? "

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_worry3b
    k "I was hoping you’d cut yourself a little slack, especially after taking on so much. That way you could give some time for yourself…"

    hide natsumi_camp
    hide natsumi confused2
    hide natsumi surprised1
    show natsumi2_camp at right2
    show natsumi2 worry2 at right2
    voice audio.natsumi_v_apology2a
    n "O-Oh… I’m so sorry, Keitaro…! I didn’t realize I was acting like that again!"

    show keitaro2 talking1 at left2
    voice audio.keitaro_v_compassion9
    k "I-It’s alright, Natsumi. You’ve done well this past week, actually."
    k "I just noticed that you might need a little reminder today."

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at right2
    show natsumi compassion2 at right2

    n "Let me try and relax again~!"

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_sure1
    k "Sure! Just sit down with me for a bit!"

    show keitaro_camp_camera at left3
    show keitaro normal1 at left3
    show natsumi_camp at right3
    show natsumi normal1 at right3
    with move

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at right3
    show natsumi2 relief2 at right3
    voice audio.natsumi_v_inhale1b
    n "*inhale*"

    $ renpy.pause (1.0, hard=True)

    hide natsumi2_camp
    hide natsumi2 relief2
    show natsumi_camp at right3
    show natsumi relief5 at right3
    voice audio.natsumi_v_exhale1a
    n "Whew…"

    show keitaro talking1 at left3
    voice audio.keitaro_vsn2_line1
    k "There we go~"

    show natsumi compassion1 at right3
    voice audio.natsumi_vsn2_line2
    n "Thanks for keeping me in check, Keitaro. I really appreciate it."

    show keitaro smile2 at left3
    voice audio.keitaro_vsn2_line2
    k "No problem, Natsumi."

    voice audio.keitaro_vsn2_line3
    k "I understand you just care about everyone in the camp."

    show keitaro compassion3 at left3
    voice audio.keitaro_vsn2_line4
    k "I kinda just wanted to remind you that too much of anything is bad for you…"

    voice audio.keitaro_vsn2_line5
    k "You were just trying to take charge of the situation and I didn’t want anyone to misunderstand."

    hide natsumi_camp
    hide natsumi compassion1
    show natsumi2_camp at right3
    show natsumi2 confused3 at right3
    voice audio.natsumi_vsn2_line3
    n "Did I seem bossy a while ago…?"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at left3
    show keitaro2 talking2 at left3
    voice audio.keitaro_vsn2_line6
    k "N-Not really, Natsumi. You heard what Hunter said. We know why you tried to lead us like that."

    voice audio.keitaro_vsn2_line7
    k "I’m just worried that if you do too much, too often, people around could mistake your leadership and hard work as a bit… showoff-ish?"

    show natsumi2 sad2 at right3
    voice audio.natsumi_vsn2_line4
    n "Oh, no…"

    hide keitaro2_camp_camera
    hide keitaro2 talking2
    show keitaro_camp_camera at left3
    show keitaro talking1 at left3
    voice audio.keitaro_vsn2_line8
    k "W-We know it’s not like that at all, though! We all really understand that it’s... just the way you are."

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at left3
    show keitaro2 thinking1 at left3
    voice audio.keitaro_vsn2_line9
    k "I-I’m sorry if it seems like I’m crossing the line… I know you’re just being yourself-"

    show natsumi2 talking4 at right3
    voice audio.natsumi_vsn2_line5
    n "N-No! Please don’t think like that. I actually really appreciate you telling me all this…!"

    voice audio.natsumi_vsn2_line6
    n "I’m sure everyone else is thinking the same, but you explained it to me in the best way possible."

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at right3
    show natsumi compassion5 at right3
    voice audio.natsumi_vsn2_line7
    n "That being said, I’ll try and take it easy today~!"

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at left3
    show keitaro smile2 at left3
    voice audio.keitaro_vsn2_line10
    k "Ah, I’m so glad you understand. "

    show natsumi talking1 at right3
    voice audio.natsumi_vsn2_line8
    n "Besides, I’m actually getting the hang of this relaxing thing~ It really does feel nice!"

    voice audio.natsumi_vsn2_line9
    n "Setting all my worries aside and-"

    show keitaro_camp_camera at p5_4
    show keitaro surprised1 at p5_4
    show natsumi_camp at p5_5
    show natsumi surprised1 at p5_5
    with move

    show aiden_camp at p5_1
    show aiden surprised2 at p5_1

    voice audio.aiden_v_surprised4a
    a "Whoa!" with vpunch


    show keitaro_camp_camera at center
    show keitaro surprised1 at center
    show natsumi_camp at right
    show natsumi surprised1 at right
    show aiden_camp at left
    show aiden surprised2 at left
    with move

    voice audio.keitaro_v_aiden5
    k "Ah! Sir Aiden! Are you alright?!"

    show aiden talking2 at left
    voice audio.aiden_v_oops1d
    a "Whoops! My bad! I shouldn’t have carried that many bottles in one go, hahaha!"

    show natsumi surprised3 at right
    voice audio.natsumi_v_panic2
    n "Ah, are these the snacks and drinks you’re distributing, sir?"

    show aiden talking1 at left
    voice audio.aiden_v_agree1a
    a "Yep! Good thing I didn’t ruin any of ‘em when I fell!"

    hide natsumi_camp
    hide natsumi surprised3
    show natsumi2_camp at right
    show natsumi2 talking2 at right
    voice audio.natsumi_v_keitaro2
    n "Umm… Keitaro?"

    show keitaro awkward1 at center
    voice audio.keitaro_v_natsumi3
    k "I know that look, Natsumi. "

    show keitaro talking1 at center
    voice audio.keitaro_v_aiden3
    k "Sir Aiden! If you want, Natsumi and I can help you carry these and distribute them to everyone!"

    show aiden grin1 at left
    voice audio.aiden_v_amazed1
    a "That’d be awesome, bros!"

    show aiden talking3 at left
    voice audio.aiden_v_conjunction2b
    a "We need to get these sandwiches and water bottles to every camper before the breaktime ends!"
    a "Now, come and follow me. The stash should be right over here!"

    hide aiden_camp
    hide aiden talking3
    with moveoutleft

    show keitaro_camp_camera at left2
    show keitaro laugh2 at left2
    show natsumi2_camp at right2
    show natsumi2 normal1 at right2
    with move

    voice audio.keitaro_v_laugh1
    k "Haha, there goes our downtime."

    hide natsumi2_camp
    hide natsumi2 normal1
    show natsumi_camp at right2
    show natsumi laugh1 at right2
    voice audio.natsumi_v_gratitude2
    n "Thanks, Keitaro. I knew you’d let me help Sir Aiden at least this once."

    show keitaro grin1 at left2
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Natsumi! I didn’t mean we'd brush off tasks completely, especially if someone needs help!"

    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh1
    n "Haha, I’m glad to hear that."

    show keitaro playful1 at left2
    voice audio.keitaro_v_laugh4
    k "I’m still keeping an eye on you, though! I’ll make sure I’m always with you when you've got a task to do! Hehe!"

    show natsumi compassion1 at right2
    voice audio.natsumi_v_aww1
    n "Aww~ That’s really thoughtful of you, Keitaro!"

    show natsumi smile1 at right2
    voice audio.natsumi_v_gratitude1
    n "I’d really like that! Thank you so much again!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}As soon as we finished distributing the snacks and drinks with Sir Aiden, we took a little more time to eat and drink before resuming the hike.{/i}"
    play sound trekking
    $ renpy.pause (1.0, hard=True)
    k "{i}After another hour of walking, we finally arrived at the destination.{/i}"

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

    show keitaro_swim at center
    show keitaro smile2 at center
    voice audio.keitaro_v_laugh4
    k "I’m ready to swim!"

    hide keitaro_swim
    hide keitaro smile2
    show keitaro2_swim at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… It looks like everyone’s still getting changed."
    k "I wonder what they’re all wearing for swimming today…? Especially Natsumi…"

    show keitaro2_swim at right2
    show keitaro2 thinking1 at right2
    with move

    show natsumi_swim at left2
    show natsumi talking1 at left2
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Hi there, Keitaro! Looks like we’re the first ones to get in our gear~"

    hide keitaro2_swim
    hide keitaro2 thinking1
    show keitaro_swim at right2
    show keitaro amazed2 at right2
    voice audio.keitaro_v_natsumi1
    k "Whoa, Natsumi!"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Whoa, Natsumi!{fast}"
        "Spandicks.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro talking1 at right2
            voice audio.keitaro_v_amazed1
            k "Is that spandex?!"

            show natsumi talking1 at left2
            voice audio.natsumi_v_agree3a
            n "A-Ah yes, Keitaro. These are my jammers."

            hide keitaro_swim
            hide keitaro talking1
            show keitaro2_swim_blush1 at right2
            show keitaro2 awkward1 at right2
            voice audio.keitaro_v_thinking1
            k "It looks… really tight on you."
        "Damn, that's tight!":
            $ working = True
            hide keitaro_swim
            hide keitaro amazed2
            show keitaro2_swim_blush1 at right2
            show keitaro2 awkward1 at right2
            voice audio.keitaro_v_relief3
            k "T-That’s tight…!"

            show natsumi talking4 at left2
            voice audio.natsumi_v_surprised1
            n "Oh! You mean my jammers, Keitaro?"
        "You look like a professional swimmer!":
            $ working = True
            $ score_natsumi += 1
            show keitaro amazed1 at right2
            voice audio.keitaro_v_amazed1
            k "You look like a professional swimmer! "
            k "Those fit you so well! "

            show natsumi talking4 at left2
            voice audio.natsumi_v_surprised1
            n "Oh! I’m glad you like my jammers, Keitaro!"

            hide keitaro_swim
            hide keitaro amazed1
            show keitaro2_swim_blush1 at right2
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_thinking5a
            k "T-They must be really tight, huh?"
        "You look so sexy!":
            $ working = True
            $ score_natsumi += 2
            hide keitaro_swim
            hide keitaro amazed2
            show keitaro2_swim_blush1 at right2
            show keitaro2 talking2 at right2
            voice audio.keitaro_v_relief5b
            k "You look so sexy!!"

            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_aah2
            k "A-Ah..! I mean… Your swimsuit fits you so well…!"

            show natsumi compassion1 at left2
            voice audio.natsumi_v_aww1
            n "Aww~ That’s so flattering coming from you, Keitaro!"
            n "I’m glad you like me in my jammers!"

            voice audio.keitaro_v_perv2b
            k "They’re kinda tight on you, though… I can see your thigh muscles and..."

            hide keitaro2_swim_blush1
            hide keitaro2 thinking2
            show keitaro_swim at right2
            show keitaro shy1 at right2
            k "*gulp*"
    show natsumi talking1 at left2
    voice audio.natsumi_v_unsure1d
    n "Well, most swimsuits are designed to be tight to reduce water resistance and for better mobility!"

    show natsumi laugh3 at left2
    n "Meanwhile, looser clothes make it harder for you to move when swimming. "

    hide keitaro2_swim_blush1
    hide keitaro2 awkward1
    hide keitaro2 worry1
    hide keitaro2 thinking1
    show keitaro_swim at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_oh4
    k "Oh, I see… Why didn’t you wear that in the sportsfest then?"

    hide natsumi_swim
    hide natsumi talking2
    show natsumi2_swim at left2
    show natsumi2 talking1 at left2
    voice audio.natsumi_v_surprised4e
    n "I thought it would be troublesome for Scoutmaster Yoshi to get everyone changed into their swimwear."
    n "And besides, Seto was wearing the same thing I was. It would’ve been unfair if I chose to wear this instead."

    hide natsumi2_swim
    hide natsumi2 talking1
    show natsumi_swim at left2
    show natsumi talking1 at left2
    voice audio.natsumi_v_conjunction1
    n "But enough about me. You look adorable in your swimwear, Keitaro!"

    hide keitaro_swim
    hide keitaro talking2
    show keitaro_swim_blush1 at right2
    show keitaro panic1 at right2
    voice audio.keitaro_v_surprised7
    k "E-Eh? "

    show natsumi grin1 at left2
    voice audio.natsumi_v_laugh4b
    n "You look like a lemon-lime soda can~!"

    hide keitaro_swim_blush1
    hide keitaro panic1
    show keitaro_swim at right2
    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh1
    k "Haha! That’s a weird compliment, Natsumi! "

    show natsumi compassion1 at left2
    voice audio.natsumi_v_denial3a
    n "Ah, what I mean is, you look refreshing and cool, that’s all!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_gratitude3a
    k "Haha, thanks!"

    show keitaro_swim at p4_3
    show keitaro normal1 at p4_3
    show natsumi_swim at p4_2
    show natsumi normal1 at p4_2
    with move

    show hiro_swim at p4_1
    show hiro talking2 at p4_1
    show hunter_swim at p4_4
    show hunter normal1 at p4_4
    with dissolve

    voice audio.hiro_v_greeting1
    hi "Hey, guys~! "

    show hunter talking3 at p4_4
    voice audio.hunter_v_soo1b1
    hu "Looks like you two are really excited to swim, huh?"

    show hiro talking1 at p4_1
    voice audio.hiro_v_natsumi1
    hi "Dang, Natsumi! Can your body even breathe in that? It looks really tight."

    show natsumi laugh1 at p4_2
    voice audio.natsumi_v_dontworry1
    n "Oh, don’t worry, Hiro. It’s actually really elastic, so it’s quite comfy."

    voice audio.yoichi_v_hah2
    yi "Ha! You call that tight?!"

    show hiro_swim at p5_1
    show hiro normal2 at p5_1
    show natsumi_swim at p5_2
    show natsumi normal1 at p5_2
    show keitaro_swim at p5_3
    show keitaro normal1 at p5_3
    show hunter_swim at p5_4
    show hunter normal1 at p5_4
    with move

    show yoichi2_swim at p5_5
    show yoichi2 playful1 at p5_5
    with dissolve

    voice audio.yoichi_v_loadof7
    yi "Get a load of this! "

    hide hunter_swim
    hide hunter normal1
    show hunter2_swim at p5_4
    show hunter2 shy1 at p5_4
    voice audio.hunter_v_yoichi5
    hu "A-Ah, Yoichi! That’s quite… revealing."

    show yoichi2 grin1 at p5_5
    voice audio.yoichi_v_happy3
    yi "Haha! I know, right? Finally got the chance to show most of the goods today!"

    hide yoichi2_swim
    hide yoichi2 grin1
    show yoichi_swim at p5_5
    show yoichi talking2 at p5_5
    voice audio.yoichi_v_lame1
    yi "You guys are all lame! You all look like stick people!"

    show yoichi confident2 at p5_5
    voice audio.yoichi_v_confident3
    yi "Feast your eyes on my awesome bod!"

    show hiro angry3 at p5_1
    voice audio.hiro_v_hey2
    hi "H-hey, Wolfboy! Stop being such a showoff!"

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hehe3
    yi "It’s not my fault I look this HOT! Hehe!"

    play music foolish_trio loop
    show hiro_swim at p8_1
    show hiro surprised2 at p8_1
    show keitaro_swim at p8_3
    show keitaro surprised1 at p8_3
    show yoichi_swim at p8_5
    show yoichi normal1 at p8_5
    show natsumi_swim at p8_2
    show natsumi surprised1 at p8_2
    show hunter2_swim at p8_4
    show hunter2 normal1 at p8_4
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
    voice audio.keitaro_v_thinking5a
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

    hide yoichi_swim
    hide yoichi playful1
    show yoichi2_swim at p5_2
    show yoichi2 talking1 at p5_2
    voice audio.yoichi_v_hey1
    yi "Hey, how come you’re actually joining in and having fun with us, anyway? "
    yi "Shouldn’t you be like, doing chores or some other dorky crap?"

    hide natsumi2_swim
    hide natsumi2 sigh1
    show natsumi_swim at p5_3
    show natsumi talking2 at p5_3
    voice audio.natsumi_v_unsure1
    n "W-Well, the scoutmasters didn’t have any orders for me. So, I thought I’d join you guys instead!"

    show hiro surprised1 at p5_1
    voice audio.hiro_v_surprised1a
    hi "Oh! I like this Natsumi! He’s fun! Haha!"

    show yoichi2 thinking1 at p5_2
    voice audio.yoichi_v_thinking1
    yi "Eh… Let’s see if Mr. Perfect 2.0 knows how take a joke."

    show yoichi2_swim at p5_3
    show yoichi2 playful1 at p5_3
    with move

    show yoichi2_swim at p5_2
    show yoichi2 playful1 at p5_2
    with move

    hide natsumi_swim
    hide natsumi talking2
    show natsumi_swim2 at p5_3
    show natsumi panic1 at p5_3
    with dissolve

    voice audio.natsumi_v_annoyed2
    n "H-Hey! My goggles! Give them back!"


    voice audio.yoichi_v_natsumi2
    yi "You snooze you lose, Mr. Perfect!"

    show natsumi angry1 at p5_3
    voice audio.natsumi_v_yoichi2
    n "Yoichi! You’re always so immature!"

    show yoichi2 annoyed1 at p5_2
    voice audio.yoichi_v_ignored1
    yi "Oh, come on! Loosen up a little, would ya? I thought you wanna have a little fun?"

    hide natsumi_swim2
    hide natsumi angry1
    show natsumi2_swim2 at p5_3
    show natsumi2 shy2 at p5_3
    voice audio.natsumi_v_agree8c
    n "Y-Yes, I do… but could you please give back my goggles at least?"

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

    show natsumi2 sigh1 at p5_3
    voice audio.natsumi_v_sigh4
    n "*sigh* Don’t worry, Hunter. I’ll just go get them myself."

    hide natsumi2_swim2
    hide natsumi2 sigh1
    with moveoutright

    show hiro surprised1 at p5_1
    voice audio.hiro_v_surprised1a
    hi "Whoa! I almost forgot how good Natsumi is at swimming."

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
    k "I'll never get used to seeing Natsumi swim like that."

    show yoichi pout1 at p5_2
    voice audio.yoichi_v_apology3
    yi "Hmph! More like a sissy mermaid! He’s not that cool! "

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_conjunction1
    n "Anyway, if any of you guys want to learn how to swim, I’d be happy to teach!"

    show hiro talking1 at p5_1
    voice audio.hiro_v_surprised1a
    hi "Oh! That sounds interesting! Count me in!"

    show keitaro excited2 at p5_5
    voice audio.keitaro_v_excited4a
    k "Oh, me too! That sounds fun!"

    show hunter laugh2 at p5_4
    voice audio.hunter_v_laugh1
    hu "Haha, you guys go ahead. I’ll just stay here and watch!"

    show hiro talking2 at p5_1
    voice audio.hiro_v_idea2
    hi "Teach me that thing where you kinda just stay in the water and… not drown."

    show natsumi talking4 at p5_3
    voice audio.natsumi_v_surprised1b
    n "Oh, you mean floating, Hiro? "
    n "I’d be glad to teach you the basics! "

    hide yoichi_swim
    hide yoichi pout1
    show yoichi2_swim at p5_2
    show yoichi2 angry2 at p5_2
    voice audio.yoichi_v_natsumi3
    yi "Not everyone is as big a nerd as you, Mr. Perfect!"

    hide hunter_swim
    hide hunter laugh2
    show hunter2_swim at p5_4
    show hunter2 confused2 at p5_4
    voice audio.hunter_v_suspicious2
    hu "W-Wait. Yoichi, were you actually paying attention to Natsumi just now?"

    show yoichi2 annoyed1 at p5_2
    voice audio.yoichi_v_disagree4
    yi "Nope."

    hide hunter2_swim
    hide hunter2 confused2
    show hunter_swim at p5_4
    show hunter laugh1 at p5_4
    voice audio.hunter_v_natsumi5
    hu "I think Yoichi wants to learn how to swim too, Natsumi!"

    show yoichi2 angry4 at p5_2
    voice audio.yoichi_v_grr2
    yi "Just finish the damn lessons already! "

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_agree5a
    n "Haha! Alright then."

    show natsumi grin3 at p5_3
    voice audio.natsumi_v_conjunction1
    n "The number one rule in floating, Hiro, is first learning how to relax. "

    show yoichi2 annoyed2 at p5_2
    voice audio.yoichi_v_annoyed2
    yi "Pff! That’s like the last thing I expected to come out of your mouth, Mr. Perfect."

    show hunter angry1 at p5_4
    voice audio.hunter_v_yoichi4
    hu "Yoichi, please let Natsumi finish. You wanna learn too, don't you?"

    show yoichi2 angry2 at p5_2
    voice audio.yoichi_v_apology2
    yi "Hmph!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_conjunction3b
    n "As I was saying, you might experience a little panic when water enters your ears, but don’t worry. The water won’t ever reach any place it shouldn’t."
    n "Make sure not to tilt your head when you’re floating. Just relax and let the water carry you~ It’s just like lying down on your own bed."

    show hiro confused1 at p5_1
    voice audio.hiro_v_thinking3a
    hi "Hm… I’m gonna try…"

    hide hiro_swim
    hide hiro confused1
    with dissolve

    voice audio.hiro_v_confused1
    hi "L-Like this…?"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_agree3a
    n "Yeah! That’s great!"

    show keitaro amazed1 at p5_5
    voice audio.keitaro_v_amazed1
    k "Wow! Hiro! You learned that quick! "

    voice audio.hiro_v_happy1
    hi "Look at me! I’m floating! "

    voice audio.hiro_v_surprised2a
    hi "W-Wah!" with vpunch

    show hiro_swim at p5_1
    show hiro pain1 at p5_1
    with dissolve

    voice audio.hiro_v_angry4a
    hi "*cough* *cough*"

    show natsumi laugh1 at p5_3
    voice audio.natsumi_v_laugh2
    n "Ahaha, well, if you tense up, you might sink! It’s all about balance and staying relaxed, really."

    hide yoichi2_swim
    hide yoichi2 angry2
    with dissolve

    voice audio.yoichi_v_annoyed5b2
    yi "EUGH! *cough*" with vpunch

    show yoichi_swim at p5_2
    show yoichi angry1 at p5_2
    with dissolve

    voice audio.yoichi_v_angry1
    yi "God damn it! This is hard as hell! No way am I doing this!"

    show natsumi relief1 at p5_3
    voice audio.natsumi_v_laugh1
    n "Haha, it just takes practice. Even I had a hard time doing it when I was little, but I just kept at it ever since."

    show keitaro laugh1 at p5_5
    voice audio.keitaro_v_laugh1
    k "Haha, that explains why you’re such a good swimmer, Natsumi!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_keitaro2
    n "What about you, Keitaro? Do you want to learn how to float too?"

    show keitaro talking1 at p5_5
    voice audio.keitaro_v_compassion10
    k "It’s alright, Natsumi! I already know how to do it."

    show keitaro talking2 at p5_5
    voice audio.keitaro_v_well1
    k "Although, I guess I do want to know how to swim faster~"

    show natsumi talking3 at p5_3
    voice audio.natsumi_v_isee2
    n "Oh, I see~ I assume you know how to do a couple strokes, then?"

    show keitaro confused1 at p5_5
    voice audio.keitaro_v_surprised6
    k "S-Strokes…? I just move my arms and legs until I get where I’m going, haha…"

    show natsumi thinking1 at p5_3
    voice audio.natsumi_v_thinking3a
    n "How about you show me what you can do, and we’ll start from there."

    show keitaro talking1 at p5_5
    voice audio.keitaro_v_agree5a
    k "Okay! Hold on!"

    hide keitaro_swim
    hide keitaro talking1
    with dissolve

    hide natsumi_swim
    hide natsumi thinking1
    show natsumi2_swim at p5_3
    show natsumi2 thinking1 at p5_3
    n "..."

    hide hunter_swim
    hide hunter angry1
    show hunter2_swim at p5_4
    show hunter2 thinking2 at p5_4
    hu "..."

    show yoichi laugh3 at p5_2
    voice audio.yoichi_v_happy3
    yi "HAHAHA!"

    show hiro angry1 at p5_1
    voice audio.hiro_v_keitaro12
    hi "Keitaro, you’re not going anywhere! "

    show keitaro2_swim at p5_5
    show keitaro2 talking2 at p5_5
    voice audio.keitaro_v_well1
    k "W-Well… That was my best… "

    hide natsumi2_swim
    hide natsumi2 thinking1
    show natsumi_swim at p5_3
    show natsumi laugh2 at p5_3
    voice audio.natsumi_v_conjunction2
    n "Your footwork is actually alright. I see your legs are doing a style called 'frog' stroke."

    show hiro laugh1 at p5_1
    voice audio.hiro_v_laugh1
    hi "Haha, that sounds exactly like Keitaro!"

    show yoichi confused3 at p5_2
    voice audio.yoichi_v_confused1
    yi "Did you just make all that up, Mr. Perfect?!"

    show natsumi compassion5 at p5_3
    voice audio.natsumi_v_laugh2
    n "Haha, not really, Yoichi. What Keitaro just did is a swimming style technically called ‘breaststroke’! "

    show natsumi thinking1 at p5_3
    voice audio.natsumi_v_thinking3a
    n "Some people just call it a 'frog' stroke because it looks like a frog swimming in the water."
    n "It’s just Keitaro’s arm movements that are keeping him from going anywhere."

    show keitaro2 talking2 at p5_5
    voice audio.keitaro_v_natsumi1
    k "Could you teach me how to do the breaststroke properly, Natsumi?"

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_agree4a
    n "Of course!"

    show natsumi_swim at p5_4
    show natsumi talking2 at p5_4
    show hunter2_swim at p5_3
    show hunter2 normal1 at p5_3
    with move

    show cg_fade at truecenter
    show fx_natsumi3_1 at fx_pos with dissolve

    voice audio.natsumi_v_confident2
    n "Position your arms like this…"
    n "And for your lower body, remember to take the force from your thighs rather from your legs. Then let your legs and feet flow along with the water!"

    voice audio.natsumi_v_theresmore2
    n "Closing the fingers on your hands and feet will help you push the water better! It’s just like having flippers!"
    n "There are three steps in arm movement - the Catch, the Pull and the Recovery."

    voice audio.natsumi_v_yum1b
    n "A fun way to learn this is to imagine scooping a gigantic bowl of ice cream, pushing towards your mouth to eat, and then doing it again."
    n "The key to swimming efficiently is to maximize the distance you travel with minimum effort exerted!"

    voice audio.keitaro_v_confident1
    k "Okay, let me try~"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound splash
    $ renpy.pause (1.0, hard=True)

    scene bg_beach3_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesday loop

    show hunter_swim at p6_1
    show hunter normal1 at p6_1
    show yoichi2_swim at p6_2
    show yoichi2 normal1 at p6_2
    show hiro_swim at p6_3
    show hiro normal1 at p6_3
    show natsumi_swim at p6_5
    show natsumi normal1 at p6_5
    show keitaro_swim at p6_6
    show keitaro panic2 at p6_6
    voice audio.keitaro_v_panic2
    k "W-Wahh--!"

    hide keitaro_swim
    hide keitaro panic2
    show keitaro2_swim at p6_6
    show keitaro2 pain1 at p6_6
    voice audio.keitaro_v_sick2a
    k "*cough cough*"

    show keitaro2 sigh2 at p6_6

    k "I can’t believe I still flipped. Did I do something wrong?"

    show yoichi2 annoyed1 at p6_2
    voice audio.yoichi_v_annoyed2
    yi "Pfff. Probably because Mr. Perfect here kept talking about ice cream instead of teaching you right."

    show hiro angry1 at p6_3
    voice audio.hiro_v_insult2
    hi "That's what he was using to teach Keitaro, you dummy!"

    show hunter thinking2 at p6_1
    voice audio.hunter_v_thinking1
    hu "It was an analogy to help him understand the instruction better, Yoichi…"

    show yoichi2 angry3 at p6_2
    voice audio.yoichi_v_whatever3
    yi "Whatever with you guys' anal-mumbo-jumbo!"

    show natsumi talking2 at p6_5
    voice audio.natsumi_v_unsure1
    n "Well, swimming is all about practice and learning technique."

    show natsumi grin1 at p6_5
    voice audio.natsumi_v_compassion6b
    n "It’s alright if you don't get it right the first time!"

    show natsumi talking1 at p6_5
    voice audio.natsumi_v_here
    n "Here, Keitaro. Let me lift you up while you start stroking again. Maybe it’ll help you balance a lot easier."

    show keitaro2 talking1 at p6_6
    voice audio.keitaro_v_okay1
    k "O-Okay…"

    show cg_fade at truecenter
    show fx_natsumi3_2 at fx_pos with dissolve

    voice audio.natsumi_v_therewego1
    n "There~ How’s that? "

    voice audio.keitaro_v_thinking2
    k "Umm…"
    k "{i}(Natsumi’s hands… They're touching me down there…){/i}"

    voice audio.natsumi_v_comeon2
    n "You can start moving your legs now~! "

    voice audio.keitaro_v_okay1
    k "O-Okay…"

    k "{i}(Hngh… I can feel my crotch rubbing against his palm…! This is bad!){/i}"

    voice audio.natsumi_v_keitaro3
    n "Keep moving, Keitaro! You’re doing better!"
    k "{i}(I… can’t concentrate like this!){/i}"

    hide fx_natsumi3_2
    show fx_natsumi3_3 at fx_pos

    voice audio.keitaro_v_aah2
    k "Ahh…!"

    voice audio.natsumi_v_impressed2
    n "That’s good breathing technique, Keitaro!"

    k "{i}(Is Natsumi really trying to turn me on like this?!){/i}"
    k "{i}(M-My dick is getting so hard!){/i}"

    voice audio.natsumi_v_keitaro3
    n "Hey, Keitaro. I can feel your muscles getting a little tense! Try to relax more."

    hide fx_natsumi3_3
    show fx_natsumi3_4 at fx_pos
    voice audio.keitaro_v_natsumi5
    k "N-Natsumi…!"

    voice audio.natsumi_v_compassion7c
    n "Oops! Don’t raise your butt too much! You’re gonna sink if you keep moving your hips like that! "
    k "{i}(This is crazy! Natsumi must be doing this on purpose by now!){/i}"

    voice audio.keitaro_v_surprised1c
    k "GAH! I can’t do this anymore!"

    hide cg_fade
    hide fx_natsumi3_4 with dissolve

    hide keitaro2_swim
    hide keitaro2 talking1
    show keitaro_swim_blush2 at p6_6
    show keitaro panic2 at p6_6
    voice audio.keitaro_v_aah2
    k "A-Ah! Guys, I gotta do something really quick. N-Natsumi, come with me…!!"

    show natsumi surprised3 at p6_5
    voice audio.natsumi_v_question3b
    n "W-Wha…?!"

    hide keitaro_swim_blush2
    hide keitaro panic2
    hide natsumi_swim
    hide natsumi surprised3
    with moveoutright

    show hunter_swim at left
    show hunter confused1 at left
    show yoichi2_swim at center
    show yoichi2 annoyed1 at center
    show hiro_swim at right
    show hiro normal1 at right
    with move

    hide hiro_swim
    hide hiro normal1
    show hiro2_swim at right
    show hiro2 confused1 at right
    voice audio.hiro_v_thinking3a
    hi "O… kay? That was weird."

    hide hunter_swim
    hide hunter confused1
    show hunter2_swim at left
    show hunter2 thinking2 at left
    voice audio.hunter_v_doubt2
    hu "And it sounded urgent…"

    show yoichi2 angry2 at center
    voice audio.yoichi_v_annoyed2
    yi "Who cares? Keitaro probably just needed to take a dump!"

    show hunter2 talking2 at left
    voice audio.hunter_v_conjunction4a1
    hu "But why did Natsumi need to-"

    show yoichi2 angry1 at center
    voice audio.yoichi_v_hiro4
    yi "TORCH-HEAD! Teach me that floating thing before Mr. Perfect gets back!" with vpunch

    show hiro2 playful1 at right
    voice audio.hiro_v_sooo2
    hi "So, you seriously did wanna learn…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show natsumi2_swim at left2
    show natsumi2 panic2 at left2
    show keitaro2_swim_blush1 at right2
    show keitaro_sweat2 at right2
    show keitaro2 shy1 at right2
    voice audio.natsumi_v_keitaro7
    n "K-Keitaro! W-Where are we going?"

    show keitaro2 awkward2 at right2
    voice audio.keitaro_v_dontworry2
    k "As far away from them as possible!"

    show natsumi2 awkward1 at left2
    voice audio.natsumi_v_worry1c
    n "W-Why? What’s going on?"

    $ shuffle_menu()
    $ working = False
    menu:
        n "W-Why? What’s going on?{fast}"
        "You were groping my crotch!":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 panic1 at right2
            voice audio.keitaro_v_natsumi4
            k "Y-You were groping my crotch, Natsumi…"

            hide natsumi2_swim
            hide natsumi2 talking2
            show natsumi_swim at left2
            show natsumi panic2 at left2
            voice audio.natsumi_v_panic2
            n "W-Wha…! Was I…?!"
        "You pervert!":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 shy4 at right2
            voice audio.keitaro_v_natsumi3
            k "You’re such a pervert, Natsumi…"

            show natsumi2 panic2 at left2
            voice audio.natsumi_v_confused3a
            n "E-Eh? What did I do…?"

            show keitaro2 panic1 at right2
            voice audio.keitaro_v_well2
            k "W-Well… you were groping my crotch…"

            hide natsumi2_swim
            hide natsumi2 panic2
            show natsumi_swim at left2
            show natsumi surprised2 at left2
            voice audio.natsumi_v_surprised1
            n "Oh!"
        "Don't act like you don't know!":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 angry3 at right2
            voice audio.keitaro_v_hmph1
            k "Don’t act like you don’t know, Natsumi… "

            show natsumi2 sad2 at left2
            voice audio.natsumi_v_keitaro5
            n "I-I really don’t, Keitaro. What happened? "

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_natsumi3
            k "Natsumi… you were groping my crotch…"

            hide natsumi2_swim
            hide natsumi2 sad2
            show natsumi_swim at left2
            show natsumi surprised2 at left2
            voice audio.natsumi_v_surprised1
            n "Oh!"
        "I told you not to do it in public!":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 angry1 at right2
            voice audio.keitaro_v_well1
            k "W-Well, I did tell you this kind of thing was supposed to be private! "

            show natsumi2 confused1 at left2
            voice audio.natsumi_v_confused3a
            n "W-What are you talking about, Keitaro? "

            show keitaro2 angry3 at right2
            voice audio.keitaro_v_hmph1
            k "You were groping my crotch! "

            hide natsumi2_swim
            hide natsumi2 confused1
            show natsumi_swim at left2
            show natsumi surprised2 at left2
            voice audio.natsumi_v_surprised1
            n "Oh!"

    show natsumi sad1 at left2
    voice audio.natsumi_v_apology2
    n "I’m so sorry, Keitaro! I didn’t mean to…!"
    n "I honestly thought that I was holding your leg muscle! It just felt so hard in my hand! "

    show keitaro2 worry2 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah… Is that so…?"

    show keitaro2 sigh4 at right2
    voice audio.keitaro_v_sigh1
    k "*sigh* I’m sorry… again..."
    k "I was just so nervous our friends would see me turned on like that…"

    hide natsumi_swim
    hide natsumi sad1
    show natsumi2_swim at left2
    show natsumi2 confused2 at left2
    voice audio.natsumi_v_confused3a
    n "You were turned on, Keitaro…?"

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_agree4a
    k "Y-Yes… "

    show natsumi2 talking3 at left2
    voice audio.natsumi_v_surprised2
    n "Oh… Is that why you brought me here?"

    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_well1
    k "Well, not exactly… I just thought you were giving me signals that you’d wanted to do it again…"

    hide natsumi2_swim
    hide natsumi2 talking3
    show natsumi_swim_blush1 at left2
    show natsumi talking1 at left2
    voice audio.natsumi_v_surprised1d
    n "OH! Of course, I’d love to have sex with you again, Keitaro!" with vpunch

    hide keitaro_sweat1
    hide keitaro2_swim_blush1
    hide keitaro2 thinking1
    show keitaro_swim_blush1 at right2
    show keitaro panic2 at right2
    voice audio.keitaro_v_panic2
    k "Wha…!!"

    hide natsumi_swim_blush1
    hide natsumi talking1
    show natsumi2_swim_blush1 at left2
    show natsumi2 shy2 at left2
    voice audio.natsumi_v_conjunction7
    n "I’ve been waiting for you to ask me the last few days, in fact!"
    n "A-And I’ve been practicing on my own! Like I promised!"

    hide natsumi2_swim_blush1
    hide natsumi2 shy2
    show natsumi_swim_blush1 at left2
    show natsumi angry2 at left2
    voice audio.natsumi_v_thinking3a
    n "Ever since the sportsfest, I’ve been doing it at least two times a day, every time I take a bath! Just like you do!"

    show keitaro panic1 at right2
    voice audio.keitaro_v_question5
    k "W-Wait...! I don’t do it that ofte-"

    show natsumi excited1 at left2
    voice audio.natsumi_v_iguaranteeit2
    n "I’m sure I've definitely improved since then too! I think I learned a lot of new tricks!"
    n "I've really just been waiting for us to get a chance to do it like this again…!"

    hide keitaro_swim_blush1
    hide keitaro panic1
    show keitaro2_swim_blush1 at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_well1
    k "W-Well… Natsumi, I think you’re getting too excited about this…"

    show natsumi angry2 at left2
    voice audio.natsumi_v_agree4a
    n "Of course I am, Keitaro! I still can’t get over with what we did last week! I've been thinking about it every time we hang out together too!"

    hide natsumi_swim_blush1
    hide natsumi talking4
    show natsumi2_swim_blush1 at left2
    show natsumi2 shy1 at left2
    voice audio.natsumi_v_but4
    n "But since we promised it would be a secret… I've really been holding it in…"
    k "{i}(It looks like I’m not the only one who feels this way…){/i}"
    k "{i}(I have to admit, I’ve been staring at him a lot today too, walking around shirtless and in that tight swimwear…){/i}"
    k "{i}(Hearing this from Natsumi and seeing him this excited over what we're about to do... it’s like I’m seeing a new side of him. I really like it.){/i}"

    hide natsumi2_swim_blush1
    hide natsumi2 shy1
    show natsumi2_swim_blush2 at left2
    show natsumi2 shy2 at left2
    voice audio.natsumi_v_conjunction8b
    n "S-So… Keitaro? Is it alright with you if we do it again right now…?"

    show keitaro2 talking2 at right2
    voice audio.keitaro_v_agree4b
    k "Yes, Natsumi…"


    $ foreplay_bg = "beach"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Natsumi"
    $ label_afterforeplay = "afterforeplay_day15_natsumi"
    $ foreplay_costume_char1 = "beach"
    $ foreplay_costume_char2 = "beach"
    jump foreplay

    label afterforeplay_day15_natsumi:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        scene cg black with fade

        k "{i}Natsumi and I groped and squeezed each other all over. Touching our bodies together like this got us really turned on.{/i}"
        k "{i}Before I knew it, Natsumi carefully laid me down in the water. He put himself on top of me, almost forgetting the fact that we were out in the open.{/i}"

        scene cg black with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music opposites_attract loop
        play bgsound sfxloop_wavesday loop

        jump day15_natsumi_2

    label day15_aftersxnatsumi:

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)
        k "{i}After we caught our breath, Natsumi and I paused to lay down floating on the calming waters… letting the waves wash the cum off our bodies.{/i}"
        k "{i}Once we were clean, the both of us sat by each other’s side on the seashore.{/i}"

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        scene bg_beach_day with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_day loop
        play bgsound sfxloop_wavesday loop

        show natsumi_swim at left2
        show natsumi relief4 at left2
        show keitaro_swim at right2
        show keitaro relief1 at right2
        voice audio.natsumi_v_sigh1
        n "Ahh… That felt so great, Keitaro…"

        show natsumi laugh2 at left2
        voice audio.natsumi_v_laugh1
        n "I feel so relaxed now, like I could just lie down here sunbathing all day, haha!"

        show keitaro compassion3 at right2
        voice audio.keitaro_v_oh4
        k "Oh, I’m glad to see you so relaxed, Natsumi."
        k "You really went all out a while ago, huh?"

        show natsumi talking1 at left2
        voice audio.natsumi_v_agree4a
        n "Of course, Keitaro! I wanted to show you just how much I’ve learned since our first time!"

        hide keitaro_swim
        hide keitaro compassion3
        show keitaro2_swim at right2
        show keitaro2 talking2 at right2
        voice audio.keitaro_v_well1
        k "W-Well… You don’t really have to ‘learn’ anything, Natsumi… As long as you feel great doing it…"

        show natsumi compassion2 at left2
        voice audio.natsumi_v_denial3c
        n "Haha, I was just so embarrassed I didn't know anything the last time we did it… So I really wanted to make up for it this time."
        n "And I used my hands like you told me! I hope you felt good too!"

        show keitaro2 compassion3 at right2
        voice audio.keitaro_v_agree2
        k "A-Ah, yes, Natsumi. I really did…"

        show natsumi talking1 at left2
        voice audio.natsumi_v_conjunction8c
        n "Tell me which part you liked best!"

        $ shuffle_menu()
        $ working = False
        menu:
            n "Tell me which part you liked best!{fast}"
            "This is so awkward...":
                $ working = True
                $ score_natsumi -= 2
                hide keitaro2_swim
                hide keitaro2 compassion3
                show keitaro2_swim_blush1 at right2
                show keitaro2 sad1 at right2
                voice audio.keitaro_v_natsumi4
                k "Do I really have to answer, Natsumi…? "
                k "This is too awkward…"

                show natsumi surprised2 at left2
                voice audio.natsumi_v_surprised1
                n "O-Oh…! I’m sorry about that, Keitaro! I didn’t mean to make you feel that way!"
            "When you were on top of me...":
                $ working = True
                $ score_natsumi += 1
                hide keitaro2_swim
                hide keitaro2 compassion3
                show keitaro2_swim_blush1 at right2
                show keitaro2 thinking1 at right2
                voice audio.keitaro_v_well1
                k "W-Well… It was umm… when you were on top of me…"

                hide natsumi_swim
                hide natsumi talking1
                show natsumi_swim_blush1 at left2
                show natsumi laugh2 at left2
                voice audio.natsumi_v_surprised1
                n "Oh, I liked that too! I could see your face so clearly with every move we made! "
                n "It’s so different compared to when I’m doing it alone!"

                hide keitaro2_swim_blush1
                hide keitaro2 thinking1
                show keitaro2_swim_blush2 at right2
                show keitaro2 awkward2 at right2
                voice audio.keitaro_v_panic2
                k "Wahhh… Natsumi… Is it alright if we talk about something else now?"

                show natsumi grin3 at left2
                voice audio.natsumi_v_but3
                n "But I’d really love to know more about it so I know how to do better next time!"
                n "We should really do this more often, Keita-"
            "When you came...":
                $ working = True
                $ score_natsumi += 2
                hide keitaro2_swim
                hide keitaro2 compassion3
                show keitaro2_swim_blush1 at right2
                show keitaro2 thinking1 at right2
                voice audio.keitaro_v_well2
                k "W-Well… It was umm… when you came…"

                hide natsumi_swim
                hide natsumi talking1
                show natsumi_swim_blush1 at left2
                show natsumi laugh2 at left2
                voice audio.natsumi_v_surprised1
                n "Oh, me too! We sure came a lot, huh Keitaro?"
                n "It’s so different compared to when I’m doing it alone!"

                hide keitaro2_swim_blush1
                hide keitaro2 thinking1
                show keitaro2_swim_blush2 at right2
                show keitaro2 awkward2 at right2
                voice audio.keitaro_v_panic2
                k "Wahhh… Natsumi… Is it alright if we talk about something else now?"

                show natsumi grin3 at left2
                voice audio.natsumi_v_but3
                n "But I’d really love to know more about it so I know how to do better next time!"
                n "We should really do this more often, Keita-"
            "When you put it in...":
                $ working = True
                $ score_natsumi += 2
                hide keitaro2_swim
                hide keitaro2 compassion3
                show keitaro2_swim_blush1 at right2
                show keitaro2 thinking2 at right2
                voice audio.keitaro_v_well2
                k "W-Well… It was umm…. when you put it in…"

                hide natsumi_swim
                hide natsumi talking1
                show natsumi_swim_blush1 at left2
                show natsumi laugh2 at left2
                voice audio.natsumi_v_surprised1
                n "Oh, me too! Your moans were so cute when I put it inside you!"

                voice audio.natsumi_v_theresmore2
                n "And they just kept sounding sexier with every move I made!"
                n "It’s so different compared to when I’m doing it alone!"

                hide keitaro2_swim_blush1
                hide keitaro2 thinking1
                show keitaro2_swim_blush2 at right2
                show keitaro2 awkward2 at right2
                voice audio.keitaro_v_panic2
                k "Wahhh… Natsumi… Is it alright if we talk about something else now?"

                show natsumi grin3 at left2
                voice audio.natsumi_v_but3
                n "But I’d really love to know more about it so I know how to do better next time!"
                n "We should really do this more often, Keita-"
        hide keitaro2_swim_blush2
        hide keitaro2_swim_blush1
        hide keitaro2 awkward2
        hide keitaro2 sad1
        show keitaro_swim_blush1 at right2
        show keitaro pain1 at right2
        voice audio.keitaro_v_conjunction1b
        k "A-Anyway! I think we’ve been out here too long! The others must be looking for us by now…"

        hide natsumi_swim_blush1
        hide natsumi grin3
        show natsumi_swim at left2
        show natsumi talking1 at left2
        voice audio.natsumi_v_agree3a
        n "Oh yeah! That’s right…!"

        show natsumi thinking1 at left2
        voice audio.natsumi_v_thinking3a
        n "And I’m feeling quite hungry too after all ‘that’!"

        show keitaro compassion3 at right2
        show keitaro_sweat1 at right2
        voice audio.keitaro_v_rush2
        k "Then let’s go meet up with everyone for lunch!"

        show natsumi talking1 at left2
        voice audio.natsumi_v_agree5a
        n "Alright, Keitaro!"

        scene cg black with fade
        k "{i}Eventually, we went back to the others and joined them for lunch…{/i}"

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        scene bg_beach_day_tent with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music coastal_groove loop
        play bgsound sfxloop_wavesday loop

        show yoichi_swim at p5_1
        show yoichi talking1 at p5_1
        show hiro_swim at p5_2
        show hiro normal1 at p5_2
        show hunter_swim at p5_3
        show hunter normal1 at p5_3
        show keitaro_swim at p5_4
        show keitaro normal1 at p5_4
        show natsumi_swim at p5_5
        show natsumi normal1 at p5_5
        voice audio.yoichi_v_hah1
        yi "Hah! Look who finally came back!"

        show keitaro talking1 at p5_4
        voice audio.keitaro_v_greeting1
        k "H-Hey, guys! Looks like you're all already having lunch, huh?"

        show hunter talking1 at p5_3
        voice audio.hunter_v_surprised1
        hu "Oh! Keitaro, Natsumi! Come and join us!"

        show natsumi talking1 at p5_5
        voice audio.natsumi_v_agree6a
        n "Don’t mind if we do! We’re really hungry!"

        show hiro laugh1 at p5_2
        voice audio.hiro_v_laugh2
        hi "Hehe~ Bro-Aiden’s cooking is awesome, isn't it?"

        show natsumi smile1 at p5_5
        voice audio.natsumi_v_yum1c
        n "*munch* Y-Yeah! *munch* This is really great!"

        show keitaro worry1 at p5_4
        voice audio.keitaro_v_natsumi3
        k "S-Slow down, Natsumi."

        show hunter surprised3 at p5_3
        voice audio.hunter_v_surprised2
        hu "Oh… Natsumi was really hungry! I’ve never seen him eat like this. "

        show hiro confused1 at p5_2
        voice audio.hiro_v_impatient2
        hi "Just where did you guys go anyway? And what was up with you running away like that, Keitaro?"

        show keitaro panic2 at p5_4
        voice audio.keitaro_v_aah2
        k "Ah..! I-"

        hide yoichi_swim
        hide yoichi talking1
        show yoichi2_swim at p5_1
        show yoichi2 annoyed3 at p5_1
        voice audio.yoichi_v_annoyed2
        yi "Pfff. I bet these two were just screwin’ around."

        show natsumi laugh2 at p5_5
        voice audio.natsumi_v_conjunction2
        n "Actually, Yoichi, Keitaro just asked me to teach him to do ‘breaststroke’ in private. He was getting shy practicing in front of you guys~!"

        show natsumi grin1 at p5_5
        n "Isn’t that right, Keitaro? *wink*"

        hide keitaro_swim
        hide keitaro panic2
        show keitaro2_swim at p5_4
        show keitaro2 compassion3 at p5_4
        show keitaro_sweat2
        voice audio.keitaro_v_agree2
        k "Y-Yeah…! That’s right!"

        show hunter talking2 at p5_3
        voice audio.hunter_v_conjunction4a1
        hu "Hiro and Yoichi actually practiced a little as soon as you guys ran off too."

        show natsumi talking4 at p5_5
        voice audio.natsumi_v_surprised1
        n "Oh! It’s nice to know Yoichi is interested in swimming too! "

        show natsumi talking1 at p5_5
        voice audio.natsumi_v_idea1
        n "If you want, Yoichi, I can give you some tips after lunchtime!"

        hide yoichi2_swim
        hide yoichi2 annoyed3
        show yoichi_swim at p5_1
        show yoichi annoyed2 at p5_1
        voice audio.yoichi_v_what2
        yi "What, you think floating is that hard? No thanks, Mr. Perfect! I can learn it on my own!"

        hide hiro_swim
        hide hiro confused1
        show hiro2_swim at p5_2
        show hiro2 annoyed3 at p5_2
        voice audio.hiro_v_hmph2
        hi "Says the guy who kept begging me to teach him."

        show yoichi angry1 at p5_1
        voice audio.yoichi_v_rage2
        yi "Shut up, Torch-head! You’re just a bad teacher! "

        hide hiro2_swim
        hide hiro2 annoyed3
        show hiro_swim at p5_2
        show hiro angry1 at p5_2
        voice audio.hiro_v_disagree3
        hi "No, I'm not! You're just a bad student!"

        show yoichi confused3 at p5_1
        voice audio.yoichi_v_confused1
        yi "How am I supposed to float when you’re all touchy-feeling my muscles like a pervert?!"

        show hiro angry4 at p5_2
        voice audio.hiro_v_angry3
        hi "I was just teaching you to relax your body! You kept sinking because you were as stiff as a rock! "

        hide hunter_swim
        hide hunter talking2
        show hunter2_swim at p5_3
        show hunter2 sigh2 at p5_3
        voice audio.hunter_v_sigh5a1
        hu "*sigh* They were pretty much like this the entire time. You can just imagine… "

        hide keitaro2_swim
        hide keitaro2 compassion3
        hide keitaro_sweat2
        show keitaro_swim at p5_4
        show keitaro laugh2 at p5_4
        voice audio.keitaro_v_laugh1
        k "Hahaha!"

        show natsumi compassion2 at p5_5
        voice audio.natsumi_v_unsure1b
        n "Well, I didn't expect anything less from these two."

        show hiro relief3 at p5_2
        voice audio.hiro_v_relief5
        hi "*burp* I just finished my lunch! Let’s go swim again!"

        show natsumi angry2 at p5_5
        voice audio.natsumi_v_hiro6
        n "Not just yet, Hiro! You have to rest your tummy for an hour first before swimming again!"
        n "You don’t want to get cramps now, do you?"

        show hunter2 thinking2 at p5_3
        voice audio.hunter_v_unsure2
        hu "And the sun can get very hot at these hours. You’ll get sunburnt if you go swimming at the peak of noon."
        hu "We can sit down under that tree over there and just enjoy the scenery."

        show yoichi tired3 at p5_1
        voice audio.yoichi_v_lame3
        yi "Count me out of that snoozefest!"

        show yoichi_swim at p7_1a
        show yoichi normal1 at p7_1a
        show hunter2_swim at p7_3a
        show hunter2 thinking2 at p7_3a
        show natsumi_swim at p7_5a
        show natsumi normal1 at p7_5a
        show keitaro_swim at p7_4a
        show keitaro normal1 at p7_4a
        show hiro_swim at p7_2a
        show hiro normal1 at p7_2a
        with move

        show seto_swim at p7_6a
        show seto normal2 at p7_6a
        show felix_swim at p7_7a
        show felix worry3 at p7_7a
        with dissolve

        voice audio.felix_v_disagree2c
        f "No, Seto… I don’t wanna go..!"

        show seto compassion2 at p7_6a
        voice audio.seto_v_confident2b
        s "Come on, Felix! It’ll be fun! I promise I won’t drown you!"

        show keitaro talking2 at p7_4a
        voice audio.keitaro_v_oh3
        k "Oh, Seto and Felix!"

        show felix surprised2 at p7_7a
        voice audio.felix_v_keitaro1
        f "Ah… Keitaro!"

        show felix sad1 at p7_7a
        voice audio.felix_v_annoyed2
        f "Seto’s forcing me to swim with him..!"

        show seto worry2 at p7_6a
        voice audio.seto_v_sad2a
        s "Aww… You should try and have fun once in a while, Felix."

        show felix pain2 at p7_7a
        voice audio.felix_v_seto9
        f "I already told you, Seto… I don’t know how to swim...!"

        show seto worry2 at p7_6a
        voice audio.seto_v_conjunction2b
        s "I told you we’re just going to go to the shallow waters! It will be safe, I promise!"

        show hiro excited1 at p7_2a
        voice audio.hiro_v_ignored3
        hi "Oh! You guys are swimming too? I wanna join!"

        show seto laugh1 at p7_6a
        voice audio.seto_v_agree4c
        s "Now that’s more like it!"

        hide natsumi_swim
        hide natsumi normal1
        show natsumi2_swim at p7_5a
        show natsumi2 talking4 at p7_5a
        voice audio.natsumi_v_guys1b1
        n "But guys, you have to rest your tummy befo-"

        show seto relief4 at p7_6a
        voice audio.seto_v_disagree1b
        s "There’s no such thing, Natsumi! Come on, let’s swim already!"

        show keitaro compassion1 at p7_4a
        voice audio.keitaro_v_laugh1
        k "It’s unusual to see you this excited with things other than games, Seto."

        show felix confused3 at p7_7a
        voice audio.felix_v_agree1c
        f "Yeah… The moment we unpacked our stuff at the campsite, he quickly stripped in front of me."
        f "I was surprised he was already wearing that small swimsuit underneath his clothes."

        show seto annoyed2 at p7_6a
        voice audio.seto_v_angry4c
        s "Hey! There’s nothing wrong with my swimsuit! "

        show seto laugh1 at p7_6a
        s "The less you wear, the easier you can move in the water!"

        hide hiro_swim
        hide hiro excited1
        show hiro2_swim at p7_2a
        show hiro2 confused1 at p7_2a
        voice audio.hiro_v_doubt2
        hi "Eh, really? Is that how it works?"

        show keitaro talking2 at p7_4a
        voice audio.keitaro_v_well1
        k "Well, Hiro, as long as what you wear fits you tight enough, you can swim a lot better without too much dragging you against the water."

        hide natsumi2_swim
        hide natsumi2 talking4
        show natsumi_swim at p7_5a
        show natsumi laugh1 at p7_5a
        voice audio.natsumi_v_laugh2
        n "Haha! That’s right, Keitaro!"

        show keitaro laugh2 at p7_4a
        voice audio.keitaro_v_laugh1
        k "I only learned that from you, Natsumi! Haha!"

        hide hiro2_swim
        hide hiro2 confused1
        show hiro_swim at p7_2a
        show hiro pout1 at p7_2a
        voice audio.hiro_v_hmph2
        hi "Hmph! You guys aren’t fair! If I only knew that was the trick to swimming faster, I would’ve worn as little clothes as possible!"

        show yoichi laugh3 at p7_1a
        voice audio.yoichi_v_hah2
        yi "Hah!! It’s best not to wear anything at all! If only there wasn’t that stupid and nonsense rule those scoutmasters made up!"

        show hunter2 compassion4 at p7_3a
        voice audio.hunter_v_confident1
        hu "I’m pretty sure that rule isn’t just here in Camp Buddy, Yoichi."

        show yoichi tired3 at p7_1a
        voice audio.yoichi_v_whatever2
        yi "Whatever, Twinkerbell!"

        show seto thinking4 at p7_6a
        voice audio.seto_v_rush3
        s "Soooo… are you guys gonna come with me to swim or not?"

        show hiro amazed2 at p7_2a
        voice audio.hiro_v_excited3
        hi "Count me in!"

        show yoichi grin1 at p7_1a
        voice audio.yoichi_v_hey1
        yi "Hey, I’m coming with you guys! I don’t wanna get stuck here with these bore-galore losers. "

        show seto confused2 at p7_6a
        voice audio.seto_v_natsumi3
        s "How about you, guys?"

        show natsumi thinking1 at p7_5a
        voice audio.natsumi_v_thinking3a
        n "Hmm… I guess I’ll tag along."

        hide yoichi_swim
        hide yoichi grin1
        show yoichi2_swim at p7_1a
        show yoichi2 confused1 at p7_1a
        voice audio.yoichi_v_confused1
        yi "Huh?! Weren't you just yapping about swimming too early after eating or something?"

        show natsumi talking3 at p7_5a
        voice audio.natsumi_v_unsure2
        n "Well, someone has to be there to look after you guys. "

        show yoichi2 annoyed3 at p7_1a
        voice audio.yoichi_v_annoyed2
        yi "Tch. We don’t need you keeping watch like some creep, Mr. Perfect!"

        show keitaro laugh2 at p7_4a
        voice audio.keitaro_v_laugh1
        k "Haha! I guess if Natsumi’s coming then I’ll go too!"

        show felix sad1 at p7_7a
        voice audio.felix_v_thinking1b
        f "Maybe I'll come along too if I can just sit by and watch you guys play…"

        hide hunter2_swim
        hide hunter2 compassion4
        show hunter_swim at p7_3a
        show hunter smile1 at p7_3a
        voice audio.hunter_v_compassion1b
        hu "Oh yeah, that’s what I just usually do too, Felix. If you want, I've got sunblock here if you need some!"

        show seto laugh1 at p7_6a
        voice audio.seto_v_agree4d
        s "Alright! It’s decided then!"

        show hiro cheer1 at p7_2a
        voice audio.hiro_v_happy1
        hi "Woohoo! To the ocean!"

        scene cg black with fade

        k "{i}We had so much fun swimming and playing together in the ocean!{/i}"
        k "{i}I’m so happy that I got to enjoy this summer vacation with all of my friends!{/i}"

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
        play music beachside_night loop
        play bgsound sfxloop_wavesnight loop

        show aiden_swim at left
        show aiden normal1 at left
        show yoshinori_swim at center
        show yoshinori normal1 at center
        show yuri_swim at right
        show yuri normal1 at right

        voice audio.yoshinori_v_greeting1
        yo "Attention, campers!"

        voice audio.yoshinori_v_request1
        yo "We, your scoutmasters, have finished setting up all the tents for everyone’s lodging tonight!"
        yo "Each tent can fit up to five people! It’s up to all of you which tent to join into, alright?"

        show yuri smile1 at right
        voice audio.yuri_v_giggle1
        yu "Hihi! I know you boys are extra stimulated from being half-naked all day! So try to keep it down if you’re gonna do a fiveso-"

        voice audio.yoshinori_v_conjunction3a
        yo "AND I would like all of you to bring your belongings to your respective tents!"

        show aiden grin1 at left
        voice audio.aiden_v_confident1
        a "I’ll be in charge of dinner as always! So make sure to be back here before dinnertime, okay?"

        show yoshinori talking1 at center
        voice audio.yoshinori_v_agree1a
        yo "That’s right! And don’t forget to change your clothes too! It’s going to be a little cold tonight!"

        voice audio.yoshinori_v_goodbye3d
        yo "That will be all for now! I’ll see you all by dinnertime!"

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
        show yoichi_swim at p10_7a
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
        voice audio.taiga_v_surprised1a
        t "Oh, I’m sorry guys. But we’ve already got dibs on this tent! "
        t "But don’t worry, the tent beside it is free and is about the same distance to the gathering area!"

        show taiga grin3 at p10_9a
        voice audio.taiga2_v_laugh2a
        t "And the best thing about it~ We’re gonna be neighbors! Isn’t that fun?"

        hide hiro_swim
        hide hiro normal1
        show hiro2_swim at p10_6a
        show hiro2 pout4 at p10_6a
        voice audio.hiro_v_suspicious1
        hi "Something smells fishy…"

        hide natsumi_swim
        hide natsumi normal1
        show natsumi2_swim at p10_3a
        show natsumi2 thinking2 at p10_3a
        voice audio.natsumi_v_thinking2a
        n "Maybe it's not such a good idea to listen to him, Keitaro…"

        show taiga confused1 at p10_9a
        voice audio.taiga_v_surprised2c
        t "Why not? Aren’t we all friends now?"

        show yoichi angry4 at p10_7a
        voice audio.yoichi_v_teasing1
        yi "You idiots better not be scheming or else I’ll give you each a taste of my fist!"

        show eduard angry4 at p10_10a
        voice audio.eduard_v_celebrate3
        e "Oh my god, so barbaric! How can you accuse us of such a lowly exploit!"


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
        voice audio.keitaro_v_agree4d
        k "Yeah..."

        show lee thinking1 at p10_8a
        voice audio.lee_v_thinking2a
        l "Hmm… We still need two more members in our tent, Taiga."

        show eduard confused1 at p10_10a
        voice audio.eduard_v_thinking1a
        e "How about that ‘Headphones guy’ and that ‘Rich-what‘s-his-name-again’?"

        show felix angry1 at p10_1a
        voice audio.felix_v_ignored2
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
        show natsumi2_swim at p7_3c
        show natsumi2 normal1 at p7_3c
        show hunter_swim at p7_4c
        show hunter normal1 at p7_4c
        show keitaro2_swim at p7_5c
        show keitaro2 awkward1 at p7_5c
        show hiro2_swim at p7_6c
        show hiro2 confused2 at p7_6c
        show yoichi_swim at p7_7c
        show yoichi angry4 at p7_7c
        with move

        voice audio.hiro_v_suspicious1
        hi "Hmm… What’s going on with Taiga..? It sounded like he was actually trying to be friendly lately…"

        hide natsumi2_swim
        hide natsumi2 normal1
        show natsumi_swim at p7_3c
        show natsumi smile1 at p7_3c
        voice audio.natsumi_v_excited1
        n "Isn’t this exciting? We all get to be friends with each other!"

        hide yoichi_swim
        hide yoichi angry4
        show yoichi2_swim at p7_7c
        show yoichi2 annoyed4 at p7_7c
        voice audio.yoichi_v_natsumi1
        yi "Dream on, Mr. Perfect. I’m not convinced by his sloppy acting."

        hide keitaro2_swim
        hide keitaro2 awkward1
        show keitaro_swim at p7_5c
        show keitaro talking1 at p7_5c
        voice audio.keitaro_v_rush2
        k "Come on, guys! Maybe we should believe Taiga even just a little. He seems serious about being friends with us…"

        show keitaro smile1 at p7_5c
        k "We should be happy that Taiga is trying his best at least!"

        show hunter talking2 at p7_4c
        voice audio.hunter_v_agree2a
        hu "I guess you have a point, Keitaro…"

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
        s "I bet none of us would be able to get any proper sleep if we’re all crammed together."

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
        show hunter_swim at p5_2
        show hunter normal1 at p5_2
        show keitaro2_swim at p5_3
        show keitaro2 normal1 at p5_3
        show hiro2_swim at p5_4
        show hiro2 awkward4 at p5_4
        show yoichi2_swim at p5_5
        show yoichi2 confused3 at p5_5
        with move

        hide keitaro2_swim
        hide keitaro2 normal1
        show keitaro_swim at p5_3
        show keitaro talking1 at p5_3
        voice audio.keitaro_v_rush1
        k "I guess we should start moving as well."

        show hiro2 relief4 at p5_4
        voice audio.hiro_v_relief7b1
        hi "Whew! I feel pretty beat-up from all that swimming!"

        show yoichi2 annoyed3 at p5_5
        voice audio.yoichi_v_annoyed2
        yi "Psh! That was nothing! You stick-guys needed that workout."

        show hunter laugh2 at p5_2
        voice audio.hunter_v_laugh2
        hu "I really had fun, though! Natsumi was really patient with teaching me how to swim too. "

        hide natsumi2_swim
        hide natsumi2 sigh3
        show natsumi_swim at p5_1
        show natsumi talking1 at p5_1
        voice audio.natsumi_v_response3
        n "It was my pleasure! You guys are all fast-learners!"

        hide hiro2_swim
        hide hiro2 awkward4
        show hiro_swim at p5_4
        show hiro laugh3 at p5_4
        voice audio.hiro_v_laugh3a
        hi "Pfff! Except Wolfboy here! His big fat butt kept making him sink to the bottom! "

        show yoichi2 angry1 at p5_5
        voice audio.yoichi_v_rage3
        yi "Shut up, Torch-head."

        show natsumi compassion5 at p5_1
        voice audio.natsumi_v_laugh1
        n "Haha, we sure had a long day today, huh? "

        show hiro confused1 at p5_4
        voice audio.hiro_v_natsumi2
        hi "I’m surprised though, Natsumi. I didn’t think you’d play with us all day like that."

        voice audio.yoichi_v_agree9a1
        yi "Hell yeah, I thought Mr. Perfect was just gonna go nuts with all the chores just like this morning. "

        show natsumi sad2 at p5_1
        voice audio.natsumi_v_apology2
        n "Aww, I’m really sorry about that, guys! "

        show keitaro talking1 at p5_3
        voice audio.keitaro_v_natsumi1
        k "You don’t need to feel bad about that, Natsumi! We’re just glad you spent time with all of us today! "

        hide natsumi_swim
        hide natsumi sad2
        show natsumi2_swim at p5_1
        show natsumi2 compassion2 at p5_1
        voice audio.natsumi_v_conjunction8b
        n "When the scoutmasters officially announced today as a vacation, I just knew I had to make the most out of it and relax!"

        show yoichi2 annoyed1 at p5_5
        voice audio.yoichi_v_doubt4b1
        yi "Pfff! ‘Relax’? After your little teaching sessions, you went swimming non-stop back and forth ‘til sunset! How is that relaxing?"

        show hunter talking2 at p5_2
        voice audio.hunter_v_conjunction4a1
        hu "Well, maybe that’s just Natsumi’s way of spending his vacation, Yoichi…"

        show hiro talking1 at p5_4
        voice audio.hiro_v_agree4c
        hi "Yeah, Wolfboy! At least he’s not doing chores!"

        show keitaro talking1 at p5_3
        voice audio.keitaro_v_conjunction2b
        k "Natsumi can do whatever he wants as long as he’s having fun and not overworking himself~! "

        show yoichi2 talking4 at p5_5
        voice audio.yoichi_v_agree6c
        yi "Fine! Fine! Guess I was just so used to Mr. Perfect here nagging me all the time. "

        show natsumi2 talking2 at p5_1
        voice audio.natsumi_v_unsure1
        n "Well, Yoichi’s not completely wrong… My back muscles are starting to ache a little! But that’s only really because I had so much fun swimming!"

        hide natsumi2_swim
        hide natsumi2 talking2
        show natsumi_swim at p5_1
        show natsumi talking1 at p5_1
        voice audio.natsumi_v_gratitude1
        n "Though, I’m really glad you guys understand."

        play sound windy
        show hunter pain2 at p5_2
        voice audio.hunter_v_cold2a
        hu "Brrr! It’s getting really cold!"

        show hiro talking1 at p5_4
        voice audio.hiro_v_agree4e
        hi "Ack! Yeah! The sun’s almost completely out!"

        hide yoichi2_swim
        hide yoichi2 talking4
        show yoichi_swim at p5_5
        show yoichi annoyed1 at p5_5
        voice audio.yoichi_v_lame2
        yi "H-Hah you guys are lame! I d-don’t even feel c-cold at all!"

        show hunter sad1 at p5_2
        voice audio.hunter_v_yoichi1
        hu "But your legs are shaking, Yoichi…"

        show hiro talking1 at p5_4
        voice audio.hiro_v_rush4
        hi "Come on, guys! I can’t stay out here anymore! Let’s go to our tent!"

        hide hiro_swim
        hide hiro talking1
        hide hunter_swim
        hide hunter thinking2
        hide yoichi_swim
        hide yoichi annoyed1
        with moveoutright

        show natsumi_swim at center
        show natsumi normal1 at center
        show keitaro_swim at right
        show keitaro normal1 at right
        with move

        show yoshinori_swim at left
        show yoshinori talking1 at left
        with dissolve

        voice audio.yoshinori_v_natsumi2
        yo "Ah! There you are, Natsumi!"

        hide natsumi_swim
        hide natsumi normal1
        show natsumi2_swim at center
        show natsumi2 talking4 at center
        voice audio.natsumi_v_surprised1
        n "O-Oh! Scoutmaster Yoshi!"

        voice audio.natsumi_v_yoshinori3
        n "Did you need anything from me, sir?"

        show yoshinori talking2 at left
        voice audio.yoshinori_v_conjunction8a
        yo "Ah, yes! I was wondering if you could assist me in setting up the dinner area while I gather some firewood for our campfire!"

        hide natsumi2_swim
        hide natsumi2 talking4
        show natsumi_swim at center
        show natsumi surprised3 at center
        voice audio.natsumi_v_surprised4a
        n "A-Ah!"

        show yoshinori talking6 at left
        voice audio.yoshinori_v_thinking1
        yo "You could set up some picnic mats! Or better yet, you can gather some logs for campers to sit on! "

        hide keitaro_swim
        hide keitaro normal1
        show keitaro2_swim at right
        show keitaro2 thinking1 at right
        voice audio.keitaro_v_thinking1
        k "Umm, sir! Is it okay if I do it instead of Natsumi this time? "

        show natsumi surprised1 at center
        voice audio.natsumi_v_keitaro1
        n "K-Keitaro...!"

        show yoshinori talking2 at left
        voice audio.yoshinori_v_surprised4a
        yo "Oh! I don’t mind that, Keitaro! Haha! I supposed I just got so used to Natsumi here always volunteering for any task I have to give! "
        yo "I’ll go ahead and gather some firewood now! I’ll leave the task to you, alright Keitaro?"

        hide keitaro2_swim
        hide keitaro2 thinking1
        show keitaro_swim at right
        show keitaro talking1 at right
        voice audio.keitaro_v_yessir1a
        k "Yes, sir! I’ll just change my clothes, and I’ll work on it right away!"

        hide yoshinori_swim
        hide yoshinori talking2
        with dissolve

        show natsumi_swim at left2
        show natsumi sad2 at left2
        show keitaro_swim at right2
        show keitaro normal2 at right2
        with move

        voice audio.natsumi_v_keitaro5
        n "Ah… Keitaro why did you do that?"

        $ shuffle_menu()
        $ working = False
        menu:
            n "Ah… Keitaro why did you do that?{fast}"
            "You obviously don't wanna do it.":
                $ working = True
                $ score_natsumi -= 2
                hide keitaro_swim
                hide keitaro normal2
                show keitaro2_swim at right2
                show keitaro2 talking2 at right2
                voice audio.keitaro_v_well1
                k "Well, you obviously don’t wanna do it. "

                hide natsumi_swim
                hide natsumi sad5
                show natsumi2_swim at left2
                show natsumi2 sad1 at left2
                voice audio.natsumi_v_denial1
                n "Ah… Well, I really don’t mind doing it, Keitaro…"

                hide keitaro2_swim
                hide keitaro2 talking2
                show keitaro_swim at right2
                show keitaro talking2 at right2
                voice audio.keitaro_v_but1
                k "But we both know how exhausted you are already."

                show natsumi2 confused2 at left2
                voice audio.natsumi_v_question1
                n "Aren’t you too? We can at least do it together, you know."

                show keitaro talking2 at right2
                voice audio.keitaro_v_oh3
                k "Oh, I’m still fine!"

                show keitaro worry1 at right2
                voice audio.keitaro_v_conjunction2c
                k "You’ve been teaching everyone how to swim all day. Not to mention all those extra laps you did right after!"
                k "I just don’t wanna see you collapse!"

                show natsumi2 sad3 at left2
                voice audio.natsumi_v_unsure1
                n "Well… I guess I am feeling exhausted…"
            "I can do it too, you know.":
                $ working = True
                $ score_natsumi -= 1
                hide keitaro_swim
                hide keitaro normal2
                show keitaro2_swim at right2
                show keitaro2 thinking1 at right2
                voice audio.keitaro_v_thinking5a
                k "I can do it too, you know."

                hide natsumi_swim
                hide natsumi sad5
                show natsumi2_swim at left2
                show natsumi2 talking2 at left2
                voice audio.natsumi_v_denial3a
                n "Ah… Well, what I mean is… I really didn’t mind doing it, Keitaro."

                hide keitaro2_swim
                hide keitaro2 thinking1
                show keitaro_swim at right2
                show keitaro talking2 at right2
                voice audio.keitaro_v_but1
                k "But we both know how exhausted you are already."

                show natsumi2 confused2 at left2
                voice audio.natsumi_v_question1
                n "Aren’t you too? We can at least do it together, you know."

                show keitaro talking2 at right2
                voice audio.keitaro_v_oh3
                k "Oh, I’m still fine!"

                show keitaro worry1 at right2
                voice audio.keitaro_v_conjunction2c
                k "You’ve been teaching everyone how to swim all day. Not to mention all those extra laps you did right after!"
                k "I just don’t wanna see you collapse!"

                show natsumi2 sad3 at left2
                voice audio.natsumi_v_unsure1
                n "Well… I guess I am feeling exhausted…"
            "You're already tired.":
                $ working = True
                $ score_natsumi += 1
                show keitaro worry1 at right2
                voice audio.keitaro_v_natsumi3
                k "You’re already tired, Natsumi…"
                k "You’ve been teaching everyone how to swim all day. Not to mention all those extra laps you did right after!"
                k "I just wanna make sure you’re not getting overworked again."
                k "There's no way I'm letting you tire yourself out anymore. Not while I can help it, at least."

                show natsumi compassion1 at left2
                voice audio.natsumi_v_aww1
                n "Aww… Keitaro…"

                show natsumi talking1 at left2
                voice audio.natsumi_v_gratitude2
                n "You really are looking out for me… Thank you!"
            "I want you to relax.":
                $ working = True
                $ score_natsumi += 2
                show keitaro talking2 at right2
                voice audio.keitaro_v_well1
                k "Well, I want you to relax for the rest of the night."
                k "You’ve been teaching everyone how to swim all day. Not to mention all those extra laps you did right after!"

                show keitaro thinking2 at right2
                voice audio.keitaro_v_thinking5a
                k "I’m sure you must be exhausted after that."

                show keitaro talking2 at right2
                voice audio.keitaro_v_conjunction2a
                k "There's no way I'm letting you tire yourself out anymore. Not while I can help it, at least."

                show natsumi compassion1 at left2
                voice audio.natsumi_v_aww1
                n "Aww… Keitaro…"

                show natsumi talking1 at left2
                voice audio.natsumi_v_gratitude2
                n "You really are looking out for me… Thank you!"


        hide natsumi_swim
        hide natsumi talking1
        show natsumi2_swim at left2
        show natsumi2 thinking2 at left2
        voice audio.natsumi_v_thinking3c
        n "I guess I’m still just getting used to people worrying about me and taking care of me the way you do, Keitaro. "
        n "Because that’s usually my job. And I just don’t want to let anyone down. "

        show keitaro talking2 at right2
        voice audio.keitaro_v_but1
        k "But you deserve a break, just like everyone else~! "
        k "I was trying to keep an eye on you the whole day to make sure you weren't overworking. "

        show keitaro smile2 at right2
        voice audio.keitaro_v_laugh4
        k "But I’m really happy to see you doing your best to ease up and just have fun with everyone else! "

        hide natsumi2_swim
        hide natsumi2 thinking1
        show natsumi_swim at left2
        show natsumi compassion1 at left2
        voice audio.natsumi_v_surprised4b
        n "Ah, I’m so glad you noticed, Keitaro…! "

        show natsumi compassion5 at left2
        voice audio.natsumi_v_laugh1
        n "I was trying really hard to stop myself from doing chores! That’s why I swam all day out there. I really felt like giving myself a treat. "

        show natsumi smile2 at left2
        voice audio.natsumi_v_gratitude2
        n "Thank you again, Keitaro. For teaching me so many new things about myself! "

        show keitaro laugh2 at right2
        voice audio.keitaro_v_response2
        k "Haha! It’s my pleasure, Natsumi! "

        show keitaro talking2 at right2
        voice audio.keitaro_v_oh3
        k "Why don’t you head back and get changed? I can just get dressed after I finish!"

        show natsumi talking1 at left2
        voice audio.natsumi_v_agree5a
        n "Alright!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

        scene bg_tent_sunset with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_night loop

        show natsumi_swim at left2
        show natsumi surprised1 at left2
        show hunter_naked at right2
        show hunter normal1 at right2
        voice audio.natsumi_v_surprised1
        n "Oh! Hunter! You’re still getting changed?"

        show hunter talking1 at right2
        voice audio.hunter_v_agree1a
        hu "A-Ah, yes, Natsumi… Hiro and Yoichi started to get changed, but ended up wrestling in here for a while…"

        show hunter thinking2 at right2
        voice audio.hunter_v_thinking1
        hu "Eventually, Hiro ran out of the tent and Yoichi chased after him... I don't think they even finished getting dressed..."

        show natsumi laugh1 at left2
        voice audio.natsumi_v_laugh2
        n "Haha! That’s so typical of them… Do you mind if I get changed with you, though?"

        show hunter talking2 at right2
        voice audio.hunter_v_disagree2
        hu "Oh, not at all!"

        show natsumi talking1 at left2
        voice audio.natsumi_v_agree3a
        n "Alright! It’ll feel nice to finally get out of my jammers, hehe~"

        hide natsumi_swim
        hide natsumi talking1
        show natsumi_naked at left2
        show natsumi relief4 at left2
        with dissolve

        voice audio.natsumi_v_relief2
        n "Fwahhh… That’s better… I feel like I can breathe again!"

        show hunter shy1 at right2
        voice audio.hunter_v_well1
        hu "W-Well, I guess it must be tight for you in those trunks considering your umm… size…"

        show natsumi grin1 at left2
        voice audio.natsumi_v_laugh4b
        n "Oh, it’s not so bad when it’s small like this! When it gets bigger like it did earlier, I really have no choice but to let it out!"

        show hunter confused2 at right2
        voice audio.hunter_v_confused3
        hu "L-Like earlier…?"

        show natsumi surprised2 at left2
        voice audio.natsumi_v_surprised4a
        n "A-Ack…! I wasn’t supposed to say anything! "

        hide natsumi_naked
        hide natsumi surprised2
        show natsumi2_naked at left2
        show natsumi2 sigh2 at left2
        voice audio.natsumi_v_sigh1
        n "*sigh* I guess I’m still not used to this…."

        show hunter confused1 at right2
        voice audio.hunter_v_doubt2
        hu "U-Umm… What are you talking about, Natsumi?"

        show natsumi2 panic2 at left2
        voice audio.natsumi_v_panic2
        n "O-Oh, it’s nothing! Nothing at all! Keitaro and I went away for a perfectly normal reason earlier!"

        hide natsumi2_naked
        hide natsumi2 surprised1
        show natsumi_naked at left2
        show natsumi surprised3 at left2
        show natsumi_sweat1 at left2
        voice audio.natsumi_v_denial3b
        n "W-We were just playing with each other- I mean, playing with the waves!"
        n "Y-You know…! I was teaching him how to swim! H-Hahaha…! "

        hide hunter_naked
        hide hunter confused1
        show hunter_naked_blush1 at right2
        show hunter thinking2 at right2
        voice audio.hunter_v_isee1
        hu "O-Oh. I think I see now."

        show hunter talking2 at right2
        voice audio.hunter_v_soo1a1
        hu "So, that’s why you two disappeared…"

        show natsumi confused2 at left2
        voice audio.natsumi_v_hunter8a
        n "W-What are you thinking, Hunter…?"

        hide hunter_naked_blush1
        hide hunter talking2
        show hunter2_naked_blush1 at right2
        show hunter2 shy4 at right2
        voice audio.hunter_v_conjunction4b1
        hu "W-Well, I just thought something strange might have been going on judging from the way you guys were talking…"

        show hunter2 shy2 at right2
        voice audio.hunter_v_doubt1
        hu "S-So, you two have been… umm… doing ‘it’…?"

        $ shuffle_menu()
        $ working = False
        menu:
            hu "S-So, you two have been… umm… doing ‘it’…?{fast}"
            "No! Not at all!" if score_natsumi >= 0:
                $ working = True
                $ score_natsumi -= 1
                show natsumi surprised2 at left2
                voice audio.natsumi_v_denial2
                n "No! Not at all, Hunter!"
                n "K-Keitaro and I were really just having some good, innocent fun in the water!"

                hide hunter2_naked_blush1
                hide hunter2 shy2
                show hunter_naked at right2
                show hunter sad1 at right2
                voice audio.hunter_v_agree2a
                hu "U-Umm… Okay… I’m sorry for implying something…"

                show natsumi compassion5 at left2
                voice audio.natsumi_v_laugh3
                n "I-It’s alright…! H-Hahaha…!"

                show natsumi compassion1 at left2
                voice audio.natsumi_v_rush3
                n "Let’s finished changing shall we…?!"

                hide hunter_naked
                hide hunter thinking2
                show hunter2_naked at right2
                show hunter2 thinking1 at right2
                voice audio.hunter_v_agree2d
                hu "O-Okay…"

                jump day15_natsumiaftercheat
            "What do you mean?" if score_natsumi >= 0:
                $ working = True
                hide natsumi_naked
                hide natsumi confused2
                hide natsumi_sweat1
                show natsumi2_naked at left2
                show natsumi2 confused1 at left2
                voice audio.natsumi_v_question1
                n "What do you mean, Hunter?"

                hide hunter2_naked_blush1
                hide hunter2 shy2
                show hunter_naked at right2
                show hunter thinking2 at right2
                voice audio.hunter_v_doubt1
                hu "Ah, I just thought you and Keitaro were doing something…"

                show natsumi2 confused2 at left2
                voice audio.natsumi_v_confused2a
                n "Like what, Hunter?"

                show hunter smile2 at right2
                voice audio.hunter_v_surprised2
                hu "N-Never mind. It’s nothing."

                hide natsumi2_naked
                hide natsumi2 confused2
                show natsumi_naked at left2
                show natsumi talking1 at left2
                voice audio.natsumi_v_agree5a
                n "Okay, I guess! Let’s get finished changing, shall we?"

                jump day15_natsumiaftercheat
            "It's not a bad thing, is it?":
                $ working = True
                $ score_natsumi += 1
                hide natsumi_naked
                hide natsumi confused2
                hide natsumi_sweat1
                show natsumi2_naked_blush1 at left2
                show natsumi2 confused1 at left2
                show natsumi_sweat2 at left2
                voice audio.natsumi_v_thinking3a
                n "It’s not a bad thing, is it?"

                hide hunter2_naked_blush1
                hide hunter2 shy2
                show hunter_naked at right2
                show hunter surprised1 at right2
                voice audio.hunter_v_surprised2
                hu "O-Oh, so it is true…!"

                show natsumi2 worry1 at left2
                n "Please don’t tell anyone else about it, Hunter…"

                show natsumi2 worry2 at left2
                n "I promised Keitaro I would keep it a secret."

                show hunter smile1 at right2
                voice audio.hunter_v_agree3b1
                hu "Of course, Natsumi! I swear no one else will know!"

                hide natsumi2_naked_blush1
                hide natsumi2 thinking1
                show natsumi_naked at left2
                show natsumi relief4 at left2
                voice audio.natsumi_v_relief2
                n "Whew… Thanks…"

                show hunter laugh2 at right2
                voice audio.hunter_v_laugh3
                hu "I’m just glad that you and Keitaro seem to be happy about it~!"

                show natsumi talking1 at left2
                voice audio.natsumi_v_conjunction1
                n "Yeah…! Anyway, I guess we should get finished changing!"

                show hunter smile1 at right2
                voice audio.hunter_v_agree2d
                hu "Okay!"

                jump day15_natsumiaftercheat
            "Yes... we have.":
                $ working = True
                $ score_natsumi += 2
                hide natsumi_naked
                hide natsumi confused2
                hide natsumi_sweat1
                show natsumi2_naked_blush2 at left2
                show natsumi2 shy2 at left2
                n "Yes… we have. "

                hide hunter2_naked_blush1
                hide hunter2 shy2
                show hunter_naked at right2
                show hunter surprised1 at right2
                voice audio.hunter_v_surprised2
                hu "O-Oh, so it is true…! No wonder you two have been a lot closer than usual~!"

                hide natsumi2_naked_blush2
                hide natsumi2 talking4
                show natsumi_naked_blush1 at left2
                show natsumi compassion5 at left2
                show natsumi_sweat1 at left2
                voice audio.natsumi_v_surprised4b
                n "A-Ah… I guess that’s part of the reason too… Haha."
                n "But please don’t tell anyone else about it, Hunter."

                hide natsumi_naked_blush1
                hide natsumi surprised2
                hide natsumi_sweat1
                show natsumi2_naked at left2
                show natsumi2 thinking1 at left2
                n "I promised Keitaro I would keep it a secret."

                show hunter smile1 at right2
                voice audio.hunter_v_agree3b1
                hu "Of course, Natsumi! I swear no one else will know!"

                hide natsumi2_naked
                hide natsumi2 thinking1
                show natsumi_naked at left2
                show natsumi relief4 at left2
                voice audio.natsumi_v_relief2
                n "Whew… Thanks…"

                show hunter laugh2 at right2
                voice audio.hunter_v_laugh3
                hu "I’m just glad that you and Keitaro seem to be happy about it~!"

                show natsumi talking1 at left2
                voice audio.natsumi_v_conjunction1
                n "Yeah…! Anyway, I guess we should get finished changing!"

                show hunter smile1 at right2
                voice audio.hunter_v_agree2d
                hu "Okay!"

                jump day15_natsumiaftercheat
            "We can do it too, if you want..." if score_natsumi < 0:
                $ working = True
                $ score_natsumi -= 20
                show natsumi thinking1 at left2
                voice audio.natsumi_v_thinking2a
                n "We can do it too, if you want, Hunter."

                show hunter2 talking1 at right2
                voice audio.hunter_v_surprised1
                hu "O-Oh, well… I guess I am a little curious about it, Natsumi."

                hide natsumi_sweat1
                show natsumi talking4 at left2
                voice audio.natsumi_v_happy2b
                n "That’s great! I’ve actually wanted to try it with someone else too!"

                show natsumi laugh2 at left2
                voice audio.natsumi_v_laugh1
                n "Especially with someone as adorable as you, Hunter~! I’m sure it’ll be a really good experience~!"

                show hunter2 worry1 at right2
                voice audio.hunter_v_i1
                hu "A-Ah… I-I guess I could say the same thing about you, Natsumi."

                show hunter2 thinking1 at right2
                voice audio.hunter_v_thinking1
                hu "I never thought you’d be interested in doing something like this with me in the first place…"

                show natsumi talking2 at left2
                voice audio.natsumi_v_conjunction2
                n "I actually have a position I wanna try, too! It’s one that’ll let us both feel good!"

                show hunter2 smile1 at right2
                voice audio.hunter_v_agree3d2
                hu "A-Alright, Natsumi. I’ll follow your lead then…"

                jump day15_natsumicheat
            "I can show you what we did." if score_natsumi < 0:
                $ working = True
                $ score_natsumi -= 20
                show natsumi thinking1 at left2
                voice audio.natsumi_v_thinking2a
                n "I… can show you what we did, Hunter."

                hide hunter2_naked_blush1
                hide hunter2 shy2
                show hunter_naked_blush1 at right2
                show hunter worry2 at right2
                voice audio.hunter_v_surprised1
                hu "A-Ahh… I guess I am a little curious about it, Natsumi."

                hide natsumi_sweat1
                show natsumi talking4 at left2
                voice audio.natsumi_v_happy2b
                n "That’s great! I’ve actually wanted to try it with someone else too!"

                show natsumi laugh2 at left2
                voice audio.natsumi_v_laugh1
                n "Especially with someone as adorable as you, Hunter~! I’m sure it’ll be a really good experience~!"

                hide hunter_naked_blush1
                hide hunter worry2
                show hunter2_naked_blush1 at right2
                show hunter2 worry1 at right2
                voice audio.hunter_v_i1
                hu "A-Ah… I-I guess I could say the same thing about you, Natsumi."

                show hunter2 thinking1 at right2
                voice audio.hunter_v_thinking1
                hu "I never thought you’d be interested in doing something like this with me in the first place…"

                show natsumi talking2 at left2
                voice audio.natsumi_v_conjunction2
                n "I actually have a position I wanna try, too! It’s one that’ll let us both feel good!"

                show hunter2 smile1 at right2
                voice audio.hunter_v_agree3d2
                hu "A-Alright, Natsumi. I’ll follow your lead then…"

                jump day15_natsumicheat

    label day15_natsumicheat:
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

        scene sx crack_natsumixhunter_n1 with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music opposites_attract loop
        voice audio.hunter_vsxn0_line1
        hu "L-Like this, Natsumi…?"

        voice audio.natsumi_vsxn0_line1
        n "Yeah! That’s perfect, Hunter~! I have an awesome view of your butt from here! "

        voice audio.natsumi_vsxn0_line2
        n "You’re really excited for this too, huh? I can see your cute dick already hard over here~!"

        voice audio.hunter_vsxn0_line2
        hu "I’m sorry I’m so new to this… I’m just really turned on seeing you hard too, Natsumi… I-I never imagined yours would be this big and long."

        voice audio.natsumi_vsxn0_line3
        n "You can put it in your mouth too, just like this~"

        show sx crack_natsumixhunter_n2 with Dissolve(0.25)
        voice audio.natsumi_vsxn0_line4
        n "Aah…"

        voice audio.hunter_vsxn0_line3
        hu "W-Wah…! T-That tickles…!"

        show sx crack_natsumixhunter_n3 with Dissolve(0.25)
        voice audio.natsumi_vsxn0_line5
        n "Haha… Feels good, huh?"

        voice audio.hunter_vsxn0_line4
        hu "Y-Yeah… I-I’ll do that too…"

        show sx crack_natsumixhunter_n4 with Dissolve(0.25)
        voice audio.hunter_vsxn0_line5
        hu "Mmhh…"

        voice audio.natsumi_vsxn0_line6
        n "Haaa… Yeah… That hits the spot…"

        show sx crack_natsumixhunter_n5 with Dissolve(0.25)
        voice audio.natsumi_vsxn0_line7
        n "I hope you don’t mind if I play with your hole a little~"

        voice audio.hunter_vsxn0_line6
        hu "Mmn…?"

        show sx crack_natsumixhunter_n6 with Dissolve(0.25)
        voice audio.hunter_vsxn0_line7
        hu "W-Wahh…!! W-Where are you putting your fingers, Natsumi…?!"

        voice audio.natsumi_vsxn0_line8
        n "This is what I did to Keitaro earlier today. You like it?"

        voice audio.hunter_vsxn0_line8
        hu "I-I don’t know…! I-It f-feels weird…"

        voice audio.natsumi_vsxn0_line9
        n "Just relax, it’ll feel nice soon~"

        show sx crack_natsumixhunter_n7 with Dissolve(0.25)
        voice audio.natsumi_vsxn0_line10
        n "Wow… It’s really soft and warm in here… It’s super tight at the same time too~ "

        voice audio.hunter_vsxn0_line9
        hu "Ahh… Haah… "

        voice audio.natsumi_vsxn0_line11
        n "I can feel your insides squeezing my fingers… You must be feeling good now, huh?"

        voice audio.hunter_vsxn0_line10
        hu "Y-Yeah… I want to make you feel good too…"

        show sx crack_natsumixhunter_n8 with Dissolve(0.25)
        voice audio.hunter_vsxn0_line11
        hu "Mmmnnhh…"

        voice audio.natsumi_vsxn0_line12
        n "H-Hahh… "

        show sx crack_natsumixhunter_n9 with Dissolve(0.25)
        voice audio.hunter_vsxn0_line12
        hu "Ahh… Haahh…"

        voice audio.natsumi_vsxn0_line13
        n "Y-You’re using your tongue now too, Hunter…? Let me do that to you over here too…"

        show sx crack_natsumixhunter_n10 with Dissolve(0.25)
        voice audio.natsumi_vsxn0_line14
        n "Haaahh…."

        voice audio.hunter_vsxn0_line13
        hu "Nngaahh…!"

        show sx crack_natsumixhunter_n11 with Dissolve(0.25)
        voice audio.hunter_vsxn0_line14
        hu "Ahhh…!!"

        voice audio.natsumi_vsxn0_line15
        n "Haahh…"

        show sx crack_natsumixhunter_n12 with Dissolve(0.25)
        voice audio.hunter_vsxn0_line15
        hu "A-Ahh…! I-I feel really weird, N-Natsumi…!! Aahh…!"

        voice audio.natsumi_vsxn0_line16
        n "Haaa…! Keep on going, Hunter…! W-We’re almost there…!"

        show sx crack_natsumixhunter_n13 with Dissolve(0.25)
        voice audio.natsumi_vsxn0_line17
        n "Mmhh…!! "

        voice audio.hunter_vsxn0_line16
        hu "Hmmhh!!"

        show sx crack_natsumixhunter_n14 with Dissolve(0.25)
        voice audio.natsumi_vsxn0_line18
        n "*cums* "

        voice audio.hunter_vsxn0_line17
        hu "*cums* "

        show sx crack_natsumixhunter_n15 with Dissolve(0.25)
        voice audio.hunter_vsxn0_line18
        hu "F-Fwah…!!"

        voice audio.natsumi_vsxn0_line19
        n "Ahh…!! Haaa…!"

        show sx crack_natsumixhunter_n16 with Dissolve(0.25)
        voice audio.hunter_vsxn0_line19
        hu "Hahhh… Natsumi…"

        voice audio.natsumi_vsxn0_line20
        n "Hahhh… You came a lot, Hunter…"

        show sx crack_natsumixhunter_n17 with Dissolve(0.25)
        voice audio.hunter_vsxn0_line20
        hu "You too, Natsumi… "

        voice audio.natsumi_vsxn0_line21
        n "Hehe… Your dick has gotten soft now too~ Looks like we won’t be going for more, huh?"

        voice audio.hunter_vsxn0_line21
        hu "M-Maybe we should get cleaned up… Our friends might come back soon…"

        voice audio.natsumi_vsxn0_line22
        n "Alright, Hunter~"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

        scene bg_tent_sunset with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_night loop

        show natsumi2_sleep at left2
        show natsumi2 relief4 at left2
        show hunter_sleep at right2
        show hunter normal1 at right2
        voice audio.natsumi_v_relief2
        n "Phew… That was a lot of fun, wasn’t it, Hunter?"

        show hunter talking1 at right2
        voice audio.hunter_v_agree4a2
        hu "Y-Yeah… I’ve never done anything like that before…"

        hide natsumi2_sleep
        hide natsumi2 relief4
        show natsumi_sleep at left2
        show natsumi talking4 at left2
        voice audio.natsumi_v_doubt4a
        n "Maybe we should do it more often~! Or we could do it with everyone else too! That must be more fun!"

        hide hunter_sleep
        hide hunter talking1
        show hunter2_sleep at right2
        show hunter2 thinking1 at right2
        voice audio.hunter_v_doubt2
        hu "U-Umm… I’m sorry, Natsumi… But I think that’s a bad idea…"

        show natsumi confused1 at left2
        voice audio.natsumi_v_question1
        n "E-Eh?"

        show hunter2 talking3 at right2
        voice audio.hunter_v_well1
        hu "W-We shouldn’t do things like this with just anyone… Not even really close friends…"
        hu "You should really only do this with people who are very, very special to you."

        hide natsumi_sleep
        hide natsumi confused1
        show natsumi2_sleep at left2
        show natsumi2 talking2 at left2
        voice audio.natsumi_v_isee4
        n "O-Oh… I see…"

        show hunter2 sad3 at right2
        voice audio.hunter_v_apology6a3
        hu "I’m sorry if I wasn’t thinking clearly before, though. I was so curious that I got too carried away…"

        hide hunter2_sleep
        hide hunter2 sad3
        show hunter_sleep at right2
        show hunter talking1 at right2
        voice audio.hunter_v_conjunction1c3
        hu "A-Anyway…! I think we should really catch up with the others now that we’re all clean and dressed up…! It’s almost dinnertime anyway!"

        hide natsumi2_sleep
        hide natsumi2 talking2
        show natsumi_sleep at left2
        show natsumi talking4 at left2
        voice audio.natsumi_v_agree5a
        n "R-Right, let’s head out now."

        jump day15_natsumiaftercheat

    label day15_natsumiaftercheat:
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        k "{i}As soon I was finished with chores with Scoutmaster Yoshi, everyone was called in for dinner.{/i}"
        k "{i}It was really nice sharing meals with my friends over the warm campfire under the open night sky.{/i}"
        k "{i}After we finished talking and eating our meals, we headed back to the tent and started getting ready for bed.{/i}"
        $ time_transition_sunset_to_night()
        $ renpy.pause (2.0, hard=True)

        scene bg_tent_night_camping with fade

        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_night loop
        play bgsound night loop

        show yoichi2_sleep at p5_1
        show yoichi2 normal1 at p5_1
        show hunter_sleep at p5_2
        show hunter normal1 at p5_2
        show hiro_sleep at p5_3
        show hiro relief3 at p5_3
        show natsumi_sleep at p5_4
        show natsumi normal1 at p5_4
        show keitaro_sleep at p5_5
        show keitaro normal1 at p5_5
        voice audio.hiro_v_relief4
        hi "Whew! I’m so full! Bro-Aiden did it again! "

        show keitaro talking2 at p5_5
        voice audio.keitaro_v_hiro3
        k "Don’t go to sleep yet, Hiro. I know you’re already planning to, hehe!"

        show yoichi2 angry3 at p5_1
        voice audio.yoichi_v_annoyed5b2
        yi "Ugh. You sounded like Mr. Perfect just now, Frogboy!"

        show hiro talking2 at p5_3
        voice audio.hiro_v_agree4c
        hi "Oh, yeah! You even ran out earlier to help out Scoutmaster Yoshi with chores!"

        show natsumi talking3 at p5_4
        voice audio.natsumi_v_unsure1
        n "Ah well, about that… Keitaro actually just took over the task for me. I was the one being asked for."

        show hunter surprised3 at p5_2
        voice audio.hunter_v_surprised1
        hu "That makes sense! We all know how tired you are today, Natsumi!"

        show yoichi2 annoyed3 at p5_1
        voice audio.yoichi_v_annoyed2
        yi "Pff. Even I would take over just so I wouldn’t have to look at you buzz around like a fly."

        show hiro confused1 at p5_3
        voice audio.hiro_v_doubt2
        hi "Seriously, Wolfboy? You? Doing chores? "
        hi "This whole place would burn down to the ground before anyone got you to clean yourself. "

        show hunter laugh2 at p5_2
        voice audio.hunter_v_laugh3
        hu "Hahaha!"

        show yoichi2 talking1 at p5_1
        voice audio.yoichi_v_hey1
        yi "Hey, I took a really long bath today in the biggest tub on earth, the ocean!"

        hide natsumi_sleep
        hide natsumi talking3
        show natsumi2_sleep at p5_4
        show natsumi2 confused2 at p5_4
        voice audio.natsumi_v_disagree3a
        n "I don’t think that counts, Yoichi…"

        show keitaro talking2 at p5_5
        voice audio.keitaro_v_well1
        k "Well, I think what everyone’s trying to say is that they would’ve helped you out too if they found out, Natsumi."

        hide natsumi2_sleep
        hide natsumi2 confused2
        show natsumi_sleep at p5_4
        show natsumi compassion1 at p5_4
        voice audio.natsumi_v_aww1
        n "Aww… You guys are so sweet…"

        show hiro talking1 at p5_3
        voice audio.hiro_v_conjunction2
        hi "Anyway! If we’re not gonna sleep yet, what do we do then?"

        hide hunter_sleep
        hide hunter laugh2
        show hunter2_sleep at p5_2
        show hunter2 thinking2 at p5_2
        voice audio.hunter_v_doubt2
        hu "Maybe we can tell each other stories again…?"

        hide natsumi_sleep
        hide natsumi compassion1
        show natsumi2_sleep at p5_4
        show natsumi2 relief1 at p5_4
        voice audio.natsumi_v_thinking3a
        n "Hmm… if we did that, Sir Goro might catch us again."

        show keitaro surprised1 at p5_5
        voice audio.keitaro_v_oh3
        k "Oh! I just had an idea, guys!"

        show keitaro thinking2 at p5_5

        k "How about we update my journal together?"

        hide natsumi2_sleep
        hide natsumi2 relief1
        show natsumi_sleep at p5_4
        show natsumi talking1 at p5_4
        voice audio.natsumi_v_compliment1a
        n "Oh, yeah! It’s been a while since you last did that, Keitaro! "

        show hiro laugh2 at p5_3
        voice audio.hiro_v_laugh2
        hi "I bet Keitaro’s got plenty of new pictures to attach too!"

        show yoichi2 annoyed1 at p5_1
        voice audio.yoichi_v_annoyed5a2
        yi "Ugh… Why did I think you guys would actually do anything not boring?"

        hide hunter2_sleep
        hide hunter2 thinking2
        show hunter_sleep at p5_2
        show hunter smile1 at p5_2
        voice audio.hunter_v_yoichi5
        hu "Come on, Yoichi! It’ll be fun!"

        show keitaro talking1 at p5_5
        voice audio.keitaro_v_agree2
        k "Yeah! We’ll put in all the stuff from the sportsfest too! It’s gonna be a lot of fun to put in such a huge update! "


        $ preferences.afm_enable = False
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play music greatest_memories_minigame
        $ renpy.pause (2.0, hard=True)

        $ label_afterjournal = "day15natsumi_afterjournal"
        $ journal_day = 16
        jump journal_start

        label day15natsumi_afterjournal:
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            scene bg_tent_night_camping with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound night loop

            show yoichi2_sleep at p5_1
            show yoichi2 normal1 at p5_1
            show hunter_sleep at p5_2
            show hunter smile1 at p5_2
            show keitaro_sleep at p5_3
            show keitaro relief4 at p5_3
            show natsumi_sleep at p5_4
            show natsumi normal1 at p5_4
            show hiro_sleep at p5_5
            show hiro normal1 at p5_5
            voice audio.keitaro_v_relief4
            k "Phew! Finally done!"

            show hiro amazed2 at p5_5
            voice audio.hiro_v_amazed2
            hi "Lookin' good so far, Keitaro!"

            show hunter laugh1 at p5_2
            voice audio.hunter_v_laugh2
            hu "I like all the new pictures you took too!"

            show yoichi2 tired1 at p5_1
            voice audio.yoichi_v_annoyed2
            yi "Psh. I can’t believe you put me there too."

            show natsumi amazed1 at p5_4
            voice audio.natsumi_v_agree3a
            n "Yeah! It’s amazing how everyone has their fair share of parts in Keitaro’s journal!"

            show keitaro grin2 at p5_3
            voice audio.keitaro_v_agree3
            k "That’s right! Every moment I share with you guys is precious to me! I don’t ever want to forget about it!"
            k "That’s why I always bring my camera wherever I go! And this journal Ms. Yuri gave me helps me record all the great memories I share with everyone!"

            show keitaro smile2 at p5_3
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
            voice audio.eduard_v_taiga8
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

            jump day16_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
