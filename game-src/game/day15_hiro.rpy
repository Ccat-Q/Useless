label day15_hiro:
    show screen location
    show screen timeline
    show screen quick_menu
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
    k "I’ll go pack your things for you. But you have to promise me you’ll wake up and get dressed, okay?"

    show hiro2 tired3 at left2
    voice audio.hiro_v_agree3f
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

    show hiro_camp at left2
    show hiro compassion2 at left2
    show keitaro_camp_camera at right2
    show keitaro excited2 at right2
    voice audio.keitaro_v_excited3
    k "I’m so excited, Hiro! I’ve never taken pictures of the ocean before!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh4
    k "We were so young when we last went to the beach together. "
    k "I still remember all those delicious sandwiches your mom made for us!"

    show hiro surprised1 at left2
    voice audio.hiro_v_surprised1a
    hi "Oh! I can make one for you when we get there!"

    hide keitaro_camp_camera
    hide keitaro laugh1
    show keitaro2_camp_camera at right2
    show keitaro2 thinking3 at right2
    voice audio.keitaro_v_thinking5a
    k "That clubhouse sandwich had scrambled eggs and bacon. I don’t think we’ll have those ingredients there."

    show hiro amazed1 at left2
    voice audio.hiro_v_amazed4
    hi "Wow! You still remember that?!"

    hide keitaro2_camp_camera
    hide keitaro2 thinking3
    show keitaro_camp_camera at right2
    show keitaro sigh1 at right2
    voice audio.keitaro_v_agree2
    k "Yeah. I wish I had a camera back then! I would’ve taken a picture of it too!"

    hide hiro_camp
    hide hiro amazed1
    show hiro2_camp at left2
    show hiro2 compassion3 at left2
    voice audio.hiro_v_relief1
    hi "Don’t worry! I can totally make another one just for you! "

    hide hiro2_camp
    hide hiro2 compassion3
    show hiro_camp at left2
    show hiro playful3 at left2
    hi "Did you see that huge crate Bro-Aiden was dragging along with us? I bet it’s full of food!"

    show keitaro laugh3 at right2
    voice audio.keitaro_v_excited3
    k "Wah! I can’t wait to get there then!! It’s a good thing I charged my camera batteries last night!"

    hide hiro_camp
    hide hiro playful3
    show hiro2_camp at left2
    show hiro2 compassion2 at left2
    voice audio.hiro_v_compassion2
    hi "Calm down, Keitaro. Save your energy for later! You’re definitely gonna need it more there!"

    hide keitaro_camp_camera
    hide keitaro laugh3
    show keitaro2_camp_camera at right2
    show keitaro2 compassion1 at right2
    voice audio.keitaro_v_agree3
    k "You’re right, Hiro!"

    show hiro2_camp at p8_1
    show hiro2 compassion2 at p8_1
    show keitaro2_camp_camera at p8_2
    show keitaro2 compassion1 at p8_2
    with move

    show natsumi_camp at p8_7
    show natsumi surprised1 at p8_7
    show hunter_camp_cap at p8_8
    show hunter surprised3 at p8_8
    with dissolve

    voice audio.hunter_v_natsumi1
    hu "N-Natsumi, look! There’s a shiny blue insect on that plant!"

    voice audio.natsumi_v_surprised1
    n "Oh! That’s a cobalt milkweed beetle!!!"
    n "That’s pretty rare here in our country!"

    hide natsumi_camp
    hide natsumi surprised1
    hide hunter_camp_cap
    hide hunter surprised3
    with dissolve

    show hiro2_camp at left2
    show hiro2 compassion2 at left2
    show keitaro2_camp_camera at right2
    show keitaro2 compassion1 at right2
    with move

    hide keitaro2_camp_camera
    hide keitaro2 compassion1
    show keitaro_camp_camera at right2
    show keitaro surprised1 at right2
    show hiro2 surprised2 at left2
    voice audio.keitaro_v_surprised11
    k "Oh...! Looks like they’ve found something interesting over there!"
    k "I’ll go and take a quick look with them, Hiro!"

    show hiro2 awkward3 at left2
    voice audio.hiro_v_agree3a
    hi "Sure! Have fun!"

    hide keitaro_camp_camera
    hide keitaro surprised1
    with dissolve

    show hiro2_camp at center
    show hiro2 sigh1 at center
    with move

    voice audio.hiro_v_sigh1
    hi "*sigh*"
    hi "There he goes, choosing them over me…"

    show hiro2 sad1 at center
    voice audio.hiro_v_hmph2
    hi "Just when I thought I made a lot of progress with Keitaro."

    show hiro2 sad4 at center
    voice audio.hiro_v_conjunction2b
    hi "Well... It’s not like he should be with me at all times anyway."
    hi "We’re just best friends after all."

    show hiro2 sigh3 at center
    voice audio.hiro_v_sigh3a
    hi "*long sigh*"
    hi "He never even brought up what happened between us last week! "

    hide hiro2_camp
    hide hiro2 sigh3
    show hiro_camp at center
    show hiro pain1 at center
    voice audio.hiro_v_angry1
    hi "This isn’t good enough! I should find another way to get closer to him!"

    voice audio.hiro_v_rush1
    hi "Stupid Hiro! Why can’t you just confess your feelings to him already?!"
    hi "Isn’t that what this summer vacation is for?!"

    show hiro pain2 at center
    voice audio.hiro_v_angry3
    hi "GAH! This is so frustrating..!"

    show hiro_camp at right2
    show hiro pain2 at right2
    with move

    show aiden_camp at left2
    show aiden talking1 at left2
    with dissolve

    voice audio.aiden_v_greeting2
    a "Hey there, my little chef!"

    show hiro shy3 at right2
    voice audio.hiro_v_aiden2
    hi "Bro-Aiden..!"

    show aiden confused1 at left2
    hide hiro_camp
    hide hiro shy3
    show hiro2_camp at right2
    show hiro2 sad3 at right2
    voice audio.aiden_v_worry1b
    a "What’s with the long face? Aren’t you excited for today’s trip?"

    show aiden grin1 at left2
    a "Because I am!"
    a "Just imagine… Clear skies, white sands, and blue seas!"

    show aiden playful2 at left2
    voice audio.aiden_v_satisfied1
    a "Ahh! It’s everything I could ask for! I’ve been craving a vacation from all that crazy work in Camp Buddy!"
    a "Gramps really surprised me when he organized this entire trip for all of us! He can be alright after all, huh?"

    show aiden laugh1 at left2
    voice audio.aiden_v_laugh1
    a "That old man can really get scary sometimes, you know?"

    show aiden tired4 at left2
    a "I’m telling you, you don’t want to get on his nerves! *shivers*"

    show aiden normal2 at left2
    a "..."

    show aiden confused1 at left2
    voice audio.aiden_v_compassion4c
    a "Uhh… Hiro?"

    hi "..."

    show aiden confused2 at left2
    voice audio.aiden_v_hiro4
    a "Hello? Earth to Hiro?"

    show hiro2 surprised2 at right2
    voice audio.hiro_v_question4
    hi "Huh? Yes?"

    show aiden worry1 at left2
    voice audio.aiden_v_worry1a
    a "What’s wrong, Hiro? You look like you were drowning in your own thoughts."

    show hiro2 surprised1 at right2
    voice audio.hiro_v_surprised1a
    hi "Oh! It’s nothing, Bro-Aiden."

    show aiden tired2 at left2
    voice audio.aiden_v_unsure1
    a "Doesn’t look like nothing to me. You totally spaced out on me!"

    show aiden wink1 at left2
    a "C’mon! You can tell Bro-Aiden anything!"

    show hiro2 sad4 at right2
    voice audio.hiro_v_conjunction2a
    hi "Well… I was just thinking…"

    show hiro2 sad5 at right2
    voice audio.hiro_v_thinking3a
    hi "How can you tell if someone likes you back?"

    hide aiden_camp
    hide aiden wink1
    show aiden2_camp at left2
    show aiden2 compassion2 at left2
    voice audio.aiden_v_impressed3c
    a "Oh?! W-W-Wait! Hahaha! I can’t believe my little chef is getting butterflies in his stomach!"

    voice audio.aiden_v_conjunction1a
    a "So who’s the lucky guy?!"

    show hiro2 shy1 at right2
    voice audio.hiro_v_shush2b
    hi "Ssh! Keep it down, bro! Someone might hear you! This is top secret!!!"

    hide aiden2_camp
    hide aiden2 compassion2
    show aiden_camp at left2
    show aiden grin1 at left2
    voice audio.aiden_v_laugh1
    a "Hehe! You’ve talked to the right person! "

    voice audio.aiden_v_atyourservice1
    a "Your Bro-Aiden here is quite the charmer where he comes from, if I do say so myself!"

    show aiden thinking1 at left2
    voice audio.aiden_v_conjunction1a
    a "About your question… There’s just no single answer to know if someone really likes you or not! You can never read what’s on another person’s mind!"
    a "Waiting and assuming things won’t get you anywhere either!"

    show aiden talking6 at left2
    voice audio.aiden_v_thinking1
    a "So I say…"

    show aiden wink1 at left2
    voice audio.aiden_v_needtodo2
    a "Man up and ask Keitaro himself! That’s the only way you’ll know if he likes you back!"

    hide hiro2_camp
    hide hiro2 shy1
    show hiro_camp_blush1 at right2
    show hiro panic1 at right2
    voice audio.hiro_v_panic1
    hi "What?! H-How did you know it was Keitaro?!"

    hide aiden_camp
    hide aiden wink1
    show aiden2_camp at left2
    show aiden2 whistle3 at left2
    voice audio.aiden_v_oops1e
    a "Whoops."

    show hiro shy2 at right2
    voice audio.hiro_v_hey2
    hi "That’s like my deepest secret, bro! I’ve never told anyone about that! Are you a psychic?!"

    show aiden2 confused2 at left2
    voice audio.aiden_v_confused1a
    a "Eh? Was it really a secret? Then you’re not very good at hiding things."
    a "It’s actually super obvious! I bet everyone knows about it already too!"

    hide hiro_camp_blush1
    hide hiro shy2
    show hiro2_camp_blush2 at right2
    show hiro2 panic2 at right2
    voice audio.hiro_v_panic3
    hi "What?! Really?! That’s not fair!"

    show hiro2 shy2 at right2
    voice audio.hiro_v_wait1
    hi "W-Wait a minute..! Even Keitaro knows about it?"

    show aiden2 confused3 at left2
    voice audio.aiden_v_conjunction2b
    a "Well… I can’t exactly say that… Unlike you, Keitaro is pretty good at keeping his feelings to himself."

    hide aiden2_camp
    hide aiden2 confused3
    show aiden_camp at left2
    show aiden talking2 at left2
    a "That’s why my advice for you is to ask him directly yourself!"

    $ shuffle_menu()
    $ working = False
    menu:
        a "That’s why my advice for you is to ask him directly yourself!{fast}"
        "I can't do that!":
            $ working = True
            $ score_hiro -= 1
            hide hiro2_camp_blush2
            hide hiro2 shy2
            show hiro_camp_blush1 at right2
            show hiro pain3 at right2
            voice audio.hiro_v_disagree1
            hi "I can’t do that..!"

            show aiden talking4 at left2
            voice audio.aiden_v_thinking1
            a "Then you shouldn’t expect anything from him if you won’t take action."

            hide hiro_camp_blush1
            hide hiro pain3
            show hiro2_camp at right2
            show hiro2 sad3 at right2
            hi "..."
        "Maybe you're right...":
            $ working = True
            hide hiro2_camp_blush2
            hide hiro2 shy2
            show hiro2_camp at right2
            show hiro2 sad3 at right2
            hi "..."
        "That's the hardest part.":
            $ working = True
            $ score_hiro +=1
            hide hiro2_camp_blush2
            hide hiro2 shy2
            show hiro2_camp at right2
            show hiro2 sad2 at right2
            voice audio.hiro_v_but1a
            hi "That’s the hardest part, Bro-Aiden…"

            show aiden talking4 at left2
            voice audio.aiden_v_compassion3a
            a "Life really is like that, bro! It’s never easy to get the things that you want!"
        "No way!":
            $ working = True
            $ score_hiro -=1
            hide hiro2_camp_blush2
            hide hiro2 shy2
            show hiro_camp_blush2 at right2
            show hiro pain3 at right2
            voice audio.hiro_v_disagree1
            hi "No way! You know I won’t be able to say that..!"

            show aiden talking4 at left2
            voice audio.aiden_v_thinking1
            a "Then you shouldn’t expect anything from him if you won’t take action."

            hide hiro_camp_blush2
            hide hiro pain3
            show hiro2_camp at right2
            show hiro2 sad3 at right2
            hi "..."
    show hiro2 sigh2 at right2
    voice audio.hiro_v_sigh1
    hi "*sigh*"

    show hiro2 sad1 at right2
    voice audio.hiro_v_thinking3a
    hi "Maybe you’re right, Bro-Aiden."

    hide hiro2_camp
    hide hiro2 sad1
    show hiro_camp at right2
    show hiro pout1 at right2
    voice audio.hiro_v_confident2
    hi "I guess I should really just step up my game!"

    show aiden laugh1 at left2
    voice audio.aiden_v_laugh1
    a "Haha! Now that’s the Hiro I know!"

    show aiden wink3 at left2
    voice audio.aiden_v_idea1
    a "Hey! I’ve got some potato chips here to cheer you up!"

    show hiro compassion1 at right2
    voice audio.hiro_v_amazed2
    hi "Wah! Thank you, bro!"

    show aiden pout1 at left2
    voice audio.aiden_v_scheming2
    a "Just don’t tell Yoshi I also brought junk food, okay?"

    show yoshinori_camp2 at p4_4
    show yoshinori normal1 at p4_4
    with dissolve

    show hiro awkward2 at right2
    voice audio.yoshinori_v_aiden1
    yo "Aiden."

    show aiden panic2 at left2
    voice audio.aiden_v_surprised4a
    a "Wah! Yoshi?!"

    show yoshinori talking1 at p4_4
    voice audio.aiden_v_request1
    yo "We’ve almost arrived at the fields. We’ll take a break there, so get the snacks ready for the campers."

    hide aiden_camp
    hide aiden panic2
    show aiden2_camp at left2
    show aiden2 shy4 at left2
    show aiden_sweat2 at left2
    voice audio.aiden_v_agree2b
    a "Got it, Yoshi!"

    hide yoshinori_camp2
    hide yoshinori talking1
    show aiden2 sigh2 at left2
    voice audio.aiden_v_relief1
    a "Whew... I’m glad he didn’t notice."

    show hiro surprised1 at right2
    voice audio.hiro_v_surprised1a
    hi "Oh, I just remembered! I wanted to make a sandwich for Keitaro..!"

    voice audio.hiro_v_thinking3a
    hi "Did you happen to bring some bread with you, Bro-Aiden?"

    hide aiden2_camp
    hide aiden2 sigh2
    hide aiden_sweat2
    show aiden_camp at left2
    show aiden talking1 at left2
    voice audio.aiden_v_agree1a
    a "Ah, of course! I have some chicken spread here too!"

    show hiro amazed1 at right2
    voice audio.hiro_v_celebrate2
    hi "That’s great! I’m sure Keitaro will love this! I’m really gonna impress him this time! "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    k "{i}After passing through the forest, the team reached the open fields where the scoutmasters decided to give everyone a break from hiking.{/i}"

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

    show hiro_camp at left2
    show hiro normal2 at left2
    show keitaro_camp_camera at right2
    show keitaro relief3 at right2
    voice audio.keitaro_v_inhale1b
    k "*inhales deeply*"

    show keitaro relief4 at right2
    voice audio.keitaro_v_exhale1b
    k "Ahhh!"
    k "The breeze here is so fresh!"

    show hiro compassion2 at left2
    voice audio.hiro_v_relief7b1
    hi "Feels good to take a break from all the walking, huh?"

    voice audio.hiro_v_hungry3
    hi "How about we have some snacks?"

    hide keitaro_camp_camera
    hide keitaro relief4
    show keitaro2_camp_camera at right2
    show keitaro2 confused2 at right2
    voice audio.keitaro_v_thinking2
    k "Umm… I guess that’s fine! Though I want to have a drink first!"

    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at right2
    show keitaro compassion2 at right2
    k "All that walking sure made me feel thirsty!"

    hide hiro_camp
    hide hiro compassion2
    show hiro2_camp at left2
    show hiro2 shy1 at left2
    voice audio.hiro_v_well1
    hi "You have to try this first! I made you a sandwi-"

    show hiro2_camp at left
    show hiro2 shy1 at left
    show keitaro_camp_camera at center
    show keitaro compassion2 at center
    with move

    show natsumi_camp at right
    show natsumi talking1 at right
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Hello there, you two!"
    n "I’ve brought some ice-cold water!"

    voice audio.natsumi_v_keitaro3
    n "Here’s one for you, Keitaro!"

    show keitaro talking1 at center
    voice audio.keitaro_v_gratitude2
    k "Oh thank you, Natsumi! This is just what I needed!"

    voice audio.natsumi_v_hiro2
    n "And here’s one for you too, Hi-"

    hide hiro2_camp
    hide hiro2 shy1
    show hiro_camp at left
    show hiro pout4 at left
    voice audio.hiro_v_nah1
    hi "No thanks. I’m fine."

    show natsumi awkward1 at right
    voice audio.natsumi_v_surprised4a
    n "Umm... Okay!"
    n "I’ll just go get some more bottled water for the other campers!"

    show keitaro smile1 at center
    voice audio.keitaro_v_natsumi1
    k "Let me help you, Natsumi!"

    show natsumi smile1 at right
    voice audio.natsumi_v_happy2a
    n "Sure thing, Keitaro!"

    show keitaro talking1 at center
    voice audio.keitaro_v_hiro1
    k "Hiro! I’ll go and help Natsumi out! Wanna tag along?"

    show hiro annoyed1 at left
    voice audio.hiro_v_nah2
    hi "I’m good here. My feet are feeling kinda numb."

    show keitaro grin1 at center
    voice audio.keitaro_v_sure1
    k "Okay! Take a good rest there! We’ll be right back!"

    hide keitaro_camp_camera
    hide keitaro grin1
    hide natsumi_camp
    hide natsumi smile1
    with dissolve

    show hiro_camp at center
    show hiro shy2 at center
    with move

    hide hiro_camp
    hide hiro shy2
    show hiro2_camp at center
    show hiro2 serious1 at center
    hi "..."

    show hiro2 sigh3 at center
    voice audio.hiro_v_sigh1
    hi "*sigh* Not again…"

    show hiro2_camp at right2
    show hiro2 sigh3 at right2
    with move

    show yoichi_camp at left2
    show yoichi talking2 at left2
    with dissolve

    voice audio.yoichi_v_hiro3
    yi "Hey, Torch-head!"

    show hiro2 annoyed2 at right2
    hi "What, Wolfboy?"

    hide yoichi_camp
    hide yoichi talking2
    show yoichi2_camp at left2
    show yoichi2 grin1 at left2
    voice audio.yoichi_v_soo1b
    yi "Hehe… I’ve been watching you closely since we left camp this morning."

    hide yoichi2_camp
    hide yoichi2 grin1
    show yoichi_camp at left2
    show yoichi playful3 at left2
    yi "You jealous because Keitaro is spending more time with Natsumi than you?"

    $ working = False
    $ shuffle_menu()
    menu:
        yi "You jealous because Keitaro is spending more time with Natsumi than you?{fast}"
        "Why would I be jealous?":
            $ working = True
            $ score_hiro -= 1
            hide hiro2_camp
            hide hiro2 annoyed2
            show hiro_camp at right2
            show hiro angry1 at right2
            voice audio.hiro_v_panic3
            hi "Why would I be jealous?!"
            hi "You don’t know what you’re talking about!"

            hide yoichi_camp
            hide yoichi playful3
            show yoichi2_camp at left2
            show yoichi2 thinking2 at left2
            voice audio.yoichi_v_hah1
            yi "Of course I do! You’re not fooling anybody!"
        "Of course not!":
            $ working = True
            $ score_hiro -= 1
            hide hiro2_camp
            hide hiro2 annoyed2
            show hiro_camp at right2
            show hiro angry3 at right2
            voice audio.hiro_v_panic3
            hi "Of course not!"

            hide yoichi_camp
            hide yoichi playful3
            show yoichi2_camp at left2
            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_annoyed1
            yi "Yeah, right!"
        "It's none of your business!":
            $ working = True
            $ score_hiro += 1
            $ working = True
            hide hiro2_camp
            hide hiro2 annoyed2
            show hiro_camp at right2
            show hiro angry1 at right2
            voice audio.hiro_v_ugh2
            hi "Whatever, Wolfboy! This is none of your business."

            hide yoichi_camp
            hide yoichi playful3
            show yoichi2_camp at left2
            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_annoyed1
            yi "IT IS MY BUSINESS."
        "So what if I'm jealous?":
            $ working = True
            $ score_hiro += 2
            hide hiro2_camp
            hide hiro2 annoyed2
            show hiro_camp at right2
            show hiro angry1 at right2
            voice audio.hiro_v_ugh1
            hi "S-So what if I’m jealous!"

            voice audio.yoichi_v_hah2
            yi "Hah! I knew it!"

    voice audio.yoichi_v_conjunction1a1
    yi "Like I said, I've been keeping my eye on you two lame-o's now."
    yi "I don't want you two ruining the good mood of the trip with your bickering!"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at left2
    show yoichi2 confused1 at left2
    voice audio.yoichi_v_unimpressed1
    yi "What do you even see in him? He doesn’t notice you as much as you do him."

    show hiro annoyed3 at right2
    voice audio.hiro_v_hmph2
    hi "Pfft. Since when did you start caring about the both of us?"

    hide yoichi2_camp
    hide yoichi2 confused1
    show yoichi_camp at left2
    show yoichi annoyed1 at left2
    voice audio.yoichi_v_whatever3
    yi "Alright, fine! I won’t give you any advice anymore!"

    voice audio.yoichi_v_apology2
    yi "Don’t come crying to me once you realize that you're just wasting your time!"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at left2
    show yoichi2 annoyed2 at left2
    yi "And could you please quit being such a brat all the time?! It's getting annoying."

    hide yoichi2_camp
    hide yoichi2 annoyed2
    with dissolve

    show hiro_camp at center
    show hiro pout2 at center
    with move

    voice audio.hiro_v_annoyed4
    hi "Hmph… What was that all about..?"

    show hiro pain3 at center
    voice audio.hiro_v_angry3
    hi "Grr!!! This is so frustrating!"
    hi "I totally lost my chance to give this sandwich I made to Keitaro…"

    hide hiro_camp
    hide hiro pain3
    show hiro2_camp at center
    show hiro2 sigh2 at center
    voice audio.hiro_v_sad1
    hi "I can’t even get a chance to have Keitaro all to myself!"

    voice audio.hiro_v_sigh1
    hi "Bro-Aiden would be so disappointed with me…"

    show hiro2_camp at right2
    show hiro2 sigh2 at right2
    with move

    show hunter_camp_cap at left2
    show hunter surprised1 at left2
    with dissolve

    hide hiro2_camp
    hide hiro2 sigh2
    show hiro_camp at right2
    show hiro normal2 at right2
    voice audio.hunter_v_hiro1
    hu "Ah, Hiro! There you are!"

    voice audio.hunter_v_request1
    hu "The scoutmasters are calling us to assemble now. I think we’re going to resume the hike soon!"

    hide hiro_camp
    hide hiro sigh3
    show hiro2_camp at right2
    show hiro2 sad1 at right2
    voice audio.hiro_v_sigh3a
    hi "Okay… I’m coming…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    k "{i}After another hour of walking, the group finally arrived at the destination.{/i}"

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

    show hiro_swim at left2
    show hiro normal1 at left2
    show keitaro_swim at right2
    show keitaro normal1 at right2
    voice audio.keitaro_v_happy1
    k "I’m ready to swim!"

    show hiro confused1 at left2
    voice audio.hiro_v_hey2
    hi "I guess we’re the first ones to get changed, huh?"

    hide keitaro_swim
    hide keitaro normal1
    show keitaro2_swim at right2
    show keitaro2 confused1 at right2
    voice audio.keitaro_v_thinking4a
    k "Oh yeah. I wonder what’s taking the others so long."

    show hiro pout1 at left2
    hi "{i}(Ah! This is my chance! It’s just me and Keitaro right now!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "{i}(Ah! This is my chance! It’s just me and Keitaro right now!){fast}{/i}"
        "You're still cute as ever.":
            $ working = True
            $ score_hiro +=2
            hide hiro_swim
            hide hiro pout1
            show hiro_swim_blush1 at left2
            show hiro kiss1 at left2
            voice audio.hiro_v_laugh2
            hi "You’re still cute as ever, Keitaro"

            hide keitaro2_swim
            hide keitaro2 confused1
            show keitaro_swim_blush1 at right2
            show keitaro shy1 at right2
            voice audio.keitaro_v_confused2
            k "W-Why did you say that all of a sudden, Hiro?"

            voice audio.hiro_v_thinking3a
            hi "You know I always say whatever’s on my mind!"

            show hiro laugh1 at left2
            voice audio.hiro_v_conjunction2a
            hi "I couldn’t help checking out your butt! So I just had to tell you how cute you are!"
            hi "And I just noticed that you’re wearing the same old swim shorts and goggles from when we were kids!"

            hide hiro_swim_blush1
            hide hiro laugh1
            show hiro_swim at left2
            show hiro talking2 at left2
            voice audio.hiro_v_laugh2
            hi "They still look as cute on you as they did back then!"

            hide keitaro_swim_blush1
            hide keitaro shy1
            show keitaro_swim at right2
            show keitaro laugh2 at right2
            voice audio.keitaro_v_laugh2
            k "Hahaha!"

            hide hiro_swim
            hide hiro talking2
            show hiro2_swim at left2
            show hiro2 confused1 at left2
            voice audio.hiro_v_question5
            hi "W-What? Did I say something funny?"

            hide keitaro_swim
            hide keitaro laugh1
            show keitaro2_swim at right2
            show keitaro2 playful1 at right2
            voice audio.keitaro_v_laugh4
            k "For a moment you really sounded like a pervert!"

            show hiro2 shy2 at left2
            voice audio.hiro_v_hey2
            hi "H-Hey!"

            hide keitaro2_swim
            hide keitaro2 playful1
            show keitaro_swim at right2
            show keitaro smile1 at right2
            voice audio.keitaro_v_dontworry1
            k "Not that it’s a bad thing though! "
            k "I actually think you’re pretty cute in your swimwear too!"
        "You've grown up a lot!":
            $ working = True
            $ score_hiro += 1
            show hiro amazed1 at left2
            voice audio.hiro_v_thinking3a
            hi "I just noticed… You’ve grown quite a lot, Keitaro!"

            show keitaro2 confused2 at right2
            voice audio.keitaro_v_doubt1
            k "Oh? Really?"

            show hiro laugh1 at left2
            voice audio.hiro_v_agree4c
            hi "Yeah! Look at your body now! "
            hi "It’s so much better now compared to your skinny body back then!"

            show keitaro2 confused1 at right2
            voice audio.keitaro_v_unsure4b
            k "Are you sure? I’m still wearing my old swim shorts and goggles."
            k "They still fit me fine, so I thought I might not have changed at all."

            show hiro talking2 at left2
            voice audio.hiro_v_agree4c
            hi "Oh yeah! No wonder they looked so familiar!"
        "Have you been working out?":
            $ working = True
            hide hiro_swim
            hide hiro pout1
            show hiro2_swim at left2
            show hiro2 confused1 at left2
            voice audio.hiro_v_thinking3a
            hi "Have you been working out, Keitaro?"

            show keitaro2 confused1 at right2
            voice audio.keitaro_v_surprised6
            k "What?"
            k "Where did that come from, Hiro?"

            show hiro2 pain1 at left2
            hi "{i}(Way to go, Hiro! What an awkward thing to say in this conversation!){/i}"

            show hiro_sweat2 at left2
            show hiro2 awkward3 at left2
            voice audio.hiro_v_laugh2
            hi "Ahehe… It’s just that I’m only seeing now how much you’ve grown up, Keitaro!"

            hide hiro_sweat2
            hide hiro2 awkwared3
            hide hiro2_swim
            show hiro_swim at left2
            show hiro grin2 at left2
            hi "Your body looks a lot more macho now!"

            show keitaro2 confused2 at right2
            voice audio.keitaro_v_question4
            k "W-What? I’m not really working out…"

            show keitaro2 compassion2 at right2
            k "But, Thanks… I guess?"
        "Surprise butt-grab!":
            $ working = True
            $ score_hiro -=1
            show hiro_swim at center
            show hiro kiss1 at center
            with move
            voice audio.hiro_v_playful1a
            hi "Surprise butt-grab!"

            hide keitaro2_swim
            hide keitaro2 confused1
            show keitaro_swim_blush1 at right2
            show keitaro panic1 at right2
            voice audio.keitaro_v_surprised1b
            k "WAH!" with vpunch

            hide keitaro_swim_blush1
            hide keitaro panic1
            show keitaro2_swim_blush1 at right2
            show keitaro2 shy1 at right2
            voice audio.keitaro_v_hiro4
            k "H-Hiro..! What was that for..?!"

            show hiro_swim at left2
            show hiro laugh2 at left2
            with move

            voice audio.hiro_v_laugh2
            hi "Haha! I’m just playing around!"
            hi "It’s so rare to go on trips like this with you!"

            hide keitaro2_swim_blush1
            hide keitaro2 shy2
            show keitaro2_swim at right2
            show keitaro2 compassion2 at right2
            voice audio.keitaro_v_well2
            k "Well… Y-You’re right… "

            show keitaro2 sad3 at right2
            voice audio.keitaro_v_sigh5
            k "But groping my butt wasn’t really necessary."

            hide hiro_swim
            hide hiro laugh2
            show hiro2_swim at left2
            show hiro2 worry1 at left2
            voice audio.hiro_v_sad2
            hi "Aww, come on! You’re making me sound like I’m some kind of a pervert!"
    hide keitaro2_swim
    hide keitaro2 sad3
    hide keitaro2 confused2
    hide keitaro2 confused1
    show keitaro_swim at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction1c
    k "Anyway, it’s been so long since we last went to the beach, huh?"

    hide hiro2_swim
    hide hiro2 worry1
    hide hiro2 shy2
    show hiro_swim at left2
    show hiro talking2 at left2
    voice audio.hiro_v_agree2f
    hi "Yeah! I really miss those times!"

    voice audio.hiro_v_idea3
    hi "Hey! How about we go ahead and take a dip now?"

    hide keitaro_swim
    hide keitaro talking1
    show keitaro2_swim at right2
    show keitaro2 confused1 at right2
    voice audio.keitaro_v_thinking4a
    k "We’re not gonna wait for everyone else?"

    show hiro laugh3 at left2
    voice audio.hiro_v_rush3
    hi "I’m sure they’ll catch up! Come on!"

    show hiro_swim at p4_1
    show hiro surprised2 at p4_1
    show keitaro2_swim at p4_2
    show keitaro2 normal1 at p4_2
    with move

    show natsumi_swim at p4_3
    show natsumi normal1 at p4_3
    show hunter_swim at p4_4
    show hunter smile1 at p4_4
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Hey there! You guys ready to swim?"

    hide keitaro2_swim
    hide keitaro2 surprised1
    show keitaro_swim at p4_2
    show keitaro normal1 at p4_2
    voice audio.keitaro_v_surprised11
    k "Oh! Natsumi! Hunter!"

    show hunter compassion2 at p4_4
    voice audio.hunter_v_apology5
    hu "I’m sorry we took so long. I had to put on some sunscreen before swimming."

    show keitaro amazed1 at p4_2
    voice audio.keitaro_v_conjunction1a
    k "Wow, Natsumi! You look like a pro swimmer in those jammers! Even your goggles look super cool!"

    hide natsumi_swim
    hide natsumi normal1
    show natsumi2_swim at p4_3
    show natsumi2 thinking1 at p4_3
    voice audio.natsumi_v_surprised2
    n "Oh this? It’s because I’m a member of the swim team back in my school!"

    hide natsumi2_swim
    hide natsumi2 thinking1
    show natsumi_swim at p4_3
    show natsumi grin1 at p4_3
    n "My big brother and I always join local competitions!"

    show hiro pout2 at p4_1
    voice audio.keitaro_v_amazed2
    k "That’s so cool!!!"

    hi "{i}(Hmph! Why is Natsumi always showing off in front of Keitaro? He's always trying to impress him with all of his skills!){/i}"
    hi "{i}(I get the feeling that he's intentionally trying to get between me and Keitaro.){/i}"
    hi "{i}(Is he trying to take him away from me?){/i}"

    hide keitaro_swim
    hide keitaro amazed1
    show keitaro2_swim at p4_2
    show keitaro2 confused2 at p4_2
    voice audio.keitaro_v_hiro9
    k "Hiro?"

    show hiro surprised2 at p4_1
    voice audio.hiro_v_question5
    hi "W-Wha? What?"

    hide keitaro2_swim
    hide keitaro2 confused2
    show keitaro_swim at p4_2
    show keitaro talking1 at p4_2
    voice audio.keitaro_v_surprised3
    k "Natsumi was offering to give us some swimming lessons! Maybe you should take some since you don’t know how to swim, right?"

    show hiro pout1 at p4_1
    voice audio.hiro_v_hey2
    hi "Hey! I know how to swim too, Keitaro! "

    show hiro_swim at p5_1
    show hiro pout1 at p5_1
    show keitaro_swim at p5_2
    show keitaro talking1 at p5_2
    show natsumi_swim at p5_4
    show natsumi grin1 at p5_4
    show hunter_swim at p5_5
    show hunter compassion2 at p5_5
    with move

    show yoichi_swim at p5_3
    show yoichi talking2 at p5_3
    with dissolve

    voice audio.yoichi_v_lame1
    yi "Hah! You guys are all lame! You all look like malnourished stick people!"

    show yoichi confident2 at p5_3
    voice audio.yoichi_v_confident3
    yi "Feast your eyes on my awesome bod!"

    show keitaro excited1 at p5_2
    voice audio.keitaro_v_amazed2
    k "W-Wow..! Y-Yoichi…! You’re so muscular! You look so hot in your swimwear!"
    k "A-Are those abs real? "

    show hiro angry3 at p5_1
    voice audio.hiro_v_hey2
    hi "H-Hey, Wolfboy! Stop being such a showoff!"

    show yoichi playful1 at p5_3
    voice audio.yoichi_v_hehe3
    yi "It’s not my fault that Keitaro thinks I look ‘HOT’! Hehehe!"

    show hiro pout2 at p5_1
    voice audio.hiro_v_angry3
    hi "{i}(Why didn’t Keitaro show that kind of reaction with me? Doesn’t he think I look hot in my swimsuit?){/i}"

    show hiro tired2 at p5_1
    hi "{i}(I should stop thinking like this though, before anyone notices that I’m spacing out…){/i}"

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
    yi "Hmph! More like a sissy mermaid! He’s not that cool!"
    yi "If he’s so cool, then why did he lose at the swimming competition to that Tech Geek?!"

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_unsure2
    n "Seto already had a huge lead back at the sportsfest… And I guess I’m a lot faster when swimming in open water."

    show hunter compassion1 at p5_4
    voice audio.hunter_v_conjunction2c
    hu "I want to learn how to swim too…"

    show keitaro excited2 at p5_5
    voice audio.keitaro_v_surprised11
    k "Oh! me too, Natsumi! Teach us how to swim like that!"

    show natsumi grin1 at p5_3
    voice audio.natsumi_v_comeon3
    n "Sure! Come over here, Keitaro!"

    show keitaro_swim at p5_4
    show keitaro normal1 at p5_4
    show hunter_swim at p5_5
    show hunter compassion1 at p5_5
    with move

    show natsumi talking1 at p5_3
    show hiro surprised2 at p5_1
    voice audio.natsumi_v_thinking3a
    n "Position your arms like this…"

    show hiro shy3 at p5_1
    n "And for your lower body, remember to take the force from your thighs rather from your legs. Then let your legs and feet flow along with the water!"

    show hiro shy2 at p5_1
    n "Closing the fingers on your hands and feet will help you push the water better! It’s just like having flippers!"

    show hiro sigh2 at p5_1
    show natsumi laugh3 at p5_3
    voice audio.natsumi_v_encourage1
    n "The key to swimming efficiently is to maximize the distance you travel with minimum effort exerted!"

    show hiro pout3 at p5_1
    hi "..."

    hide hiro_swim
    hide hiro pout3
    with dissolve

    show yoichi_swim at p4_1
    show yoichi tired1 at p4_1
    show natsumi_swim at p4_2
    show natsumi laugh3 at p4_2
    show keitaro_swim at p4_3
    show keitaro talking2 at p4_3
    show hunter_swim at p4_4
    show hunter compassion1 at p4_4
    with move

    voice audio.keitaro_v_oh8
    k "Ohh! I was doing it wrong all along...!"

    hide hunter_swim
    hide hunter compassion1
    show hunter2_swim at p4_4
    show hunter2 worry2 at p4_4
    voice audio.hunter_v_doubt3
    hu "Umm, everyone… I don’t know why, but Hiro walked away just now."

    hide natsumi_swim
    hide natsumi laugh3
    show natsumi2_swim at p4_2
    show natsumi2 thinking1 at p4_2
    voice audio.natsumi_v_confused1b
    n "Huh? That’s odd. Maybe he’s not feeling well."

    show hunter2 thinking1 at p4_4
    voice audio.hunter_v_thinking1
    hu "Come to think of it. He wasn’t speaking that much earlier."

    voice audio.natsumi_v_agree3a
    n "Yeah. Hiro’s usually the most cheerful among all of us."

    hide yoichi_swim
    hide yoichi tired1
    show yoichi2_swim at p4_1
    show yoichi2 awkward2 at p4_1
    voice audio.yoichi_v_whatever2
    yi "Just ignore him! He’s probably just jealous or something!"

    show hunter2 worry2 at p4_4
    voice audio.hunter_v_keitaro2
    hu "Keitaro…? Do you know what’s going on with Hiro?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "Keitaro…? Do you know what’s going on with Hiro?{fast}"
        "Jealous? Of course not!":
            $ working = True
            $ score_hiro -= 1
            hide keitaro_swim
            hide keitaro talking2
            show keitaro2_swim at p4_3
            show keitaro2 confused2 at p4_3
            voice audio.keitaro_v_question5
            k "No, he’s not! We’re all having fun here right?"
            k "And why would he even be jealous?"

            show yoichi2 tired2 at p4_1
            voice audio.yoichi_v_annoyed5b1
            yi "Ugh! Are you seriously this dense?!"

            show natsumi2 sad2 at p4_2
            voice audio.natsumi_v_keitaro5
            n "Keitaro, I really think you should check up on him just to be sure."

            show keitaro2 awkward1 at p4_3
            voice audio.keitaro_v_agree4a
            k "I guess you’re right, Natsumi."
        "I really don't know...":
            $ working = True
            hide keitaro_swim
            hide keitaro talking2
            show keitaro2_swim at p4_3
            show keitaro2 thinking1 at p4_3
            voice audio.keitaro_v_thinking5a
            k "Hmm… I honestly have no idea what’s going on with him."

            show yoichi2 tired2 at p4_1
            voice audio.yoichi_v_annoyed5b1
            yi "Ugh! Are you seriously this dense?!"

            show natsumi2 sad2 at p4_2
            voice audio.natsumi_v_keitaro5
            n "Keitaro, I really think you should check up on him just to be sure."

            show keitaro2 awkward1 at p4_3
            voice audio.keitaro_v_agree4a
            k "I guess you’re right, Natsumi."
        "He's probably feeling tired.":
            $ working = True
            $ score_hiro += 1
            hide keitaro_swim
            hide keitaro talking2
            show keitaro2_swim at p4_3
            show keitaro2 thinking1 at p4_3
            voice audio.keitaro_v_thinking5a
            k "Hmm… He’s probably just feeling tired and went to get something to eat."

            show natsumi2 sad2 at p4_2
            voice audio.natsumi_v_keitaro5
            n "Either way, I really think you should check up on him just to be sure."

            show keitaro2 awkward1 at p4_3
            voice audio.keitaro_v_agree4a
            k "I guess you’re right, Natsumi."
        "Something feels off...":
            $ working = True
            $ score_hiro += 1
            hide keitaro_swim
            hide keitaro talking2
            show keitaro2_swim at p4_3
            show keitaro2 sad1 at p4_3
            voice audio.keitaro_v_thinking5a
            k "Hmm... I’m not sure what it is, but you guys may be right..."
            k "Something did feel off with him today…"

            hide keitaro2_swim
            hide keitaro2 sad1
            show keitaro_swim at p4_3
            show keitaro talking2 at p4_3
            voice audio.keitaro_v_sigh5
            k "I’ll go check up on him and ask him what’s wrong."
    hide keitaro2_swim
    hide keitaro2 thinking1
    hide keitaro2 confused2
    show keitaro_swim at p4_3
    show keitaro talking2 at p4_3
    voice audio.keitaro_v_goodbye3
    k "I’ll be back soon, everyone!"

    hide keitaro_swim
    hide keitaro talking2
    with dissolve

    show yoichi2 awkward2 at p4_1
    voice audio.yoichi_v_annoyed4
    yi "Tch… So stupid…"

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
    play music autumn_racoon_slow loop
    play bgsound sfxloop_wavesday loop

    show keitaro_swim at left
    show keitaro talking2 at left
    show hiro2_swim at right
    show hiro2 pout2 at right
    k "{i}(Ah… There he is…){/i}"

    show keitaro_swim at left2
    show keitaro talking2 at left2
    show hiro2_swim at right2
    show hiro2 angry6 at right2
    with move
    voice audio.keitaro_vsh2_line1
    k "Hiro!"

    show hiro2 sad4 at right2
    voice audio.hiro_vsh2_line1
    hi "Oh… Keitaro..."

    show keitaro sad1 at left2
    k "{i}(He obviously looks upset… What should I say to him?){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(He obviously looks upset… What should I say to him?){fast}{/i}"
        "Why are you sulking here?":
            $ score_hiro -= 2
            $ working = True
            show keitaro sad2 at left2
            voice audio.keitaro_vsh2_line2a1
            k "Why are you sulking over here, Hiro?"

            voice audio.keitaro_vsh2_line2a2
            k "Everyone else was worrying about you."
        "What's going on with you?":
            $ working = True
            $ score_hiro -= 1
            show keitaro sad2 at left2
            voice audio.keitaro_vsh2_line2b1
            k "What’s going on with you, Hiro?"
            voice audio.keitaro_vsh2_line2b2
            k "You just suddenly walked out while everyone was having fun."
        "Are you okay?":
            $ score_hiro += 1
            $ working = True
            show keitaro sad2 at left2
            voice audio.keitaro_vsh2_line2c1
            k "Are you okay, Hiro? You look upset…"
            voice audio.keitaro_vsh2_line2c2
            k "Is it okay if you tell me what happened?"
        "I'm sorry.":
            $ score_hiro += 2
            $ working = True
            show keitaro sad2 at left2
            voice audio.keitaro_vsh2_line2d1
            k "I’m sorry, Hiro. I must’ve done something to upset you…"

            show hiro2 sad2 at right2
            voice audio.hiro_vsh2_line2
            hi "Eh? Why are you suddenly apologizing?"

            voice audio.keitaro_vsh2_line2d2
            k "Well… Even though I’m not sure why, I really think you’re sad because of something I did."
            voice audio.keitaro_vsh2_line2d3
            k "Is it okay if you tell me what happened?"

    show hiro2 sad3 at right2
    voice audio.hiro_vsh2_line3
    hi "Keitaro..."
    voice audio.hiro_vsh2_line4
    hi "It's just..."

    show hiro2 sad5 at right2
    voice audio.hiro_vsh2_line5
    hi "I can’t stand seeing everyone flock to you like that."
    voice audio.hiro_vsh2_line6
    hi "…To the point that you stop noticing me at all."

    hide keitaro_swim
    hide keitaro sad2
    show keitaro2_swim at left2
    show keitaro2 sad4 at left2
    voice audio.keitaro_vsh2_line3
    k "Hiro, I didn’t mean to ignore you…"

    show hiro2 sad4 at right2
    voice audio.hiro_vsh2_line7
    hi "I know… It’s just I really feel bothered whenever I see you having fun without me."

    show hiro2 sigh2 at right2
    voice audio.hiro_vsh2_line8
    hi "And seeing you compliment other people like that… It makes me feel like I’m not that special to you…"

    show keitaro2 worry1 at left2
    voice audio.keitaro_vsh2_line4
    k "Hiro, please don’t think that way...!"

    show hiro2 sad6 at right2
    voice audio.hiro_vsh2_line9
    hi "I can’t help it! You were so nice, even to that bully Taiga! "

    voice audio.keitaro_vsh2_line5
    k "A-Are you… jealous, Hiro?"

    show hiro2 annoyed4 at right2
    voice audio.hiro_vsh2_line10
    hi "I… I just don’t think it’s fair that they get to be as close to you as we are to each other!"

    show keitaro2 sad1 at left2
    voice audio.keitaro_vsh2_line6
    k "Hiro..."

    show hiro2 compassion1 at right2
    voice audio.hiro_vsh2_line11
    hi "But I’m happy that you followed me all the way here, Keitaro!"

    show hiro2 compassion2 at right2
    voice audio.hiro_vsh2_line12
    hi "Hehehe, that means you really care about how I feel, right?!"

    hide keitaro2_swim
    hide keitaro2 sad1
    show keitaro_swim at left2
    show keitaro worry3 at left2
    voice audio.keitaro_vsh2_line7
    k "Of course I do, Hiro! You know I can’t leave you all upset like that!"

    show keitaro smile1 at left2
    voice audio.keitaro_vsh2_line8
    k "You’re my best friend after all! "

    show hiro2 pout2 at right2
    voice audio.hiro_vsh2_line13
    hi "Hmph! That again!"

    hide keitaro_swim
    hide keitaro smile1
    show keitaro2_swim at left2
    show keitaro2 confused2 at left2
    voice audio.keitaro_vsh2_line9
    k "E-Eh...? What?"

    show hiro2 shy1 at right2
    voice audio.hiro_vsh2_line14
    hi "Keitaro…"

    hide hiro2_swim
    hide hiro2 shy1
    show hiro2_swim_blush1 at right2
    show hiro2 angry1 at right2
    voice audio.hiro_vsh2_line15
    hi "I want us to be more than just friends!"

    show keitaro2 awkward1 at left2
    voice audio.keitaro_vsh2_line10
    k "What do you mean…?"

    hide hiro2_swim_blush1
    hide hiro2 angry1
    show hiro2_swim at right2
    show hiro2 sigh3 at right2
    voice audio.hiro_vsh2_line16
    hi "*sigh* Are you for real…?"

    hide hiro2_swim
    hide hiro2 sigh3
    show hiro_swim at right2
    show hiro pain2 at right2
    voice audio.hiro_vsh2_line17
    hi "You are so dense, Keitaro! You're like the main character of a generic anime!"

    show keitaro2 panic1 at left2
    voice audio.keitaro_vsh2_line11
    k "A-Ah..! Hiro, please don’t get mad at me!"

    show keitaro2 sigh4 at left2
    voice audio.keitaro_vsh2_line12
    k "I really just don’t know what you mean…"

    hide hiro_swim
    hide hiro pain2
    show hiro2_swim at right2
    show hiro2 tired2 at right2
    voice audio.hiro_vsh2_line18
    hi "Ah, forget about it…"

    show keitaro2 shy3 at left2
    voice audio.keitaro_vsh2_line13
    k "Aww… You’re still angry…"

    show hiro2 serious3 at right2
    voice audio.hiro_vsh2_line19
    hi "No, no… I’m just… I don’t know..."

    show keitaro2 worry1 at left2
    voice audio.keitaro_vsh2_line14
    k "Is there something I can do to make you feel better?"

    show hiro2 compassion1 at right2
    voice audio.hiro_vsh2_line20
    hi "Well… I’m actually kinda happy that you came looking for me at least…"

    show keitaro2 sigh1 at left2
    voice audio.keitaro_vsh2_line15
    k "But obviously that alone isn’t enough to see that smile of yours again."

    hide keitaro2_swim
    hide keitaro2 sigh1
    show keitaro_swim at left2
    show keitaro compassion1 at left2
    voice audio.keitaro_vsh2_line16
    k "Come on. We’re alone now! You can ask me whatever you want!"

    show hiro2 confused2 at right2
    voice audio.hiro_vsh2_line21
    hi "Anything, huh?"

    show keitaro compassion2 at left2
    voice audio.keitaro_vsh2_line17
    k "Yeah, anything!"

    hide hiro2_swim
    hide hiro2 confused2
    show hiro2_swim_blush1 at right2
    show hiro2 shy1 at right2
    voice audio.hiro_vsh2_line22
    hi "W-Well…"
    voice audio.hiro_vsh2_line23
    hi "D-Do you remember what we did… after the sportsfest…?"

    show hiro2 shy2 at right2
    voice audio.hiro_vsh2_line24
    hi "I-I want you to do that w-with me again… If… that’s alright with you…"

    show keitaro confused3 at left2
    voice audio.keitaro_vsh2_line18
    k "Huh? You mean the cleanup?"

    hide hiro2_swim_blush1
    hide hiro2 shy2
    show hiro2_swim at right2
    show hiro2 serious3 at right2
    hi "*facepalm*"

    hide hiro2_swim
    hide hiro2 serious3
    show hiro_swim_blush2 at right2
    show hiro pain2 at right2
    voice audio.hiro_vsh2_line25
    hi "I meant after that, you dummy!"

    hide keitaro_swim
    hide keitaro confused3
    show keitaro_swim_blush1 at left2
    show keitaro surprised2 at left2
    voice audio.keitaro_vsh2_line19
    k "O-Oh! That..."

    hide keitaro_swim_blush1
    hide keitaro surprised2
    show keitaro2_swim_blush1 at left2
    show keitaro2 shy1 at left2
    voice audio.keitaro_vsh2_line20
    k "You really want to do that with me, right here?"

    show hiro pout3 at right2
    voice audio.hiro_vsh2_line26
    hi "Duh! Of course! I wouldn’t want to do that with just anybody! "
    voice audio.keitaro_vsh2_line21
    k "A-Are you sure...? We’re kinda out here in the open, I don’t think we should-"

    hide hiro_swim_blush2
    hide hiro pout3
    show hiro_swim_blush1 at right2
    show hiro smile1 at right2
    voice audio.hiro_vsh2_line27
    hi "Nah! Don’t worry about that! No one will see us here!"

    show keitaro_sweat2 at left2
    show keitaro2 thinking3 at left2
    voice audio.keitaro_vsh2_line22
    k "Well… Alright, I guess if you really want to."

    show keitaro2 compassion1 at left2
    voice audio.keitaro_vsh2_line23
    k "I wouldn’t mind doing it with you again; especially if it means that I’ll get to see that cheerful smile of yours again!"

    hide hiro_swim_blush1
    hide hiro smile1
    show hiro_swim_blush2 at right2
    show hiro amazed2 at right2
    voice audio.hiro_vsh2_line28
    hi "Alright! I’m so excited! This is gonna be so much fun!"

    show hiro compassion2 at right2
    voice audio.hiro_vsh2_line29
    hi "For a second there, I was worried you didn’t wanna do stuff like that with me anymore!"

    show keitaro2 shy1 at left2
    voice audio.keitaro_vsh2_line24
    k "It’s not like that, Hiro… I’m just not used to doing these kinds of things with someone…"

    show hiro_swim_blush2 at right3
    show hiro grin1 at right3
    show keitaro2_swim_blush1 at left3
    show keitaro2 shy1 at left3
    with move

    voice audio.hiro_vsh2_line30
    hi "Then just leave everything to me, Keitaro~ We’ll do something extra neat this time!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)


    $ foreplay_bg = "beach"
    $ character = "Hiro"
    $ char1 = "Keitaro"
    $ char2 = "Hiro"
    $ label_afterforeplay = "day15_hiro_after_foreplaybeach"
    $ foreplay_costume_char1 = "beach"
    $ foreplay_costume_char2 = "beach"
    jump foreplay

