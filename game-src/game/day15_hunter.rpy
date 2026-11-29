label day15_hunter:
    show screen location
    show screen timeline
    show screen quick_menu
    scene cg black
    $ day = timeline_day15
    $ day_num = "Day 15"
    $ time = timeline_timeday
    $ location = location_cabin

    k "{i}A full week has passed since the sportsfest.{/i}"
    k "{i}It wasn't long before I fully recovered, all thanks to Hunter.{/i}"
    k "{i}The following days went by normally. We had a couple of activities that made us all busy.{/i}"
    k "{i}But something was definitely happening today.{/i}"
    k "{i}It was still dark outside when I suddenly heard a loud whistling sound.{/i}"

    scene bg_cabin_night_lightsoff with fade
    play bgsound night loop
    play sound whistle

    show keitaro2_sleep at center
    show keitaro2 tired3 at center
    voice audio.keitaro_v_annoyed3b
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

    voice audio.natsumi_v_yoichi1
    n "Getting left behind isn’t an option, Yoichi. "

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

    hide hiro2_sleep
    hide hiro2 serious3
    show hiro_sleep at p5_1
    show hiro angry1 at p5_1
    voice audio.hiro_v_insult2
    hi "Weren’t you listening, dumbass? Scoutmaster Yoshi mentioned swimwear! Obviously we’re gonna go swimming or something!"

    hide keitaro2_sleep
    hide keitaro2 confused2
    show keitaro_sleep at p5_2
    show keitaro excited1 at p5_2
    voice audio.keitaro_v_oh3
    k "Oh! Kinda like an outing?"

    hide yoichi_sleep
    hide yoichi confused3
    show yoichi2_sleep at p5_5
    show yoichi2 angry5 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Psh. Don’t get your hopes up. That stupid Sheriff Brokeback always makes us bring a lot of stuff we never need in his dumb activities."

    show hiro talking2 at p5_1
    voice audio.hiro_v_goodbye1
    hi "Whatever, Wolfboy. We’ll just leave you behind here. I’ll go pack my things now!"

    hide yoichi2_sleep
    hide yoichi2 angry5
    show yoichi_sleep at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_hey2
    yi "Not if I finish first!"

    hide yoichi_sleep
    hide yoichi angry1
    hide hiro_sleep
    hide hiro talking2
    with moveoutright

    hide natsumi2_sleep
    hide natsumi2 thinking2
    show natsumi_sleep at p5_4
    show natsumi sigh1 at p5_4
    voice audio.natsumi_v_sigh3
    n "Those two don’t really get tired of competing with each other, huh?"

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_agree6a
    n "Oh well! I guess I’ll pack my things up too."
    n "Do you guys need help with your stuff?"

    show keitaro surprised1 at p5_2
    voice audio.keitaro_v_oh3
    k "Oh! We can pack our things together, Natsumi! You can go ahead! "

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_agree5a
    n "Sure thing, Keitaro! See you guys at the assembly!"

    hide natsumi_sleep
    hide natsumi talking1
    with dissolve

    show keitaro_sleep at left2
    show keitaro talking2 at left2
    show hunter2_sleep at right2
    show hunter2 normal1 at right2
    with move

    voice audio.keitaro_v_agree5a
    k "Alright, Hunter! Let’s get started!"

    hide hunter2_sleep
    hide hunter2 normal1
    show hunter_sleep at right2
    show hunter talking2 at right2
    voice audio.hunter_v_keitaro2
    hu "You really didn’t have to do that, Keitaro… I can take care of myself…"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_well1
    k "Well, I was kinda worried when you told Natsumi that you didn’t know what to pack."

    show hunter surprised1 at right2
    voice audio.hunter_v_agree4d1
    hu "A-Ah… Right… I was just a little nervous that my checklist wouldn’t really apply for this trip."

    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking1
    k "Hiro mentioned that it could be somewhere where we could swim. How about we start from there?"

    show hunter_sleep at right
    show hunter talking2 at right
    with move

    voice audio.hunter_v_agree2a
    hu "Okay, Keitaro…! My clothes are over here…"

    show keitaro_sleep at center
    show keitaro confused1 at center
    with move

    hide keitaro_sleep
    hide keitaro confused1
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking4a
    k "Hmm… Let’s see…"

    show keitaro2 thinking3 at center
    k "..."

    show hunter confused3 at right
    voice audio.hunter_v_keitaro2
    hu "Is something the matter, Keitaro…?"

    show keitaro2 shy1 at center
    voice audio.keitaro_v_aah2
    k "Ah… I just noticed… Your clothes are really colorful… and tiny…"

    hide hunter_sleep
    hide hunter confused3
    show hunter_sleep_blush1 at right
    show hunter worry1 at right
    voice audio.hunter_v_keitaro4
    hu "Wah! Keitaro! That’s my underwear!!"

    hide keitaro2_sleep
    hide keitaro2 shy1
    show keitaro_sleep at center
    show keitaro laugh3 at center
    voice audio.keitaro_v_laugh2
    k "Oops! Haha! Sorry, Hunter!"

    show keitaro talking1 at center
    voice audio.keitaro_v_conjunction1b
    k "Anyway! You’ll need some of these… a pair of swimming trunks… sunblock and other stuff for your personal hygiene!"
    k "You can fold your clothes this way, or even roll them to save space when you pack them up!"

    show keitaro grin1 at center
    voice audio.keitaro_v_agree5d
    k "There! All packed up! Now, try the bag on and see if it’s light enough for a really long hike."

    hide hunter_sleep_blush1
    hide hunter worry1
    show hunter_sleep at right
    show hunter compassion3 at right
    voice audio.hunter_v_amazed1
    hu "A-Ah… You're right, Keitaro. This feels much easier to carry!"
    hu "I never realized how unnecessary so many things on my checklist were… "

    show hunter compassion2 at right
    voice audio.hunter_v_gratitude2
    hu "Thank you so much for helping me pack, Keitaro! I’m really sorry for bothering you…"

    show keitaro laugh1 at center
    voice audio.keitaro_v_response1
    k "It’s no problem at all, Hunter! This was nothing compared to how much you took care of me for the last few days! Haha!"

    show keitaro talking2 at center
    voice audio.keitaro_v_conjunction1a
    k "Anyway! I should get packed too. Then let’s get changed so we can join the others!"

    show hunter talking1 at right
    voice audio.hunter_v_agree2b
    hu "Okay!"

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

    show hunter_camp_cap at p6_1
    show hunter sigh1 at p6_1
    show hunter_sweat1 at p6_1
    show keitaro_camp_camera at p6_3
    show keitaro normal1 at p6_3
    show natsumi_camp at p6_4
    show natsumi normal1 at p6_4
    show hiro_camp at p6_5
    show hiro normal1 at p6_5
    show yoichi2_camp at p6_6
    show yoichi2 annoyed4 at p6_6
    voice audio.yoichi_v_annoyed5a2
    yi "Ughhh! Did y'all have to wake me up just to put me in a death march for the next couple hours?!"
    yi "We could've just gone for the beach a little later!"

    show natsumi talking4 at p6_4
    voice audio.natsumi_v_rush1
    n "Come on, Yoichi! I thought you liked physical activities like this?"

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at p6_6
    show yoichi annoyed1 at p6_6
    voice audio.yoichi_v_what3
    yi "What? You call this physical activity? This isn’t even close to my warmup session every morning!"
    yi "Forget what Sheriff Brokeback said – this is still just a boring walk in the park for me."

    show hiro angry3 at p6_5
    voice audio.hiro_v_shush1
    hi "Shush. Not everyone is a muscle-freak like you, Wolfboy."

    show natsumi laugh1 at p6_4
    voice audio.natsumi_v_laugh1
    n "Haha, well, maybe we can enjoy the scenery for now. Just look at Keitaro for example!"
    n "He seems to be enjoying the hike, at least."

    show keitaro talking1 at p6_3
    voice audio.keitaro_v_agree2
    k "Ah, yes, Natsumi! I really love being outdoors like this! There are so many things I can take pictures of with such nice lighting around!"

    play sound camerashot
    show natsumi talking4 at p6_4
    voice audio.natsumi_v_confident3a
    n "See, Yoichi? Everyone is having fun here except you. I suggest you take that scowl off your face."

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p6_6
    show yoichi2 angry5 at p6_6
    voice audio.yoichi_v_annoyed2
    yi "Psh, not everyone. Look at Twinkerbell over there."

    show hunter surprised2 at p6_1
    hu "...!"

    show hiro confused1 at p6_5
    voice audio.hiro_v_compassion1c
    hi "Hey, you okay, Hunter? You’re lagging behind all the way over there."

    show hunter worry2 at p6_1
    voice audio.hunter_v_apology6c3
    hu "O-Oh, I’m sorry! It's just… m-my legs are feeling a little weak..."
    hu "A-And… I think I might be running out of breath…"

    hide yoichi2_camp
    hide yoichi2 angry5
    show yoichi_camp at p6_6
    show yoichi angry1 at p6_6
    voice audio.yoichi_v_omg1
    yi "Oh my god, Twinkerbell! Can you get any wimpier? "

    show natsumi angry2 at p6_4
    voice audio.natsumi_v_yoichi1
    n "Yoichi, don't bully Hunter like that. You know he's not that used to hikes like this yet. It's only natural for him to get tired."

    show hunter_camp_cap at p5_1
    show hunter talking2 at p5_1
    show hunter_sweat1 at p5_1
    show keitaro_camp_camera at p5_2
    show keitaro talking1 at p5_2
    show natsumi_camp at p5_3
    show natsumi angry1 at p5_3
    show hiro_camp at p5_4
    show hiro confused1 at p5_4
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    with move

    voice audio.hunter_v_compassion1b
    hu "A-Ah, I’m fine…! Really...! I didn’t mean to sound whiny or anything!"
    hu "I’m sorry for slowing you guys down…."

    show keitaro compassion3 at p5_2
    voice audio.keitaro_v_compassion1
    k "It’s okay, Hunter. We can take a short break, if you like."

    hide hiro_camp
    hide hiro confused1
    show hiro2_camp at p5_4
    show hiro2 confused3 at p5_4
    voice audio.hiro_v_thinking1
    hi "I don’t think that’s a good idea, Keitaro. Everyone’s already ahead of us."

    show natsumi talking4 at p5_3
    voice audio.natsumi_v_but3
    n "But we really can’t let Hunter get left behind either. "

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_well1
    k "How about we move at Hunter’s pace while Natsumi leads the way?"

    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_conjunction2
    n "That actually works, Keitaro~!"

    show hunter surprised2 at p5_1
    voice audio.hunter_v_surprised3a
    hu "A-Ahh… Guys… You don’t have to do this… "

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, Hunter~ We’re almost there anyway!"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_question2
    k "Just hold on a little longer, okay Hunter?"

    show hunter talking3 at p5_1
    voice audio.hunter_v_agree2d
    hu "O… Okay."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}After passing through the forest, the team reached the open fields where the scoutmasters decided to give everyone a quick break.{/i}"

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
    play bgsound2 windy loop

    show yoshinori_camp2 at center
    show yoshinori talking1 at center
    voice audio.yoshinori_v_greeting2
    yo "Alright, everyone! We’re going to take a short break! We’re halfway to our destination!"
    yo "Please enjoy the snacks Sir Aiden has prepped for all of you!"

    show yoshinori smile1 at center
    voice audio.yoshinori_v_conjunction6a
    yo "Make sure to replenish your energy! We’ll be continuing our trek after several minutes!"

    hide yoshinori_camp2
    hide yoshinori smile1
    with dissolve

    show hunter2_camp_cap at left2
    show hunter2 tired1 at left2
    show hunter_sweat2 at left2
    show keitaro_camp_camera at right2
    show keitaro compassion1 at right2
    voice audio.hunter_v_pant1b
    hu "*huff* *huff* "

    show keitaro talking2 at right2
    voice audio.keitaro_v_hunter4
    k "A-Are you alright, Hunter…? "
    k "Please sit down! You don’t need to push yourself so hard!"

    show hunter2 talking2 at left2
    voice audio.hunter_v_compassion1b
    hu "I-I’m alright, Keitaro. I’m just need to catch my breath is all…"

    show keitaro confused1 at right2
    voice audio.keitaro_v_unsure3
    k "Maybe a bottle of water will help?"

    show hunter2 smile1 at left2
    voice audio.hunter_v_agree2a
    hu "That’d be nice… I’m feeling really thirsty."

    show hunter2_camp_cap at p4_3
    show hunter2 smile1 at p4_3
    show hunter_sweat2 at p4_3
    show keitaro_camp_camera at p4_4
    show keitaro thinking2 at p4_4
    with move

    show aiden_camp at p4_1
    show aiden talking1 at p4_1
    show natsumi_camp at p4_2
    show natsumi normal1 at p4_2
    with dissolve

    voice audio.aiden_v_atyourservice2
    a "Did somebody say ‘thirsty’~? We got ice-cold water here for everyone! "

    show keitaro talking2 at p4_4
    voice audio.keitaro_v_oh3
    k "Ah, just in time, Sir Aiden and Natsumi! Hunter really needs one right now!"

    show natsumi_camp at p4_3
    show natsumi normal1 at p4_3
    with move

    show natsumi_camp at p4_2
    show natsumi talking1 at p4_2
    with move

    voice audio.natsumi_v_here
    n "Here you go, Hunter~! Drink up!"

    show hunter2 relief1 at p4_3
    hide hunter_sweat2
    hu "*gulp* *gulp*"

    show keitaro confused1 at p4_4
    voice audio.keitaro_v_thinking5b
    k "Where did you guys get all these water bottles from?"

    show aiden talking4 at p4_1
    voice audio.aiden_v_surprised2b
    a "Oh, I had them prepared since yesterday! I told you you guys have nothing to worry about on this trip!"

    show natsumi laugh1 at p4_2
    voice audio.natsumi_v_laugh1
    n "Apparently, that huge crate he was dragging earlier from our hike was filled with food and supplies!"

    show aiden talking1 at p4_1
    voice audio.aiden_v_agree1a
    a "Yup! So, you guys better fill up ‘cuz there’s still quite a long way to go!"

    show keitaro compassion1 at p4_4
    voice audio.keitaro_v_agree4a
    k "Yeah. And it looks like everyone is really tired right now…"

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at p4_1
    show aiden2 sigh3 at p4_1
    voice audio.aiden_v_sigh1
    a "*sigh* If a hike like that already wore out more than half of the campers, that just means you boys need more exercise!"
    a "If anyone passes out on this trip, Gramps and Yoshi will totally scold me."

    show natsumi confident1 at p4_2
    voice audio.natsumi_v_reportingforduty2
    n "That’s why I’m helping Sir Aiden distribute water to everyone to make sure no one gets dehydrated…"

    show keitaro talking2 at p4_4
    voice audio.keitaro_v_oh3
    k "Oh! I wanna help too, Sir Aiden!"

    hide aiden2_camp
    hide aiden2 sigh3
    show aiden_camp at p4_1
    show aiden grin1 at p4_1
    voice audio.aiden_v_agree2a
    a "Sure thing, buddy! We could use some extra hands!"

    hide hunter2_camp_cap
    hide hunter2 relief1
    show hunter_camp_cap at p4_3
    show hunter confused2 at p4_3
    voice audio.hunter_v_doubt1
    hu "U-Umm… Can I join in too?"

    show aiden confused1 at p4_1
    voice audio.aiden_v_confused1a
    a "Oh, are you sure, little guy? You still look kinda tired from the hike!"

    show hunter smile1 at p4_3
    voice audio.hunter_v_yessir1g
    hu "Y-Yes, sir…! I can do it!"

    show aiden laugh2 at p4_1
    voice audio.aiden_v_laugh2
    a "Hahaha, the other scouts should be like you guys! So helpful!"

    show aiden talking1 at p4_1
    a "Alright, boys! Grab a few bottles from our stockpile and let’s get moving!"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_agree2a
    n "Roger that, Sir Aiden!"

    show aiden_camp at center
    show aiden talking2 at center
    show natsumi_camp at center
    show natsumi talking1 at center
    show hunter_camp_cap at center
    show hunter smile1 at center
    show keitaro_camp_camera at center
    show keitaro talking2 at center
    with move

    show aiden_camp at p4_1
    show aiden talking2 at p4_1
    show natsumi_camp at p4_2
    show natsumi talking1 at p4_2
    show hunter_camp_cap at p4_3
    show hunter pain2 at p4_3
    show keitaro_camp_camera at p4_4
    show keitaro talking2 at p4_4
    with move

    voice audio.hunter_v_surprised3c2
    hu "N-Nnghh…!"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at p4_4
    show keitaro2 worry1 at p4_4
    voice audio.keitaro_v_thinking2
    k "Umm, Hunter? I think you’re carrying too much."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_hunter3a
    n "Yeah, Hunter! Just a few bottles at a time is fine! "

    show aiden talking3 at p4_1
    voice audio.aiden_v_agree5d
    a "That’s right! We can always go back here to restock!"

    show hunter worry2 at p4_3
    voice audio.hunter_v_denial2
    hu "B-B-But I really can do this…!"

    show natsumi2 worry3 at p4_2
    voice audio.natsumi_v_disagree3a
    n "Your legs are shaking, Hunter. You shouldn’t force it."

    show keitaro2 worry2 at p4_4
    voice audio.keitaro_v_hunter5
    k "Here, Hunter. Let me help you with that."

    show keitaro2_camp_camera at right1
    show keitaro2 worry2 at right1
    with move

    play sound barrelcrash
    show hunter angry1 at p4_3
    show keitaro2_camp_camera at p4_4
    show keitaro2 awkward2 at p4_4
    voice audio.hunter_v_disagree3
    hu "N-No!" with vpunch

    hide aiden_camp
    hide aiden talking3
    show aiden2_camp at p4_1
    show aiden2 worry2 at p4_1
    voice audio.aiden_v_worry3b
    a "Uh-oh. There goes our water supply."

    show hunter worry1 at p4_3
    voice audio.hunter_v_apology2
    hu "Ah! I’m so sorry, Sir Aiden…! I didn’t mean to-"

    show aiden2 laugh2 at p4_1
    voice audio.aiden_v_laugh1
    a "Haha! It’s alright, little buddy! There was no way you could’ve carried all of them at once, you know~!"

    hide natsumi2_camp
    hide natsumi2 worry3
    show natsumi_camp at p4_2
    show natsumi laugh1 at p4_2
    voice audio.natsumi_v_laugh2
    n "Good thing it didn’t get your shoes wet! Haha!"

    show aiden2 talking1 at p4_1
    voice audio.aiden_v_hunter1
    a "How about we take it from here, Hunter? That hike must’ve really worn you out."

    show hunter sad4 at p4_3
    hu "..."

    hide keitaro2_camp_camera
    hide keitaro2 awkward2
    show keitaro_camp_camera at p4_4
    show keitaro talking2 at p4_4
    voice audio.keitaro_v_aiden4
    k "I think I’ll just stay here with Hunter, Sir Aiden! I’m feeling more tired than I thought."

    hide aiden2_camp
    hide aiden2 talking1
    show aiden_camp at p4_1
    show aiden laugh2 at p4_1
    voice audio.aiden_v_laugh2
    a "Haha! That’s what I thought."

    show aiden talking1 at p4_1
    voice audio.aiden_v_agree3e
    a "Alright, guys! We’ll go ahead!"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_goodbye1
    n "I’ll see you two later!"

    hide aiden_camp
    hide aiden talking1
    hide natsumi_camp
    hide natsumi talking1
    with dissolve

    show hunter_camp_cap at left2
    show hunter sad1 at left2
    show keitaro_camp_camera at right2
    show keitaro sad1 at right2
    with move

    hide hunter_camp_cap
    hide hunter sad1
    show hunter2_camp_cap at left2
    show hunter2 sad1 at left2
    hu "..."

    show keitaro sad2 at right2
    voice audio.keitaro_v_hunter5
    k "Y-You’re not upset, are you, Hunter?"

    show hunter2 sad6 at left2
    voice audio.hunter_v_conjunction4b1
    hu "Well…"

    show keitaro worry2 at right2
    voice audio.keitaro_v_rush3c
    k "Come on, Hunter. After everything, you should know that you can be open with me."

    show hunter2 sad5 at left2
    voice audio.hunter_v_sad3
    hu "I… I just feel like… I mess up most of the things I do."

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I… I just feel like… I mess up most of the things I do.{fast}"
        "You should know your limits.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_camp_camera
            hide keitaro worry2
            show keitaro2_camp_camera at right2
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_well2
            k "You should know your limits, Hunter."
            k "You shouldn’t put yourself in that kind of situation. "

            show hunter2 sad5 at left2
            hu "..."

            hide keitaro2_camp_camera
            hide keitaro2 sad2
            show keitaro_camp_camera at right2
            show keitaro compassion1 at right2
            show hunter2 sad6 at left2
            voice audio.hunter_v_agree33e
            hu "Y-You’re right…"
        "It's just an accident.":
            $ working = True
            show keitaro worry1 at right2
            voice audio.keitaro_v_question3
            k "W-What? You dropping those water bottles was just a small accident!"

            show hunter2 sad5 at left2
            hu "..."

            show hunter2 sad6 at left2
            voice audio.hunter_v_agree33e
            hu "Y-You’re right…"
        "You know that's not true.":
            $ working = True
            $ score_hunter += 1
            hide keitaro_camp_camera
            hide keitaro worry2
            show keitaro2_camp_camera at right2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_hunter5
            k "You know that’s not true, Hunter."
            k "You’ve been doing a lot of great things lately. "

            hide keitaro2_camp_camera
            hide keitaro2 worry1
            show keitaro_camp_camera at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_well1
            k "You took good care of me when I was sick for example!"

            show hunter2 sad1 at left2
            hu "..."

            show hunter2 talking3 at left2
            voice audio.hunter_v_agree3d4
            hu "Y-You’re right… I’m probably just overthinking stuff again."
        "You were just trying to help.":
            $ working = True
            $ score_hunter += 2
            hide keitaro_camp_camera
            hide keitaro worry2
            show keitaro2_camp_camera at right2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_hunter5
            k "We know you were just trying to help, Hunter."
            k "And you’ve been doing a lot of great things lately. "

            hide keitaro2_camp_camera
            hide keitaro2 worry1
            show keitaro_camp_camera at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_well1
            k "You took good care of me when I was sick for example!"

            show hunter2 sad1 at left2
            hu "..."

            show hunter2 talking3 at left2
            voice audio.hunter_v_agree3d4
            hu "Y-You’re right… I’m probably just overthinking stuff again."

    show keitaro_camp_camera at center
    show keitaro smile2 at center
    with move
    k "*pats Hunter’s head*"

    hide hunter2_camp_cap
    hide hunter2 sad6
    hide hunter2 talking3
    show hunter_camp_cap at left2
    show hunter compassion3 at left2
    voice audio.hunter_v_gratitude2
    hu "T-Thanks for always looking out for me, Keitaro…"

    show keitaro talking1 at center
    voice audio.keitaro_v_response2
    k "No problem, Hunter~!"
    k "Now, why don’t we sit down again and enjoy the fresh air while we wait for the assembly?"

    show hunter smile1 at left2
    voice audio.hunter_v_agree3d4
    hu "Alright…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}We continued our hike towards the beach as soon as the break was over. {/i}"
    k "{i}And after another hour of walking, our group finally arrived at the destination.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound trekking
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
    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh4
    k "Hehe, it’s been awhile since I’ve worn this old thing. I also get to use my cute little froggles!"

    hide keitaro_swim
    hide keitaro laugh1
    show keitaro2_swim at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmmm… I wonder what’s taking everyone so long…"

    show keitaro2_swim at left2
    show keitaro2 thinking1 at left2
    with move

    show hunter2_swim at right2
    show hunter2 compassion2 at right2
    with dissolve

    voice audio.hunter_v_keitaro1b
    hu "…Hey there, Keitaro."

    hide keitaro2_swim
    hide keitaro2 thinking1
    show keitaro_swim at left2
    show keitaro amazed1 at left2
    voice audio.keitaro_v_amazed1
    k "Oh my gosh, Hunter! You look so adorable!"

    show hunter2 surprised1 at right2
    voice audio.hunter_v_really1
    hu "R-Really…? "

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh2
    k "Haha, yup! You look like a little prince who’s going swimming for the first time!"

    show hunter2 thinking1 at right2
    voice audio.hunter_v_thinking1
    hu "I-Is that a good thing…?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Of course, it is! Haha! And that cute hoodie suits you so well too~!"

    voice audio.hiro_v_disagree1
    hi "No, it’s ME!"

    show keitaro awkward1 at left2
    show hunter2 normal2 at right2
    voice audio.yoichi_v_what3
    yi "What the hell are you talking about?! It’s ME, you dumbass!"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_surprised7
    k "E-Eh…? That sounds like…"

    show keitaro_swim at p4_2
    show keitaro surprised1 at p4_2
    show hunter2_swim at p4_3
    show hunter2 thinking1 at p4_3
    with move

    show hiro_swim at p4_1
    show hiro annoyed1 at p4_1
    show yoichi_swim at p4_4
    show yoichi annoyed1 at p4_4
    with dissolve

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_greeting2
    k "Hey, there you two! Competing over something again?"

    voice audio.yoichi_v_hey2
    yi "Would you please tell this idiot friend of yours I’m the one with the sexier bod?"

    show hiro angry1 at p4_1
    voice audio.hiro_v_disagree1
    hi "No way! ‘Cuz like I said, being muscular doesn’t mean you’re better! "

    show yoichi playful3 at p4_4
    voice audio.yoichi_v_hah2
    yi "You’re just saying that because you don’t have any muscles at all!"

    show hiro angry3 at p4_1
    voice audio.hiro_v_insult2
    hi "Mine’s just not as fat or bulky as yours, you dummy!"
    hi "At least, I don’t have to worry about crushing people when I hug them!"

    hide yoichi_swim
    hide yoichi playful3
    show yoichi2_swim at p4_4
    show yoichi2 angry3 at p4_4
    voice audio.yoichi_v_whatever2
    yi "Whatever, Torch-head. You’re just jealous ‘cuz you have nothing to show off."

    hide yoichi2_swim
    hide yoichi2 angry3
    show yoichi_swim at p4_4
    show yoichi playful1 at p4_4
    voice audio.yoichi_v_rush4f1
    yi "I mean, come on! We’re at the beach! Y’all should be wearing shorts like mine!"

    hide keitaro_swim
    hide keitaro talking2
    show keitaro2_swim at p4_2
    show keitaro2 confused2 at p4_2
    voice audio.keitaro_v_well2
    k "Well, I guess you do look good in those trunks, Yoichi. It really highlights the rest of your body more."

    show hiro angry1 at p4_1
    voice audio.hiro_v_keitaro12
    hi "Eew, Keitaro! Seriously?! He’s barely wearing anything! That oversized ding-dong is so distracting!"

    show yoichi playful3 at p4_4
    voice audio.yoichi_v_hah1
    yi "Hah! You lost! You just admitted that I got a bigger one than you do!"

    show hiro panic2 at p4_1
    voice audio.hiro_v_panic1
    hi "W-What?! I didn’t say anything like that!"

    hide keitaro2_swim
    hide keitaro2 confused2
    show keitaro_swim at p4_2
    show keitaro talking2 at p4_2
    voice audio.keitaro_v_but1
    k "But Hiro looks really good too! His lean body is actually the perfect size for cuddling! "

    show hiro confident2 at p4_1
    voice audio.hiro_v_boastful3a
    hi "See, Wolfboy? I win!"

    show keitaro laugh2 at p4_2
    voice audio.keitaro_v_laugh2
    k "Haha… you guys both win in my opinion~!"

    show hunter2 shy4 at p4_3
    hu "..."

    show hiro_swim at p5_1
    show hiro confident2 at p5_1
    show keitaro_swim at p5_3
    show keitaro laugh2 at p5_3
    show hunter2_swim at p5_4
    show hunter2 shy4 at p5_4
    show yoichi_swim at p5_5
    show yoichi playful3 at p5_5
    with move

    show natsumi_swim at p5_2
    show natsumi normal1 at p5_2
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Hey, there! You guys ready to swim?"

    show keitaro amazed1 at p5_3
    voice audio.keitaro_v_natsumi1
    k "Wow, Natsumi! You look like a pro swimmer in those jammers! Even your goggles look super cool!"

    hide natsumi_swim
    hide natsumi normal1
    show natsumi2_swim at p5_2
    show natsumi2 thinking1 at p5_2
    voice audio.natsumi_v_surprised2
    n "Oh this? It’s because I’m a member of the swim team back in my school!"

    hide natsumi2_swim
    hide natsumi2 thinking1
    show natsumi_swim at p5_2
    show natsumi grin1 at p5_2
    n "My big brother and I always join local competitions!"

    show hiro amazed1 at p5_1
    voice audio.hiro_v_amazed2
    hi "I didn’t think you were ‘that’ legit, Natsumi!"

    hide yoichi_swim
    hide yoichi playful3
    show yoichi2_swim at p5_5
    show yoichi2 talking3 at p5_5
    voice audio.yoichi_v_conjunction1a1
    yi "Well, you guys saw him perform in the sportsfest. I think he’s half-fish."

    hide natsumi_swim
    hide natsumi grin1
    show natsumi2_swim at p5_2
    show natsumi2 thinking1 at p5_2
    voice audio.natsumi_v_thinking3d
    n "Hmm? But you guys can swim too, right?"

    show hunter2 thinking1 at p5_4
    voice audio.hunter_v_doubt2
    hu "Umm—"

    show hiro talking2 at p5_1
    voice audio.hiro_v_agree4c
    hi "Of course, I can!"

    hide yoichi2_swim
    hide yoichi2 talking3
    show yoichi_swim at p5_5
    show yoichi confident3 at p5_5
    voice audio.yoichi_v_hah1
    yi "I bet I can swim faster than you, Torch-head!"

    show hiro angry1 at p5_1
    voice audio.hiro_v_question4
    hi "That a challenge?"

    show keitaro sigh1 at p5_3
    voice audio.keitaro_v_sigh4
    k "There you two go again… "

    hide natsumi2_swim
    hide natsumi2 thinking1
    show natsumi_swim at p5_2
    show natsumi sigh1 at p5_2
    voice audio.natsumi_v_sigh4
    n "I wonder if these two will ever stop fighting over everything."

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh1
    k "Hahaha! I don’t think so, Natsumi."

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

    hide aiden_swim
    hide aiden tired2
    hide yuri_swim
    hide yuri smile1
    hide yoshinori_swim
    hide yoshinori talking1
    hide goro2_swim
    hide goro2 angry9
    with dissolve

    show hiro2_swim at p5_1
    show hiro2 normal1 at p5_1
    show keitaro_swim at p5_2
    show keitaro normal1 at p5_2
    show hunter2_swim at p5_3
    show hunter2 normal1 at p5_3
    show yoichi_swim at p5_4
    show yoichi normal1 at p5_4
    show natsumi_swim at p5_5
    show natsumi normal1 at p5_5
    with move

    hide hiro2_swim
    hide hiro2 normal1
    show hiro_swim at p5_1
    show hiro normal1 at p5_1
    hide yoichi_swim
    hide yoichi normal1
    show yoichi2_swim at p5_4
    show yoichi2 annoyed4 at p5_4
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh. Finally! It’s about time those oldies finally shut up!"

    show hiro_swim at left1
    show hiro talking2 at left1
    with move

    voice audio.hiro_v_rush3
    hi "Come on, Keitaro! Let’s go swim already! "

    show keitaro panic2 at p5_2
    voice audio.keitaro_v_aah2
    k "A-Ah, Hiro…! Wait!"

    hide hiro_swim
    hide hiro talking2
    hide keitaro_swim
    hide keitaro panic2
    with moveoutleft

    hide yoichi2_swim
    hide yoichi2 annoyed4
    show yoichi_swim at p5_4
    show yoichi playful1 at p5_4
    voice audio.yoichi_v_hey2
    yi "OI! There’s no way you two are playing without me!"

    hide yoichi_swim
    hide yoichi playful1
    with moveoutleft

    show hunter2_swim at left2
    show hunter2 sad4 at left2
    show natsumi_swim at right2
    show natsumi laugh2 at right2
    with move

    voice audio.natsumi_v_laugh2
    n "And there they go again. They always have so much energy, don't they, Hunter?"

    hu "..."

    show natsumi talking2 at right2
    voice audio.natsumi_v_hunter2a
    n "Hunter??"

    hide hunter2_swim
    hide hunter2 sad4
    show hunter_swim at left2
    show hunter surprised2 at left2
    voice audio.hunter_v_surprised2
    hu "O-Oh…! Natsumi! Y-Yes…"

    show natsumi confused2 at right2
    voice audio.natsumi_v_compassion4
    n "You’ve gotten really quiet ever since we arrived here, Hunter… Is something wrong…?"

    hide hunter_swim
    hide hunter surprised2
    show hunter2_swim at left2
    show hunter2 sad1 at left2
    voice audio.hunter_v_doubt1
    hu "I-It’s nothing…"

    show natsumi talking2 at right2
    voice audio.natsumi_v_unsure1
    n "You know, you’re not the best at hiding your emotions, Hunter."

    show natsumi thinking1 at right2
    voice audio.natsumi_v_thinking3a
    n "When we were all talking earlier, I didn't hear a word from you..."

    hide hunter2_swim
    hide hunter2 sad1
    show hunter_swim at left2
    show hunter sad1 at left2
    hu "..."

    voice audio.hunter_v_natsumi2
    hu "Natsumi… I wanted to ask…"

    show hunter confused1 at left2
    voice audio.hunter_v_thinking4
    hu "D-Do you think I’m good enough?"

    show natsumi confused2 at right2
    voice audio.natsumi_v_confused2a
    n "Ehh? Good enough for what, Hunter?"

    hide hunter_swim
    hide hunter confused1
    show hunter2_swim at left2
    show hunter2 sad6 at left2
    voice audio.hunter_v_conjunction4e
    hu "W-Well… It’s just been a really rough morning for me… I felt so anxious that I can’t keep up with any of you guys…"
    hu "I slowed everyone down back in our hike, and I spilled so much of the water everyone needed back at the fields."

    hide hunter2_swim
    hide hunter2 sad6
    show hunter_swim at left2
    show hunter sigh2 at left2
    voice audio.hunter_v_sigh3
    hu "I just wish I could do more for everyone like you guys can."

    show natsumi sad1 at right2
    voice audio.natsumi_v_aww1
    n "Aww. Don’t say that, Hunter!"
    n "Everyone's got things they're good and bad at. "

    show natsumi shy2 at right2
    voice audio.natsumi_v_iguaranteeit1
    n "Trust me; I know exactly what you’re saying. With everyone expecting a lot from me, I tend to compare myself to other people too. "
    n "But you can’t let it keep you down in the dumps. Instead, let it push you to become a better person one step at a time."

    hide hunter_swim
    hide hunter sigh2
    show hunter2_swim at left2
    show hunter2 sigh2 at left2
    voice audio.hunter_v_sigh3
    hu "*sigh*"

    show hunter2 worry2 at left2
    voice audio.hunter_v_apology6f
    hu "You’re right, Natsumi… I’m sorry for feeling so down."

    show natsumi compassion1 at right2
    voice audio.natsumi_v_compassion6a
    n "It’s alright. I’m happy you told me. Bottling it up would have only made you feel worse."

    show hunter2 compassion3 at left2
    voice audio.hunter_v_gratitude2
    hu "T-Thanks again for hearing me out, Natsumi."

    voice audio.natsumi_v_aww1
    n "Aww~ No problem, Hunter!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_rush3
    n "Now, come on! The others are all already in the water! We’re missing out on the fun!"

    show hunter2 shy2 at left2
    voice audio.hunter_v_mnn1b2
    hu "Erm… You can go ahead, Natsumi."

    hide natsumi_swim
    hide natsumi talking1
    show natsumi2_swim at right2
    show natsumi2 talking2 at right2
    voice audio.natsumi_v_comeon1
    n "Aww, why? Come on. Let’s go and have fun!"

    hide hunter2_swim
    hide hunter2 shy2
    show hunter_swim at left2
    show hunter worry1 at left2
    voice audio.hunter_v_conjunction2c
    hu "W-Well… I’ve actually never been to an ocean before. So…"

    show natsumi2 confused1 at right2
    voice audio.natsumi_v_wait3
    n "Wait. Are you telling me you can’t swim, Hunter?"

    show hunter worry2 at left2
    voice audio.hunter_v_impatient1
    hu "P-Please don’t tell anyone! Hiro and Yoichi are only gonna make fun of me! And I can’t let Keitaro know that I can’t swim either! "
    hu "They all already think I’m too wimpy, a-and--"

    show natsumi2 compassion1 at right2
    voice audio.natsumi_v_hunter2a
    n "Hunter, we're your friends! I don’t think you should assume anything until you’ve at least tried."
    n "Tell you what - how about I carry you on my back? I’ll make sure to keep an eye on you in the water."

    hide hunter_swim
    hide hunter worry2
    show hunter2_swim at left2
    show hunter2 talking2 at left2
    voice audio.hunter_v_really1
    hu "A-Are you sure? "

    hide natsumi2_swim
    hide natsumi2 compassion1
    show natsumi_swim at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_response1
    n "Yup! No problem! "

    show natsumi_swim at center
    show natsumi talking2 at center
    with move

    show natsumi grin1 at center
    voice audio.natsumi_v_rush2
    n "Now climb on and let’s go!"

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
    show hiro annoyed1 at p5_1
    show keitaro_swim at p5_2
    show keitaro normal1 at p5_2
    show yoichi_swim at p5_3
    show yoichi laugh3 at p5_3
    show hunter_swim at right1
    show hunter worry1 at right1
    show natsumi_swim at p5_5
    show natsumi annoyed1 at p5_5
    voice audio.yoichi_v_happy3
    yi "GAHAHAHA!!!"

    show hiro angry1 at p5_1
    voice audio.hiro_v_hey2
    hi "What the hell, Wolfboy?! Don’t just jump in like that!"

    show natsumi angry2 at p5_5
    voice audio.natsumi_v_yoichi2
    n "Yoichi, you almost tipped me and Hunter over!"

    show yoichi angry1 at p5_3
    voice audio.yoichi_v_rush4f3
    yi "Come on! What’s the point of going to the beach if you guys are afraid to get wet?"

    voice audio.yoichi_v_hey2
    yi "Twinkerbell, get down from there!"

    voice audio.natsumi_v_yoichi6
    n "Let Hunter do what he wants, Yoichi."

    show keitaro worry1 at p5_2
    show yoichi angry5 at p5_3
    voice audio.yoichi_v_rush4a
    yi "Oh, come on! You’re spoiling him too much! He’s gotta man up and hit the floor once in a while."
    yi "A little water never hurt anybody!"

    show yoichi_swim at right3
    show yoichi angry5 at right3
    with move

    show natsumi angry4 at p5_5
    voice audio.natsumi_v_angry2b
    n "H-Hey..! Yoichi! Stop pulling on my pants!"

    show hunter angry4 at right1
    voice audio.hunter_v_yoichi4
    hu "Y-Y-Yoichi!! Please don’t do that…! "

    show keitaro panic2 at p5_2
    voice audio.keitaro_v_yoichi7
    k "Ah, Yoichi! Hunter’s gonna-"

    show yoichi excited1 at right3
    voice audio.yoichi_v_celebrate1
    yi "OH YEAH!" with vpunch

    show natsumi_swim at p5_4
    show natsumi angry1 at p5_4
    show hunter_swim at p6_6
    show hunter worry2 at p6_6
    with move

    voice audio.hunter_v_surprised3e
    hu "W-Wah!!"

    hide hunter_swim
    hide hunter worry2
    with moveoutbottom

    show hunter_swim at p6_6
    show hunter worry2 at p6_6
    with moveinbottom

    voice audio.hunter_v_panic7d
    hu "H-Help! Help! I can’t swim!!!"

    show natsumi_swim at p6_5
    show natsumi surprised2 at p6_5
    with move

    voice audio.natsumi_v_hunter7b
    n "Ah! I got you, Hunter…!"

    show natsumi_swim at p5_4
    show natsumi surprised2 at p5_4
    show hunter_swim at p5_5
    show hunter worry2 at p5_5
    with move

    n "There you go!"

    show natsumi grin1 at p5_4
    voice audio.natsumi_v_confident3b
    n "It isn’t that deep around here, see?"

    hide hunter_swim
    hide hunter worry2
    show hunter2_swim_blush1 at p5_5
    show hunter2 shy4 at p5_5
    voice audio.hunter_v_surprised3c2
    hu "A-Ah…"

    show yoichi_swim at p5_3
    show yoichi laugh5 at p5_3
    with move

    voice audio.yoichi_v_happy4
    yi "GAHAHAHAHA!!!" with vpunch

    show hiro laugh2 at p5_1
    voice audio.hiro_v_laugh3a
    hi "Pfft..! "

    show yoichi_swim at p5_2
    show yoichi laugh5 at p5_2
    show natsumi_swim at p5_3
    show natsumi talking2 at p5_3
    show keitaro_swim at p5_4
    show keitaro normal2 at p5_4
    with move

    voice audio.keitaro_v_compassion5
    k "A-Are you alright, Hunter?"

    show hunter2 thinking1 at p5_5
    voice audio.hunter_v_doubt4
    hu "Umm…"

    hide yoichi_swim
    hide yoichi laugh5
    show yoichi2_swim at p5_2
    show yoichi2 laugh4 at p5_2
    voice audio.yoichi_v_happy1
    yi "Of course, he’s alright! The water here’s just knee-freaking-deep! HAHAHA!"

    show natsumi angry1 at p5_3
    voice audio.natsumi_v_yoichi2
    n "Yoichi, don’t make fun of Hunter! He didn’t know we were in shallow water because he was riding on my back."

    show hiro angry3 at p5_1
    voice audio.hiro_v_ugh2
    hi "It's not a big deal! We’re just playing here!"

    show hunter2 sad3 at p5_5
    hu "..."

    hide hunter2_swim_blush1
    hide hunter2 sad3
    with moveoutleft

    show keitaro talking2 at p5_4
    voice audio.keitaro_v_wait3
    k "H-Hunter, wait…!"

    show natsumi angry1 at p5_3
    voice audio.natsumi_v_yoichi1
    n "Look what you did, Yoichi! I told you to stop making fun of Hunter!"

    show yoichi2 annoyed1 at p5_2
    voice audio.yoichi_v_rush4a
    yi "Chill out! I was doing it just so Twinkerbell could pull his tail from between his legs!"

    show hiro annoyed1 at p5_1
    voice audio.hiro_v_agree4e
    hi "Yeah! Hunter’s gotta loosen up a little! Wolfboy was just trying to make him a little braver!"

    show yoichi2 angry2 at p5_2
    voice audio.yoichi_v_apology6
    yi "Hmph. Sometimes you need a little push if you wanna learn new things!"

    show natsumi angry2 at p5_3
    voice audio.natsumi_v_but5
    n "But you didn’t have to push him literally…! You guys know Hunter isn’t like everybody else. "

    show yoichi2 angry5 at p5_2
    voice audio.yoichi_v_whatever3
    yi "Whatever, Mr. Perfect! If you guys wanna spoil him that much then go chase after him."

    show yoichi2 annoyed2 at p5_2
    yi "Lemme know if he's ready to have any fun when you get back."

    show yoichi2_swim at left1
    show yoichi2 playful1 at left1
    with move

    voice audio.yoichi_v_rush4e
    yi "Come on, Torch-head! Let’s race to those rocks over there! Loser gets punched."

    show hiro grin1 at p5_1
    voice audio.hiro_v_boastful1
    hi "Hah! You’re on, Wolfboy! Get ready to get your ass whooped!"

    hide hiro_swim
    hide hiro grin1
    hide yoichi2_swim
    hide yoichi2 playful1
    with moveoutleft

    show natsumi_swim at left2
    show natsumi angry2 at left2
    show keitaro_swim at right2
    show keitaro normal2 at right2
    with move

    hide natsumi_swim
    hide natsumi angry2
    show natsumi2_swim at left2
    show natsumi2 sigh1 at left2
    voice audio.natsumi_v_sigh2
    n "*sigh* Those two don’t really get how to deal with someone like Hunter, do they?"

    show natsumi2 talking2 at left2
    n "I’m not sure if you noticed, Keitaro, but Hunter’s been feeling upset ever since we got here at the beach."

    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_thinking3a
    n "He was brooding over how he wanted to do more for his friends."

    show natsumi2 worry1 at left2
    n "It looks like his little incident during the hike and the slip-up back at the fields has really got him feeling insecure."

    hide keitaro_swim
    hide keitaro normal2
    show keitaro2_swim at right2
    show keitaro2 sad3 at right2
    voice audio.keitaro_v_oh4
    k "So, that’s what he meant earlier…"

    hide natsumi2_swim
    hide natsumi2 worry1
    show natsumi_swim at left2
    show natsumi talking2 at left2
    voice audio.natsumi_v_surprised2
    n "Oh! I guess he talked about it with you too."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_agree4d
    k "Y-Yeah. But even then, I still felt like something was off with him. He barely spoke after that."

    show keitaro2 thinking2 at right2
    voice audio.keitaro_v_well2
    k "I thought he just needed some time to brush it off."

    show natsumi talking3 at left2
    voice audio.natsumi_v_conjunction2
    n "Actually, it was why he was so hesitant to join in the fun too."

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_oh2
    k "No wonder you were being more protective of him."

    hide natsumi_swim
    hide natsumi talking3
    show natsumi2_swim at left2
    show natsumi2 sigh2 at left2
    voice audio.natsumi_v_sigh2
    n "*sigh* I tried, but Hunter has got to learn to shake this off himself too."

    hide keitaro2_swim
    hide keitaro2 sad2
    show keitaro_swim at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_thinking1
    k "I’ll go after him, Natsumi. I just know he can still enjoy the rest of the day with us!"

    show natsumi2 compassion1 at left2
    voice audio.natsumi_v_agree5a
    n "I agree, Keitaro. You know him best, after all."

    show natsumi2 talking1 at left2
    voice audio.natsumi_v_compassion1
    n "I’ll be here if you need me! I’ll just make sure Yoichi and Hiro don’t go too far out into the water!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "Alright, Natsumi! I’ll try and get Hunter back here as soon as I can!"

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
    play music fireside loop
    play bgsound sfxloop_wavesday loop

    show hunter2_swim at left2
    show hunter2 thinking1 at left2
    show keitaro_swim at p5_5
    show keitaro surprised1 at p5_5
    k "{i}(Ah… There he is, sitting by the hammock…){/i}"
    k "{i}(Looks like he’s still embarrassed about earlier…){/i}"

    show keitaro_swim at right2
    show keitaro talking1 at right2
    with move

    voice audio.keitaro_v_hunter4
    k "Hey, Hunter…? "

    show hunter2 surprised1 at left2
    voice audio.hunter_v_surprised2
    hu "O-Oh, Keitaro…!"

    show keitaro compassion1 at right2
    voice audio.keitaro_v_thinking2
    k "Don’t you wanna play around in the water a bit more? Everyone’s waiting for you back there~!"

    show hunter2 awkward1 at left2
    voice audio.hunter_v_thinking4
    hu "I… I would love to but…"

    show keitaro grin1 at right2
    voice audio.keitaro_v_dontworry1
    k "Don’t worry! We’re not going anywhere deep! Besides, you can count on me to stick by your side this time!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_oh3
    k "Oh! And if you’re worried about swimming, we can ask Natsumi to teach us! Sound good to you, Hunter?"

    show hunter2 compassion2 at left2
    voice audio.hunter_v_compassion1b
    hu "I’m fine staying here. Please go back with them! You deserve to have fun too!"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I’m fine staying here. Please go back with them! You deserve to have fun too!{fast}"
        "Are you avoiding me again?":
            $ working = True
            $ score_hunter -= 2
            hide keitaro_swim
            hide keitaro talking1
            show keitaro2_swim at right2
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_thinking5a
            k "Are you avoiding me again?"

            show hunter2 awkward1 at left2
            voice audio.hunter_v_disagree2
            hu "I… I’m not."

            show hunter2 sad1 at left2
            hu "..."

            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at right2
            show keitaro confused3 at right2
            voice audio.keitaro_v_thinking4a
            k "So… will you let me sit here with you instead?"
        "See you later!":
            $ working = True
            $ score_hunter -= 1
            show keitaro talking1 at right2
            voice audio.keitaro_v_agree5a
            k "Okay! See you later then!"

            show hunter2 worry1 at left2
            voice audio.hunter_v_surprised3b1
            hu "Ah…"

            show keitaro laugh1 at right2
            voice audio.keitaro_v_hunter3
            k "Oh come on, Hunter! You know I can’t just leave you alone here."

            show hunter2 sad1 at left2
            hu "..."

            show keitaro confused3 at right2
            voice audio.keitaro_v_thinking4a
            k "So… will you let me sit here with you instead?"
        "It's not fun without you!":
            $ working = True
            $ score_hunter += 1
            hide keitaro_swim
            hide keitaro talking1
            show keitaro2_swim at right2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_surprised7
            k "Eh? But it’s no fun without you!"

            show hunter2 talking1 at left2
            voice audio.hunter_v_imfine1
            hu "I’m fine, Keitaro. Really."

            hide keitaro2_swim
            hide keitaro2 worry1
            show keitaro_swim at right2
            show keitaro compassion1 at right2
            voice audio.keitaro_v_thinking2
            k "How about I just sit with you instead?"
        "I'll just stay here then!":
            $ working = True
            $ score_hunter += 2
            show keitaro smile1 at right2
            voice audio.keitaro_v_thinking5a
            k "I’ll just stay here then~!"

            show hunter2 talking1 at left2
            voice audio.hunter_v_imfine1
            hu "I’m fine, Keitaro. Really."

            show keitaro talking1 at right2
            voice audio.keitaro_v_conjunction2c
            k "Hanging out with you is a lot more fun than anything else to be honest."

            show keitaro grin1 at right2
            k "If you don’t mind, I can sit with you for a bit."

    show hunter2 sad1 at left2
    hu "..."

    show keitaro playful1 at right2
    voice audio.keitaro_v_rush3a
    k "Come on, Hunter~ You know you can’t make me go anywhere without you."

    show hunter2 sigh1 at left2
    voice audio.hunter_v_agree3f
    hu "A-Alright…"

    show hunter2_swim at left3
    show hunter2 sigh1 at left3
    show keitaro_swim at right3
    show keitaro grin1 at right3
    with move

    voice audio.keitaro_v_happy2
    k "Cool~!"

    show hunter2 awkward1 at left3
    hu "..."

    $ renpy.pause (2.0, hard=True)
    show keitaro relief1 at right3
    voice audio.keitaro_vsu4_line1
    k "The air here feels really nice, huh? And the view is great too!"

    voice audio.keitaro_vsu4_line2
    k "Fwah~! This seems like the perfect spot to me~"

    show hunter2 talking2 at left3
    voice audio.hunter_vsu4_line1
    hu "U-Umm… Keitaro…?"

    show keitaro talking1 at right3
    voice audio.keitaro_vsu4_line3
    k "Yes, Hunter?"

    show hunter2 talking3 at left3
    voice audio.hunter_vsu4_line2
    hu "I’m sorry I ran away earlier… I just panicked and-"

    show keitaro compassion1 at right3
    voice audio.keitaro_vsu4_line4
    k "It’s okay, Hunter! You don’t have to explain! Yoichi can be really rough sometimes after all~"

    show hunter2 sad2 at left3
    voice audio.hunter_vsu4_line3
    hu "I know everyone is just trying to have fun too… But I just felt really… pathetic."

    voice audio.hunter_vsu4_line4
    hu "And it’s not even because I fell so embarrassingly back there…"

    hide keitaro_swim
    hide keitaro compassion1
    show keitaro2_swim at right3
    show keitaro2 thinking1 at right3
    voice audio.keitaro_vsu4_line5
    k "Does this have anything to do with what we talked about back at the fields?"

    show keitaro2 sad1 at right3
    voice audio.keitaro_vsu4_line6
    k "Because I kinda noticed you’ve been really quiet again ever since then…"

    show hunter2 sigh1 at left3
    voice audio.hunter_vsu4_line5
    hu "I-I'm sorry... I know I told you I’d stop overthinking things…"

    voice audio.hunter_vsu4_line6
    hu "And even Natsumi had to have a talk with me about it too…"

    show hunter2 sad2 at left3
    voice audio.hunter_vsu4_line7
    hu "I understand that I’m not as good a cook as Hiro is, and I don't have a lot of experience with chores like Natsumi does… and I'm not as big and strong as Yoichi…"

    show hunter2 angry3 at left3
    voice audio.hunter_vsu4_line8
    hu "But it’s just frustrating… I can’t even do the simplest things."

    voice audio.hunter_vsu4_line9
    hu "Things that everyone else seems to be able to do."

    hide hunter2_swim
    hide hunter2 angry3
    show hunter_swim at left3
    show hunter sigh1 at left3
    voice audio.hunter_vsu4_line10
    hu "And that’s why I always feel like I’m more of a burden to everyone instead of a help..."

    show keitaro2 talking2 at right3
    voice audio.keitaro_vsu4_line7
    k "Hunter, that’s not-"

    show hunter sad2 at left3
    voice audio.hunter_vsu4_line11
    hu "I know you’re going to say that what I do is enough…"

    show hunter confused3 at left3
    voice audio.hunter_vsu4_line12
    hu "But I can’t seem to figure out why you keep doing so many nice things for me, when I know deep down that I’m not worth the effort…"

    show hunter sad6 at left3
    voice audio.hunter_vsu4_line13
    hu "I just keep thinking that sooner or later, you’ll realize just how troublesome I am to deal with…"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I just keep thinking that sooner or later, you’ll realize just how troublesome I am to deal with…{fast}"
        "Don't you trust me anymore?":
            $ working = True
            $ score_hunter += 2
            hide keitaro2_swim
            hide keitaro2 talking2
            show keitaro_swim at right3
            show keitaro worry1 at right3
            voice audio.keitaro_vsu4_line8d
            k "Don’t you trust me anymore?"

            show hunter sad2 at left3
            voice audio.hunter_vsu4_line14b
            hu "I…"

            show keitaro talking2 at right3
            voice audio.keitaro_vsu4_line9b
            k "Please think about it, Hunter… "

            voice audio.keitaro_vsu4_line10b
            k "Do you think I chose to stay with you all the time thinking you weren’t worth it?"

            show keitaro talking1 at right3
            voice audio.keitaro_vsu4_line11b
            k "I never expected you to change and do so much for me, I was happy with who you were then."

            show keitaro compassion1 at right3
            voice audio.keitaro_vsu4_line12b
            k "And I’m even happier with who you are now."
        "Do you really believe that?":
            $ working = True
            $ score_hunter += 1
            hide keitaro2_swim
            hide keitaro2 talking2
            show keitaro_swim at right3
            show keitaro worry1 at right3
            voice audio.keitaro_vsu4_line8c
            k "Do you really believe that?"

            show hunter sad2 at left3
            voice audio.hunter_vsu4_line14b
            hu "I…"

            show keitaro talking2 at right3
            voice audio.keitaro_vsu4_line9b
            k "Please think about it, Hunter… "
            voice audio.keitaro_vsu4_line10b
            k "Do you think I choose to stay with you all the time and think you aren’t worth it?"

            show keitaro talking1 at right3
            voice audio.keitaro_vsu4_line11b
            k "I never expected you to change and do so much for me, I was happy with who you were then."

            show keitaro compassion1 at right3
            voice audio.keitaro_vsu4_line12b
            k "And I’m even happier with who you are now."
        "You have to stop thinking like that.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro2_swim
            hide keitaro2 talking2
            show keitaro_swim at right3
            show keitaro angry1 at right3
            voice audio.keitaro_vsu4_line8b
            k "You have to stop thinking like that."

            show keitaro sad1 at right3
            voice audio.keitaro_vsu4_line9a
            k "It’s not helping you get any better…"

            show hunter sad4 at left3
            hu "..."

            show keitaro worry1 at right3
            voice audio.keitaro_vsu4_line10a
            k "And I’m starting to think you don’t trust me at all."

            show hunter worry1 at left3
            voice audio.hunter_vsu4_line14a
            hu "No, Keitaro! I…"

            show keitaro talking2 at right3
            voice audio.keitaro_vsu4_line11a
            k "I didn’t choose to stay with you because I was expecting more from you."

            show keitaro talking1 at right3
            voice audio.keitaro_vsu4_line12a
            k "I’m already happy with who you are now."
        "Well, you're being troublesome now.":
            $ working = True
            $ score_hunter -= 2
            hide keitaro2_swim
            hide keitaro2 talking2
            show keitaro_swim at right3
            show keitaro angry1 at right3
            voice audio.keitaro_vsu4_line8a
            k "Well, you’re being troublesome now."

            show keitaro sad1 at right3
            voice audio.keitaro_vsu4_line9a
            k "It’s not helping you get any better…"

            show hunter sad4 at left3
            hu "..."

            show keitaro worry1 at right3
            voice audio.keitaro_vsu4_line10a
            k "And I’m starting to think you don’t trust me at all."

            show hunter worry1 at left3
            voice audio.hunter_vsu4_line14a
            hu "No, Keitaro! I…"

            show keitaro talking2 at right3
            voice audio.keitaro_vsu4_line11a
            k "I didn’t choose to stay with you because I was expecting more from you."

            show keitaro talking1 at right3
            voice audio.keitaro_vsu4_line12a
            k "I’m already happy with who you are now."

    show hunter talking2 at left3
    voice audio.hunter_vsu4_line15
    hu "Keitaro…"

    show keitaro worry2 at right3
    voice audio.keitaro_vsu4_line13
    k "I just want you to stop having these doubts about everything, about me, and most importantly… about yourself."

    show keitaro compassion2 at right3
    voice audio.keitaro_vsu4_line14
    k "You’re perfect just the way you are."

    hide hunter_swim
    hide hunter talking2
    show hunter2_swim at left3
    show hunter2 sad6 at left3
    voice audio.hunter_vsu4_line16
    hu "Just… what do you see in me, Keitaro?"

    show keitaro talking1 at right3
    voice audio.keitaro_vsu4_line15
    k "There are a lot of great things I see in you!"

    show keitaro grin1 at right3
    voice audio.keitaro_vsu4_line16
    k "Ever since I met you at the start of camp, I’ve always known you were special!"

    voice audio.keitaro_vsu4_line17
    k "Something about you always made me so curious that I couldn’t help but want to get to know you better."

    show keitaro talking1 at right3
    voice audio.keitaro_vsu4_line18
    k "And when I did, I found out how kind and thoughtful you were, putting other people first and showing them how much you care."

    voice audio.keitaro_vsu4_line19
    k "Even though you had trouble expressing yourself, you never stopped trying to improve yourself day after day."

    show keitaro smile1 at right3
    voice audio.keitaro_vsu4_line20
    k "Because of that, you made a lot of friends who accept you for who you are and believe in you!"

    show keitaro talking2 at right3
    voice audio.keitaro_vsu4_line21
    k "Now you just have to believe in yourself!"

    hide hunter2_swim
    hide hunter2 confused1
    show hunter_swim at left3
    show hunter sigh1 at left3
    voice audio.hunter_vsu4_line17
    hu "Everything you said is true, Keitaro…"

    voice audio.hunter_vsu4_line18
    hu "I have to stop apologizing for every little thing too… I should accept myself for what I can do now."

    show hunter smile1 at left3
    voice audio.hunter_vsu4_line19
    hu "I promise I’ll get better and believe in myself much more."

    show keitaro talking1 at right3
    voice audio.keitaro_vsu4_line22
    k "I’m glad you understand, Hunter!"

    $ renpy.pause (1.0, hard=True)
    show keitaro surprised1 at right3
    voice audio.keitaro_v_oh3
    k "Oh! I haven’t even started to talk about how talented you are!"

    show keitaro laugh1 at right3
    voice audio.keitaro_v_laugh4
    k "I don’t know anyone who can draw as well as you do~!"

    show keitaro laugh2 at right3
    voice audio.keitaro_v_laugh2
    k "That portrait you made? I can’t say I’ve ever looked anywhere near that good before! Hahaha!"

    show keitaro talking1 at right3
    k "I’m definitely your number one fan!"

    show hunter compassion3 at left3
    voice audio.hunter_v_keitaro4
    hu "Keitaro…"

    show keitaro grin1 at right3
    voice audio.keitaro_v_laugh4
    k "Now, there’s that cute smile I’ve been looking for!"

    hide hunter_swim
    hide hunter compassion3
    show hunter_swim_blush1 at left3
    show hunter shy1 at left3
    voice audio.hunter_v_surprised3c
    hu "W-Wah…!"

    show keitaro compassion3 at right3
    voice audio.keitaro_v_hunter3
    k "And if there’s one thing that looks better than your art, it’s you, Hunter~!"

    show hunter worry2 at left3
    voice audio.hunter_v_disagree4
    hu "N-No I’m not… A-Ahh…"

    show keitaro talking1 at right3
    voice audio.keitaro_v_well1
    k "Talented and cute? What more could I ask for!"
    k "To be honest, I really can’t get over how sexy you look in that swimwear! "

    show hunter worry1 at left3
    voice audio.hunter_v_denial4
    hu "B-But… I’m short… and skinny… and pale…"

    show keitaro talking2 at right3
    voice audio.keitaro_v_rush3b
    k "You should be more confident about your body, you know?"

    show keitaro wink1 at right3
    voice audio.keitaro_v_thinking5a
    k "If I told you I preferred short and skinny and pale… would you believe me?"
    k "When I saw you change into your swimwear this morning, I couldn’t help but stare!"

    show hunter talking2 at left3
    voice audio.hunter_v_really1
    hu "R-Really…? C-Can I ask… which part of me do you really like, Keitaro…?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "R-Really…? C-Can I ask… which part of me do you really like, Keitaro…?{fast}"
        "Sparkling eyes!":
            $ working = True
            show keitaro excited2 at right3
            voice audio.keitaro_v_idea1
            k "You’ve got the most beautiful eyes, Hunter!"

            show keitaro grin1 at right3
            k "I’ve never seen eyes so big and sparkly before~"

            show hunter smile1 at left3
            voice audio.hunter_v_gratitude2
            hu "Ah… Thank you, Keitaro…"

            show hunter compassion3 at left3
            hu "I think you have really pretty eyes too…"

            show keitaro playful1 at right3
            voice audio.keitaro_v_conjunction2c
            k "And actually, that’s just one of my favorite parts about you, Hunter~"

            show hunter_swim_blush1 at left4
            show hunter worry1 at left4
            show keitaro_swim at right4
            show keitaro playful1 at right4
            with move

            voice audio.hunter_v_surprised4a1
            hu "W-Wah…! Where are you touching, Keitaro?"

            show keitaro grin2 at right4
            voice audio.keitaro_v_well2
            k "W-Well, I haven’t decided yet which part I like the best, so maybe we could…"

            show hunter worry1 at left4
            voice audio.hunter_v_denial3
            hu "B-But we’re out in the open, Keitaro… Someone could see us at any momen-"
            hu "W-Wahh…!!"

            show keitaro grin2 at right4
            voice audio.keitaro_v_compassion11
            k "I promise I’ll be quick…"
        "Adorable cheeks!":
            $ working = True
            show keitaro excited2 at right3
            voice audio.keitaro_v_idea1
            k "You’ve got the most adorable cheeks!"

            show keitaro laugh2 at right3
            voice audio.keitaro_v_laugh2
            k "I wish I could squeeze them all day!"

            show hunter worry1 at left3
            voice audio.hunter_v_surprised3b1
            hu "Ah…"

            show keitaro playful1 at right3
            voice audio.keitaro_v_conjunction2c
            k "And actually, that’s just one of my favorite parts about you, Hunter~"

            show hunter_swim_blush1 at left4
            show hunter worry1 at left4
            show keitaro_swim at right4
            show keitaro playful1 at right4
            with move

            voice audio.hunter_v_surprised4a1
            hu "W-Wah…! Where are you touching, Keitaro?"

            show keitaro grin2 at right4
            voice audio.keitaro_v_well2
            k "W-Well, I haven’t decided yet which part I like the best, so maybe we could…"

            show hunter worry1 at left4
            voice audio.hunter_v_denial3
            hu "B-But we’re out in the open, Keitaro… Someone could see us at any momen-"
            hu "W-Wahh…!!"

            show keitaro grin2 at right4
            voice audio.keitaro_v_compassion11
            k "I promise I’ll be quick…"
        "Cute pink nipples!":
            $ working = True
            $ score_hunter += 1
            show keitaro excited2 at right3
            voice audio.keitaro_v_idea1
            k "I just noticed how cute and pink your nipples look, Hunter…"

            show hunter worry1 at left3
            voice audio.hunter_v_surprised3c1
            hu "A-Aah… Umm…"

            show hunter talking3 at left3

            hu "If you like it that much… y-you can touch it anytime you want…!"

            show hunter_swim_blush1 at left4
            show hunter talking3 at left4
            show keitaro_swim at right4
            show keitaro playful1 at right4
            with move

            voice audio.keitaro_v_conjunction2a
            k "Actually, Hunter… I really like every part of your body…"

            hide hunter_swim_blush1
            hide hunter talking3
            show hunter2_swim_blush2 at left4
            show hunter2 relief3 at left4
            voice audio.hunter_v_mnn1a
            hu "Nnn…"

            show keitaro grin2 at right4
            voice audio.keitaro_v_well1
            k "In fact, I wanna show you right now just how much I like it…"
        "Bubble butt!":
            $ working = True
            $ score_hunter += 1
            show keitaro excited2 at right3
            voice audio.keitaro_v_idea1
            k "I’ve always loved how bouncy your butt is, Hunter…"

            show hunter surprised2 at left3
            voice audio.hunter_v_surprised1
            hu "O-Oh…!"

            show hunter talking3 at left3

            hu "If you like it that much… y-you can touch it anytime you want…!"

            show hunter_swim_blush1 at left4
            show hunter talking3 at left4
            show keitaro_swim at right4
            show keitaro playful1 at right4
            with move

            voice audio.keitaro_v_conjunction2a
            k "Actually, Hunter… I really like every part of your body…"

            hide hunter_swim_blush1
            hide hunter talking3
            show hunter2_swim_blush2 at left4
            show hunter2 relief3 at left4
            voice audio.hunter_v_mnn1a
            hu "Nnn…"

            show keitaro grin2 at right4
            voice audio.keitaro_v_well1
            k "In fact, I wanna show you right now just how much I like it…"


    $ foreplay_bg = "beach"
    $ character = "Hunter"
    $ char1 = "Keitaro"
    $ char2 = "Hunter"
    $ label_afterforeplay = "afterforeplay_day15_hunter"
    $ foreplay_costume_char1 = "beach"
    $ foreplay_costume_char2 = "beach"
    jump foreplay

    label afterforeplay_day15_hunter:
        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        $ char1 = "Keitaro"
        $ char2 = "Hunter"
        scene beach_day
        $ character = "Hunter"
        $ label_afterforeplay = "day15_after_foreplaybeachhunter"
        play bgsound sfxloop_wavesday loop
        play music opposites_attract loop
        jump day15_after_foreplaybeachhunter

    label day15_after_foreplaybeachhunter:
        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        k "{i}Unable to resist myself, I gently pushed Hunter down into the hammock nearby…{/i}"
        hide screen location
        hide screen timeline
        hide screen quick_menu

        scene cg black with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music opposites_attract loop
        play bgsound sfxloop_wavesday loop

        jump day15_hunter_4

    label day15_hunteraftersx:
        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        scene cg black with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        k "{i}After we caught our breath, I gently picked him up and carried him on my back to the water.{/i}"
        k "{i}Letting the ocean wash the cum off our bodies, I stayed by Hunter's side to make sure he was alright.{/i}"
        k "{i}Hunter kept glancing at me with a shy smile on his face… This time I could tell that Hunter was happy.{/i}"
        k "{i}From here on out, I knew that he believed in himself more and would soon start believing in all the people around him too.{/i}"
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound splash
        $ renpy.pause (1.0, hard=True)

        scene bg_beach_day with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_day loop
        play bgsound sfxloop_wavesday loop

        show hunter_swim at left2
        show hunter relief1 at left2
        show keitaro_swim at right2
        show keitaro talking1 at right2
        voice audio.keitaro_v_agree5d
        k "There we go! Squeaky clean! You feeling better, Hunter?"

        show hunter smile1 at left2
        voice audio.hunter_v_agree4c1
        hu "Yeah, I am… Thank you for helping me wash my body, Keitaro. "

        show keitaro talking2 at right2
        voice audio.keitaro_v_oh3
        k "Oh! And you've gotta be really hungry after that too! Want to go get something to eat, Hunter?"

        show hunter talking1 at left2
        voice audio.hunter_v_surprised2
        hu "Oh, right… We haven’t eaten anything since our break back at the fields…"

        show keitaro talking3 at right2
        voice audio.keitaro_v_well1
        k "Well, it looks like Sir Aiden has something prepared back at the camp now! I can already smell it from here!"
        k "Wanna head back now?"

        show hunter smile1 at left2
        voice audio.hunter_v_agree2a
        hu "O-Oh, sure...! What should I say to everyone, though? I still feel kinda awkward from walking out earlier—"

        show keitaro grin1 at right2
        voice audio.keitaro_v_dontworry1
        k "Don’t worry about that, Hunter! It's no big deal! And if they do ask, I can just explain for us both~!"

        show hunter talking1 at left2
        voice audio.hunter_v_agree2d
        hu "Okay! Thank you, Keitaro!"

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
        show yoichi normal1 at p5_1
        show hiro_swim at p5_2
        show hiro normal1 at p5_2
        show natsumi_swim at p5_3
        show natsumi normal1 at p5_3
        show keitaro_swim at p5_4
        show keitaro talking1 at p5_4
        show hunter_swim at p5_5
        show hunter normal1 at p5_5
        voice audio.keitaro_v_greeting1
        k "Hey, everyone! We’re back!"

        show hiro confused1 at p5_2
        voice audio.hiro_v_question4
        hi "Where did you guys go?"

        show keitaro talking2 at p5_4
        voice audio.keitaro_v_oh3
        k "O-Oh, we just went to relax by the beachside for a while. Right, Hunter?"

        show hunter smile1 at p5_5
        voice audio.hunter_v_agree4c1
        hu "Y-Yes! That’s right!"

        show natsumi talking1 at p5_3
        voice audio.natsumi_v_surprised1
        n "Oh! It looks like you’re feeling better now, Hunter!"

        show yoichi playful3 at p5_1
        voice audio.yoichi_v_hah1
        yi "Hah! I bet these two just found an excuse to screw around somewhere no one would see!"

        show hunter surprised2 at p5_5
        hu "...!"

        show hiro angry3 at p5_2
        voice audio.hiro_v_annoyed1
        hi "Eew, Wolfboy! Don’t think everyone here is an animal like you!"

        show natsumi talking4 at p5_3
        voice audio.natsumi_v_agree3a
        n "Yeah! I’m sure Hunter here really just needed some time alone to relax and enjoy the view!"

        hide yoichi_swim
        hide yoichi playful3
        show yoichi2_swim at p5_1
        show yoichi2 annoyed3 at p5_1
        voice audio.yoichi_v_annoyed2
        yi "Psh. Alone with Frogboy, ‘enjoying’ the view. Right."

        show natsumi angry2 at p5_3
        voice audio.natsumi_v_yoichi6
        n "Come on, Yoichi! If anything, you should be apologizing to Hunter for pushing him off into the water earlier!"

        show yoichi2 angry5 at p5_1
        voice audio.yoichi_v_what2
        yi "W-What?! I thought I told you, I'm not—"

        show hiro_swim at left1
        show hiro angry1 at left1
        with move

        play sound headbonk
        show hiro_swim at p5_2
        show hiro angry1 at p5_2
        show yoichi2 pain1 at p5_1
        with move

        hi "*hits Yoichi on the head*"

        voice audio.yoichi_v_pain1
        yi "OWWWW!!!"

        show yoichi2 angry3 at p5_1
        voice audio.yoichi_v_agree3a
        yi "TSK! FINE!"

        show yoichi2 angry1 at p5_1
        voice audio.yoichi_v_apology7b
        yi "Twinkerbell! Sorry I was so rough on you before. And blah, blah, blah…"

        show hunter talking2 at p5_5
        voice audio.hunter_v_compassion1b
        hu "It’s okay, Yoichi…! I knew you were just playing around and trying to make me open up a little more…"
        hu "I appreciate your honesty. No need to apologize, really."

        show yoichi2 talking4 at p5_1
        voice audio.yoichi_v_agree2
        yi "Okay. I take it back then."

        show yoichi2_swim at left1
        show yoichi2 talking4 at left1
        with move

        play sound headbonk
        show yoichi2_swim at p5_1
        show yoichi2 talking4 at p5_1
        show hiro pain1 at p5_2
        with move

        hide yoichi2_swim
        hide yoichi2 talking4
        show yoichi_swim at p5_1
        show yoichi playful3 at p5_1
        yi "*hits Hiro on the head*"

        voice audio.hiro_v_pain3
        hi "OWW!!!"

        show yoichi angry2 at p5_1
        voice audio.yoichi_v_apology3
        yi "That’s for making me say that stupid crap!"

        show hiro angry1 at p5_2
        voice audio.hiro_v_hey2
        hi "Hey! Why me?! Go bonk Natsumi’s head instead!"

        show natsumi smile1 at p5_3
        voice audio.natsumi_v_compassion7b
        n "Now, now, guys. Let’s not fight! We don’t want anyone getting upset again~"

        show hunter shy2 at p5_5
        voice audio.hunter_v_apology6a3
        hu "Nnn… I’m so sorry you guys worried so much about me…"

        show natsumi compassion1 at p5_3
        voice audio.natsumi_v_compassion6a
        n "It’s fine, Hunter! We’re just glad you’re okay now!"

        show hunter compassion3 at p5_5
        voice audio.hunter_v_gratitude2
        hu "Thank you, everyone, for being so patient with me."

        show keitaro laugh1 at p5_4
        voice audio.keitaro_v_laugh2
        k "Haha! No problem, Hunter~!"

        show natsumi talking1 at p5_3
        voice audio.natsumi_v_conjunction1
        n "Anyway, I’m sure everyone’s hungry right now! I do think Sir Aiden just finished cooking lunch, though!"

        show yoichi_swim at p6_1
        show yoichi playful3 at p6_1
        show hunter_swim at p6_5
        show hunter smile2 at p6_5
        show natsumi_swim at p6_3
        show natsumi compassion1 at p6_3
        show keitaro_swim at p6_4
        show keitaro laugh1 at p6_4
        show hiro_swim at p6_2
        show hiro angry1 at p6_2
        with move

        show aiden_swim at p6_6
        show aiden normal1 at p6_6
        with dissolve

        voice audio.aiden_v_orderup1
        a "Did somebody say ‘hungry’? Good! 'Cuz lunch is ready, boys!"

        show hiro talking1 at p6_2
        voice audio.hiro_v_aiden1
        hi "Oh! Perfect timing! What’s the menu for today, Bro-Aiden?"

        show aiden tasty2 at p6_6
        voice audio.aiden_v_todayspecial2
        a "We got grilled fish and some fresh vegetables!"

        show hunter amazed1 at p6_5
        voice audio.hunter_v_excited1
        hu "Wow… That sounds tasty…"

        hide yoichi_swim
        hide yoichi playful3
        show yoichi2_swim at p6_1
        show yoichi2 angry4 at p6_1
        voice audio.yoichi_v_doubt1
        yi "EUGHK! What do you mean, wow?!"

        voice audio.yoichi_v_aiden5
        yi "Buttcheeks, are you seriously serving us grass?! "

        show aiden surprised4 at p6_6
        voice audio.aiden_v_confused2a
        a "Did you just call me Buttcheeks…?"

        voice audio.yoichi_v_sarcastic2
        yi "Duh?! Who else could it be? You're the only one running around the camp wearing just an apron."

        show natsumi compassion1 at p6_3
        voice audio.natsumi_v_apology2a
        n "D-Don't mind Yoichi, Sir Aiden... He always gives nicknames to everyone."

        show aiden laugh1 at p6_6
        voice audio.aiden_v_laugh1
        a "Hahaha! It’s alright!"

        show hiro annoyed2 at p6_2
        voice audio.hiro_v_conjunction2
        hi "And anyway, this isn’t grass, you wild animal! "
        hi "Bro-Aiden worked hard to cook this meal! You haven’t even tasted it!"

        show natsumi grin1 at p6_3
        voice audio.natsumi_v_compassion5
        n "Yeah, what’s the matter, Yoichi? Seafood and vegetables are delicious!"

        show aiden compassion4 at p6_6
        voice audio.aiden_v_apology2
        a "Sorry, guys. Yoshi insisted that I serve you guys something healthy for this trip."

        show aiden wink1 at p6_6
        a "Don’t worry though! I did my best to make it special!"

        show hiro pout4 at p6_2
        voice audio.hiro_v_hmph2
        hi "Hmph! Don’t listen to this wild dog, Bro-Aiden! He obviously doesn’t have any appreciation for good food since all he does is eat scraps like a wild animal!"

        hide yoichi2_swim
        hide yoichi2 angry4
        show yoichi_swim at p6_1
        show yoichi angry1 at p6_1
        voice audio.yoichi_v_hiro4
        yi "Take that back, Torch-head!"

        hide keitaro_swim
        hide keitaro laugh1
        show keitaro2_swim at p6_4
        hide keitaro_sweat2
        show keitaro2 compassion1 at p6_4
        voice audio.keitaro_v_conjunction2c
        k "Maybe you can try having one bite, Yoichi."

        show yoichi tired1 at p6_1
        voice audio.yoichi_v_agree3c
        yi "Fine! I’ll just eat the fish, I guess! You can have my share of grass. No way you’re gonna make me eat something that gross!"

        show aiden grin3 at p6_6
        voice audio.aiden_v_agree1a
        a "That’s right! Fill yourselves up first! We still have plenty of time to enjoy this place!"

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
        play music coastal_groove loop
        play bgsound sfxloop_wavesday loop

        show yoichi_swim at p5_1
        show yoichi normal1 at p5_1
        show hunter_swim at p5_2
        show hunter smile1 at p5_2
        show natsumi_swim at p5_3
        show natsumi surprised2 at p5_3
        show keitaro_swim at p5_4
        show keitaro yummy1 at p5_4
        show hiro_swim at p5_5
        show hiro playful1 at p5_5
        voice audio.keitaro_v_relief5a
        k "Fwah! That was so delicious."

        voice audio.natsumi_v_impressed2
        n "Wow, Keitaro! You sure were hungry, huh?"

        voice audio.hiro_v_satisfied2
        hi "Phew! I’m full too! C’mon Keitaro, let’s swim again!"

        show natsumi talking3 at p5_3
        voice audio.natsumi_v_wait4
        n "Not just yet, Hiro! You have to rest your tummy for an hour first before swimming again!"
        n "You don’t want to get cramps now, do you?"

        show yoichi_swim at p7_1a
        show yoichi tired3 at p7_1a
        show hunter_swim at p7_2a
        show hunter smile1 at p7_2a
        show natsumi_swim at p7_3a
        show natsumi talking3 at p7_3a
        show keitaro_swim at p7_4a
        show keitaro yummy1 at p7_4a
        show hiro_swim at p7_5a
        show hiro playful1 at p7_5a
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
        f "Seto forced me out into this heat without any sunblock..!"

        show seto worry2 at p7_6a
        voice audio.seto_v_sad2a
        s "Aww… You should try not to worry about those kinds of things once in a while, Felix."

        show felix pain2 at p7_7a
        voice audio.felix_v_seto9
        f "I already told you, Seto… I need my sunblock or I’ll burn easily...!"

        show seto worry2 at p7_6a
        voice audio.seto_v_felix1
        s "We can go back for it after a little dip in the water, just to see how nice it feels first. Come on!"

        hide hiro2_swim
        hide hiro2 tired1
        show hiro_swim at p7_5a
        show hiro excited1 at p7_5a
        voice audio.hiro_v_ignored3
        hi "Oh! You guys are gonna swim too? Count me in!"

        show seto laugh1 at p7_6a
        voice audio.seto_v_agree4c
        s "Now that’s more like it!"

        hide natsumi_swim
        hide natsumi talking3
        show natsumi2_swim at p7_3a
        show natsumi2 talking4 at p7_3a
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
        show hiro2_swim at p7_5a
        show hiro2 confused1 at p7_5a
        voice audio.hiro_v_doubt2
        hi "Eh, really? Is that how it works?"

        show natsumi2 thinking2 at p7_3a
        voice audio.natsumi_v_disagree3a
        n "Not exactly, Hiro! As long as what you wear fits you tightly, you can swim with more comfort without clothes dragging you against the flow of the water!"

        hide hiro2_swim
        hide hiro2 confused1
        show hiro_swim at p7_5a
        show hiro pout1 at p7_5a
        voice audio.hiro_v_hmph2
        hi "Hmph! You guys aren’t fair! If I only knew that was the trick to swimming faster, I would’ve worn as little clothes as possible!"

        show yoichi laugh3 at p7_1a
        voice audio.yoichi_v_hah2
        yi "Hah!! It’s best not to wear anything at all! If only there wasn’t that stupid rule those scoutmasters made up!"

        hide hunter_swim
        hide hunter smile1
        show hunter2_swim at p7_2a
        show hunter2 compassion4 at p7_2a
        voice audio.hunter_v_confident1
        hu "I’m pretty sure that rule isn’t just here in Camp Buddy, Yoichi."

        show yoichi playful1 at p7_1a
        voice audio.yoichi_v_whatever2
        yi "Whatever, Twinkerbell!"

        show hunter2 laugh1 at p7_2a
        voice audio.hunter_v_laugh3
        hu "Hahaha…"

        show seto thinking4 at p7_6a
        voice audio.seto_v_rush3
        s "Soooo… are you guys gonna come with me to swim or not?"

        show hiro amazed2 at p7_5a
        voice audio.hiro_v_excited3
        hi "Count me in!"

        show yoichi grin1 at p7_1a
        voice audio.yoichi_v_hey1
        yi "Hey, I’m coming with you guys! I don’t wanna get stuck here with these bore-galore losers. "

        show hiro talking1 at p7_5a
        voice audio.hiro_v_keitaro7
        hi "How about you guys?"

        hide hunter2_swim
        hide hunter2 laugh1
        show hunter_swim at p7_2a
        show hunter talking1 at p7_2a
        voice audio.hunter_v_question2
        hu "Ah! Is it okay if I join too?"

        show keitaro talking1 at p7_4a
        voice audio.keitaro_v_well1
        k "If Hunter’s coming, then I’m going too~!"

        hide yoichi_swim
        hide yoichi playful1
        show yoichi2_swim at p7_1a
        show yoichi2 playful1 at p7_1a
        voice audio.yoichi_v_annoyed2
        yi "Psh! As long as Twinkerbell here doesn't start being a killjoy again."

        show hunter talking2 at p7_2a
        voice audio.hunter_v_disagree2
        hu "I-I won’t, Yoichi! I promise!"

        show seto confused2 at p7_6a
        voice audio.seto_v_natsumi3
        s "How about you, Natsumi? Aren’t you coming with us?"

        hide natsumi2_swim
        hide natsumi2 thinking2
        show natsumi_swim at p7_3a
        show natsumi smile1 at p7_3a
        voice audio.natsumi_v_agree5a
        n "Sure, I’d love to tag along!"

        show yoichi2 confused2 at p7_1a
        voice audio.yoichi_v_confused1
        yi "Ehhh? Didn’t you just complain about it being too early after eating or something?"

        show natsumi talking3 at p7_3a
        voice audio.natsumi_v_unsure2
        n "Well, someone has to be there to look after you guys."

        show yoichi2 annoyed3 at p7_1a
        voice audio.yoichi_v_annoyed2
        yi "Tch. We don’t need your supervision! "

        show felix talking1 at p7_7a
        voice audio.felix_v_conjunction2c
        f "I guess it wouldn’t hurt to tag along too… If everyone else is going, then maybe I can just sit by and watch you guys play…"

        show hunter smile1 at p7_2a
        voice audio.hunter_v_compassion1b
        hu "There’s no pressure, Felix. If you want, I can borrow some floaters for you from the scoutmasters in case you're still a little scared."

        show felix laugh2 at p7_7a
        voice audio.felix_v_celebrate1b
        f "Yay! You’re a lifesaver, Hunter!"

        show seto laugh1 at p7_6a
        voice audio.seto_v_agree4d
        s "Alright! It’s decided then!"

        show hiro cheer1 at p7_5a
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
        yo "That will be all for now! I’ll see you all at dinnertime!"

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
        voice audio.taiga_v_sarcastic1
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

        hide hunter_swim
        hide hunter normal1
        show hunter2_swim at p10_4a
        show hunter2 shy4 at p10_4a
        voice audio.hunter_v_unsure5
        hu "Maybe it's not such a good idea to listen to him, Keitaro…"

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
        show natsumi_swim at p7_3c
        show natsumi normal1 at p7_3c
        show hunter2_swim at p7_4c
        show hunter2 shy4 at p7_4c
        show keitaro2_swim at p7_5c
        show keitaro2 awkward1 at p7_5c
        show hiro2_swim at p7_6c
        show hiro2 confused2 at p7_6c
        show yoichi_swim at p7_7c
        show yoichi angry4 at p7_7c
        with move

        voice audio.hiro_v_suspicious1
        hi "Hmm… What’s going on with Taiga..? It sounded like he was actually trying to be friendly…"

        show natsumi smile1 at p7_3c
        voice audio.natsumi_v_excited1
        n "Isn’t this exciting? We all get to be friends with each other!"

        hide yoichi_swim
        hide yoichi angry4
        show yoichi2_swim at p7_7c
        show yoichi2 annoyed4 at p7_7c
        voice audio.yoichi_v_natsumi1
        yi "Dream on, Mr. Perfect. I’m not convinced by his sloppy acting."

        show hunter2 thinking1 at p7_4c
        voice audio.hunter_v_thinking4
        hu "Hmm… I think I get what Yoichi is trying to say…"

        hide keitaro2_swim
        hide keitaro2 awkward1
        show keitaro_swim at p7_5c
        show keitaro compassion1 at p7_5c
        voice audio.keitaro_v_rush2
        k "Come on, guys! Maybe we should believe Taiga even just a little. He seems serious about being friends with us…"

        show keitaro smile1 at p7_5c
        k "We should be happy that Taiga is trying his best at least!"

        hide hunter2_swim
        hide hunter2 thinking1
        show hunter_swim at p7_4c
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

        show hunter talking1 at p5_2
        voice audio.hunter_v_agree4a1
        hu "Yeah... I want to get changed too. It’s getting cold already."

        hide yoichi2_swim
        hide yoichi2 confused3
        show yoichi_swim at p5_5
        show yoichi confident3 at p5_5
        voice audio.yoichi_v_hah1
        yi "Leave the bag-carrying to me! My muscles can do all the work!"

        hide natsumi2_swim
        hide natsumi2 sigh3
        show natsumi_swim at p5_1
        show natsumi talking1 at p5_1
        voice audio.natsumi_v_gratitude3
        n "That’s very helpful, Yoichi! I guess I can help out Sir Aiden set up the campfire to cook our dinner!"

        show natsumi talking4 at p5_1
        voice audio.natsumi_v_hiro2
        n "Hiro, would you mind getting some firewood for us?"

        hide hiro2_swim
        hide hiro2 awkward4
        show hiro_swim at p5_4
        show hiro talking2 at p5_4
        voice audio.hiro_v_goodbye1
        hi "Alright! I’ll see you guys later then!"

        hide hiro_swim
        hide hiro talking2
        hide yoichi_swim
        hide yoichi confident3
        with dissolve

        show natsumi_swim at left
        show natsumi talking4 at left
        show keitaro_swim at center
        show keitaro thinking2 at center
        show hunter_swim at right
        show hunter normal1 at right
        with move

        voice audio.keitaro_v_natsumi10
        k "What can we do, Natsumi?"

        show natsumi talking1 at left
        voice audio.natsumi_v_unsure1
        n "Well… ummm… most of the chores are already taken... "
        n "But if you’d like, you two can go ahead and change now! Because it looks like Hunter is already shivering over there."

        show hunter shy2 at right
        voice audio.hunter_v_cold2a1
        hu "Ah… Yes… Kind of…"

        show keitaro talking1 at center
        voice audio.keitaro_v_rush3b
        k "Come on, Hunter. Let me help you get dressed up! "

        show natsumi grin1 at left
        voice audio.natsumi_v_goodbye1
        n "I’ll see you two at dinner in a bit then~!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)
        $ time_transition_sunset_to_night()
        scene cg black with fade

        show screen location
        show screen timeline
        show screen quick_menu
        k "{i}Before we knew it, it was dinnertime, and we all managed to have some of Sir Aiden's great food before we all headed back to our tents for a good night's sleep.{/i}"

        scene bg_tent_night_camping with fade

        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_night loop
        play bgsound sfxloop_wavesindoor loop

        show yoichi2_sleep at p5_1
        show yoichi2 tired1 at p5_1
        show hiro_sleep at p5_2
        show hiro relief3 at p5_2
        show natsumi_sleep at p5_3
        show natsumi normal1 at p5_3
        show keitaro_sleep at p6_5
        show keitaro normal1 at p6_5
        show hunter_sleep at p6_6
        show hunter smile1 at p6_6
        voice audio.hiro_v_relief4
        hi "Fwaaah… That dinner was so good! I didn’t realize how hungry I was!"

        show yoichi2 talking2 at p5_1
        voice audio.yoichi_v_hah1
        yi "I guess if there’s something we can count on Buttcheeks for, it’s food."
        yi "He can even make gross stuff like veggies taste good!"

        show natsumi talking4 at p5_3
        voice audio.natsumi_v_yoichi2
        n "Yoichi! You shouldn’t be so anti-vegetables! They’re good for your health!"

        show yoichi2 annoyed4 at p5_1
        voice audio.yoichi_v_natsumi8
        yi "Blech! Says you, Mr. Perfect."

        show hiro talking2 at p5_2
        voice audio.hiro_v_conjunction1
        hi "Anyway, what’re those two doing over there?"

        show natsumi talking2 at p5_3
        voice audio.natsumi_v_surprised1
        n "Oh, I think Keitaro is writing in his journal."

        show yoichi2 confused3 at p5_1
        voice audio.yoichi_v_confused1
        yi "Then why is Twinkerbell there too? "

        show natsumi talking4 at p5_3
        voice audio.natsumi_v_comeon1
        n "Let’s go find out!"

        show keitaro_sleep at p5_4
        show keitaro normal1 at p5_4
        show hunter_sleep at p5_5
        show hunter normal1 at p5_5
        with move

        show natsumi talking1 at p5_3
        voice audio.natsumi_v_greeting2
        n "Hey, you guys! Having a little fun writing in the journal here?"

        show keitaro talking2 at p5_4
        voice audio.keitaro_v_oh3
        k "Oh, yeah, Natsumi! Hunter is helping me decorate it with some scribbles too! Now, it looks more personal!"

        show hiro talking2 at p5_2
        voice audio.hiro_v_amazed2
        hi "Wow, you’re right! It looks a lot better now! "

        show keitaro talking2 at p5_4
        voice audio.keitaro_v_well1
        k "Hunter just offered, and I thought it was a good idea."

        show hunter talking2 at p5_5
        voice audio.hunter_v_conjunction2c
        hu "Well, honestly I just saw some empty spaces in his journal, and I thought it would be nice to draw in them."

        show natsumi amazed1 at p5_3
        voice audio.natsumi_v_happy2a
        n "That’s really great! The pictures attached to the journal really help make it pop too!"

        show hiro confused1 at p5_2
        voice audio.hiro_v_keitaro7
        hi "Have you taken a lot of photos today, Keitaro?"

        show keitaro excited2 at p5_4
        voice audio.keitaro_v_excited2
        k "Yes, of course! I’m so excited to finish today’s entry!"

        show hunter smile2 at p5_5
        voice audio.hunter_v_question2
        hu "What did you write in it so far?"

        hide keitaro_sleep
        hide keitaro excited2
        show keitaro2_sleep at p5_4
        show keitaro2 thinking1 at p5_4
        voice audio.keitaro_v_thinking5a
        k "Hmm… Mostly stuff that happened during the past week!"

        hide yoichi2_sleep
        hide yoichi2 confused3
        show yoichi_sleep at p5_1
        show yoichi playful3 at p5_1
        voice audio.yoichi_v_confident2
        yi "I bet it’s all about me and how dreamy I am!"

        show hiro annoyed2 at p5_2
        voice audio.hiro_v_disagree1
        hi "Impossible! If there was someone who’s taken plenty of space in Keitaro’s journal, it’s me!"

        show natsumi grin3 at p5_3
        voice audio.natsumi_v_iguaranteeit2
        n "Oh I’m sure everyone has their fair share in Keitaro’s journal!"

        hide keitaro2_sleep
        hide keitaro2 thinking1
        show keitaro_sleep at p5_4
        show keitaro grin2 at p5_4
        voice audio.keitaro_v_agree3
        k "That’s right! Every moment I share with you guys is precious to me! I don’t ever want to forget about them!"
        k "That’s why I always bring my camera wherever I go! And this journal Ms. Yuri gave me helps me record all the great memories I share with everyone!"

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
        t "{i}(I’ll prove that everything here isn’t what you believe it to be, Keitaro!){/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day16_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