label day15_hiro_after_foreplaybeach:
    hide screen foreplay_options
    hide screen text_screen
    scene cg black with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}Hiro suddenly pinned me down to the ground, and positioned himself above me, placing his exposed crotch right in front of my face.{/i}"
    k "{i}And even though we were out in the open with the ocean breeze blowing and the sun beaming right at us, I couldn't care less that we were about to do something naughty.{/i}"
    k "{i}My body just started moving by itself, almost like it knew exactly what to do next…{/i}"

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

    jump day15_hiro_2

label day15_after_sexBeach_Hiro:
    $ sex_scene = False
    $ minigame_success = False
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    k "{i}After catching our breath, Hiro took me by the hand, dragging me towards the ocean.{/i}"
    k "{i}He made sure we were submerged enough into the water to clean up the mess we just made.{/i}"
    k "{i}I just stood there watching him splash water onto his own body, removing any trace of what just happened.{/i}"
    play sound splash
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
    play music autumn_racoon_slow loop
    play bgsound sfxloop_wavesday loop

    show hiro_swim at right2
    show hiro playful1 at right2
    show keitaro_swim at left2
    show keitaro awkward1 at left2
    voice audio.hiro_v_celebrate2
    hi "There we go! Squeaky clean!"
    hi "We sure made a big mess huh, Keitaro?"

    hide keitaro_swim
    hide keitaro awkward1
    show keitaro2_swim at left2
    show keitaro2 shy1 at left2
    voice audio.keitaro_v_agree4a
    k "Yeah… And I was so nervous that someone would see us… We really did it out in the open…"

    show hiro talking2 at right2
    voice audio.hiro_v_relief2
    hi "Relax! I’m sure no one saw us at all!"

    show hiro playful2 at right2
    voice audio.hiro_v_laugh2
    hi "Hehe! I didn’t hear you worrying while we were doing it!"
    hi "You were obviously enjoying it way too much to think about anything else!"

    hide keitaro2_swim
    hide keitaro2 shy1
    show keitaro2_swim_blush1 at left2
    show keitaro2 sigh4 at left2
    voice audio.keitaro_v_conjunction2c
    k "I couldn’t help it, Hiro. I got too caught up in the moment with you…"


    hide hiro_swim
    hide hiro playful2
    show hiro_swim_blush1 at right2
    show hiro tired3 at right2
    voice audio.hiro_v_mykeitaro1
    hi "I have to say, I never knew you were good at this kind of thing too!"

    show keitaro2 shy1 at left2
    voice audio.keitaro_v_thinking1
    k "I… I kind of just went with the flow..."

    show hiro laugh1 at right2
    voice audio.hiro_v_confused1
    hi "It felt super good, right?!"

    show keitaro_sweat2 at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_agree2
    k "Y-Yeah, I guess…"

    hide keitaro_sweat2
    show keitaro2 compassion2 at left2
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway… I’m just glad you’re happy again, Hiro!"

    hide hiro_swim_blush1
    hide hiro laugh1
    show hiro_swim at right2
    show hiro grin1 at right2
    voice audio.hiro_v_agree1
    hi "Yeah! I’m super happy now, thanks to my cutie Keitaro!"
    hi "And don’t worry, what happened between us will be our little secret~!"

    show keitaro2 compassion1 at left2
    voice audio.keitaro_v_agree5c
    k "O… Okay."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show keitaro2_swim_blush1 at p4_3
    show keitaro2 compassion1 at p4_3
    show hiro_swim at p4_4
    show hiro grin1 at p4_4
    with move

    show natsumi_swim at p4_1
    show natsumi surprised2 at p4_1
    with dissolve

    voice audio.natsumi_v_surprised1
    n "Oh there you are, you two! I’ve been looking everywhere!"

    hide keitaro2_swim_blush1
    hide keitaro2 compassion1
    show keitaro_swim_blush1 at p4_3
    show keitaro surprised2 at p4_3
    show hiro normal1 at p4_4
    voice audio.keitaro_v_natsumi5
    k "Oh, Natsumi!"

    show natsumi surprised2 at p4_1
    voice audio.natsumi_v_thinking2a
    n "What are you guys doing wandering over on this part of the beach?"

    hide keitaro_swim_blush1
    hide keitaro surprised2
    show keitaro2_swim at p4_3
    show keitaro2 awkward1 at p4_3
    show keitaro_sweat2 at p4_3
    voice audio.keitaro_v_well2
    k "A-Ah… Well…"

    show hiro talking2 at p4_4
    voice audio.hiro_v_relief2
    hi "We’re just sightseeing, Natsumi! It’s been a while since we’ve been to the ocean!"

    show natsumi surprised1 at p4_1
    voice audio.natsumi_v_isee2
    n "I see…!"

    show keitaro2_swim at center
    show keitaro2 awkward1 at center
    show keitaro_sweat2 at center
    show natsumi_swim at left
    show natsumi surprised2 at left
    show hiro_swim at right
    show hiro talking2 at right
    with move

    voice audio.natsumi_v_surprised1d
    n "Oh! I almost forgot why I came looking for you two!"
    n "Scoutmaster Yoshi asked me to gather everyone back to the campsite!"
    n "Sir Aiden just finished cooking too, so it’s time for lunch!"

    show hiro laugh1 at right
    voice audio.hiro_v_celebrate1
    hi "Alright! You don’t know how hungry I am from all that ‘swimming’!"

    voice audio.hiro_v_rush3
    hi "Let’s go, Keitaro!"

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
    show hunter normal1 at p5_2

    show natsumi_swim at p5_3
    show natsumi normal1 at p5_3
    show keitaro_swim at p5_4
    show keitaro normal2 at p5_4
    show hiro_swim at p5_5
    show hiro normal1 at p5_5
    with dissolve

    voice audio.hiro_v_greeting1
    hi "We’re back! What’s for lunch?!"

    show yoichi confused1 at p5_1
    voice audio.yoichi_v_thinking2
    yi "Just where did you guys run off to?!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_unsure2
    n "These two just went sightseeing around the beach. "

    show hiro grin1 at p5_5
    voice audio.hiro_v_agree2b
    hi "Yup! The view was so awesome~!"

    show hunter smile2 at p5_2
    voice audio.hunter_v_excited4
    hu "Looks like you’re in a good mood now, Hiro. We were worried that you were feeling bad a while ago."

    hide hiro_swim
    hide hiro grin1
    show hiro2_swim at p5_5
    show hiro2 compassion3 at p5_5
    voice audio.hiro_v_agree2e
    hi "I guess the sun was just getting to me. Isn’t that right, Keitaro?"

    hide keitaro_swim
    hide keitaro normal2
    show keitaro2_swim at p5_4
    show keitaro_sweat2 at p5_4
    show keitaro2 normal2 at p5_4
    voice audio.keitaro_v_agree2
    k "Y-Yeah..! H-Hiro was just thirsty a while ago…"

    hide yoichi_swim
    hide yoichi confused1
    show yoichi2_swim at p5_1
    show yoichi2 thinking1 at p5_1
    voice audio.yoichi_v_hah2
    yi "Tch. Just earlier this morning Torch-head was about to cry because Keitaro wasn’t paying attention to him!"

    hide hiro2_swim
    hide hiro2 compassion3
    show hiro_swim at p5_5
    show hiro angry1 at p5_5
    voice audio.hiro_v_panic3
    hi "What?! I totally was not!"

    hide natsumi_swim
    hide natsumi talking1
    show natsumi2_swim at p5_3
    show natsumi2 compassion2 at p5_3
    voice audio.natsumi_v_angry2b
    n "Now, now, you two! You don’t want the scoutmasters to hear us arguing."

    show yoichi2_swim at p6_1
    show yoichi2 thinking1 at p6_1
    show hunter_swim at p6_2
    show hunter smile2 at p6_2
    show natsumi2_swim at p6_3
    show natsumi2 compassion2 at p6_3
    show keitaro2_swim at p6_4
    show keitaro2 normal2 at p6_4
    show keitaro_sweat2 at p6_4
    show hiro_swim at p6_5
    show hiro angry1 at p6_5
    with move

    show aiden_swim at p6_6
    show aiden normal1 at p6_6
    with dissolve

    voice audio.aiden_v_atyourservice1
    a "Hey guys! Lunch is ready! Everyone else has already started eating!"

    show hiro talking1 at p6_5
    voice audio.hiro_v_aiden1
    hi "Oh! Perfect timing! What’s on the menu for today, Bro-Aiden?"

    show aiden tasty2 at p6_6
    voice audio.aiden_v_todayspecial2
    a "We got grilled fish and some fresh vegetables!"

    show hunter amazed1 at p6_2
    voice audio.hunter_v_excited1
    hu "Wow… That sounds tasty…"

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

    show natsumi2 compassion1 at p6_3
    voice audio.natsumi_v_apology3
    n "D-Don't mind Yoichi, Sir Aiden... He always gives nicknames to everyone."

    show aiden laugh1 at p6_6
    voice audio.aiden_v_laugh1
    a "Hahaha! It’s alright!"

    show hiro annoyed2 at p6_5
    voice audio.hiro_v_conjunction2
    hi "And anyway, this isn’t grass, you wild animal! "
    hi "Bro-Aiden worked hard to cook this meal! You haven’t even tasted it!"

    show aiden compassion4 at p6_6
    voice audio.aiden_v_apology2
    a "Sorry, guys. Yoshi insisted that I serve you guys something healthy for this trip."

    show aiden wink1 at p6_6
    a "Don’t worry, though! I did my best to make it special!"

    show hiro pout4 at p6_5
    voice audio.hiro_v_hmph2
    hi "Hmph! Don’t listen to this wild dog, Bro-Aiden! He obviously doesn’t have any appreciation for good food since all he does is eat scraps like a wild animal!"

    hide yoichi2_swim
    hide yoichi2 angry4
    show yoichi_swim at p6_1
    show yoichi angry1 at p6_1
    voice audio.yoichi_v_hiro4
    yi "Take that back, Torch-head!"

    hide keitaro_sweat2
    show keitaro2 compassion1 at p6_4
    voice audio.keitaro_v_conjunction2c
    k "Maybe you can try having one bite, Yoichi."

    show yoichi tired1 at p6_1
    voice audio.yoichi_v_agree6a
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
    voice audio.keitaro_v_relief5b
    k "Fwah! That was so delicious."

    voice audio.natsumi_v_impressed2
    n "Wow, Keitaro! You sure were hungry, huh?"

    voice audio.hiro_v_relief7a
    hi "Phew! I’m full too! C’mon Keitaro, let’s swim again!"

    show natsumi talking3 at p5_3
    voice audio.natsumi_v_wait4
    n "Not just yet, Hiro! You have to rest your tummy for an hour first before swimming again!"
    n "You don’t want to get cramps now, do you?"

    hide hiro_swim
    hide hiro playful1
    show hiro2_swim at p5_5
    show hiro2 tired1 at p5_5
    voice audio.hiro_v_sad1
    hi "Aww… Alright…"

    hide hunter_swim
    hide hunter smile1
    show hunter2_swim at p5_2
    show hunter2 thinking2 at p5_2
    voice audio.hunter_v_unsure2
    hu "And the sun can get very hot at these hours. You’ll get sunburnt if you go swimming at the peak of noon."
    hu "We can sit down under that tree over there and just enjoy the scenery."

    show yoichi tired3 at p5_1
    voice audio.yoichi_v_bored1a
    yi "Count me out of that snoozefest!"

    show yoichi_swim at p7_1a
    show yoichi tired3 at p7_1a
    show hunter2_swim at p7_2a
    show hunter2 thinking2 at p7_2a
    show natsumi_swim at p7_3a
    show natsumi talking3 at p7_3a
    show keitaro_swim at p7_4a
    show keitaro yummy1 at p7_4a
    show hiro2_swim at p7_5a
    show hiro2 tired1 at p7_5a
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

    show hunter2 compassion4 at p7_2a
    voice audio.hunter_v_confident1
    hu "I’m pretty sure that rule isn’t just here in Camp Buddy, Yoichi."

    show yoichi tired3 at p7_1a
    voice audio.yoichi_v_rage4
    yi "Shut up, Twinkerbell!"

    show hunter2 sigh1 at p7_2a
    voice audio.hunter_v_sigh1
    hu "*sigh*"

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
    hi "How about you, Keitaro?"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "How about you, Keitaro?{fast}"
        "I think I want to rest for a little while.":
            $ working = True
            hide keitaro_swim
            hide keitaro compassion1
            show keitaro2_swim at p7_4a
            show keitaro2 worry1 at p7_4a
            voice audio.keitaro_v_unsure1
            k "I think I want to rest for a little while, Hiro."

            show keitaro2 worry1 at p7_4a
            voice audio.keitaro_v_unsure4a
            k "I don’t think it’ll be good for me to go swimming right after eating."

            hide hiro_swim
            hide hiro talking1
            show hiro2_swim at p7_5a
            show hiro2 awkward3 at p7_5a
            voice audio.hiro_v_conjunction2a
            hi "Oh… Well, I’m not gonna go without you."
            hi "I guess I’ll stay here for a moment too."

            show yoichi panic1 at p7_1a
            voice audio.yoichi_v_hiro6
            yi "What?! You’re ditching us, Torch-head?!"

            show keitaro2 smile1 at p7_4a
            voice audio.keitaro_v_hiro10
            k "Ah, Hiro..! Don’t worry about me! You can go with Seto and Yoichi!"

            show keitaro2 compassion1 at p7_4a
            voice audio.keitaro_v_dontworry1
            k "I’ll definitely catch up with you guys after I rest a bit!"

            show hiro2 confused1 at p7_5a
            voice audio.hiro_v_doubt5
            hi "Are you sure?"

            hide keitaro2_swim
            hide keitaro2 compassion1
            show keitaro_swim at p7_4a
            show keitaro smile1 at p7_4a
            voice audio.keitaro_v_agree4a
            k "Yeah! I don’t want to get sunburnt."

            hide hiro2_swim
            hide hiro2 confused1
            show hiro_swim at p7_5a
            show hiro laugh1 at p7_5a
            voice audio.hiro_v_agree3d
            hi " Alright! If you say so! We’ll be going then!"

            hide hiro_swim
            hide hiro laugh1
            hide yoichi_swim
            hide yoichi panic1
            hide seto_swim
            hide seto thinking4
            with dissolve

            show hunter2_swim at p4_1
            show hunter2 sigh1 at p4_1
            show natsumi2_swim at p4_2
            show natsumi2 compassion2 at p4_2
            show keitaro_swim at p4_3
            show keitaro smile1 at p4_3
            show felix_swim at p4_4
            show felix confused3 at p4_4
            with move

            voice audio.natsumi_v_laugh3
            n "There they go. Those three really are always filled with so much energy."

            show hunter2 sigh1 at p4_1

            hu "*phew* I’m just glad we’re going to be able to relax for a while."

            show keitaro talking1 at p4_3
            voice audio.keitaro_v_rush2
            k "Let’s all go over to that tree and chill, shall we?"

            scene cg black with fade
            k "{i}I didn’t know chilling in a corner with my friends while watching the waves crash to the shore could be so relaxing.{/i}"
            k "{i}After a few hours, we decided to join in with Hiro, Seto and Yoichi.{/i}"
        "I'll catch up with you guys":
            $ working = True
            show keitaro talking1 at p7_4a
            voice audio.keitaro_v_oh3
            k "I’ll catch up with you guys!"
            k "I’m gonna rest here for a bit."

            hide keitaro_swim
            hide keitaro talking1
            show keitaro2_swim at p7_4a
            show keitaro2 worry1 at p7_4a
            voice audio.keitaro_v_unsure4a
            k "I don’t think it’ll be good for me to go swimming right after eating."

            hide hiro_swim
            hide hiro talking1
            show hiro2_swim at p7_5a
            show hiro2 awkward3 at p7_5a
            voice audio.hiro_v_conjunction2a
            hi "Oh… Well, I’m not gonna go without you."
            hi "I guess I’ll stay here for a moment too."

            show yoichi panic1 at p7_1a
            voice audio.yoichi_v_hiro6
            yi "What?! You’re ditching us, Torch-head?!"

            show keitaro2 smile1 at p7_4a
            voice audio.keitaro_v_hiro10
            k "Ah, Hiro..! Don’t worry about me! You can go with Seto and Yoichi!"

            show keitaro2 compassion1 at p7_4a
            voice audio.keitaro_v_dontworry1
            k "I’ll definitely catch up with you guys after I rest a bit!"

            show hiro2 confused1 at p7_5a
            voice audio.hiro_v_doubt5
            hi "Are you sure?"

            hide keitaro2_swim
            hide keitaro2 compassion1
            show keitaro_swim at p7_4a
            show keitaro smile1 at p7_4a
            voice audio.keitaro_v_agree4a
            k "Yeah! I don’t want to get sunburnt."

            hide hiro2_swim
            hide hiro2 confused1
            show hiro_swim at p7_5a
            show hiro laugh1 at p7_5a
            voice audio.hiro_v_agree3d
            hi "Alright! If you say so! We’ll be going then!"

            hide hiro_swim
            hide hiro laugh1
            hide yoichi_swim
            hide yoichi panic1
            hide seto_swim
            hide seto thinking4
            with dissolve

            show hunter2_swim at p4_1
            show hunter2 sigh1 at p4_1
            show natsumi2_swim at p4_2
            show natsumi2 compassion2 at p4_2
            show keitaro_swim at p4_3
            show keitaro smile1 at p4_3
            show felix_swim at p4_4
            show felix confused3 at p4_4
            with move

            voice audio.natsumi_v_laugh3
            n "There they go. Those three really are always filled with so much energy."

            show hunter2 sigh1 at p4_1

            hu "*phew* I’m just glad we’re going to be able to relax for a while."

            show keitaro talking1 at p4_3
            voice audio.keitaro_v_rush2
            k "Let’s all go over to that tree and chill, shall we?"

            scene cg black with fade
            k "{i}I didn’t know chilling in a corner with my friends while watching the waves crash to the shore could be so relaxing.{/i}"
            k "{i}After a few hours, we decided to join in with Hiro, Seto and Yoichi.{/i}"
        "It's so hot out there.":
            $ working = True
            $ score_hiro -= 1
            hide keitaro_swim
            hide keitaro compassion1
            show keitaro2_swim at p7_4a
            show keitaro2 worry1 at p7_4a
            voice audio.keitaro_v_but1
            k "But it’s so hot out there…."

            show keitaro2 compassion1 at p7_4a
            voice audio.keitaro_v_thinking5a
            k "How about we relax for a bit until the sun calms down? Just like Hunter suggested!"

            hide yoichi_swim
            hide yoichi grin1
            show yoichi2_swim at p7_1a
            show yoichi2 confused2 at p7_1a
            voice audio.yoichi_v_insult4
            yi "Stupid! The sun ain’t gonna calm down, and if it did, we’d all be freezing to death!"

            hide natsumi2_swim
            hide natsumi2 thinking2
            show natsumi_swim at p7_3a
            show natsumi compassion1 at p7_3a
            voice audio.natsumi_v_conjunction2
            n "What Keitaro meant is that we should avoid getting sunburn! We can always swim in the late afternoon before the sun sets!"

            hide hiro_swim
            hide hiro talking1
            show hiro2_swim at p7_5a
            show hiro2 tired3 at p7_5a
            voice audio.hiro_v_ugh2
            hi "Boo! That’s boring!"

            show seto hum3 at p7_6a
            voice audio.seto_v_goodbye1a
            s "No use forcing you guys then! I’ll go ahead now!"

            hide seto_swim
            hide seto hum3
            with dissolve

            hide hiro2_swim
            hide hiro2 tired3
            show hiro_swim at p7_5a
            show hiro surprised1 at p7_5a
            voice audio.hiro_v_seto1
            hi "Hey, Seto! Wait for me! I wanna play too!"

            hide hiro_swim
            hide hiro surprised1
            with dissolve

            hide yoichi2_swim
            hide yoichi2 confused2
            show yoichi_swim at p7_1a
            show yoichi talking1 at p7_1a
            voice audio.yoichi_v_hah1
            yi "Hah! I won’t stay here either! Smell you guys later!"

            hide yoichi_swim
            hide yoichi talking1 with dissolve

            show hunter2_swim at p4_1
            show hunter2 sigh1 at p4_1
            show natsumi_swim at p4_2
            show natsumi compassion1 at p4_2
            show keitaro2_swim at p4_3
            show keitaro2 compassion1 at p4_3
            show felix_swim at p4_4
            show felix confused3 at p4_4
            with move

            voice audio.natsumi_v_laugh3
            n "There they go. Those three really are always filled with so much energy."

            show hunter2 sigh1 at p4_1

            hu "*phew* I’m just glad we’re going to be able to relax for a while."

            hide keitaro2_swim
            hide keitaro2 compassion1
            show keitaro_swim at p4_3
            show keitaro talking1 at p4_3
            voice audio.keitaro_v_rush2
            k "Let’s all go over to that tree and chill, shall we?"

            scene cg black with fade
            k "{i}I didn’t know chilling in a corner with my friends while watching the waves crash to the shore could be so relaxing.{/i}"
            k "{i}After a few hours, we decided to join in with Hiro, Seto and Yoichi.{/i}"
        "Count me in too.":
            $ working = True
            $ score_hiro += 1
            show keitaro laugh1 at p7_4a
            voice audio.keitaro_v_hiro1
            k "Count me in too, Hiro!"

            show hiro laugh1 at p7_5a
            voice audio.hiro_v_celebrate2
            hi "Alright!"

            show seto confused2 at p7_6a
            voice audio.seto_v_natsumi3
            s "How about you, Natsumi? Aren’t you coming with us?"

            hide natsumi2_swim
            hide natsumi2 thinking2
            show natsumi_swim at p7_3a
            show natsumi smile1 at p7_3a
            voice audio.natsumi_v_agree5a
            n "Sure, I’d love to tag along!"

            hide yoichi_swim
            hide yoichi grin1
            show yoichi2_swim at p7_1a
            show yoichi2 confused2 at p7_1a
            voice audio.yoichi_v_confused1
            yi "Ehhh? Didn’t you just complain about it being too soon after eating or something?"

            show natsumi talking3 at p7_3a
            voice audio.natsumi_v_unsure2
            n "Well, someone has to be there to look after you guys."

            show yoichi2 annoyed3 at p7_1a
            voice audio.yoichi_v_annoyed2
            yi "Tch. We don’t need your supervision! "

            hide hiro_swim
            hide hiro laugh1
            show hiro2_swim at p7_5a
            show hiro2 confused2 at p7_5a
            voice audio.hiro_v_thinking3a
            hi "So that leaves Hunter and Felix. Are you guys coming with us too?"

            show hunter2 thinking2 at p7_2a
            voice audio.hunter_v_doubt2
            hu "Umm… I guess it won’t hurt to tag along too… But I need to put on some more sunscreen…"

            show felix surprised2 at p7_7a
            voice audio.felix_v_hunter2
            f "A-Ah..! Me too! Hunter do you still have some sunscreen?"

            hide hunter2_swim
            hide hunter2 thinking2
            show hunter_swim at p7_2a
            show hunter smile2 at p7_2a
            voice audio.hunter_v_agree2b
            hu "Yes I do, I’ll put some on you on the way there."

            show felix laugh2 at p7_7a
            voice audio.felix_v_celebrate1a
            f "Yay! You’re a lifesaver, Hunter!"

            show seto laugh1 at p7_6a
            voice audio.seto_v_agree4a
            s "Alright! It’s decided then!"

            show hiro2 cheer1 at p7_5a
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
    t "And the best thing about it~ We’re gonna be neighbors!"

    voice audio.taiga2_v_excited1a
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

    show hunter2 worry2 at p7_4c
    voice audio.hunter_v_yoichi4
    hu "Yoichi… Maybe you should believe Taiga even just a little. He seems serious about being friends with us…"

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
    show yoichi2_swim at p5_5
    show yoichi2 confused3 at p5_5
    with move

    voice audio.keitaro_v_rush2
    k "I guess we should start moving as well."

    show hunter2 talking2 at p5_2
    voice audio.hunter_v_agree1c
    hu "Yeah... I want to get changed too, it’s getting cold already."

    hide yoichi2_swim
    hide yoichi2 confused3
    show yoichi_swim at p5_5
    show yoichi laugh1 at p5_5
    voice audio.yoichi_v_boastful3
    yi "Leave the bag-carrying to me! My muscles can do all the work!"

    hide natsumi2_swim
    hide natsumi2 sigh3
    show natsumi_swim at p5_1
    show natsumi grin1 at p5_1
    voice audio.natsumi_v_gratitude2
    n "That’s very helpful, Yoichi! I guess I can help out Sir Aiden setting up the campfire to cook our dinner!"

    hide keitaro2_swim
    hide keitaro2 normal1
    show keitaro_swim at p5_3
    show keitaro talking1 at p5_3
    voice audio.keitaro_v_dontworry2
    k "Let me help you, Natsumi!"

    show hiro2 surprised3 at p5_4
    voice audio.hiro_v_keitaro12
    hi "But Keitaro! Aren’t we going to pick some berries first?"

    hide keitaro_swim
    hide keitaro talking1
    show keitaro2_swim at p5_3
    show keitaro2 confused2 at p5_3
    voice audio.keitaro_v_confused2
    k "B-Berries...?"

    show natsumi surprised2 at p5_1
    voice audio.natsumi_v_surprised1
    n "Oh! While you guys are at it, please gather some more firewood for our campfire!"

    hide hiro2_swim
    hide hiro2 suprised3
    show hiro_swim at p5_4
    show hiro grin1 at p5_4
    voice audio.hiro_v_alright2
    hi "No problem! Leave it to me and Keitaro!"

    hide keitaro2_swim
    hide keitaro2 confused2
    show keitaro_swim at p5_3
    show keitaro awkward1 at p5_3
    voice audio.keitaro_v_agree5c
    k "O... Okay! See you guys later then!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    play sound trekking
    $ renpy.pause (2.0, hard=True)

    scene bg_forestsunset with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon_slow loop

    show hiro_swim at left2
    show hiro normal1 at left2
    show keitaro2_swim at right2
    show keitaro2 confused1 at right2
    voice audio.keitaro_v_thinking5a
    k "Aren’t we going too far, Hiro?"
    k "And… Why are we gathering berries again..?"

    show hiro talking3 at left2
    voice audio.hiro_v_thinking1
    hi "So we can have a healthy snack for later!"

    show keitaro2 confused3 at right2
    voice audio.keitaro_v_unsure4b
    k "W-What? Don’t we have enough healthy food and snacks from Sir Aiden?"
    k "I can tell you’re lying, Hiro… Are we really picking berries?"

    hide hiro_swim
    hide hiro talking3
    show hiro2_swim at left2
    show hiro2 awkward2 at left2
    voice audio.hiro_v_conjunction2b
    hi "Well… No."

    hide keitaro2_swim
    hide keitaro2 confused3
    show keitaro_swim at right2
    show keitaro pout1 at right2
    k "I knew it!"

    hide hiro2_swim
    hide hiro2 awkward2
    show hiro_swim at left2
    show hiro pout2 at left2
    voice audio.hiro_v_rush4
    hi "Oh come on! Why can’t you be dense when I need you to be!"

    hide keitaro_swim
    hide keitaro pout1
    show keitaro2_swim at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_thinking3
    k "Why did you lie to Natsumi..?"

    show hiro pout4 at left2
    voice audio.hiro_v_hmph2
    hi "Hmph! I don’t know! Maybe because he’s trying to steal you away from me!"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Hmph! I don’t know! Maybe because he’s trying to steal you away from me!{fast}"
        "That's nonsense!":
            $ working = True
            $ score_hiro -= 1
            show keitaro2 worry2 at right2
            voice audio.keitaro_v_hiro7
            k "You’re not making any sense, Hiro."
        "What are you talking about?":
            $ working = True
            show keitaro2 confused2 at right2
            voice audio.keitaro_v_hiro9
            k "What are you talking about, Hiro?"
        "You've got it all wrong!":
            $ working = True
            $ score_hiro += 1
            hide keitaro2_swim
            hide keitaro2 worry1
            show keitaro_swim at right2
            show keitaro angry3 at right2
            voice audio.keitaro_v_hiro4
            k "You’ve got it all wrong, Hiro!"
        "No one's trying to steal me away from you!":
            $ working = True
            $ score_hiro += 2
            hide keitaro2_swim
            hide keitaro2 worry1
            show keitaro_swim at right2
            show keitaro angry3 at right2
            voice audio.keitaro_v_disagree1
            k "No one’s trying to steal me away from you, Hiro!"
    k "I’m the one who offered to help Natsumi in the first place."

    show hiro angry4 at left2
    voice audio.hiro_v_thatsucks2
    hi "Why are you defending him? I’m your best friend, not him!"

    hide keitaro2_swim
    hide keitaro2 worry1
    hide keitaro2 confused2
    show keitaro_swim at right2
    show keitaro surprised2 at right2
    voice audio.keitaro_v_hiro5
    k "H-Hiro..!"

    show hiro angry3 at left2
    voice audio.hiro_v_rush4
    hi "And I asked for your help too, didn’t I? It’s just the same thing!"

    hide keitaro_swim
    hide keitaro surprised2
    show keitaro2_swim at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_denial5
    k "But you didn’t have to lie about it…"
    k "You might make enemies with that kind of attitude."

    hide hiro_swim
    hide hiro angry3
    show hiro2_swim at left2
    show hiro2 sigh3 at left2
    voice audio.hiro_v_sigh1
    hi "*sigh*"
    hi "I just wanted to spend as much time as possible with you, Keitaro…"

    show keitaro2 worry2 at right2
    voice audio.keitaro_v_agree4a
    k "I know… But you don’t need to be so mean to anyone else. "

    show hiro2 pout2 at left2
    voice audio.hiro_v_agree3c
    hi "Hmph… Alright…"

    show hiro2_swim at center
    show hiro2 pout2 at center
    show keitaro2_swim at right
    show keitaro2 worry2 at right
    with move

    show yoichi_swim at left
    show yoichi normal1 at left
    with dissolve

    voice audio.yoichi_v_hey2
    yi "Hey, you two! "

    hide keitaro2_swim
    hide keitaro2 worry2
    show keitaro_swim at right
    show keitaro surprised2 at right
    voice audio.keitaro_v_yoichi4
    k "Ah! Yoichi!"

    show hiro2 angry3 at center
    voice audio.hiro_v_ugh2
    hi "Why are you following us, Wolfboy? I thought you were in charge of moving our bags?"

    show yoichi confused3 at left
    voice audio.yoichi_v_sarcastic2
    yi "I’m already done with that! And it’s not my fault that the scoutmasters thought that you two might get lost!"
    yi "You’re also gonna need my muscles to carry all that firewood!"

    hide hiro2_swim
    hide hiro2 angry3
    show hiro_swim at center
    show hiro pout4 at center
    voice audio.hiro_v_hmph2
    hi "Hmph! We can carry this ourselves! We don’t need your help!"

    hide keitaro_swim
    hide keitaro surprised2
    show keitaro2_swim at right
    show keitaro2 worry1 at right
    voice audio.keitaro_v_hiro11
    k "Hiro… Did you forget about what we talked about just a second ago?"

    hide hiro_swim
    hide hiro pout4
    show hiro2_swim at center
    show hiro2 sigh3 at center
    voice audio.hiro_v_sigh2
    hi "*sigh* Okay, okay. Just get it over with, Wolfboy."

    show yoichi talking1 at left
    voice audio.yoichi_v_hah1
    yi "Hah! I knew you needed my help!"

    hide keitaro2_swim
    hide keitaro2 worry1
    show keitaro_swim at right
    show keitaro compassion2 at right
    voice audio.keitaro_v_rush2
    k "Let’s go back then!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

    k "{i}Back at the beach campsite, we handed over the firewood to Sir Aiden and he started preparing dinner.{/i}"
    k "{i}We headed back to our tents to change our clothes and then wait for the scoutmasters to call us. {/i}"
    k "{i}I decided to add the day’s events in my journal while we waited!{/i}"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day15hiro_afterjournal"
    $ journal_day = 4
    jump journal_start

    label day15hiro_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        scene bg_tent_night_camping with fade

        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_night loop

        show yoichi2_sleep at p5_1
        show yoichi2 tired1 at p5_1
        show hunter2_sleep at p5_2
        show hunter2 normal1 at p5_2
        show hiro2_sleep at p5_3
        show hiro2 hungry1 at p5_3
        show natsumi2_sleep at p5_4
        show natsumi2 compassion2 at p5_4
        show keitaro_sleep at p10_10
        show keitaro playful1 at p10_10
        voice audio.hiro_v_hungry1
        hi "Ngh… I’m so hungry… Isn’t it time for dinner yet…?"

        voice audio.natsumi_v_thinking1
        n "Just hold on for a little longer, Hiro. I’m sure Sir Aiden prepared something delicious for tonight."

        voice audio.yoichi_v_bored1b
        yi "I’m bored. There’s nothing else to do outside when it’s already this dark."

        show hunter2 thinking2 at p5_2
        voice audio.hunter_v_doubt2
        hu "Maybe we can tell each other stories again…?"

        show natsumi2 relief1 at p5_4
        voice audio.natsumi_v_disagree3a
        n "We don’t want to get caught making noise again, Hunter."

        show hiro2 confused1 at p5_3
        voice audio.hiro_v_question3
        hi "Huh? Shouldn’t today be an exception? They told us this is our holiday after all!"

        show hunter2 talking2 at p5_2
        voice audio.hunter_v_denial4
        hu "Keitaro looks like he’s busy with something."

        show hiro2 talking1 at p5_3
        voice audio.hiro_v_keitaro8
        hi "Hey, Keitaro! What are you doing over there?"

        show yoichi2_sleep at p5_1
        show yoichi2 tired1 at p5_1
        show hunter2_sleep at p5_2
        show hunter2 talking2 at p5_2
        show keitaro_sleep at p5_3
        show keitaro surprised1 at p5_3
        show hiro2_sleep at p5_4
        show hiro2 talking1 at p5_4
        show natsumi2_sleep at p5_5
        show natsumi2 relief1 at p5_5
        with move

        voice audio.keitaro_v_oh3
        k "Oh! I was just updating my journal!"

        hide natsumi2_sleep
        hide natsumi2 relief1
        show natsumi_sleep at p5_5
        show natsumi talking1 at p5_5
        voice audio.natsumi_v_impressed2
        n "I see! Have you taken plenty of pictures to attach in your journal today?"

        show keitaro excited2 at p5_3
        voice audio.keitaro_v_excited2
        k "Yes, of course! I’m so excited to finish today’s entry!"

        hide hunter2_sleep
        hide hunter2 talking2
        show hunter_sleep at p5_2
        show hunter smile3 at p5_2
        voice audio.hunter_v_question2
        hu "What did you write in it so far?"

        hide keitaro_sleep
        show keitaro2_sleep at p5_3
        hide keitaro excited2
        show keitaro2 thinking1 at p5_3
        voice audio.keitaro_v_thinking5a
        k "Hmm… Mostly stuff that happened during the past week!"

        hide yoichi2_sleep
        hide yoichi2 tired1
        show yoichi_sleep at p5_1
        show yoichi playful3 at p5_1
        voice audio.yoichi_v_confident2
        yi "I bet it’s all about me and how dreamy I am!"

        hide hiro2_sleep
        hide hiro2 talking1
        show hiro_sleep at p5_4
        show hiro annoyed2 at p5_4
        voice audio.hiro_v_disagree1
        hi "No way! If anyone shows up a bunch in Keitaro’s journal, it would have to be me!"

        hide hunter_sleep
        hide hunter smile3
        show hunter2_sleep at p5_2
        show hunter2 thinking2 at p5_2
        voice audio.hunter_v_disagree2
        hu "And I don’t think the word dreamy fits Yoichi at all…"

        show yoichi angry1 at p5_1
        voice audio.yoichi_v_ignored1
        yi "What the hell, Twinkerbell?!"

        show natsumi grin3 at p5_5
        voice audio.natsumi_v_iguaranteeit2
        n "I’m sure everyone has their fair share of space in Keitaro’s journal!"

        hide keitaro2_sleep
        hide keitaro2 thinking1
        show keitaro_sleep at p5_3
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
        voice audio.eduard_v_comeon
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

        jump day16_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
